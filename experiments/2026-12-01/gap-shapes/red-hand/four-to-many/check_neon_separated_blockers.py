"""Exact local check of Neon's numerator and the real-W cutoff (Python 3.9+)."""
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "research/scientific-dream-team/sessions"))
from check_one_more_runner import intersect

RHO = F(1, 19)
RADIUS = F(1, 216)
CORE = (2, 3, 5, 7, 11, 13, 17, 19, *range(36, 41))


def time_windows(speeds, anchor):
    """Intersect closed time windows directly, including endpoint-only openings."""
    lo, hi = anchor - RADIUS, anchor + RADIUS
    kept = [(lo, hi)]
    for v in speeds:
        first = ceil(v*lo - 1 + RHO)
        last = floor(v*hi - RHO)
        allowed = [((k+RHO)/v, (k+1-RHO)/v) for k in range(first, last+1)]
        kept = intersect(kept, allowed)
    return kept


def clock(top):
    return (*CORE, *(top-j for j in range(5)))


def open_union(parts):
    merged = []
    for a, b in sorted(parts):
        if merged and a < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged


def erasing_speeds(a, b):
    """Ranges of W where at least one W-j stays strictly inside for all of [a,b]."""
    top_lap = ceil(RHO*(a+b)/(b-a))
    return open_union((j+(k-RHO)/a, j+(k+RHO)/b)
                      for k in range(top_lap) for j in range(5))


def main():
    anchor = F(5, 12)
    core = time_windows(CORE, anchor)
    assert core == [(F(134,323), F(71,171)), (F(143,342), F(151,361))]
    assert min(min(k*anchor % 1, -k*anchor % 1) for k in range(1,5)) - 4*RADIUS > 2*RHO
    assert 2*RHO/(core[0][1]-core[0][0]) == 306

    combined = [(anchor-RADIUS, anchor+RADIUS)]
    for top in range(132, 277, 12):
        new = time_windows(clock(top), anchor)
        assert new and all(a<b for a,b in new)
        assert bool(time_windows(clock(top), F(1,12))) == (top!=132)
        combined = intersect(combined, new)
    assert not combined
    assert time_windows(clock(132), anchor) == [(F(134,323), F(205,494)),
                                                 (F(143,342), F(1025,2451))]

    left, right = (erasing_speeds(a,b) for a,b in core)
    failures = open_union((max(a,c),min(b,d)) for a,b in left for c,d in right
                          if max(a,c)<min(b,d) and min(b,d)>132)
    last = failures[-1]
    assert last == (F(37073,134), F(41777,151))
    assert time_windows(clock(last[1]),anchor) == [(F(151,361), F(151,361))]
    assert not time_windows(clock(sum(last)/2),anchor)
    missed = []
    for top in range(132,311):
        blocked = any(a<top<b for a,b in failures)
        assert blocked == (not time_windows(clock(top),anchor))
        if blocked:
            missed.append(top)
    assert missed == [200, 212, 253, 254, 255]
    assert min(min(v%15,-v%15) for v in clock(200)) == 1
    for v,(a,b) in zip((200,196),core):
        k = floor(v*a + RHO)
        assert k-RHO < v*a <= v*b < k+RHO
    print("13 baseline clocks reproduced; no shared time in the larger-numerator window")
    print("Local integer failures at W >= 132:", missed)
    print("Last open real-W failure interval:", last)
    print("At its upper endpoint only time 151/361 survives.")


if __name__ == "__main__":
    main()
