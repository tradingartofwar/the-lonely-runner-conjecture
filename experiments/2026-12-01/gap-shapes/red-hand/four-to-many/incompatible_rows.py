"""Replay the 680 incompatible old rows for a 17-hand clock. Python 3.9+.

Keep this script next to newcomer_red.py and tight_replay.py.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from newcomer_red import grid_verifier
from tight_replay import base_windows, direct


def clearance(t, speeds):
    return min(min((d * t) % 1, (-d * t) % 1) for d in speeds)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    n = 17
    magnitudes = set(range(1, n + 1))
    grid_check = grid_verifier(n, 512)
    denominator_counts = Counter()
    certified = direct_leaves = 0
    for holes in combinations(sorted(magnitudes), 3):
        old = tuple(sorted(magnitudes.difference(holes)))
        assert grid_check(old)
        direct_leaves += direct(old, base_windows(old, n), n, 2, 1)
        certified += 1
        available = sum(all(v % d for v in old) for d in range(2, n + 1))
        denominator_counts[available] += 1
    assert certified == comb(n, 3)
    assert denominator_counts == {0: 56, 1: 231, 2: 284, 3: 109}
    first = (*range(1, 15), 16, 17)
    second = (*range(1, 14), 15, 16, 17)
    assert clearance(Fraction(1, 15), first) == Fraction(1, 15)
    assert clearance(Fraction(1, 14), second) == Fraction(1, 14)
    assert set(first) | set(second) == magnitudes
    assert not base_windows(magnitudes, n)
    print(f"Certified {certified} rows, {comb(certified, 2)} incompatible pairs, "
          f"{direct_leaves} finite last-speed checks in independent replay.")
    print("Count by number of available denominators:", sorted(denominator_counts.items()))


if __name__ == "__main__":
    main()
