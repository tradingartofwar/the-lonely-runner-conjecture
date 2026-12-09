"""Score the frozen forecasts using the repository's full-period rational checker."""
import csv
import sys
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

from forecast import CASES, HERE, openings, pack, write_rows

sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import exact_maximum, feasible_intervals


def load_rows(filename):
    with (HERE/filename).open() as stream:
        return list(csv.DictReader(stream))


@cache
def checked_peak(speeds):
    peak = exact_maximum(speeds)
    assert feasible_intervals(speeds, peak.value) == tuple((t, t) for t in peak.times)
    return peak


def run():
    bases = {name: (speeds, c) for name, speeds, c in CASES}
    intervals = {}
    for row in load_rows("sole-intervals.csv"):
        key = row["case"], int(row["removed"])
        intervals.setdefault(key, []).append((Q(row["left"]), Q(row["right"])))
    for name, (speeds, c) in bases.items():
        assert checked_peak(speeds).value == c
        for old in speeds:
            keep = tuple(v for v in speeds if v != old)
            strict = [(a, b) for a, b in feasible_intervals(keep, c) if a < b]
            assert strict == intervals.get((name, old), [])
    answers = []
    scores = Counter()
    for row in load_rows("predictions.csv"):
        name, old, new = row["case"], int(row["removed"]), int(row["added"])
        speeds, c = bases[name]
        edited = tuple(sorted((set(speeds)-{old}) | {new}))
        peak = checked_peak(edited)
        gained = int(peak.value > c)
        assert gained == int(row["whole_interval"])
        allowed = feasible_intervals(edited, c)
        strict = [(a,b) for a,b in allowed if a<b]
        assert strict == openings(new, intervals.get((name, old), []), c)
        first = (str(strict[0][0]), str(strict[0][1])) if strict else ("","")
        assert first == (row["first_left"], row["first_right"])
        assert int(bool(strict)) == gained
        scores[name, row["panel"], int(row["one_clock"]), gained] += 1
        answers.append(dict(case=name, removed=old, added=new, panel=row["panel"], peak=peak.value,
                            all_peak_times=pack(peak.times), gain=gained, strict_intervals=len(strict)))
    write_rows(HERE/"answers.csv", answers)
    for name in bases:
        hist = {(probe, gain): n for (case, panel, probe, gain), n in scores.items()
                if case==name and panel=="panel"}
        print(name, hist)
    print(len(answers), "edits;", len({tuple(sorted(set(bases[r['case']][0])-{r['removed']}|{r['added']})) for r in answers}), "distinct edited lineups")


if __name__ == "__main__":
    run()
