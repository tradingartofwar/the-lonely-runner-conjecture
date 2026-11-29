"""Independent first-witness audit by enumerating actual threshold-entry events."""

from collections import Counter
from fractions import Fraction
from functools import reduce
from math import ceil, floor, gcd, lcm
from pathlib import Path
from random import Random
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from audit import Period, clears, describe_first, indices, score
import replay_stress


def sampled(n):
    scale = lcm(*range(1, n + 1))
    prime = next(p for p in range(n + 1, 2 * n) if all(p % i for i in range(2, p)))
    rng = Random(2912000 + n)
    seen = set()
    while len(seen) < 64:
        free = tuple(sorted(rng.sample(range(1, 10 * n + 1), n - 3)))
        speeds = (*free, scale, prime * scale)
        if speeds not in seen and gcd(*speeds) == 1:
            seen.add(speeds)
            yield speeds


def true_first(speeds, calendar):
    n = calendar.n
    free, fast = speeds[:-2], speeds[-2:]
    enters = reduce(int.__or__, (calendar.entry_masks[v] for v in free))
    safe = reduce(int.__and__, (calendar.safe[v] for v in free))
    delta = Fraction(1, n)
    for i in indices(enters & safe):
        left = calendar.times[i]
        right = min((floor(v * left) + 1 - delta) / v for v in free)
        assert left <= right
        # The fast pair repeats after 1/L. A safe phase in a longer interval
        # already occurs in its first full period. Within this closed window
        # the first valid instant is its left edge or a fast runner's entry.
        right = min(right, left + Fraction(1, fast[0]))
        candidates = {left}
        for v in fast:
            for k in range(ceil(v * left - delta), floor(v * right - delta) + 1):
                candidates.add((k + delta) / v)
        for t in sorted(candidates):
            if clears(t, speeds, n):
                return t
    return None


def next_meeting(speeds, time):
    return min(Fraction(floor(v * time) + 1, v) for v in speeds)


def predictions(speeds, n, earliest):
    delta = Fraction(1, n)
    g = delta / speeds[0]
    if earliest is not None:
        bounds = (max(Fraction(floor(v * earliest), v) for v in speeds),
                  next_meeting(speeds, earliest))
    jump = None
    t = g
    for j in range(4):
        blocked = [v for v in speeds if not clears(t, (v,), n)]
        if not blocked:
            assert t == earliest
            jump = (j, t, bounds)
            break
        if j < 3:
            t = max((ceil(v * t - delta) + delta) / v for v in blocked)
    one = next_meeting(speeds, g)
    two = next_meeting(speeds, one)
    count = next((i for i, end in enumerate((one, two), 1)
                  if earliest is not None and earliest < end), None)
    cells = (count, earliest, bounds) if count else None
    ext = Fraction(2, speeds[0] + speeds[-1])
    extreme = ext if clears(ext, speeds, n) else None
    # The pair meets at every old anchor. The faster runner returns before
    # the slower can clear the threshold; the prime probe also collides.
    lower, upper = speeds[-2:]
    assert all(lower % q == 0 for q in range(1, n + 1))
    prime = next(p for p in range(n + 1, 2 * n) if all(p % i for i in range(2, p)))
    assert upper == prime * lower
    return {"old_pass": False, "jump": jump, "cells": cells, "extreme": extreme}


def main():
    saved = json.loads((HERE / "results.json").read_text())
    summary, totals = [], Counter()
    for row in saved["by_n"]:
        n = row["n"]
        calendar = Period(n)
        lineups = list(sampled(n))
        assert lineups == list(replay_stress.sample_lineups(n)), n
        counts, misses = Counter(), []
        feasible = singleton_first = 0
        for speeds in lineups:
            earliest = true_first(speeds, calendar)
            assert replay_stress.oracle(speeds, n) == earliest, (n, speeds)
            expected = predictions(speeds, n, earliest)
            assert replay_stress.predict(speeds, n) == expected, (n, speeds)
            score(counts, expected)
            if earliest is not None:
                feasible += 1
                singleton_first += any((v * earliest) % 1 == 1 - Fraction(1, n) for v in speeds)
            if all(expected[k] is None for k in ("jump", "cells", "extreme")):
                detail = {"speeds": list(speeds), "earliest": None, "opening_runners": []}
                if earliest is not None:
                    bounds = (max(Fraction(floor(v * earliest), v) for v in speeds),
                              next_meeting(speeds, earliest))
                    detail = describe_first(speeds, n, earliest, bounds)
                    del detail["meeting_cell"]
                misses.append(detail)
        assert feasible == row["oracle_feasible"] and misses == row["complete_misses"], n
        assert dict(counts) == row["scores"], n
        totals.update(counts)
        summary.append({"n": n, "lineups": len(lineups), "feasible": feasible,
                        "earliest_singletons": singleton_first, "complete_misses": len(misses)})
    assert set(r["n"] for r in summary) == set(range(7, 12))
    assert dict(totals) == saved["totals"]
    outcome = {"method": "Direct chronological threshold entries in each slow-core safe interval",
               "verified_lineups": sum(r["lineups"] for r in summary), "cohorts": summary}
    text = json.dumps(outcome, indent=2) + "\n"
    (HERE / "audit_results.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
