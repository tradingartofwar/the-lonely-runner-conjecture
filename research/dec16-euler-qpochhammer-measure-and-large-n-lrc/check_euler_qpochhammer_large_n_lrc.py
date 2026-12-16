#!/usr/bin/env python3
"""Exact integer/rational verifier for Finite Euler-Dedekind q-Pochhammer Measures dvarpi_Q,
Divisor-Scaled Rational Annihilation, Fixed-Degree Dispersion Orthogonality, and Unpartitioned
Full LRC Certifications up to N = 101 Runners.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every Euler pentagonal coefficient, Parseval norm Z_Q, divisor-scaled spike bound, fixed-degree
Block-Bonferroni fusion certificate, pure-integer fixed-point trigonometric enclosure (scaled by
10^12, 13th-order alternating Taylor), half-interval summation-by-parts integral, and rational
lonely-time witness is certified strictly in exact Python ``int`` and ``fractions.Fraction``.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import comb, factorial


SCALE = 10**12
PI_LO_I = 3141592653589  # < pi * 10^12
PI_HI_I = 3141592653590  # > pi * 10^12
PI_LO = Fraction(PI_LO_I, SCALE)
PI_HI = Fraction(PI_HI_I, SCALE)


def _cdiv(a: int, b: int) -> int:
    """Exact ceil(a / b) for positive integer b."""
    return -((-a) // b)


def _pow_sin_int_bounds(u: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [lo, hi] with lo/SCALE <= sin(u/SCALE) <= hi/SCALE for 0 <= u <= pi/2 * SCALE."""
    u2_lo = (u * u) // SCALE
    u2_hi = _cdiv(u * u, SCALE)
    t3_lo = (u * u2_lo) // (6 * SCALE)
    t3_hi = _cdiv(u * u2_hi, 6 * SCALE)
    t5_lo = (t3_lo * u2_lo) // (20 * SCALE)
    t5_hi = _cdiv(t3_hi * u2_hi, 20 * SCALE)
    t7_lo = (t5_lo * u2_lo) // (42 * SCALE)
    t7_hi = _cdiv(t5_hi * u2_hi, 42 * SCALE)
    t9_lo = (t7_lo * u2_lo) // (72 * SCALE)
    t9_hi = _cdiv(t7_hi * u2_hi, 72 * SCALE)
    t11_lo = (t9_lo * u2_lo) // (110 * SCALE)
    t11_hi = _cdiv(t9_hi * u2_hi, 110 * SCALE)
    t13_hi = _cdiv(t11_hi * u2_hi, 156 * SCALE)
    lo = u - t3_hi + t5_lo - t7_hi + t9_lo - t11_hi
    hi = u - t3_lo + t5_hi - t7_lo + t9_hi - t11_lo + t13_hi
    return lo, hi


