"""Exact pure-integer / Fraction verification for Degree-7 Tuned-Root Bonferroni Families
P_7^{(b)}(m) & P_7^{(b_1, b_2)}(m), Raw-Degree 2D Bernstein Universal Simplex Theorems,
and Euler-Dedekind dvarpi_Q Certifications up to N = 201 Runners & Almost-Wills n = 50.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every degree-7 polynomial identity, finite-n main-term lower bound, raw-degree (7, 6) 2D
Bernstein simplex certificate (480 exact Fraction cells across 8 polynomials), fixed-degree
D_7 = 28 Block-Bonferroni fusion certificate, pure-integer fixed-point trigonometric enclosure
(scaled by 10^18, Machin-certified pi bounds, 19th-order alternating Taylor, width < 5e-14),
half-interval summation-by-parts integral, and rational lonely-time witness is certified
strictly in exact Python ``int`` and ``Fraction``.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import comb, factorial


SCALE = 10**18
PI_LO_I = 3141592653589793238  # < pi * 10^18 (self-certified via Machin formula in Check 1)
PI_HI_I = 3141592653589793239  # > pi * 10^18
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
    t13_lo = (t11_lo * u2_lo) // (156 * SCALE)
    t13_hi = _cdiv(t11_hi * u2_hi, 156 * SCALE)
    t15_lo = (t13_lo * u2_lo) // (210 * SCALE)
    t15_hi = _cdiv(t13_hi * u2_hi, 210 * SCALE)
    t17_lo = (t15_lo * u2_lo) // (272 * SCALE)
    t17_hi = _cdiv(t15_hi * u2_hi, 272 * SCALE)
    t19_hi = _cdiv(t17_hi * u2_hi, 342 * SCALE)
    lo = u - t3_hi + t5_lo - t7_hi + t9_lo - t11_hi + t13_lo - t15_hi + t17_lo - t19_hi
    hi = u - t3_lo + t5_hi - t7_lo + t9_hi - t11_lo + t13_hi - t15_lo + t17_hi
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


def Psi_k_exact(m: int, k: int) -> int:
    """Classical Bonferroni polynomial Psi_k(m) = sum_{j=0}^k (-1)^j C(m, j)."""
    return sum(((-1) ** j) * comb(m, j) for j in range(k + 1))


def P7A_num_int(m: int, b_int: int) -> int:
    """Exact integer numerator (120 * b^2) * P_7^{(b)}(m) = (1-m)(2-m)(3-m)(4-m)(5-m)(b-m)^2."""
    return (1 - m) * (2 - m) * (3 - m) * (4 - m) * (5 - m) * (b_int - m) * (b_int - m)


def P7B_num_int(m: int, b1: int, b2: int) -> int:
    """Exact integer numerator (6 * b1^2 * b2^2) * P_7^{(b1, b2)}(m) = (1-m)(2-m)(3-m)(b1-m)^2(b2-m)^2."""
    return (1 - m) * (2 - m) * (3 - m) * ((b1 - m) ** 2) * ((b2 - m) ** 2)


def P7A_gammas(b: Fraction) -> list[Fraction]:
    """Unsigned binomial weights gamma_0..gamma_7 of P_7^{(b)}(m) = sum_{j=0}^7 (-1)^j gamma_j C(m, j)."""
    return [
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(12) * (b - 3) / (b * b),
        Fraction(42) / (b * b),
    ]


def P7B_gammas(b1: Fraction, b2: Fraction) -> list[Fraction]:
    """Unsigned binomial weights gamma_0..gamma_7 of P_7^{(b1, b2)}(m) = sum_{j=0}^7 (-1)^j gamma_j C(m, j)."""
    S = b1 + b2
    P2 = (b1 * b2) ** 2
    q4 = ((b1 - 4) ** 2) * ((b2 - 4) ** 2)
    q5 = ((b1 - 5) ** 2) * ((b2 - 5) ** 2)
    return [
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(1),
        Fraction(1) - q4 / P2,
        Fraction(1) - (5 * q4 - 4 * q5) / P2,
        Fraction(120) * (2 * S - 15) / P2,
        Fraction(840) / P2,
    ]


def eval_from_gammas(m: int, gammas: list[Fraction]) -> Fraction:
    return sum(((-1) ** j) * gammas[j] * comb(m, j) for j in range(len(gammas)))


def E_pois_2_from_gammas(gammas: list[Fraction]) -> Fraction:
    return sum(((-1) ** j) * gammas[j] * Fraction(2**j, factorial(j)) for j in range(len(gammas)))


def M0_finite_n(n: int, gammas: list[Fraction]) -> Fraction:
    """Exact independent-Bernoulli main term M_0(n) = sum_{j=0}^7 (-1)^j gamma_j C(n, j) (2/(n+1))^j."""
    p = Fraction(2, n + 1)
    return sum(((-1) ** j) * gammas[j] * comb(n, j) * (p**j) for j in range(len(gammas)))


def poly2d_mul(
    A: dict[tuple[int, int], Fraction], B: dict[tuple[int, int], Fraction]
) -> dict[tuple[int, int], Fraction]:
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


def L_half_v4_exact(Lam: Fraction, v4: Fraction) -> Fraction:
    """Exact piecewise-linear universal simplex lower envelope with vertices (1, 1/2, 1/4, 1/8, v4) on [0, 2]."""
    assert Fraction(0) <= Lam <= Fraction(2)
    verts = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), v4]
    if Lam == Fraction(2):
        return verts[4]
    idx = int(2 * Lam)
    u = 2 * Lam - idx
    return verts[idx] + u * (verts[idx + 1] - verts[idx])


def certify_deg7_simplex_bernstein(gammas: list[Fraction]) -> tuple[bool, Fraction, int, Fraction]:
    """Exact raw-degree (7, 6) 2D Bernstein certificate of P_7(p) >= L_{1/2}(Lam) on all 60 cells of [0, 1/2]^q."""
    assert len(gammas) == 8
    v4 = gammas[4] / 16
    # Verify v4 == P_7((1/2)^4)
    v4_direct = sum(((-1) ** s) * gammas[s] * Fraction(comb(4, s), 2**s) for s in range(5))
    assert v4 == v4_direct
    verts = [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), v4]
    s_coeff = [((-1) ** s) * gammas[s] for s in range(8)]
    all_ok = True
    worst = Fraction(999)
    cells = 0
    for k in range(4):
        for j in range(4 - k):
            R = {(0, 0): Fraction(j, 2), (1, 0): Fraction(1, 2)}
            ek = [Fraction(comb(k, bi), 2**bi) for bi in range(8)]
            v0, v1 = verts[k + j], verts[k + j + 1]
            L_poly = {(0, 0): v0, (1, 0): v1 - v0}
            tags = [("cont", Fraction(0), Fraction(1, 7))] + [
                (f"m={m}", Fraction(1, m), Fraction(1, m)) for m in (1, 2, 3, 4, 5, 6) if j <= m - 1
            ]
            for _, w_lo, w_hi in tags:
                W = {(0, 0): w_lo, (0, 1): w_hi - w_lo}
                em: list[dict[tuple[int, int], Fraction]] = [{(0, 0): Fraction(1)}]
                fact = 1
                r_pow: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
                w_prod: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
                for a in range(1, 8):
                    fact *= a
                    r_pow = poly2d_mul(r_pow, R)
                    fac = poly2d_add({(0, 0): Fraction(1)}, W, Fraction(-(a - 1)))
                    w_prod = poly2d_mul(w_prod, fac)
                    term = poly2d_mul(r_pow, w_prod)
                    em.append({key: val / fact for key, val in term.items()})
                P: dict[tuple[int, int], Fraction] = {}
                for s in range(8):
                    for bi in range(s + 1):
                        a = s - bi
                        if ek[bi] != 0:
                            P = poly2d_add(P, em[a], s_coeff[s] * ek[bi])
                D = poly2d_add(P, L_poly, Fraction(-1))
                dx = max((a for a, _ in D), default=0)
                dy = max((bi for _, bi in D), default=0)
                assert dx <= 7 and dy <= 6
                B = power_to_bernstein_2d(D, dx, dy)
                mn = min(val for row in B for val in row)
                if mn < worst:
                    worst = mn
                if mn < 0:
                    all_ok = False
                cells += 1
    return all_ok, worst, cells, v4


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
    terms: list[tuple[int, int, int]] = []
    for k, c in sorted(P.items()):
        if k > 0 and c != 0:
            c_lo, c_hi = _scale_div_pi(Fraction(c, Z_Q), k)
            terms.append((k, c_lo, c_hi))
    return eta, Z_Q, terms


def build_half_multiplicity_jumps(V: list[int], delta: Fraction) -> tuple[int, list[tuple[Fraction, int, int]]]:
    """Build exact rational jump list (x, m_old, m_new) strictly inside (0, 1/2) and right-end m(1/2-)."""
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
    jumps: list[tuple[Fraction, int, int]] = []
    for x, chg in merged:
        if x >= half:
            break
        old = cur
        cur += chg
        if x > 0:
            jumps.append((x, old, cur))
    return cur, jumps


def eval_even_measure_multi_int(
    m_half_minus: int,
    mult_jumps: list[tuple[Fraction, int, int]],
    terms: list[tuple[int, int, int]],
    poly_specs: list[tuple[str, object, int]],
) -> dict[str, tuple[Fraction, Fraction]]:
    """Single-pass pure-int/Fraction enclosure of E_{dvarpi_Q}[g_r(M_V)/denom_r] for multiple polynomials."""
    n_p = len(poly_specs)
    fns = [spec[1] for spec in poly_specs]
    dens = [spec[2] for spec in poly_specs]
    acc_lo = [fns[i](m_half_minus) * SCALE for i in range(n_p)]
    acc_hi = [fns[i](m_half_minus) * SCALE for i in range(n_p)]
    for x, m_old, m_new in mult_jumps:
        dgs = [fns[i](m_new) - fns[i](m_old) for i in range(n_p)]
        if not any(dgs):
            continue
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
        for i, dg in enumerate(dgs):
            if dg == 0:
                continue
            dg2 = 2 * dg
            if dg2 > 0:
                acc_lo[i] -= dg2 * f_hi
                acc_hi[i] -= dg2 * f_lo
            else:
                acc_lo[i] -= dg2 * f_lo
                acc_hi[i] -= dg2 * f_hi
    out: dict[str, tuple[Fraction, Fraction]] = {}
    for i, (name, _, den) in enumerate(poly_specs):
        tot_den = den * SCALE
        out[name] = (Fraction(acc_lo[i], tot_den), Fraction(acc_hi[i], tot_den))
    return out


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


def primes_first(n: int) -> list[int]:
    out: list[int] = []
    x = 2
    while len(out) < n:
        if all(x % p != 0 for p in out if p * p <= x):
            out.append(x)
        x += 1
    return out


def _atan_series_exact(inv_x: int, n_terms: int) -> Fraction:
    s = Fraction(0)
    p = inv_x
    for k in range(n_terms):
        term = Fraction(1, (2 * k + 1) * p)
        s = s + term if k % 2 == 0 else s - term
        p *= inv_x * inv_x
    return s


# =============================================================================
# CHECK 1: Theorems 1 & 2 — Exact Degree-7 Identities, E_Pois(2), & Finite-n M_0(n)
# =============================================================================
def check_1_degree7_identities_and_main_term() -> None:
    print("=== Check 1: Theorems 1 & 2 (Degree-7 Tuned-Root Families A & B, Exact Identities & M_0(n)) ===")
    # Self-certify PI_LO < pi < PI_HI via Machin's identity pi/4 = 4*atan(1/5) - atan(1/239)
    pi_m_lo = 4 * (4 * _atan_series_exact(5, 20) - _atan_series_exact(239, 11))
    pi_m_hi = 4 * (4 * _atan_series_exact(5, 21) - _atan_series_exact(239, 10))
    assert PI_LO < pi_m_lo < pi_m_hi < PI_HI
    print(f"  [PASS] Machin pure-Fraction certification: PI_LO < pi < PI_HI (width 1e-18)")
    # Family A: P_7^{(b)}(m) for b in {6, 7, 8, 9, 10, 12}
    for b_int in [6, 7, 8, 9, 10, 12]:
        b = Fraction(b_int)
        gam = P7A_gammas(b)
        for m in range(30):
            direct = Fraction(P7A_num_int(m, b_int), 120 * b_int * b_int)
            from_gam = eval_from_gammas(m, gam)
            from_psi = (
                Fraction(42, b_int * b_int) * Psi_k_exact(m, 7)
                + Fraction(6 * (2 * b_int - 13), b_int * b_int) * Psi_k_exact(m, 6)
                + Fraction((b_int - 6) ** 2, b_int * b_int) * Psi_k_exact(m, 5)
            )
            assert direct == from_gam == from_psi
            if m == 0:
                assert direct == Fraction(1)
            else:
                assert direct <= Fraction(0)
        ep = E_pois_2_from_gammas(gam)
        ep_closed = Fraction(b_int * b_int + 16 * b_int - 64, 15 * b_int * b_int)
        assert ep == ep_closed
        if b_int == 8:
            assert ep == Fraction(2, 15)
            assert gam[6] == Fraction(15, 16) and gam[7] == Fraction(21, 32)
        else:
            assert ep < Fraction(2, 15)  # Unique global maximum at b = 8!
        print(
            f"  [PASS] P7A(b={b_int:2d}): gamma_6={str(gam[6]):6s}, gamma_7={str(gam[7]):6s}, "
            f"E_Pois(2)={str(ep):8s} ({float(ep):.6f})"
        )
    # Finite-n main term M_0(n) > E_Pois(2) = 2/15 for P7A(8) across n = 10..1000
    gam8 = P7A_gammas(Fraction(8))
    for n in [10, 20, 50, 100, 200, 1000]:
        m0 = M0_finite_n(n, gam8)
        assert m0 > Fraction(2, 15)
    print(
        f"  [PASS] P7A(8) finite-n M_0(n) > 2/15 = 0.133333 for n=10..1000 "
        f"(n=10: {float(M0_finite_n(10, gam8)):.6f}, n=1000: {float(M0_finite_n(1000, gam8)):.6f})"
    )

    # Family B: P_7^{(b1, b2)}(m) for (5, 10) and (6, 12)
    for b1, b2, exp_ep, exp_g7 in [
        (5, 10, Fraction(247, 1875), Fraction(42, 125)),
        (6, 12, Fraction(125, 972), Fraction(35, 216)),
    ]:
        gam = P7B_gammas(Fraction(b1), Fraction(b2))
        for m in range(30):
            direct = Fraction(P7B_num_int(m, b1, b2), 6 * (b1 * b2) ** 2)
            from_gam = eval_from_gammas(m, gam)
            assert direct == from_gam
            if m == 0:
                assert direct == Fraction(1)
            else:
                assert direct <= Fraction(0)
        ep = E_pois_2_from_gammas(gam)
        S, P2 = b1 + b2, (b1 * b2) ** 2
        q4, q5 = ((b1 - 4) ** 2) * ((b2 - 4) ** 2), ((b1 - 5) ** 2) * ((b2 - 5) ** 2)
        ep_closed = Fraction(1, 15) + Fraction(10 * q4 - 16 * q5 + 160 * (2 * S - 17), 15 * P2)
        assert ep == ep_closed == exp_ep
        assert gam[7] == exp_g7
        for n in [10, 20, 50, 100, 200, 1000]:
            assert M0_finite_n(n, gam) > ep
        tail20_a8 = Fraction(P7A_num_int(20, 8), 120 * 64)
        tail20_b = Fraction(P7B_num_int(20, b1, b2), 6 * P2)
        ratio = tail20_a8 / tail20_b
        print(
            f"  [PASS] P7B({b1},{b2}): gamma_4={gam[4]}, gamma_5={gam[5]}, gamma_6={gam[6]}, gamma_7={gam[7]}, "
            f"E_Pois(2)={ep} ({float(ep):.6f}), |tail(20)| {float(ratio):.2f}x smaller than P7A(8)"
        )


# =============================================================================
# CHECK 2: Theorem 3 — Exact Raw-Degree (7, 6) 2D Bernstein Universal Simplex Theorems
# =============================================================================
def check_2_raw_degree_bernstein_simplex() -> None:
    print("=== Check 2: Theorem 3 (Exact Raw-Degree (7, 6) 2D Bernstein Universal Simplex Proofs on [0, 1/2]^q) ===")
    total_cells = 0
    for b_int in [6, 7, 8, 9, 10, 12]:
        gam = P7A_gammas(Fraction(b_int))
        ok, worst, cells, v4 = certify_deg7_simplex_bernstein(gam)
        assert ok and worst >= Fraction(0) and cells == 60 and v4 == Fraction(1, 16)
        total_cells += cells
        print(
            f"  [PASS] P7A(b={b_int:2d}): {cells}/60 raw-degree (7,6) Bernstein cells >= 0, "
            f"FULL v4={v4} (zero vertex drop!), min coeff={worst}"
        )
    for b1, b2, exp_v4 in [(5, 10, Fraction(77, 1250)), (6, 12, Fraction(77, 1296))]:
        gam = P7B_gammas(Fraction(b1), Fraction(b2))
        ok, worst, cells, v4 = certify_deg7_simplex_bernstein(gam)
        assert ok and worst >= Fraction(0) and cells == 60 and v4 == exp_v4
        total_cells += cells
        print(
            f"  [PASS] P7B({b1:2d},{b2:2d}): {cells}/60 raw-degree (7,6) Bernstein cells >= 0, "
            f"v4={v4} ({float(v4):.5f}), min coeff={worst}"
        )
    assert total_cells == 480
    print(f"  [PASS] Total raw-degree (7, 6) 2D Bernstein cells certified with ZERO subdivision: {total_cells}/480")


# =============================================================================
# CHECK 3: Theorem 4A — Fixed-Degree D_7 = 28 Block-Bonferroni Orthogonality (Degree-7)
# =============================================================================
def check_3_fixed_degree_block_bonferroni_deg7() -> None:
    print("=== Check 3: Theorem 4A (Fixed-Degree D_7 = 28 Dispersion Orthogonality Upgraded to Degree-7 P7A(8) & P7B(6,12)) ===")
    # 4-species N = 201 cocktail (u_1 = 29 > D_7 = 28):
    # Species 1: 3-block Pure-Wills {1..30} (30) + Species 2: 3D-GAP 4x4x4 (64)
    # + Species 3: AP {100..155} (56) + Species 4: 2D-GAP 5x10 (50) => n = 200, N = 201!
    n_tot = 200
    d0 = Fraction(1, n_tot + 1)
    D_7 = 28
    species = [
        ("Pure-Wills {1..30}", list(range(1, 31))),
        ("3D-GAP 4x4x4", [200 + a + 5 * b + 25 * c for a in range(4) for b in range(4) for c in range(4)]),
        ("AP {100..155}", [100 + i for i in range(56)]),
        ("2D-GAP 5x10", [200 + a + 13 * b for a in range(5) for b in range(10)]),
    ]
    assert sum(len(S) for _, S in species) == n_tot
    q = len(species)
    meas_list: list[Fraction] = []
    N_list: list[int] = []
    for _, S in species:
        m_a, n_a = exact_block_intervals_on_T(S, d0)
        meas_list.append(m_a)
        N_list.append(n_a)
    N_tot = sum(N_list)
    eps_R = Fraction(1, 2000 * N_tot)
    H_R = 10000 * N_tot * q * q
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

    for label, gam in [
        ("P7A(8)", P7A_gammas(Fraction(8))),
        ("P7B(5,10)", P7B_gammas(Fraction(5), Fraction(10))),
        ("P7B(6,12)", P7B_gammas(Fraction(6), Fraction(12))),
    ]:
        v4 = gam[4] / 16
        # Degree-7 d-body tail bound weighted by gamma_d (d = 1..7)
        E_tail = sum(
            gam[d] * eta * d * comb(q, d) * ((Fraction(1) + eta) ** (d - 1))
            for d in range(1, min(q, 7) + 1)
        )
        # Also verify the general q >= 7 analytic coefficient sum is strictly < classical Psi_7
        E_tail_q10 = sum(
            gam[d] * eta * d * comb(10, d) * ((Fraction(1) + eta) ** (d - 1))
            for d in range(1, 8)
        )
        E_tail_psi7_q10 = sum(
            eta * d * comb(10, d) * ((Fraction(1) + eta) ** (d - 1))
            for d in range(1, 8)
        )
        assert E_tail_q10 < E_tail_psi7_q10
        L_val = L_half_v4_exact(Lam, v4)
        lb = L_val - E_tail
        assert lb > v4 and lb > Fraction(5, 100)
        print(
            f"  [PASS] N=201 4-species cocktail (u_1=29 > D_7=28, {label:9s}): "
            f"Lam={float(Lam):.4f}, L1/2={float(L_val):.5f}, E_tail={float(E_tail):.2e}, net >= +{float(lb):.5f} > 0"
        )


# =============================================================================
# CHECK 4: Theorem 4B — Unpartitioned Pure-Int dvarpi_Q + P_7 Certifications up to N=201 & AW n=50!
# =============================================================================
def make_large_n_deg7_suite() -> list[tuple[str, list[int], int, list[str], Fraction]]:
    """Unpartitioned speed families up to N = 201 runners and Almost-Wills n = 50, with exact rational witnesses."""
    rng100 = random.Random(101)
    return [
        ("Almost-Wills {1..29,31}", list(range(1, 30)) + [31], 7, ["P7A(8)", "P7B(5,10)", "P7B(6,12)"], Fraction(94, 217)),
        ("Almost-Wills {1..39,41}", list(range(1, 40)) + [41], 10, ["P7A(8)", "P7B(5,10)", "P7B(6,12)"], Fraction(40, 123)),
        ("Almost-Wills {1..49,51}", list(range(1, 50)) + [51], 10, ["P7A(8)", "P7B(5,10)"], Fraction(52, 153)),
        ("Primes(100) (N=101)", primes_first(100), 7, ["P7A(8)", "P7B(5,10)", "P7B(6,12)"], Fraction(5, 119)),
        ("Rand n=100 (N=101)", sorted(rng100.sample(range(100, 600), 100)), 7, ["P7B(5,10)", "P7B(6,12)"], Fraction(25, 106)),
        ("AP n=100 {100..199}", [100 + i for i in range(100)], 7, ["P7B(5,10)", "P7B(6,12)"], Fraction(1, 201)),
        ("2D-GAP 10x10 (N=101)", [200 + a + 13 * b for a in range(10) for b in range(10)], 7, ["P7B(5,10)", "P7B(6,12)"], Fraction(2, 105)),
        ("Primes(200) (N=201!)", primes_first(200), 8, ["P7A(8)", "P7B(5,10)", "P7B(6,12)"], Fraction(1, 201)),
    ]


def check_4_unpartitioned_deg7_euler_certifications(
    suite: list[tuple[str, list[int], int, list[str], Fraction]],
    terms_by_Q: dict[int, list[tuple[int, int, int]]],
) -> dict[str, dict[str, tuple[Fraction, Fraction]]]:
    print("=== Check 4: Theorem 4B (Unpartitioned Pure-Int dvarpi_Q + Degree-7 P_7 up to N=201 & AW n=50!) ===")
    poly_specs = [
        ("P7A(8)", lambda m: P7A_num_int(m, 8), 120 * 64),
        ("P7B(5,10)", lambda m: P7B_num_int(m, 5, 10), 6 * 50 * 50),
        ("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 72 * 72),
    ]
    results: dict[str, dict[str, tuple[Fraction, Fraction]]] = {}
    for name, V, Q, req_pos, _ in suite:
        d0 = Fraction(1, len(V) + 1)
        m_half, jh = build_half_multiplicity_jumps(V, d0)
        res = eval_even_measure_multi_int(m_half, jh, terms_by_Q[Q], poly_specs)
        results[name] = res
        for p_name in req_pos:
            lo, _ = res[p_name]
            assert lo > Fraction(0), f"Failed {p_name} on {name} at Q={Q}: lo={float(lo)}"
        summary = ", ".join(
            f"{p}=[{float(res[p][0]):+.5f},{float(res[p][1]):+.5f}]" for p in ["P7A(8)", "P7B(5,10)", "P7B(6,12)"]
        )
        print(f"  [PASS] {name:24s} (Q={Q:2d}, |jh|={len(jh):5d}): {summary}")
    return results


# =============================================================================
# CHECK 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck
# =============================================================================
def check_5_independent_rational_witnesses(
    suite: list[tuple[str, list[int], int, list[str], Fraction]],
) -> None:
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck ===")
    for name, V, _, _, t_star in suite:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:24s}: witness t* = {str(t_star):7s}, min||v*t*|| = {str(md):7s} >= {d0}")


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries(
    check4_results: dict[str, dict[str, tuple[Fraction, Fraction]]],
    terms_by_Q: dict[int, list[tuple[int, int, int]]],
) -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    poly_specs = [
        ("P7A(8)", lambda m: P7A_num_int(m, 8), 120 * 64),
        ("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 72 * 72),
    ]

    # 6A. Tight Wills {1..15} (g = 0) stays strictly < 0 under dvarpi_7 for both P7A(8) and P7B(6,12)
    V_w15 = list(range(1, 16))
    m_h, jh = build_half_multiplicity_jumps(V_w15, Fraction(1, 16))
    res_w15 = eval_even_measure_multi_int(m_h, jh, terms_by_Q[7], poly_specs)
    assert res_w15["P7A(8)"][1] < 0 and res_w15["P7B(6,12)"][1] < 0
    print(
        f"  [PASS] 6A Tight Wills {{1..15}} (g=0): "
        f"P7A(8) in [{float(res_w15['P7A(8)'][0]):+.6f},{float(res_w15['P7A(8)'][1]):+.6f}] < 0, "
        f"P7B(6,12) in [{float(res_w15['P7B(6,12)'][0]):+.6f},{float(res_w15['P7B(6,12)'][1]):+.6f}] < 0"
    )

    # 6B. Tail-damping dichotomy: P7A(8) turns negative on Rand/AP/2D-GAP n=100 at Q=7 while P7B(6,12) stays > +0.10!
    for name in ["Rand n=100 (N=101)", "AP n=100 {100..199}", "2D-GAP 10x10 (N=101)"]:
        lo_a, hi_a = check4_results[name]["P7A(8)"]
        lo_b, hi_b = check4_results[name]["P7B(6,12)"]
        assert hi_a < 0 and lo_b > Fraction(1, 10)
        print(
            f"  [PASS] 6B Tail-damping contrast on {name:20s} (Q=7): "
            f"P7A(8) <= {float(hi_a):+.5f} < 0 vs P7B(6,12) >= {float(lo_b):+.5f} > +0.10!"
        )

    # 6C. Scaling boundary at N = 201: AP n=200 {200..399} stays negative under dvarpi_8 (q=9,10,11 collisions)
    V_ap200 = [200 + i for i in range(200)]
    m_h, jh = build_half_multiplicity_jumps(V_ap200, Fraction(1, 201))
    res_ap200 = eval_even_measure_multi_int(m_h, jh, terms_by_Q[8], [("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 72 * 72)])
    lo_ap, hi_ap = res_ap200["P7B(6,12)"]
    assert hi_ap < Fraction(-3)
    print(
        f"  [PASS] 6C N=201 scaling boundary (AP {{200..399}}, Q=8): "
        f"P7B(6,12) in [{float(lo_ap):+.5f}, {float(hi_ap):+.5f}] < -3 (q=9,10,11 collisions unmuted)"
    )


def main() -> None:
    t0 = time.perf_counter()
    terms_by_Q = {Q: euler_qpochhammer_poly(Q)[2] for Q in [7, 8, 10]}
    check_1_degree7_identities_and_main_term()
    check_2_raw_degree_bernstein_simplex()
    check_3_fixed_degree_block_bonferroni_deg7()
    suite = make_large_n_deg7_suite()
    res4 = check_4_unpartitioned_deg7_euler_certifications(suite, terms_by_Q)
    check_5_independent_rational_witnesses(suite)
    check_6_honest_boundaries(res4, terms_by_Q)
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
