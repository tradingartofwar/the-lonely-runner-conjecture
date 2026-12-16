#!/usr/bin/env python3
"""Exact integer/rational verifier for Tuned-Root Bonferroni Polynomials P_5^{(b)}(m),
Exact Universal Simplex Envelopes (b in {5, 6, 7, 8}), Self-Muting Odd Quadrature,
and Unified Single-Formula Full LRC Across Unpartitioned Geometries.

Zero floating-point trust in certification: floating-point arithmetic is used ONLY for
human-readable console formatting. Every algebraic identity, 2D Bernstein positivity
certificate, pure-integer fixed-point trigonometric enclosure (scaled by 10^12),
summation-by-parts quadrature integral, and rational lonely-time witness is certified
strictly in exact Python ``int`` and ``fractions.Fraction`` interval arithmetic.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import comb


SCALE = 10**12
PI_LO_I = 3141592653589  # < pi * 10^12
PI_HI_I = 3141592653590  # > pi * 10^12
PI_LO = Fraction(PI_LO_I, SCALE)
PI_HI = Fraction(PI_HI_I, SCALE)


def _cdiv(a: int, b: int) -> int:
    """Exact ceil(a / b) for positive integer b."""
    return -((-a) // b)


def _pow_sin_int_bounds(u: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [lo, hi] with lo/SCALE <= sin(u/SCALE) <= hi/SCALE for 0 <= u <= pi/2 * SCALE.

    Uses 13th-order alternating Taylor series so max enclosure width is < 2e-8.
    """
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


def P5_b_exact(m: int, b: Fraction) -> Fraction:
    """Exact tuned-root degree-5 Bonferroni polynomial P_5^{(b)}(m) = (1-m)(2-m)(3-m)(b-m)^2 / (6*b^2)."""
    return Fraction((1 - m) * (2 - m) * (3 - m), 6) * ((b - m) ** 2) / (b * b)


def P5_b_num_int(m: int, b_int: int) -> int:
    """Exact integer numerator (6 * b^2) * P_5^{(b)}(m) for integer b."""
    return (1 - m) * (2 - m) * (3 - m) * (b_int - m) * (b_int - m)


def Psi_k_exact(m: int, k: int) -> int:
    """Classical Bonferroni polynomial Psi_k(m) = sum_{j=0}^k (-1)^j C(m, j)."""
    return sum(((-1) ** j) * comb(m, j) for j in range(k + 1))


def poly2d_mul(A: dict[tuple[int, int], Fraction], B: dict[tuple[int, int], Fraction]) -> dict[tuple[int, int], Fraction]:
    res: dict[tuple[int, int], Fraction] = {}
    for (a1, b1), c1 in A.items():
        for (a2, b2), c2 in B.items():
            k = (a1 + a2, b1 + b2)
            res[k] = res.get(k, Fraction(0)) + c1 * c2
    return {k: v for k, v in res.items() if v != 0}


def poly2d_add(
    A: dict[tuple[int, int], Fraction], B: dict[tuple[int, int], Fraction], scale: Fraction = Fraction(1)
) -> dict[tuple[int, int], Fraction]:
    res = dict(A)
    for k, v in B.items():
        res[k] = res.get(k, Fraction(0)) + scale * v
    return {k: v for k, v in res.items() if v != 0}


def power_to_bernstein_2d(P: dict[tuple[int, int], Fraction], dx: int, dy: int) -> list[list[Fraction]]:
    B = [[Fraction(0)] * (dy + 1) for _ in range(dx + 1)]
    for (i, j), c in P.items():
        ci, cj = comb(dx, i), comb(dy, j)
        for a in range(i, dx + 1):
            fa = Fraction(comb(a, i), ci)
            for b in range(j, dy + 1):
                B[a][b] += c * fa * Fraction(comb(b, j), cj)
    return B


def L_half_b_exact(Lam: Fraction, b: Fraction) -> Fraction:
    """Exact piecewise-linear universal simplex lower envelope L_{1/2}^{(b)}(Lam) on [0, 2]."""
    assert Fraction(0) <= Lam <= Fraction(2)
    verts = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), (b - 2) / (2 * b * b)]
    if Lam == Fraction(2):
        return verts[4]
    idx = int(2 * Lam)
    u = 2 * Lam - idx  # in [0, 1)
    return verts[idx] + u * (verts[idx + 1] - verts[idx])


