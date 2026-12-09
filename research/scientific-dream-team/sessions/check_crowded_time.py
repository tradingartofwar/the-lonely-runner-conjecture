"""Exact checks for moving the clock by fractions of a turn of the time dial."""

from fractions import Fraction
from itertools import combinations


def gap(d, t):
    return min(d * t % 1, -d * t % 1)


def blockers(speeds, n, t):
    return {d for d in speeds if gap(d, t) < Fraction(1, n)}


def shifts(speeds, n, p, t):
    return [blockers(speeds, n, t + Fraction(j, p)) for j in range(p)]


def lower_bound(speeds, n, p, t):
    fixed = [d for d in speeds if d % p == 0]
    if any(gap(d, t) < Fraction(1, n) for d in fixed):
        return 0
    other = [d for d in speeds if d % p]
    costly = sum(
        gap(d, t) >= Fraction(1, n) and (p * d * t).denominator != 1
        for d in other
    )
    return max(0, len(fixed) - costly - (n - p))


def audit_examples():
    speeds = (2, 4, 10, 11)
    assert shifts(speeds, 5, 5, Fraction(1, 50)) == [{2, 4}, {4}, {2}, {11}, {11}]
    assert shifts(speeds, 5, 5, Fraction(2, 55)) == [{2, 4}, {4}, {2}, {11}, set()]
    assert lower_bound(speeds, 5, 5, Fraction(2, 55)) == 1
    assert [gap(d, Fraction(46, 55)) for d in speeds] == [
        Fraction(k, 55) for k in (18, 19, 20, 11)
    ]

    speeds = (1, 2, 3, 5, 7, 8)
    # All test predicates change only at these events. Reflection halves the period.
    cuts = sorted({Fraction(1, 2)} | {
        Fraction(k, 7 * d) for d in speeds for k in range(7 * d // 2 + 1)
    })
    probes = cuts + [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]
    assert len(probes) == 141
    assert all(lower_bound(speeds, 7, 7, t) == 0 for t in probes)
    assert shifts(speeds, 7, 7, Fraction(1, 49)) == [
        {1, 2, 3, 5}, set(), {3}, {2}, {5}, {8}, {1, 8}
    ]
    assert [gap(d, Fraction(8, 49)) for d in speeds] == [
        Fraction(k, 49) for k in (8, 16, 24, 9, 7, 15)
    ]


def opens_during_first_interval(speeds, p, d):
    # At the left endpoint of any opening a hand exits the strict forbidden arc.
    # The interval's own left endpoints are all exits of d.
    for v in speeds:
        for k in range(v):
            numerator = p * k + 1
            denominator = p * v
            # p*t modulo 1 must lie in [1/d,(p-1)/d].
            offset = (numerator % v) * d
            if v <= offset <= (p - 1) * v and all(
                p * min(numerator * s % denominator, -numerator * s % denominator)
                >= denominator for s in speeds
            ):
                return True
    return False


def audit_residue_rule():
    cases = 0
    first_layers_closed = 0
    for p in (5, 7, 11):
        d = 2 * p
        candidates = [v for v in range(1, min(d, p + 3)) if v % p]
        for slow in combinations(candidates, p - 3):
            for fast in range(d + 1, 4 * d + 1):
                if fast % p == 0:
                    continue
                k = fast // d
                forbidden = {-pow(v, -1, p) % p for v in slow}
                h_inv = pow(fast, -1, p)
                forbidden.update((-k * h_inv % p, -(k + 1) * h_inv % p))
                speeds = (*slow, d, fast)
                modulus = p * d
                for j in range(1, p):
                    numerator = 1 + j * d
                    actual = all(
                        min(v * numerator % modulus, -v * numerator % modulus) >= d
                        for v in speeds
                    )
                    assert actual == (j not in forbidden)
                if all(j in forbidden for j in range(1, p)):
                    first_layers_closed += 1
                    assert opens_during_first_interval(speeds, p, d)
                cases += 1
    return cases, first_layers_closed


def audit_count():
    cases = 0
    for n in range(4, 9):
        for speeds in combinations(range(1, n + 3), n - 1):
            for p in (3, 5, 7):
                if p > n or all(v % p for v in speeds):
                    continue
                # Include every event for grid alignment and strict boundary crossings
                # in [0,1/2], plus an interior point of each intervening interval.
                cuts = {Fraction(1, 2)}
                for d in speeds:
                    cuts.update(Fraction(k, p*d) for k in range(p*d//2 + 1))
                    cuts.update(Fraction(k, n*d) for k in range(n*d//2 + 1)
                                if k % n in (1, n-1))
                edges = sorted(cuts)
                probes = edges + [(a+b)/2 for a, b in zip(edges, edges[1:])]
                for t in probes:
                    predicted = lower_bound(speeds, n, p, t)
                    if predicted:
                        actual = sum(not row for row in shifts(speeds, n, p, t)[1:])
                        assert actual >= predicted
                        cases += 1
    return cases


if __name__ == "__main__":
    audit_examples()
    print("Residue panel and fully blocked first layers reopened:", audit_residue_rule())
    print("Positive count certificates checked:", audit_count())
