"""Exact controls for the finite phase assignments in SHARED_PHASES.md."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm

from all_rows import clearance, distances, has_short_odd_relation, singletons


def strict_grid(magnitudes, n, first, last):
    for q in range(first, last + 1):
        for a in range(1, q // 2 + 1):
            if gcd(a, q) == 1 and all(n * min(a * u % q, -a * u % q) > q
                                       for u in magnitudes):
                return Fraction(a, q)
    return None


def replay_old_rows():
    counts = Counter()
    leftovers = set()
    for n in range(4, 8):
        for others in combinations(range(1, 11), n - 1):
            clock = (0,) + others
            for red in clock:
                d = distances(clock, red)
                if not has_short_odd_relation(d, n) or singletons(d, n):
                    continue
                counts['old residual'] += 1
                divisor = gcd(*d)
                u = tuple(value // divisor for value in d)
                if any(all(value % q for value in u) for q in range(2, n)):
                    counts['below N'] += 1
                elif strict_grid(u, n, n, 2 * n):
                    counts['N through 2N'] += 1
                elif u[-1] < (n - 1) * u[0]:
                    t = Fraction(1, u[0] + u[-1])
                    assert clearance(u, t) > Fraction(1, n)
                    counts['single interval'] += 1
                else:
                    counts['opposite pair'] += 1
                    leftovers.add((n, u))
                    times = [strict_grid(u, n, a + b, a + b)
                             for a, b in combinations(u, 2)]
                    assert any(t is not None for t in times)
    assert counts == {'old residual': 2402, 'below N': 1711, 'N through 2N': 635,
                      'single interval': 46, 'opposite pair': 10}
    assert leftovers == {(4, (1, 9, 10)), (4, (3, 7, 10)),
                         (5, (1, 4, 5, 9)), (5, (1, 8, 9, 10))}
    displayed = {
        (4, (1, 9, 10)): Fraction(3, 11),
        (4, (3, 7, 10)): Fraction(3, 13),
        (5, (1, 4, 5, 9)): Fraction(4, 13),
        (5, (1, 8, 9, 10)): Fraction(8, 17),
    }
    for (n, u), t in displayed.items():
        assert clearance(u, t) > Fraction(1, n)
    return dict(counts)


def paired_blocks(b, base):
    return (0, *(m * base ** j for j in range(b) for m in (1, 2)))


def block_control(b):
    n = 2 * b + 1
    k = 2 ** 20
    # delta = 1/3 - 1/N > 1/4 for the tested N. Then 1-4delta² < 3/4.
    assert Fraction(1, 3) - Fraction(1, n) > Fraction(1, 4)
    assert k // 3 > (n - 1) * (k.bit_length() + 1)  # (3/4)^3 < 1/2
    base = lcm(*range(1, 2 * n + 1)) * 20 * n * k
    assert base > 1 + 3 * (n - 1) * k
    clock = paired_blocks(b, base)
    t0 = Fraction(base, 3 * (base + 1))
    assert clearance(distances(clock, 0), t0) == t0
    for j in range(b):
        t = Fraction(1, 3 * base ** j)
        for red in (base ** j, 2 * base ** j):
            assert clearance(distances(clock, red), t) > Fraction(1, n)
    row = distances(clock, 0)
    assert any(u % 2 == 0 and u // 2 in row for u in row)
    assert all(any(u % q == 0 for u in row) for q in range(2, 2 * n + 1))
    assert all(((u + v) // gcd(u, v)) % n for u, v in combinations(row, 2))
    return n


def pencil_control(p):
    n = p + 2
    # One coordinate is beta. The other p are alpha + j beta.
    pencil = [(beta, *((alpha + j * beta) % p for j in range(p)))
              for alpha, beta in product(range(p), repeat=2)]
    assert all(0 in word for word in pencil)
    assert all(any(word[j] for word in pencil) for j in range(n - 1))
    assert all(sum(x == 0 for x in word) == 1 for word in pencil if any(word))
    chart4 = (2, *((1 + 2 * j) % 4 for j in range(p)))
    assert all(chart4)
    # Sufficient Fourier cutoff for fits on p marks, also for 4 marks (p>=5).
    k = 2 ** 25
    delta = Fraction(1, p) - Fraction(1, n)
    # (1-x)^ceil(1/x) <= exp(-1) < 1/2 for 0<x<1.
    inv = 1 / (4 * delta ** 2)
    chunk = -(-inv.numerator // inv.denominator)
    assert k // chunk > (n - 1) * (k.bit_length() + 1)
    base = 4 * n * lcm(*range(1, 2 * n + 1)) * k * p ** 2
    assert base > k * (1 + p * (p - 1) // 2)
    row = (1, *(base + j for j in range(p)))
    t = Fraction(1, 2) + Fraction(1, 4 * base)
    assert clearance(row, t) > Fraction(1, n)
    assert all(any(u % q == 0 for u in row) for q in range(2, 2 * n + 1))
    for u, v in combinations(row, 2):
        assert base % (n * gcd(u, v)) == 0
    return n


def larger_panel():
    # Fix the draw and the tests before scoring. Score all labels.
    result = {}
    for n in (17, 21, 31):
        counts = Counter()
        for case in range(48):
            def draw_key(v):
                return sha256(f'shared-phases/v1/{n}/{case}/{v}'.encode()).digest()
            clock = (0, *sorted(sorted(range(1, 5 * n + 1), key=draw_key)[:n - 1]))
            for red in clock:
                counts['rows'] += 1
                d = distances(clock, red)
                if not has_short_odd_relation(d, n) or singletons(d, n):
                    continue
                counts['residual'] += 1
                g = gcd(*d)
                u = tuple(v // g for v in d)
                if any(all(v % q for v in u) for q in range(2, n)):
                    counts['below N'] += 1
                elif strict_grid(u, n, n, 2 * n):
                    counts['N through 2N'] += 1
                else:
                    counts['no grid witness through 2N'] += 1
        result[n] = dict(counts)
    return result


if __name__ == '__main__':
    print(replay_old_rows())
    print("larger panel", larger_panel())
    for n in range(5, 65):
        band = tuple(range(2, n + 1))
        assert not singletons(band, n)
        assert clearance(band, Fraction(1, n + 2)) == Fraction(2, n + 2)
    for q in range(2, 65):
        initial = {(a, b) for a, b in product(range(q), repeat=2)
                   if (3 * a - 2 * b) % q == 0}
        assert initial == {(2 * z % q, 3 * z % q) for z in range(q)}
        for a, b in initial:
            labels = {2: a, 3: b}
            for j in range(4, q + 1):
                labels[j] = (labels[j - 2] + a) % q
            assert labels[q] == 0
    print("paired-block all-red checks", [block_control(b) for b in (10, 15, 24)])
    print("prime-dial and four-mark controls", [pencil_control(p) for p in (5, 7, 11, 19)])
