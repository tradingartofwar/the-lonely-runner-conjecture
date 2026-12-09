"""Reproduce the first Lab session. Run from any working directory."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import sys

from adjustments import Window, adjustments
from verification import verify_rows

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scientific-dream-team" / "sessions"))
from check_blocker_adjustment import A, B, choose_schedule, gap


def verified(groups, red, start, lo, hi):
    rows, common = adjustments(groups, red, start, lo, hi)
    verify_rows(groups, red, start, lo, hi, rows, common)
    return rows, common


def consecutive():
    groups = {"slow": (0, 1), "inside": range(2, 18), "fast": (18,)}
    h = F(1, 19)
    d = F(1, 684)
    rows, common = verified(groups, 0, h, -d, d)
    assert rows["slow"] == [Window(0, d, (1,), ())]
    assert rows["inside"] == [Window(-d, d, (), ())]
    assert rows["fast"] == [Window(-d, 0, (), (18,))]
    assert common == [Window(0, 0, (1,), (18,))]
    print("Consecutive clock: 1 opens and 18 closes at the same instant.")


def two_groups():
    w = 19 * lcm(*range(2, 41))
    high = tuple(w + b for b in B)
    start, d = F(1, 12), F(1, 6*w)
    rows, common = verified({"low": A, "high": high}, 0, start, -d, d)
    assert rows["low"] == [Window(-d, d, (), ())]
    assert common == rows["high"] == [Window(F(1, 19*w), d, (w,), ())]
    q, m, t = choose_schedule(A, w, 0)
    assert (q, m, t) == (12, 1, start + F(1, 12*w))
    assert gap(A + high, 0, t) == F(w-11, 12*w) > F(1, 19)
    assert common[0].left < t-start < common[0].right
    print("Session 19: the opening starts at shift 1/(19W); the 1/(12W) wait is inside.")


def three_groups():
    start, d = F(1, 12), F(1, 216)
    a, c = F(1, 684), F(7, 2508)
    for w in range(132, 277, 12):
        groups = {"Low": A, "Middle": tuple(range(36, 41)), "Fast": tuple(range(w-4, w+1))}
        _, common = verified(groups, 0, start, -d, d)
        b = (F(1, 3) + F(1, 19)) / (w - 4)
        left = max(a, b)
        expected = [] if left > c else [Window(left, c, (36,) if a > b else (w-4,), (11,))]
        assert common == expected
        if w in (276, 264, 144, 132):
            print(f"W={w}: " + (f"shift [{left}, {c}], opens {common[0].opens[0]}, closes 11"
                                  if common else "no common shift in range"))
        if w == 264:
            assert gap(A + groups["Middle"] + groups["Fast"], 0, start+a) == F(8, 171)
            assert gap((0, 260), 0, start+a) == F(8, 171)
        if w == 132:
            assert gap(A + groups["Middle"] + groups["Fast"], 0, F(5, 171)) == F(1, 19)
    print("All 13 multiples of 12 from 132 through 276 matched the full-period checker.")


def edge_cases():
    # Two tied opening hands have opposite signed velocities relative to moving red.
    groups = {"pair": (F(-1, 2), F(5, 2)), "red alone": (1,)}
    _, row = verified(groups, 1, 0, F(-2, 3), F(2, 3))
    assert len(row) == 2
    assert all(w.opens == w.closes == groups["pair"] for w in row)
    # With only two hands, one hand supplies both edges of a single point.
    _, row = verified({"clock": (3, 5)}, 3, F(1, 4), 0, 0)
    assert row == [Window(0, 0, (5,), (5,))]
    _, row = verified({"clock": (0, 1, 3)}, 1, F(1, 3), 0, 0)
    assert row == [Window(0, 0, (0,), (3,))]  # A genuine endpoint contact on each side.
    # Clipping to a strict interior point gives a point with no physical edge owner.
    _, row = verified({"clock": (0, 1, 3)}, 0, F(1, 2), 0, 0)
    assert row == [Window(0, 0, (), ())]


if __name__ == "__main__":
    consecutive()
    two_groups()
    three_groups()
    edge_cases()
    print("Edge controls passed.")