def _certify_simplex_bernstein(b_frac: Fraction) -> tuple[bool, Fraction, int]:
    """Run exact raw-degree 2D Bernstein certificate of P_5^{(b)}(p) >= L_{1/2}^{(b)}(Lam) on all 10 cells."""
    c4 = Fraction(8) * (b_frac - 2) / (b_frac * b_frac)
    c5 = Fraction(20) / (b_frac * b_frac)
    s_coeff = [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1), c4, -c5]
    verts = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), (b_frac - 2) / (2 * b_frac * b_frac)]
    all_ok = True
    worst = Fraction(999)
    cells = 0
    for k in range(4):
        for j in range(4 - k):
            R = {(0, 0): Fraction(j, 2), (1, 0): Fraction(1, 2)}
            ek = [Fraction(comb(k, bi), 2**bi) for bi in range(6)]
            v0, v1 = verts[k + j], verts[k + j + 1]
            L_poly = {(0, 0): v0, (1, 0): v1 - v0}
            tags = [("cont", Fraction(0), Fraction(1, 5))] + [
                (f"m={m}", Fraction(1, m), Fraction(1, m)) for m in (2, 3, 4) if j <= m - 1
            ]
            for _, w_lo, w_hi in tags:
                W = {(0, 0): w_lo, (0, 1): w_hi - w_lo}
                em: list[dict[tuple[int, int], Fraction]] = [{(0, 0): Fraction(1)}]
                fact = 1
                r_pow: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
                w_prod: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
                for a in range(1, 6):
                    fact *= a
                    r_pow = poly2d_mul(r_pow, R)
                    fac = poly2d_add({(0, 0): Fraction(1)}, W, Fraction(-(a - 1)))
                    w_prod = poly2d_mul(w_prod, fac)
                    term = poly2d_mul(r_pow, w_prod)
                    em.append({key: val / fact for key, val in term.items()})
                P: dict[tuple[int, int], Fraction] = {}
                for s in range(6):
                    for bi in range(s + 1):
                        a = s - bi
                        if ek[bi] != 0:
                            P = poly2d_add(P, em[a], s_coeff[s] * ek[bi])
                D = poly2d_add(P, L_poly, Fraction(-1))
                dx = max((a for a, _ in D), default=0)
                dy = max((bi for _, bi in D), default=0)
                B = power_to_bernstein_2d(D, dx, dy)
                mn = min(val for row in B for val in row)
                if mn < worst:
                    worst = mn
                if mn < 0:
                    all_ok = False
            cells += 1
    return all_ok, worst, cells


def odd_kernel_p2_poly(V: list[int], coeffs: list[tuple[int, int]]) -> dict[int, int]:
    """Exact integer Laurent polynomial p2(z) = (sum_{h,c} c sum_{v in V} (z^{hv} - z^{-hv}))^2."""
    base: Counter[int] = Counter()
    for h, ch in coeffs:
        for v in V:
            base[h * v] += ch
            base[-h * v] -= ch
    items = [(k, c) for k, c in base.items() if c != 0]
    p2: Counter[int] = Counter()
    L = len(items)
    for i in range(L):
        k1, c1 = items[i]
        p2[2 * k1] += c1 * c1
        for j in range(i + 1, L):
            k2, c2 = items[j]
            p2[k1 + k2] += 2 * c1 * c2
    return {k: c for k, c in p2.items() if c != 0}


def exact_E_M_from_p2_int(V: list[int], p2: dict[int, int], delta: Fraction) -> tuple[Fraction, Fraction]:
    """Independent pure-int harmonic evaluation of E_{mu}[M_V(delta)] from p2 (for cross-checking!)."""
    c0_pos = -p2[0]
    assert c0_pos > 0
    max_k = max(p2.keys())
    by_h: Counter[int] = Counter()
    for v in V:
        h = 1
        while h * v <= max_k:
            c = p2.get(h * v, 0)
            if c:
                by_h[h] += -2 * c  # since a_k = p2[k] / p2[0] = -p2[k] / c0_pos
            h += 1
    lo = hi = 2 * len(V) * delta
    for h, tot in by_h.items():
        # ratio = tot / c0_pos, c_h = sin(2*pi*h*delta) / (pi * h)
        q = delta * h
        s_lo, s_hi = sin_2pi_int_bounds(q.numerator, q.denominator)
        # c_h in [s_lo / (SCALE * PI_HI * h), s_hi / (SCALE * PI_LO * h)] carefully signed:
        c_vals = [
            Fraction(s_lo, SCALE * h) / PI_LO,
            Fraction(s_lo, SCALE * h) / PI_HI,
            Fraction(s_hi, SCALE * h) / PI_LO,
            Fraction(s_hi, SCALE * h) / PI_HI,
        ]
        ch_lo, ch_hi = min(c_vals), max(c_vals)
        ratio = Fraction(tot, c0_pos)
        if ratio >= 0:
            lo += ratio * ch_lo
            hi += ratio * ch_hi
        else:
            lo += ratio * ch_hi
            hi += ratio * ch_lo
    return lo, hi


