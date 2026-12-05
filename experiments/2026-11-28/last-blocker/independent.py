"""Replay the panel, the 22/92 pair, and four post-anchor windows using only stdlib.

Run this file with Python 3.9 or later from any directory.
"""
import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm
from pathlib import Path


HERE = Path(__file__).resolve().parent
INPUTS = HERE.parent / "missing-representations/handoff-test/last-blocker-inputs.csv"


def first_window(speeds, n, anchor=Fraction(0)):
    """First closed safe component at or after the anchor, within the first period."""
    scale = n * lcm(*speeds, anchor.denominator)
    blocks = []
    for speed in speeds:
        radius = scale // (n * speed)
        for lap in range(speed + 1):
            center = lap * scale // speed
            blocks.append((center - radius, center + radius))
    # The blocked region containing the anchor grows only across strict overlaps. Equal
    # endpoints leave a qualifying singleton, so the next block ends the scan.
    frontier = int(anchor * scale)
    for left, right in sorted(blocks):
        if left >= frontier:
            return Fraction(frontier, scale), Fraction(left, scale)
        frontier = max(frontier, right)
    raise ValueError("No witness in the period")


def meets_threshold(speeds, n, time):
    p, q = time.as_integer_ratio()
    residues = [(v * p) % q for v in speeds]
    return all(n * min(r, q - r) >= q for r in residues)


def post_anchor():
    anchor = Fraction(1, 3)
    cases = ((60, 63, 449, 644), (117, 126, 833, 1172),
             (39, 97, 225, 460), (3, 6, 17, 29))
    for weights in cases:
        speeds = [sum(c) for k in range(1, 5) for c in combinations(weights, k)]
        assert len(set(speeds)) == 15
        left, right = first_window(speeds, 16, anchor)
        # Less than one tick on the lattice containing every physical boundary.
        step = Fraction(1, 32 * lcm(*speeds, anchor.denominator))
        assert all(meets_threshold(speeds, 16, t) for t in (left, right))
        assert not any(meets_threshold(speeds, 16, t) for t in (left - step, right + step))
        print(weights, "first safe window after 1/3:", left, right)


def panel():
    with (HERE / "predictions.csv").open(newline="") as stream:
        predicted = {r["case_id"]: r for r in csv.DictReader(stream)}
    counts = Counter(dict.fromkeys(("first", "later", "invalid", "abstained"), 0))
    with INPUTS.open(newline="") as stream:
        for row in csv.DictReader(stream):
            label, n = row["case_id"], int(row["n_total"])
            speeds = tuple(map(int, row["moving_speeds"].split()))
            left, _ = first_window(speeds, n)
            assert meets_threshold(speeds, n, left)
            p = predicted.pop(label)
            forecast = None
            status = "abstained"
            if p["predicted_speed"]:
                speed, lap = int(p["predicted_speed"]), int(p["predicted_lap"])
                assert speed in speeds
                forecast = Fraction(n * lap + 1, n * speed)
                status = "invalid"
                if meets_threshold(speeds, n, forecast):
                    assert forecast >= left
                    status = "first" if forecast == left else "later"
            counts[status] += 1
            print(label, left, forecast, status)
    assert not predicted
    print("Totals", dict(counts))


if __name__ == "__main__":
    panel()
    for snapshot in (Fraction(1, 14), Fraction(4, 35)):
        assert (22 * snapshot) % 1 == (92 * snapshot) % 1
    for final_speed in (22, 92):
        speeds = (2, 3, 10, 13, 18, final_speed)
        left, right = first_window(speeds, 7)
        assert all(meets_threshold(speeds, 7, t) for t in (left, right))
        forecast_safe = meets_threshold(speeds, 7, Fraction(5, 42))
        print(speeds, left, right, "5/42 qualifies:", forecast_safe)
    post_anchor()
