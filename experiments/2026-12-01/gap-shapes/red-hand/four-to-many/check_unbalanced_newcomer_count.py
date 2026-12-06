"""Exact checks for UNBALANCED_NEWCOMER_COUNT.md. Run with Python 3."""

from fractions import Fraction
from math import gcd, isqrt, lcm

P = 500_009
OUTER = 499_999
OLD = 2 + 2 * OUTER
N = OLD + 1


def abs_residue(numerator, denominator):
    r = numerator % denominator
    return min(r, denominator - r)


def old_opponents(p, outer):
    yield p
    for i in range(outer):
        yield 1 + i * p
        yield (i + 1) * p - 1


def direct_gap(p, outer, t):
    a, d = t.as_integer_ratio()
    return Fraction(min(abs_residue(v * a, d) for v in old_opponents(p, outer)), d)


def fold_gap(p, b, j):
    return Fraction(abs_residue(b * j + 1, p), b * p)


def survey(label, speed, b, stride, shift, expected, *, start=0, show_hits=False):
    # Times are shift + (start + stride*j + 1/b)/p. Retain every old-safe index.
    assert gcd(stride, P) == 1 and 2 <= b <= OUTER
    a, d = speed.as_integer_ratio()
    time_den = b * P
    phase_den = time_den * d
    phase_start = a * (b * start + 1 + shift * time_den)
    phase_step = a * b * stride
    old_safe = hits = collisions = 0
    first_hits = []
    for j in range(P):
        old_numerator = abs_residue(b * (start + stride * j) + 1, P)
        if OLD * old_numerator < time_den:
            continue
        old_safe += 1
        gap = abs_residue(phase_start + j * phase_step, phase_den)
        collisions += gap == 0
        if N * gap < phase_den:
            hits += 1
            if show_hits:
                first_hits.append((j, Fraction(gap, phase_den)))
    assert (old_safe, hits, collisions) == expected, (label, old_safe, hits, collisions)
    print(f"{label}: {old_safe} old-safe, {hits} spoiled, {collisions} exact collisions")
    if show_hits:
        print(f"  windings j and newcomer distances: {first_hits}")


def rational_half_grid(speed):
    """Choose one common start and stride for a nonintegral rational speed."""
    a, d = speed.as_integer_ratio()
    assert d >= 2
    if a % P:
        modulus = P * d
        stride = pow(a, -1, modulus)
        target = (modulus - a - (P - 1)) // 2
        start = (stride * target) % modulus
    else:
        h = a // P
        stride = d
        start = (pow(h, -1, d) * ((d - h) // 2)) % d
    return start, stride


def main():
    assert all(P % q for q in range(2, isqrt(P) + 1))
    # Exhaust all old hands and all indices in an independent smaller analogue.
    for b in range(2, 14):
        for j in range(29):
            t = Fraction(b * j + 1, b * 29)
            assert direct_gap(29, 19, t) == fold_gap(29, b, j)
    # Direct million-hand cross-checks near red, far from red, and at a collision.
    for b, j in [(2, 1), (2, (P - 1) // 2), (2, P // 4), (13, 1)]:
        t = Fraction(b * j + 1, b * P)
        assert direct_gap(P, OUTER, t) == fold_gap(P, b, j)

    survey("unit speed 3", 3, 2, 1, 0, (500006, 2, 0), show_hits=True)
    survey("unit speed 5 on thirds", 5, 3, 1, 0, (500006, 1, 0), show_hits=True)
    d = 2 * N
    for label, w in [("near red", Fraction(1, d)), ("near twice p", 2 * P + Fraction(1, d))]:
        survey(label + ", fixed times", w, 2, 1, 0, (500006, 500006, 0))
        survey(label + ", N periods later", w, 2, 1, N, (500006, 0, 0))
        survey(label + ", stride D", w, 2, d, 0, (500006, 0, 0))
    survey("denominator divisible by p", Fraction(1, P), 2, 1, P // 2, (500006, 0, 0))
    survey("numerator divisible by p", Fraction(P, 2), 2, 2, 0, (500006, 0, 0))
    for w in (Fraction(5, 2), Fraction(3, P), Fraction(P, 2),
              Fraction(7 * P, 11), Fraction(2 * P * d + 1, d)):
        start, stride = rational_half_grid(w)
        survey(f"adaptive half-grid for {w}", w, 2, stride, 0, (500006, 0, 0), start=start)
    survey("twice p on thirds", 2 * P, 3, 1, 0, (500006, 0, 0))
    survey("smallest missing divisor 13", P * lcm(*range(2, 13)), 13, 1, 0, (499996, 0, 0))

    # Edge case. Check the guard by a Lipschitz bound, then inspect the original
    # speeds directly at the smallest retained positive half-grid time plus delta.
    h = lcm(*range(2, 14))
    w = P * h
    delta = Fraction(1, N * w)
    worst_displacement = (P * OUTER - 1) * delta
    assert Fraction(3, 2 * P) - worst_displacement > Fraction(1, OLD)
    assert sum(abs_residue(2 * j + 1, P) >= 3 for j in range(P)) == 500004
    t = Fraction(3, 2 * P) + delta
    assert direct_gap(P, OUTER, t) > Fraction(1, OLD)
    phase = w * t
    gap = Fraction(abs_residue(phase.numerator, phase.denominator), phase.denominator)
    assert gap == Fraction(1, N)
    print(f"common detuning: at least {P-5} old-safe; newcomer exactly 1/{N} at every observation")


if __name__ == "__main__":
    main()
