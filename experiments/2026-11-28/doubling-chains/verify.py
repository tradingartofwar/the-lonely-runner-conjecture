"""Exact duration bounds for three doubling chains and 17 moving speeds."""

from fractions import Fraction
from itertools import accumulate, combinations_with_replacement
from math import gcd


# Each minimum is attained at the displayed pair of coprime scales.
OVERLAPS = {
    1: (Fraction(1, 153), (1, 17)),
    2: (Fraction(1, 78), (2, 13)),
    3: (Fraction(1, 36), (4, 11)),
    4: (Fraction(23, 468), (2, 13)),
    5: (Fraction(97, 1248), (2, 13)),
    6: (Fraction(277, 2496), (2, 13)),
}


def blocked_measures():
    # Number of paths in the 18-cell doubling partition that avoid cells 0 and 17.
    paths = [int(1 <= i <= 16) for i in range(18)]
    measures = {}
    for length in range(1, 18):
        measures[length] = 1 - Fraction(sum(paths), 18 * 2 ** (length - 1))
        paths = [paths[2*i % 18] + paths[(2*i+1) % 18] if 1 <= i <= 16 else 0
                 for i in range(18)]
    return measures


def blocked_runs(length):
    # All endpoints lie on this grid. Test a midpoint of each elementary cell.
    size = 18 * 2 ** (length - 1)
    cells = []
    for h in range(size):
        blocked = False
        phase = 2*h + 1  # midpoint numerator, denominator 2*size
        for _ in range(length):
            if 18 * min(phase, 2*size-phase) < 2*size:
                blocked = True
                break
            phase = 2 * phase % (2*size)
        cells.append(blocked)
    starts = [i for i in range(size) if cells[i] and (i == 0 or not cells[i-1])]
    ends = [i+1 for i in range(size) if cells[i] and (i == size-1 or not cells[i+1])]
    return size, list(zip(starts, ends))


def grid_counts(size, runs, scale):
    """Counts on a shifted scale-point grid as the shift traverses the size cells."""
    changes = [0] * (size + 1)
    initial = 0
    for left, right in runs:
        # ceil((scale*endpoint - u*size)/size) drops at the endpoint's remainder.
        # Taking right minus left counts grid points in a half-open interval.
        left_whole, left_rem = divmod(scale * left, size)
        right_whole, right_rem = divmod(scale * right, size)
        initial += right_whole - left_whole
        changes[left_rem] += 1
        changes[right_rem] -= 1
    changes[0] += initial
    return list(accumulate(changes[:-1]))


def physical_union(speeds):
    """Independent endpoint sweep. Return the measure blocked by at least one speed."""
    changes = {}
    for speed in speeds:
        for k in range(speed + 1):
            left = max(Fraction(0), Fraction(18*k-1, 18*speed))
            right = min(Fraction(1), Fraction(18*k+1, 18*speed))
            changes[left] = changes.get(left, 0) + 1
            changes[right] = changes.get(right, 0) - 1
    previous = Fraction(0)
    active = 0
    blocked = Fraction(0)
    for endpoint, change in sorted(changes.items()):
        if active:
            blocked += endpoint - previous
        previous, active = endpoint, active + change
    return blocked


def chain(scale, length):
    return [scale * 2**j for j in range(length)]


def verify_overlaps(measures):
    for length, (target, sharp_pair) in OVERLAPS.items():
        size, runs = blocked_runs(length)
        density = measures[length]
        assert density == Fraction(sum(r-l for l, r in runs), size)
        # The first and last runs join across zero on the circle.
        components = len(runs) - 1
        assert runs[0][0] == 0 and runs[-1][1] == size
        assert density * (density - Fraction(components, 401)) > target
        counts = {}
        for scale in range(1, 401):
            row = grid_counts(size, runs, scale)
            assert sum(row) == scale * size * density and min(row) >= 0
            if density * min(row) < scale * target:
                counts[scale] = row
        tested = 0
        for a, b in combinations_with_replacement(counts, 2):
            if gcd(a, b) == 1:
                matched = sum(x*y for x, y in zip(counts[a], counts[b]))
                assert Fraction(matched, size*a*b) >= target
                tested += 1
        # Direct union sweeps provide the intersection via inclusion-exclusion.
        a, b = sharp_pair
        union = physical_union(chain(a, length) + chain(b, length))
        assert 2*density - union == target
        print(f"length {length}: sharp overlap {target}, scales {sharp_pair}, "
              f"{tested} coprime pairs required exact comparison")


def lower_bound(parts, measures):
    # Anchor the union bound at the longest block and charge each other block
    # only for the times it excludes outside that anchor.
    overlap = sum(OVERLAPS[min(6, length)][0] for length in parts[:-1])
    return 1 - sum(measures[length] for length in parts) + overlap


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    measures = blocked_measures()
    verify_overlaps(measures)
    expected = {1: (1, Fraction(19751, 73728), (17,)),
                2: (8, Fraction(671, 4992), (8, 9)),
                3: (24, Fraction(991, 29952), (3, 4, 10))}
    for count, (expected_count, expected_bound, expected_parts) in expected.items():
        results = [(lower_bound(parts, measures), parts)
                   for parts in combinations_with_replacement(range(1, 18), count)
                   if sum(parts) == 17]
        assert len(results) == expected_count
        assert min(results) == (expected_bound, expected_parts)
        print(f"{count} chain(s): {len(results)} partitions, minimum {expected_bound} "
              f"at {expected_parts}")
    controls = [((3, 4, 10), (3, 5, 7)), ((5, 6, 6), (2, 3, 13)),
                ((3, 3, 3, 8), (3, 5, 7, 11))]
    assert lower_bound(controls[-1][0], measures) == Fraction(-5, 96)
    for parts, scales in controls:
        speeds = [v for scale, length in zip(scales, parts) for v in chain(scale, length)]
        assert len(set(speeds)) == 17
        union = physical_union(speeds)
        duration = 1 - union
        bound = lower_bound(parts, measures)
        assert duration > 0 and duration >= bound
        print(f"direct sweep {parts} at {scales}: safe duration {duration}, bound {bound}")


if __name__ == "__main__":
    main()
