"""Exact census of nine-opponent races requiring three mutes below one third."""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from census import Grid


def partitions(speeds):
    # Include the least unassigned speed in each successive trio.
    for two in combinations(speeds[1:], 2):
        first = (speeds[0], *two)
        rest = [v for v in speeds if v not in first]
        for another_two in combinations(rest[1:], 2):
            second = (rest[0], *another_two)
            yield (first, second, tuple(v for v in rest if v not in second))


def candidates(grid, bound):
    """Enumerate all local and doubled-time patterns needed at a global protected peak."""
    for t in grid.levels[1:]:
        by_phase = defaultdict(list)
        for v in range(1, bound + 1):
            by_phase[v*t % 1].append(v)
        for c, rising in by_phase.items():
            falling = by_phase.get(1-c, ())
            if not 0 < c < F(1, 3) or min(len(rising), len(falling)) < 3:
                continue
            other = []
            for x, speeds in by_phase.items():
                y = 2*x % 1
                if min(x, 1-x) > c and min(y, 1-y) <= c:
                    other.extend(speeds)
            if len(other) >= 3:
                groups = (combinations(group, 3) for group in (rising, falling, other))
                for a, b, d in product(*groups):
                    yield tuple(sorted(a + b + d)), c


def census(bound):
    grid = Grid(bound)
    level = {c: i for i, c in enumerate(grid.levels)}
    times = (1 << len(grid.levels)) - 1
    trio_peak = cache(grid.best)
    seen = set()
    qualified = {}
    for speeds, c in candidates(grid, bound):
        candidate = (speeds, c)
        if candidate in seen:
            continue
        seen.add(candidate)
        i = level[c]
        # Above C at a grid time implies at least the next grid height there.
        # Count whether >=3 opponents are at or below C, simultaneously for every time.
        one = two = three = 0
        for v in speeds:
            close = times ^ grid.masks[v][i+1]
            three |= two & close
            two |= one & close
            one |= close
        if three != times:
            continue
        caps = {s for s in combinations(speeds, 3) if trio_peak(s) <= i}
        good = [p for p in partitions(speeds) if all(group in caps for group in p)]
        assert speeds not in qualified
        qualified[speeds] = (c, len(caps), len(good))
    return len(seen), qualified


def run(bound):
    candidates_tested, cases = census(bound)
    with (HERE / f"lineups-{bound}.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["speeds", "peak", "covering_trios", "partitions"])
        for s in sorted(cases, key=lambda v: (max(v), v)):
            writer.writerow([" ".join(map(str, s)), *cases[s]])
    print("box", bound, "lineups", comb(bound, 9), "distinct lineup-height candidates", candidates_tested)
    print("qualified", len(cases), "partitionable", sum(n > 0 for _, _, n in cases.values()))
    failures = sorted((s for s, (_, _, n) in cases.items() if n == 0), key=lambda s: (max(s), s))
    if failures:
        s = failures[0]
        c = cases[s][0]
        controls = sorted((w for w, (p, _, n) in cases.items() if p == c and n and len(set(w) & set(s)) == 8),
                          key=lambda w: (abs(sum(s)-sum(w)), max(w), w))
        print("first", s, cases[s], "closest one-change partitioned control", controls[:1])
    return cases


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("bound", nargs="?", type=int, default=25)
    run(parser.parse_args().bound)