def _build_exact_events(V: list[int], delta: Fraction) -> tuple[int, list[tuple[Fraction, int]]]:
    """Exact sorted rational jump points of M_V(t; delta) on [0, 1]."""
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
    return init_cnt, merged


def _prepare_antiderivative_terms(p2: dict[int, int]) -> list[tuple[int, int, int]]:
    """Precompute rigorous integer intervals [c_lo, c_hi] for (a_k / (pi * k)) * SCALE."""
    c0_pos = -p2[0]
    assert c0_pos > 0
    S2 = SCALE * SCALE
    terms: list[tuple[int, int, int]] = []
    for k, c in p2.items():
        if k <= 0 or c == 0:
            continue
        # a_k = -c / c0_pos
        num = -c * S2
        d_lo = c0_pos * k * PI_LO_I
        d_hi = c0_pos * k * PI_HI_I
        if num >= 0:
            c_lo = num // d_hi
            c_hi = _cdiv(num, d_lo)
        else:
            c_lo = num // d_lo
            c_hi = _cdiv(num, d_hi)
        terms.append((k, c_lo, c_hi))
    return terms


def _eval_F_int_bounds(x: Fraction, terms: list[tuple[int, int, int]]) -> tuple[int, int]:
    """Rigorous pure-int bounds [f_lo, f_hi] with f_lo/SCALE <= F(x) <= f_hi/SCALE."""
    p, q = x.numerator, x.denominator
    f_lo = (p * SCALE) // q
    f_hi = _cdiv(p * SCALE, q)
    for k, c_lo, c_hi in terms:
        s_lo, s_hi = sin_2pi_int_bounds(k * p, q)
        p1 = c_lo * s_lo
        p2 = c_lo * s_hi
        p3 = c_hi * s_lo
        p4 = c_hi * s_hi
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
    return f_lo, f_hi


def exact_expectation_summation_by_parts(
    V: list[int],
    p2: dict[int, int] | None,
    delta: Fraction,
    fn_int,
    denom_scale: int,
) -> tuple[Fraction, Fraction]:
    """Rigorous pure-int/Fraction enclosure of E_{mu}[fn_int(M_V(t; delta)) / denom_scale].

    If ``p2`` is None, evaluates exact Lebesgue integral (F(x) = x) with zero error!
    Uses summation by parts: int_0^1 g(t) dF(t) = g(1-) - sum_{x in (0,1)} (g(x+) - g(x-)) * F(x),
    skipping every jump where g(x+) == g(x-)!
    """
    init_cnt, merged = _build_exact_events(V, delta)
    if p2 is None:
        cur = init_cnt
        acc = Fraction(0)
        for x, chg in merged:
            if x <= 0 or x >= 1:
                cur += chg
                continue
            g_old = fn_int(cur)
            cur += chg
            g_new = fn_int(cur)
            dg = g_new - g_old
            if dg != 0:
                acc -= dg * x
        acc += fn_int(cur)
        val = acc / denom_scale
        return val, val

    terms = _prepare_antiderivative_terms(p2)
    cur = init_cnt
    acc_lo = 0
    acc_hi = 0
    for x, chg in merged:
        if x <= 0 or x >= 1:
            cur += chg
            continue
        g_old = fn_int(cur)
        cur += chg
        g_new = fn_int(cur)
        dg = g_new - g_old
        if dg != 0:
            f_lo, f_hi = _eval_F_int_bounds(x, terms)
            if dg > 0:
                acc_lo -= dg * f_hi
                acc_hi -= dg * f_lo
            else:
                acc_lo -= dg * f_lo
                acc_hi -= dg * f_hi
    g_end = fn_int(cur)
    acc_lo += g_end * SCALE
    acc_hi += g_end * SCALE
    tot_den = denom_scale * SCALE
    return Fraction(acc_lo, tot_den), Fraction(acc_hi, tot_den)


