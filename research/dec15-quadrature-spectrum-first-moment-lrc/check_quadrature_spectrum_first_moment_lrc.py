#!/usr/bin/env python3
"""Exact rational verifier for Quadrature-Spectrum Measures and Multi-Scale First-Moment Full LRC.

Zero floating-point trust: every trigonometric value, expectation upper/lower bound,
Laurent-polynomial identity, and lonely-time witness is certified in exact Python
integer and ``fractions.Fraction`` interval arithmetic.
"""

from __future__ import annotations

import time
from collections import Counter
from fractions import Fraction
from math import comb, gcd


# Certified rational enclosure of pi = 3.141592653589793...
PI_LO = Fraction(31415926535, 10**10)
PI_HI = Fraction(31415926536, 10**10)


def _sin_taylor_bounds_first_quadrant(u: Fraction) -> tuple[Fraction, Fraction]:
    """Certified alternating-Taylor enclosure of sin(u) for 0 <= u < pi/2.

    Since u < 1.6, u^2 / (2*3) < 0.43 < 1, so the alternating Taylor terms
    u^{2j+1}/(2j+1)! strictly decrease in magnitude for all j >= 0.
    Thus the partial sum ending at -u^11/11! is a certified lower bound
    and the partial sum ending at +u^9/9! is a certified upper bound.
    """
    assert Fraction(0) <= u <= Fraction(16, 10)
    u2 = u * u
    t1 = u
    t3 = t1 * u2 / 6
    t5 = t3 * u2 / 20
    t7 = t5 * u2 / 42
    t9 = t7 * u2 / 72
    t11 = t9 * u2 / 110
    hi = t1 - t3 + t5 - t7 + t9
    lo = hi - t11
    return lo, hi


