"""Run this file directly to regenerate results.json from the frozen missed cohort."""

from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from replay import audit, eligible_lineups, next_prime, prime_time, shifted_time
from lonely_runner.checker import check


def unit_numerators(q):
    return [a for a in range(1, q) if gcd(a, q) == 1]


def predicted_times(speeds, n, q):
    """All positive orientations, to compare each one with the cell audit."""
    b = min(v for v in speeds if v % q == 0)
    return {
        a: F(a, q) + F(1, n * b)
        for a in unit_numerators(q)
        if all(q * v <= b * (q * (n - 1) - n * (a * v % q)) for v in speeds)
    }


class WholePeriod:
    def __init__(self, n):
        speeds = range(1, 2 * n + 4)
        # A feasible component starts as some runner crosses the lower threshold.
        # Closed point intervals also have such a time, so this list includes them.
        self.times = sorted({F(n * lap + 1, n * v) for v in speeds for lap in range(v)})
        self.safe = {}
        for v in speeds:
            self.safe[v] = sum(1 << i for i, t in enumerate(self.times)
                               if t.denominator <= n * (v * t.numerator % t.denominator)
                               <= (n - 1) * t.denominator)
        self.full = (1 << len(self.times)) - 1
        self.anchor_bounds = {}
        for q in range(2, n + 1):
            for a in unit_numerators(q):
                t = F(a, q)
                # The strictly preceding/following meetings for each speed,
                # even if that runner also meets the observer exactly at t.
                prior = {v: bisect_right(self.times, F((v * a - 1) // q, v)) for v in speeds}
                after = {v: bisect_left(self.times, F(v * a // q + 1, v)) for v in speeds}
                self.anchor_bounds[a, q] = (prior, bisect_left(self.times, t),
                                             bisect_right(self.times, t), after)

    def feasible(self, speeds):
        bits = self.full
        for v in speeds:
            bits &= self.safe[v]
        return bits

    def initial_cells(self, speeds, bits):
        width = F(1, max(speeds))
        right_stop = bisect_left(self.times, width)
        left_start = bisect_right(self.times, 1 - width)
        return bool(bits >> left_start), bool(bits & ((1 << right_stop) - 1))

    def adjacent(self, speeds, bits, a, q):
        prior, left_stop, right_start, after = self.anchor_bounds[a, q]
        left_start = max(prior[v] for v in speeds)
        right_stop = min(after[v] for v in speeds)
        def has_time(start, stop):
            return bool((bits >> start) & ((1 << (stop - start)) - 1))
        return has_time(left_start, left_stop), has_time(right_start, right_stop)


def diagnostic(speeds, n, full_period, bits):
    report = check((0, *speeds))
    first = full_period.times[(bits & -bits).bit_length() - 1]
    if F(report["witness_original"]) != first:
        raise ArithmeticError(("first threshold witness disagrees", speeds, first))
    optimum = report["maximum"]
    return {"speeds": speeds, "first_witness": audit(speeds, first, F(1, n)),
            "optimum": optimum["separation"], "first_peak": optimum["times_original"][0]}


def replay(n, expected_misses):
    target = F(1, n)
    p = next_prime(n)
    qs = list(range(n - 2, 1, -1))
    period = WholePeriod(n)
    entering = recoveries = 0
    hits = {q: 0 for q in qs}
    rescues = hits.copy()
    first_recovery = first_miss = None
    orientations_checked = 0
    remaining_rows = []
    first_miss_including_start = None
    for speeds in eligible_lineups(n):
        if (prime_time(speeds, p) is not None or shifted_time(speeds, n, n) is not None
                or shifted_time(speeds, n, n - 1) is not None):
            continue
        entering += 1
        bits = period.feasible(speeds)
        if not bits:
            raise ArithmeticError(("no full-period witness", speeds))
        won = False
        for q in range(n, 1, -1):
            predictions = predicted_times(speeds, n, q)
            for a in unit_numerators(q):
                actual = period.adjacent(speeds, bits, a, q)
                expected = (q - a in predictions, a in predictions)
                if actual != expected:
                    raise ArithmeticError(("cell audit disagrees", speeds, a, q, actual, expected))
                orientations_checked += 2
            if not predictions:
                continue
            if q not in hits:
                raise ArithmeticError(("original abstention changed", speeds, q))
            a = min(predictions)
            t = predictions[a]
            certificate = audit(speeds, t, target)
            if certificate is None or certificate["meeting_interval"][0] != str(F(a, q)):
                raise ArithmeticError(("shift missed the promised cell", speeds, a, q, t))
            hits[q] += 1
            if not won:
                won = True
                recoveries += 1
                rescues[q] += 1
                if first_recovery is None:
                    first_recovery = {"speeds": speeds, "anchor": str(F(a, q)), **certificate}
        if not won:
            if first_miss is None:
                first_miss = diagnostic(speeds, n, period, bits)
            # The prescribed score stops at 2. Audit denominator 1 separately,
            # since the synchronized meeting at 0 is also adjacent to two cells.
            start_passes = speeds[-1] <= (n - 1) * speeds[0]
            if period.initial_cells(speeds, bits) != (start_passes, start_passes):
                raise ArithmeticError(("starting cells disagree", speeds))
            remaining_rows.append({"speeds": speeds, "starting_cell_safe": start_passes})
            if not start_passes and first_miss_including_start is None:
                first_miss_including_start = diagnostic(speeds, n, period, bits)

    if entering != expected_misses:
        raise ArithmeticError(("parent cohort changed", n, entering, expected_misses))
    return {"n": n, "original_abstentions": entering, "recovered": recoveries,
            "still_missed": entering - recoveries, "independent_hits_by_q": hits,
            "incremental_rescues_by_q": rescues, "full_period_feasible": entering,
            "directional_cells_checked": orientations_checked,
            "first_recovery": first_recovery, "first_remaining_miss": first_miss,
            "remaining_rows": remaining_rows,
            "first_miss_including_start": first_miss_including_start}


if __name__ == "__main__":
    previous = json.loads((HERE.parent / "results.json").read_text(encoding="utf-8"))
    results = [replay(row["n"], row["pipeline_abstentions"])
               for row in previous["by_runner_count"]]
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    for row in results:
        print(row["n"], row["original_abstentions"], row["recovered"], row["still_missed"],
              row["incremental_rescues_by_q"])
