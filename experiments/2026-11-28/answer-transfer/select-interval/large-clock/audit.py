"""Audit predictor returns against all threshold entries in a complete period."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import reduce
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path
import random


def sampled(n):
    rng = random.Random(2911000 + n)
    accepted = set()
    while len(accepted) < 1024:
        speeds = tuple(sorted(rng.sample(range(1, 10 * n + 1), n - 1)))
        if (speeds in accepted or speeds[-1] <= 2 * n + 3
                or gcd(*speeds) != 1):
            continue
        if all(any(v % q == 0 for v in speeds) for q in range(2, n + 1)):
            accepted.add(speeds)
            yield speeds


def first_index(mask):
    return (mask & -mask).bit_length() - 1


def indices(mask):
    while mask:
        yield first_index(mask)
        mask &= mask - 1


def clears(time, speeds, n):
    a, b = time.as_integer_ratio()
    return all(n * min((a * v) % b, (-a * v) % b) >= b for v in speeds)


class Period:
    def __init__(self, n):
        self.n = n
        speeds = range(1, 10 * n + 1)
        # In any one meeting interval, every speed enters its closed safe arc
        # once on its lap. A feasible interval begins at the latest of those
        # entrances. This includes a single instant coinciding with an exit.
        entries = {v: [Fraction(n * k + 1, n * v) for k in range(v)]
                   for v in speeds}
        self.times = sorted(set().union(*entries.values()))
        self.time_index = {t: i for i, t in enumerate(self.times)}
        self.entries = {v: [self.time_index[t] for t in ts]
                        for v, ts in entries.items()}
        self.entry_masks = {v: sum(1 << i for i in ids)
                            for v, ids in self.entries.items()}
        pairs = [t.as_integer_ratio() for t in self.times]
        self.safe, self.exits = {}, {}
        for v in speeds:
            safe, exits = 0, 0
            for i, (a, b) in enumerate(pairs):
                r = a * v % b
                if n * min(r, b - r) >= b:
                    safe |= 1 << i
                if n * (b - r) == b:
                    exits |= 1 << i
            self.safe[v], self.exits[v] = safe, exits

        meetings = {v: [Fraction(k, v) for k in range(v + 1)] for v in speeds}
        self.meetings = sorted(set().union(*meetings.values()))
        meet_index = {t: i for i, t in enumerate(self.meetings)}
        self.meet_masks = {v: sum(1 << meet_index[t] for t in ts)
                           for v, ts in meetings.items()}
        self.pivots = [bisect_right(self.meetings, t) for t in self.times]
        p = next(p for p in range(n + 1, 2 * n + 1)
                 if all(p % d for d in range(2, isqrt(p) + 1)))
        self.prime_grid = [Fraction(a, p) for a in range(1, p)]

    def cell(self, meeting_mask, time_index):
        split = self.pivots[time_index]
        left = (meeting_mask & ((1 << split) - 1)).bit_length() - 1
        right = split + first_index(meeting_mask >> split)
        return self.meetings[left], self.meetings[right]

    def characterize(self, speeds, trace=None):
        n = self.n
        meets = reduce(int.__or__, (self.meet_masks[v] for v in speeds))
        enters = reduce(int.__or__, (self.entry_masks[v] for v in speeds))
        exits = reduce(int.__or__, (self.exits[v] for v in speeds))
        safe = reduce(int.__and__, (self.safe[v] for v in speeds))
        feasible = enters & safe
        assert feasible, (n, speeds, "no full-period witness")
        first = first_index(feasible)
        earliest = self.times[first]
        cell = self.cell(meets, first)
        old_pass = any(clears(t, speeds, n) for t in self.prime_grid)
        if not old_pass:
            old_pass = any(min(t.denominator for t in self.cell(meets, i)) <= n
                           for i in indices(feasible))

        # Check the short jump budget by looking up each blocked runner's
        # next safe-arc entry in its complete event list.
        start = self.time_index[Fraction(1, n * min(speeds))]
        current = start
        jump = None
        for step in range(4):
            if safe & (1 << current):
                assert current == first, (n, speeds, self.times[current], earliest)
                jump = (step, earliest, cell)
                break
            if step < 3:
                blocked = [v for v in speeds if not self.safe[v] & (1 << current)]
                current, neg_v = max((self.entries[v][bisect_right(self.entries[v], current)], -v)
                                     for v in blocked)
                if trace is not None:
                    v, release = -neg_v, self.times[current]
                    trace.append({"speed": v, "meeting": str(release - Fraction(1, n * v)),
                                  "release": str(release)})

        # Count actual meetings after g and through the true first witness.
        # A meeting exactly at g belongs to the left of the requested cell.
        after_start, through_first = self.pivots[start], self.pivots[first]
        between = (meets >> after_start) & ((1 << (through_first - after_start)) - 1)
        cell_count = 1 + between.bit_count()
        cells = (cell_count, earliest, cell) if cell_count <= 2 else None
        ext = Fraction(2, min(speeds) + max(speeds))
        extreme = ext if clears(ext, speeds, n) else None
        expected = dict(old_pass=old_pass, jump=jump, cells=cells, extreme=extreme)
        stats = dict(feasible_cells=feasible.bit_count(),
                     singleton_cells=(feasible & exits).bit_count(),
                     first_is_singleton=int(bool(exits & (1 << first))))
        return expected, earliest, cell, stats


def score(counters, row):
    counters["eligible"] += 1
    for step in range(4):
        counters[f"jump_{step}"] += int(row["jump"] is not None and row["jump"][0] <= step)
    for count in (1, 2):
        counters[f"cell_{count}"] += int(row["cells"] is not None and row["cells"][0] <= count)
    counters["extreme"] += int(row["extreme"] is not None)
    counters["jump_or_extreme"] += int(row["jump"] is not None or row["extreme"] is not None)
    counters["any_new"] += int(any(row[key] is not None for key in ("jump", "cells", "extreme")))


def describe_first(speeds, n, earliest, cell):
    # Step backward by the time this runner needs to clear the threshold.
    opening = []
    for v in speeds:
        meeting = earliest - Fraction(1, n * v)
        if (v * meeting).denominator == 1:
            opening.append({"speed": v, "meeting": str(meeting)})
    assert opening
    return {"speeds": list(speeds), "earliest": str(earliest),
            "meeting_cell": list(map(str, cell)), "opening_runners": opening}


def main():
    import replay

    base = Path(__file__).resolve().parent
    reported = json.loads((base / "results.json").read_text())
    cohorts = []
    total_all, total_old = Counter(), Counter()
    for n in range(7, 12):
        calendar = Period(n)
        sample = list(sampled(n))
        assert sample == list(replay.sample_lineups(n)), (n, "sample differs")
        digest = hashlib.sha256()
        all_rows, old_misses, summary = Counter(), Counter(), Counter()
        first_any_miss, first_old_miss = None, None
        old_examples = []
        for speeds in sample:
            digest.update((",".join(map(str, speeds)) + "\n").encode())
            expected, earliest, cell, stats = calendar.characterize(speeds)
            claimed = replay.predict(speeds, n)
            for key, value in expected.items():
                assert claimed[key] == value, (n, speeds, key, claimed[key], value)
            score(all_rows, expected)
            if not expected["old_pass"]:
                score(old_misses, expected)
                if len(old_examples) < 3:
                    trace = []
                    calendar.characterize(speeds, trace)
                    jmp, cells, ext = expected["jump"], expected["cells"], expected["extreme"]
                    old_examples.append({"speeds": list(speeds), "initial_time": str(Fraction(1, n * min(speeds))),
                                         "jumps": trace, "jump_witness": str(jmp[1]) if jmp else None,
                                         "cell_witness": str(cells[1]) if cells else None,
                                         "extreme_witness": str(ext) if ext is not None else None})
            if all(expected[k] is None for k in ("jump", "cells", "extreme")):
                if first_any_miss is None:
                    first_any_miss = describe_first(speeds, n, earliest, cell)
                if not expected["old_pass"] and first_old_miss is None:
                    first_old_miss = describe_first(speeds, n, earliest, cell)
            summary.update(stats)
        saved = next(r for r in reported["by_n"] if r["n"] == n)
        for key, counts in (("all", all_rows), ("old_abstentions", old_misses)):
            assert saved[key] == {metric: counts[metric] for metric in all_rows}, (n, key)
        assert saved["first_any_miss"] == first_any_miss, (n, "first complete miss")
        assert saved["first_combined_miss"] == first_old_miss, (n, "first combined miss")
        assert saved["first_old_abstentions"] == old_examples, (n, "old examples")
        if n == 9:
            calibration = reported["calibration"]
            speeds = (2, 8, 9, 17, 18, 19, 20, 21)
            assert speeds not in sample
            trace = []
            answers, t, bounds, _ = calendar.characterize(speeds, trace)
            assert calibration == {"speeds": list(speeds), "initial_time": str(Fraction(1, n * speeds[0])),
                                   "jumps": trace, "steps": answers["jump"][0], "first_witness": str(t),
                                   "meeting_cell": list(map(str, bounds))}
        total_all.update(all_rows)
        total_old.update(old_misses)
        cohorts.append({"n": n, "lineups": len(sample), "old_abstentions": old_misses["eligible"],
                        "sample_sha256": digest.hexdigest(), **summary,
                        "first_complete_old_miss": first_old_miss})
    for key, counts in (("all", total_all), ("old_abstentions", total_old)):
        assert all(reported["totals"][key][metric] == value for metric, value in counts.items())
    result = {"method": "Complete-period exact safe-arc entry and exit events, physical distances, and actual adjacent meetings",
              "verified_lineups": total_all["eligible"], "cohorts": cohorts}
    out = json.dumps(result, indent=2) + "\n"
    (base / "audit_results.json").write_text(out)
    print(out, end="")


if __name__ == "__main__":
    main()
