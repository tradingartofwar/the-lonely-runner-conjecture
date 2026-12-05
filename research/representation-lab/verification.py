"""Countercheck each displayed row with the repository's rational checker."""
from fractions import Fraction
from math import ceil, floor

from lonely_runner.checker import ComputationLimitError, check, circular_distance, rational


def verify_local_cells(speeds, red, start, lo, hi, ruler, bounds):
    """For very large periods in speed units, test every local sign cell.

    Each constraint can change truth only at phase +ruler or -ruler.
    The reference distance at one midpoint therefore certifies each open cell.
    Checking the cuts themselves handles equality and instantaneous openings.
    """
    cuts = {lo, hi}
    for left, right in bounds:
        cuts.update((left, right))
    for speed in speeds:
        d = abs(speed - red)
        for phase in (ruler, -ruler):
            first = ceil(d * (start + lo) - phase)
            last = floor(d * (start + hi) - phase)
            cuts.update((k + phase) / d - start for k in range(first, last + 1))
    cuts = sorted(cuts)
    # Traverse in order so a row with many disjoint pieces is still cheap to look up.
    probes = sorted(cuts + [(a + b) / 2 for a, b in zip(cuts, cuts[1:])])
    index = 0
    for x in probes:
        while index < len(bounds) and bounds[index][1] < x:
            index += 1
        reported = index < len(bounds) and bounds[index][0] <= x
        safe = all(circular_distance((v - red) * (start + x)) >= ruler for v in speeds)
        if reported != safe:
            raise ArithmeticError(f"Local reference distance disagrees at shift {x}.")


def verify_rows(groups, red, start, lo, hi, labelled, common):
    red, start, lo, hi = map(rational, (red, start, lo, hi))
    groups = {name: tuple(map(rational, group)) for name, group in groups.items()}
    clock = tuple(v for group in groups.values() for v in group)
    ruler = Fraction(1, len(clock))
    rows = [(group, labelled[name]) for name, group in groups.items()]
    for group, windows in rows + [(clock, common)]:
        speeds = tuple(v for v in group if v != red)
        bounds = [(w.left, w.right) for w in windows]
        if not speeds:
            expected = [(lo, hi)]
        else:
            try:
                reference = check((red, *speeds), threshold=ruler, compute_maximum=False)
            except ComputationLimitError:
                verify_local_cells(speeds, red, start, lo, hi, ruler, bounds)
                continue
            period = rational(reference["period_original"])
            expected = []
            for k in range(floor((start + lo) / period), floor((start + hi) / period) + 1):
                origin = k * period - start
                for a, b in reference["intervals_original"]:
                    left = max(lo, origin + rational(a))
                    right = min(hi, origin + rational(b))
                    if left <= right:
                        expected.append((left, right))
        if expected != bounds:
            raise ArithmeticError(f"Reference interval mismatch for speeds {speeds}.")