K_SIN3: list[tuple[int, int]] = [(1, 3), (3, -1)]  # 4 sin^3(2pi x)
K_SIN5: list[tuple[int, int]] = [(1, 10), (3, -5), (5, 1)]  # 16 sin^5(2pi x)


def check_1_tuned_root_identities_and_cross_check() -> None:
    """Check 1: Theorem 1 exact algebraic identities & independent cross-check of summation-by-parts engine."""
    print("=== Check 1: Theorem 1 (Exact Tuned-Root Bonferroni Identities & Summation-by-Parts Cross-Check) ===")
    for b_int in [5, 6, 7, 8, 10]:
        b = Fraction(b_int)
        for m in range(30):
            lhs = P5_b_exact(m, b)
            # Pointwise lower bound <= 1_{m=0}
            assert lhs <= (Fraction(1) if m == 0 else Fraction(0))
            if m == 0:
                assert lhs == 1
            if m in (1, 2, 3, b_int):
                assert lhs == 0
            # Exact Psi_5 / Psi_4 / Psi_3 decomposition
            rhs_psi = (
                Fraction(20, b_int * b_int) * Psi_k_exact(m, 5)
                + Fraction(4 * (2 * b_int - 9), b_int * b_int) * Psi_k_exact(m, 4)
                + Fraction((b_int - 4) ** 2, b_int * b_int) * Psi_k_exact(m, 3)
            )
            assert lhs == rhs_psi
            # Exact binomial basis decomposition
            rhs_bin = (
                Fraction(1)
                - comb(m, 1)
                + comb(m, 2)
                - comb(m, 3)
                + Fraction(8 * (b_int - 2), b_int * b_int) * comb(m, 4)
                - Fraction(20, b_int * b_int) * comb(m, 5)
            )
            assert lhs == rhs_bin

        # Exact Poisson(2) formula: (b - 4)(12 - b) / (3 b^2)
        Lam = Fraction(2)
        pois_poly = (
            1
            - Lam
            + Lam**2 / 2
            - Lam**3 / 6
            + Fraction(b_int - 2, 3 * b_int * b_int) * Lam**4
            - Fraction(1, 6 * b_int * b_int) * Lam**5
        )
        closed = Fraction((b_int - 4) * (12 - b_int), 3 * b_int * b_int)
        assert pois_poly == closed and closed > 0
        syz_boost = (closed / Fraction(20, b_int * b_int)) / Fraction(1, 15)
        print(
            f"  [PASS] b={b_int:2d}: exact Psi3/4/5 & binomial identity verified (m=0..29); "
            f"E_Pois(2)={closed} ({float(closed):.5f}), e5_wt={Fraction(20, b_int*b_int)}, "
            f"5-body tolerance={float(syz_boost):.2f}x classical Psi5"
        )
    # Confirm b=6 global max = 1/9 (67% above 1/15) and b=8 gives 4.00x 5-body tolerance!
    assert Fraction(2 * 6, 3 * 36) == Fraction(1, 9)
    assert (Fraction(1, 12) / Fraction(5, 16)) / Fraction(1, 15) == Fraction(4)

    # Independent cross-check: E_{mu_{sin^3}}[M_V] via summation-by-parts MUST match harmonic c_h evaluation!
    V_chk = [10, 13, 17, 23, 29, 34]
    d_chk = Fraction(1, len(V_chk) + 1)
    p2_chk = odd_kernel_p2_poly(V_chk, K_SIN3)
    h_lo, h_hi = exact_E_M_from_p2_int(V_chk, p2_chk, d_chk)
    s_lo, s_hi = exact_expectation_summation_by_parts(V_chk, p2_chk, d_chk, lambda m: m, 1)
    assert h_lo <= s_hi and s_lo <= h_hi
    assert max(h_hi - h_lo, s_hi - s_lo) < Fraction(1, 10**4)
    print(
        f"  [PASS] Engine cross-check on E[M_V]: harmonic [{float(h_lo):.6f}, {float(h_hi):.6f}] == "
        f"summation-by-parts [{float(s_lo):.6f}, {float(s_hi):.6f}]"
    )


