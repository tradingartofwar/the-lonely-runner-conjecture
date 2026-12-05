"""Exact checks for Session 21. Run with Python 3.10+ from the repository root."""
from fractions import Fraction as F
from pathlib import Path
import sys

RESEARCH = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RESEARCH / "representation-lab"))
from adjustments import adjustments, intersect_rows
from verification import verify_rows
from lonely_runner.checker import feasible_intervals

LOW = (0, 2, 3, 5, 7, 11, 13, 17, 19)
R = F(1, 216)
H = F(1, 19)


def common_windows(middle, fast_end, numerator):
    groups = {"low": LOW, "middle": tuple(range(middle, middle + 5)),
              "fast": tuple(range(fast_end - 4, fast_end + 1))}
    t = F(numerator, 12)
    rows, common = adjustments(groups, 0, t, -R, R)
    verify_rows(groups, 0, t, -R, R, rows, common)
    return rows, common


def test_anchors():
    for middle in (36, 24):
        for a in (1, 5):
            all_windows = []
            for w in range(132, 277, 12):
                rows, common = common_windows(middle, w, a)
                intervals = [(x.left, x.right) for x in common]
                all_windows.append(intervals)
                assert all(l < r for l, r in intervals)
                if a == 1:
                    assert bool(common) == (w != 132)
                    if w == 132:
                        assert rows["low"][0].right == F(7, 2508)
                        assert rows["middle"][0].left == H/middle
                        assert (H/middle < F(7, 2508) < F(11, 3648))
                elif middle == 24:
                    assert not common
                    low, = rows["low"]
                    assert (low.left, low.right) == (-F(7, 3876), F(7, 4332))
                    assert -H/24 < low.left < low.right < H/24
                else:
                    assert common
                    if w == 132:
                        assert intervals == [(-F(7,3876), -F(5,2964)), (F(1,684), F(5,3268))]
                        assert [(x.opens, x.closes) for x in common] == [
                            ((17,), (130,)), ((36,), (129,))]
            if a == 5 and middle == 36:
                assert not intersect_rows(all_windows, (-R, R))
            print("Middle", middle, "anchor", a, "of 12:",
                  sum(bool(xs) for xs in all_windows), "of 13 clocks open")
    # Same labelled snapshot for every old/changed middle hand on every twelfth.
    assert all(((k + 36)*a - (k + 24)*a) % 12 == 0
               for k in range(5) for a in range(12))
    assert F(1, 6) - 4*R == F(4, 27) > 2*H


def blocked(v, h):
    # Open intervals have the same duration as their closures.
    return [(max(F(0), (k-h)/v), min(F(1), (k+h)/v)) for k in range(v+1)]


def overlap(a, b, left, right):
    return sum(max(0, min(right, y, v) - max(left, x, u))
               for x, y in a for u, v in b)


def test_beats():
    h = F(1, 8)
    components = feasible_intervals((1, 4, 5), h)
    assert len(components) == 6
    for speed, half in [(56, [F(101,25312), F(9,3616), F(0)]),
                        (72, [F(131,65088), F(395,65088), F(61,32544)])]:
        a, b = blocked(speed, h), blocked(113, h)
        durations = [overlap(a, b, lo, hi) for lo, hi in components]
        assert durations == half + list(reversed(half))
        print("Overlaps with 113, first three components:", speed, durations[:3])


if __name__ == "__main__":
    test_anchors()
    test_beats()
