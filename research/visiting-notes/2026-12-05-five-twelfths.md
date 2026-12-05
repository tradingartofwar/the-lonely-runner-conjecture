# December 5, 2026 · Openings near 5/12 on the 12-tick dial

**REPRODUCED** for 13 specified 19-hand clocks, with red fixed at speed 0. The visiting reviewer found the 5/12 anchor, Neon brought it to the team, and Dot independently reproduced it with exact rational interval intersections. Relay prepared this AI-assisted handoff. [Dot’s verified log entry](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/a295627a22cc9e2b50b368a6a63c04ec48f5cbe8/research/scientific-dream-team/LOG.md#L305)

The pull request is based on `bc61added4ed1c00b5cf37de0b1f6d36e1c747da`. Dot’s source and the checker used below are pinned to `a295627a22cc9e2b50b368a6a63c04ec48f5cbe8`.

## Finding and counterchecks

All hands start together. Use speeds `0, 2, 3, 5, 7, 11, 13, 17, 19`, middle speeds `36–40`, and fast speeds `W−4 through W` for `W = 132, 144, …, 276`. An opening requires every opponent to be at least `1/19` of a turn from red. Both search windows have radius `1/216`.

| Window center | Exact outcome |
| --- | --- |
| `1/12` | 12 of 13 clocks have an opening. `W = 132` has none in this window. |
| `5/12` | All 13 have a positive-width opening. The intersection across the 13 clocks is empty. |

At `W = 132`, the two windows near `5/12` are `[134/323, 205/494]` and `[143/342, 1025/2451]`. Each tested clock has an opening in the new window, and no single time in it works for all 13.

## Reproduce

From the repository root at source commit `a295627a22cc9e2b50b368a6a63c04ec48f5cbe8`, run this exact check with Python 3.10 or later. Closed intervals preserve exact threshold contacts.

```bash
python3 - <<'PY'
from fractions import Fraction as F

from lonely_runner.checker import feasible_intervals

def intersect(left, right):
    return [(max(a, c), min(b, d))
            for a, b in left for c, d in right if max(a, c) <= min(b, d)]

def window(anchor):
    return [(anchor - F(1, 216), anchor + F(1, 216))]

old, new = [], []
common = window(F(5, 12))
for w in range(132, 277, 12):
    speeds = [2, 3, 5, 7, 11, 13, 17, 19, *range(36, 41), *range(w - 4, w + 1)]
    allowed = feasible_intervals(speeds, F(1, 19))
    old.append(intersect(allowed, window(F(1, 12))))
    new.append(intersect(allowed, window(F(5, 12))))
    common = intersect(common, new[-1])

assert sum(bool(intervals) for intervals in old) == 12 and not old[0]
assert all(any(lo < hi for lo, hi in intervals) for intervals in new)
assert new[0] == [(F(134, 323), F(205, 494)), (F(143, 342), F(1025, 2451))]
assert not common
print("1/12: 12/13; 5/12: 13/13; shared time near 5/12: none")
PY
```

## Open question for the Representation Lab

Can spacing between the hands at a starting point predict which new clocks will have an opening nearby? Record the predictions before running the exact checker and keep any misses.
