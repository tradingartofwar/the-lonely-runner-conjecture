"""Reproduce NINETEEN_EDGE_SCHEDULE.md with Python 3.9+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm
from random import Random

N = 19
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)
CONTROL = (0, 5, 12, 19, 38, 44, 86, 93, 122, 137, 259, 312, 340,
           432, 528, 630, 690, 800, 812)


def distance(n, q):
    r = n % q
    return min(r, q - r)


def rank_dials(ds):
    ranked = []
    for p in PRIMES:
        locked = [d for d in ds if d % p == 0]
        if not locked:
            continue
        w = min(locked)
        h = N * w
        if any(N * distance(d, h) < h for d in locked):
            continue
        # Count integers strictly between (p*d-p*w)/h and (p*d+p*w)/h.
        losses = sum((p*d + p*w - 1)//h - (p*d - p*w)//h
                     for d in ds if d % p)
        ranked.append((Fraction(p - losses, p), p, w))
    return sorted(ranked, reverse=True)


def edge_time(ds, p, w):
    den = N * w * p
    for j in range(p):
        a = N * w * j + p
        if all(N * distance(d * a, den) >= den for d in ds):
            return Fraction(a, den)
    return None


def check_panel(clocks):
    stats = Counter()
    for clock in clocks:
        for red in clock:
            ds = tuple(abs(v - red) for v in clock if v != red)
            if any(all(d % q for d in ds) for q in range(2, N + 1)):
                stats["direct"] += 1
                continue
            for i, (bound, p, w) in enumerate(rank_dials(ds)):
                witness = edge_time(ds, p, w)
                assert bound <= 0 or witness is not None
                if witness is not None:
                    key = "fallback" if i else ("count" if bound > 0 else "overlap")
                    stats[key] += 1
                    break
            else:
                stats["unresolved"] += 1
    return tuple(stats[s] for s in ("direct", "count", "overlap", "fallback", "unresolved"))


def tight_clocks():
    rng = Random(190018)
    for _ in range(128):
        yield tuple(sorted([0, 1, 359, 360, *rng.sample(range(2, 359), 15)]))


def controls():
    ds = CONTROL[1:]
    _, p, w = rank_dials(ds)[0]
    assert (p, w, edge_time(ds, p, w)) == (5, 5, Fraction(39, 95))
    assert min(distance(d * 39, 95) for d in ds) == 5
    close = (0, 1, *range(4, 21))
    ds = [abs(v - 1) for v in close if v != 1]
    _, p, w = rank_dials(ds)[0]
    assert (p, w) == (3, 3) and edge_time(ds, p, w) is None
    assert edge_time(ds, 19, 19) == Fraction(172, 361)
    assert min(distance(d * 11, 23) for d in ds) >= 2

    base = N * lcm(*range(2, 20))
    big = base * (2 * pow(base, -1, 23) % 23)
    ds = (*PRIMES, *range(big, big + 10))
    assert big == 57499762320 and len(ds) == 18
    assert all(any(d % q == 0 for d in ds) for q in range(2, 20))
    for p in PRIMES:
        assert min(d for d in ds if d % p == 0) == p
        assert big % (N * p) == 0 and edge_time(ds, p, p) is None
    assert min(distance(d, 23) for d in ds) == 2


if __name__ == "__main__":
    near = (tuple(v for v in range(21) if v not in omitted)
            for omitted in combinations(range(1, 20), 2))
    cases = (("consecutive", [tuple(range(19))], (19, 0, 0, 0, 0)),
             ("19 of 21", near, (3087, 20, 22, 120, 0)),
             ("previous control", [CONTROL], (18, 0, 1, 0, 0)),
             ("paired extremes", tight_clocks(), (2325, 51, 46, 10, 0)))
    for label, clocks, expected in cases:
        result = check_panel(clocks)
        assert result == expected, (label, result)
        print(label, result)
    controls()
    print("All controls passed, including the clock that defeats all eight primes.")
