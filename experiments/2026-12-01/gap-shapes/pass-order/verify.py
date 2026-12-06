"""Score the frozen calls with full-period closed intervals and physical positions."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction as F
from itertools import combinations
from math import floor
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[3]))
from lonely_runner.checker import feasible_intervals


def read(name):
    with (ROOT / name).open() as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with (ROOT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def reference(speeds, observer):
    rates = sorted({abs(v - observer) for v in speeds if v != observer})
    return feasible_intervals(rates, F(1, len(speeds)))


def sides(speeds, observer, t):
    places = {v: (F(v)*t) % 1 for v in speeds}
    opponents = [v for v in speeds if v != observer]
    def nearest(sign):
        arcs = {v: (sign*(places[v] - places[observer])) % 1 for v in opponents}
        short = min(arcs.values())
        return " ".join(str(v) for v in opponents if arcs[v] == short)
    return nearest(1), nearest(-1)


def score():
    rows = []
    for call in read("calls.csv"):
        speeds = tuple(map(int, call["speeds"].split()))
        observer = int(call["observer"])
        windows = reference(speeds, observer)
        t, end = windows[0]
        cw, ccw = sides(speeds, observer, t)
        singleton = int(t == end)
        if call["interval"]:
            assert (F(call["time"]), call["cw"], call["ccw"], int(call["singleton"])) == (
                t, cw, ccw, singleton)
        else:
            rates = [abs(v - observer) for v in speeds if v != observer]
            start = F(call["start"])
            meetings = sorted({F(k, r) for r in rates for k in range(1, r + 1)
                               if F(k, r) > start})
            assert len(meetings) >= 4 and t > meetings[3]
        outcome, both, pair = "abstain", 0, 0
        if call["local_time"]:
            guess = F(call["local_time"])
            pair = int((call["local_cw"], call["local_ccw"]) == (cw, ccw))
            if guess == t:
                outcome = "first"
                both = pair
            elif any(a <= guess <= b for a, b in windows):
                outcome = "later"
            else:
                outcome = "invalid"
        rows.append(dict(panel=call["panel"], speeds=call["speeds"], observer=observer,
                         first=t, first_end=end, cw=cw, ccw=ccw, singleton=singleton,
                         budget_interval=call["interval"], local_time=call["local_time"],
                         local_cw=call["local_cw"], local_ccw=call["local_ccw"],
                         local_outcome=outcome, local_pair=pair, local_all=both))
    write("scores.csv", rows)
    groups = {(r["panel"], "all") for r in rows} | {(r["panel"], "zero") for r in rows}
    stats = []
    for panel, scope in sorted(groups):
        sample = [r for r in rows if r["panel"] == panel and (scope == "all" or r["observer"] == 0)]
        count = Counter(r["local_outcome"] for r in sample)
        def found(budget):
            return sum(bool(r["budget_interval"]) and int(r["budget_interval"]) <= budget
                       for r in sample)
        stats.append(dict(panel=panel, scope=scope, races=len({r["speeds"] for r in sample}),
                          observers=len(sample), budget1=found(1), budget2=found(2), budget4=found(4),
                          local_first=count["first"], local_pair=sum(r["local_pair"] for r in sample),
                          local_all=sum(r["local_all"] for r in sample), local_invalid=count["invalid"],
                          local_later=count["later"], local_abstain=count["abstain"],
                          singletons=sum(r["singleton"] for r in sample)))
    write("summary.csv", stats)


def check_passes():
    checked = []
    for call in read("challenger-calls.csv"):
        k, c = int(call["k"]), int(call["C"])
        speeds = (0, 6, 13, c)
        horizon = F(call["horizon"])
        events = defaultdict(list)
        for a, b in combinations(speeds, 2):
            for lap in range(1, floor(horizon*(b - a)) + 1):
                events[F(lap, b - a)].append((a, b))
        word = []
        for t, pairs in sorted(events.items()):
            assert len(pairs) == 1 and pairs[0][1] == c
            word.append(str(pairs[0][0]))
        assert " ".join(word) == call["word"] and len(word) == 3*k - 1
        t, end = reference(speeds, 0)[0]
        cw, ccw = sides(speeds, 0, t)
        assert (t, cw, ccw) == (F(call["time"]), call["cw"], call["ccw"])
        assert t < horizon and floor(c*t) == k
        checked.append(dict(k=k, C=c, horizon=horizon, passes=len(word),
                            first=t, first_end=end, cw=cw, ccw=ccw))
    write("challenger-checked.csv", checked)


if __name__ == "__main__":
    score()
    check_passes()
