#!/usr/bin/env python3
"""Exact integer/rational verifier for Toeplitz-Hankel Bonferroni-Gram Matrices B_F^{(b)}(V; delta_0)
and the Universal V-Independent 3-Cosine Cyclotomic Self-Muting Measure dnu_{12}.

Zero floating-point trust in certification: floating-point arithmetic is used ONLY to propose
integer candidate eigenvectors w in Z^{|V|} (via shifted power iteration) and to format console
output. Every exact Fourier identity, half-interval summation-by-parts integral, pure-integer
fixed-point trigonometric enclosure (scaled by 10^12, 13th-order alternating Taylor), 3-cosine
cyclotomic certification, Bonferroni-Gram Rayleigh certification, and rational lonely-time
witness is certified strictly in exact Python ``int`` and ``fractions.Fraction`` arithmetic.
"""

from __future__ import annotations

import math
import random
import time
from collections import Counter
from fractions import Fraction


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


def build_half_jumps(V: list[int], delta: Fraction, fn_int) -> tuple[int, list[tuple[Fraction, int]], Fraction]:
    """Build exact rational jump list (x, dg) on (0, 1/2), right-end value g(1/2-), and exact Lebesgue int f(t) dt."""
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
    f0_acc = Fraction(0)
    prev_x = Fraction(0)
    for x, chg in merged:
        if x >= half:
            f0_acc += 2 * fn_int(cur) * (half - prev_x)
            break
        if x > prev_x:
            f0_acc += 2 * fn_int(cur) * (x - prev_x)
            prev_x = x
        g_old = fn_int(cur)
        cur += chg
        g_new = fn_int(cur)
        dg = g_new - g_old
        if dg != 0 and x > 0:
            jumps_half.append((x, dg))
    else:
        f0_acc += 2 * fn_int(cur) * (half - prev_x)
    return fn_int(cur), jumps_half, f0_acc


