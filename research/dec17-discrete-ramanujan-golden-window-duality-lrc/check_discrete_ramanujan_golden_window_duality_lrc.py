"""Exact pure-integer / Fraction verification for Discrete Ramanujan-Totient Measures nu_q*,
Golden-Window Excess-Divisibility Duality, Exact Closed-Form All-n Almost-Wills Closure,
and the Discrete-Continuous Hybrid LRC Sieve.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every closed-form collision probability p_q(v), Ramanujan-sum Fourier transform, Balls-into-Bins
identity, all-n Almost-Wills witness (n = 2..1000), zero-defect degree-7 Bonferroni evaluation,
Golden-Window inverse constraint, pure-integer continuous Sperner-Euler cross-certification
(SCALE = 10^18, Machin-certified pi, 19th-order alternating Taylor), and independent rational
lonely-time witness is certified strictly in exact Python ``int`` and ``Fraction``.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import gcd


SCALE = 10**18
PI_LO_I = 3141592653589793238  # < pi * 10^18 (self-certified via Machin formula in Check 1)
PI_HI_I = 3141592653589793239  # > pi * 10^18
PI_LO = Fraction(PI_LO_I, SCALE)
PI_HI = Fraction(PI_HI_I, SCALE)


def _cdiv(a: int, b: int) -> int:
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


def is_prime(k: int) -> bool:
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def p_min_not_div(n: int) -> int:
    """Least prime p not dividing n."""
    p = 2
    while True:
        if is_prime(p) and n % p != 0:
            return p
        p += 1


def euler_phi(q: int) -> int:
    res = q
    m = q
    p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            res -= res // p
        p += 1
    if m > 1:
        res -= res // m
    return res


def primes_first(n: int) -> list[int]:
    out: list[int] = []
    x = 2
    while len(out) < n:
        if all(x % p != 0 for p in out if p * p <= x):
            out.append(x)
        x += 1
    return out


def exact_p_q_v(v: int, q: int, n: int) -> Fraction:
    """Exact closed-form collision probability p_q(v) = nu_q*(||v*t|| < 1/(n+1)) (Theorem 1)."""
    assert q >= n + 1
    if v % q == 0:
        return Fraction(1)
    K_q = (q + n) // (n + 1) - 1  # ceil(q / (n + 1)) - 1
    g = gcd(v, q)
    if g > K_q:
        return Fraction(0)
    M = q // g
    lim = K_q // g
    cnt = sum(1 for k in range(1, lim + 1) if gcd(k, M) == 1)
    return Fraction(2 * cnt, euler_phi(M))


def exact_E_M_nu_q(V: list[int], q: int) -> Fraction:
    """Exact first moment E_{nu_q*}[M_V(.; 1/(n+1))] via Theorem 1's closed form."""
    n = len(V)
    return sum((exact_p_q_v(v, q, n) for v in V), Fraction(0))