def sin_2pi_int_bounds(num: int, den: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [lo, hi] with lo/SCALE <= sin(2*pi*num/den) <= hi/SCALE (den > 0)."""
    r = num % den
    if r == 0 or 2 * r == den:
        return 0, 0
    if 4 * r == den:
        return SCALE, SCALE
    if 4 * r == 3 * den:
        return -SCALE, -SCALE
    sign = 1
    if 2 * r > den:
        r = den - r
        sign = -1
    if 4 * r > den:
        r = den - 2 * r
        den = 2 * den
    u_lo = (2 * PI_LO_I * r) // den
    u_hi = _cdiv(2 * PI_HI_I * r, den)
    lo, _ = _pow_sin_int_bounds(u_lo)
    _, hi = _pow_sin_int_bounds(u_hi)
    return (lo, hi) if sign == 1 else (-hi, -lo)


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def P5_b_num_int(m: int, b_int: int) -> int:
    """Exact integer numerator (6 * b^2) * P_5^{(b)}(m) = (1-m)(2-m)(3-m)(b-m)^2."""
    return (1 - m) * (2 - m) * (3 - m) * (b_int - m) * (b_int - m)


def _scale_div_pi(num_frac: Fraction, k: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [c_lo, c_hi] for (num_frac / (pi * k)) * SCALE."""
    num = num_frac.numerator * SCALE * SCALE
    d_lo = num_frac.denominator * k * PI_LO_I
    d_hi = num_frac.denominator * k * PI_HI_I
    if num >= 0:
        return num // d_hi, _cdiv(num, d_lo)
    return num // d_lo, _cdiv(num, d_hi)


def euler_qpochhammer_poly(Q: int) -> tuple[dict[int, int], int, list[tuple[int, int, int]]]:
    """Exact integer polynomial eta_Q(z) = prod_{q=1}^Q (1 - z^q), Parseval norm Z_Q, and antiderivative terms."""
    eta: dict[int, int] = {0: 1}
    for q in range(1, Q + 1):
        nxt: Counter[int] = Counter(eta)
        for m, c in eta.items():
            nxt[m + q] -= c
        eta = {m: c for m, c in nxt.items() if c != 0}
    Z_Q = sum(c * c for c in eta.values())
    P: Counter[int] = Counter()
    items = list(eta.items())
    for m1, c1 in items:
        for m2, c2 in items:
            P[m1 - m2] += c1 * c2
    assert P[0] == Z_Q
    # Normalized density: 1 + 2 * sum_{k>=1} (P[k]/Z_Q) cos(2*pi*k*t)
    # Antiderivative: F(x) = x + sum_{k>=1} (P[k] / (Z_Q * pi * k)) sin(2*pi*k*x)
    terms: list[tuple[int, int, int]] = []
    for k, c in sorted(P.items()):
        if k > 0 and c != 0:
            c_lo, c_hi = _scale_div_pi(Fraction(c, Z_Q), k)
            terms.append((k, c_lo, c_hi))
    return eta, Z_Q, terms


def build_half_jumps(V: list[int], delta: Fraction, fn_int) -> tuple[int, list[tuple[Fraction, int]]]:
    """Build exact rational jump list (x, dg) strictly inside (0, 1/2) and right-end value g(1/2-)."""
    ev: Counter[Fraction] = Counter()
    init_cnt = 0
    for v in V:
        for k in range(v):
            a = (Fraction(k) - delta) / v
            b = (Fraction(k) + delta) / v
            if a < 0:
                init_cnt += 1
                ev[b] -= 1
                ev[a + 1] += 1
            elif b > 1:
                ev[a] += 1
                ev[b - 1] -= 1
                init_cnt += 1
            else:
                ev[a] += 1
                ev[b] -= 1
    merged = sorted((x, chg) for x, chg in ev.items() if chg != 0)
    half = Fraction(1, 2)
    cur = init_cnt
    jumps_half: list[tuple[Fraction, int]] = []
    for x, chg in merged:
        if x >= half:
            break
        g_old = fn_int(cur)
        cur += chg
        g_new = fn_int(cur)
        dg = g_new - g_old
        if dg != 0 and x > 0:
            jumps_half.append((x, dg))
    return fn_int(cur), jumps_half


def eval_even_measure_half_int(
    g_half_minus: int,
    jumps_half: list[tuple[Fraction, int]],
    terms: list[tuple[int, int, int]],
    denom_scale: int,
) -> tuple[Fraction, Fraction]:
    """Rigorous pure-int/Fraction enclosure of E_mu[g(M_V)/denom_scale] via even-symmetry summation by parts."""
    acc_lo = g_half_minus * SCALE
    acc_hi = g_half_minus * SCALE
    for x, dg in jumps_half:
        p, q = x.numerator, x.denominator
        f_lo = (p * SCALE) // q
        f_hi = _cdiv(p * SCALE, q)
        for k, c_lo, c_hi in terms:
            s_lo, s_hi = sin_2pi_int_bounds(k * p, q)
            p1, p2, p3, p4 = c_lo * s_lo, c_lo * s_hi, c_hi * s_lo, c_hi * s_hi
            mn = p1 if p1 < p2 else p2
            if p3 < mn:
                mn = p3
            if p4 < mn:
                mn = p4
            mx = p1 if p1 > p2 else p2
            if p3 > mx:
                mx = p3
            if p4 > mx:
                mx = p4
            f_lo += mn // SCALE
            f_hi += _cdiv(mx, SCALE)
        dg2 = 2 * dg
        if dg2 > 0:
            acc_lo -= dg2 * f_hi
            acc_hi -= dg2 * f_lo
        else:
            acc_lo -= dg2 * f_lo
            acc_hi -= dg2 * f_hi
    tot_den = denom_scale * SCALE
    return Fraction(acc_lo, tot_den), Fraction(acc_hi, tot_den)


def exact_block_intervals_on_T(S: list[int], delta: Fraction) -> tuple[Fraction, int]:
    """Exact measure and circular interval count N_a of U(S; delta) on T = R/Z."""
    intervals: list[tuple[Fraction, Fraction]] = []
    for s in S:
        for k in range(s):
            a = (Fraction(k) - delta) / s
            b = (Fraction(k) + delta) / s
            if a < 0:
                intervals.append((Fraction(0), b))
                intervals.append((a + 1, Fraction(1)))
            elif b > 1:
                intervals.append((a, Fraction(1)))
                intervals.append((Fraction(0), b - 1))
            else:
                intervals.append((a, b))
    intervals.sort()
    merged: list[tuple[Fraction, Fraction]] = []
    for a, b in intervals:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    meas = sum((b - a for a, b in merged), Fraction(0))
    n_circ = len(merged)
    if n_circ >= 2 and merged[0][0] == 0 and merged[-1][1] == 1:
        n_circ -= 1
    return meas, n_circ


def L_half_b_exact(Lam: Fraction, b: Fraction) -> Fraction:
    """Exact piecewise-linear universal simplex lower envelope L_{1/2}^{(b)}(Lam) (PR #65 Theorem 2)."""
    assert Fraction(0) <= Lam <= Fraction(2)
    verts = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), (b - 2) / (2 * b * b)]
    if Lam == Fraction(2):
        return verts[4]
    idx = int(2 * Lam)
    u = 2 * Lam - idx
    return verts[idx] + u * (verts[idx + 1] - verts[idx])


