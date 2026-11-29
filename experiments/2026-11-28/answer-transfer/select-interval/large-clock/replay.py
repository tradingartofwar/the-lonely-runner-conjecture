"""Run directly to regenerate results.json for the committed large-clock protocol."""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
from random import Random
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4]))
from lonely_runner.checker import feasible_intervals

CALIBRATION = (2, 8, 9, 17, 18, 19, 20, 21)


def sample_lineups(n):
    rng = Random(2911000 + n)
    pool = range(1, 10 * n + 1)
    divisors = {v: sum(1 << q for q in range(2, n + 1) if v % q == 0) for v in pool}
    required = sum(1 << q for q in range(2, n + 1))
    accepted = set()
    while len(accepted) < 1024:
        speeds = tuple(sorted(rng.sample(pool, n - 1)))
        if speeds[-1] <= 2 * n + 3 or speeds in accepted or gcd(*speeds) != 1:
            continue
        covered = 0
        for v in speeds:
            covered |= divisors[v]
        if covered == required:
            accepted.add(speeds)
            yield speeds


def prior_pass(speeds, n):
    if speeds[-1] <= (n - 1) * speeds[0]:
        return True
    p = n + 1
    while any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        p += 1
    folded = {min(v % p, -v % p) for v in speeds}
    if 0 not in folded and len(folded) < (p - 1) // 2:
        return True
    for q in range(n, 1, -1):
        b = min(v for v in speeds if v % q == 0)
        for a in range(1, q):
            if gcd(a, q) == 1 and all(
                q * v <= b * (q * (n - 1) - n * (a * v % q)) for v in speeds
            ):
                return True
    return False


def meeting_cell(speeds, t):
    """Use the cell on the right when t is itself a meeting."""
    laps = [(v, v * t.numerator // t.denominator) for v in speeds]
    return (max(F(k, v) for v, k in laps), min(F(k + 1, v) for v, k in laps))


def jumps(speeds, n, trace=None):
    t = F(1, n * speeds[0])
    for step in range(4):
        latest = None
        for v in speeds:
            k, residue = divmod(v * t.numerator, t.denominator)
            if n * min(residue, t.denominator - residue) >= t.denominator:
                continue
            if 2 * residue > t.denominator:
                k += 1  # the blocker is approaching its meeting
            # Speeds are sorted; retaining the first tie gives the smaller speed.
            release = F(n * k + 1, n * v)
            if latest is None or release > latest[0]:
                latest = (release, v, k)
        if latest is None:
            return step, t, meeting_cell(speeds, t)
        if step < 3:
            t, v, k = latest
            if trace is not None:
                trace.append({"speed": v, "meeting": str(F(k, v)), "release": str(t)})
    return None


def first_two_cells(speeds, n):
    start = F(1, n * speeds[0])
    for count in (1, 2):
        laps = [(v, v * start.numerator // start.denominator) for v in speeds]
        earliest = max(F(n * k + 1, n * v) for v, k in laps)
        latest = min(F(n * (k + 1) - 1, n * v) for v, k in laps)
        if max(start, earliest) <= latest:
            t = max(start, earliest)
            return count, t, meeting_cell(speeds, t)
        start = min(F(k + 1, v) for v, k in laps)
    return None


def predict(speeds, n):
    t = F(2, speeds[0] + speeds[-1])
    passing = all(t.denominator <= n * (v * t.numerator % t.denominator)
                  <= (n - 1) * t.denominator for v in speeds)
    return {"old_pass": prior_pass(speeds, n), "jump": jumps(speeds, n),
            "cells": first_two_cells(speeds, n), "extreme": t if passing else None}


def empty_counts():
    fields = ["eligible", *(f"jump_{j}" for j in range(4)), "cell_1", "cell_2",
              "extreme", "jump_or_extreme", "any_new"]
    return dict.fromkeys(fields, 0)


def record(counts, outcome):
    counts["eligible"] += 1
    jump, cells, extreme = (outcome[key] for key in ("jump", "cells", "extreme"))
    if jump is not None:
        for j in range(jump[0], 4):
            counts[f"jump_{j}"] += 1
    if cells is not None:
        for c in range(cells[0], 3):
            counts[f"cell_{c}"] += 1
    counts["extreme"] += extreme is not None
    counts["jump_or_extreme"] += jump is not None or extreme is not None
    counts["any_new"] += any(val is not None for val in (jump, cells, extreme))


def diagnostic(speeds, n):
    if speeds is None:
        return None
    intervals = feasible_intervals(speeds, F(1, n))
    if not intervals:
        raise ArithmeticError(("no feasible time", speeds))
    t = intervals[0][0]
    active = []
    for v in speeds:
        k, residue = divmod(t.numerator * v, t.denominator)
        if n * residue == t.denominator:
            active.append({"speed": v, "meeting": str(F(k, v))})
    if not active:
        raise ArithmeticError(("earliest feasible time lacks an opening runner", speeds, t))
    return {"speeds": speeds, "earliest": str(t), "opening_runners": active,
            "meeting_cell": [str(x) for x in meeting_cell(speeds, t)]}


def replay(n):
    scores, old_misses = empty_counts(), empty_counts()
    first_miss = first_old_miss = None
    old_examples = []
    for speeds in sample_lineups(n):
        outcome = predict(speeds, n)
        record(scores, outcome)
        if not outcome["old_pass"]:
            record(old_misses, outcome)
            if len(old_examples) < 3:
                trace = []
                jump = jumps(speeds, n, trace)
                old_examples.append({
                    "speeds": speeds, "initial_time": str(F(1, n * speeds[0])), "jumps": trace,
                    "jump_witness": str(jump[1]) if jump is not None else None,
                    "cell_witness": str(outcome["cells"][1]) if outcome["cells"] else None,
                    "extreme_witness": str(outcome["extreme"]) if outcome["extreme"] else None,
                })
        if all(outcome[key] is None for key in ("jump", "cells", "extreme")):
            if first_miss is None:
                first_miss = speeds
            if not outcome["old_pass"] and first_old_miss is None:
                first_old_miss = speeds
    return {"n": n, "all": scores, "old_abstentions": old_misses,
            "first_old_abstentions": old_examples,
            "first_any_miss": diagnostic(first_miss, n),
            "first_combined_miss": diagnostic(first_old_miss, n)}


def calibration():
    trace = []
    step, t, cell = jumps(CALIBRATION, 9, trace)
    return {"speeds": CALIBRATION, "initial_time": str(F(1, 9 * CALIBRATION[0])),
            "jumps": trace, "steps": step, "first_witness": str(t),
            "meeting_cell": [str(x) for x in cell]}


if __name__ == "__main__":
    rows = [replay(n) for n in range(7, 12)]
    totals = {cohort: {key: sum(row[cohort][key] for row in rows) for key in empty_counts()}
              for cohort in ("all", "old_abstentions")}
    report = {"by_n": rows, "totals": totals, "calibration": calibration()}
    (HERE / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(totals, indent=2))