def exact_golden_window_bins(V: list[int], q: int) -> tuple[int, int, int, int, Fraction | None]:
    """Exact Golden-Window Balls-into-Bins decomposition for q in [n+1, 2n+1].

    Returns (c_q, n_cop, H_q, Z_0, first_witness) where:
      c_q = |{v in V : q | v}|,
      n_cop = |{v in V : gcd(v, q) = 1}|,
      H_q = phi(q) // 2 (number of unordered +- pairs in (Z/qZ)^* / {+-1}),
      Z_0 = exact number of lonely +- pairs (so nu_q*(M_V=0) = Z_0 / H_q),
      first_witness = exact Fraction a/q if Z_0 > 0 else None.
    """
    n = len(V)
    assert n + 1 <= q <= 2 * n + 1
    c_q = sum(1 for v in V if v % q == 0)
    H_q = euler_phi(q) // 2
    if c_q > 0:
        return c_q, sum(1 for v in V if gcd(v, q) == 1), H_q, 0, None
    if q == n + 1:
        # K_q = 0: every primitive a/q is lonely!
        return 0, sum(1 for v in V if gcd(v, q) == 1), H_q, H_q, Fraction(1, q)
    buckets: Counter[int] = Counter()
    n_cop = 0
    for v in V:
        if gcd(v, q) == 1:
            n_cop += 1
            r = v % q
            b = r if 2 * r <= q else q - r
            buckets[b] += 1
    surplus = sum(cnt - 1 for cnt in buckets.values() if cnt >= 2)
    Z_0 = (H_q - n_cop) + surplus
    assert Z_0 == H_q - len(buckets)
    witness: Fraction | None = None
    if Z_0 > 0:
        # Find missing coprime bucket b in [1, q//2]; then a = b^{-1} mod q gives M_V(a/q) = 0!
        for b in range(1, q // 2 + 1):
            if gcd(b, q) == 1 and b not in buckets:
                a = pow(b, -1, q)
                witness = Fraction(min(a, q - a), q)
                break
    return 0, n_cop, H_q, Z_0, witness


def P7A8_exact(m: int) -> Fraction:
    return Fraction((1 - m) * (2 - m) * (3 - m) * (4 - m) * (5 - m) * ((8 - m) ** 2), 120 * 64)


def P7B612_num_int(m: int) -> int:
    return (1 - m) * (2 - m) * (3 - m) * ((6 - m) ** 2) * ((12 - m) ** 2)


def eval_nu_q_exact_bonferroni(V: list[int], q: int) -> tuple[int, int, int, Fraction, Fraction, Fraction | None]:
    """Exact brute-force enumeration on nu_q*: returns (lonely_cnt, phi_q, max_m, E[M], E[P7A(8)], witness)."""
    n = len(V)
    n1 = n + 1
    tot = 0
    zeros = 0
    max_m = 0
    sum_m = 0
    sum_p7 = Fraction(0)
    witness: Fraction | None = None
    for a in range(1, q):
        if gcd(a, q) != 1:
            continue
        tot += 1
        m = 0
        for v in V:
            r = (v * a) % q
            if 2 * r > q:
                r = q - r
            if r * n1 < q:
                m += 1
        if m == 0:
            zeros += 1
            if witness is None:
                witness = Fraction(a, q)
        sum_m += m
        if m > max_m:
            max_m = m
        sum_p7 += P7A8_exact(m)
    return zeros, tot, max_m, Fraction(sum_m, tot), sum_p7 / tot, witness


# --- Pure-int Sperner-Euler helper for Stage 2B dual continuous cross-verification ---
def _scale_div_pi(num_frac: Fraction, k: int) -> tuple[int, int]:
    num = num_frac.numerator * SCALE * SCALE
    d_lo = num_frac.denominator * k * PI_LO_I
    d_hi = num_frac.denominator * k * PI_HI_I
    if num >= 0:
        return num // d_hi, _cdiv(num, d_lo)
    return num // d_lo, _cdiv(num, d_hi)


def sperner_euler_terms(Q: int, r: int) -> tuple[int, list[tuple[int, int, int]]]:
    S_mult = list(range(1, r + 1)) + list(range(Q // 2 + 1, Q + 1))
    eta: dict[int, int] = {0: 1}
    for q in S_mult:
        nxt: Counter[int] = Counter(eta)
        for m, c in eta.items():
            nxt[m + q] -= c
        eta = {m: c for m, c in nxt.items() if c != 0}
    Z = sum(c * c for c in eta.values())
    P: Counter[int] = Counter()
    items = list(eta.items())
    for m1, c1 in items:
        for m2, c2 in items:
            P[m1 - m2] += c1 * c2
    terms = [(k, *_scale_div_pi(Fraction(c, Z), k)) for k, c in sorted(P.items()) if k > 0 and c != 0]
    return Z, terms


def eval_continuous_sperner_p7b612(V: list[int], terms: list[tuple[int, int, int]]) -> tuple[Fraction, Fraction]:
    """Rigorous pure-int/Fraction enclosure of E_{dvarpi}[P7B(6,12)(M_V(.; 1/(n+1)))]."""
    delta = Fraction(1, len(V) + 1)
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
    jumps: list[tuple[Fraction, int]] = []
    for x, chg in merged:
        if x >= half:
            break
        old = cur
        cur += chg
        dg = P7B612_num_int(cur) - P7B612_num_int(old)
        if dg != 0 and x > 0:
            jumps.append((x, dg))
    acc_lo = P7B612_num_int(cur) * SCALE
    acc_hi = acc_lo
    for x, dg in jumps:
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
    den = 6 * 5184 * SCALE
    return Fraction(acc_lo, den), Fraction(acc_hi, den)


# =============================================================================
# CHECK 1: Theorem 1 — Exact Collision Law, g-Divisor Annihilation & Balls-into-Bins
# =============================================================================
def check_1_exact_collision_law_and_bins() -> None:
    print("=== Check 1: Theorem 1 (Exact Closed-Form p_q(v), g-Divisor Annihilation & Balls-into-Bins Identity) ===")
    pi_m_lo = 4 * (4 * _atan_series_exact(5, 20) - _atan_series_exact(239, 11))
    pi_m_hi = 4 * (4 * _atan_series_exact(5, 21) - _atan_series_exact(239, 10))
    assert PI_LO < pi_m_lo < pi_m_hi < PI_HI
    print("  [PASS] Machin pure-Fraction certification: PI_LO < pi < PI_HI (width 1e-18)")

    # Cross-check closed-form exact_p_q_v and exact_E_M_nu_q against brute-force enumeration across q in [n+1, 4n]
    rng = random.Random(2026)
    V = sorted(rng.sample(range(1, 250), 16))
    for q in [17, 18, 24, 30, 32, 33, 34, 48, 51, 65]:
        z, tot, _, em_bf, _, _ = eval_nu_q_exact_bonferroni(V, q)
        em_cf = exact_E_M_nu_q(V, q)
        assert em_bf == em_cf, f"Mismatch at q={q}: {em_bf} != {em_cf}"
        if q <= 33:
            c_q, n_cop, H_q, Z_0, w = exact_golden_window_bins(V, q)
            assert 2 * Z_0 == z and 2 * H_q == tot
            if c_q == 0 and q > 17:
                assert em_cf == Fraction(2 * n_cop, tot)
            if w is not None:
                assert min_dist_exact(V, w) >= Fraction(1, 17)
    print("  [PASS] Closed-form p_q(v) & Golden-Window Balls-into-Bins match exact enumeration across q = 17..65")


# =============================================================================
# CHECK 2: Theorem 2 — Tight Sets (g=0), Sharp GW Obstruction, & All-n Almost-Wills Closure
# =============================================================================
def check_2_tight_sets_and_all_n_almost_wills() -> None:
    print("=== Check 2: Theorem 2 (Tight Sets g=0, Sharp GW Obstruction & Closed-Form All-n Almost-Wills Proof) ===")
    # 2A. Tight sets (g = 0, impossible for every continuous Lebesgue sieve!) certified with E[M] = 0 on nu_{n+1}^*
    tight_suite = [
        ("Wills n=4", [1, 2, 3, 4]),
        ("Tight {1,3,4,7}", [1, 3, 4, 7]),
        ("Wills n=5", [1, 2, 3, 4, 5]),
        ("Tight {1,2,3,5,7}", [1, 2, 3, 5, 7]),
        ("Tight {1,2,4,5,7}", [1, 2, 4, 5, 7]),
        ("Wills n=15", list(range(1, 16))),
        ("Wills n=200", list(range(1, 201))),
        ("Wills n=1000 (N=1001!)", list(range(1, 1001))),
    ]
    for name, V in tight_suite:
        n = len(V)
        em = exact_E_M_nu_q(V, n + 1)
        assert em == Fraction(0)
        assert min_dist_exact(V, Fraction(1, n + 1)) >= Fraction(1, n + 1)
    print(f"  [PASS] 2A Tight zero-measure sets (8/8 up to Wills n=1000, g=0!): E_{{nu_{{n+1}}^*}}[M_V] == 0 (lonely mass +1)")

    # 2B. Sharp Golden-Window Obstruction: Almost-Wills {1..n-1, n+1} defeats EVERY q in [n+1, 2n+1] for ALL n = 2..80!
    for n in range(2, 81):
        V_aw = list(range(1, n)) + [n + 1]
        for q in range(n + 1, 2 * n + 2):
            _, _, _, Z_0, _ = exact_golden_window_bins(V_aw, q)
            assert Z_0 == 0, f"Unexpected GW win for AW n={n} at q={q}"
    print("  [PASS] 2B Sharp Obstruction: Almost-Wills {1..n-1, n+1} has Z_0(q) == 0 for ALL q in [n+1, 2n+1], ALL n = 2..80!")

    # 2C. Exact Degree-1 Markov for ALL odd n = 3..201 on nu_{2(n+1)}^*: E[M_V] == 1 - 1/phi(n+1) < 1!
    for n in range(3, 202, 2):
        V_aw = list(range(1, n)) + [n + 1]
        em = exact_E_M_nu_q(V_aw, 2 * (n + 1))
        assert em == Fraction(1) - Fraction(1, euler_phi(n + 1)) < Fraction(1)
    print("  [PASS] 2C Odd-n Almost-Wills Degree-1 Markov: E_{nu_{2(n+1)}^*}[M_V] == 1 - 1/phi(n+1) < 1 for ALL odd n = 3..201!")

    # 2D. Closed-form All-n Almost-Wills atom t* = (k*(n+1) - 1) / (p_min(n)*(n+1)) (k*n = 1 mod p) for ALL n = 2..1000!
    for n in range(2, 1001):
        p = p_min_not_div(n)
        k = pow(n, -1, p)
        a = k * (n + 1) - 1
        q = p * (n + 1)
        assert gcd(a, q) == 1
        assert min(((n + 1) * a) % q, q - ((n + 1) * a) % q) * (n + 1) >= q
        for v in range(1, n):
            r = (v * a) % q
            assert min(r, q - r) * (n + 1) >= q
    print("  [PASS] 2D Closed-form All-n Almost-Wills atom t* = (k*(n+1)-1)/(p_min(n)*(n+1)) verified for ALL n = 2..1000 (999/999)!")

    # 2E. Zero-defect exact degree-7 Bonferroni on nu_{p_min(n)*(n+1)}^* for representative n with p_min in {2, 3, 5, 7}
    for n in [6, 10, 12, 30, 50, 60]:
        V_aw = list(range(1, n)) + [n + 1]
        p = p_min_not_div(n)
        q = p * (n + 1)
        z, tot, max_m, em, ep7, w = eval_nu_q_exact_bonferroni(V_aw, q)
        assert max_m <= p - 1 and ep7 > Fraction(0) and w is not None
        if p <= 5:
            assert ep7 == Fraction(z, tot)  # ZERO DEFECT (R_7 == 0 identically!)
        print(
            f"  [PASS] 2E AW n={n:2d} (p_min={p}, q={q:3d}): max_m={max_m} <= {p-1}, "
            f"nu_q*(M=0)={z}/{tot}, E[P7A(8)]={float(ep7):+.6f}{' (EXACT ZERO DEFECT!)' if p <= 5 else ''}"
        )


# =============================================================================
# CHECK 3: Theorem 3 — Excess-Divisibility Duality & Golden-Window Inverse Forcing
# =============================================================================
def check_3_excess_divisibility_duality_and_inverse() -> None:
    print("=== Check 3: Theorem 3 (Excess-Divisibility Degree-1 Duality & Golden-Window Inverse Constraints) ===")
    # Excess-divisible sets WITH forced multiple of (n+1) so q=n+1 fails, caught by composite q = d*p at degree 1!
    excess_cases = [
        ("55% even + (n+1) (n=40)", [41] + [2 * i for i in range(1, 23)] + [2 * i + 1 for i in range(1, 18)], 2, 76),
        ("40% div-3 + (n+1) (n=40)", [41] + [3 * i for i in range(1, 17)] + [i for i in range(1, 40) if i % 3 != 0][:23], 3, 78),
        ("Twin 17&29 + (n+1) (n=32)", [1, 33] + [17 * i for i in range(1, 16)] + [29 * i for i in range(1, 16)], 3, 63),
    ]
    for name, V, d_fac, q_exp in excess_cases:
        n = len(V)
        assert exact_E_M_nu_q(V, n + 1) >= Fraction(1)  # confirm q=n+1 fails!
        em = exact_E_M_nu_q(V, q_exp)
        c_q, n_cop, H_q, Z_0, w = exact_golden_window_bins(V, q_exp)
        assert c_q == 0 and em == Fraction(n_cop, H_q) < Fraction(1) and Z_0 >= H_q - n_cop >= 1 and w is not None
        assert min_dist_exact(V, w) >= Fraction(1, n + 1)
        print(
            f"  [PASS] 3A {name:28s}: q=n+1 FAILS -> composite q={q_exp} (d={d_fac}): "
            f"|V_cop|={n_cop} < phi(q)/2={H_q} => E[M]={em} ({float(em):.4f}) < 1, witness {w}"
        )

    # 3B. Verify Golden-Window Inverse Constraints on a genuine GW defeater (Almost-Wills n=30):
    V_def = list(range(1, 30)) + [31]
    n = 30
    assert any(v % (n + 1) == 0 for v in V_def)  # (I1)
    clean_checked = 0
    for q in range(n + 2, 2 * n + 2):
        c_q, n_cop, H_q, Z_0, _ = exact_golden_window_bins(V_def, q)
        if c_q == 0:
            clean_checked += 1
            assert Z_0 == 0
            assert n_cop >= H_q  # (I2) quasi-uniformity: no excess divisibility!
            # (I3) when q = 2n+1 = 61 (prime), zero +- collisions mod 61!
            if q == 2 * n + 1:
                assert n_cop == H_q == 30
    print(f"  [PASS] 3B Inverse constraints (I1)-(I3) verified across ALL {clean_checked} clean GW moduli on AW n=30 (zero +- collisions mod 61!)")


# =============================================================================
# CHECK 4: Theorem 4 — Blind 2-Stage Discrete-Continuous Dual Certifier (16 Diverse Families!)
# =============================================================================
def build_16_family_master_suite() -> list[tuple[str, list[int]]]:
    rng100 = random.Random(101)
    rng200 = random.Random(201)
    return [
        # Tight zero-measure sets (g = 0)
        ("Tight Wills n=15 (g=0)", list(range(1, 16))),
        ("Tight {1,2,4,5,7} (g=0)", [1, 2, 4, 5, 7]),
        ("Tight Wills n=500 (g=0!)", list(range(1, 501))),
        # Adversarial hidden-divisor traps WITH forced (n+1) in V!
        ("Hidden-13 + (n+1) (n=22)", [1, 23] + [13 * i for i in range(1, 21)]),
        ("Hidden-101 + (n+1) (n=31)", [1, 32] + [101 * i for i in range(1, 30)]),
        ("Hidden-1009 + (n+1) (n=50!)", [1, 51] + [1009 * i for i in range(1, 49)]),
        ("Triple 13,17,19 + (n+1)", [1, 48] + [13 * i for i in range(1, 16)] + [17 * i for i in range(1, 16)] + [19 * i for i in range(1, 16)]),
        # Large-N dense, random, multi-D GAP, and prime families (up to N = 301!)
        ("Rand n=100 [100..600]", sorted(rng100.sample(range(100, 600), 100))),
        ("AP n=200 {200..399}", [200 + i for i in range(200)]),
        ("Rand n=200 [200..1200]", sorted(rng200.sample(range(200, 1200), 200))),
        ("2D-GAP 14x14 (N=197)", [200 + a + 17 * b for a in range(14) for b in range(14)]),
        ("3D-GAP 6x6x6 (N=217)", [200 + a + 7 * b + 49 * c for a in range(6) for b in range(6) for c in range(6)]),
        ("Primes(300) (N=301!)", primes_first(300)),
        # True Golden-Window Defeaters (ALL q in [n+1, 2n+1] have Z_0(q) == 0!)
        ("AW n=30 (GW Defeater!)", list(range(1, 30)) + [31]),
        ("AW n=50 (GW Defeater!)", list(range(1, 50)) + [51]),
        ("AW n=60 (GW Defeater!)", list(range(1, 60)) + [61]),
    ]


def blind_dual_certify(V: list[int]) -> tuple[str, Fraction]:
    """Blind 2-stage discrete-continuous dual certifier (zero hardcoded labels!)."""
    n = len(V)
    # Stage 1A: Exact Degree-1 Markov on Golden Window [n+1, 2n+1] (E_{nu_q*}[M_V] < 1)
    for q in range(n + 1, 2 * n + 2):
        c_q, n_cop, H_q, Z_0, w = exact_golden_window_bins(V, q)
        if c_q == 0 and (q == n + 1 or n_cop < H_q):
            assert w is not None
            tag = f"Stage1A-Markov(q={q}, E[M]={'0' if q==n+1 else f'{n_cop}/{H_q}'})"
            return tag, w
    # Stage 1B: Exact Golden-Window Balls-into-Bins (Z_0(q) > 0 via mod-q collisions)
    for q in range(n + 2, 2 * n + 2):
        _, _, H_q, Z_0, w = exact_golden_window_bins(V, q)
        if Z_0 > 0 and w is not None:
            return f"Stage1B-GW-Bins(q={q}, Z0={Z_0}/{H_q})", w
    # Stage 2A: Higher-Window Discrete Ramanujan nu_{p*(n+1)}^* with exact degree-7 Bonferroni P7A(8) > 0!
    for p in [2, 3, 5, 7, 11, 13]:
        q = p * (n + 1)
        z, tot, _, _, ep7, w = eval_nu_q_exact_bonferroni(V, q)
        if ep7 > Fraction(0) and w is not None:
            return f"Stage2A-HigherNu(q={q}, E[P7A8]={float(ep7):+.5f})", w
    raise AssertionError("Dual certifier did not certify V!")


def check_4_and_5_blind_dual_certifier_and_witnesses(
    suite: list[tuple[str, list[int]]],
) -> None:
    print("=== Check 4 & 5: Theorem 4 (Blind 2-Stage Dual Certifier + Stage-2B Continuous Cross-Check + Witnesses) ===")
    Z14, terms_S14 = sperner_euler_terms(14, 2)
    assert Z14 == 32
    for name, V in suite:
        stage, witness = blind_dual_certify(V)
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, witness)
        assert md >= d0, f"Witness {witness} failed on {name}: {md} < {d0}"
        extra = ""
        # Dual Stage-2B continuous Sperner-Euler cross-certification on GW Defeaters (AW n=30, 50, 60)!
        if stage.startswith("Stage2A"):
            lo, hi = eval_continuous_sperner_p7b612(V, terms_S14)
            assert lo > Fraction(0), f"Continuous Sperner-Euler failed on {name}: {lo}"
            extra = f" | Stage2B-S14,2(Z=32): [{float(lo):+.5f},{float(hi):+.5f}] > 0"
        print(f"  [PASS] {name:28s} -> {stage:38s} | w={str(witness):7s} (min={md}){extra}")


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries() -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    # 6A. Golden Window [n+1, 2n+1] alone fails on ALL Almost-Wills {1..n-1, n+1} (confirmed at n=100)
    V_aw100 = list(range(1, 100)) + [101]
    assert all(exact_golden_window_bins(V_aw100, q)[3] == 0 for q in range(101, 202))
    print("  [PASS] 6A Golden-Window boundary: Almost-Wills n=100 has Z_0(q) == 0 for ALL q in [101, 201] (101/101 moduli)")

    # 6B. Continuous Lebesgue/Sperner-Euler alone CANNOT certify Tight Wills {1..15} (g = 0), whereas nu_{16}^* gives +1!
    _, terms_S12 = sperner_euler_terms(12, 1)
    V_w15 = list(range(1, 16))
    lo, hi = eval_continuous_sperner_p7b612(V_w15, terms_S12)
    assert hi < Fraction(0) and exact_E_M_nu_q(V_w15, 16) == Fraction(0)
    print(f"  [PASS] 6B Continuous barrier on Tight Wills {{1..15}}: S_12,1 P7B <= {float(hi):+.2e} < 0 vs discrete nu_16^* E[M]=0 (+1!)")

    # 6C. Multi-window scaling note: on Almost-Wills n=30 (p_min=7), q=2(n+1), 3(n+1), 5(n+1) ALL fail before p=7 wins!
    V_aw30 = list(range(1, 30)) + [31]
    for m in [1, 2, 3, 4, 5, 6]:
        z, _, _, _, _, _ = eval_nu_q_exact_bonferroni(V_aw30, m * 31)
        assert z == 0
    z7, tot7, _, _, ep7, w7 = eval_nu_q_exact_bonferroni(V_aw30, 7 * 31)
    assert z7 == 2 and ep7 > 0 and w7 is not None
    print(f"  [PASS] 6C Primorial scaling boundary on AW n=30 (30=2*3*5): m=1..6 ALL have Z_0(31m)=0; first win at p_min(30)=7 (E[P7A8]={float(ep7):+.5f})")


def main() -> None:
    t0 = time.perf_counter()
    check_1_exact_collision_law_and_bins()
    check_2_tight_sets_and_all_n_almost_wills()
    check_3_excess_divisibility_duality_and_inverse()
    suite = build_16_family_master_suite()
    check_4_and_5_blind_dual_certifier_and_witnesses(suite)
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
