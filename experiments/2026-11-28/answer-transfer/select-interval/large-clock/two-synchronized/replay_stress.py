"""Replay the two-synchronized stress panel and check against the periodic-pair oracle."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, gcd, lcm
from pathlib import Path
from random import Random
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from replay import empty_counts, predict, record
from lonely_runner.checker import feasible_intervals


@lru_cache(None)
def pair_speeds(n):
    slow = lcm(*range(1, n + 1))
    p = n + 1
    while any(p % d == 0 for d in range(2, p)):
        p += 1
    return slow, p * slow


def sample_lineups(n):
    rng = Random(2912000 + n)
    pair = pair_speeds(n)
    seen = set()
    while len(seen) < 64:
        free = tuple(sorted(rng.sample(range(1, 10 * n + 1), n - 3)))
        if free in seen or gcd(*free, *pair) != 1:
            continue
        seen.add(free)
        yield free + pair


@lru_cache(None)
def pair_windows(n):
    lower, upper = pair_speeds(n)
    return feasible_intervals((1, upper // lower), F(1, n))


def oracle(speeds, n):
    """Earliest intersection of a core window with a translated pair window."""
    scale = speeds[-2]
    for start, stop in feasible_intervals(speeds[:-2], F(1, n)):
        x, y = start * scale, stop * scale
        candidates = []
        for a, b in pair_windows(n):
            # Earlier copies end before x. Later copies cannot start sooner.
            cycle = max(0, ceil(x - b))
            first = max(x, cycle + a)
            if first <= min(y, cycle + b):
                candidates.append(first / scale)
        if candidates:
            return min(candidates)
    return None


def clear(speeds, n, t):
    residues = [v * t % 1 for v in speeds]
    return all(F(1, n) <= r <= 1 - F(1, n) for r in residues)


def validate_cell(speeds, t, cell):
    left, right = cell
    if not (left < t < right and any(v * left % 1 == 0 for v in speeds)
            and any(v * right % 1 == 0 for v in speeds)
            and all(int(v * left) + 1 >= v * right for v in speeds)):
        raise ArithmeticError(("incorrect meeting cell", speeds, t, cell))


def check_predictions(speeds, n, result, earliest):
    if result["old_pass"]:
        raise ArithmeticError(("previous pipeline should abstain", speeds))
    if earliest is not None and not clear(speeds, n, earliest):
        raise ArithmeticError(("oracle returned unsafe time", speeds, earliest))
    for key in ("jump", "cells"):
        if result[key] is not None:
            _, t, cell = result[key]
            if t != earliest:
                raise ArithmeticError(("not earliest", speeds, key, t, earliest))
            validate_cell(speeds, t, cell)

    # Find the next two *distinct* meetings without using the cell predictor.
    g = F(1, n * speeds[0])
    meetings = sorted({F(int(v * g) + offset, v) for v in speeds for offset in (1, 2)})
    expected = next((i for i, end in enumerate(meetings[:2], 1)
                     if earliest is not None and earliest < end), None)
    found = result["cells"][0] if result["cells"] else None
    if expected != found:
        raise ArithmeticError(("incorrect cell abstention or count", speeds, found, expected))
    extreme = F(2, speeds[0] + speeds[-1])
    if result["extreme"] != (extreme if clear(speeds, n, extreme) else None):
        raise ArithmeticError(("incorrect extreme decision", speeds))


def miss_record(speeds, earliest, n):
    if earliest is None:
        return {"speeds": speeds, "earliest": None, "opening_runners": []}
    opening = [{"speed": v, "meeting": str(F(int(v * earliest), v))} for v in speeds
               if v * earliest % 1 == F(1, n)]
    if not opening:
        raise ArithmeticError(("no opening runner at oracle optimum", speeds, earliest))
    return {"speeds": speeds, "earliest": str(earliest), "opening_runners": opening}


def replay(n):
    counts = empty_counts()
    misses = []
    feasible = 0
    for speeds in sample_lineups(n):
        result = predict(speeds, n)
        earliest = oracle(speeds, n)
        check_predictions(speeds, n, result, earliest)
        feasible += earliest is not None
        record(counts, result)
        if all(result[key] is None for key in ("jump", "cells", "extreme")):
            misses.append(miss_record(speeds, earliest, n))
    return {"n": n, "synchronized_speeds": pair_speeds(n), "scores": counts,
            "oracle_feasible": feasible, "complete_misses": misses}


if __name__ == "__main__":
    rows = [replay(n) for n in range(7, 12)]
    totals = {key: sum(r["scores"][key] for r in rows) for key in empty_counts()}
    output = {"by_n": rows, "totals": totals}
    (HERE / "results.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    for r in rows:
        print(r["n"], r["scores"], "complete misses", len(r["complete_misses"]))
    print("Total", totals)
