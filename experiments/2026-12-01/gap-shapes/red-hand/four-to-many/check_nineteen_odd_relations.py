"""Test the two signed-relation screens on the frozen nineteen-hand panels."""
import argparse
import csv
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path

from check_nineteen_edge_schedule import N, distance, edge_time, rank_dials, tight_clocks

SESSIONS = Path(__file__).resolve().parents[5] / "research/scientific-dream-team/sessions"
sys.path.insert(0, str(SESSIONS))
from check_one_more_runner import windows

# Each indexed list has at most 19 coordinates, and 3**19 < 2**32.
BITS = 32
MASK = (1 << BITS) - 1
DEN = 10**13
LOW = 278457591690
HIGH = LOW + 1


def tangent_polynomial(z):
    # Imaginary part of (1+i*sqrt(x))**19 divided by sqrt(x), at x=z/DEN.
    return sum((-1)**j * comb(19, 2*j+1) * z**j * DEN**(9-j) for j in range(10))


def half_counts(ds):
    """At each signed sum, pack support counts as digits in base 2**32."""
    counts = {0: 1}
    for d in ds:
        new = counts.copy()
        for s, packed in counts.items():
            used = packed << BITS
            for target in (s - d, s + d):
                new[target] = new.get(target, 0) + used
        counts = new
    return counts


@lru_cache(maxsize=None)
def histogram(ds):
    middle = len(ds) // 2
    left = half_counts(ds[:middle])
    right = half_counts(ds[middle:])
    packed = sum(n * right.get(-s, 0) for s, n in left.items())
    return tuple((packed >> (BITS*i)) & MASK for i in range(len(ds)+1))


def screen(ds):
    h = histogram(ds)
    k = len(ds)
    # 2**k times (the theorem's right side minus its left side) = A + B*w.
    # h[0]=1 supplies the constant term; the zero vector is not an even relation.
    weights = [(-1)**s * count * (1 << (k-s)) for s, count in enumerate(h)]
    a = sum(weights)
    b = sum((2*s-k)*n for s, n in enumerate(weights))
    endpoints = (a*DEN+b*LOW, a*DEN+b*HIGH)
    if min(endpoints) > 0:
        positive = True
    elif max(endpoints) <= 0:
        positive = False
    else:
        raise ArithmeticError("Refine the enclosure for this input.")
    no_odd = not any(h[1::2])
    assert not no_odd or positive
    return no_odd, positive


@lru_cache(maxsize=None)
def reference(ds, direct):
    if direct and all(N * distance(d, direct) > direct for d in ds):
        return "strict"  # the actual rational time 1/direct already proves it
    parts = windows(ds, Fraction(1, N))
    if any(a < b for a, b in parts):
        return "strict"
    return "edge only" if parts else "no opening"