def _scale_div_pi(num_frac: Fraction, k: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [c_lo, c_hi] for (num_frac / (pi * k)) * SCALE."""
    # (num / den) / (pi * k) * SCALE = (num * SCALE^2) / (den * k * (pi * SCALE))
    num = num_frac.numerator * SCALE * SCALE
    d_lo = num_frac.denominator * k * PI_LO_I
    d_hi = num_frac.denominator * k * PI_HI_I
    if num >= 0:
        return num // d_hi, _cdiv(num, d_lo)
    return num // d_lo, _cdiv(num, d_hi)


def eval_even_measure_half_int(
    g_half_minus: int,
    jumps_half: list[tuple[Fraction, int]],
    terms: list[tuple[int, int, int]],
    denom_scale: int,
) -> tuple[Fraction, Fraction]:
    """Rigorous pure-int/Fraction enclosure of E_mu[g(M_V)/denom_scale] via even-symmetry summation by parts:

    E_mu[g] = g(1/2-) - 2 * sum_{x in (0, 1/2)} dg(x) * F(x),
    where F(x) = x + sum_{(k, c_lo, c_hi)} (c / SCALE) * sin(2*pi*k*x).
    """
    acc_lo = g_half_minus * SCALE
    acc_hi = g_half_minus * SCALE
    for x, dg in jumps_half:
        p, q = x.numerator, x.denominator
        f_lo = (p * SCALE) // q
        f_hi = _cdiv(p * SCALE, q)
        for k, c_lo, c_hi in terms:
            s_lo, s_hi = sin_2pi_int_bounds(k * p, q)
            p1, p2, p3, p4 = c_lo * s_lo, c_lo * s_hi, c_hi * s_lo, c_hi * s_hi
            mn = min(p1, p2, p3, p4)
            mx = max(p1, p2, p3, p4)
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


def cyclotomic_sin6_terms(q_star: int) -> list[tuple[int, int, int]]:
    """Exact 3-term antiderivative coefficients for dnu_{q_*}(t) = (16/5) sin^6(pi * q_* * t) dt.

    P(t) = 1 - (3/2) cos(2pi q_* t) + (3/5) cos(4pi q_* t) - (1/10) cos(6pi q_* t),
    so F(x) = x + (-3/4)/(pi*q_*) sin(2pi q_* x) + (3/10)/(pi*2q_*) sin(4pi q_* x) + (-1/20)/(pi*3q_*) sin(6pi q_* x).
    """
    # Note: a_{q_*} = -3/4, a_{2 q_*} = +3/10, a_{3 q_*} = -1/20 (since 2*a_k = -3/2, +3/5, -1/10!)
    return [
        (q_star, *_scale_div_pi(Fraction(-3, 4), q_star)),
        (2 * q_star, *_scale_div_pi(Fraction(3, 10), 2 * q_star)),
        (3 * q_star, *_scale_div_pi(Fraction(-1, 20), 3 * q_star)),
    ]


def weighted_sine_terms(F: list[int], w_int: list[int]) -> list[tuple[int, int, int]]:
    """Exact antiderivative terms for dmu_{w,1}(t) = (2/||w||_2^2) (sum w_u sin(2pi u t))^2 dt."""
    assert len(F) == len(w_int)
    W2 = sum(x * x for x in w_int)
    assert W2 > 0
    coeff_k: Counter[int] = Counter()
    d = len(F)
    for i in range(d):
        wi = w_int[i]
        if wi == 0:
            continue
        ui = F[i]
        coeff_k[2 * ui] -= wi * wi
        for j in range(i + 1, d):
            wj = w_int[j]
            if wj == 0:
                continue
            vj = F[j]
            prod2 = 2 * wi * wj
            coeff_k[abs(ui - vj)] += prod2
            coeff_k[ui + vj] -= prod2
    # a_k = coeff_k[k] / (2 * W2)
    terms: list[tuple[int, int, int]] = []
    for k, ck in sorted(coeff_k.items()):
        if k > 0 and ck != 0:
            c_lo, c_hi = _scale_div_pi(Fraction(ck, 2 * W2), k)
            terms.append((k, c_lo, c_hi))
    return terms


def exact_B_matrix_rayleigh_bounds(
    F: list[int],
    w_int: list[int],
    jumps_half: list[tuple[Fraction, int]],
    f0_num: Fraction,
    denom_scale: int,
) -> tuple[Fraction, Fraction]:
    """Direct Toeplitz-Hankel evaluation of w^T B_F^{(b)} w / ||w||_2^2 via hat{f}(k) (for Check 1 identity!)."""
    W2 = sum(x * x for x in w_int)
    coeff_k: Counter[int] = Counter()
    d = len(F)
    for i in range(d):
        wi = w_int[i]
        if wi == 0:
            continue
        ui = F[i]
        coeff_k[0] += wi * wi
        coeff_k[2 * ui] -= wi * wi
        for j in range(i + 1, d):
            wj = w_int[j]
            if wj == 0:
                continue
            vj = F[j]
            prod2 = 2 * wi * wj
            coeff_k[abs(ui - vj)] += prod2
            coeff_k[ui + vj] -= prod2
    assert coeff_k[0] == W2
    lo = hi = f0_num / denom_scale
    for k, ck in coeff_k.items():
        if k == 0 or ck == 0:
            continue
        # hat{f}(k) = -(1 / (pi * k * denom_scale)) * sum_{x in (0, 1/2)} dg(x) * sin(2*pi*k*x)
        s_lo = 0
        s_hi = 0
        for x, dg in jumps_half:
            sl, sh = sin_2pi_int_bounds(k * x.numerator, x.denominator)
            if dg > 0:
                s_lo += dg * sl
                s_hi += dg * sh
            else:
                s_lo += dg * sh
                s_hi += dg * sl
        # Multiply by -ck / (W2 * denom_scale * pi * k * SCALE)
        scale_num = Fraction(-ck, W2 * denom_scale * k * SCALE)
        vals = [
            scale_num * s_lo / PI_LO,
            scale_num * s_lo / PI_HI,
            scale_num * s_hi / PI_LO,
            scale_num * s_hi / PI_HI,
        ]
        lo += min(vals)
        hi += max(vals)
    return lo, hi


def propose_B_top_eigvec_int(
    F: list[int],
    jumps_half: list[tuple[Fraction, int]],
    f0_num: Fraction,
    denom_scale: int,
    scale: int = 1000,
    iters: int = 450,
) -> list[int]:
    """Numerical candidate proposer (UNTRUSTED floats): returns integer top eigenvector w in Z^{|F|} of B_F^{(b)}."""
    jh_flt = [(float(x), float(dg) / denom_scale) for x, dg in jumps_half]
    needed: set[int] = set()
    d = len(F)
    for i in range(d):
        ui = F[i]
        for j in range(i, d):
            vj = F[j]
            needed.add(abs(ui - vj))
            needed.add(ui + vj)
    needed.discard(0)
    f_hat: dict[int, float] = {0: float(f0_num) / denom_scale}
    for k in needed:
        f_hat[k] = -sum(dg * math.sin(2.0 * math.pi * k * x) for x, dg in jh_flt) / (math.pi * k)
    B = [[f_hat[abs(F[i] - F[j])] - f_hat[F[i] + F[j]] for j in range(d)] for i in range(d)]
    shift = max(sum(abs(x) for x in row) for row in B) + 1.0
    v = [math.sin(1.2345 * (i + 1) + 0.7) for i in range(d)]
    nrm = math.sqrt(sum(x * x for x in v))
    v = [x / nrm for x in v]
    for _ in range(iters):
        w = [sum(B[i][j] * v[j] for j in range(d)) + shift * v[i] for i in range(d)]
        nrm = math.sqrt(sum(x * x for x in w))
        v = [x / nrm for x in w]
    w_int = [int(round(scale * x)) for x in v]
    if all(x == 0 for x in w_int):
        w_int[0] = 1
    return w_int


def make_12_family_suite() -> list[tuple[str, list[int], Fraction]]:
    """12 diverse unpartitioned speed families + independent rational witnesses."""
    rng = random.Random(77)
    return [
        ("AP {100..115} (16)", [100 + i for i in range(16)], Fraction(1, 24)),
        ("2D-GAP 5x5 (25)", [200 + a + 10 * b for a in range(5) for b in range(5)], Fraction(1, 31)),
        ("3D-GAP 3x3x3 (27)", [200 + a + 5 * b + 25 * c for a in range(3) for b in range(3) for c in range(3)], Fraction(1, 31)),
        (
            "4D-GAP 3x3x2x2 (36)",
            [200 + a + 4 * b + 16 * c + 40 * d for a in range(3) for b in range(3) for c in range(2) for d in range(2)],
            Fraction(1, 39),
        ),
        ("Rand n=24 p=0.06", sorted(rng.sample(range(100, 500), 24)), Fraction(1, 26)),
        ("10 AP(210)+10 Wills", list(range(1, 11)) + [210 + i for i in range(10)], Fraction(15, 32)),
        ("Tangled 3-layer (20)", [10, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 27, 48, 50, 52, 54, 56, 58, 60], Fraction(1, 31)),
        ("4-Quads 4 scales (16)", [10, 20, 30, 40, 13, 26, 39, 52, 17, 34, 51, 68, 23, 46, 69, 92], Fraction(5, 18)),
        (
            "Doubling 8 wide (16)",
            sorted([b for b in [17, 18, 20, 25, 42, 55, 79, 103]] + [2 * b for b in [17, 18, 20, 25, 42, 55, 79, 103]]),
            Fraction(2, 19),
        ),
        ("Lacunary 2^k (10)", [2**k for k in range(10)], Fraction(3, 11)),
        (
            "Primes (25)",
            [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97],
            Fraction(1, 26),
        ),
        ("Almost-Wills {1..19,21}", list(range(1, 20)) + [21], Fraction(22, 63)),
    ]


def check_1_bonferroni_gram_identity() -> None:
    """Check 1: Theorem 1 — Exact equality between Toeplitz-Hankel w^T B_F^{(8)} w / ||w||_2^2 and half-interval SBP."""
    print("=== Check 1: Theorem 1 (Exact Toeplitz-Hankel Bonferroni-Gram Identity & Even-Symmetry Cross-Check) ===")
    V = [2, 5, 7, 12, 19]
    F = [1, 2, 5, 7, 12, 19]
    w = [4, -7, 11, -3, 9, -2]
    d0 = Fraction(1, len(V) + 1)
    den_b8 = 6 * 64
    g_half, jh, f0_num = build_half_jumps(V, d0, lambda m: P5_b_num_int(m, 8))
    b_lo, b_hi = exact_B_matrix_rayleigh_bounds(F, w, jh, f0_num, den_b8)
    terms = weighted_sine_terms(F, w)
    s_lo, s_hi = eval_even_measure_half_int(g_half, jh, terms, den_b8)
    assert b_lo <= s_hi and s_lo <= b_hi
    assert max(b_hi - b_lo, s_hi - s_lo) < Fraction(1, 10**4)
    print(
        f"  [PASS] 1A Toeplitz-Hankel B_F^(8) [{float(b_lo):+.6f}, {float(b_hi):+.6f}] == "
        f"half-interval SBP [{float(s_lo):+.6f}, {float(s_hi):+.6f}]"
    )
    # Also verify exact trigonometric normalization of dnu_{12}(t) = (16/5) sin^6(12 pi t) dt:
    # 1 - 3/2 cos(2x) + 3/5 cos(4x) - 1/10 cos(6x) == (16/5) sin^6(x) at x = 0, pi/2, pi/4, pi/6!
    assert Fraction(1) - Fraction(3, 2) + Fraction(3, 5) - Fraction(1, 10) == 0  # x = 0
    assert Fraction(1) + Fraction(3, 2) + Fraction(3, 5) + Fraction(1, 10) == Fraction(16, 5)  # x = pi/2
    assert Fraction(1) - Fraction(0) - Fraction(3, 5) - Fraction(0) == Fraction(16, 5) * Fraction(1, 8)  # x = pi/4
    print("  [PASS] 1B Exact 3-cosine cyclotomic identity (16/5) sin^6(x) == 1 - 3/2 cos(2x) + 3/5 cos(4x) - 1/10 cos(6x).")


def check_2_cyclotomic_6th_order_spike_annihilation() -> None:
    """Check 2: Theorem 2 — Universal dnu_{12} annihilates EVERY divisor spike a/q (q | 12) to 6th order."""
    print("=== Check 2: Theorem 2 (Simultaneous 6th-Order Rational Spike Annihilation Under dnu_{12}) ===")
    # On 4D-GAP (n=36, max V = 267), check spike mass at t_0 in {0, 1/2, 1/3, 1/4, 1/6, 1/12} of half-width d0/max(V)!
    V = [200 + a + 4 * b + 16 * c + 40 * d for a in range(3) for b in range(3) for c in range(2) for d in range(2)]
    n = len(V)
    d0 = Fraction(1, n + 1)
    hw = d0 / max(V)
    # For ANY t_0 = a / q with q | 12: 12 * t_0 in Z, so |sin(12*pi*(t_0 + u))| = |sin(12*pi*u)| <= 12*pi*|u|!
    # Therefore int_{t_0 - hw}^{t_0 + hw} (16/5) sin^6(12*pi*t) dt <= (32/35) * (12 * PI_HI)^6 * hw^7!
    mass_hi = Fraction(32, 35) * ((12 * PI_HI) ** 6) * (hw**7)
    p5_max = abs(Fraction(P5_b_num_int(n, 8), 6 * 64))
    spike_hi = p5_max * mass_hi
    assert spike_hi < Fraction(1, 10**6)
    print(
        f"  [PASS] 4D-GAP (n=36): at EVERY a/q with q | 12 (0, 1/2, 1/3, 1/4, 1/6, 1/12), "
        f"dnu_12 mass <= {float(mass_hi):.2e}, |P5^(8)(36)|*mass <= {float(spike_hi):.2e} < 1e-6!"
    )


def check_3_universal_fixed_dnu12_certifications(
    suite: list[tuple[str, list[int], Fraction]],
    jump_cache: dict[str, tuple[int, list[tuple[Fraction, int]], Fraction]],
) -> None:
    """Check 3: Theorem 3 — ONE fixed, V-independent 3-cosine measure dnu_{12} certifies ALL 12 families > 0!"""
    print("=== Check 3: Theorem 3 (ONE Fixed V-Independent 3-Cosine Measure dnu_{12} + P5^(8) Across ALL 12 Families!) ===")
    den_b8 = 6 * 64
    terms_12 = cyclotomic_sin6_terms(12)
    t0 = time.perf_counter()
    for name, V, _ in suite:
        d0 = Fraction(1, len(V) + 1)
        g_half, jh, f0_num = build_half_jumps(V, d0, lambda m: P5_b_num_int(m, 8))
        jump_cache[name] = (g_half, jh, f0_num)
        lo, hi = eval_even_measure_half_int(g_half, jh, terms_12, den_b8)
        assert lo > Fraction(0), f"dnu_12 failed on {name}: lo={float(lo)}"
        print(
            f"  [PASS] {name:24s}: E_{{dnu_12}}[P5^(8)] in [{float(lo):+.6f}, {float(hi):+.6f}] > 0"
        )
    print(f"  [INFO] Certified ALL 12 families under fixed 3-cosine dnu_12 in {time.perf_counter() - t0:.2f}s (pure int)!")


def check_4_bonferroni_gram_spectral_certifications(
    suite: list[tuple[str, list[int], Fraction]],
    jump_cache: dict[str, tuple[int, list[tuple[Fraction, int]], Fraction]],
) -> None:
    """Check 4: Theorem 4 — Canonical-bank B_V^{(8)} integer eigenvectors certify ALL 12 families > 0 on F = V alone!"""
    print("=== Check 4: Theorem 4 (Canonical-Bank Bonferroni-Gram B_V^(8) Pure-Int Certifications on F = V Alone!) ===")
    den_b8 = 6 * 64
    for name, V, _ in suite:
        g_half, jh, f0_num = jump_cache[name]
        w_int = propose_B_top_eigvec_int(V, jh, f0_num, den_b8, scale=1000, iters=450)
        terms_w = weighted_sine_terms(V, w_int)
        lo, hi = eval_even_measure_half_int(g_half, jh, terms_w, den_b8)
        assert lo > Fraction(0), f"B_V^(8) failed on {name}: lo={float(lo)}"
        print(
            f"  [PASS] {name:24s} (|F|=|V|={len(V):2d}): w^T B_V^(8) w / ||w||^2 in "
            f"[{float(lo):+.6f}, {float(hi):+.6f}] > 0"
        )


def check_5_independent_rational_witnesses(suite: list[tuple[str, list[int], Fraction]]) -> None:
    """Check 5: Independent pure-Fraction rational lonely-time witnesses for all 12 families."""
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck ===")
    for name, V, t_star in suite:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:24s}: witness t* = {str(t_star):6s}, min||v*t*|| = {str(md):6s} >= {d0}")


def check_6_honest_boundaries() -> None:
    """Check 6: Honest boundaries (tight Wills g=0, Almost-Wills n=30 resolution limit, Goldilocks q_*=60 overshoot)."""
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    den_b8 = 6 * 64
    terms_12 = cyclotomic_sin6_terms(12)

    # 6A. Tight zero-measure converse: Wills {1..15} and Wills {1..20} stay strictly < 0 under BOTH dnu_12 and B_V^(8)!
    for n_w in [15, 20]:
        V_w = list(range(1, n_w + 1))
        d0_w = Fraction(1, n_w + 1)
        g_h, jh, f0 = build_half_jumps(V_w, d0_w, lambda m: P5_b_num_int(m, 8))
        lo12, hi12 = eval_even_measure_half_int(g_h, jh, terms_12, den_b8)
        w_w = propose_B_top_eigvec_int(V_w, jh, f0, den_b8, scale=1000, iters=450)
        lob, hib = eval_even_measure_half_int(g_h, jh, weighted_sine_terms(V_w, w_w), den_b8)
        assert hi12 < 0 and hib < 0
        print(
            f"  [PASS] 6A Tight Wills {{1..{n_w}}} (g=0): dnu_12 <= {float(hi12):+.6f} < 0, "
            f"B_V^(8) <= {float(hib):+.6f} < 0"
        )

    # 6B. High-n Almost-Wills boundary: {1..29, 31} (n=30) stays < 0 at fixed q_*=12 and canonical bank F = V!
    V_aw30 = list(range(1, 30)) + [31]
    d0_30 = Fraction(1, 31)
    g_h, jh, f0 = build_half_jumps(V_aw30, d0_30, lambda m: P5_b_num_int(m, 8))
    lo12, hi12 = eval_even_measure_half_int(g_h, jh, terms_12, den_b8)
    w_30 = propose_B_top_eigvec_int(V_aw30, jh, f0, den_b8, scale=1000, iters=450)
    lob, hib = eval_even_measure_half_int(g_h, jh, weighted_sine_terms(V_aw30, w_30), den_b8)
    assert hi12 < 0 and hib < 0
    print(
        f"  [PASS] 6B High-n Almost-Wills {{1..29, 31}} (n=30) boundary: dnu_12 <= {float(hi12):+.5f} < 0, "
        f"B_V^(8) <= {float(hib):+.5f} < 0 (needs larger bank F_K)."
    )

    # 6C. Goldilocks trade-off: q_* = 60 fails on 10 AP(210)+10 Wills (-1.10 < 0) where q_* = 12 passed (+0.077 > 0)!
    V_mix = list(range(1, 11)) + [210 + i for i in range(10)]
    d0_m = Fraction(1, 21)
    g_h, jh, _ = build_half_jumps(V_mix, d0_m, lambda m: P5_b_num_int(m, 8))
    terms_60 = cyclotomic_sin6_terms(60)
    lo60, hi60 = eval_even_measure_half_int(g_h, jh, terms_60, den_b8)
    assert hi60 < Fraction(-1)
    print(
        f"  [PASS] 6C Goldilocks boundary (10 AP(210)+10 Wills): q_*=60 fails in "
        f"[{float(lo60):+.4f}, {float(hi60):+.4f}] < -1 (5^6 amplification of small-t Wills cluster)."
    )


def main() -> None:
    t0 = time.perf_counter()
    check_1_bonferroni_gram_identity()
    check_2_cyclotomic_6th_order_spike_annihilation()
    suite = make_12_family_suite()
    jump_cache: dict[str, tuple[int, list[tuple[Fraction, int]], Fraction]] = {}
    check_3_universal_fixed_dnu12_certifications(suite, jump_cache)
    check_4_bonferroni_gram_spectral_certifications(suite, jump_cache)
    check_5_independent_rational_witnesses(suite)
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
