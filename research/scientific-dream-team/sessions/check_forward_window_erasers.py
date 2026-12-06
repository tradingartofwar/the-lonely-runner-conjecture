"""Session 22. Exact checks for the five-twelfths control suggested by Relay and Neon."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "representation-lab"))
from adjustments import adjustments, intersect_rows
from verification import verify_rows

LOW = (0, 2, 3, 5, 7, 11, 13, 19, 29)
MIDDLE = tuple(range(48, 53))
ANCHOR, RADIUS, H = F(5, 12), F(1, 216), F(1, 19)
LEFT, RIGHT = F(127, 304), F(151, 361)


def erases(v):
    # The sole possible collision center is the closest integer at the left end.
    k = round(v * LEFT)
    return k-H < v*LEFT <= v*RIGHT < k+H


def windows(w):
    groups = {"low": LOW, "middle": MIDDLE, "fast": tuple(range(w-4, w+1))}
    rows, common = adjustments(groups, 0, ANCHOR, -RADIUS, RADIUS)
    verify_rows(groups, 0, ANCHOR, -RADIUS, RADIUS, rows, common)
    shifts = intersect_rows([[(x.left, x.right) for x in rows[name]]
                             for name in ("low", "middle")], (-RADIUS, RADIUS))
    assert [(ANCHOR+a, ANCHOR+b) for a, b in shifts] == [(LEFT, RIGHT)]
    return [(ANCHOR+x.left, ANCHOR+x.right) for x in common]


if __name__ == "__main__":
    assert 2*H/(RIGHT-LEFT) == F(608, 3)
    assert F(1, 6) - 4*RADIUS > 2*H
    erasers = [v for v in range(1, 203) if erases(v)]
    assert erasers == [12, 24, 31, 43, 55, 67, 79, 110, 122, 134]
    expected = {w for v in erasers for w in range(max(57, v), v+5)}
    assert [w for w in range(57, 208) if not windows(w)] == sorted(expected)
    assert windows(134) == []
    assert windows(146) == [(F(580, 1387), RIGHT)]
    assert (134*LEFT-56, 134*RIGHT-56) == (-F(3, 152), F(18, 361))
    print("Integer erasing speeds:", erasers)
    print("Failed block tops for W >= 57:", sorted(expected))
    print("W = 146 opens from 580/1387 to 151/361 inclusive.")
