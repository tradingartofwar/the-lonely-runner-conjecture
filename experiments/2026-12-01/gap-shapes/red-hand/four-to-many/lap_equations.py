"""Exact lap equations for a common-start stationary observer and integer old speeds.

N counts all hands after addition. Each returned proof is a weighted sum of
short identities: all window variables cancel and one unit of winding remains.
Run this file with Python 3.9+ to reproduce the panels in LAP_EQUATIONS.md.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm


def old_windows(speeds, n):
    """Closed safe components on the half-period, in units of 1/scale."""
    speeds = sorted({abs(speed) for speed in speeds})
    if n < 3 or not speeds or speeds[0] == 0:
        raise ValueError("Expected N >= 3 and nonzero integer relative speeds.")
    scale = 2 * n * lcm(*speeds)
    boundaries = {0, scale // 2}
    for speed in speeds:
        period = scale // speed
        for lap in range(speed // 2 + 1):
            enter = lap * period + period // n
            leave = (lap + 1) * period - period // n
            boundaries.update(t for t in (enter, leave) if 0 < t < scale // 2)
    boundaries = sorted(boundaries)

    def safe(numerator, denominator):
        return all(n * min(speed*numerator % denominator, -speed*numerator % denominator)
                   >= denominator for speed in speeds)

    cells = [(a, b) for a, b in zip(boundaries, boundaries[1:])
             if safe(a+b, 2*scale)]
    cells.extend((a, a) for a in boundaries if safe(a, scale))
    merged = []
    for a, b in sorted(cells):
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    return merged, scale


def equations(windows, scale, budget):
    """At most two nonzero net coefficients, and cancelling pairs in a widest window."""
    width = max(b-a for a, b in windows)
    for cost in range(budget+1):
        padding = ((budget-cost)//2) * width

        def windings(terms):
            lo, hi = -padding, padding
            for index, coefficient in terms:
                a, b = windows[index]
                lo += min(coefficient*a, coefficient*b)
                hi += max(coefficient*a, coefficient*b)
            for winding in range(-((-lo)//scale), hi//scale+1):
                if terms or winding:
                    yield terms, winding

        if cost == 0:
            yield from windings(())
            continue
        for i in range(len(windows)):
            yield from windings(((i, cost),))
            for j in range(i):
                for m in range(1, cost):
                    for s in (cost-m, m-cost):
                        yield from windings(((i, m), (j, s)))


def subtract_multiple(dest, source, factor):
    for key, value in source.items():
        dest[key] = dest.get(key, 0) - factor*value
        if dest[key] == 0:
            del dest[key]


def winding_proof(speeds, n, budget=None):
    """Return windows, scale and proof, with None for an inconclusive search."""
    if budget is None:
        budget = n
    if not 1 <= budget <= n:
        raise ValueError("The relation length must be between one and N.")
    windows, scale = old_windows(speeds, n)
    pivots = {}
    if windows:
        for terms, winding in equations(windows, scale, budget):
            row = {i: Fraction(m) for i, m in terms}
            combination = {(terms, winding): Fraction(1)}
            target = Fraction(winding)
            while row:
                column = min(row)
                value = row[column]
                if column not in pivots:
                    pivots[column] = ({i: m/value for i, m in row.items()}, target/value,
                                      {k: m/value for k, m in combination.items()})
                    break
                pivot, rhs, weights = pivots[column]
                subtract_multiple(row, pivot, value)
                subtract_multiple(combination, weights, value)
                target -= value*rhs
            else:
                if target:
                    proof = [(terms_, wind_, weight/target)
                             for (terms_, wind_), weight in combination.items()]
                    return windows, scale, proof
    return windows, scale, None


def verify(speeds, n, windows, scale, proof):
    """Verify safe intervals, term budgets and the net contradiction independently."""
    if not proof:
        raise ValueError("A nonempty proof is required.")
    intervals = [(Fraction(a, scale), Fraction(b, scale)) for a, b in windows]
    for a, b in intervals:
        for speed in map(abs, speeds):
            lap = int(a*speed)
            assert Fraction(1,n) <= a*speed-lap <= b*speed-lap <= 1-Fraction(1,n)
    width = max(b-a for a, b in intervals)
    cancellations = Counter()
    net_winding = 0
    for terms, winding, weight in proof:
        used = sum(abs(m) for i, m in terms)
        assert used <= n and len({i for i, m in terms}) == len(terms)
        pad = ((n-used)//2)*width
        lo, hi = -pad, pad
        for i, m in terms:
            a, b = intervals[i]
            lo += min(m*a, m*b)
            hi += max(m*a, m*b)
            cancellations[i] += weight*m
        assert lo <= winding <= hi
        net_winding += weight*winding
    assert net_winding == 1 and not any(cancellations.values())


def score(cores, n):
    hits = total = 0
    for speeds in cores:
        total += 1
        windows, scale, proof = winding_proof(speeds, n)
        if proof:
            verify(speeds, n, windows, scale, proof)
            hits += 1
    return hits, total


def hashed_core(n, case):
    def key(speed):
        return sha256(f"compatible-laps-v1/{n}/{case}/{speed}".encode()).digest(), speed
    chosen = sorted(range(1,3*n+1), key=key)[:n-2]
    divisor = gcd(*chosen)
    return tuple(sorted(speed//divisor for speed in chosen))


if __name__ == '__main__':
    for n in range(4, 9):
        cores = (c for c in combinations(range(1,13), n-2) if gcd(*c) == 1)
        result = score(cores, n)
        print("dense panel", n, *result)
        assert result[0] == result[1]
    for n in (11, 17, 21, 31):
        result = score((hashed_core(n, i) for i in range(16)), n)
        print("hash panel", n, *result)
        assert result == (16,16)
    assert winding_proof((1,2,3,4), 6, budget=5)[2] is None
    for speeds, n in [((1,3,5),5), ((1,3,251),5), ((1,2,3,4),6)]:
        windows, scale, proof = winding_proof(speeds, n)
        verify(speeds, n, windows, scale, proof)
        print("control", n, speeds, "windows", len(windows), "equations", len(proof))
