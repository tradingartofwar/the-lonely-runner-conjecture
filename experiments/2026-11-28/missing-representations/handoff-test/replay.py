"""Exact tests of lap residue graphs and the use of smaller races."""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path
from random import Random
from runpy import run_path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from winding_check import counts, feasible_intervals, physical_peak

SETTINGS = (1, 2, 6, 12, 60, 420)


def meeting_graph(speeds, q, h):
    moduli = {v: gcd(v, q) for v in speeds}
    edges = {(v, i): [] for v in speeds for i in range(moduli[v])}
    for u in speeds:
        for v in speeds:
            period = gcd(u * moduli[v], v * moduli[u])
            limit = (h.numerator * (u + v) - 1) // h.denominator
            for i in range(moduli[u]):
                for j in range(moduli[v]):
                    first = (u * j - v * i) % period or period
                    if first <= limit:
                        edges[u, i].append((v, j))
    return edges


def projected_physical_edges(speeds, q, h):
    meetings = [(v, i, Fraction(i, v)) for v in speeds for i in range(v)]
    edges = set()
    for u, i, left in meetings:
        for v, j, right in meetings:
            advance = (right - left) % 1 or 1
            if advance < h / u + h / v:
                edges.add(((u, i % gcd(q, u)), (v, j % gcd(q, v))))
    return edges


def cycle_supports(edges):
    """Kosaraju's two traversals, retaining the speed labels of cyclic components."""
    reverse = {u: [] for u in edges}
    for u, children in edges.items():
        for v in children:
            reverse[v].append(u)
    visited = set()
    order = []

    def postorder(u):
        visited.add(u)
        for v in edges[u]:
            if v not in visited:
                postorder(v)
        order.append(u)

    for u in edges:
        if u not in visited:
            postorder(u)
    visited.clear()
    supports = set()
    for root in reversed(order):
        if root in visited:
            continue
        visited.add(root)
        stack = [root]
        component = []
        while stack:
            u = stack.pop()
            component.append(u)
            for v in reverse[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)
        if len(component) > 1 or root in edges[root]:
            supports.add(tuple(sorted({speed for speed, _ in component})))
    return sorted(supports)


@cache
def subrace_witness(speeds, h):
    windows = feasible_intervals(speeds, h)
    if not windows:
        return None
    t = windows[0][0]
    assert all(min(v*t % 1, -v*t % 1) >= h for v in speeds)
    return t


def decision(speeds, q, h):
    supports = cycle_supports(meeting_graph(speeds, q, h))
    if not supports:
        return "acyclic", {}
    if speeds in supports:
        return "abstain", {}
    witnesses = {s: subrace_witness(s, h) for s in supports}
    if any(t is None for t in witnesses.values()):
        return "abstain", {}
    return "subraces", witnesses


def controls():
    rows = 0
    for k in (2, 3, 4):
        for speeds in combinations(range(1, 8), k):
            if gcd(*speeds) != 1:
                continue
            peak = physical_peak(speeds)
            high = peak + Fraction(1, 16 * speeds[-1]**2)
            assert not feasible_intervals(speeds, high)
            for h in (Fraction(1, k+1), high):
                for q in (*SETTINGS, lcm(*speeds)):
                    graph = meeting_graph(speeds, q, h)
                    formula = {(u, v) for u, children in graph.items() for v in children}
                    assert formula == projected_physical_edges(speeds, q, h)
                    if h == high:
                        assert decision(speeds, q, h)[0] == "abstain"
                if h <= Fraction(1, 2):
                    full = bool(feasible_intervals(speeds, h))
                    for v in speeds:
                        if not can_bridge(speeds, v, h):
                            reduced = tuple(u for u in speeds if u != v)
                            assert bool(feasible_intervals(reduced, h)) == full
            rows += 1
    for n in range(3, 13):
        speeds = tuple(range(1, n))
        peak = Fraction(1, n)
        eps = Fraction(1, 16 * speeds[-1]**2)
        for h in (peak-eps, peak, peak+eps):
            has_time = bool(feasible_intervals(speeds, h))
            assert has_time == (h <= peak)
            assert bool(cycle_supports(meeting_graph(speeds, lcm(*speeds), h))) != has_time
    for m in (2, 7, 100, 1000):
        speeds = (m, m+1)
        h = Fraction(1, 3)
        t = Fraction(1, 2*m+1)
        assert min(min(v*t % 1, -v*t % 1) for v in speeds) == m*t >= h
        for q in SETTINGS:
            if 3*gcd(m, q)*gcd(m+1, q) < 2*m+1:
                graph = meeting_graph(speeds, q, h)
                assert (m+1, 0) in graph[m, 0] and (m, 0) in graph[m+1, 0]
                assert decision(speeds, q, h)[0] == "abstain"
    return rows