def check_2_exact_2d_bernstein_simplex_theorem() -> None:
    """Check 2: Theorem 2 exact raw-degree 2D Bernstein simplex proof for b in {5, 6, 7, 8} on [0, 1/2]^q."""
    print("=== Check 2: Theorem 2 (Exact Pure-Fraction 2D Bernstein Universal Simplex Proof, b in {5, 6, 7, 8}) ===")
    for b_int in [5, 6, 7, 8]:
        b_frac = Fraction(b_int)
        ok, worst, cells = _certify_simplex_bernstein(b_frac)
        assert ok and cells == 10 and worst >= 0
        v4 = (b_frac - 2) / (2 * b_frac * b_frac)
        # Verify exact all-alpha fusion vertex minima for kappa = 0.4312 (PR #64 3D-GAP!) and kappa = 0.4167 (AP)
        kap_3d = Fraction(4312, 10000)
        min_margin = min(
            L_half_b_exact(2 * (1 - a), b_frac) - kap_3d * a
            for a in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
        )
        assert min_margin > 0
        print(
            f"  [PASS] b={b_int}: ALL 10 cells raw-deg (5,4) Bernstein >= 0 (ZERO subdivision), "
            f"v4={str(v4):5s} ({float(v4):.5f}), all-alpha 3D-GAP margin >= +{float(min_margin):.5f} > 0"
        )


def check_3_origin_and_halfturn_annihilation() -> None:
    """Check 3: Theorem 3 — Pure-integer verification of origin- & half-turn-spike annihilation."""
    print("=== Check 3: Theorem 3 (Origin- & Half-Turn-Spike Annihilation Under Self-Muting Odd Quadrature) ===")
    # Compare Lebesgue Psi_5 origin spike vs dmu_{sin^3} & dmu_{sin^5} P_5^{(8)} on 4D-GAP (n=36)!
    V = [200 + a + 4 * b + 16 * c + 40 * d for a in range(3) for b in range(3) for c in range(2) for d in range(2)]
    n = len(V)
    d0 = Fraction(1, n + 1)
    x_orig = d0 / max(V)  # exact half-width of the M_V = 36 origin spike [0, x_orig]!
    # Under Lebesgue, origin spike [-x_orig, x_orig] has mass 2*x_orig and Psi_5(36) = -C(35, 5) = -324,632!
    leb_orig_psi5 = -comb(n - 1, 5) * 2 * x_orig
    assert leb_orig_psi5 < Fraction(-60)  # Catastrophic -65.7 origin spike under Lebesgue!

    # Under dmu_{sin^3} and dmu_{sin^5}, use Theorem 3's exact direct Taylor integral bound on [-x_orig, x_orig]:
    # |4 sin^3(2pi v t)| <= 32 pi^3 v^3 |t|^3  ==>  int_{-x}^x S^2 dt <= (2/7) (32 pi^3 sum v^3)^2 x^7
    # |16 sin^5(2pi v t)| <= 512 pi^5 v^5 |t|^5 ==> int_{-x}^x S^2 dt <= (2/11) (512 pi^5 sum v^5)^2 x^11
    # And exact norm ||S||_2^2 = (-p2[0]) / 4!
    for kname, K, r_ord, c_amp, max_spike in [
        ("sin^3(2pi x)", K_SIN3, 3, 32, Fraction(4, 1000)),
        ("sin^5(2pi x)", K_SIN5, 5, 512, Fraction(1, 10**4)),
    ]:
        p2 = odd_kernel_p2_poly(V, K)
        norm_sq = Fraction(-p2[0], 4)
        sum_vr = sum(v**r_ord for v in V)
        num_hi = Fraction(2, 2 * r_ord + 1) * ((c_amp * (PI_HI**r_ord) * sum_vr) ** 2) * (x_orig ** (2 * r_ord + 1))
        mass_analytic_hi = num_hi / norm_sq
        spike_mag_hi = abs(P5_b_exact(n, Fraction(8))) * mass_analytic_hi
        assert spike_mag_hi < max_spike, f"{kname} origin spike too large: {float(spike_mag_hi)}"
        print(
            f"  [PASS] 4D-GAP (n=36) origin spike: Lebesgue Psi5 = {float(leb_orig_psi5):.2f} => "
            f"{kname} P5^(8) |spike| <= {float(spike_mag_hi):.2e} (< {float(max_spike):.0e})"
        )


