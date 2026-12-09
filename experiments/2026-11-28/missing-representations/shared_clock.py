"""Exact counterchecks for the shared integer lap choice of an anchored runner."""
from fractions import Fraction as F
from itertools import combinations
import json
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from lonely_runner.checker import feasible_intervals


def clearance(speeds, t):
    return min(min((v * t) % 1, (-v * t) % 1) for v in speeds)


def blocked(m, v, n):
    """Physical times t=(j+1/n)/m that fail just this opponent."""
    d = gcd(m, v)
    h, a = m // d, v // d
    bad = set()
    for j in range(m):
        residue = (a * (n * j + 1)) % (n * h)
        outside = residue < h or residue > n * h - h
        time = F(n * j + 1, n * m)
        assert outside == (clearance((v,), time) < F(1, n))
        if outside:
            bad.add(j)
    return bad


def compare(m, fixed, last, expected_counts, total, expected_lifts):
    """The last opponent is replaced while the slot labels stay fixed."""
    n = len(fixed) + 3
    speeds = (m, *fixed, last)
    masks = [blocked(m, v, n) for v in speeds[1:]]
    for size, expected in enumerate(expected_counts, 1):
        measured = [len(set.intersection(*subset)) for subset in combinations(masks, size)]
        assert measured == expected
    assert len(set.intersection(*masks)) == total
    survivors = sorted(set(range(m)).difference(*masks))
    assert survivors == expected_lifts
    # All possible opening anchors collectively recover the actual first time.
    entries = [F(n * j + 1, n * w) for w in speeds for j in range(w)
               if clearance(speeds, F(n * j + 1, n * w)) >= F(1, n)]
    full_period = feasible_intervals(speeds, F(1, n))
    assert min(entries) == full_period[0][0]
    print(f"N={n}, anchor={m}, final speed={last}, safe lifts={survivors}")


def crt_witness(m, others):
    """Construct one joint half-turn lift using local inverses and CRT."""
    mods = [m // gcd(m, v) for v in others]
    assert all(h >= 2 for h in mods)
    assert all(gcd(h, k) == 1 for h, k in combinations(mods, 2))
    modulus = prod(mods)
    j = 0
    for v, h in zip(others, mods):
        a = v // gcd(m, v)
        # Nearest integer b to h/2 - a/2, rounding upward in a tie.
        b = (h - a + 1) // 2
        local = (b * pow(a, -1, h)) % h
        cofactor = modulus // h
        j += local * cofactor * pow(cofactor, -1, h)
    return F(2 * (j % modulus) + 1, 2 * m)


def primes(count):
    answer = []
    value = 3
    while len(answer) < count:
        if all(value % p for p in answer if p * p <= value):
            answer.append(value)
        value += 2
    return answer


def check_pair_control():
    speeds = (22, 25, 29, 32, 81, 82, 89)
    real_counts = (3, 2, 3, 6, 15, 13, 18)
    n = len(speeds) + 1
    path = Path(__file__).with_name("shared-clock-pair-control.json")
    tables = json.loads(path.read_text())
    assert {int(anchor) for anchor in tables} == set(speeds)
    for m, expected in zip(speeds, real_counts):
        rivals = [v for v in speeds if v != m]
        bad = [blocked(m, v, n) for v in rivals]
        assert len(set(range(m)).difference(*bad)) == expected
        table = tables[str(m)]
        assert all(0 < mask < 1 << len(rivals) and count > 0 for mask, count in table)
        assert len({mask for mask, _ in table}) == len(table)
        assert sum(count for _, count in table) == m
        for size in (1, 2):
            for subset in combinations(range(len(rivals)), size):
                bits = sum(1 << i for i in subset)
                abstract = sum(count for mask, count in table if mask & bits == bits)
                physical = len(set.intersection(*(bad[i] for i in subset)))
                assert abstract == physical
    print("Seven abstract fully covered clocks match every physical singleton and pair count.")


if __name__ == "__main__":
    check_pair_control()
    pair = [[2, 2, 2], [1, 1, 1]]
    compare(4, (3, 7), 2, pair, 0, [3])
    compare(4, (3, 7), 10, pair, 1, [])
    triple = [[8, 6, 8, 5], [2, 4, 2, 3, 2, 2], [1, 1, 1, 1]]
    compare(16, (12, 27, 40), 1, triple, 1, [6])
    compare(16, (12, 27, 40), 23, triple, 0, [])
    assert clearance((30, 42, 70, 105), F(53, 210)) == F(1, 3)
    for n in (5, 20, 1000):
        factors = primes(n - 2)
        m = prod(factors)
        speeds = [2 * (m // p) for p in factors]
        t = crt_witness(m, speeds)
        assert clearance((m, *speeds), t) == F(1, 3)
        print(f"N={n}, CRT half-turn witness has exact clearance 1/3")