def dial_witness(ds):
    """Exact quadrature for the paper's polynomial guarantees a tick if the score passes."""
    q = sum(ds) + 1
    for a in range(1, q//2 + 1):
        if all(N*distance(a*d, q) > q for d in ds):
            return Fraction(a, q)
    raise AssertionError("positive certificate but no strict grid witness")


def compact_clocks():
    for omitted in combinations(range(1, 20), 2):
        yield tuple(v for v in range(21) if v not in omitted)


def evaluate(name, clocks, writer):
    totals = {"direct": Counter(), "miss": Counter()}
    for index, clock in enumerate(clocks, 1):
        for red in clock:
            ds = tuple(sorted(abs(v-red) for v in clock if v != red))
            unique = tuple(sorted(set(ds)))
            q = next((q for q in range(2, N+1) if all(d % q for d in ds)), 0)
            stats = totals["direct" if q else "miss"]
            oracle = reference(unique, q)
            no_odd, weighted = screen(ds)
            dedup_no_odd, dedup_weighted = screen(unique)
            assert oracle != "no opening"
            assert not (weighted or dedup_weighted) or oracle == "strict"
            stats.update(["rows", oracle])
            for key, flag in (("no odd", no_odd), ("weighted", weighted),
                              ("unique no odd", dedup_no_odd), ("unique weighted", dedup_weighted),
                              ("new from unique", dedup_weighted and not weighted),
                              ("lost on unique", weighted and not dedup_weighted),
                              ("triple", bool(histogram(ds)[3]))):
                if flag:
                    stats[key] += 1
            repeat = 0
            tick = None
            if not q:
                choices = rank_dials(ds)
                first = bool(choices and edge_time(ds, *choices[0][1:]) is not None)
                if weighted:
                    stats["weighted and first schedule missed"] += not first
                else:
                    for d in unique:
                        extended = tuple(sorted((*ds, d)))
                        if screen(extended)[1]:
                            repeat = d
                            stats["one extra copy"] += 1
                            stats["extra copy and first schedule missed"] += not first
                            assert oracle == "strict"
                            break
                if weighted or repeat:
                    represented = (*ds, repeat) if repeat else ds
                    tick = dial_witness(represented)
                    stats["verified dial"] += 1
            if writer:
                writer.writerow([name, index, red, q, oracle, no_odd, weighted,
                                 dedup_no_odd, dedup_weighted, repeat, tick, *histogram(ds)])
    for key, stats in totals.items():
        print(name, key, dict(stats), flush=True)
    return totals


def controls():
    assert DEN < 40*LOW and LOW < HIGH and 32*HIGH < DEN
    assert tangent_polynomial(LOW) > 0 > tangent_polynomial(HIGH)
    assert 3**19 < 2**BITS and 19*HIGH < DEN
    small = (1, 1, 2, 3, 7)
    brute = Counter(sum(abs(e) for e in eps) for eps in product((-1, 0, 1), repeat=len(small))
                    if sum(e*d for e, d in zip(eps, small)) == 0)
    assert histogram(small) == tuple(brute[i] for i in range(6))
    regular = tuple(range(1,19))
    square = tuple(sorted([19,123,161,332]+[1+19*j for j in range(19) if j not in (0,1,2,3,6)]))
    for ds, triples in ((regular,144),(square,24)):
        assert len(ds)==18 and histogram(ds)[3]==triples and screen(ds)==(False,False)
    assert min(distance(2*d,25) for d in square)==2
    assert reference(regular,19)=="edge only"
    example = tuple(d for d in range(1,21) if d not in (1,4))
    repeated = tuple(sorted((*example,8)))
    assert not screen(example)[1] and screen(repeated)[1]
    assert dial_witness(repeated) == Fraction(3,107)
    assert min(distance(3*d,107) for d in example) == 6
    for pair_start in (*range(138, 155), 306):
        ds = (*range(1,17), pair_start, pair_start+1)
        assert not screen(ds)[1]
        assert all(not screen(tuple(sorted((*ds, d))))[1] for d in ds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="optional row-level indexed histograms")
    args = parser.parse_args()
    controls()
    out = args.csv.open("w", newline="") if args.csv else None
    try:
        writer = csv.writer(out) if out else None
        if writer:
            writer.writerow(["panel", "clock", "red", "direct_denominator", "reference",
                             "no_odd", "weighted", "dedup_no_odd", "dedup_weighted", "repeated_speed", "strict_witness",
                             *(f"support_{i}" for i in range(19))])
        compact = evaluate("compact", compact_clocks(), writer)
        paired = evaluate("paired", tight_clocks(), writer)
        keys = ("rows", "no odd", "triple", "weighted", "one extra copy", "verified dial",
                "weighted and first schedule missed", "extra copy and first schedule missed", "strict")
        assert tuple(compact["miss"][k] for k in keys) == (162, 0, 162, 4, 4, 8, 0, 2, 162)
        assert tuple(paired["miss"][k] for k in keys) == (107, 0, 107, 84, 15, 99, 8, 1, 107)
        for group, counts in ((compact, (3087, 50, 4)), (paired, (2325, 1958, 0))):
            assert tuple(group["direct"][k] for k in ("rows", "weighted", "edge only")) == counts
            assert group["direct"]["no odd"] == 0
    finally:
        if out:
            out.close()


if __name__ == "__main__":
    main()