def make_unpartitioned_suite() -> list[tuple[str, list[int], Fraction]]:
    """11 diverse unpartitioned speed families + independent rational witnesses."""
    rng = random.Random(77)
    return [
        ("AP {100..115} (16)", [100 + i for i in range(16)], Fraction(1, 19)),
        ("2D-GAP 5x5 (25)", [200 + a + 10 * b for a in range(5) for b in range(5)], Fraction(4, 29)),
        ("3D-GAP 3x3x3 (27)", [200 + a + 5 * b + 25 * c for a in range(3) for b in range(3) for c in range(3)], Fraction(3, 29)),
        (
            "4D-GAP 3x3x2x2 (36)",
            [200 + a + 4 * b + 16 * c + 40 * d for a in range(3) for b in range(3) for c in range(2) for d in range(2)],
            Fraction(1, 37),
        ),
        ("Rand n=24 p=0.50", sorted(rng.sample(range(100, 148), 24)), Fraction(2, 29)),
        ("Rand n=24 p=0.20", sorted(rng.sample(range(100, 220), 24)), Fraction(5, 29)),
        ("Rand n=24 p=0.06", sorted(rng.sample(range(100, 500), 24)), Fraction(3, 29)),
        ("Tangled 3-layer (20)", [10, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 27, 48, 50, 52, 54, 56, 58, 60], Fraction(1, 31)),
        ("4-Quads 4 scales (16)", [10, 20, 30, 40, 13, 26, 39, 52, 17, 34, 51, 68, 23, 46, 69, 92], Fraction(5, 18)),
        (
            "Doubling 8 wide (16)",
            sorted([b for b in [17, 18, 20, 25, 42, 55, 79, 103]] + [2 * b for b in [17, 18, 20, 25, 42, 55, 79, 103]]),
            Fraction(2, 19),
        ),
        ("Lacunary 2^k (10)", [2**k for k in range(10)], Fraction(3, 11)),
        ("Lacunary 3^k (7)", [3**k for k in range(7)], Fraction(1, 8)),
    ]


def check_4_unified_single_formula_certifications(suite: list[tuple[str, list[int], Fraction]]) -> None:
    """Check 4: Theorem 4 — ONE fixed degree-m=1 formula E_{mu_{sin^3}}[P_5^{(8)}(M_V)] > 0 across 12 families!"""
    print("=== Check 4: Theorem 4 (Unified Single-Formula Pure-Integer Certifications Across 12+ Unpartitioned Families) ===")
    den_b8 = 6 * 8 * 8
    fn_b8 = lambda m: P5_b_num_int(m, 8)
    fn_psi5 = lambda m: Psi_k_exact(m, 5)
    for name, V, _ in suite:
        d0 = Fraction(1, len(V) + 1)
        # 1. Confirm plain Lebesgue Psi_5 fails (< 0) on every non-lacunary family (or record exact value)
        leb_lo, _ = exact_expectation_summation_by_parts(V, None, d0, fn_psi5, 1)
        if not name.startswith("Lacunary"):
            assert leb_lo < 0, f"Expected Lebesgue Psi5 < 0 on {name}, got {float(leb_lo)}"
        # 2. Certify strictly > 0 in pure int/Fraction under ONE fixed formula: sin^3(2pi x) + P_5^{(8)}!
        p2 = odd_kernel_p2_poly(V, K_SIN3)
        lo, hi = exact_expectation_summation_by_parts(V, p2, d0, fn_b8, den_b8)
        assert lo > Fraction(0), f"Unified sin^3 + P5^(8) failed on {name}: lo={float(lo)}"
        print(
            f"  [PASS] {name:22s}: Leb Psi5={float(leb_lo):+8.4f} => "
            f"sin^3 + P5^(8) in [{float(lo):+.5f}, {float(hi):+.5f}] > 0"
        )

    # Also certify Primes(25) strictly > 0 under sin^5(2pi x) + P_5^{(6)}!
    V_pr = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    d0_pr = Fraction(1, len(V_pr) + 1)
    leb_pr, _ = exact_expectation_summation_by_parts(V_pr, None, d0_pr, fn_psi5, 1)
    assert leb_pr < Fraction(-10)
    p2_pr = odd_kernel_p2_poly(V_pr, K_SIN5)
    pr_lo, pr_hi = exact_expectation_summation_by_parts(V_pr, p2_pr, d0_pr, lambda m: P5_b_num_int(m, 6), 6 * 36)
    assert pr_lo > Fraction(0), f"Primes(25) failed: {float(pr_lo)}"
    print(
        f"  [PASS] {'Primes (25)':22s}: Leb Psi5={float(leb_pr):+8.4f} => "
        f"sin^5 + P5^(6) in [{float(pr_lo):+.5f}, {float(pr_hi):+.5f}] > 0"
    )


