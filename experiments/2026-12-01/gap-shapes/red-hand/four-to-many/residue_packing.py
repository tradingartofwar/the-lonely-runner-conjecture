"""Independent replay for the N=17, [1,27] point structure. Python 3.10+.

Place beside shared_time_cover.py. This program checks a stronger witness
restriction on the same 3,047 previously required finite entrant pairs.
"""
from fractions import Fraction
from itertools import combinations
from math import comb

from shared_time_cover import (CENTERS, blocker_groups, covers, has_disjoint_sets,
                               safe_centers)

N = 17
MAX = 27
# Each row meets every allowed nonempty blocker set of size one or two.
PAIR_COVERS = {
    (29, 68): (1, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16),
    (31, 32): (1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17),
    (31, 58): (1, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17),
}


def minimal_rows(masks):
    rows = []
    for mask in sorted(set(masks), key=int.bit_count):
        if not any((mask & sub) == sub for sub in rows):
            rows.append(mask)
    return tuple(rows)


def enough(masks, target):
    rows = minimal_rows(masks)
    return 0 in rows or has_disjoint_sets(rows, target)


def check_terminal_pairs():
    small_centers = sum(1 << i for i, (_, d) in enumerate(CENTERS) if d <= 60)
    small_groups = [(mask, where) for mask, where in blocker_groups(MAX, 0)
                    if mask.bit_count() <= 2]
    failed = []
    total = 0
    for a in range(1, 185):
        scale = next(s for s in (600, 800, 1000) if covers(MAX, 14, (a,), s))
        for b in range(a + 1, (2 * scale + N - 1) // N):
            total += 1
            usable = safe_centers(a, 0) & safe_centers(b, 0) & small_centers
            if not enough((mask for mask, where in small_groups if where & usable), 15):
                failed.append((a, b))
    assert total == 3047 and set(failed) == set(PAIR_COVERS)
    print(f"15 disjoint sets of size at most two on the denominator-60 menu: {total-len(failed)}/{total}")


def exact_masks(fixed):
    """Partition the whole half-period into cells with constant status and all endpoints."""
    radius = Fraction(1, N)
    end = Fraction(1, 2)
    events = {Fraction(0), end}
    for speed in (*range(1, MAX + 1), *fixed):
        for lap in range(speed // 2 + 2):
            for offset in (-radius, radius):
                t = (lap + offset) / speed
                if 0 < t < end:
                    events.add(t)
    edges = sorted(events)
    probes = events | {(a + b) / 2 for a, b in zip(edges, edges[1:])}
    masks = set()
    for time in probes:
        p, d = time.as_integer_ratio()

        def bad(v):
            return N * min(v*p % d, -v*p % d) < d

        if not any(bad(v) for v in fixed):
            masks.add(sum(1 << (v - 1) for v in range(1, MAX + 1) if bad(v)))
    return masks


def check_obstructions():
    for pair, old in PAIR_COVERS.items():
        possible = exact_masks(pair)
        small = [m for m in possible if m.bit_count() <= 2]
        cover = sum(1 << (v - 1) for v in old)
        assert len(set(old)) == 14 and all(m & cover for m in small)
        assert enough(small, 14)
        triples = [m for m in possible if m.bit_count() <= 3]
        assert enough(triples, 15)
        print(pair, "graph maximum 14; a size-at-most-three witness exists for 15")


def check_prime_bound():
    """Count failing old selections from the signs/pairs of residues at prime 31."""
    p = 31
    buckets = [sum(1 for v in range(1, MAX+1) if min(v % p, -v % p) == r)
               for r in range(1, (p+1)//2)]
    assert buckets == [1]*3 + [2]*12
    worst = 0
    for i, j in combinations(range(15), 2):
        # The supplied buckets need no further old speed; all others require at least one.
        coefficients = [1] + [0]*14
        for r, size in enumerate(buckets):
            following = [0]*15
            for old_count, ways in enumerate(coefficients):
                for choose in range(0 if r in (i,j) else 1, size+1):
                    if old_count + choose <= 14:
                        following[old_count+choose] += ways*comb(size,choose)
            coefficients = following
        worst = max(worst,coefficients[14])
    assert worst == 32768
    print("Single-prime guaranteed rows:", comb(MAX,14) - worst, "of", comb(MAX,14))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check_terminal_pairs()
    check_obstructions()
    check_prime_bound()
