"""Direct survivor census plus interval and affine certificates for the named races."""
import csv
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from census import Grid
sys.path.insert(0, str(HERE.parents[1]))
from study import measured, circular_distance, certificates, feasible_intervals


def cap_inventory(speeds, c):
    """Use the closed safe windows of each trio, then test disjointness of whole trios."""
    caps = []
    for group in combinations(speeds, 3):
        windows = feasible_intervals(group, c)
        assert windows
        if all(a == b for a, b in windows):
            caps.append(group)
    good = [three for three in combinations(caps, 3) if len(set().union(*three)) == 9]
    return caps, good


def direct_census(bound, expected):
    """Try every input with no candidate restriction on contact counts, peak time or phases."""
    grid = Grid(bound)
    survivor_peak = cache(grid.best)
    found = {}
    for speeds in combinations(range(1, bound + 1), 9):
        i = grid.best(speeds)
        c = grid.levels[i]
        if c >= F(1, 3):
            continue
        if any(survivor_peak(active) > i for active in combinations(speeds, 7)):
            continue
        if not any(survivor_peak(active) > i for active in combinations(speeds, 6)):
            continue
        caps, good = cap_inventory(speeds, c)
        found[speeds] = (c, len(caps), len(good))
    assert found == expected
    print("Direct all-input census agrees on", comb(bound, 9), "lineups and", len(found), "qualifiers.")


SMALL = (1, 2, 3, 5, 6, 7, 9, 10, 11)
OLD = (1, 3, 4, 6, 10, 15, 18, 24, 25)
NEW = (1, 3, 4, 6, 10, 13, 18, 24, 25)
NO_TRIO = (1, 2, 6, 9, 10, 11, 15, 17, 19)
CASES = [
    ("smallest", SMALL, F(1, 4), (2, 6, 10), F(1, 2)),
    ("speed 15", OLD, F(2, 7), (1, 6, 15), F(6, 7)),
    ("speed 13", NEW, F(2, 7), (1, 6, 13), F(6, 7)),
    ("no covering trio", NO_TRIO, F(1, 4), (2, 6, 10), F(1, 2)),
]


def blockers(speeds, c, t):
    return tuple(v for v in speeds if circular_distance(v*t) <= c)


def named_cases(expected):
    cover = []
    witnesses = []
    for name, speeds, c, muted, t in CASES:
        race = (0, *speeds)
        for k in (0, 1, 2):
            for removed in combinations(speeds, k):
                active = tuple(v for v in speeds if v not in removed)
                peak = measured(race, 0, removed)
                assert peak.value == c
                assert feasible_intervals(active, c) == tuple((a, a) for a in peak.times)
        revised = measured(race, 0, muted)
        assert t in revised.times and revised.value == (F(1, 2) if c == F(1, 4) else F(3, 7))
        caps = [g for g in combinations(speeds, 3) if measured(g, 0).value == c]
        assert caps == cap_inventory(speeds, c)[0] and len(caps) == expected[speeds][1]
        for piece in certificates(race, c):
            cover.append({"case": name, "peak": c, **piece})
        witnesses.append(dict(case=name, speeds=" ".join(map(str, speeds)), peak=c,
                              peak_times=" ".join(map(str, measured(race, 0).times)),
                              muted=" ".join(map(str, muted)), revised_peak=revised.value,
                              revised_times=" ".join(map(str, revised.times)),
                              covering_trios=" | ".join(" ".join(map(str, g)) for g in caps)))
    # Cross the partitioned and unpartitioned sets on matching heights and eight shared speeds.
    pairs = [(left, right) for left, (c, _, partitions) in expected.items() if partitions
             for right, (d, _, other_partitions) in expected.items()
             if not other_partitions and c == d and len(set(left) & set(right)) == 8]
    changes = Counter(abs(sum(left) - sum(right)) for left, right in pairs)
    assert len(pairs) == 34 and min(changes) == 2 and changes[2] == 4
    assert (OLD, NEW) in pairs and all(right != SMALL for _, right in pairs)
    for filename, rows in [("coverage.csv", cover), ("witnesses.csv", witnesses)]:
        with (HERE / filename).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    assert [blockers(NEW, F(2, 7), t) for t in (F(8, 23), F(5, 14), F(7, 16))] == [
        (3, 6, 18), (3, 6, 25), (4, 18, 25)]
    assert [blockers(SMALL, F(1, 4), t) for t in (F(1, 2), F(1, 3), F(1, 7), F(1, 15))] == [
        (2, 6, 10), (3, 6, 9), (1, 6, 7), (1, 2, 3)]
    print("Affine maxima, closed windows, covering trios and clock witnesses verified for all four named races.")


def tight_control():
    speeds = tuple(range(1, 7))
    c = measured((0, *speeds), 0).value
    assert c == F(1, 7)
    edges = sorted({F(0), F(1)} | {
        t for v in speeds for k in range(v+1) for sign in (-c, c)
        if 0 < (t := (k+sign)/v) < 1
    })
    counts = Counter()
    for a, b in zip(edges, edges[1:]):
        counts[len(blockers(speeds, c, (a+b)/2))] += b-a
    assert sum(counts.values()) == 1 and counts[0] == 0
    assert sum(k*x for k, x in counts.items()) == 2*len(speeds)*c
    assert counts[1] == F(127, 210)
    print("Single-blocker duration for speeds 0 through 6:", counts[1])


if __name__ == "__main__":
    with (HERE / "lineups-25.csv").open() as stream:
        expected = {tuple(map(int, row["speeds"].split())):
                    (F(row["peak"]), int(row["covering_trios"]), int(row["partitions"]))
                    for row in csv.DictReader(stream)}
    tight_control()
    named_cases(expected)
    direct_census(25, expected)