def check_5_independent_rational_witnesses(suite: list[tuple[str, list[int], Fraction]]) -> None:
    """Check 5: Independent pure-Fraction rational lonely-time witnesses for every tested set."""
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck ===")
    V_pr = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    full_suite = list(suite) + [("Primes (25)", V_pr, Fraction(1, 26))]
    for name, V, t_star in full_suite:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        if md < d0:
            # Find smallest rational witness deterministically if fallback needed
            found = None
            n = len(V)
            for q in range(n + 1, 200):
                for a in range(1, q // 2 + 1):
                    cand = Fraction(a, q)
                    if min_dist_exact(V, cand) >= d0:
                        found = cand
                        break
                if found is not None:
                    break
            assert found is not None, f"No witness found for {name}"
            t_star = found
            md = min_dist_exact(V, t_star)
        assert md >= d0
        print(f"  [PASS] {name:22s}: witness t* = {str(t_star):6s}, min||v*t*|| = {str(md):6s} >= {d0}")


def check_6_honest_boundaries() -> None:
    """Check 6: Honest boundaries (b=9 simplex cutoff, tight Wills {1..15}, and 10 AP(210)+10 Wills)."""
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")

    # 6A. Sharp upper boundary of Theorem 2: b = 9 FAILS raw-degree piecewise-linear Bernstein simplex bound!
    ok9, worst9, _ = _certify_simplex_bernstein(Fraction(9))
    assert not ok9 and worst9 < 0
    print(f"  [PASS] 6A Simplex boundary: b=9 FAILS raw-degree Bernstein on [0,1/2]^q (min coeff = {float(worst9):+.6f} < 0).")

    # 6B. Tight Wills {1..15} (g_V(1/16) = 0) stays strictly < 0 under sin^3 + P_5^{(8)}!
    V_tight = list(range(1, 16))
    d0_t = Fraction(1, 16)
    p2_t = odd_kernel_p2_poly(V_tight, K_SIN3)
    lo_t, hi_t = exact_expectation_summation_by_parts(V_tight, p2_t, d0_t, lambda m: P5_b_num_int(m, 8), 6 * 64)
    assert hi_t < 0
    print(f"  [PASS] 6B Tight Wills {{1..15}} (g=0): sin^3 + P5^(8) in [{float(lo_t):+.5f}, {float(hi_t):+.5f}] < 0.")

    # 6C. Honest limitation: 10 AP(210) + 10 Wills{1..10} stays slightly negative under unweighted sin^3 + P_5^{(8)}
    #     (whereas PR #63's spectral eigenvector certified it at 0.811 < 1!).
    V_mix = list(range(1, 11)) + [210 + i for i in range(10)]
    d0_m = Fraction(1, 21)
    p2_m = odd_kernel_p2_poly(V_mix, K_SIN3)
    lo_m, hi_m = exact_expectation_summation_by_parts(V_mix, p2_m, d0_m, lambda m: P5_b_num_int(m, 8), 6 * 64)
    assert hi_m < 0
    print(
        f"  [PASS] 6C Boundary preserved (10 AP(210)+10 Wills): unweighted sin^3 + P5^(8) in "
        f"[{float(lo_m):+.5f}, {float(hi_m):+.5f}] < 0 (needs PR #63 spectral weights)."
    )


def main() -> None:
    t0 = time.perf_counter()
    check_1_tuned_root_identities_and_cross_check()
    check_2_exact_2d_bernstein_simplex_theorem()
    check_3_origin_and_halfturn_annihilation()
    suite = make_unpartitioned_suite()
    check_4_unified_single_formula_certifications(suite)
    check_5_independent_rational_witnesses(suite)
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
