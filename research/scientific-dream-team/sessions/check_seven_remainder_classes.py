"""Exact examples and residue counts for Session 18. Run with Python 3.9+."""
from fractions import Fraction
from math import isqrt, lcm

P = 500_009
PAIRS = 499_999
OLD = 2 + 2 * PAIRS
TOTAL = OLD + 1
CLASSES = (1, 2, 3)


def distance_ticks(value, modulus):
    residue = value % modulus
    return min(residue, modulus - residue)


def old_speeds(p, pairs):
    yield p
    for i in range(pairs):
        a = 1 + 3 * i // pairs
        yield i * p + a
        yield (i + 1) * p - a


def folded_ticks(p, b, j):
    return min(distance_ticks(a * (b * j + 1), p) for a in CLASSES)


def excluded_x(p, radius):
    return {
        k * pow(a, -1, p) % p
        for a in CLASSES
        for k in range(-radius, radius + 1)
    }


def check_old_pictures():
    # Each of the three residue blocks has 14 consecutive indices in this analogue.
    small = list(old_speeds(53, 42))
    for b in range(2, 14):
        for j in range(53):
            direct = min(distance_ticks(v * (b * j + 1), b * 53) for v in small)
            assert direct == folded_ticks(53, b, j)
    counts = []
    for b in range(2, 14):
        radius = (b * P - 1) // OLD
        counts.append(P - len(excluded_x(P, radius)))
    assert counts == [500002, 500002, 499998, 499998, 499994, 499994,
                      499990, 499990, 499984, 499984, 499982, 499982]
    for b, j in [(2, P // 6), (13, P // 5)]:
        direct = min(distance_ticks(v * (b * j + 1), b * P) for v in old_speeds(P, PAIRS))
        assert direct == folded_ticks(P, b, j)
    return counts


def check_newcomers():
    # On thirds, unit speed 5 can strictly spoil one retained observation.
    safe = lost = 0
    for j in range(P):
        if OLD * folded_ticks(P, 3, j) >= 3 * P:
            safe += 1
            lost += TOTAL * distance_ticks(5 * (3 * j + 1), 3 * P) < 3 * P
    assert (safe, lost) == (500002, 1)
    assert Fraction(2, 3 * P) > Fraction(1, TOTAL)

    # Half-turns with the slow rational entrant, then a single common translation.
    w = Fraction(1, 2 * TOTAL)
    assert w < Fraction(1, TOTAL)
    assert w * TOTAL == Fraction(1, 2)
    assert Fraction(1, 2) - w > Fraction(1, TOTAL)

    # First usable denominator 13, then the case where all denominators divide h.
    h = lcm(*range(2, 13))
    assert h % 13 and all(h % b == 0 for b in range(2, 13))
    h = lcm(h, 13)
    delta = Fraction(1, TOTAL * P * h)
    assert Fraction(3, 2 * P) - P**2 * delta > Fraction(1, OLD)
    assert P - len(excluded_x(P, 2)) == 499998
    assert P * h * delta == Fraction(1, TOTAL)


if __name__ == "__main__":
    assert all(P % d for d in range(2, isqrt(P) + 1))
    print("Old-safe observations for b = 2 through 13:", check_old_pictures())
    check_newcomers()
    print("Full smaller clock, selected million-hand pictures, and newcomer controls passed.")
