"""Exact examples for the roundtable's independent reachability review."""
from fractions import Fraction
from itertools import combinations
from math import gcd


def gap(speed, time):
    return min(speed * time % 1, -speed * time % 1)


def pair_peak(a, b, witness):
    tick = Fraction(int(a * witness) + int(b * witness) + 1, a + b)
    return tick, min(gap(a, tick), gap(b, tick))


def main():
    speeds = range(1, 7)
    witness = Fraction(1, 7)
    assert min(gap(d, witness) for d in speeds) == witness
    tick, height = pair_peak(1, 2, witness)
    assert tick == height == Fraction(1, 3)
    assert [d for d in speeds if gap(d, tick) < witness] == [3, 6]
    assert pair_peak(1, 3, witness) == (Fraction(1, 4), Fraction(1, 4))
    assert pair_peak(1, 6, witness) == (witness, witness)
    assert pair_peak(2, 3, witness)[1] == Fraction(2, 5) > height

    q = 21
    units = {j for j in range(1, (q + 1) // 2) if gcd(j, q) == 1}
    speeds = (1, 2, 3, 18)
    blocked = {
        d: {j for j in units if gap(d, Fraction(j, q)) < Fraction(1, 5)}
        for d in speeds
    }
    assert blocked == {1: {1, 2, 4}, 2: {1, 2, 10}, 3: {1, 8}, 18: {1, 8}}
    owners = (1, 2, 3)
    total = sum(len(blocked[d]) for d in owners)
    largest_overlap = max(len(blocked[a] & blocked[b]) for a, b in combinations(owners, 2))
    two_overlaps = sum(len(blocked[1] & blocked[b]) for b in (2, 3))
    assert total - largest_overlap == len(units) == 6
    assert total - two_overlaps == 5
    assert units.difference(*blocked.values()) == {5}
    assert [gap(d, Fraction(5, 21)) for d in speeds] == [
        Fraction(k, 21) for k in (5, 10, 6, 6)
    ]
    print("Verified both simultaneous blockers, the pair heights, and the surviving 5/21.")


if __name__ == "__main__":
    main()
