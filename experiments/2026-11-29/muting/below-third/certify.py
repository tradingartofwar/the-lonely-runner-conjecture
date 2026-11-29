"""Cross-check the census and the two clock examples with the repository's exact checker."""
import csv
import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from random import Random

from census import Grid, write_rows

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from study import circular_distance, feasible_intervals, measured


def certify_peak(speeds, expected):
    """A strict improvement would leave an open interval at the proposed peak height."""
    best = measured((0, *speeds), 0)
    assert best.value == expected, (speeds, best.value, expected)
    assert feasible_intervals(speeds, expected) == tuple((t, t) for t in best.times)
    return best.times


def check_witnesses():
    cases = [
        ("six", (1, 3, 4, 6, 18, 24), (1, 6), F(3, 7)),
        ("nine", (1, 3, 4, 6, 10, 15, 18, 24, 25), (1, 6, 15), F(3, 7)),
        ("filtered six", (2, 3, 4, 5, 9, 12), (3, 4), F(1, 7)),
    ]
    rows = []
    for name, speeds, muted, t in cases:
        c = F(2, 7)
        for k in range(len(muted)):
            for group in combinations(speeds, k):
                active = tuple(v for v in speeds if v not in group)
                original_times = certify_peak(active, c)
                assert t in original_times
        active = tuple(v for v in speeds if v not in muted)
        times = certify_peak(active, F(3, 7))
        assert 2*t in times
        for v in (0, *speeds):
            rows.append(dict(case=name, speed=v, role="observer" if v == 0 else
                             ("muted" if v in muted else "active"), original_threshold=F(1, len(speeds)+1),
                             old_time=t, old_position=v*t % 1, old_distance=circular_distance(v*t),
                             doubled_time=2*t, doubled_position=2*v*t % 1, doubled_distance=circular_distance(2*v*t)))
    write_rows("witnesses.csv", rows, rows[0].keys())

    for speeds in ((1, 3, 4), (6, 18, 24), (2, 3, 5), (10, 15, 25)):
        certify_peak(speeds, F(2, 7))
    certify_peak((3, 4), F(3, 7))
    for muted, wanted in [((2, 9), F(3, 8)), ((3, 4), F(3, 7)), ((5, 12), F(1, 3))]:
        certify_peak(tuple(v for v in cases[-1][1] if v not in muted), wanted)


def check_spectrum():
    for q in (3, 5, 7, 9, 13):
        c = F(q-1, 2*q)
        certify_peak((1, q-1), c)
        for r in (1, 2, 3, 4):
            odd = tuple(1 + 2*q*j for j in range(r))
            even = tuple((q-1)*v for v in odd)
            speeds = (*odd, *even)
            assert len(set(speeds)) == 2*r
            windows = feasible_intervals(speeds, c)
            assert (c, c) in windows and all(a == b for a, b in windows)
            assert all(circular_distance(v * F(1, 2)) == F(1, 2) for v in odd)
            assert all(circular_distance(v*c) == c for v in speeds)


def check_census():
    grid = Grid(24)
    rng = Random(188)
    for _ in range(120):
        speeds = tuple(sorted(rng.sample(range(1, 25), rng.randint(2, 6))))
        certify_peak(speeds, grid.levels[grid.best(speeds)])

    with (HERE / "three-mutes.csv").open() as stream:
        triples = list(csv.DictReader(stream))
    assert len(triples) == 232
    for row in triples:
        speeds = tuple(map(int, row["speeds"].split()))
        c = F(row["peak"])
        times = certify_peak(speeds, c)
        assert [t for t in times if 2*t <= 1] == list(map(F, row["maximizing_times_half_period"].split()))
        # Each surviving four has only singleton feasible windows at C.
        # Monotonicity then also covers all five-opponent survivor sets.
        for left in combinations(speeds, 4):
            windows = feasible_intervals(left, c)
            assert windows and all(a == b for a, b in windows), (left, c)
        assert any(any(a < b for a, b in feasible_intervals(left, c)) for left in combinations(speeds, 3))


if __name__ == "__main__":
    check_witnesses()
    check_spectrum()
    check_census()
    print("Certified 3 clock comparisons, 20 spectrum constructions, 120 grid controls and all 232 three-mute records.")

