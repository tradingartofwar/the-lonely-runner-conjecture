"""Exact checks of signed classes and first denominators for Session 33."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def gap_ticks(speeds, a, d):
    return min(min(a * v % d, -a * v % d) for v in speeds)


def hits(speeds, d):
    n = len(speeds) + 1
    return {a for a in range(1, d // 2 + 1)
            if gcd(a, d) == 1 and n * gap_ticks(speeds, a, d) >= d}


def first_hit(speeds, limit):
    for d in range(2, limit + 1):
        winners = hits(speeds, d)
        if winners:
            a = min(winners)
            return Fraction(a, d), Fraction(gap_ticks(speeds, a, d), d)
    return None


def block(n, k):
    return (*range(1, n - 1), k * (n - 1))


def check_classes():
    count = 0
    for n in range(3, 33):
        p = 2*n - 1
        for k in range(1, 4*n + 1):
            speeds = block(n, k)
            assert bool(hits(speeds, n)) == (k % n != 0)
            predicted = {2} if k % p not in (0, 1, p - 1) else set()
            assert hits(speeds, p) == predicted
            assert all(n * gap_ticks(speeds, a, p) > p for a in predicted)
            even_hit = n % 2 == 0 and k % (2*n) not in (0, 1, 2*n - 1)
            assert hits(speeds, 2*n) == ({n - 1} if even_hit else set())
            if even_hit:
                assert gap_ticks(speeds, n - 1, 2*n) == 2
            count += 1
    print("Three-dial classifications checked:", count)


def check_firsts():
    count = 0
    for n in [*range(5, 33), 100]:
        examples = [(n, Fraction(2, 2*n - 1), Fraction(2, 2*n - 1)),
                    (2*n, Fraction(3, 3*n - 2), Fraction(3, 3*n - 2))]
        if n % 2 == 0:
            examples.append((n * (2*n - 3), Fraction(n - 1, 2*n), Fraction(1, n)))
        for k, time, gap in examples:
            actual = first_hit(block(n, k), time.denominator)
            assert actual == (time, gap), (n, k, actual)
            count += 1
            if n in (8, 100):
                print("N", n, "last speed", k * (n - 1), "time", time, "gap", gap)
    print("First-denominator cases checked:", count)


def check_short_prime():
    count = 0
    for n in range(3, 11):
        p = 2*n - 1
        if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            continue
        for rest in combinations(range(2, p), n - 2):
            speeds = (1, *rest)
            if n not in speeds or not any(v % (n - 1) == 0 for v in speeds):
                continue
            # These divisibility hypotheses suffice even without testing tightness.
            winners = hits(speeds, p)
            assert winners and all(n * gap_ticks(speeds, a, p) > p for a in winners)
            count += 1
    print("Short prime-dial controls checked:", count)


if __name__ == "__main__":
    check_classes()
    check_firsts()
    check_short_prime()