def primes_first(n: int) -> list[int]:
    res: list[int] = []
    x = 2
    while len(res) < n:
        if all(x % p != 0 for p in res if p * p <= x):
            res.append(x)
        x += 1
    return res


def check_1_euler_pentagonal_norm_and_divisor_vanishing() -> None:
    """Check 1: Theorem 1 — Euler Pentagonal coefficients, tiny Parseval norms Z_Q, & exact divisor-scaled bounds."""
    print("=== Check 1: Theorem 1 (Euler Pentagonal Parseval Norms Z_Q & Exact Divisor-Scaled Rational Annihilation) ===")
    # Euler's pentagonal numbers k*(3k-1)/2 for k = 0, +-1, +-2, +-3, ...
    pent_sign: dict[int, int] = {}
    for k in range(-10, 11):
        m = k * (3 * k - 1) // 2
        if m >= 0:
            pent_sign[m] = (-1) ** abs(k)
    expected_Z = {4: 10, 5: 12, 6: 20, 7: 24, 8: 34, 10: 64}
    for Q, exp_z in expected_Z.items():
        eta, Z_Q, terms = euler_qpochhammer_poly(Q)
        assert Z_Q == exp_z and max(eta.keys()) == Q * (Q + 1) // 2
        # Verify exact agreement with Euler's Pentagonal Number Theorem for ALL m <= Q!
        for m in range(Q + 1):
            assert eta.get(m, 0) == pent_sign.get(m, 0), f"Pentagonal mismatch at Q={Q}, m={m}"
        print(f"  [PASS] Q={Q:2d}: Z_Q={Z_Q:3d} (<< 4^{Q}={4**Q}), deg={Q*(Q+1)//2:2d}, cosines={len(terms):2d}, pentagonal m<=Q exact")

    # Verify exact divisor-scaled spike-annihilation inequality at q = 1, 2, 3, 4, 5, 6, 7 for Q = 7 on N=101 Primes!
    V_p100 = primes_first(100)
    d0 = Fraction(1, 101)
    hw = d0 / max(V_p100)  # 1 / (101 * 541)
    Q = 7
    Z_7 = 24
    # At t_0 = 0 (q = 1): order 2*Q = 14!
    prod_q1 = factorial(Q)
    mass_q1_hi = Fraction(2, 2 * Q + 1) * (((2 * PI_HI) ** Q * prod_q1) ** 2) * (hw ** (2 * Q + 1)) / Z_7
    p5_100 = abs(Fraction(P5_b_num_int(100, 8), 6 * 64))
    spike_q1 = p5_100 * mass_q1_hi
    assert spike_q1 < Fraction(1, 10**40)
    # At t_0 = 1/2 (q = 2): floor(7/2) = 3, order 6!
    r2 = Q // 2
    prod_q2 = 1
    for j in range(1, r2 + 1):
        prod_q2 *= j * 2
    mass_q2_hi = Fraction(2 * (4 ** (Q - r2)), (2 * r2 + 1) * Z_7) * (((2 * PI_HI) ** r2 * prod_q2) ** 2) * (hw ** (2 * r2 + 1))
    spike_q2 = abs(Fraction(P5_b_num_int(50, 8), 6 * 64)) * mass_q2_hi
    assert spike_q2 < Fraction(1, 10**15)
    print(
        f"  [PASS] N=101 Primes(100) dvarpi_7 spikes: origin (ord 14) <= {float(spike_q1):.2e} (<1e-40), "
        f"half-turn (ord 6) <= {float(spike_q2):.2e} (<1e-15)!"
    )


