"""Replay PROTOCOL.md with exact arithmetic. Run directly to regenerate results.json."""

from bisect import bisect_left
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from lonely_runner.checker import check

STAGES = ("prime", "shift_n", "shift_n_minus_one")


def eligible_lineups(n):
    for speeds in combinations(range(1, 2 * n + 4), n - 1):
        if speeds[-1] > 2 * n and gcd(*speeds) == 1 and all(
            any(v % q == 0 for v in speeds) for q in range(2, n + 1)
        ):
            yield speeds


def next_prime(n):
    p = n + 1
    while any(p % k == 0 for k in range(2, isqrt(p) + 1)):
        p += 1
    return p


def prime_time(speeds, p):
    occupied = {min(v % p, -v % p) for v in speeds}
    if 0 not in occupied:
        for b in range(1, (p + 1) // 2):
            if b not in occupied:
                return Fraction(pow(b, -1, p), p)
    return None


def shifted_time(speeds, n, q):
    b = min(v for v in speeds if v % q == 0)
    for a in range(1, q):
        if gcd(a, q) == 1 and all(
            q * v <= b * (q * (n - 1) - n * (a * v % q)) for v in speeds
        ):
            return Fraction(a, q) + Fraction(1, n * b)
    return None


@lru_cache(None)
def meetings(speed):
    return tuple(Fraction(lap, speed) for lap in range(speed + 1))


@lru_cache(None)
def runner_at(speed, time):
    # A direct distance and lap calculation, independent of selector congruences.
    position = speed * time
    lap, residue = divmod(position.numerator, position.denominator)
    distance = Fraction(min(residue, position.denominator - residue), position.denominator)
    if not distance:
        return distance, None, None
    left, right = Fraction(lap, speed), Fraction(lap + 1, speed)
    # Check both lap boundaries separately against a sorted reference meeting list.
    events = meetings(speed)
    i = bisect_left(events, time)
    if not (0 < i < len(events) and (left, right) == (events[i - 1], events[i])):
        raise ArithmeticError((speed, time, left, right))
    return distance, left, right


def audit(speeds, time, target):
    records = [runner_at(v, time) for v in speeds]
    clearance = min(distance for distance, _, _ in records)
    if clearance < target:
        return None
    left = max(start for _, start, _ in records)
    right = min(end for _, _, end in records)
    if not left < time < right:
        raise ArithmeticError((speeds, time, left, right))
    return {"time": str(time), "clearance": str(clearance),
            "meeting_interval": [str(left), str(right)]}


def diagnose(speeds, target):
    # The repository's independent interval and maximum methods run only on a miss.
    checked = check((0, *speeds))
    maximum = checked["maximum"]
    time = Fraction(maximum["times_normalized"][0])
    certificate = audit(speeds, time, target)
    if (certificate is None or certificate["clearance"] != maximum["separation"]
            or not maximum["crosschecked_with_intervals"]):
        raise ArithmeticError((speeds, maximum))
    return {"speeds": speeds, "optimum": maximum["separation"],
            "first_optimal_time": str(time), "meeting_interval": certificate["meeting_interval"]}


def replay(n):
    p = next_prime(n)
    target = Fraction(1, n)
    eligible = 0
    baseline_count = 0
    independent = dict.fromkeys(STAGES, 0)
    incremental = dict.fromkeys(STAGES, 0)
    first = {}
    first_miss = None
    for speeds in eligible_lineups(n):
        eligible += 1
        proposals = (prime_time(speeds, p), shifted_time(speeds, n, n),
                     shifted_time(speeds, n, n - 1))
        baseline = audit(speeds, Fraction(1, p), target)
        if baseline is not None:
            baseline_count += 1
            if "baseline" not in first:
                first["baseline"] = {"speeds": speeds, **baseline}
        won = False
        for stage, time in zip(STAGES, proposals):
            if time is None:
                continue
            certificate = audit(speeds, time, target)
            if certificate is None:
                raise ArithmeticError(f"Unsafe proposal from {stage}: {speeds} at {time}")
            independent[stage] += 1
            if not won:
                incremental[stage] += 1
                if stage not in first:
                    first[stage] = {"speeds": speeds, **certificate}
                won = True
        if not won and first_miss is None:
            first_miss = speeds

    successful = sum(incremental.values())
    return {"n": n, "prime_modulus": p, "eligible": eligible,
            "baseline_hits": baseline_count, "baseline_misses": eligible - baseline_count,
            "independent_hits": independent,
            "independent_abstentions": {s: eligible - independent[s] for s in STAGES},
            "incremental_hits": incremental, "pipeline_hits": successful,
            "pipeline_abstentions": eligible - successful, "first_examples": first,
            "first_miss": diagnose(first_miss, target) if first_miss else None}


if __name__ == "__main__":
    results = [replay(n) for n in (7, 8, 9)]
    output = json.dumps({"stage_order": STAGES, "by_runner_count": results}, indent=2) + "\n"
    Path(__file__).with_name("results.json").write_text(output, encoding="utf-8")
    for result in results:
        print(result["n"], result["eligible"], result["baseline_hits"],
              result["independent_hits"], result["incremental_hits"], result["pipeline_abstentions"])
