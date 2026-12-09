"""Exhaust every six-speed lineup with a finite exact grid for full-period maxima."""
import csv
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
KINDS = ("one", "two", "three")


def write_rows(filename, rows, fields):
    with (HERE / filename).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


class Grid:
    def __init__(self, bound):
        # Reflection halves the period. A corner or opposite-slope crossing has
        # time denominator at most 2*bound. Its height has the same bound.
        self.levels = sorted({
            F(i, q) for q in range(1, 2 * bound + 1) for i in range(q // 2 + 1)
        })
        index = {value: i for i, value in enumerate(self.levels)}
        self.masks = []
        for speed in range(bound + 1):
            masks = [0] * len(self.levels)
            for i, t in enumerate(self.levels):
                phase = speed * t % 1
                masks[index[min(phase, 1-phase)]] |= 1 << i
            # masks[j] records every grid time at or above the jth height.
            for j in reversed(range(len(masks) - 1)):
                masks[j] |= masks[j + 1]
            self.masks.append(masks)

    def common(self, speeds, level):
        mask = self.masks[speeds[0]][level]
        for speed in speeds[1:]:
            mask &= self.masks[speed][level]
            if not mask:
                break
        return mask

    def best(self, speeds):
        low, high = 0, len(self.levels)
        while low + 1 < high:
            middle = (low + high) // 2
            if self.common(speeds, middle):
                low = middle
            else:
                high = middle
        return low


def mute_size(speeds, level, peak, survivor_best):
    if peak == F(1, 2):
        return "unimprovable"
    for count, name in enumerate(KINDS, start=1):
        if any(survivor_best(left) > level for left in combinations(speeds, len(speeds) - count)):
            return name
    raise AssertionError(("more than three mutes", speeds, peak))


def run(bound=24):
    grid = Grid(bound)
    survivor_best = cache(grid.best)
    totals = Counter()
    balanced = Counter()
    triples = []
    near = []
    for speeds in combinations(range(1, bound + 1), 6):
        level = grid.best(speeds)
        peak = grid.levels[level]
        mask = grid.common(speeds, level)
        t = grid.levels[(mask & -mask).bit_length() - 1]
        kind = mute_size(speeds, level, peak, survivor_best)
        totals[peak, kind] += 1
        eligible = sum(v % 3 == 0 for v in speeds) >= 3 and sum(v % 2 == 0 for v in speeds) >= 3
        if kind == "two" and eligible and F(1, 4) < peak < F(1, 3):
            near.append((max(speeds), speeds, peak, t))
        if kind == "three":
            times = [z for i, z in enumerate(grid.levels) if mask & (1 << i)]
            assert all(sorted(v*z % 1 for v in speeds) == [peak]*3 + [1-peak]*3 for z in times)
            assert peak.denominator % 2 == 1 and 2*peak.numerator + 1 == peak.denominator
            triples.append(dict(speeds=" ".join(map(str, speeds)), peak=peak, first_peak=t,
                                maximizing_times_half_period=" ".join(map(str, times))))
        if peak < F(1, 2) and sorted(v*t % 1 for v in speeds) == [peak]*3 + [1-peak]*3:
            balanced[peak, kind] += 1

    assert sum(totals.values()) == comb(bound, 6)
    kinds = (*KINDS, "unimprovable")
    rows = ({"peak": p, **{k: totals[p, k] for k in kinds}} for p in sorted({p for p, _ in totals}))
    write_rows("census.csv", rows, ("peak", *kinds))
    write_rows("three-mutes.csv", triples, ("speeds", "peak", "first_peak", "maximizing_times_half_period"))
    print("Six-speed lineups:", comb(bound, 6))
    for k in kinds:
        print(k, sum(n for (p, kind), n in totals.items() if kind == k),
              "below one third", sum(n for (p, kind), n in totals.items() if kind == k and p < F(1, 3)))
    print("Three by peak:", Counter(str(row["peak"]) for row in triples))
    print("Three on each side at first peak:", dict(sorted(balanced.items())))
    print("Eligible two-mute near misses:", len(near), "least maximum speed:", min(near, default=None))


if __name__ == "__main__":
    run()