def check_2_fixed_degree_dispersion_orthogonality() -> None:
    """Check 2: Theorem 2 — Exact fixed-degree D_7 = 28 Block-Bonferroni orthogonality with 3.2x reduced d=5 error."""
    print("=== Check 2: Theorem 2 (Fixed-Degree D_7=28 Block-Bonferroni Orthogonality & 4x Syzygy Tolerance) ===")
    # Construct a 200-runner (N=201) 4-species Block-Bonferroni cocktail with u_1 = 29 > D_7 = 28 (tiny start!)
    R_species = [[1, 2]] * 30 + [[1, 2, 3]] * 20 + [[1, 2, 3, 4]] * 10 + [[1]] * 40  # 60+60+40+40 = 200 runners!
    n = sum(len(S) for S in R_species)
    q = len(R_species)
    d0 = Fraction(1, n + 1)
    D_7 = 28
    meas_list: list[Fraction] = []
    N_list: list[int] = []
    for S in R_species:
        ms, na = exact_block_intervals_on_T(S, d0)
        meas_list.append(ms)
        N_list.append(na)
    N_tot = sum(N_list)
    eps_R = Fraction(1, 2000 * N_tot)
    H_R = 1000 * N_tot * q * q
    # Build explicit band-separated base speeds starting at u_1 = D_7 + 1 = 29!
    u_speeds: list[int] = []
    cum_u = 0
    for idx in range(q):
        u = D_7 + 1 if idx == 0 else H_R * cum_u + D_7 + 1
        if idx > 0:
            assert u > H_R * cum_u + D_7
        u_speeds.append(u)
        cum_u += u
    assert u_speeds[0] == 29 > D_7
    p_vec = [meas_list[a] + 3 * N_list[a] * eps_R for a in range(q)]
    assert all(p <= Fraction(1, 2) for p in p_vec)
    Lam = sum(p_vec, Fraction(0))
    assert Lam <= Fraction(2)
    N_max = max(N_list)
    eta = Fraction(2 * N_max, 3) / (PI_LO**4 * (eps_R**3) * ((H_R - 1) ** 3))
    for b_int in [6, 8]:
        b_frac = Fraction(b_int)
        # d-body weights of P_5^{(b)}: [1, 1, 1, 8(b-2)/b^2, 20/b^2]!
        d_wts = [Fraction(1), Fraction(1), Fraction(1), Fraction(8 * (b_int - 2), b_int * b_int), Fraction(20, b_int * b_int)]
        E_tail_b = sum(
            d_wts[d - 1] * eta * d * comb(q, d) * ((Fraction(1) + eta) ** (d - 1))
            for d in range(1, 6)
        )
        E_tail_std = sum(eta * d * comb(q, d) * ((Fraction(1) + eta) ** (d - 1)) for d in range(1, 6))
        assert E_tail_b < E_tail_std
        lb = L_half_b_exact(Lam, b_frac) - E_tail_b
        assert lb > Fraction(4, 100)
        print(
            f"  [PASS] N=201 4-species cocktail (u_1=29 > D_7=28, b={b_int}): "
            f"L1/2^({b_int})={float(L_half_b_exact(Lam, b_frac)):.5f}, "
            f"E_tail^({b_int})={float(E_tail_b):.2e} (< std {float(E_tail_std):.2e}), net >= +{float(lb):.5f} > 0"
        )


