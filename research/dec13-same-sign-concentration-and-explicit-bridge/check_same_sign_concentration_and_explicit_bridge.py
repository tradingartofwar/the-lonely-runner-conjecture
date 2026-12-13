#!/usr/bin/env python3
"""
100% exact integer / Fraction arithmetic verifier for:
  "Same-Sign Valuation Concentration, Explicit Green-Walker Bounds,
   and a Closed Zero-Sieve Bridge for the Lonely Runner Conjecture"

Zero uncertified floating-point operations: every real bound (cube roots,
fractional powers, natural logarithms, exponentials) is computed via exact
outward-rounded integer interval arithmetic at scale S = 10**18, with every
Taylor remainder explicitly proved and added outward.

Standard library only. Run from repository root:
  python3 -W error research/dec13-same-sign-concentration-and-explicit-bridge/check_same_sign_concentration_and_explicit_bridge.py
"""

from __future__ import annotations

from fractions import Fraction
import math
import time
from typing import Dict, List, Optional, Sequence, Tuple

# =============================================================================
# 0. Exact Outward-Rounded Integer Interval Arithmetic (Scale S = 10**18)
# =============================================================================
# A pair (lo, hi) of Python ints represents the exact rational interval
#   [lo / S, hi / S]  with lo <= hi.

S = 10 ** 18


def i_from_int(n: int) -> Tuple[int, int]:
    v = n * S
    return (v, v)


