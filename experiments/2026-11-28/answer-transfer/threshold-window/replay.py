"""Audit exact threshold windows after a meeting-endpoint prediction."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
from random import Random
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from lonely_runner.checker import circular_distance, feasible_intervals


def cells(speeds):
    owners = {}
    for speed in sorted(speeds):
        for lap in range(speed + 1):
            owners.setdefault(Q(lap, speed), speed)
    events = sorted(owners)
    for left, right in zip(events, events[1:]):
        u, v = owners[left], owners[right]
        forecast = (u * left + v * right) / (u + v)
        yield left, right, forecast


def bounds(speeds, left, delta):
    starts, ends = [], []
    for speed in speeds:
        lap = int(speed * left)
        starts.append(((lap + delta) / speed, speed))
        ends.append(((lap + 1 - delta) / speed, speed))
    return max(starts), min(ends)


def gap(speeds, t):
    return min(circular_distance(v*t) for v in speeds)


def check_race(speeds):
    delta = Q(1, len(speeds) + 1)
    reference_windows = feasible_intervals(speeds, delta)
    observed = []
    counts = Counter()
    for left, right, forecast in cells(speeds):
        counts["cells"] += 1
        assert left < forecast < right
        (start, opener), (end, closer) = bounds(speeds, left, delta)
        if start > end:
            counts["empty_cells"] += 1
            # The two named runners suffice to reject this cell.
            cert_start, cert_end = bounds({opener, closer}, left, delta)
            assert cert_start[0] > cert_end[0]
            continue
        assert left < start <= end < right
        observed.append((start, end))
        counts["feasible_cells"] += 1
        if start == end:
            counts["singleton_windows"] += 1
        repaired = min(max(forecast, start), end)
        assert gap(speeds, repaired) >= delta
        if gap(speeds, forecast) >= delta:
            counts["endpoint_passes"] += 1
            assert forecast == repaired
        else:
            counts["rescued_cells"] += 1
            assert repaired in (start, end)
    assert tuple(observed) == reference_windows, speeds
    counts["endpoint_lineup_passes"] = int(counts["endpoint_passes"] > 0)
    counts["full_lineup_passes"] = int(bool(observed))
    return counts


def selected_races():
    rng = Random(28112026)
    seen = set()
    while len(seen) < 256:
        speeds = tuple(sorted(rng.sample(range(1, 41), 8)))
        if speeds[-1] <= 16 or gcd(*speeds) != 1 or speeds in seen:
            continue
        seen.add(speeds)
        yield speeds


def worked_examples():
    for speeds, cell, expected in [
        ((1, 2, 3, 13), (Q(3, 13), Q(4, 13)), (Q(16, 65), Q(4, 15))),
        ((1, 3, 4, 5, 9), (Q(1, 9), Q(1, 5)), (Q(1, 6), Q(1, 6))),
        ((2, 17, 25, 26), (Q(2, 25), Q(3, 26)), (Q(1, 10), Q(9, 85))),
    ]:
        left, right = cell
        delta = Q(1, len(speeds) + 1)
        (start, _), (end, _) = bounds(speeds, left, delta)
        assert (start, end) == expected and left < start <= end < right
        assert expected in feasible_intervals(speeds, delta)
        print(speeds, f"[{start}, {end}]")
    speeds = (3, 8, 17, 27)
    left = Q(7, 27)
    start, end = bounds(speeds, left, Q(1, 5))
    assert start == (Q(11, 40), 8) and end == (Q(4, 15), 3)
    assert gap((8, 17, 27), Q(11, 40)) >= Q(1, 5)
    assert gap((3, 17, 27), Q(4, 15)) >= Q(1, 5)
    print(speeds, "incompatible deadlines, separation", start[0]-end[0])


if __name__ == "__main__":
    worked_examples()
    totals = Counter()
    for velocities in selected_races():
        totals.update(check_race(velocities))
    print(json.dumps(totals, sort_keys=True, indent=2))