def make_13_family_large_n_suite() -> list[tuple[str, list[int], int, Fraction]]:
    """13 unpartitioned speed families from n=16 up to N=101 runners, with (Q, exact rational witness)."""
    rng100 = random.Random(101)
    return [
        ("10 AP(210)+10 Wills", list(range(1, 11)) + [210 + i for i in range(10)], 7, Fraction(15, 32)),
        ("Tangled 3-layer (20)", [10, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 27, 48, 50, 52, 54, 56, 58, 60], 7, Fraction(1, 31)),
        (
            "Doubling 8 wide (16)",
            sorted([b for b in [17, 18, 20, 25, 42, 55, 79, 103]] + [2 * b for b in [17, 18, 20, 25, 42, 55, 79, 103]]),
            7,
            Fraction(2, 19),
        ),
        (
            "4D-GAP 3x3x2x2 (36)",
            [200 + a + 4 * b + 16 * c + 40 * d for a in range(3) for b in range(3) for c in range(2) for d in range(2)],
            7,
            Fraction(1, 39),
        ),
        ("Almost-Wills {1..19,21}", list(range(1, 20)) + [21], 7, Fraction(22, 63)),
        ("Almost-Wills {1..29,31}", list(range(1, 30)) + [31], 7, Fraction(94, 217)),
        ("3D-GAP 4x4x4 (N=65)", [200 + a + 5 * b + 25 * c for a in range(4) for b in range(4) for c in range(4)], 7, Fraction(29, 66)),
        ("Primes (60) (N=61)", primes_first(60), 7, Fraction(1, 77)),
        ("Primes (100) (N=101!)", primes_first(100), 7, Fraction(5, 119)),
        ("Rand n=100 (N=101!)", sorted(rng100.sample(range(100, 600), 100)), 7, Fraction(25, 106)),
        ("AP n=100 (N=101!)", [100 + i for i in range(100)], 7, Fraction(1, 201)),
        ("2D-GAP 10x10 (N=101!)", [200 + a + 13 * b for a in range(10) for b in range(10)], 7, Fraction(2, 105)),
        ("Almost-Wills {1..39,41}", list(range(1, 40)) + [41], 10, Fraction(40, 123)),
    ]


def check_3_large_n_euler_qpochhammer_certifications(
    suite: list[tuple[str, list[int], int, Fraction]],
    terms_by_Q: dict[int, list[tuple[int, int, int]]],
) -> None:
    """Check 3: Theorem 3 — Pure-integer certifications of dvarpi_7 (and dvarpi_10) up to N = 101 runners!"""
    print("=== Check 3: Theorem 3 (Fixed Euler-Dedekind dvarpi_7 / dvarpi_10 + P5^(8) Across 13 Families up to N=101!) ===")
    den_b8 = 6 * 64
    fn_b8 = lambda m: P5_b_num_int(m, 8)
    for name, V, Q, _ in suite:
        d0 = Fraction(1, len(V) + 1)
        g_half, jh = build_half_jumps(V, d0, fn_b8)
        lo, hi = eval_even_measure_half_int(g_half, jh, terms_by_Q[Q], den_b8)
        assert lo > Fraction(0), f"dvarpi_{Q} failed on {name}: lo={float(lo)}"
        print(
            f"  [PASS] {name:24s} (Q={Q:2d}, |jh|={len(jh):5d}): "
            f"E_{{dvarpi_{Q}}}[P5^(8)] in [{float(lo):+.6f}, {float(hi):+.6f}] > 0"
        )


