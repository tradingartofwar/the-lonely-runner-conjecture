"""Certify unequal-chain overlaps and all four-chain partitions of 17 speeds."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import ceil, gcd

from verify import (OVERLAPS, blocked_measures, blocked_runs, chain, grid_counts,
                    physical_union)


# Witness scales in order of increasing chain length. Their direct physical
# overlap is first measured, then certified as a lower bound for all scales.
ATTAINING_SCALES = {
    (1, 2): (15, 1), (1, 3): (13, 1), (1, 4): (11, 1),
    (1, 5): (14, 1), (1, 6): (14, 1), (2, 3): (13, 2),
    (2, 4): (11, 2), (2, 5): (7, 1), (2, 6): (14, 1),
    (3, 4): (9, 2), (3, 5): (7, 1), (3, 6): (7, 1),
    (4, 5): (13, 2), (4, 6): (13, 1), (5, 6): (13, 2),
}
for length, (_, scales) in OVERLAPS.items():
    ATTAINING_SCALES[length, length] = scales


@lru_cache(maxsize=None)
def occupancy(length, scale):
    size, runs = blocked_runs(length)
    return grid_counts(size, runs, scale)


def exceptional_grids(length, density, other_density, target):
    """All shift-grid sizes still capable of violating the proposed lower bound."""
    size, runs = blocked_runs(length)
    components = len(runs) - 1  # the first and last meet across zero
    gap = density * other_density - target
    assert gap > 0
    cutoff = ceil(components * other_density / gap)
    assert other_density * (density - Fraction(components, cutoff)) >= target
    exceptional = {}
    for scale in range(1, cutoff):
        row = occupancy(length, scale)
        assert sum(row) == scale * size * density
        if other_density * min(row) < scale * target:
            exceptional[scale] = row
    return exceptional


def certify_pair(short, long, scales, measures):
    a, b = scales
    target = (measures[short] + measures[long] -
              physical_union(chain(a, short) + chain(b, long)))
    small_size = 18 * 2**(short-1)
    large_size = 18 * 2**(long-1)
    factor = large_size // small_size
    # The short chain sees a b-point grid; the long chain sees an a-point grid.
    short_rows = exceptional_grids(short, measures[short], measures[long], target)
    long_rows = exceptional_grids(long, measures[long], measures[short], target)
    tested = 0
    for a, row in long_rows.items():
        # Align the long chain's fine cells with the short chain's coarse cells.
        coarse_sums = [sum(row[i:i+factor]) for i in range(0, large_size, factor)]
        for b, other in short_rows.items():
            if gcd(a, b) == 1:
                product_sum = sum(x*y for x, y in zip(coarse_sums, other))
                assert Fraction(product_sum, large_size*a*b) >= target
                tested += 1
    # Check the actual integrals, not only the lower bounds, at two other ratios.
    for a, b in ((3, 8), (11, 5)):
        short_row = occupancy(short, b)
        long_row = occupancy(long, a)
        dot = sum(short_row[i // factor] * y for i, y in enumerate(long_row))
        direct = measures[short] + measures[long] - physical_union(
            chain(a, short) + chain(b, long))
        assert Fraction(dot, large_size*a*b) == direct
    if short == long:
        assert target == OVERLAPS[short][0]
    print(f"lengths {short},{long}: overlap {target} at scales {scales}; "
          f"{tested} ordered coprime exceptions checked")
    return target


def good_duration_bound(parts, measures, overlaps):
    anchor = min(parts[-1], 6)
    savings = sum(overlaps[min(part, 6), anchor] for part in parts[:-1])
    return 1 - sum(measures[part] for part in parts) + savings


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    measures = blocked_measures()
    overlaps = {pair: certify_pair(*pair, scales, measures)
                for pair, scales in sorted(ATTAINING_SCALES.items())}
    assert len(overlaps) == 21
    expected = {
        1: (1, 1, Fraction(19751, 73728), (17,)),
        2: (8, 8, Fraction(671, 4992), (8, 9)),
        3: (24, 24, Fraction(8699, 104832), (3, 5, 9)),
        4: (39, 39, Fraction(19, 1248), (4, 4, 4, 5)),
        5: (47, 1, Fraction(-12035, 185328), (2, 3, 4, 4, 4)),
    }
    for number, (total, positive, worst, lengths) in expected.items():
        bounds = [(good_duration_bound(p, measures, overlaps), p)
                  for p in combinations_with_replacement(range(1, 18), number)
                  if sum(p) == 17]
        assert len(bounds) == total and sum(v > 0 for v, _ in bounds) == positive
        assert min(bounds) == (worst, lengths)
        print(f"{number} chain(s): {positive}/{total} positive, minimum {worst} at {lengths}")
    assert good_duration_bound((3, 3, 3, 8), measures, overlaps) == Fraction(3, 112)
    for parts, scales in [((4, 4, 4, 5), (2, 3, 7, 13)),
                          ((3, 3, 3, 8), (3, 5, 7, 11)),
                          ((2, 3, 4, 4, 4), (2, 3, 5, 7, 13))]:
        speeds = [v for length, scale in zip(parts, scales) for v in chain(scale, length)]
        assert len(set(speeds)) == 17
        actual = 1 - physical_union(speeds)
        bound = good_duration_bound(parts, measures, overlaps)
        assert actual > 0 and actual >= bound
        print(f"direct sweep {parts} at {scales}: good duration {actual}, bound {bound}")


if __name__ == "__main__":
    main()
