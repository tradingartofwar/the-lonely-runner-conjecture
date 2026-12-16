"""Exact pure-integer / Fraction verification for Sperner-Euler Top-Half Antichain Measures
dvarpi_{Q, r}^{top}, Exact Degree-7 Parseval-Bonferroni Defect & Inverse Structural Theorems,
V-Adaptive / Tensor-Dilated Divisor Muting, and Full LRC Certifications up to N = 301 Runners.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every Machin pi bound, exact integer cyclotomic divisibility order, Parseval norm Z_{Q,r}^{top},
tensor-dilation norm factorization, exact degree-7 defect identity, pure-integer fixed-point
trigonometric enclosure (scaled by 10^18, 19th-order alternating Taylor, width < 5e-14),
half-interval summation-by-parts integral, and rational lonely-time witness is certified
strictly in exact Python ``int`` and ``Fraction``.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import comb


SCALE = 10**18
PI_LO_I = 3141592653589793238  # < pi * 10^18 (self-certified via Machin formula in Check 1)
PI_HI_I = 3141592653589793239  # > pi * 10^18
PI_LO = Fraction(PI_LO_I, SCALE)
PI_HI = Fraction(PI_HI_I, SCALE)


def _cdiv(a: int, b: int) -> int:
    """Exact ceil(a / b) for positive integer b."""
    return -((-a) // b)


def _atan_series_exact(inv_x: int, n_terms: int) -> Fraction:
    s = Fraction(0)
    p = inv_x
    for k in range(n_terms):
        term = Fraction(1, (2 * k + 1) * p)
        s = s + term if k % 2 == 0 else s - term
        p *= inv_x * inv_x
    return s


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


def _scale_div_pi(num_frac: Fraction, k: int) -> tuple[int, int]:
    """Rigorous pure-int bounds [c_lo, c_hi] for (num_frac / (pi * k)) * SCALE."""
    num = num_frac.numerator * SCALE * SCALE
    d_lo = num_frac.denominator * k * PI_LO_I
    d_hi = num_frac.denominator * k * PI_HI_I
    if num >= 0:
        return num // d_hi, _cdiv(num, d_lo)
    return num // d_lo, _cdiv(num, d_hi)


def euler_poly_from_S(S_mult: list[int]) -> tuple[dict[int, int], int, int, list[tuple[int, int, int]]]:
    """Exact integer polynomial prod_{q in S_mult} (1 - z^q), Parseval norm Z, degree, and antiderivative terms."""
    eta: dict[int, int] = {0: 1}
    for q in S_mult:
        nxt: Counter[int] = Counter(eta)
        for m, c in eta.items():
            nxt[m + q] -= c
        eta = {m: c for m, c in nxt.items() if c != 0}
    Z = sum(c * c for c in eta.values())
    deg = max(eta.keys())
    P: Counter[int] = Counter()
    items = list(eta.items())
    for m1, c1 in items:
        for m2, c2 in items:
            P[m1 - m2] += c1 * c2
    assert P[0] == Z
    terms: list[tuple[int, int, int]] = []
    for k, c in sorted(P.items()):
        if k > 0 and c != 0:
            c_lo, c_hi = _scale_div_pi(Fraction(c, Z), k)
            terms.append((k, c_lo, c_hi))
    return eta, Z, deg, terms


def sperner_euler_S(Q: int, r: int) -> list[int]:
    """Index list S_{Q, r} = [1..r] + [floor(Q/2)+1..Q] for the Sperner-Euler antichain polynomial."""
    assert 0 <= r <= Q // 2
    return list(range(1, r + 1)) + list(range(Q // 2 + 1, Q + 1))


def _poly_trim(p: list[int]) -> list[int]:
    while p and p[-1] == 0:
        p.pop()
    return p


def _poly_divmod_monic_int(a: list[int], b: list[int]) -> tuple[list[int], list[int]]:
    """Exact polynomial division in Z[z] by a monic polynomial b (leading coeff == 1)."""
    assert b and b[-1] == 1
    rem = list(a)
    _poly_trim(rem)
    db = len(b) - 1
    if len(rem) - 1 < db:
        return [], rem
    q = [0] * (len(rem) - db)
    for i in range(len(rem) - 1, db - 1, -1):
        coeff = rem[i]
        if coeff != 0:
            q[i - db] = coeff
            for j in range(db + 1):
                rem[i - db + j] -= coeff * b[j]
    return _poly_trim(q), _poly_trim(rem)


def cyclotomic_polys_up_to(max_d: int) -> dict[int, list[int]]:
    """Exact integer cyclotomic polynomials Phi_d(z) for 1 <= d <= max_d."""
    phis: dict[int, list[int]] = {}
    for d in range(1, max_d + 1):
        p = [0] * (d + 1)
        p[0] = -1
        p[d] = 1
        for k in range(1, d):
            if d % k == 0:
                p, rem = _poly_divmod_monic_int(p, phis[k])
                assert not rem
        phis[d] = p
    return phis


def exact_cyclotomic_order(poly_dict: dict[int, int], phi_d: list[int]) -> int:
    """Exact multiplicity m such that Phi_d(z)^m | poly(z) and Phi_d(z)^{m+1} does not divide poly(z) in Z[z]."""
    deg = max(poly_dict.keys())
    cur = [poly_dict.get(i, 0) for i in range(deg + 1)]
    mult = 0
    while True:
        q, rem = _poly_divmod_monic_int(cur, phi_d)
        if rem:
            return mult
        cur = q
        mult += 1


def P7A_num_int(m: int, b_int: int) -> int:
    return (1 - m) * (2 - m) * (3 - m) * (4 - m) * (5 - m) * ((b_int - m) ** 2)


def P7B_num_int(m: int, b1: int, b2: int) -> int:
    return (1 - m) * (2 - m) * (3 - m) * ((b1 - m) ** 2) * ((b2 - m) ** 2)


def R7A_num_int(m: int, b_int: int) -> int:
    """Exact integer numerator (120 * b^2) * R_7^{(b)}(m) = (120 * b^2) * (1_{m=0} - P_7^{(b)}(m))."""
    if m < 6:
        return 0
    return 720 * ((m - b_int) ** 2) * comb(m, 6) // m


def R7B_num_int(m: int, b1: int, b2: int) -> int:
    """Exact integer numerator (6 * b1^2 * b2^2) * R_7^{(b1, b2)}(m) = (6 * b1^2 * b2^2) * (1_{m=0} - P_7^{(b1, b2)}(m))."""
    if m < 4:
        return 0
    return 24 * ((m - b1) ** 2) * ((m - b2) ** 2) * comb(m, 4) // m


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
    """Single-pass pure-int/Fraction enclosure of E_{mu}[g_r(M_V)/denom_r] for multiple functions."""
    n_p = len(poly_specs)
    fns = [spec[1] for spec in poly_specs]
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


def primes_first(n: int) -> list[int]:
    out: list[int] = []
    x = 2
    while len(out) < n:
        if all(x % p != 0 for p in out if p * p <= x):
            out.append(x)
        x += 1
    return out


def auto_sperner_euler_selector(V: list[int], base_Q: int = 7) -> tuple[str, list[int], list[tuple[int, int]]]:
    """Purely data-driven V-adaptive divisor detector & Sperner-Euler measure selector (zero labels!)."""
    n = len(V)
    cnt: Counter[int] = Counter()
    for v in V:
        d = 1
        while d * d <= v:
            if v % d == 0:
                if d > base_Q:
                    cnt[d] += 1
                q = v // d
                if q != d and q > base_Q:
                    cnt[q] += 1
            d += 1
    # Pick maximal divisors d > base_Q dividing >= 25% of V (Sperner antichain by divisibility)
    heavy = [d for d, c in cnt.items() if 4 * c >= n]
    heavy.sort(key=lambda d: (-cnt[d], d))
    antichain: list[tuple[int, int]] = []
    for d in heavy:
        if any(d % prev == 0 or prev % d == 0 for prev, _ in antichain):
            continue
        antichain.append((d, cnt[d]))
        if len(antichain) >= 3:
            break
    S_base = sperner_euler_S(base_Q, 1)  # [1, 4, 5, 6, 7]
    if antichain and 5 * antichain[0][1] >= 3 * n:
        # Dominant hidden divisor D (>60% of V): tensor-dilated Sperner-Euler [1, 2] + D * S_base!
        D = antichain[0][0]
        return "tensor-dilated", [1, 2] + [D * q for q in S_base], antichain
    if antichain:
        # Multi-divisor selective Sperner-Euler: S_base + detected antichain!
        return "selective", S_base + [d for d, _ in antichain], antichain
    return "base", S_base, []


# =============================================================================
# CHECK 1: Theorem 1 — Sperner-Euler Top-Half Antichain, Vanishing Orders, Parseval Collapse, Tensor Dilation
# =============================================================================
def check_1_sperner_euler_theory() -> None:
    print("=== Check 1: Theorem 1 (Sperner-Euler Top-Half Antichain, Cyclotomic Orders, Parseval Collapse & Tensor Dilation) ===")
    pi_m_lo = 4 * (4 * _atan_series_exact(5, 20) - _atan_series_exact(239, 11))
    pi_m_hi = 4 * (4 * _atan_series_exact(5, 21) - _atan_series_exact(239, 10))
    assert PI_LO < pi_m_lo < pi_m_hi < PI_HI
    print("  [PASS] Machin pure-Fraction certification: PI_LO < pi < PI_HI (width 1e-18)")

    phis = cyclotomic_polys_up_to(20)
    # Exact cyclotomic vanishing orders + Parseval collapse vs full Euler eta_Q
    configs = [
        (8, 1, 34, 12),
        (10, 1, 64, 16),
        (12, 1, 116, 30),
        (14, 2, 208, 32),
        (16, 2, 410, 44),
        (18, 2, 808, 76),
        (20, 3, 1620, 80),
    ]
    for Q, r, exp_Z_full, exp_Z_top in configs:
        _, Z_full, deg_full, _ = euler_poly_from_S(list(range(1, Q + 1)))
        S_top = sperner_euler_S(Q, r)
        alpha, Z_top, deg_top, terms_top = euler_poly_from_S(S_top)
        assert Z_full == exp_Z_full and Z_top == exp_Z_top
        exp_deg = r * (r + 1) // 2 + Q * (Q + 1) // 2 - (Q // 2) * (Q // 2 + 1) // 2
        assert deg_top == exp_deg
        # Exact integer cyclotomic divisibility check for EVERY 1 <= d <= Q!
        for d in range(1, Q + 1):
            mult = exact_cyclotomic_order(alpha, phis[d])
            exp_mult = (r // d) + ((Q // d + 1) // 2)
            assert mult == exp_mult and mult >= 1, f"Q={Q}, r={r}, d={d}: got {mult} != {exp_mult}"
        ratio = Fraction(Z_full, Z_top)
        print(
            f"  [PASS] Q={Q:2d}, r={r}: Z_full={Z_full:4d} -> Z_top={Z_top:2d} ({float(ratio):5.2f}x smaller!), "
            f"deg {deg_full:3d} -> {deg_top:3d}, nt={len(terms_top):3d}, ALL {Q} cyclotomic orders EXACT"
        )

    # Exact Dilation-Invariance & Tensor-Factorization Lemma:
    # ||(1-z)(1-z^2) * alpha_{7,1}(z^D)||_2^2 == 4 * 12 == 48 for EVERY D >= 4!
    _, Z_base7, deg_base7, _ = euler_poly_from_S(sperner_euler_S(7, 1))
    _, Z_low2, deg_low2, _ = euler_poly_from_S([1, 2])
    assert Z_base7 == 12 and Z_low2 == 4 and deg_low2 == 3
    for D in [4, 13, 101, 1009]:
        _, Z_dil, _, _ = euler_poly_from_S([D * q for q in sperner_euler_S(7, 1)])
        _, Z_ten, _, _ = euler_poly_from_S([1, 2] + [D * q for q in sperner_euler_S(7, 1)])
        assert Z_dil == Z_base7 == 12
        assert Z_ten == Z_low2 * Z_base7 == 48
    print("  [PASS] Dilation-Invariance & Tensor Factorization: Z(alpha_{7,1}(z^D))=12, Z((1-z)(1-z^2)alpha_{7,1}(z^D))=48 for D in {4,13,101,1009}")


# =============================================================================
# CHECK 2: Theorem 2 — Exact Degree-7 Defect Identities & Inverse Structural Forcing
# =============================================================================
def check_2_exact_defect_and_inverse_theorem(
    terms_Q7: list[tuple[int, int, int]],
    terms_S12: list[tuple[int, int, int]],
) -> None:
    print("=== Check 2: Theorem 2 (Exact Degree-7 Defect Identities & Parseval-Bonferroni Inverse Forcing) ===")
    # 2A. Verify exact pointwise defect identities for all m = 0..49
    for m in range(50):
        ind = 1 if m == 0 else 0
        # Family A (b=8)
        assert Fraction(ind) == Fraction(P7A_num_int(m, 8), 120 * 64) + Fraction(R7A_num_int(m, 8), 120 * 64)
        # Family B (5, 10) & (6, 12)
        assert Fraction(ind) == Fraction(P7B_num_int(m, 5, 10), 6 * 2500) + Fraction(R7B_num_int(m, 5, 10), 6 * 2500)
        assert Fraction(ind) == Fraction(P7B_num_int(m, 6, 12), 6 * 5184) + Fraction(R7B_num_int(m, 6, 12), 6 * 5184)
    print("  [PASS] Pointwise exact defect identities 1_{m=0} = P_7(m) + R_7(m) certified for m = 0..49 (P7A(8), P7B(5,10), P7B(6,12))")

    # 2B. Exact torus integral verification: mu(M_V = 0) == E_mu[P_7(M_V)] + E_mu[R_7(M_V)] on Hidden-13
    # demonstrating exact defect collapse when V-adaptive tensor-dilation mutes D=13!
    V_h13 = [1, 2] + [13 * i for i in range(1, 20)]
    d0 = Fraction(1, len(V_h13) + 1)
    m_h, jh = build_half_multiplicity_jumps(V_h13, d0)
    specs = [
        ("g_mu", lambda m: 1 if m == 0 else 0, 1),
        ("P7B", lambda m: P7B_num_int(m, 6, 12), 6 * 5184),
        ("R7B", lambda m: R7B_num_int(m, 6, 12), 6 * 5184),
    ]
    res_fix = eval_even_measure_multi_int(m_h, jh, terms_Q7, specs)
    # Verify exact interval consistency: g_mu overlaps P7B + R7B to < 1e-10
    sum_lo = res_fix["P7B"][0] + res_fix["R7B"][0]
    sum_hi = res_fix["P7B"][1] + res_fix["R7B"][1]
    assert res_fix["g_mu"][0] <= sum_hi and sum_lo <= res_fix["g_mu"][1]
    assert sum_hi - sum_lo < Fraction(1, 10**10)
    assert res_fix["R7B"][0] > Fraction(7)  # Huge unmuted D=13 defect!

    _, _, _, terms_dil13 = euler_poly_from_S([1, 2] + [13 * q for q in sperner_euler_S(7, 1)])
    res_dil = eval_even_measure_multi_int(m_h, jh, terms_dil13, specs)
    sum_d_lo = res_dil["P7B"][0] + res_dil["R7B"][0]
    sum_d_hi = res_dil["P7B"][1] + res_dil["R7B"][1]
    assert res_dil["g_mu"][0] <= sum_d_hi and sum_d_lo <= res_dil["g_mu"][1]
    assert res_dil["R7B"][1] < Fraction(1, 10000)  # Defect collapses by > 70,000x!
    assert res_dil["P7B"][0] > Fraction(2, 100)
    print(
        f"  [PASS] Hidden-13 exact defect identity & collapse:\n"
        f"         Fixed Q=7:     g_mu={float(res_fix['g_mu'][0]):.5f} == E[P7B]={float(res_fix['P7B'][0]):+.5f} + R7B={float(res_fix['R7B'][0]):+.5f}\n"
        f"         Dilated D=13:  g_mu={float(res_dil['g_mu'][0]):.5f} == E[P7B]={float(res_dil['P7B'][0]):+.5f} + R7B={float(res_dil['R7B'][1]):+.2e} (>70,000x defect collapse!)"
    )

    # 2C. Exact Inverse Resonance Forcing on Tight Wills {1..15} under S12:
    # Since E[P7A(8)] <= 0, the signed j-body resonance excess sum_{j=1}^7 (-1)^{j-1} gamma_j Delta_j = M_0(15) - E[P7A(8)] > 2/15!
    V_w15 = list(range(1, 16))
    d0_w = Fraction(1, 16)
    m_hw, jhw = build_half_multiplicity_jumps(V_w15, d0_w)
    res_w = eval_even_measure_multi_int(
        m_hw,
        jhw,
        terms_S12,
        [
            ("g_mu", lambda m: 1 if m == 0 else 0, 1),
            ("P7A8", lambda m: P7A_num_int(m, 8), 120 * 64),
            ("R7A8", lambda m: R7A_num_int(m, 8), 120 * 64),
        ],
    )
    assert res_w["g_mu"][0] == Fraction(0) and res_w["g_mu"][1] == Fraction(0)
    assert res_w["P7A8"][1] < 0 and res_w["R7A8"][0] > 0
    gam8 = [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(15, 16), Fraction(21, 32)]
    M0_15 = sum(((-1) ** j) * gam8[j] * comb(15, j) * (Fraction(2, 16) ** j) for j in range(8))
    forced_syz_lo = M0_15 - res_w["P7A8"][1]
    assert forced_syz_lo > M0_15 > Fraction(2, 15)
    print(
        f"  [PASS] Tight Wills {{1..15}} inverse forcing (S12): g_mu=0, E[P7A(8)] <= {float(res_w['P7A8'][1]):+.2e} < 0 "
        f"=> forced resonance sum >= {float(forced_syz_lo):.6f} > M_0(15) = {float(M0_15):.6f} > 2/15"
    )


# =============================================================================
# CHECK 3: Theorem 3 — Unpartitioned Sperner-Euler Certifications up to N = 301 & Almost-Wills n = 80
# =============================================================================
def make_sperner_large_n_suite() -> list[tuple[str, list[int], tuple[int, int], list[str], Fraction]]:
    """8 large-N unpartitioned benchmarks up to N = 301 runners and Almost-Wills n = 80."""
    rng200 = random.Random(201)
    return [
        ("Almost-Wills {1..59,61}", list(range(1, 60)) + [61], (14, 2), ["P7A(8)", "P7B(5,10)", "P7B(6,12)"], Fraction(121, 427)),
        ("Almost-Wills {1..69,71}", list(range(1, 70)) + [71], (16, 2), ["P7A(8)", "P7B(5,10)"], Fraction(70, 213)),
        ("Almost-Wills {1..79,81}", list(range(1, 80)) + [81], (16, 2), ["P7B(5,10)"], Fraction(82, 243)),
        ("AP n=200 {200..399}", [200 + i for i in range(200)], (12, 1), ["P7B(6,12)"], Fraction(1, 401)),
        ("Rand n=200 [200..1200]", sorted(rng200.sample(range(200, 1200), 200)), (12, 1), ["P7B(6,12)"], Fraction(1, 201)),
        ("2D-GAP 14x14 (N=197)", [200 + a + 17 * b for a in range(14) for b in range(14)], (12, 1), ["P7B(6,12)"], Fraction(68, 231)),
        ("3D-GAP 6x6x6 (N=217)", [200 + a + 7 * b + 49 * c for a in range(6) for b in range(6) for c in range(6)], (14, 2), ["P7B(6,12)"], Fraction(3, 220)),
        ("Primes(300) (N=301!)", primes_first(300), (10, 1), ["P7A(8)", "P7B(6,12)"], Fraction(1, 301)),
    ]


def check_3_sperner_euler_large_n(
    suite: list[tuple[str, list[int], tuple[int, int], list[str], Fraction]],
    terms_cache: dict[tuple[int, int], tuple[int, list[tuple[int, int, int]]]],
) -> None:
    print("=== Check 3: Theorem 3 (Unpartitioned Pure-Int Sperner-Euler Certifications up to N=301 & AW n=80!) ===")
    all_specs = {
        "P7A(8)": ("P7A(8)", lambda m: P7A_num_int(m, 8), 120 * 64),
        "P7B(5,10)": ("P7B(5,10)", lambda m: P7B_num_int(m, 5, 10), 6 * 2500),
        "P7B(6,12)": ("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 5184),
    }
    for name, V, (Q, r), req_pos, _ in suite:
        d0 = Fraction(1, len(V) + 1)
        m_half, jh = build_half_multiplicity_jumps(V, d0)
        Z_top, terms = terms_cache[(Q, r)]
        specs = [all_specs[p] for p in req_pos]
        res = eval_even_measure_multi_int(m_half, jh, terms, specs)
        for p_name in req_pos:
            lo, _ = res[p_name]
            assert lo > Fraction(0), f"Failed {p_name} on {name} under S_{Q},{r}: lo={float(lo)}"
        summary = ", ".join(f"{p}=[{float(res[p][0]):+.5f},{float(res[p][1]):+.5f}]" for p in req_pos)
        print(f"  [PASS] {name:24s} (S_{Q},{r} Z={Z_top:2d}, |jh|={len(jh):6d}): {summary}")


# =============================================================================
# CHECK 4: Theorem 4 — V-Adaptive Divisor-Selective & Tensor-Dilated Sperner-Euler Certifications
# =============================================================================
def make_adversarial_divisor_suite() -> list[tuple[str, list[int], Fraction]]:
    """4 adversarial hidden-divisor traps where fixed Q=7 Euler crashes deeply negative."""
    return [
        ("Hidden-13 (n=21)", [1, 2] + [13 * i for i in range(1, 20)], Fraction(1, 22)),
        ("Hidden-101 (n=30)", [1, 2] + [101 * i for i in range(1, 29)], Fraction(1, 31)),
        ("Twin 17 & 29 (n=31)", [1] + [17 * i for i in range(1, 16)] + [29 * i for i in range(1, 16)], Fraction(1, 32)),
        ("Triple 13,17,19 (n=46)", [1] + [13 * i for i in range(1, 16)] + [17 * i for i in range(1, 16)] + [19 * i for i in range(1, 16)], Fraction(1, 47)),
    ]


def check_4_v_adaptive_hidden_divisor_traps(
    traps: list[tuple[str, list[int], Fraction]],
    terms_Q7: list[tuple[int, int, int]],
) -> dict[str, tuple[Fraction, Fraction]]:
    print("=== Check 4: Theorem 4 (Automatic V-Adaptive & Tensor-Dilated Sperner-Euler on Hidden-Divisor Traps) ===")
    spec_612 = [("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 5184)]
    fixed_results: dict[str, tuple[Fraction, Fraction]] = {}
    for name, V, _ in traps:
        d0 = Fraction(1, len(V) + 1)
        m_h, jh = build_half_multiplicity_jumps(V, d0)
        # First certify fixed full Euler Q=7 fails strictly < 0
        res_fix = eval_even_measure_multi_int(m_h, jh, terms_Q7, spec_612)["P7B(6,12)"]
        assert res_fix[1] < Fraction(0), f"Expected fixed Q=7 to fail on {name}, got {res_fix}"
        fixed_results[name] = res_fix

        # Automatic purely data-driven V-adaptive Sperner-Euler selection
        mode, S_ad, detected = auto_sperner_euler_selector(V, base_Q=7)
        _, Z_ad, _, terms_ad = euler_poly_from_S(S_ad)
        res_ad = eval_even_measure_multi_int(m_h, jh, terms_ad, spec_612)["P7B(6,12)"]
        assert res_ad[0] > Fraction(1, 100), f"Adaptive failed on {name}: {res_ad}"
        print(
            f"  [PASS] {name:23s} | fixed Q=7 <= {float(res_fix[1]):+9.4f} | "
            f"{mode:14s} det={detected} (Z={Z_ad:2d}): [{float(res_ad[0]):+.5f},{float(res_ad[1]):+.5f}] > 0"
        )
    return fixed_results


# =============================================================================
# CHECK 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck
# =============================================================================
def check_5_independent_rational_witnesses(
    suite3: list[tuple[str, list[int], tuple[int, int], list[str], Fraction]],
    suite4: list[tuple[str, list[int], Fraction]],
) -> None:
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck (All 12 Families) ===")
    all_items: list[tuple[str, list[int], Fraction]] = [(n, V, w) for n, V, _, _, w in suite3] + suite4
    for name, V, t_star in all_items:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:24s}: witness t* = {str(t_star):7s}, min||v*t*|| = {str(md):7s} >= {d0}")


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries(
    terms_S12: list[tuple[int, int, int]],
    terms_S16: list[tuple[int, int, int]],
    fixed_trap_results: dict[str, tuple[Fraction, Fraction]],
) -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    # 6A. Tight Wills {1..15} (g = 0) stays strictly < 0 under S12
    V_w15 = list(range(1, 16))
    m_h, jh = build_half_multiplicity_jumps(V_w15, Fraction(1, 16))
    res_w = eval_even_measure_multi_int(
        m_h,
        jh,
        terms_S12,
        [("P7A(8)", lambda m: P7A_num_int(m, 8), 120 * 64), ("P7B(6,12)", lambda m: P7B_num_int(m, 6, 12), 6 * 5184)],
    )
    assert res_w["P7A(8)"][1] < 0 and res_w["P7B(6,12)"][1] < 0
    print(
        f"  [PASS] 6A Tight Wills {{1..15}} (g=0, S12): "
        f"P7A(8) <= {float(res_w['P7A(8)'][1]):+.2e} < 0, P7B(6,12) <= {float(res_w['P7B(6,12)'][1]):+.2e} < 0"
    )

    # 6B. Scaling boundary: Almost-Wills {1..89, 91} (n = 90) stays strictly < 0 under S16 (Z=44)
    V_aw90 = list(range(1, 90)) + [91]
    m_h90, jh90 = build_half_multiplicity_jumps(V_aw90, Fraction(1, 91))
    res_90 = eval_even_measure_multi_int(
        m_h90, jh90, terms_S16, [("P7B(5,10)", lambda m: P7B_num_int(m, 5, 10), 6 * 2500)]
    )["P7B(5,10)"]
    assert res_90[1] < Fraction(-3, 10000)
    print(f"  [PASS] 6B Scaling boundary (Almost-Wills {{1..89,91}}, S16): P7B(5,10) in [{float(res_90[0]):+.6f}, {float(res_90[1]):+.6f}] < 0")

    # 6C. Fixed-Q impossibility against arbitrary hidden prime divisors (Hidden-101 under fixed Q=7)
    lo_101, hi_101 = fixed_trap_results["Hidden-101 (n=30)"]
    assert hi_101 < Fraction(-170)
    print(
        f"  [PASS] 6C Fixed-Q barrier (Hidden-101 under fixed dvarpi_7): "
        f"P7B(6,12) in [{float(lo_101):+.4f}, {float(hi_101):+.4f}] < -170 (defeated by D=101 tensor-dilation!)"
    )


def main() -> None:
    t0 = time.perf_counter()
    _, _, _, terms_Q7 = euler_poly_from_S(list(range(1, 8)))
    terms_cache: dict[tuple[int, int], tuple[int, list[tuple[int, int, int]]]] = {}
    for Q, r in [(10, 1), (12, 1), (14, 2), (16, 2)]:
        _, Z_top, _, terms = euler_poly_from_S(sperner_euler_S(Q, r))
        terms_cache[(Q, r)] = (Z_top, terms)

    check_1_sperner_euler_theory()
    check_2_exact_defect_and_inverse_theorem(terms_Q7, terms_cache[(12, 1)][1])
    suite3 = make_sperner_large_n_suite()
    check_3_sperner_euler_large_n(suite3, terms_cache)
    suite4 = make_adversarial_divisor_suite()
    fixed_res = check_4_v_adaptive_hidden_divisor_traps(suite4, terms_Q7)
    check_5_independent_rational_witnesses(suite3, suite4)
    check_6_honest_boundaries(terms_cache[(12, 1)][1], terms_cache[(16, 2)][1], fixed_res)
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