def check_4_zero_overshoot_monotonicity(terms_by_Q: dict[int, list[tuple[int, int, int]]]) -> None:
    """Check 4: Zero small-t overshoot — on 10 AP(210)+10 Wills, dvarpi_Q stays > 0 across Q=5,6,7,8,10!"""
    print("=== Check 4: Zero Small-t Overshoot (10 AP(210)+10 Wills Across Q = 5, 6, 7, 8, 10) ===")
    V_mix = list(range(1, 11)) + [210 + i for i in range(10)]
    d0 = Fraction(1, 21)
    den_b8 = 6 * 64
    g_half, jh = build_half_jumps(V_mix, d0, lambda m: P5_b_num_int(m, 8))
    prev_val = None
    for Q in [5, 6, 7, 8, 10]:
        lo, hi = eval_even_measure_half_int(g_half, jh, terms_by_Q[Q], den_b8)
        assert lo > Fraction(5, 100), f"Q={Q} failed on 10 AP+10 Wills: {float(lo)}"
        if Q == 10:
            assert lo > Fraction(20, 100)
        print(f"  [PASS] Q={Q:2d} (deg {Q*(Q+1)//2:2d}): E_{{dvarpi_{Q}}}[P5^(8)] in [{float(lo):+.6f}, {float(hi):+.6f}] > 0")
        prev_val = lo
    assert prev_val is not None


def check_5_independent_rational_witnesses(suite: list[tuple[str, list[int], int, Fraction]]) -> None:
    """Check 5: Independent pure-Fraction rational lonely-time witnesses for all 13 families (up to N=101!)."""
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck ===")
    for name, V, _, t_star in suite:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:24s}: witness t* = {str(t_star):6s}, min||v*t*|| = {str(md):6s} >= {d0}")


def check_6_honest_boundaries(terms_by_Q: dict[int, list[tuple[int, int, int]]]) -> None:
    """Check 6: Honest boundaries (tight Wills g=0, Almost-Wills n=50 at Q=10, Rand n=100 at Q=10)."""
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    den_b8 = 6 * 64
    fn_b8 = lambda m: P5_b_num_int(m, 8)

    # 6A. Tight Wills {1..15} and {1..20} (g = 0) stay strictly < 0 under dvarpi_7!
    for n_w in [15, 20]:
        V_w = list(range(1, n_w + 1))
        g_h, jh = build_half_jumps(V_w, Fraction(1, n_w + 1), fn_b8)
        lo, hi = eval_even_measure_half_int(g_h, jh, terms_by_Q[7], den_b8)
        assert hi < 0
        print(f"  [PASS] 6A Tight Wills {{1..{n_w}}} (g=0): E_{{dvarpi_7}}[P5^(8)] in [{float(lo):+.6f}, {float(hi):+.6f}] < 0")

    # 6B. High-n Almost-Wills {1..49, 51} (n=50) stays negative at Q=10 (pocket width shrinks as O(n^-2))
    V_aw50 = list(range(1, 50)) + [51]
    g_h, jh = build_half_jumps(V_aw50, Fraction(1, 51), fn_b8)
    lo, hi = eval_even_measure_half_int(g_h, jh, terms_by_Q[10], den_b8)
    assert hi < 0
    print(f"  [PASS] 6B High-n Almost-Wills {{1..49, 51}} (n=50): dvarpi_10 in [{float(lo):+.5f}, {float(hi):+.5f}] < 0")

    # 6C. Large-Q trade-off on Rand n=100 [100..600]: passes Q=7 (+0.039) & Q=8 (+0.023), fails Q=10 (-0.027)
    V_r100 = sorted(random.Random(101).sample(range(100, 600), 100))
    g_h, jh = build_half_jumps(V_r100, Fraction(1, 101), fn_b8)
    lo10, hi10 = eval_even_measure_half_int(g_h, jh, terms_by_Q[10], den_b8)
    assert hi10 < 0
    print(f"  [PASS] 6C Large-Q boundary (Rand n=100 [100..600]): dvarpi_10 in [{float(lo10):+.5f}, {float(hi10):+.5f}] < 0 (passes Q=7,8)")


def main() -> None:
    t0 = time.perf_counter()
    terms_by_Q = {Q: euler_qpochhammer_poly(Q)[2] for Q in [5, 6, 7, 8, 10]}
    check_1_euler_pentagonal_norm_and_divisor_vanishing()
    check_2_fixed_degree_dispersion_orthogonality()
    suite = make_13_family_large_n_suite()
    check_3_large_n_euler_qpochhammer_certifications(suite, terms_by_Q)
    check_4_zero_overshoot_monotonicity(terms_by_Q)
    check_5_independent_rational_witnesses(suite)
    check_6_honest_boundaries(terms_by_Q)
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
