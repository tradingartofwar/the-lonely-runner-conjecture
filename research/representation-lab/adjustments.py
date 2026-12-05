"""Closed time-adjustment windows for grouped, common-start rational clocks."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, floor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lonely_runner.checker import ComputationLimitError, MAX_INTERVALS, rational
from verification import verify_rows


@dataclass(frozen=True)
class Window:
    left: Fraction
    right: Fraction
    opens: tuple    # Speeds that would fail immediately to the left.
    closes: tuple   # Speeds that would fail immediately to the right.


def intersect_rows(rows, limits):
    """Sweep closed intervals. Count arrivals before departures at a shared edge."""
    events = defaultdict(lambda: [0, 0])
    if not rows:
        return [limits]
    for row in rows:
        for left, right in row:
            events[left][0] += 1
            events[right][1] += 1
    result = []
    needed = len(rows)
    active = 0
    for x, (arrivals, departures) in sorted(events.items()):
        at_point = active + arrivals
        if active < needed and at_point == needed:
            start = x
        active = at_point - departures
        if at_point == needed and active < needed:
            result.append((start, x))
    return result


def turn_range(speed, start, limits, ruler):
    """Only laps whose safe arc touches the requested absolute time range."""
    lo, hi = limits
    first = ceil(speed * (start + lo) - 1 + ruler)
    last = floor(speed * (start + hi) - ruler)
    return first, last


def describe(intervals, speeds, red, start, ruler):
    def owners(x, phase):
        return tuple(v for v in speeds if (abs(v - red) * (start + x)) % 1 == phase)

    return [Window(a, b, owners(a, ruler), owners(b, 1 - ruler))
            for a, b in intervals]


def adjustments(groups, red, start, lo, hi):
    """Map group names to rows of windows, and return their common row.

    Groups partition the whole clock, including red once. Bounds are signed
    adjustments in original time units. Each group uses the full clock's ruler.
    """
    red, start, lo, hi = map(rational, (red, start, lo, hi))
    if lo > hi:
        raise ValueError("Adjustment bounds must be in increasing order.")
    groups = {name: tuple(map(rational, members)) for name, members in groups.items()}
    speeds = tuple(v for members in groups.values() for v in members)
    if len(speeds) < 2 or len(set(speeds)) != len(speeds) or red not in speeds:
        raise ValueError("Supply at least two distinct speeds, including red exactly once.")
    if any(not members for members in groups.values()):
        raise ValueError("Each named group must contain at least one hand.")
    ruler = Fraction(1, len(speeds))
    opponents = tuple(v for v in speeds if v != red)
    laps = {v: turn_range(abs(v - red), start, (lo, hi), ruler) for v in opponents}
    if sum(max(0, b - a + 1) for a, b in laps.values()) > MAX_INTERVALS:
        raise ComputationLimitError("Local lap limit exceeded. Choose a shorter adjustment range.")

    def hand_row(v):
        d = abs(v - red)
        first, last = laps[v]
        return [(max(lo, (k + ruler) / d - start),
                 min(hi, (k + 1 - ruler) / d - start)) for k in range(first, last + 1)]

    group_rows = []
    labelled = {}
    for name, members in groups.items():
        others = tuple(v for v in members if v != red)
        row = intersect_rows([hand_row(v) for v in others], (lo, hi))
        group_rows.append(row)
        labelled[name] = describe(row, others, red, start, ruler)
    common = intersect_rows(group_rows, (lo, hi))
    return labelled, describe(common, opponents, red, start, ruler)


def print_rows(groups, red, start, lo, hi):
    labelled, common = adjustments(groups, red, start, lo, hi)
    verify_rows(groups, red, start, lo, hi, labelled, common)
    print(f"red {red}, start {start}, ruler 1/{sum(map(len, groups.values()))}, shifts [{lo}, {hi}]")
    for name, row in [*labelled.items(), ("All groups together", common)]:
        print(name)
        if not row:
            print("  no opening in range")
        for window in row:
            left = [str(v) for v in window.opens]
            right = [str(v) for v in window.closes]
            if window.left == rational(lo):
                left.append("range start")
            if window.right == rational(hi):
                right.append("range end")
            shape = (f"instant {window.left}" if window.left == window.right
                     else f"[{window.left}, {window.right}]")
            print(f"  {shape}   opens: {', '.join(left)}   closes: {', '.join(right)}")

    print("All rows verified with the repository exact checker.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", action="append", required=True, metavar="NAME=V1,V2,...")
    for arg in ("red", "start", "lo", "hi"):
        parser.add_argument("--" + arg, required=True, type=rational)
    args = parser.parse_args()
    groups = {}
    try:
        for spec in args.group:
            name, speeds = spec.split("=", 1)
            if not name.strip() or name in groups:
                raise ValueError("Give every group a distinct nonempty name.")
            groups[name] = speeds.split(",")
        print_rows(groups, args.red, args.start, args.lo, args.hi)
    except ValueError as exc:
        parser.error(str(exc))
