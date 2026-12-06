"""Exact checks for the signed-relation roundtable. Run with Python 3.9+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm


def gap(speeds, time):
    a, q = time.as_integer_ratio()
    return Fraction(min(min(a*v % q, -a*v % q) for v in speeds), q)


def edge_schedule(speeds, pivot):
    times = [Fraction(19*j + 1, 19*pivot) for j in range(pivot)]
    return [(t, gap(speeds, t)) for t in times]


def relation_histogram(speeds):
    # For each partial list, count signed sums by their value and support size.
    ways = Counter({(0, 0): 1})
    for v in speeds:
        extended = ways.copy()
        for (s, m), n in ways.items():
            extended[s + v, m + 1] += n
            extended[s - v, m + 1] += n
        ways = extended
    return [ways[0, m] for m in range(len(speeds) + 1)]


def check_controls():
    consecutive = tuple(range(1, 19))
    grid = tuple(sorted([19, 123, 161, 332] + [
        1 + 19*j for j in range(19) if j not in (0, 1, 2, 3, 6)]))
    for speeds, count in [(consecutive, 144), (grid, 24)]:
        triples = [(a, b, a+b) for a, b in combinations(speeds, 2) if a+b in speeds]
        assert 2*len(triples) == count
        if speeds == grid:
            assert all(19 in (a, b) for a, b, _ in triples)
            assert min(c for _, _, c in triples) == 96
    regular = edge_schedule(consecutive, 3)
    assert [t for t, g in regular if g >= Fraction(1, 19)] == [Fraction(13, 19)]
    repeated = edge_schedule(grid, 19)
    assert max(g for _, g in repeated) == Fraction(18, 361)
    sums = edge_schedule(grid, 96)
    wins = [t for t, g in sums if g >= Fraction(1, 19)]
    assert len(wins) == 16 and wins[0] == Fraction(5, 456)
    assert gap(grid, wins[0]) == Fraction(1, 19)
    assert gap(grid, Fraction(2, 25)) == Fraction(2, 25)
    print("Grid control: 0 of 19 labels clear with pivot 19; 16 of 96 with pivot 96.")


def check_same_relations():
    core = tuple(range(1, 17))
    # For L > 1 + sum(core), every relation has opposite last coefficients.
    hist = relation_histogram(core+(169, 170))
    assert sum(core) == 136 and hist == relation_histogram(core+(171, 172))
    coeffs = [(-1)**m * n * 2**(18-m) for m, n in enumerate(hist)]
    constant = sum(coeffs)
    slope = sum((2*m - 18)*c for m, c in enumerate(coeffs))
    assert (constant, slope) == (2272, -177168)
    assert constant + slope*Fraction(9, 361) < 0
    assert gap(core+(169, 170), Fraction(1, 19)) == Fraction(1, 19)
    assert gap(core+(171, 172), Fraction(1, 19)) == 0
    assert gap(core+(171, 172), Fraction(1, 18)) == Fraction(1, 18)
    last = lcm(*range(2, 41))
    assert last >= 306 and all(last % q == 0 for q in range(2, 41))
    t = Fraction(1, 18) + Fraction(1, 19*last)
    assert gap(core+(last, last+1), t) == Fraction(1, 19)
    print("Identical labelled relations; weighted coefficients:", constant, slope)


if __name__ == "__main__":
    check_controls()
    check_same_relations()