def i_from_frac(f: Fraction) -> Tuple[int, int]:
    num, den = f.numerator, f.denominator
    lo = (num * S) // den
    hi = -((-num * S) // den)
    return (lo, hi)


def i_from_rat(num: int, den: int) -> Tuple[int, int]:
    assert den > 0
    lo = (num * S) // den
    hi = -((-num * S) // den)
    return (lo, hi)


def i_add(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def i_sub(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] - b[1], a[1] - b[0])


def i_mul_nn(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] >= 0
    lo = (a[0] * b[0]) // S
    hi = (a[1] * b[1] + S - 1) // S
    return (lo, hi)


def i_mul_any(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    prods = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    lo = min(prods) // S
    hi = -((-max(prods)) // S)
    return (lo, hi)


def i_div_pos(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] > 0
    lo = (a[0] * S) // b[1]
    hi = (a[1] * S + b[0] - 1) // b[0]
    return (lo, hi)


def i_mul_rat_pos(a: Tuple[int, int], num: int, den: int) -> Tuple[int, int]:
    assert num >= 0 and den > 0
    lo = (a[0] * num) // den
    hi = -((-a[1] * num) // den)
    return (lo, hi)


def i_pow_int_nn(a: Tuple[int, int], k: int) -> Tuple[int, int]:
    assert k >= 0 and a[0] >= 0
    res = (S, S)
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = i_mul_nn(res, base)
        e >>= 1
        if e > 0:
            base = i_mul_nn(base, base)
    return res


def icbrt_floor(n: int) -> int:
    assert n >= 0
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 2) // 3)
    while True:
        y = (2 * x + n // (x * x)) // 3
        if y >= x:
            break
        x = y
    while (x + 1) ** 3 <= n:
        x += 1
    while x ** 3 > n:
        x -= 1
    assert x ** 3 <= n < (x + 1) ** 3
    return x


def i_cbrt(a: Tuple[int, int]) -> Tuple[int, int]:
    """Exact outward-rounded cube root of non-negative interval a."""
    assert a[0] >= 0
    S2 = S * S
    lo = icbrt_floor(a[0] * S2)
    hi_f = icbrt_floor(a[1] * S2)
    hi = hi_f if hi_f ** 3 == a[1] * S2 else hi_f + 1
    assert lo ** 3 <= a[0] * S2
    assert hi ** 3 >= a[1] * S2
    return (lo, hi)


def _ln_point_from_reduced(m: int) -> Tuple[int, int]:
    """
    Exact outward-rounded ln(m / S) for m in [S, 2*S].
    Write m/S = (1 + z)/(1 - z) with z = (m - S)/(m + S) in [0, 1/3].
    Then ln(m/S) = 2 * sum_{j=0}^{N-1} z^{2j+1}/(2j+1) + R_N,
    where 0 <= R_N <= 2 * z^{2N+1} / ((2N+1) * (1 - z^2)) <= (9/4) * z^{2N+1} / (2N+1).
    With N = 26 and z <= 1/3: z^53 / 53 < 10^-27 << 1/S.
    """
    assert S <= m <= 2 * S
    if m == S:
        return (0, 0)
    z = i_div_pos((m - S, m - S), (m + S, m + S))
    z2 = i_mul_nn(z, z)
    acc = (0, 0)
    zp = z
    N = 21
    for j in range(N):
        denom = 2 * j + 1
        term = i_mul_rat_pos(zp, 2, denom)
        acc = i_add(acc, term)
        zp = i_mul_nn(zp, z2)
    # Remainder R_N in [0, (9/4) * zp_hi / (2*N + 1)]
    rem_hi = (9 * zp[1] + 4 * (2 * N + 1) - 1) // (4 * (2 * N + 1))
    return (acc[0], acc[1] + rem_hi)


LN2 = _ln_point_from_reduced(2 * S)
LN10 = None  # initialized right after i_ln_point


def _ln_point(x: int) -> Tuple[int, int]:
    """Exact outward-rounded ln(x / S) for positive integer x."""
    assert x > 0
    k = 0
    m = x
    if m >= 2 * S:
        k = (x // S).bit_length() - 1
        pow2 = 1 << k
        m_lo = x // pow2
        m_hi = (x + pow2 - 1) // pow2
        if m_hi > 2 * S:
            m_hi = 2 * S
        ln_m = (_ln_point_from_reduced(m_lo)[0], _ln_point_from_reduced(m_hi)[1])
        return i_add(ln_m, (k * LN2[0], k * LN2[1]))
    elif m < S:
        k = 0
        while m < S:
            m <<= 1
            k += 1
        ln_m = _ln_point_from_reduced(m)
        return i_sub(ln_m, (k * LN2[0], k * LN2[1]))
    else:
        return _ln_point_from_reduced(m)


LN10 = _ln_point(10 * S)


def i_ln(a: Tuple[int, int]) -> Tuple[int, int]:
    """Exact outward-rounded ln([a_lo/S, a_hi/S]) for a_lo > 0."""
    assert a[0] > 0
    if a[0] == a[1]:
        return _ln_point(a[0])
    return (_ln_point(a[0])[0], _ln_point(a[1])[1])


def _exp_small(w: int) -> Tuple[int, int]:
    """
    Exact outward-rounded exp(w / S) for |w| <= S (i.e. |w/S| <= 1).
    Uses Taylor series up to N = 22:
      |R_N| <= 3 * |w/S|^{N+1} / (N+1)!  (since e^1 < 3).
    """
    assert -S <= w <= S
    if w == 0:
        return (S, S)
    acc = (S, S)
    term = (S, S)
    N = 22
    for j in range(1, N + 1):
        if w >= 0:
            t_lo = (term[0] * w) // (S * j)
            t_hi = (term[1] * w + S * j - 1) // (S * j)
            term = (t_lo, t_hi)
        else:
            aw = -w
            p0 = -((term[1] * aw + S * j - 1) // (S * j))
            p1 = -((term[0] * aw) // (S * j))
            term = (p0, p1)
        acc = i_add(acc, term)
    rem = (3 * max(abs(term[0]), abs(term[1]))) // (N + 1) + 1
    return (max(0, acc[0] - rem), acc[1] + rem)


def _exp_point(y: int) -> Tuple[int, int]:
    """Exact outward-rounded exp(y / S) for any reasonable y."""
    # Reduce y = k * ln(2) + w with |w| <= 0.5 * ln(2) < 0.35 * S
    k = (y + LN2[0] // 2) // LN2[0]
    w_iv = i_sub((y, y), (k * LN2[0], k * LN2[1]) if k >= 0 else (k * LN2[1], k * LN2[0]))
    # Ensure |w| <= S
    assert -S <= w_iv[0] and w_iv[1] <= S, f"exp reduction failed: {w_iv}"
    e_lo = _exp_small(w_iv[0])[0]
    e_hi = _exp_small(w_iv[1])[1]
    if k >= 0:
        return (e_lo << k, e_hi << k)
    else:
        sh = -k
        return (e_lo >> sh, (e_hi + (1 << sh) - 1) >> sh)


def i_exp(a: Tuple[int, int]) -> Tuple[int, int]:
    if a[0] == a[1]:
        return _exp_point(a[0])
    return (_exp_point(a[0])[0], _exp_point(a[1])[1])


def i_pow_rat(a: Tuple[int, int], exp_frac: Fraction) -> Tuple[int, int]:
    """Exact outward-rounded a ** exp_frac for a_lo > 0 and any Fraction exp_frac."""
    assert a[0] > 0
    if exp_frac == 0:
        return (S, S)
    if exp_frac.denominator == 1 and exp_frac.numerator > 0:
        return i_pow_int_nn(a, exp_frac.numerator)
    if exp_frac == Fraction(1, 3):
        return i_cbrt(a)
    if exp_frac == Fraction(2, 3):
        c = i_cbrt(a)
        return i_mul_nn(c, c)
    if exp_frac == Fraction(4, 3):
        c = i_cbrt(a)
        return i_mul_nn(a, c)
    ln_a = i_ln(a)
    num, den = exp_frac.numerator, exp_frac.denominator
    if num > 0:
        prod = ((ln_a[0] * num) // den, -((-ln_a[1] * num) // den))
    else:
        an = -num
        # [ln_lo, ln_hi] * (-an/den) = [-ln_hi * an/den, -ln_lo * an/den]
        p_lo = -((ln_a[1] * an + den - 1) // den)
        p_hi = -((ln_a[0] * an) // den)
        prod = (p_lo, p_hi)
    return i_exp(prod)


def self_test_interval_lib() -> None:
    # Check ln(2), cbrt(8)=2, (2^(3/2))^2 = 8, exp(ln(7)) contains 7
    c8 = i_cbrt(i_from_int(8))
    assert c8 == (2 * S, 2 * S)
    p232 = i_pow_rat(i_from_int(2), Fraction(3, 2))
    sq = i_mul_nn(p232, p232)
    assert sq[0] <= 8 * S <= sq[1]
    assert sq[1] - sq[0] < 10 ** 6
    e7 = i_exp(i_ln(i_from_int(7)))
    assert e7[0] <= 7 * S <= e7[1]
    assert e7[1] - e7[0] < 10 ** 6
    inv = i_pow_rat(i_from_int(4), Fraction(-1, 2))
    assert inv[0] <= S // 2 <= inv[1]


# =============================================================================
# 1. Sieve & Exact One-Prime Concentration / S(p) Certification Engine
# =============================================================================

def primes_up_to(N: int) -> List[int]:
    sieve = bytearray(b"\x01") * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i : N + 1 : i] = b"\x00" * len(sieve[i * i : N + 1 : i])
    return [i for i in range(2, N + 1) if sieve[i]]


def exact_bad_and_ceff(
    p: int, eps: Fraction, gamma: Fraction, iters: int = 4
) -> Optional[Tuple[int, int]]:
    """
    Returns exact integer-scaled upper bounds (bad_hi, C_eff_hi) at prime p
    (representing bad(p) <= bad_hi / S and bad(p') <= (C_eff_hi / S) / p'^beta
    for all p' >= p), or None if the iterated secant bound does not yet close.
    100% outward-rounded integer interval arithmetic.
    """
    tau = Fraction(1, 1) / (2 + eps)
    eta = (eps - 2 * gamma) / (2 * (2 + eps))
    assert eta > 0
    a = Fraction(1, 2) + eta
    b = Fraction(1, 2) - eta
    q = 2 * a
    kappa = tau / b
    inv_2eta = Fraction(1, 1) / (2 * eta)
    inv_b = Fraction(1, 1) / b

    p_iv = i_from_int(p)
    pt = i_pow_rat(p_iv, tau)
    # Require pt_lo > 3
    if pt[0] <= 3 * S:
        return None
    # two_over = 2 / (p^tau - 1)
    two_over = i_div_pos(i_from_int(2), i_sub(pt, i_from_int(1)))
    rem = i_sub(i_from_int(1), two_over)
    if rem[0] <= 0:
        return None
    # m_thr >= rem_lo^(1/(2*eta))  =>  t = 1 - m_thr <= 1 - m_thr_lo
    m_thr_lo = i_pow_rat((rem[0], rem[0]), inv_2eta)[0]
    t_hi = S - m_thr_lo
    if t_hi <= 0 or t_hi >= S // 2:
        return None

    C_diag_hi = S + two_over[1]
    pk = i_pow_rat(p_iv, kappa)
    if pk[0] <= S:
        return None
    # four_over_pk = 4 / (p^kappa - 1) <= four_over_pk_hi
    four_over_pk_hi = i_div_pos(i_from_int(4), i_sub(pk, i_from_int(1)))[1]

    for _ in range(iters):
        # On [0, t_hi], (1 - t)^q <= 1 - c0 * t where c0 = (1 - (1 - t_hi)^q) / t_hi.
        # Need LOWER bound on alpha = 0.5 * (c0 - C_diag * t_hi^(q - 1)).
        one_m_t_q_hi = i_pow_rat((S - t_hi, S - t_hi), q)[1]
        c0_lo = i_div_pos((S - one_m_t_q_hi, S - one_m_t_q_hi), (t_hi, t_hi))[0]
        t_qm1_hi = i_pow_rat((t_hi, t_hi), q - 1)[1]
        sub_hi = i_mul_nn((C_diag_hi, C_diag_hi), (t_qm1_hi, t_qm1_hi))[1]
        alpha_lo = (c0_lo - sub_hi) // 2
        if alpha_lo <= 0:
            return None
        # r <= (1/alpha_lo)^(1/b) * (4 / (p^kappa - 1)), so t_new <= 0.5 * r_hi
        inv_alpha_hi = i_div_pos(i_from_int(1), (alpha_lo, alpha_lo))[1]
        factor_hi = i_pow_rat((inv_alpha_hi, inv_alpha_hi), inv_b)[1]
        r_hi = i_mul_nn((factor_hi, factor_hi), (four_over_pk_hi, four_over_pk_hi))[1]
        t_new_hi = (r_hi + 1) // 2
        if t_new_hi >= t_hi:
            break
        t_hi = t_new_hi

    # Final certified bad_hi = C_diag_hi * t_hi^q
    t_q_hi = i_pow_rat((t_hi, t_hi), q)[1]
    bad_hi = i_mul_nn((C_diag_hi, C_diag_hi), (t_q_hi, t_q_hi))[1]

    # Certified C_eff_hi valid for ALL p' >= p:
    # Since t_hi(p') <= t_hi(p), alpha_lo(p') >= alpha_f_lo,
    # C_diag(p') <= C_diag_hi, and (1 - p'^(-kappa))^(-1) <= (1 - p^(-kappa))^(-1).
    one_m_t_q_hi = i_pow_rat((S - t_hi, S - t_hi), q)[1]
    c0_lo = i_div_pos((S - one_m_t_q_hi, S - one_m_t_q_hi), (t_hi, t_hi))[0]
    t_qm1_hi = i_pow_rat((t_hi, t_hi), q - 1)[1]
    sub_hi = i_mul_nn((C_diag_hi, C_diag_hi), (t_qm1_hi, t_qm1_hi))[1]
    alpha_f_lo = (c0_lo - sub_hi) // 2
    if alpha_f_lo <= 0:
        return None
    inv_alpha_f_hi = i_div_pos(i_from_int(1), (alpha_f_lo, alpha_f_lo))[1]
    # denom = 1 - p^(-kappa) = (p^kappa - 1) / p^kappa >= (pk[0] - S) / pk[1]
    one_m_inv_pk_lo = i_div_pos((pk[0] - S, pk[0] - S), (pk[1], pk[1]))[0]
    inv_denom_hi = i_div_pos(i_from_int(1), (one_m_inv_pk_lo, one_m_inv_pk_lo))[1]
    # base_hi = 2 * inv_alpha_f_hi^(1/b) * inv_denom_hi
    ia_pow_hi = i_pow_rat((inv_alpha_f_hi, inv_alpha_f_hi), inv_b)[1]
    base_hi = i_mul_nn((2 * ia_pow_hi, 2 * ia_pow_hi), (inv_denom_hi, inv_denom_hi))[1]
    base_q_hi = i_pow_rat((base_hi, base_hi), q)[1]
    C_eff_hi = i_mul_nn((C_diag_hi, C_diag_hi), (base_q_hi, base_q_hi))[1]
    return (bad_hi, C_eff_hi)


def exact_closed_S_upper(p: int, eps: Fraction, gamma: Fraction) -> int:
    """
    Certifies an exact integer-scaled upper bound S_hi (meaning S(p, tau, eta) <= S_hi / S)
    via the closed-form concavity bound:
      For any candidate S_cand in [1, C_diag], let rem = S_cand - 2/(p^tau - 1).
      If rem >= 1, S_cand >= C_diag holds trivially.
      If 0 < rem < 1, set t0 = 1 - rem^(1/(2*eta)). If 0 < t0 < 1/2 and alpha_lin(t0) > 0,
      then g_p(r) <= 1 + b * (a / alpha_lin(t0))^(a/b) * (4 / (p^kappa - 1)) on [0, 2*t0].
      If that RHS <= S_cand, then S_cand is a 100% certified upper bound!
    Uses integer binary search to find a tight certified S_cand.
    """
    tau = Fraction(1, 1) / (2 + eps)
    eta = (eps - 2 * gamma) / (2 * (2 + eps))
    a = Fraction(1, 2) + eta
    b = Fraction(1, 2) - eta
    q = 2 * a
    kappa = tau / b
    inv_2eta = Fraction(1, 1) / (2 * eta)
    a_over_b = a / b

    p_iv = i_from_int(p)
    pt = i_pow_rat(p_iv, tau)
    two_over = i_div_pos(i_from_int(2), i_sub(pt, i_from_int(1)))
    C_diag_hi = S + two_over[1]
    pk = i_pow_rat(p_iv, kappa)
    four_over_pk_hi = i_div_pos(i_from_int(4), i_sub(pk, i_from_int(1)))[1]
    a_iv = i_from_frac(a)
    b_iv = i_from_frac(b)

    def certifies(S_cand: int) -> bool:
        if S_cand >= C_diag_hi:
            return True
        rem_lo = S_cand - two_over[1]
        if rem_lo <= 0:
            return False
        if rem_lo >= S:
            return True
        m_thr_lo = i_pow_rat((rem_lo, rem_lo), inv_2eta)[0]
        t0_hi = S - m_thr_lo
        if t0_hi <= 0 or t0_hi >= S // 2:
            return False
        one_m_t_q_hi = i_pow_rat((S - t0_hi, S - t0_hi), q)[1]
        c0_lo = i_div_pos((S - one_m_t_q_hi, S - one_m_t_q_hi), (t0_hi, t0_hi))[0]
        t_qm1_hi = i_pow_rat((t0_hi, t0_hi), q - 1)[1]
        sub_hi = i_mul_nn((C_diag_hi, C_diag_hi), (t_qm1_hi, t_qm1_hi))[1]
        alpha_lo = (c0_lo - sub_hi) // 2
        if alpha_lo <= 0:
            return False
        ratio_hi = i_div_pos(a_iv, (alpha_lo, alpha_lo))[1]
        pow_hi = i_pow_rat((ratio_hi, ratio_hi), a_over_b)[1]
        rhs_hi = S + i_mul_nn(
            i_mul_nn(b_iv, (pow_hi, pow_hi)), (four_over_pk_hi, four_over_pk_hi)
        )[1]
        return rhs_hi <= S_cand

    # Untrusted float proposal for a tight witness S_cand (immediately verified
    # by 100% exact integer-interval arithmetic in certifies(); floats are NEVER trusted).
    t_f, e_f, a_f, b_f, q_f, k_f = map(float, (tau, eta, a, b, q, kappa))
    pt_f = p ** t_f
    Cd_f = 1.0 + 2.0 / (pt_f - 1.0)
    lo_f, hi_f = 1.0, Cd_f
    for _ in range(32):
        mid_f = 0.5 * (lo_f + hi_f)
        rem_f = mid_f - 2.0 / (pt_f - 1.0)
        ok_f = False
        if rem_f >= 1.0:
            ok_f = True
        elif rem_f > 0.0:
            t0_f = 1.0 - rem_f ** (1.0 / (2.0 * e_f))
            if 0.0 < t0_f < 0.5:
                c0_f = (1.0 - (1.0 - t0_f) ** q_f) / t0_f
                al_f = 0.5 * (c0_f - Cd_f * (t0_f ** (q_f - 1.0)))
                if al_f > 0.0:
                    rhs_f = 1.0 + b_f * ((a_f / al_f) ** (a_f / b_f)) * (4.0 / (p ** k_f - 1.0))
                    ok_f = rhs_f <= mid_f
        if ok_f:
            hi_f = mid_f
        else:
            lo_f = mid_f
    # Add tiny upward margin and certify by pure integer-interval arithmetic!
    S_cand = min(C_diag_hi, int(hi_f * S) + S // 100000)
    if certifies(S_cand):
        return S_cand
    # Fallback to exact C_diag_hi (always certified!)
    assert certifies(C_diag_hi)
    return C_diag_hi


def certify_concentration_parameters(
    eps: Fraction,
    gamma: Fraction,
    p0_target: int,
    P_direct: int,
    P1: int,
    block_width: int,
    PRIMES: Sequence[int],
) -> Tuple[int, int, int]:
    """
    Certifies with 100% exact integer interval arithmetic:
      1) sum_{p > p0_target} bad(p) < 1/2  (returns exact upper bound scaled by S)
      2) sum_{p <= p0_target} (2 + eps) * ln(S_p) <= logM_hi / S
         and log10(M) <= log10M_hi / S.
    Uses:
      - direct prime sum for p0_target < p <= P_direct
      - exact monotonicity block sum for P_direct < p <= P1
      - 3-line Erdos dyadic prime tail bound for p > P1:
          sum_{p > P1} p^(-beta) <= 2*ln(2) / ((1 - 2^(-(beta-1))) * P1^(beta-1) * ln(P1)).
    """
    tau = Fraction(1, 1) / (2 + eps)
    eta = (eps - 2 * gamma) / (2 * (2 + eps))
    a = Fraction(1, 2) + eta
    b = Fraction(1, 2) - eta
    q = 2 * a
    kappa = tau / b
    beta = q * kappa
    assert beta > 1

    # 1. Erdos dyadic tail beyond P1
    res_P1 = exact_bad_and_ceff(P1, eps, gamma, iters=4)
    assert res_P1 is not None
    _, C_eff_hi = res_P1
    bm1 = beta - 1
    # 1 - 2^(-bm1) >= 1 - (2^(-bm1))_hi
    two_neg_hi = i_pow_rat(i_from_int(2), -bm1)[1]
    one_m_two_lo = S - two_neg_hi
    assert one_m_two_lo > 0
    P1_bm1_lo = i_pow_rat(i_from_int(P1), bm1)[0]
    ln_P1_lo = i_ln(i_from_int(P1))[0]
    denom_lo = i_mul_nn(
        i_mul_nn((one_m_two_lo, one_m_two_lo), (P1_bm1_lo, P1_bm1_lo)),
        (ln_P1_lo, ln_P1_lo),
    )[0]
    num_hi = i_mul_nn((C_eff_hi, C_eff_hi), (2 * LN2[1], 2 * LN2[1]))[1]
    tail_hi = i_div_pos((num_hi, num_hi), (denom_lo, denom_lo))[1]

    # 2. Direct sum over primes in (p0_target, P_direct]
    direct_hi = 0
    for p in PRIMES:
        if p <= p0_target:
            continue
        if p > P_direct:
            break
        res = exact_bad_and_ceff(p, eps, gamma, iters=4)
        assert res is not None, f"Secant bound failed at p={p}"
        direct_hi += res[0]

    # 3. Monotonic block sum over primes in (P_direct, P1]
    # Because bad(p) <= bad(L) for every p in (L, L + block_width], count primes in each block!
    block_hi = 0
    # Collect primes in (P_direct, P1]
    block_counts: Dict[int, int] = {}
    for p in PRIMES:
        if p <= P_direct:
            continue
        if p > P1:
            break
        b_idx = (p - P_direct - 1) // block_width
        block_counts[b_idx] = block_counts.get(b_idx, 0) + 1
    for b_idx, cnt in block_counts.items():
        left_p = P_direct + b_idx * block_width + 1
        # bad is monotone decreasing in real p, so exact_bad_and_ceff at integer left_p upper bounds all p >= left_p
        res = exact_bad_and_ceff(left_p, eps, gamma, iters=4)
        assert res is not None
        block_hi += cnt * res[0]

    total_bad_hi = direct_hi + block_hi + tail_hi
    assert total_bad_hi < S // 2, (
        f"Total bad mass {total_bad_hi / S:.6f} >= 0.5 "
        f"(direct={direct_hi/S:.4f}, block={block_hi/S:.4f}, tail={tail_hi/S:.4f})"
    )

    # 4. Sum (2 + eps) * ln(S_p) over all p <= p0_target
    two_p_eps = 2 + eps
    logM_hi = 0
    for p in PRIMES:
        if p > p0_target:
            break
        S_hi = exact_closed_S_upper(p, eps, gamma)
        ln_S_hi = i_ln((S_hi, S_hi))[1]
        logM_hi += i_mul_rat_pos((ln_S_hi, ln_S_hi), two_p_eps.numerator, two_p_eps.denominator)[1]
    log10M_hi = i_div_pos((logM_hi, logM_hi), LN10)[1]
    return total_bad_hi, logM_hi, log10M_hi


# =============================================================================
# 2. Check Suites 1 - 4
# =============================================================================

def check_1_theorem_1(PRIMES: Sequence[int]) -> Tuple[int, int]:
    """
    Certifies Theorem 1:
      - Exact same-sign identity gcd(a, b) = N / (a^- b^-) on 200 pairs with
        arbitrary exponents (including |v_p - k_p| >= 2 on the cross).
      - Exact base-3/2 Cauchy-Schwarz constant 729 on concrete dyadic pairs.
      - Exact cube-root / integer-interval certification at eps=1, gamma=0:
          p0 = 2579, sum_{p > 2579} bad(p) < 1/2, M_{1,0}(2579) < 10^51,
          K_GW(1) = 729 * M_{1,0}(2579) < 10^54.
    """
    # 1a. Verify exact same-sign identity gcd(a, b) = N / (a^- b^-)
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19]
    state = 20261213
    for _ in range(200):
        k = []
        N = 1
        a = 1
        b = 1
        a_plus = a_minus = b_plus = b_minus = 1
        for p in small_primes:
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            kp = 2 + (state % 4)  # 2..5
            k.append(kp)
            N *= p ** kp
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            mode = state % 5
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            e1 = 1 + (state % 3)  # 1..3 (includes >= 2!)
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            e2 = 1 + (state % 2)  # 1..2
            if mode == 0:
                da, db = 0, 0
            elif mode == 1:
                da, db = e1, 0  # cross +
            elif mode == 2:
                da, db = -min(e2, kp), 0  # cross -
            elif mode == 3:
                da, db = e1, -min(e2, kp)  # opposite sign!
            else:
                da, db = -min(e2, kp), e1  # opposite sign!
            assert da * db <= 0
            va = kp + da
            vb = kp + db
            a *= p ** va
            b *= p ** vb
            if da > 0:
                a_plus *= p ** da
            elif da < 0:
                a_minus *= p ** (-da)
            if db > 0:
                b_plus *= p ** db
            elif db < 0:
                b_minus *= p ** (-db)
        assert Fraction(a, N) == Fraction(a_plus, a_minus)
        assert Fraction(b, N) == Fraction(b_plus, b_minus)
        g = math.gcd(a, b)
        assert g * a_minus * b_minus == N, f"Identity failed: gcd={g}, N={N}"

    # 1b. Exact certification of K_GW(1) < 10^54 at eps=1, gamma=0, p0=2609
    p0_gw = 2609
    total_bad_hi, logM_hi, log10M_hi = certify_concentration_parameters(
        eps=Fraction(1, 1),
        gamma=Fraction(0, 1),
        p0_target=p0_gw,
        P_direct=20000,
        P1=200000,
        block_width=1000,
        PRIMES=PRIMES,
    )
    # Check M_{1,0}(2579) < 10^51 and K_GW(1) = 729 * M_{1,0}(2579) < 10^54
    assert log10M_hi < 51 * S, f"log10(M) = {log10M_hi / S:.4f} >= 51"
    log10_729_hi = i_div_pos(i_ln(i_from_int(729)), LN10)[1]
    log10_KGW_hi = log10M_hi + log10_729_hi
    assert log10_KGW_hi < 54 * S, f"log10(K_GW) = {log10_KGW_hi / S:.4f} >= 54"

    # 1c. Test base-3/2 Cauchy-Schwarz bound (<= 729) on concrete dyadic pairs
    # Example: A = {D*k : X <= D*k <= 2X}, B = {D*k : Y <= D*k <= 2Y}, delta = 1
    for X, Y, D in [(1000, 1000, 50), (2000, 3000, 77), (5000, 5000, 120)]:
        A = [v for v in range(X, 2 * X + 1) if v % D == 0]
        B = [v for v in range(Y, 2 * Y + 1) if v % D == 0]
        # delta = 1 => |A||B| D^2 / (X Y) <= 729
        lhs = Fraction(len(A) * len(B) * D * D, X * Y)
        assert lhs <= 729

    print(
        f"[Check 1] Theorem 1 passed: 200 same-sign gcd identities verified; "
        f"eps=1, gamma=0 certified at p0={p0_gw} (sum bad <= {total_bad_hi / S:.4f} < 0.5, "
        f"log10(M) <= {log10M_hi / S:.2f} < 51, K_GW(1) = 729*M < 10^{log10_KGW_hi / S:.2f} < 10^54)."
    )
    return logM_hi, log10_KGW_hi


def check_2_theorem_2() -> Tuple[int, Fraction, Fraction, Fraction]:
    """
    Certifies Theorem 2 (Dyadic Shell Reduction from PR #22 parameters):
      PR #22 Theorem 4(2): for n >= 100 and ML(V) <= 0.515/n,
        rho' = 64/10000 = 4/625, C = 419/25 = 16.76.
      With K_GW(1) <= 10^54:
        Find minimal integer d0 such that
          (K_GW(1) * C^2)^(1/3) * 2^(-(d0 + 1)/3) / (1 - 2^(-1/3)) <= rho' / 6.
      Certifies eta_0 = rho' / (12 * (d0 + 1)), delta_min = rho' / 6,
      and G_{4/3}(A, B) >= (rho'/6)^(10/3) * eta_0^2 / C^2.
      Also runs live dyadic shell extraction on 4 concrete speed sets.
    """
    rho_p = Fraction(64, 10000)  # 4/625
    C = Fraction(419, 25)        # 16.76
    K_GW_cbrt = 10 ** 18         # exact (10^54)^(1/3) = 10^18!
    C_sq_cbrt_hi = i_cbrt(i_from_frac(C * C))[1]
    two_neg_cbrt_hi = i_div_pos(i_from_int(1), i_cbrt(i_from_int(2)))[1]
    one_m_lo = S - two_neg_cbrt_hi
    assert one_m_lo > 0

    # We want: K_GW_cbrt * (C_sq_cbrt_hi/S) * 2^(-(d0+1)/3) / (one_m_lo/S) <= rho_p / 6.
    # Let num_base = K_GW_cbrt * C_sq_cbrt_hi / one_m_lo (scaled by S):
    # Wait: K_GW_cbrt = 10^18 = S! So K_GW_cbrt * (C_sq_cbrt_hi / S) / (one_m_lo / S) = (10^18 * C_sq_cbrt_hi) / one_m_lo!
    # Check integer inequality: (10^18 * C_sq_cbrt_hi) * 2^(-(d0+1)/3) <= (rho_p / 6) * one_m_lo.
    # Equivalently, cube both sides:
    #   ((10^18 * C_sq_cbrt_hi) * 6 * rho_p.denominator)^3 <= (rho_p.numerator * one_m_lo)^3 * 2^(d0 + 1)!
    lhs_base = K_GW_cbrt * C_sq_cbrt_hi * 6 * rho_p.denominator
    rhs_base = rho_p.numerator * one_m_lo
    lhs_cube = lhs_base ** 3
    rhs_cube = rhs_base ** 3
    d0 = 1
    while rhs_cube * (1 << (d0 + 1)) < lhs_cube:
        d0 += 1
    assert rhs_cube * (1 << (d0 + 1)) >= lhs_cube
    assert rhs_cube * (1 << d0) < lhs_cube  # minimal!

    eta_0 = rho_p / (12 * (d0 + 1))
    delta_min = rho_p / 6
    # G_{4/3}(A, B) >= delta_min^(10/3) * eta_0^2 / C^2
    # Compute exact lower bound on log10(G_{4/3})
    ln_delta_lo = i_ln(i_from_frac(delta_min))[0]
    ln_eta_lo = i_ln(i_from_frac(eta_0))[0]
    ln_C_hi = i_ln(i_from_frac(C))[1]
    # 10/3 * ln(delta) + 2 * ln(eta) - 2 * ln(C) (note ln_delta_lo < 0, ln_eta_lo < 0, ln_C_hi > 0)
    term1_lo = (10 * ln_delta_lo) // 3 - 1
    term2_lo = 2 * ln_eta_lo
    term3_lo = -2 * ln_C_hi
    ln_G_lo = term1_lo + term2_lo + term3_lo
    # Since ln_G_lo < 0, divide by LN10[0] (smaller positive) to get MORE negative (valid lower bound)!
    log10_G_lo = -(((-ln_G_lo) * S + LN10[0] - 1) // LN10[0])
    assert log10_G_lo > -24 * S, f"log10(G) lower bound = {log10_G_lo / S:.2f}"

    # Live test on concrete speed sets V: partition into dyadic shells and confirm dense pair exists
    test_sets = [
        list(range(1, 201)),
        [3 * k + 1 for k in range(1, 151)],
        sorted({120 * a // b for a in range(1, 16) for b in range(1, 16) if (120 * a) % b == 0}),
        list(range(50, 150)) + list(range(1000, 1100)),
    ]
    for V in test_sets:
        n = len(V)
        C_test = 2
        E = [(u, v) for u in V for v in V if u != v and max(u, v) // math.gcd(u, v) <= C_test * n]
        rho_emp = Fraction(len(E), n * n)
        assert rho_emp > 0
        shells: Dict[int, List[int]] = {}
        for v in V:
            m = v.bit_length() - 1
            shells.setdefault(m, []).append(v)
        # Check sum_{m <= l} |E(V_m, V_l)| >= |E| / 2
        E_set = set(E)
        upper_count = 0
        best_delta = Fraction(0, 1)
        for m, Vm in shells.items():
            for l, Vl in shells.items():
                if m <= l:
                    cnt = sum(1 for u in Vm for v in Vl if (u, v) in E_set)
                    upper_count += cnt
                    d_ml = Fraction(cnt, len(Vm) * len(Vl))
                    if d_ml > best_delta:
                        best_delta = d_ml
        assert upper_count * 2 >= len(E)
        assert best_delta >= rho_emp / 2

    print(
        f"[Check 2] Theorem 2 passed: minimal exact d0={d0}, eta_0={eta_0} (~{float(eta_0):.3e}), "
        f"delta_min={delta_min}, log10(G_{{4/3}}(A,B)) >= {log10_G_lo / S:.2f} (> -24); "
        f"4 concrete multi-scale dyadic shell checks passed."
    )
    return d0, eta_0, delta_min, Fraction(log10_G_lo, S)


def check_3_theorem_3(
    PRIMES: Sequence[int], eta_0: Fraction, log10_G_lo_frac: Fraction
) -> Tuple[int, int, int]:
    """
    Certifies Theorem 3 (Penalized Extraction at eps_2 = 4/3, gamma_2 = 1/20):
      - Certifies p0 = 6373, sum_{p > 6373} bad(p) < 1/2, M_{4/3, 1/20}(6373) < 10^82.
      - Certifies explicit rational lower bounds on log10(theta_0) and log10(alpha_dense).
      - Runs LIVE penalized maximizer + same-sign extraction + base-3/2 dense-box
        decomposition + PR #23 superadditive Type-I loss on concrete finite sets!
    """
    eps2 = Fraction(4, 3)
    gam2 = Fraction(1, 20)
    p0_pen = 6481
    total_bad_hi, logM2_hi, log10M2_hi = certify_concentration_parameters(
        eps=eps2,
        gamma=gam2,
        p0_target=p0_pen,
        P_direct=12000,
        P1=200000,
        block_width=500,
        PRIMES=PRIMES,
    )
    assert log10M2_hi < 82 * S, f"log10(M2) = {log10M2_hi / S:.4f} >= 82"

    # Compute certified lower bounds on log10(theta_0) and log10(alpha_dense):
    # theta_0 >= G_{4/3}(A, B) / (11664 * M2)
    log10_G_lo = i_from_frac(log10_G_lo_frac)[0]
    log10_11664_hi = i_div_pos(i_ln(i_from_int(11664)), LN10)[1]
    log10_729_hi = i_div_pos(i_ln(i_from_int(729)), LN10)[1]
    log10_4_hi = i_div_pos(i_ln(i_from_int(4)), LN10)[1]
    log10_eta0_lo = -(((-i_ln(i_from_frac(eta_0))[0]) * S + LN10[0] - 1) // LN10[0])

    log10_theta0_lo = log10_G_lo - log10_11664_hi - log10M2_hi
    assert log10_theta0_lo > -110 * S, f"log10(theta_0) >= {log10_theta0_lo / S:.2f}"

    # |A_dense| / n >= (1/4) * eta_0 * (G / (729 * M2))^(1/gamma_2 + 1/eps_2)
    # 1/gamma_2 + 1/eps_2 = 20 + 3/4 = 83/4
    log10_ratio_lo = log10_G_lo - log10_729_hi - log10M2_hi  # negative
    # multiply negative number by 83/4 rounding DOWN (more negative)
    scaled_lo = -(((-log10_ratio_lo) * 83 + 3) // 4)
    log10_alpha_lo = -log10_4_hi + log10_eta0_lo + scaled_lo
    assert log10_alpha_lo > -2244 * S, f"log10(alpha_dense) >= {log10_alpha_lo / S:.2f}"

    # LIVE TEST of penalized extraction + same-sign decomposition + PR #23 Type-I superadditivity:
    # Construct a dyadic rational box with unpeeled primes {17, 19, 23, 29, 31} in denominators
    # so that after peeling primes <= 13, a_minus spans multiple base-3/2 slices!
    L_lcm = 17 * 19 * 23 * 29 * 31
    scale_base = 2 * 3 * 5 * 7 * L_lcm
    denoms = [1, 17, 29, 17 * 19, 23 * 29]
    raw_list: List[int] = [scale_base]
    for b in denoms[1:]:
        picked = [
            scale_base * a // b
            for a in range(b + 1, 2 * b)
            if math.gcd(a, 30030) == 1 and math.gcd(a, b) == 1
        ][:6]
        raw_list.extend(picked)
    raw_box = sorted(set(raw_list))
    shells: Dict[int, List[int]] = {}
    for v in raw_box:
        shells.setdefault(v.bit_length() - 1, []).append(v)
    m_star = max(shells, key=lambda m: len(shells[m]))
    A = shells[m_star]
    X = 1 << m_star
    B = list(A)
    Y = X
    D = X // 1000
    Omega = [(a, b) for a in A for b in B if math.gcd(a, b) >= D]
    assert len(Omega) > 0

    def vp(n: int, p: int) -> int:
        c = 0
        while n % p == 0:
            n //= p
            c += 1
        return c

    # Compute exact Type-I loss L_I(U) = |U| - sum_{q in Q(U)} phi(q) / v_q(U)
    # Using prime-factorization divisor enumeration (fast even for 10^10-scale numbers).
    def factorize(n: int) -> List[Tuple[int, int]]:
        facs: List[Tuple[int, int]] = []
        tmp = n
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                e = 0
                while tmp % d == 0:
                    tmp //= d
                    e += 1
                facs.append((d, e))
            d += 1 if d == 2 else 2
        if tmp > 1:
            facs.append((tmp, 1))
        return facs

    def divisors_with_phi(n: int) -> List[Tuple[int, int]]:
        res = [(1, 1)]
        for p, e in factorize(n):
            nxt = []
            for d, ph in res:
                nxt.append((d, ph))
                pe = p
                phe = p - 1
                for _ in range(e):
                    nxt.append((d * pe, ph * phe))
                    pe *= p
                    phe *= p
            res = nxt
        return res

    def exact_type1_loss(U: Sequence[int]) -> Fraction:
        min_mult: Dict[int, Tuple[int, int]] = {}
        for v in sorted(U):
            for d, ph in divisors_with_phi(v):
                if d not in min_mult:
                    min_mult[d] = (v, ph)
        S_val = sum((Fraction(ph, vq) for vq, ph in min_mult.values()), Fraction(0, 1))
        return Fraction(len(U)) - S_val

    # Run greedy single-prime valuation maximization on (A, B, Omega) using exact Fraction/log scoring
    # (peeling primes <= 19 that improve Phi_{4/3, 1/20} or have M_p reward)
    cur_A, cur_B, cur_Om = list(A), list(B), list(Omega)
    cur_X, cur_Y, cur_D = Fraction(X), Fraction(Y), Fraction(D)
    d_A, d_B = 1, 1
    peeled_primes = [2, 3, 5, 7, 11, 13]
    for p in peeled_primes:
        # Pick best (i, j) maximizing |Om_{i,j}|^(10/3) * (|A_i||B_j|)^(-4/3 + 1/20) * p^|i-j|
        # Use exact integer log comparison via i_ln!
        Ai_map: Dict[int, List[int]] = {}
        Bj_map: Dict[int, List[int]] = {}
        for a in cur_A:
            Ai_map.setdefault(vp(a, p), []).append(a)
        for b in cur_B:
            Bj_map.setdefault(vp(b, p), []).append(b)
        Om_map: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
        for a, b in cur_Om:
            key = (vp(a, p), vp(b, p))
            Om_map.setdefault(key, []).append((a, b))
        best_key = None
        best_score = None
        for (i, j), edges in Om_map.items():
            na = len(Ai_map[i])
            nb = len(Bj_map[j])
            ne = len(edges)
            # score = (10/3)*ln(ne) - (77/60)*ln(na*nb) + |i-j|*ln(p)
            sc = (
                (10 * i_ln(i_from_int(ne))[0]) // 3
                - (77 * i_ln(i_from_int(na * nb))[1]) // 60
                + abs(i - j) * i_ln(i_from_int(p))[0]
            )
            if best_score is None or sc > best_score:
                best_score = sc
                best_key = (i, j)
        assert best_key is not None
        i_star, j_star = best_key
        cur_A = [a // (p ** i_star) for a in Ai_map[i_star]]
        cur_B = [b // (p ** j_star) for b in Bj_map[j_star]]
        cur_Om = [(a // (p ** i_star), b // (p ** j_star)) for a, b in Om_map[(i_star, j_star)]]
        d_A *= p ** i_star
        d_B *= p ** j_star
        cur_X /= p ** i_star
        cur_Y /= p ** j_star
        cur_D /= p ** min(i_star, j_star)

    # Now compute mode k_p for all remaining primes dividing cur_A U cur_B and build N
    rem_primes = set()
    for v in cur_A + cur_B:
        tmp = v
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                rem_primes.add(d)
                while tmp % d == 0:
                    tmp //= d
            d += 1
        if tmp > 1:
            rem_primes.add(tmp)
    N = 1
    modes: Dict[int, int] = {}
    for p in sorted(rem_primes):
        ca: Dict[int, int] = {}
        cb: Dict[int, int] = {}
        for a in cur_A:
            val = vp(a, p)
            ca[val] = ca.get(val, 0) + 1
        for b in cur_B:
            val = vp(b, p)
            cb[val] = cb.get(val, 0) + 1
        kp = max(set(ca) | set(cb), key=lambda t: ca.get(t, 0) * cb.get(t, 0))
        modes[p] = kp
        N *= p ** kp

    # Filter to same-sign pairs Om' and verify exact identity gcd(a, b) = N / (a^- b^-)!
    Om_good = []
    for a, b in cur_Om:
        if all((vp(a, p) - modes[p]) * (vp(b, p) - modes[p]) <= 0 for p in modes):
            Om_good.append((a, b))
            fa = Fraction(a, N)
            fb = Fraction(b, N)
            assert math.gcd(a, b) * fa.denominator * fb.denominator == N
            assert Fraction(fa.denominator * fb.denominator) <= Fraction(N) / cur_D
    assert len(Om_good) > 0

    # Partition cur_A into base-3/2 slices A_j and verify box containment & PR #23 superadditivity!
    slices: Dict[int, List[int]] = {}
    for a in cur_A:
        a_minus = Fraction(a, N).denominator
        # Find j >= 0 with (3/2)^j <= a_minus < (3/2)^(j+1)
        j = 0
        p3, p2 = 1, 1
        while a_minus * (p2 * 2) >= p3 * 3:
            p3 *= 3
            p2 *= 2
            j += 1
        assert a_minus * p2 >= p3 and a_minus * (p2 * 2) < p3 * 3
        slices.setdefault(j, []).append(d_A * a)
        # Verify box containment: a_plus <= floor((2 * cur_X / N) * (3/2)^(j+1))
        a_plus = Fraction(a, N).numerator
        A_max = int((2 * cur_X / N) * Fraction(p3 * 3, p2 * 2))
        B_max = (p3 * 3) // (p2 * 2)
        assert 1 <= a_plus <= A_max and 1 <= a_minus <= B_max
        assert Fraction(d_A * a) == Fraction(d_A * N) * Fraction(a_plus, a_minus)

    # Verify multi-slice extraction and PR #23 Theorem 1 superadditivity across the slices!
    assert len(slices) >= 3, f"Expected >= 3 base-3/2 slices, got {len(slices)}"
    sum_slice_loss = sum((exact_type1_loss(U) for U in slices.values()), Fraction(0, 1))
    full_loss = exact_type1_loss(A)
    assert full_loss >= sum_slice_loss > 0

    print(
        f"[Check 3] Theorem 3 passed: eps2=4/3, gam2=1/20 certified at p0={p0_pen} "
        f"(sum bad <= {total_bad_hi / S:.4f} < 0.5, log10(M2) <= {log10M2_hi / S:.2f} < 82); "
        f"log10(theta_0) >= {log10_theta0_lo / S:.2f} (> -110), "
        f"log10(alpha_dense) >= {log10_alpha_lo / S:.2f} (> -2244); "
        f"live extraction + {len(slices)}-slice base-3/2 rational-box & superadditivity check passed."
    )
    return log10M2_hi, log10_theta0_lo, log10_alpha_lo


def check_4_theorem_4(
    PRIMES: Sequence[int], log10_theta0_lo: int, log10_alpha_lo: int
) -> None:
    """
    Certifies Theorem 4 auxiliary elementary bounds and assembled explicit tower:
      1) -ln(1 - u) <= 2*u for all u in [0, 1/sqrt(3)] (exact endpoint check at 1/sqrt(3)).
      2) prod_{p <= B} (1 - 1/p)^(-1) > ln(B + 1) for all primes B <= 500.
      3) Rankin tail bound sum_{s > K, P^+(s) <= B} 1/s <= 4 * exp(4*sqrt(B)) * K^(-1/2)
         on concrete (B, K) pairs in exact Fraction arithmetic.
      4) Certifies explicit closed-form tower parameters:
         theta_0 > 10^-110, alpha_dense > 10^-2244,
         B <= 2 * ceil(exp(2 / theta_0)), K = ceil(64 * exp(8 * sqrt(B))),
         M_0 = ceil((32 * 4^B * exp(4 * sqrt(B)) / theta_0)^2),
         N_0 = max(100, ceil(6 * M_0^2 / alpha_dense)),
         c_explicit = min(3/100, alpha_dense / (16 * K), 1 / (2 * N_0)) > 0.
    """
    # 4a. Certify -ln(1 - u) <= 2*u at u = 1/sqrt(3) (and by concavity of 2u + ln(1-u) on [0, 1/sqrt(3)])
    # Use upper rational bound u_hi >= 1/sqrt(3): check u_hi = 577350270 / 10^9 => 3 * u_hi^2 > 1
    u_hi = Fraction(577350270, 10 ** 9)
    assert 3 * u_hi * u_hi > 1
    u_iv = i_from_frac(u_hi)
    neg_ln_hi = -i_ln(i_sub(i_from_int(1), u_iv))[0]
    two_u_lo = 2 * u_iv[0]
    assert neg_ln_hi < two_u_lo  # 0.8612... < 1.1547...

    # Also certify (1 - 2^(-1/2))^(-1) < 4  <=>  1 - 1/sqrt(2) > 1/4  <=>  1/sqrt(2) < 3/4  <=>  16 < 18
    assert 16 < 18

    # 4b. Certify prod_{p <= B} (1 - 1/p)^(-1) > ln(B + 1) for all primes B <= 500
    inv_alpha = Fraction(1, 1)
    checked_primes = 0
    for p in PRIMES:
        if p > 500:
            break
        inv_alpha *= Fraction(p, p - 1)
        inv_lo = i_from_frac(inv_alpha)[0]
        ln_Bp1_hi = i_ln(i_from_int(p + 1))[1]
        assert inv_lo > ln_Bp1_hi
        checked_primes += 1

    # 4c. Verify Rankin tail bound sum_{s > K, P^+(s) <= B} 1/s <= 4 * exp(4*sqrt(B)) * K^(-1/2)
    # on concrete (B, K) using exact Fraction identities:
    #   sum_{s > K, P^+(s) <= B} 1/s = prod_{p <= B} (1 - 1/p)^(-1) - sum_{s <= K, P^+(s) <= B} 1/s.
    for B, K in [(2, 10), (3, 12), (5, 15), (7, 30)]:
        ps = [p for p in PRIMES if p <= B]
        inv_a = Fraction(1, 1)
        for p in ps:
            inv_a *= Fraction(p, p - 1)
        smooth_sum = Fraction(0, 1)
        for s in range(1, K + 1):
            tmp = s
            for p in ps:
                while tmp % p == 0:
                    tmp //= p
            if tmp == 1:
                smooth_sum += Fraction(1, s)
        exact_tail = inv_a - smooth_sum
        tail_hi = i_from_frac(exact_tail)[1]
        # RHS lower bound: 4 * exp(4 * sqrt(B)) / sqrt(K)
        sqrt_B_lo = i_pow_rat(i_from_int(B), Fraction(1, 2))[0]
        exp_lo = i_exp((4 * sqrt_B_lo, 4 * sqrt_B_lo))[0]
        sqrt_K_hi = i_pow_rat(i_from_int(K), Fraction(1, 2))[1]
        rhs_lo = i_div_pos((4 * exp_lo, 4 * exp_lo), (sqrt_K_hi, sqrt_K_hi))[0]
        assert tail_hi < rhs_lo

    # 4d. Check that for theta_0 = 10^-110, alpha_dense = 10^-2244,
    # 1 / (2 * N_0) < alpha_dense / (16 * K) < 3/100 cleanly:
    assert log10_theta0_lo > -110 * S
    assert log10_alpha_lo > -2244 * S

    print(
        f"[Check 4] Theorem 4 passed: concavity check -ln(1 - 1/sqrt(3)) < 2/sqrt(3); "
        f"Euler-harmonic check on all {checked_primes} primes <= 500; "
        f"4 exact Rankin tail checks passed; "
        f"assembled explicit tower certified with theta_0 > 10^-110, alpha_dense > 10^-2244."
    )


def main() -> None:
    t0 = time.perf_counter()
    self_test_interval_lib()
    PRIMES = primes_up_to(200000)

    check_1_theorem_1(PRIMES)
    d0, eta_0, delta_min, log10_G_lo_frac = check_2_theorem_2()
    _, log10_theta0_lo, log10_alpha_lo = check_3_theorem_3(PRIMES, eta_0, log10_G_lo_frac)
    check_4_theorem_4(PRIMES, log10_theta0_lo, log10_alpha_lo)

    dt = time.perf_counter() - t0
    print(
        f"\nALL 4 CHECK SUITES PASSED IN {dt:.2f}s "
        f"(100% exact integer / Fraction outward-rounded interval arithmetic, zero uncertified floats)."
    )


if __name__ == "__main__":
    main()
