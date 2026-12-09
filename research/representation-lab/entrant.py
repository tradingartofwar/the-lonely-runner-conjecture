"""Does a proposed hand preserve every retained opening at the final ruler?"""
from fractions import Fraction as F
from math import floor

from adjustments import adjustments
from lonely_runner.checker import circular_distance, rational
from verification import verify_rows


def preserves(intervals, relative_speed, ruler):
    """Intervals are absolute times. Keep the radius fixed when omitting a hand."""
    d = abs(rational(relative_speed))
    h = rational(ruler)
    if not d or not 0 < h <= F(1, 2):
        raise ValueError("Supply a nonzero relative speed and a ruler between 0 and 1/2.")
    for left, right in intervals:
        left, right = rational(left), rational(right)
        if left > right:
            raise ValueError("Reversed interval.")
        # Last possible safe lap given the left edge. Its far edge must reach the right.
        k = floor(d * left - h)
        if d * right > k + 1 - h:
            return False
    return True


def crosscheck(retained, entrant, lo, hi, expected_old, expected_new):
    groups = {"retained": retained, "entrant": (entrant,)}
    rows, common = adjustments(groups, 0, 0, lo, hi)
    verify_rows(groups, 0, 0, lo, hi, rows, common)
    old = [(w.left, w.right) for w in rows["retained"]]
    new = [(w.left, w.right) for w in common]
    assert (old, new) == (expected_old, expected_new)
    assert preserves(old, entrant, F(1, 4)) == (old == new)


if __name__ == "__main__":
    h = F(1, 4)
    point = [(h, h)]
    for v in (2, 4):
        crosscheck((0, 1, 3), v, F(1, 5), F(3, 10), point, point if v == 2 else [])
    interval = [(h, F(1, 3))]
    crosscheck((0, 1, 2), 5, h, F(1, 3), interval, interval)
    crosscheck((0, 1, 2), 7, h, F(1, 3), interval, [(h, h), (F(9, 28), F(1, 3))])
    # Both endpoint tests pass even when the right lap has changed.
    assert all(circular_distance(7*t) >= h for t in interval[0])

    interval = [(F(9, 20), F(11, 20))]
    cuts = [(F(9, 20), F(15, 32)), (F(17, 32), F(11, 20))]
    crosscheck((0, 1, 5), 3, F(2, 5), F(3, 5), interval, interval)
    crosscheck((0, 1, 5), 8, F(2, 5), F(3, 5), interval, cuts)
    assert all(circular_distance(8*t) >= h for t in interval[0])
    print("All six entrant checks passed. Speed 3 kept [9/20, 11/20]; speed 8 left")
    print("[9/20, 15/32] and [17/32, 11/20].")
