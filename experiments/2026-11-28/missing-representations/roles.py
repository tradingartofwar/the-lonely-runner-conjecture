"""Exact empty-position census and one-rival shift; run to regenerate roles-results.json."""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "answer-transfer/select-interval/large-clock"))
from replay import jumps


def skew_rows(n):
    p = 2 * n - 1
    rng = Random(29113000 + n)
    for _ in range(128):
        speeds = []
        for k in range(1, n):
            sign = (1, -1)[rng.randrange(2)]
            j = rng.randrange(8)
            speeds.append((sign * k) % p + p * j)
        yield tuple(sorted(speeds))


def near_mask(p, n, observer, numerator):
    """All OTHER residues that come too close by the physical distance test."""
    mask = 0
    for rival in range(p):
        if rival != observer:
            tick = (numerator * (rival - observer)) % p
            if n * min(tick, p - tick) < p:
                mask |= 1 << rival
    return mask


def census(p):
    n = (p + 1) // 2
    pair_midpoints = [[(u + v) * pow(2, -1, p) % p for v in range(p)] for u in range(p)]
    forbidden = [[near_mask(p, n, x, a) for a in range(1, p)] for x in range(p)]
    counts = [0, 0, 0]
    all_speeds = set(range(p))
    for speeds in combinations(range(p), n):
        holes = all_speeds.difference(speeds)
        midpoints = {pair_midpoints[u][v] for u, v in combinations(holes, 2)}
        missed = set(speeds).difference(midpoints)
        mask = sum(1 << v for v in speeds)
        direct_misses = {x for x in speeds if all(mask & near for near in forbidden[x])}
        assert direct_misses == missed and len(missed) <= 2, (p, speeds, missed, direct_misses)
        if len(missed) == 2:
            x, y = sorted(missed)
            step = 2 * (y - x) % p
            assert holes == {(x + k * step) % p for k in range(1, n)}
            assert set(speeds) == {(y + k * step) % p for k in range(n)}
        counts[len(missed)] += 1
    two = comb(p, 2)
    one = p * 2 ** (n - 1) - 2 * two
    expected = [comb(p, n) - one - two, one, two]
    assert counts == expected
    return {"n": n, "p": p, "lineups": sum(counts), "missed_zero_one_two": counts,
            "observer_queries_checked": n * sum(counts)}


def physical_distance(speeds, time):
    p = time.denominator
    return Fraction(min(min(v * time.numerator % p, -v * time.numerator % p) for v in speeds), p)


def shift_time(v, n):
    p = 2*n - 1
    a = pow(v, -1, p)
    return Fraction(a, p) + (Fraction(1, n) - Fraction(1, p)) / v


def one_rival(speeds, n):
    p = 2*n - 1
    assert {min(v % p, -v % p) for v in speeds} == set(range(1, n))
    maximum = max(speeds)
    a = pow(maximum, -1, p)
    rivals = [v for v in speeds if min(a * v % p, -a * v % p) == 2]
    assert len(rivals) == 1
    rival = rivals[0]
    positive = a * rival % p == 2
    return positive or (n-1)*rival <= maximum, maximum, rival, positive


def lift_test(n):
    scores = dict.fromkeys(("rows", "shift", "three_jumps", "both", "shift_only",
                            "jumps_only", "neither", "positive_two", "negative_two_small"), 0)
    for speeds in skew_rows(n):
        hit, maximum, rival, positive = one_rival(speeds, n)
        t = shift_time(maximum, n)
        assert hit == (physical_distance(speeds, t) >= Fraction(1, n))
        result = jumps(speeds, n)
        jump = result is not None
        if jump:
            assert physical_distance(speeds, result[1]) >= Fraction(1, n)
        scores["rows"] += 1
        scores["shift"] += hit
        scores["three_jumps"] += jump
        scores["positive_two"] += positive
        scores["negative_two_small"] += not positive and hit
        if hit and jump:
            scores["both"] += 1
        elif hit:
            scores["shift_only"] += 1
        elif jump:
            scores["jumps_only"] += 1
        else:
            scores["neither"] += 1
    return {"n": n, "p": 2*n-1, **scores}


def controls():
    speeds = (8, 9, 10)
    good, maximum, rival, _ = one_rival(speeds, 4)
    assert not good and rival == 8
    assert shift_time(maximum, 4) == Fraction(29, 40)
    assert physical_distance(speeds, Fraction(29, 40)) == Fraction(1, 5)
    assert physical_distance(speeds, Fraction(1, 18)) == Fraction(4, 9)
    # All five single-blocker choices at this specified chart fail.
    speeds = (19, 21, 39, 46, 51)
    assert all(physical_distance(speeds, shift_time(v, 6)) < Fraction(1, 6) for v in speeds)
    assert physical_distance(speeds, Fraction(1, 114)) == Fraction(1, 6)
    return {"fastest_failure": {"speeds": [8, 9, 10], "time": "29/40", "gap": "1/5",
                                "valid_time": "1/18", "valid_gap": "4/9"},
            "all_single_shifts_fail": list(speeds)}


if __name__ == "__main__":
    output = {"field_census": [census(p) for p in (5, 7, 11, 13, 17, 19)],
              "skew_lifts": [lift_test(n) for n in (7, 10, 16, 22, 1000)],
              "controls": controls()}
    (HERE / "roles-results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