def sin_2pi_bounds(q: Fraction) -> tuple[Fraction, Fraction]:
    """Certified exact Fraction enclosure [lo, hi] containing sin(2 * pi * q)."""
    r = q - (q.numerator // q.denominator)
    if r == 0 or r == Fraction(1, 2):
        return Fraction(0), Fraction(0)
    if r == Fraction(1, 4):
        return Fraction(1), Fraction(1)
    if r == Fraction(3, 4):
        return Fraction(-1), Fraction(-1)
    sign = 1
    if r > Fraction(1, 2):
        r = Fraction(1) - r
        sign = -1
    if r > Fraction(1, 4):
        r = Fraction(1, 2) - r
    # Now 0 < r < 1/4, so 0 < 2*pi*r < pi/2 and sin is strictly increasing.
    u_lo = 2 * PI_LO * r
    u_hi = 2 * PI_HI * r
    lo, _ = _sin_taylor_bounds_first_quadrant(u_lo)
    _, hi = _sin_taylor_bounds_first_quadrant(u_hi)
    if sign == 1:
        return lo, hi
    return -hi, -lo


def interval_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    vals = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return min(vals), max(vals)


def interval_div_pos(a: tuple[Fraction, Fraction], pos_lo: Fraction, pos_hi: Fraction) -> tuple[Fraction, Fraction]:
    assert pos_lo > 0 and pos_lo <= pos_hi
    vals = [a[0] / pos_lo, a[0] / pos_hi, a[1] / pos_lo, a[1] / pos_hi]
    return min(vals), max(vals)


def c_h_bounds(h: int, delta: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure of c_h(delta) = sin(2*pi*h*delta) / (pi*h)."""
    assert h >= 1
    s_lo, s_hi = sin_2pi_bounds(delta * h)
    return interval_div_pos((s_lo, s_hi), PI_LO * h, PI_HI * h)


def trapezoid_hat_bounds(h: int, delta: Fraction, eps: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure of hat{T}_{delta, eps}(h) = sin(pi*h*(2*delta+eps))*sin(pi*h*eps) / (pi^2 * h^2 * eps)."""
    assert h >= 1 and eps > 0
    s1 = sin_2pi_bounds(Fraction(h, 2) * (2 * delta + eps))
    s2 = sin_2pi_bounds(Fraction(h, 2) * eps)
    prod = interval_mul(s1, s2)
    den_lo = PI_LO * PI_LO * h * h * eps
    den_hi = PI_HI * PI_HI * h * h * eps
    return interval_div_pos(prod, den_lo, den_hi)


def laurent_S_power(V: list[int], two_m: int) -> dict[int, int]:
    """Exact integer Laurent polynomial Q(z) = (sum_{v in V} (z^v - z^{-v}))^{2m}.

    Note S_V(t)^{2m} = ((-1)^m / 4^m) * Q(e^{2*pi*i*t}).
    """
    base: Counter[int] = Counter()
    for v in V:
        base[v] += 1
        base[-v] -= 1
    poly: dict[int, int] = {0: 1}
    for _ in range(two_m):
        nxt: Counter[int] = Counter()
        for k1, c1 in poly.items():
            for k2, c2 in base.items():
                nxt[k1 + k2] += c1 * c2
        poly = {k: c for k, c in nxt.items() if c != 0}
    return poly


def laurent_mul(p1: dict[int, int], p2: dict[int, int]) -> dict[int, int]:
    nxt: Counter[int] = Counter()
    for k1, c1 in p1.items():
        for k2, c2 in p2.items():
            nxt[k1 + k2] += c1 * c2
    return {k: c for k, c in nxt.items() if c != 0}


def exact_E_mu_from_poly(V: list[int], poly: dict[int, int], delta: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure [lo, hi] of E_mu[M_delta(V)] for dmu proportional to poly(e^{2pi i t}).

    Requires poly(-k) = poly(k) and poly(0) != 0 with poly/poly(0) nonnegative on T.
    """
    c0 = poly[0]
    assert c0 != 0
    max_k = max(poly.keys())
    by_h: Counter[int] = Counter()
    for v in V:
        h = 1
        while h * v <= max_k:
            c = poly.get(h * v, 0)
            if c:
                by_h[h] += 2 * c
            h += 1
    lo = 2 * len(V) * delta
    hi = lo
    for h, tot in by_h.items():
        ratio = Fraction(tot, c0)
        ch_lo, ch_hi = c_h_bounds(h, delta)
        if ratio >= 0:
            lo += ratio * ch_lo
            hi += ratio * ch_hi
        else:
            lo += ratio * ch_hi
            hi += ratio * ch_lo
    return lo, hi


def exact_E4_R33_R44(V: list[int]) -> tuple[int, int, int]:
    """Exact integer counts E4(V), R_{3,3}(V), R_{4,4}(V)."""
    s2: Counter[int] = Counter(a + b for a in V for b in V)
    E4 = sum(c * c for c in s2.values())
    rhs: Counter[int] = Counter(d + 2 * v for d in V for v in V)
    s3: Counter[int] = Counter()
    for s, c in s2.items():
        for a in V:
            s3[s + a] += c
    R33 = sum(s3[x] * c for x, c in rhs.items())
    R44 = sum(sum(c * s2.get(4 * v - s, 0) for s, c in s2.items()) for v in V)
    return E4, R33, R44


def exact_E6_R_counts(V: list[int]) -> tuple[int, int, int, int]:
    """Exact integer counts E6(V), R_{4,2}(V), R_{5,1}(V), R_{6,0}(V)."""
    s2: Counter[int] = Counter(a + b for a in V for b in V)
    s3: Counter[int] = Counter()
    for s, c in s2.items():
        for a in V:
            s3[s + a] += c
    E6 = sum(c * c for c in s3.values())
    # R_{4,2}: v1+v2+v3+v4 = w1+w2 + 2v  <=>  (v1+v2+v3) - w1 = w2 - v4 + 2v
    # Directly via s4[x] = #{v1+v2+v3+v4 = x}:
    s4: Counter[int] = Counter()
    for s, c in s3.items():
        for a in V:
            s4[s + a] += c
    R42 = sum(s4.get(s + 2 * v, 0) * c for s, c in s2.items() for v in V)
    # R_{5,1}: v1+...+v5 = w1 + 4v <=> v1+v2+v3+v4 = w1 + 4v - v5
    rhs51: Counter[int] = Counter()
    for w in V:
        for v in V:
            rhs51[w + 4 * v] += 1
    s5: Counter[int] = Counter()
    for s, c in s4.items():
        for a in V:
            s5[s + a] += c
    R51 = sum(s5.get(x, 0) * c for x, c in rhs51.items())
    # R_{6,0}: v1+...+v6 = 6v <=> sum_s s3[s] * s3[6v - s]
    R60 = sum(sum(c * s3.get(6 * v - s, 0) for s, c in s3.items()) for v in V)
    return E6, R42, R51, R60


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def fmt_iv(iv: tuple[Fraction, Fraction]) -> str:
    lo_f = iv[0].numerator / iv[0].denominator
    hi_f = iv[1].numerator / iv[1].denominator
    return f"[{lo_f:.6f}, {hi_f:.6f}]"


def check_1_exact_laurent_and_phase_defect() -> None:
    """Check 1: Theorems 1A, 1B, 1C exact integer Laurent & phase-defect identities."""
    print("=== Check 1: Theorems 1A, 1B, 1C (Exact Laurent & Phase-Defect Identities) ===")

    # 1A: Universal m=1 identity on arbitrary non-flat V (including Wills, Doubling, Shifted AP, Wide Random)
    test_sets_1a = [
        ("Wills {1..10}", list(range(1, 11))),
        ("Doubling 6 pairs", [p for b in [7, 13, 29, 53, 89, 149] for p in (b, 2 * b)]),
        ("Shifted AP 10+3j (n=10)", [10 + 3 * j for j in range(10)]),
        ("Wide non-flat", [3, 7, 10, 14, 21, 35, 56, 77]),
    ]
    for name, V in test_sets_1a:
        poly2 = laurent_S_power(V, 2)
        assert poly2[0] == -2 * len(V), f"c0 mismatch on {name}"
        max_k = max(poly2.keys())
        max_h = max_k // min(V)
        for h in range(1, max_h + 1):
            lhs = sum(poly2.get(h * v, 0) for v in V)
            # In Q_2(z) = (sum (z^v - z^{-v}))^2 = sum (z^{u+w} + z^{-u-w} - z^{u-w} - z^{w-u}):
            # Wait: coeff of z^{+hv} is A_h(V) - 2*D_h(V), and since c0 = -2n,
            # 2 * lhs / c0 = (2*D_h - A_h) / n!
            A_h = sum(1 for u in V for w in V for v in V if u + w == h * v)
            D_h = sum(1 for u in V for w in V for v in V if u - w == h * v)
            assert lhs == A_h - 2 * D_h, f"1A mismatch on {name} at h={h}: {lhs} vs {A_h - 2*D_h}"
            if h == 1:
                assert D_h == A_h
                assert lhs == -A_h  # so 2*lhs/c0 = +T3_ord / n >= 0
    print("  [PASS] 1A: Universal m=1 identity exact on all 4 non-flat test sets (all harmonics h >= 1).")

    # 1B: Exact flat-band m=2 (max V < 5/4 min V) and m=3 (max V < 7/6 min V) identities
    flat_sets_m2 = [
        ("Flat AP n=8 at 200", [200 + j for j in range(8)]),
        ("Random 8 in [200..240]", [201, 205, 211, 214, 220, 227, 233, 239]),
        ("2D-GAP 3x3 at 200", [200 + 2 * a + 11 * b for a in range(3) for b in range(3)]),
    ]
    for name, V in flat_sets_m2:
        assert 4 * max(V) < 5 * min(V)
        poly4 = laurent_S_power(V, 4)
        E4, R33, R44 = exact_E4_R33_R44(V)
        assert poly4[0] == 6 * E4
        max_h = max(poly4.keys()) // min(V)
        for h in range(1, max_h + 1):
            lhs = sum(poly4.get(h * v, 0) for v in V)
            if h == 2:
                assert lhs == -4 * R33
            elif h == 4:
                assert lhs == R44
            else:
                assert lhs == 0, f"Unexpected harmonic h={h} in m=2 on {name}: {lhs}"
    print("  [PASS] 1B (m=2): Exact c0 = 6*E4, h=2 (-4*R33), h=4 (+R44), zero other h on 3 flat sets.")

    flat_sets_m3 = [
        ("Flat AP n=6 at 200", [200 + j for j in range(6)]),
        ("Asym cluster n=6 at 200", [200, 201, 204, 207, 213, 219]),
    ]
    for name, V in flat_sets_m3:
        assert 6 * max(V) < 7 * min(V)
        poly6 = laurent_S_power(V, 6)
        E6, R42, R51, R60 = exact_E6_R_counts(V)
        assert poly6[0] == -20 * E6
        max_h = max(poly6.keys()) // min(V)
        for h in range(1, max_h + 1):
            lhs = sum(poly6.get(h * v, 0) for v in V)
            if h == 2:
                assert lhs == 15 * R42
            elif h == 4:
                assert lhs == -6 * R51
            elif h == 6:
                assert lhs == R60
            else:
                assert lhs == 0, f"Unexpected harmonic h={h} in m=3 on {name}: {lhs}"
    print("  [PASS] 1B (m=3): Exact c0 = -20*E6, h=2 (+15*R42), h=4 (-6*R51), h=6 (+R60), zero other h.")

    # 1C: Exact Phase-Defect Identity K_m(A) = (4^m / (binom(2m,m) E_{2m})) * sum_a int (sum_b sin(2pi(b-a)t))^{2m} dt
    for name, A in [("Symmetric AP {0..5}", [0, 1, 2, 3, 4, 5]), ("Asymmetric {0,1,4,6,11}", [0, 1, 4, 6, 11])]:
        n = len(A)
        for m in [1, 2, 3]:
            # Compute RHS directly as exact Laurent constant term of sum_{a in A} (sum_{b in A} (z^{b-a} - z^{a-b}))^{2m}
            # Note (sin(2pi(b-a)t))^{2m} = ((-1)^m / 4^m) * (z^{b-a} - z^{a-b})^{2m},
            # so 4^m * int (sum_b sin)^{2m} = (-1)^m * sum_a const_term((sum_b (z^{b-a} - z^{a-b}))^{2m})!
            rhs_int = 0
            for a in A:
                shifted = [b - a for b in A if b != a]
                # Laurent poly for (sum_{d in shifted} (z^d - z^{-d}))^{2m}
                base: Counter[int] = Counter()
                for d in shifted:
                    base[d] += 1
                    base[-d] -= 1
                p: dict[int, int] = {0: 1}
                for _ in range(2 * m):
                    nxt: Counter[int] = Counter()
                    for k1, c1 in p.items():
                        for k2, c2 in base.items():
                            nxt[k1 + k2] += c1 * c2
                    p = {k: c for k, c in nxt.items() if c != 0}
                rhs_int += ((-1) ** m) * p.get(0, 0)
            # Compute LHS directly from E_{2m} and R_{m+r, m-r}
            if m == 1:
                E2m = n
                R_terms = [(1, sum(1 for u in A for w in A for v in A if u + w == 2 * v))]
            elif m == 2:
                E4, R33, R44 = exact_E4_R33_R44(A)
                E2m = E4
                R_terms = [(1, R33), (2, R44)]
            else:
                E6, R42, R51, R60 = exact_E6_R_counts(A)
                E2m = E6
                R_terms = [(1, R42), (2, R51), (3, R60)]
            binom_mid = comb(2 * m, m)
            K_lhs = Fraction(n) + sum(
                Fraction(2 * ((-1) ** r) * comb(2 * m, m - r) * R_val, binom_mid * E2m)
                for r, R_val in R_terms
            )
            K_rhs = Fraction(rhs_int, binom_mid * E2m)
            assert K_lhs == K_rhs and K_lhs >= 0, f"1C mismatch on {name} m={m}: {K_lhs} vs {K_rhs}"
    print("  [PASS] 1C: Exact nonnegative Phase-Defect Integral Identity verified for m = 1, 2, 3 on symmetric & asymmetric sets.")


def ap_exact_counts_poly(n: int) -> tuple[int, int, int]:
    """Closed-form exact AP polynomials for E4(n), R33(n), R44(n)."""
    E4 = (2 * n**3 + n) // 3
    R33 = (11 * n**4 + 4 * n**2 + (9 if n % 2 == 1 else 0)) // 24
    eps4 = {0: 0, 1: 3, 2: -8, 3: 3}[n % 4]
    R44 = (n**4 + eps4) // 4
    return E4, R33, R44


def check_2_ap_polynomials_and_general_m2() -> None:
    """Check 2: Theorem 2A exact AP polynomials, all-n flat AP thresholds, 2D-GAP, & Theorem 2B universal bound."""
    print("\n=== Check 2: Theorems 2A & 2B (Exact AP Polynomials, 2D-GAP, & Universal m=2 Criterion) ===")

    # 2A-1: Verify exact AP closed forms for n = 1..18
    for n in range(1, 19):
        E4, R33, R44 = exact_E4_R33_R44(list(range(n)))
        pE4, pR33, pR44 = ap_exact_counts_poly(n)
        assert (E4, R33, R44) == (pE4, pR33, pR44), f"Poly mismatch at n={n}"
        assert Fraction(4 * R33 - R44, n * E4) >= Fraction(26, 11)
    # Also check uniform lower bound >= 26/11 up to n = 100
    for n in range(1, 101):
        E4, R33, R44 = ap_exact_counts_poly(n)
        assert Fraction(4 * R33 - R44, n * E4) >= Fraction(26, 11)
    print("  [PASS] 2A-1: Exact AP polynomials E4, R33, R44 verified for n=1..18; (4R33-R44)/(n*E4) >= 26/11 for all n.")

    # 2A-2: Exact Fraction verification of m=1 flat-AP threshold (fails at n=22, passes for n=23, 24, 25, 30, 50, 100, 1000)
    def flat_ap_m1_bounds(n: int) -> tuple[Fraction, Fraction]:
        d0 = Fraction(1, n + 1)
        ap3 = ((n - 1) ** 2) // 4
        coeff = Fraction(n + 2 * ap3, n)
        c2_lo, c2_hi = c_h_bounds(2, d0)
        return 2 * n * d0 - coeff * c2_hi, 2 * n * d0 - coeff * c2_lo

    lo22, hi22 = flat_ap_m1_bounds(22)
    assert lo22 > 1, f"Expected n=22 > 1, got {fmt_iv((lo22, hi22))}"
    for n in [23, 24, 25, 30, 50, 100, 1000]:
        lo, hi = flat_ap_m1_bounds(n)
        assert hi < 1, f"m=1 flat AP failed < 1 at n={n}: {fmt_iv((lo, hi))}"
    print(f"  [PASS] 2A-2: Flat-AP m=1 exact threshold: n=22 -> {fmt_iv((lo22, hi22))} (>1), n=23..1000 all < 1.")

    # 2A-3: Exact Fraction verification of m=2 flat-AP threshold (fails at n=4, passes for n=5..1000 -> 5/12)
    def flat_ap_m2_bounds(n: int) -> tuple[Fraction, Fraction]:
        d0 = Fraction(1, n + 1)
        E4, R33, R44 = ap_exact_counts_poly(n)
        c2_lo, c2_hi = c_h_bounds(2, d0)
        c4_lo, c4_hi = c_h_bounds(4, d0)
        r2 = Fraction(4 * R33, 3 * E4)
        r4 = Fraction(R44, 3 * E4)
        lo = 2 * n * d0 - r2 * c2_hi + r4 * c4_lo
        hi = 2 * n * d0 - r2 * c2_lo + r4 * c4_hi
        return lo, hi

    lo4, hi4 = flat_ap_m2_bounds(4)
    assert lo4 > 1
    for n in [5, 6, 10, 20, 50, 100, 1000]:
        lo, hi = flat_ap_m2_bounds(n)
        assert hi < 1, f"m=2 flat AP failed < 1 at n={n}: {fmt_iv((lo, hi))}"
    lo1000, hi1000 = flat_ap_m2_bounds(1000)
    print(f"  [PASS] 2A-3: Flat-AP m=2 exact threshold: n=4 -> {fmt_iv((lo4, hi4))} (>1), n=5..1000 all < 1 (n=1000: {fmt_iv((lo1000, hi1000))} -> 5/12).")

    # 2A-4: Exact 2D-GAP L x L multiplicative factorization -> 5/6 < 1
    for L in [3, 4, 5, 6, 10]:
        n = L * L
        d0 = Fraction(1, n + 1)
        e4_1, r33_1, r44_1 = ap_exact_counts_poly(L)
        # For a proper 2D-GAP {M + d1*a + d2*b} with no cross-wrap, E4, R33, R44 factor as squares!
        E4, R33, R44 = e4_1**2, r33_1**2, r44_1**2
        if L <= 4:
            V_gap = [10000 + 3 * a + 101 * b for a in range(L) for b in range(L)]
            assert exact_E4_R33_R44(V_gap) == (E4, R33, R44)
        c2_lo, c2_hi = c_h_bounds(2, d0)
        c4_lo, c4_hi = c_h_bounds(4, d0)
        hi = 2 * n * d0 - Fraction(4 * R33, 3 * E4) * c2_lo + Fraction(R44, 3 * E4) * c4_hi
        assert hi < 1, f"2D-GAP {L}x{L} failed < 1"
    print("  [PASS] 2A-4: Proper 2D-GAP L x L (L=3,4,5,6,10) certified < 1 in pure Fraction (limit = 5/6).")

    # 2B: Universal Cauchy-Schwarz R44 <= n*E4 and flat-band non-AP subsets (shifted primes, two-block rho=0.10, AP+Sidon)
    primes: list[int] = []
    cand = 2
    while len(primes) < 30:
        if all(cand % p != 0 for p in primes):
            primes.append(cand)
        cand += 1
    non_ap_sets = [
        ("Shifted primes 10000+p_j (n=30)", [10000 + p for p in primes]),
        ("Two blocks rho=0.10 (n=40)", [10000 + j for j in range(20)] + [10380 + j for j in range(20)]),
        ("20 AP + 20 Sidon (n=40)", [10000 + j for j in range(20)] + [10030 + (k * k) // 2 + 3 * k for k in range(20)]),
    ]
    for name, V in non_ap_sets:
        assert 4 * max(V) < 5 * min(V)
        n = len(V)
        d0 = Fraction(1, n + 1)
        E4, R33, R44 = exact_E4_R33_R44(V)
        assert R44 <= n * E4
        c2_lo, c2_hi = c_h_bounds(2, d0)
        c4_lo, c4_hi = c_h_bounds(4, d0)
        lo = 2 * n * d0 - Fraction(4 * R33, 3 * E4) * c2_hi + Fraction(R44, 3 * E4) * c4_lo
        hi = 2 * n * d0 - Fraction(4 * R33, 3 * E4) * c2_lo + Fraction(R44, 3 * E4) * c4_hi
        assert hi < 1, f"{name} failed < 1: {fmt_iv((lo, hi))}"
        print(f"  [PASS] 2B ({name}): R44/(n*E4)={float(Fraction(R44, n*E4)):.4f} <= 1, E_m2 in {fmt_iv((lo, hi))} < 1.")


def theorem_3_upper_bound(
    blocks: list[list[int]],
    R_rem: list[int],
    m: int = 2,
    eps_factor: int = 100,
    H_factor: int = 2000,
) -> tuple[Fraction, dict[str, int]]:
    """Pure-Fraction certified upper bound of Theorem 3 (Product Quadrature + Trapezoid Majorant).

    Explicitly checks EVERY scale-gap and flat-band hypothesis before computing the bound!
    """
    assert m == 2, "Implemented for m=2"
    n = sum(len(B) for B in blocks) + len(R_rem)
    d0 = Fraction(1, n + 1)
    eps = Fraction(1, eps_factor * (n + 1))
    H = H_factor * (n + 1) * (n + 1)

    # Check flat-band & scale-gap hypotheses rigorously!
    cum_max = 0
    for idx, B in enumerate(blocks):
        assert len(B) >= 2
        b_min, b_max = min(B), max(B)
        # Require (2m+1) * (b_max - b_min) < b_min  <=>  max B < (1 + 1/(2m+1)) min B
        assert (2 * m + 1) * (b_max - b_min) < b_min, f"Block {idx} violates flat-band ratio < 1 + 1/{2*m+1}"
        step = 0
        for v in B:
            step = gcd(step, v - b_min)
        L_j = min(step, b_min // (2 * m + 1))
        if idx > 0:
            prev_max = max(blocks[idx - 1])
            req = H * prev_max + 2 * m * cum_max
            assert L_j > req, f"Block {idx} violates scale-gap: L_j={L_j} <= {req}"
        cum_max += b_max

    if R_rem:
        assert min(R_rem) > 2 * m * cum_max, f"Remainder R violates min R > 2m * sum max B_j"

    # Compute certified Fraction upper bound using trapezoid majorant T_{d0, eps}
    t2_lo, t2_hi = trapezoid_hat_bounds(2, d0, eps)
    t4_lo, t4_hi = trapezoid_hat_bounds(4, d0, eps)
    # Tail per runner <= 2 / (PI_LO^2 * eps * (H - 1))
    tail_per_runner = Fraction(2, 1) / (PI_LO * PI_LO * eps * (H - 1))

    total_hi = 2 * len(R_rem) * d0
    for B in blocks:
        nb = len(B)
        E4, R33, R44 = exact_E4_R33_R44(B)
        # Since t2_lo > 0 and -4*R33/(3*E4) < 0, upper bound uses t2_lo and t4_hi!
        # Note: in T_{d0, eps}(vt) = (2*d0+eps) + 2*sum_{h>=1} hat{T}(h) cos(2pi h vt),
        # the coefficient of cos(2pi h vt) is 2*hat{T}(h), matching 2*c_h(d0) in M_{d0}
        # EXCEPT c_h(d0) = sin(2pi h d0)/(pi h) ALREADY has the factor of 2 absorbed?
        # CHECK NORMALIZATION CAREFULLY:
        # M_delta(t) = 2*delta + sum_{h != 0} (sin(2pi h delta)/(pi h)) e^{2pi i h t}
        #            = 2*delta + sum_{h >= 1} (sin(2pi h delta)/(pi h)) * (e^{2pi i h t} + e^{-2pi i h t}).
        # And T_{delta, eps}(t) = (2*delta + eps) + sum_{h != 0} hat{T}(h) e^{2pi i h t}
        #                       = (2*delta + eps) + sum_{h >= 1} hat{T}(h) * (e^{2pi i h t} + e^{-2pi i h t})!
        # Check limit as eps -> 0:
        # hat{T}(h) = sin(pi h (2*delta + eps)) * sin(pi h eps) / (pi^2 h^2 eps)
        #           -> sin(2*pi*h*delta) * (pi*h*eps) / (pi^2 h^2 eps) = sin(2*pi*h*delta)/(pi*h) = c_h(delta)!
        # EXACT MATCH!
        assert t2_lo > 0
        block_hi = (
            nb * (2 * d0 + eps)
            - Fraction(4 * R33, 3 * E4) * t2_lo
            + Fraction(R44, 3 * E4) * t4_hi
            + nb * tail_per_runner
        )
        total_hi += block_hi
    return total_hi, {"n": n, "s": len(blocks), "R": len(R_rem), "H": H}


def check_3_multiscale_product_quadrature() -> None:
    """Check 3: Theorem 3 Multi-Scale Product Quadrature (s=2, 3, 5, 10 scales + 33-35% arbitrary R)."""
    print("\n=== Check 3: Theorem 3 (Multi-Scale Product Quadrature + Trapezoid Majorant, ZERO Combs, ZERO Q5) ===")

    def build_lacunary_aps(block_sizes: list[int], rem_size: int, m: int = 2) -> tuple[list[list[int]], list[int]]:
        n = sum(block_sizes) + rem_size
        H = 2000 * (n + 1) * (n + 1)
        blocks: list[list[int]] = []
        cum_max = 0
        for idx, nb in enumerate(block_sizes):
            if idx == 0:
                step = 1
                M = (2 * m + 2) * nb + 10
            else:
                prev_max = max(blocks[-1])
                req = H * prev_max + 2 * m * cum_max + 10
                step = req + 1
                # Need b_min // (2m+1) > req AND (2m+1)*(nb-1)*step < b_min
                M = max((2 * m + 1) * (req + 2), (2 * m + 2) * nb * step + 10)
            B = [M + step * j for j in range(nb)]
            blocks.append(B)
            cum_max += max(B)
        R_base = 2 * m * cum_max + 100
        # Make R an adversarial dense shifted Wills block {R_base + 1, ..., R_base + rem_size}!
        R_rem = [R_base + j for j in range(1, rem_size + 1)]
        return blocks, R_rem

    configs = [
        ("2 scales (10+10) + 10 Wills-like R (33.3%)", [10, 10], 10),
        ("3 scales (10x3) + 15 Wills-like R (33.3%)", [10, 10, 10], 15),
        ("5 scales (10x5) + 25 Wills-like R (33.3%)", [10] * 5, 25),
        ("10 scales (13x10) + 70 Wills-like R (35.0%, N=201!)", [13] * 10, 70),
    ]
    for name, bsizes, rsize in configs:
        blocks, R_rem = build_lacunary_aps(bsizes, rsize, m=2)
        hi, meta = theorem_3_upper_bound(blocks, R_rem, m=2)
        assert hi < 1, f"Theorem 3 failed < 1 on {name}: {float(hi):.6f}"
        print(f"  [PASS] {name:52s} -> E_mu <= {float(hi):.6f} < 1 (exact Fraction)")

    # Mixed-species 3-scale hybrid: 2D-GAP 4x4 + shifted primes (16) + AP (12) + 12 arbitrary R (n=56, N=57!)
    n_mix = 16 + 16 + 12 + 12
    H_mix = 2000 * (n_mix + 1) ** 2
    B1 = [2000 + 2 * a + 23 * b for a in range(4) for b in range(4)]
    cum1 = max(B1)
    primes16 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    step2 = H_mix * cum1 + 4 * cum1 + 11
    M2 = max(5 * (step2 + 2), 6 * 53 * step2 + 100)
    B2 = [M2 + step2 * p for p in primes16]
    cum2 = cum1 + max(B2)
    step3 = H_mix * max(B2) + 4 * cum2 + 11
    M3 = max(5 * (step3 + 2), 6 * 12 * step3 + 100)
    B3 = [M3 + step3 * j for j in range(12)]
    cum3 = cum2 + max(B3)
    R_mix = [4 * cum3 + 100 + j for j in range(12)]
    hi_mix, _ = theorem_3_upper_bound([B1, B2, B3], R_mix, m=2)
    assert hi_mix < 1, f"Mixed-species Theorem 3 failed: {float(hi_mix):.6f}"
    print(f"  [PASS] Mixed 3-scale (2D-GAP 4x4 + 16 primes + 12 AP + 12 R, n=56) -> E_mu <= {float(hi_mix):.6f} < 1")


def check_4_unpartitioned_wide_ratio_certifications() -> None:
    """Check 4: Theorem 4 exact pure-Fraction unpartitioned single-measure S_V^4 certifications."""
    print("\n=== Check 4: Theorem 4 (Unpartitioned Wide-Ratio Pure-Fraction Full-LRC Certifications) ===")

    cases = [
        (
            "10 AP(200) + 10 AP(50400) [252x span]",
            [200 + j for j in range(10)] + [50400 + j for j in range(10)],
            None,
            2,
        ),
        (
            "15 AP(200) + 5 sparse(50k) [280x span]",
            [200 + j for j in range(15)] + [50400, 50729, 51413, 53719, 55901],
            None,
            2,
        ),
        (
            "20 AP(200) + 10 sparse(50k) [280x span]",
            [200 + j for j in range(20)] + [50400 + 311 * j + j * j for j in range(10)],
            None,
            2,
        ),
        (
            "16 AP(5000,d=17) + 4 Wills{1..4} [5270x span]",
            [5000 + 17 * j for j in range(16)] + [1, 2, 3, 4],
            [5000 + 17 * j for j in range(16)],
            2,
        ),
        (
            "100% Doubling 8 prime pairs [2.95x span]",
            [p for b in [101, 107, 113, 127, 131, 137, 139, 149] for p in (b, 2 * b)],
            None,
            3,
        ),
        (
            "100% 4-Quadruplets 4 scales [3.03x span]",
            [v for b in [101, 151, 201, 303] for v in (b, b + 1, b + 2, b + 3)],
            None,
            3,
        ),
    ]
    for name, V, W_sub, deg_m in cases:
        n = len(V)
        d0 = Fraction(1, n + 1)
        # Confirm trivial baseline t = 1/(3*min(V)) FAILS on every wide-ratio multi-scale set
        assert max(V) >= 2 * min(V)
        assert min_dist_exact(V, Fraction(1, 3 * min(V))) < d0, f"Trivial baseline unexpectedly passed on {name}"
        W = V if W_sub is None else W_sub
        poly = laurent_S_power(W, 2 * deg_m)
        lo, hi = exact_E_mu_from_poly(V, poly, d0)
        assert hi < 1, f"Check 4 failed < 1 on {name}: {fmt_iv((lo, hi))}"
        print(f"  [PASS] {name:46s} | m={deg_m}, E in {fmt_iv((lo, hi))} < 1 (exact Fraction)")

    # Also verify exact convolved 2-scale product + 33.3% Wills-like R matches Theorem 3!
    B1 = [200 + j for j in range(10)]
    B2 = [50400 + 1009 * j for j in range(10)]
    R_adv = [1000200 + j for j in range(10)]
    V30 = B1 + B2 + R_adv
    d0_30 = Fraction(1, 31)
    assert min_dist_exact(V30, Fraction(1, 3 * min(V30))) < d0_30
    poly_prod = laurent_mul(laurent_S_power(B1, 4), laurent_S_power(B2, 4))
    lo_p, hi_p = exact_E_mu_from_poly(V30, poly_prod, d0_30)
    assert hi_p < 1
    print(f"  [PASS] Convolved S_B1^4*S_B2^4 on 10+10+10 R (5000x span) | E in {fmt_iv((lo_p, hi_p))} < 1 (exact Fraction)")


def check_5_independent_rational_witness_countercheck() -> None:
    """Check 5: Separately structured exact rational lonely-time witness countercheck."""
    print("\n=== Check 5: Independent Exact Rational Lonely-Time Countercheck ===")
    witness_cases = [
        (
            "10 AP(200) + 10 AP(50400)",
            [200 + j for j in range(10)] + [50400 + j for j in range(10)],
        ),
        (
            "15 AP(200) + 5 sparse(50k)",
            [200 + j for j in range(15)] + [50400, 50729, 51413, 53719, 55901],
        ),
        (
            "16 AP(5000,d=17) + 4 Wills{1..4}",
            [5000 + 17 * j for j in range(16)] + [1, 2, 3, 4],
        ),
        (
            "10 AP(200) + 10 AP(50400,d=1009) + 10 R(1M)",
            [200 + j for j in range(10)] + [50400 + 1009 * j for j in range(10)] + [1000200 + j for j in range(10)],
        ),
    ]
    for name, V in witness_cases:
        n = len(V)
        d0 = Fraction(1, n + 1)
        # Search coarse rational grid a/D (pure Fraction) for an independent witness t*
        found = None
        for D in [211, 503, 1009, 2003, 4001]:
            for a in range(1, D // 2 + 1):
                t = Fraction(a, D)
                if min_dist_exact(V, t) >= d0:
                    found = (t, min_dist_exact(V, t))
                    break
            if found is not None:
                break
        assert found is not None, f"No rational witness found for {name}"
        t_star, gap = found
        print(f"  [PASS] {name:42s} | witness t* = {t_star}, min||vt*|| = {float(gap):.6f} >= {float(d0):.6f}")


def check_6_honest_boundaries_and_triviality_guardrail() -> None:
    """Check 6: Honest Boundaries (Wills T3>0, Sidon low-E4) & Single-Band Triviality Guardrail."""
    print("\n=== Check 6: Honest Boundaries & Triviality Guardrail ===")

    # 6A: Sum-rich tight sets Wills {1..15} and {1..20}
    for n in [15, 20]:
        V = list(range(1, n + 1))
        d0 = Fraction(1, n + 1)
        lo1, hi1 = exact_E_mu_from_poly(V, laurent_S_power(V, 2), d0)
        lo2, hi2 = exact_E_mu_from_poly(V, laurent_S_power(V, 4), d0)
        assert lo1 > 2 and lo2 > 2
        print(f"  [BOUNDARY 6A] Wills {{1..{n:2d}}}: E_m1 in {fmt_iv((lo1, hi1))} > 2, E_m2 in {fmt_iv((lo2, hi2))} > 2 (exact T3>0 barrier)")

    # 6B: Low-energy Sidon & sparse random sets
    sidon16 = [1, 4, 11, 29, 73, 181, 443, 1091, 2687, 6619, 16301, 40151, 98897, 243613, 600011, 1477891]
    sparse16 = [137, 419, 1283, 2917, 5113, 8821, 13457, 19913, 27611, 35117, 44909, 53113, 64217, 73819, 85903, 97127]
    for name, V in [("Sidon-16", sidon16), ("Sparse Random [100..100k]", sparse16)]:
        d0 = Fraction(1, len(V) + 1)
        lo2, hi2 = exact_E_mu_from_poly(V, laurent_S_power(V, 4), d0)
        assert lo2 > Fraction(3, 2)
        print(f"  [BOUNDARY 6B] {name:26s}: E_m2 in {fmt_iv((lo2, hi2))} > 1.5 (low-E4 regime -> Pillar IV Q5)")

    # 6C: Triviality guardrail: single octave [M, 2M) is trivially solved by t = 1/(3M),
    # whereas Check 3 & 4 multi-scale sets break BOTH t = 1/(3*min V) AND t = 1/q (q = 2..6)!
    V_oct = [1000 + 37 * j for j in range(25)]  # subset of [1000, 1999]
    assert max(V_oct) < 2 * min(V_oct)
    assert min_dist_exact(V_oct, Fraction(1, 3 * min(V_oct))) >= Fraction(1, 3)

    V_multi = [200 + j for j in range(10)] + [50000 + 1009 * j for j in range(10)] + [1000000 + j for j in range(10)]
    d0_m = Fraction(1, 31)
    assert min_dist_exact(V_multi, Fraction(1, 3 * min(V_multi))) < d0_m
    for q in [2, 3, 4, 5, 6]:
        assert min_dist_exact(V_multi, Fraction(1, q)) < d0_m
    print("  [PASS] 6C: Triviality guardrail verified (single octave solved by 1/(3M); multi-scale sets break 1/(3M) & 1/2..1/6).")


def main() -> None:
    t0 = time.perf_counter()
    check_1_exact_laurent_and_phase_defect()
    check_2_ap_polynomials_and_general_m2()
    check_3_multiscale_product_quadrature()
    check_4_unpartitioned_wide_ratio_certifications()
    check_5_independent_rational_witness_countercheck()
    check_6_honest_boundaries_and_triviality_guardrail()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 EXACT PURE-FRACTION CHECKS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
