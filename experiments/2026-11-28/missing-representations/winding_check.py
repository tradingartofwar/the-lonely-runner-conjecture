"""Exact tests for the blocking-arc winding and edge-count criteria."""
from collections import deque
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from lonely_runner.checker import feasible_intervals


@cache
def totient(d):
    return sum(gcd(a, d) == 1 for a in range(1, d + 1))


@cache
def divisors(v):
    return {d for d in range(1, v + 1) if v % d == 0}


@cache
def pair_bound(u, v, n):
    h = gcd(u, v)
    return 2 * h * ((u + v - 1) // (n * h))


def counts(speeds, n):
    denoms = set.union(*(divisors(v) for v in speeds))
    centers = sum(totient(d) for d in denoms)
    upper_edges = sum(pair_bound(u, v, n) for u, v in combinations(speeds, 2))
    return centers, upper_edges


def graph(speeds):
    owners = {}
    for v in sorted(speeds):
        for k in range(v):
            owners.setdefault(Fraction(k, v), v)
    vertices = sorted(owners.items())
    edges = []
    for i, (s, u) in enumerate(vertices):
        for j, (t, v) in enumerate(vertices):
            advance = t - s + int(t <= s)
            determinant = u * v * advance
            assert determinant.denominator == 1
            edges.append((determinant / (u + v), i, j))
    return len(vertices), edges


def acyclic(m, edges, threshold, closed=False):
    adjacency = [[] for _ in range(m)]
    incoming = [0] * m
    for cost, i, j in edges:
        if cost < threshold or (closed and cost == threshold):
            adjacency[i].append(j)
            incoming[j] += 1
    ready = deque(i for i in range(m) if incoming[i] == 0)
    visited = 0
    while ready:
        i = ready.popleft()
        visited += 1
        for j in adjacency[i]:
            incoming[j] -= 1
            if incoming[j] == 0:
                ready.append(j)
    return visited == m


def physical_peak(speeds):
    # At a local peak the increasing and decreasing affine distances meet.
    # The same runner may supply both at its half-lap.
    return max(Fraction(min(min(a*v % d, -a*v % d) for v in speeds), d)
               for d in {u+v for u in speeds for v in speeds}
               for a in range(d // 2 + 1))


def validate(speeds):
    n = len(speeds) + 1
    peak = physical_peak(speeds)
    target = Fraction(1, n)
    m, edges = graph(speeds)
    m_count, b = counts(speeds, n)
    assert m == m_count
    assert sum(c < target for c, _, _ in edges) <= b
    assert acyclic(m, edges, peak) and not acyclic(m, edges, peak, closed=True)
    at_peak = feasible_intervals(speeds, peak)
    assert at_peak and all(a == z for a, z in at_peak)
    actual = feasible_intervals(speeds, target)
    assert acyclic(m, edges, target) == bool(actual)
    assert len(actual) >= m - b
    return peak, m, b, len(actual)


def compatible_word(speeds, determinants):
    shifts = [Fraction(0)]
    for u, v, d in zip(speeds, speeds[1:], determinants):
        shifts.append(shifts[-1] + Fraction(d, u*v))
    return all((lcm(u, v) * (shifts[j] - shifts[i])).denominator == 1
               for i, u in enumerate(speeds)
               for j, v in enumerate(speeds) if j > i)


def previous_panel(n):
    cap = 2*n + 3
    hits = total = 0
    needed = set(range(2, n+1))
    for speeds in combinations(range(1, cap+1), n-1):
        if speeds[-1] <= 2*n or gcd(*speeds) != 1:
            continue
        covered = set.union(*(divisors(v) for v in speeds))
        if not needed <= covered:
            continue
        total += 1
        m, b = counts(speeds, n)
        if b < m:
            hits += 1
            assert len(feasible_intervals(speeds, Fraction(1, n))) >= m - b
    return hits, total


def physical_component_count(speeds, n):
    # Exact event order on the coordinate n*t. Event denominators are speeds.
    # Distinct fractions with denominators <=Q differ by at least 1/Q^2.
    scale = max(speeds) ** 2
    events = []
    for v in speeds:
        for k in range(v):
            events.append(2 * (((n*k+1)*scale) // v))  # exit
            events.append(2 * (((n*(k+1)-1)*scale) // v) + 1)  # enter
    events.sort()
    active, components = len(speeds), 0
    for event in events:
        if event % 2:
            active += 1
        else:
            active -= 1
            if active == 0:
                components += 1
    # Processing all exits before entries at a tie retains singleton gaps.
    assert active == len(speeds)
    return components


def check_fast_replacement():
    fixtures = {(5, 60): 8, (5, 420): 56, (7, 420): 24, (8, 3360): 294}
    for n in range(3, 31):
        core = tuple(range(1, n-1))
        target = Fraction(1, n)
        windows = feasible_intervals(core, target)
        duration = sum((b-a for a, b in windows), Fraction(0))
        m = n - 1
        farey_duration = sum((Fraction(1, n*b*(m-b)) for b in range(1, m)
                              if gcd(b, m) == 1), Fraction(0))
        assert duration == farey_duration
        for (count, w), expected in fixtures.items():
            if count != n:
                continue
            assert w % (n*lcm(*core)) == 0
            assert all((w*t).denominator == 1 for pair in windows for t in pair)
            safe = feasible_intervals((*core, w), target)
            assert len(safe) == w*duration == expected
            assert physical_component_count((*core, w), n) == expected
            print("Two deletions, N, replacement, core duration, safe components:",
                  n, w, duration, len(safe))


def main():
    check_fast_replacement()
    tested = 0
    for n in range(3, 7):
        for speeds in combinations(range(1, 11), n-1):
            if gcd(*speeds) == 1:
                validate(speeds)
                tested += 1
    assert tested == 596
    print("Critical strict/closed graph and physical checker agreement:", tested)
    for speeds in [(2, 3), (1, 3, 4, 6, 7, 15), (2, 8, 9, 17, 18, 19, 20, 21),
                   tuple(range(1, 16))]:
        print(speeds, "peak, M, B, actual safe components:", validate(speeds))
    expected = [(44, 1586), (24, 5702), (504, 26934)]
    measured = [previous_panel(n) for n in (7, 8, 9)]
    assert measured == expected
    print("Archived small-clock-obstructed cohorts, certificates/eligible:", measured)
    for n in range(3, 65):
        m, b = counts(tuple(range(1, n)), n)
        assert m - b == totient(n)
    for n in range(3, 26):
        for r in range(1, n + 1):
            speeds = tuple(v for v in range(1, n + 1) if v != r)
            target = Fraction(1, n)
            safe = feasible_intervals(speeds, target)
            assert len(safe) == totient(r) * (1 + int(2*r <= n))
            offset = Fraction(1, 2*n*r) if 2*r <= n else Fraction(0)
            proposed = {(Fraction(a, r) + direction*offset) % 1
                        for a in range(r) if gcd(a, r) == 1 for direction in (-1, 1)}
            assert len(proposed) == len(safe)
            assert all(sum(left <= t <= right for t in proposed) == 1 for left, right in safe)
    print("One missing speed: exact counts and one witness per component on all 322 cases N=3..25.")
    n, r = 1000, 499
    speeds = tuple(v for v in range(1, n+1) if v != r)
    assert physical_component_count(speeds, n) == 996
    for a in range(1, r):
        for sign in (-1, 1):
            t = Fraction(a, r) + Fraction(sign, 2*n*r)
            assert all(min(t.numerator*v % t.denominator, -t.numerator*v % t.denominator)*n
                       >= t.denominator for v in speeds)
    print("N=1000, r=499: physical sweep returned 996 components; all 996 proposed times pass.")

    assert not compatible_word((2, 3, 2, 3, 2, 3, 2), (1,)*6)
    assert compatible_word((1, 5, 25), (1, 5))
    assert compatible_word((5, 25, 2), (5, 3))
    assert not compatible_word((1, 5, 25, 2), (1, 5, 3))
    print("Canonical counts verified for N=3..64; both false paths verified.")


if __name__ == "__main__":
    main()