def panel(n):
    population = [s for s in combinations(range(1, 2*n+4), n-1)
                  if s[-1] > 2*n and gcd(*s) == 1
                  and all(any(v % d == 0 for v in s) for d in range(2, n+1))]
    return Random(29117000+n).sample(population, 128)


def can_bridge(speeds, v, h):
    """Can any meeting of v receive a strict handoff and pass one onwards?"""
    if not 0 < h <= Fraction(1, 2):
        raise ValueError("This removal test requires a target in (0, 1/2].")
    for k in range(v):
        left = right = False
        for u in speeds:
            if u == v:
                continue
            limit = h.numerator * (u + v)
            left |= h.denominator * (u*k % v or v) < limit
            right |= h.denominator * (-u*k % v or v) < limit
        if left and right:
            return True
    return False


def removal_controls():
    for n in (*range(5, 61), 1000):
        core = sorted([*range(1, 2*n-2, 3), *range(2, n-2, 3)])[:n-2]
        assert len(core) == n-2 and 3 not in core
        speeds = tuple(sorted([*core, 3]))
        h = Fraction(1, n)
        t = Fraction(n+1, 3*n)
        assert not can_bridge(speeds, 3, h)
        assert all(min(v*t % 1, -v*t % 1) >= h for v in speeds)
        assert all(min(v % 3, -v % 3) == 1 for v in core)


def nine_runner_limit():
    speeds = (2, 8, 9, 17, 18, 19, 20, 21)
    period = lcm(*speeds)
    divisors = sorted({q for f in range(1, isqrt(period)+1) if period % f == 0
                      for q in (f, period//f)})
    passing = []
    for q in divisors:
        kind, _ = decision(speeds, q, Fraction(1, 9))
        if kind != "abstain":
            passing.append([q, sum(gcd(v, q) for v in speeds), kind])
    return dict(speeds=speeds, period=period, settings_tested=len(divisors),
                full_states=sum(speeds), passing=passing)


def main():
    output = {"small_controls": controls(), "settings": SETTINGS, "panels": {}}
    removal_controls()
    output["exploratory_nine_runner_limit"] = nine_runner_limit()
    prior = HERE.parents[1] / "answer-transfer/select-interval/large-clock/replay.py"
    jumps = run_path(str(prior))["jumps"]
    for n in (7, 8, 9):
        h = Fraction(1, n)
        total = {q: dict(acyclic=0, subraces=0, abstain=0, beyond_old_bound=0) for q in SETTINGS}
        old_hits = 0
        removal_hits = removal_only = 0
        jump_hits = graph_only = both_miss = 0
        examples = {}
        for speeds in panel(n):
            m, b = counts(speeds, n)
            old_hits += int(b < m)
            previous = False
            for q in SETTINGS:
                result, witnesses = decision(speeds, q, h)
                passed = result != "abstain"
                assert not previous or passed
                previous = passed
                total[q][result] += 1
                total[q]["beyond_old_bound"] += int(passed and b >= m)
                if result == "subraces" and "subraces" not in examples:
                    examples["subraces"] = dict(speeds=speeds, q=q, proper_supports=[
                        [s, str(t)] for s, t in witnesses.items()])
                if q == SETTINGS[-1] and not passed and "abstain" not in examples:
                    examples["abstain"] = dict(speeds=speeds, q=q)
            removable = next((v for v in speeds if not can_bridge(speeds, v, h)), None)
            if removable is not None:
                smaller = tuple(v for v in speeds if v != removable)
                assert subrace_witness(smaller, h) is not None
                removal_hits += 1
                removal_only += int(not passed)
            full_windows = feasible_intervals(speeds, h)
            assert full_windows
            jump = jumps(speeds, n)
            if jump is not None:
                assert jump[1] == full_windows[0][0]
                jump_hits += 1
            elif passed:
                graph_only += 1
            else:
                both_miss += 1
                examples.setdefault("both_miss", dict(speeds=speeds, first=str(full_windows[0][0])))
        output["panels"][n] = dict(rows=128, old_hits=old_hits, by_q=total, examples=examples,
                                   exploratory_removal=removal_hits,
                                   removal_beyond_q420=removal_only,
                                   exploratory_jumps=dict(hits=jump_hits, graph_only=graph_only,
                                                          both_miss=both_miss))
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
