"""Exact checks for Session 17. Run with Python 3 from the repository root."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import ceil, floor, gcd


def gap(d, t):
    return min(d*t % 1, -d*t % 1)


def clearance(speeds, t):
    return min(gap(d, t) for d in speeds)


def find_witness(speeds, interval, m):
    """A first success is the left endpoint or a departure from an open bad arc."""
    left, right = interval
    rho = F(1, m)
    candidates = {left, right}
    for d in speeds:
        for j in range(ceil(d*left - rho), floor(d*right - rho) + 1):
            candidates.add((j + rho)/d)
    return next((t for t in sorted(candidates) if clearance(speeds, t) >= rho), None)


def restricted_max(speeds, intervals):
    """Interior peaks occur at a hand's cusp or where opposite slopes meet."""
    moduli = {a+b for a, b in combinations_with_replacement(speeds, 2)}
    candidates = set()
    for left, right in intervals:
        candidates.update((left, right))
        for q in moduli:
            for j in range(ceil(left*q), floor(right*q) + 1):
                candidates.add(F(j, q))
    values = {t: clearance(speeds, t) for t in candidates}
    best = max(values.values())
    return best, sorted(t for t, v in values.items() if v == best), len(candidates)


def first_intervals(d):
    return [(F(j*d + 1, 11*d), F(j*d + 10, 11*d)) for j in range(11)]


def prime_factors(n):
    p = 2
    out = set()
    while p*p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def check_literature_and_team_controls():
    seed = (24, 135, 137, 166, 171, 183, 218, 239, 286, 602)
    result = restricted_max(seed, first_intervals(286))
    assert result[:2] == (F(29, 320), [F(117, 320)])
    speeds = (12*seed[0]+11, *(12*v for v in seed[1:]))
    a, b = 12*137, 12*183
    assert gcd(*speeds) == 1
    assert speeds[0] % 23 == 0
    best, when, count = restricted_max(speeds, first_intervals(12*286))
    assert (best, when) == (F(29, 320), [F(1397, 3840)])
    assert [d for d in speeds if gap(d, when[0]) == best] == [a, b]
    assert F(1, 11)-best == F(1, 3520)
    primes = prime_factors(a+b) | prime_factors(b-a)
    assert primes == {2, 3, 5, 23}
    assert all(any(d % p == 0 for d in speeds) for p in primes)
    assert (12*171-a) % 17 == 0
    assert [17*gap(d, F(4, 17)) for d in speeds] == [6,3,3,5,3,5,8,3,8,4]
    for q, t in [(a+b, F(1, 768)), (b-a, F(1, 92))]:
        assert (q*t).denominator == 1 and clearance(speeds, t) >= F(1, 11)
    print("Distinct candidates for the eleven-hand maxima (seed, changed):", result[2], count)

    small = (1, 3, 4)
    assert clearance(small, F(1, 5)) == F(1, 5)
    assert all(clearance(small, F(j, q)) < F(1, 4)
               for q in (3, 5) for j in range(q))
    assert clearance(small, F(3, 7)) == F(2, 7)
    # A tight full clock, with only the endpoints passing in a full period.
    assert restricted_max(tuple(range(1, 6)), [(F(0), F(1))])[:2] == (
        F(1, 6), [F(1, 6), F(5, 6)])


def check_fast_additions():
    example = (1, 2, 3, 12, 16)
    assert clearance(example[:3], F(1, 4)) == F(1, 4)
    assert clearance(example, F(1, 4)) == 0
    assert clearance(example, F(19, 72)) == F(1, 6)
    assert find_witness((16, 25), (F(19, 40), F(21, 40)), 5) is None

    count = 0
    for m in range(6, 31):
        for k in range(2, (m+2)//4 + 1):
            s = m-k
            slow = tuple(range(1, s))
            for v in (s*(s-1), s*(s-1)+1):
                for step in (1, s, 2*v, 3*v+1):
                    fast = tuple(v+i*step for i in range(k))
                    radius = F(k, m*v)
                    t0 = F(1, s)
                    interval = (t0-radius, t0+radius)
                    t = find_witness(slow + fast, interval, m)
                    assert t is not None and clearance(slow+fast, t) >= F(1, m)
                    count += 1
    print("Fast-batch clocks checked inside the predicted closed interval:", count)


if __name__ == "__main__":
    check_literature_and_team_controls()
    check_fast_additions()
