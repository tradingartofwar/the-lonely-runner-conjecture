"""Exact first/second-guess scoring. Run without arguments for the old panel only."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
import csv
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys

from replay import HERE, Clock, clearance, clocks, formatted, read_tsv
from lonely_runner.checker import circular_distance


@lru_cache(None)
def grid(q):
    return sorted(F(a, b) for b in range(2, 3*q + 1)
                  for a in range(1, b//2 + 1) if gcd(a, b) == 1)


def evaluate(c, t):
    if not 0 < t <= F(1, 2) or t.denominator > 3*c.q:
        raise ValueError(f"{c.case} has an out-of-domain guess {t}")
    distances = {v: circular_distance(v*t) for v in c.speeds}
    gap = min(distances.values())
    assert gap == clearance(c.speeds, t)
    return gap, sorted(v for v, d in distances.items() if d < F(1, c.n))


def retry(c, first, blocker):
    """Return the edge, selected time and number of single-hand tests after the first miss."""
    h = F(1, c.n)
    lap = round(blocker * first)
    left = (lap - h) / blocker
    right = (lap + h) / blocker
    assert left < first < right
    ticks = grid(c.q)
    if first - left <= right - first:
        edge = left
        indices = range(bisect_right(ticks, edge) - 1, -1, -1)
    else:
        edge = right
        indices = range(bisect_left(ticks, edge), len(ticks))
    tested = 0
    for i in indices:
        tested += 1
        if circular_distance(blocker * ticks[i]) >= h:
            return edge, ticks[i], tested
    return edge, None, tested


def score(c, rule, first, second):
    row = dict(case=c.case, rule=rule, first=first, gap1=None, blockers1=None,
               edge=None, single_hand_tests=0, second=None, gap2=None, blockers2=None,
               guesses=0, result="abstain")
    if first is None:
        if second is not None:
            raise ValueError(f"{c.case}: second guess without a first")
        return row
    gap, blockers = evaluate(c, first)
    row.update(gap1=gap, blockers1=formatted(blockers), guesses=1)
    if not blockers:
        row["result"] = "first"
        return row
    if rule == "simple":
        edge, second, tests = retry(c, first, blockers[0])
        row.update(edge=edge, single_hand_tests=tests)
    if second is None:
        return row
    if first == second:
        raise ValueError(f"{c.case}: repeated guess")
    gap, blockers = evaluate(c, second)
    row.update(second=second, gap2=gap, blockers2=formatted(blockers),
               guesses=2, result="miss" if blockers else "recovered")
    return row


def replay_panel(panel, calls):
    by_case = {c.case: c for c in panel}
    names = {name for name, rule in calls}
    if len(by_case) != len(panel) or names != set(by_case):
        raise ValueError("Lineup IDs and forecast IDs must match one for one")
    rules = sorted({rule for name, rule in calls})
    if "baseline" not in rules or "simple" in rules:
        raise ValueError("Supply baseline guesses. The simple retry is generated independently.")
    for c in panel:
        for rule in rules:
            if (c.case, rule) not in calls:
                raise ValueError(f"Use an explicit abstention for {c.case} {rule}")
            first, second = calls[c.case, rule]
            yield score(c, rule, first, second)
        yield score(c, "simple", calls[c.case, "baseline"][0], None)


def development():
    # A tie goes earlier and a point exactly on the ruler qualifies.
    tie = score(Clock("tie", 4, 5, (1, 2, 3)), "simple", F(1, 3), None)
    assert tie["second"] == tie["gap2"] == F(1, 4) and tie["result"] == "recovered"
    # The first grid point beyond the chosen edge can be inside a later spell.
    skip = score(Clock("skip", 3, 2, (1, 10)), "simple", F(1, 2), None)
    assert skip["single_hand_tests"] == 2 and skip["second"] == F(1, 3)
    empty = score(Clock("empty", 3, 2, (1, 60)), "simple", F(1, 2), None)
    assert empty["result"] == "abstain" and empty["guesses"] == 1
    panel = list(clocks(HERE / "panel.tsv"))
    ids = {c.case for c in panel}
    calls = {(r["case"], "baseline"): tuple(map(F, r["sparse_times"].split(",")))
             for r in read_tsv(HERE / "neon-calls.tsv") if r["case"] in ids}
    rows = list(replay_panel(panel, calls))
    index = {(r["case"], r["rule"]): r for r in rows}
    expected = {"17-7": ("miss", "recovered"), "13-6": ("recovered", "miss"),
                "17-1": ("miss", "miss")}
    for name, pair in expected.items():
        assert tuple(index[name, rule]["result"] for rule in ("baseline", "simple")) == pair
    assert index["17-7", "simple"]["second"] == F(13, 27)
    return rows


def load_calls(path):
    calls = {}
    for r in read_tsv(path):
        key = r["case"], r["rule"]
        if key in calls:
            raise ValueError(f"Duplicate forecast {key}")
        calls[key] = tuple(None if r[k] == "-" else F(r[k]) for k in ("first", "second"))
    return calls


def report(rows):
    baseline = {r["case"]: r["result"] for r in rows if r["rule"] == "baseline"}
    success = {"first", "recovered"}
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    for rule in sorted({r["rule"] for r in rows}):
        selected = [r for r in rows if r["rule"] == rule]
        counts = Counter(r["result"] for r in selected)
        totals = {k: counts[k] for k in ("first", "recovered", "miss", "abstain")}
        print(rule, totals, "guesses", sum(r["guesses"] for r in selected),
              "simple single-hand tests", sum(r["single_hand_tests"] for r in selected),
              file=sys.stderr)
        if rule != "baseline":
            gains = [r["case"] for r in selected
                     if r["result"] in success and baseline[r["case"]] not in success]
            losses = [r["case"] for r in selected
                      if r["result"] not in success and baseline[r["case"]] in success]
            print(rule, "gains in panel order", formatted(gains),
                  "losses in panel order", formatted(losses), file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frozen", nargs=2, type=Path, metavar=("LINEUPS", "FORECASTS"))
    args = parser.parse_args()
    if args.frozen:
        lineups, forecasts = args.frozen
        report(list(replay_panel(list(clocks(lineups)), load_calls(forecasts))))
    else:
        report(development())
