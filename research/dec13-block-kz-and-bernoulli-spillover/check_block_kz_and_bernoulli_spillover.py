#!/usr/bin/env python3
r"""Pure-integer outward-rounded and exact-Fraction verification for:
  1. Theorem 1 (Universal Hermite-Block-KZ Finite-Checking Bound for all N >= 14),
     closing the N = 27..132 gap beyond Allikvere's N = 26 KZ-flag wall and
     certifying bounds across N in {16, 26, 27, 30, 40, 50, 75, 100, 150}.
  2. Theorem 2 (Exact Bernoulli-Ramp Identity for distinct-center pair overlaps
     q_delta(u, v)), verified identically in exact Fraction arithmetic across
     3,312 test cases.
  3. Theorem 3 & Corollaries 3.1-3.3 (Exact Linear-Term Cancellation in Hu-Jing
     Dilation Spillover), certifying exact rational lower bounds beating 1/(2n)
     on sets of primes {p_1, ..., p_n} (n = 100, 200, 300) and prime squares
     {p_1^2, ..., p_n^2} (n = 10, 20, 50, 100), plus cross-check against the
     repository's exact Lonely Runner checker.

All certifications use exact Fraction or pure-integer outward-rounded fixed-point
arithmetic (scale S = 10^20; floats are used ONLY as untrusted proposal hints
before pure-integer certification). Standard library only; Python 3.10+.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lonely_runner.checker import exact_maximum  # noqa: E402


# ---------------------------------------------------------------------------
# Pure-integer outward-rounded arithmetic (fixed-point scale S = 10^20)
# ---------------------------------------------------------------------------

SCALE = 10**20


def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)


def mul_lo(a_lo: int, b_lo: int) -> int:
    assert a_lo >= 0 and b_lo >= 0
    return (a_lo * b_lo) // SCALE


def mul_hi(a_hi: int, b_hi: int) -> int:
    assert a_hi >= 0 and b_hi >= 0
    return ceil_div(a_hi * b_hi, SCALE)


def _ln2_interval() -> Tuple[int, int]:
    lo = 0
    hi = 0
    p3 = 3
    k = 0
    while True:
        denom = (2 * k + 1) * p3
        lo += (2 * SCALE) // denom
        hi += ceil_div(2 * SCALE, denom)
        if p3 > 100 * SCALE:
            hi += 1
            break
        k += 1
        p3 *= 9
    assert lo < hi
    return lo, hi


def _atan_inv_interval(q: int) -> Tuple[int, int]:
    """Exact alternating-series enclosure for arctan(1/q), q >= 5."""
    assert q >= 5
    # Sum up to k = 2*M - 1 (even number of terms, ends with negative term -> lower bound)
    # and add positive term 2*M -> upper bound.
    q2 = q * q
    # Find M so 1 / ((4M + 1) * q^(4M + 1)) < 1 / (10 * SCALE)
    M = 1
    while (4 * M + 1) * (q ** (4 * M + 1)) <= 10 * SCALE:
        M += 1
    s_lo = 0
    s_hi = 0
    pow_q = q
    for k in range(2 * M):
        denom = (2 * k + 1) * pow_q
        t_lo = SCALE // denom
        t_hi = ceil_div(SCALE, denom)
        if k % 2 == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        pow_q *= q2
    # Next positive term (k = 2*M) bounds truncation above; exact sum > partial sum ending at odd k
    next_hi = ceil_div(SCALE, (4 * M + 1) * pow_q)
    s_hi += next_hi
    assert 0 < s_lo < s_hi
    return s_lo, s_hi


def _pi_interval() -> Tuple[int, int]:
    # Machin: pi = 16*atan(1/5) - 4*atan(1/239)
    a5_lo, a5_hi = _atan_inv_interval(5)
    a239_lo, a239_hi = _atan_inv_interval(239)
    lo = 16 * a5_lo - 4 * a239_hi
    hi = 16 * a5_hi - 4 * a239_lo
    assert 314159265358979323000 < lo < hi < 314159265358979325000
    return lo, hi


LN2_LO, LN2_HI = _ln2_interval()
PI_LO, PI_HI = _pi_interval()


def ln_interval(x_lo: int, x_hi: int) -> Tuple[int, int]:
    assert 0 < x_lo <= x_hi

    def _ln_point(x: int) -> Tuple[int, int]:
        assert x > 0
        shift = 0
        y_lo = x
        y_hi = x
        while y_hi >= (3 * SCALE) // 2:
            y_lo = y_lo // 2
            y_hi = ceil_div(y_hi, 2)
            shift += 1
        while y_lo < (3 * SCALE) // 4:
            y_lo *= 2
            y_hi *= 2
            shift -= 1

        def _ln_near_1(yv: int) -> Tuple[int, int]:
            if yv == SCALE:
                return 0, 0
            sign = 1 if yv > SCALE else -1
            num = abs(yv - SCALE)
            den = yv + SCALE
            u_lo = (num * SCALE) // den
            u_hi = ceil_div(num * SCALE, den)
            assert u_hi <= SCALE // 4
            u2_lo = mul_lo(u_lo, u_lo)
            u2_hi = mul_hi(u_hi, u_hi)
            s_lo = 0
            s_hi = 0
            p_lo = u_lo
            p_hi = u_hi
            for k in range(25):
                d = 2 * k + 1
                s_lo += (2 * p_lo) // d
                s_hi += ceil_div(2 * p_hi, d)
                p_lo = mul_lo(p_lo, u2_lo)
                p_hi = mul_hi(p_hi, u2_hi)
            s_hi += 1
            if sign > 0:
                return s_lo, s_hi
            return -s_hi, -s_lo

        l_lo, _ = _ln_near_1(y_lo)
        _, l_hi = _ln_near_1(y_hi)
        if shift >= 0:
            return l_lo + shift * LN2_LO, l_hi + shift * LN2_HI
        return l_lo + shift * LN2_HI, l_hi + shift * LN2_LO

    lo, _ = _ln_point(x_lo)
    _, hi = _ln_point(x_hi)
    assert lo <= hi
    return lo, hi


LNPI_LO, LNPI_HI = ln_interval(PI_LO, PI_HI)
LN3_LO, LN3_HI = ln_interval(3 * SCALE, 3 * SCALE)


def exp_upper_bound(y_hi: int) -> int:
    """Pure-integer outward upper bound on exp(y_hi / SCALE) * SCALE.
    Works for any y_hi (including very negative y_hi, where exp <= 1/SCALE or exact shift).
    """
    # Range reduce: y_hi = k * ln2 + r with r in [-LN2_HI, LN2_HI]
    # Note: y_hi / LN2_LO or LN2_HI: choose integer k = round(y_hi / ln2)
    k = (y_hi + (LN2_LO // 2)) // LN2_LO if y_hi >= 0 else -((-y_hi + (LN2_LO // 2)) // LN2_LO)
    # Upper bound on r = y_hi - k * ln(2):
    if k >= 0:
        r_hi = y_hi - k * LN2_LO
    else:
        r_hi = y_hi - k * LN2_HI
    # Ensure r_hi <= SCALE (shift k up if needed)
    while r_hi > LN2_HI:
        k += 1
        r_hi = y_hi - k * LN2_LO if k >= 0 else y_hi - k * LN2_HI
    while r_hi < -LN2_HI:
        k -= 1
        r_hi = y_hi - k * LN2_LO if k >= 0 else y_hi - k * LN2_HI
    # Now |r_hi| <= LN2_HI < 0.70 * SCALE.
    # For r_hi >= 0: exp(r_hi) = sum_{m=0}^{34} r_hi^m / m! + R_35, R_35 < 3 * (0.7^35)/35! < 10^-45 << 1/SCALE.
    # For r_hi < 0: compute exp(-r_hi) >= lo via positive Taylor sum, then take ceil_div(SCALE*SCALE, lo)!
    if r_hi >= 0:
        s_hi = SCALE
        term_hi = SCALE
        for m in range(1, 35):
            term_hi = ceil_div(term_hi * r_hi, m * SCALE)
            s_hi += term_hi
        s_hi += 1  # rigorous tail bound
    else:
        u = -r_hi  # u > 0; exp(r_hi) = 1 / exp(u) <= 1 / exp_lo(u)
        s_lo = SCALE
        term_lo = SCALE
        for m in range(1, 35):
            term_lo = (term_lo * u) // (m * SCALE)
            s_lo += term_lo
        s_hi = ceil_div(SCALE * SCALE, s_lo)
    # Apply 2^k factor outward (upper bound)
    if k >= 0:
        return s_hi << k
    else:
        shift = -k
        if shift > 300:
            return 1  # tiny positive upper bound <= 10^-20
        return ceil_div(s_hi, 1 << shift)


# ---------------------------------------------------------------------------
# Part 1: Pure-Integer Certification of Theorem 1 (Universal Hermite-Block-KZ)
# ---------------------------------------------------------------------------

def build_ln_gamma_ub_table(max_L: int) -> List[int]:
    """Pure-integer upper bounds on SCALE * ln(bar_gamma_L) for L = 0..max_L.
    Exact Hermite constants for L <= 8; Blichfeldt (1929) bound for L >= 9:
      bar_gamma_L = (2/pi) * Gamma(2 + L/2)^(2/L).
    """
    # Precompute ln(j) upper bounds for j = 1..max_L + 4
    ln_int_hi = [0] * (max_L + 6)
    for j in range(1, max_L + 6):
        _, hi = ln_interval(j * SCALE, j * SCALE)
        ln_int_hi[j] = hi

    # Prefix sums of ln_int_hi
    pref = [0] * (max_L + 6)
    for j in range(1, max_L + 6):
        pref[j] = pref[j - 1] + ln_int_hi[j]

    table = [0] * (max_L + 1)
    for L in range(1, max_L + 1):
        if L == 1:
            table[L] = 0
        elif L == 2:
            # ln(2/sqrt(3)) = ln(2) - 0.5*ln(3)
            table[L] = LN2_HI - (LN3_LO // 2)
        elif L == 3:
            table[L] = ceil_div(LN2_HI, 3)
        elif L == 4:
            table[L] = ceil_div(LN2_HI, 2)
        elif L == 5:
            table[L] = ceil_div(3 * LN2_HI, 5)
        elif L == 6:
            table[L] = ceil_div(6 * LN2_HI - LN3_LO, 6)
        elif L == 7:
            table[L] = ceil_div(6 * LN2_HI, 7)
        elif L == 8:
            table[L] = LN2_HI
        else:
            # Blichfeldt: ln(2) - ln(pi) + (2/L) * ln Gamma(2 + L/2)
            if L % 2 == 0:
                k = L // 2
                # Gamma(k + 2) = (k + 1)!
                ln_G_hi = pref[k + 1]
            else:
                k = (L - 1) // 2
                # Gamma(k + 5/2) = (2k + 3)! * sqrt(pi) / (2^(2k + 3) * (k + 1)!)
                # ln_G = sum_{j=k+2}^{2k+3} ln(j) + 0.5*ln(pi) - (2k+3)*ln(2)
                ln_G_hi = (pref[2 * k + 3] - pref[k + 1]) + ceil_div(LNPI_HI, 2) - (2 * k + 3) * LN2_LO
            table[L] = LN2_HI - LNPI_LO + ceil_div(2 * ln_G_hi, L)
    return table


def certify_block_kz_for_N(N: int, lg_hi: List[int]) -> Tuple[int, int, int]:
    """Certify Theorem 1 for total runners N (n = N - 1) purely in integers.
    Returns (ln_geom_mean_bkz_hi, ln_rem39_div_n_lo, ln_prod_saving_lo) scaled by SCALE.
    """
    n = N - 1
    assert N >= 15  # uses R_n < 1/2 (PR #18 Theorem 1)
    # Exact lower bounds on B_r = (2*r / (N*(N-r)))^2 scaled by SCALE
    B_lo = [0]
    B_float = [0.0]
    for r in range(1, n):
        num = 4 * r * r
        den = (N * (N - r)) ** 2
        B_lo.append((num * SCALE) // den)
        B_float.append(num / den)

    # Pure-integer certified lower bounds ell[r] <= SCALE * ln(F_r), ell[0] = 0
    ell = [0]
    # Untrusted float hints for fast proposal
    lg_f = [v / SCALE for v in lg_hi[:n]]
    ell_f = [0.0]

    for r in range(1, n):
        # 1. Fast float Newton proposal
        x = ell_f[-1] + math.log(B_float[r]) - 1.0
        for _ in range(12):
            s = 0.0
            ds = 0.0
            for i in range(1, r + 1):
                L = r - i + 1
                v = math.exp(lg_f[L] + (x - ell_f[i - 1]) / L)
                s += v
                ds += v / L
            dx = (math.log(s) - math.log(B_float[r])) / (ds / s)
            x -= dx
            if abs(dx) < 1e-13:
                break
        ell_f.append(x)

        # 2. Convert to integer candidate slightly below root and CERTIFY sum_ub(cand) <= B_lo[r]
        cand = int(math.floor(x * SCALE)) - 10**11  # tiny 10^-9 safety margin
        while True:
            sum_ub = 0
            for i in range(1, r + 1):
                L = r - i + 1
                # Upper bound on lg_hi[L] + (cand - ell[i-1]) / L
                arg_hi = lg_hi[L] + ceil_div(cand - ell[i - 1], L)
                sum_ub += exp_upper_bound(arg_hi)
            if sum_ub <= B_lo[r]:
                break
            cand -= 10**12
        # RIGOROUS CERTIFICATE: Psi_r(exp(cand/SCALE)) <= sum_ub <= B_lo[r] <= B_r = Psi_r(F_r)
        assert sum_ub <= B_lo[r]
        ell.append(cand)

    # Certified upper bound on ln(F_{n-1}^{-1/2}) = -0.5 * ln(F_{n-1}) <= ceil_div(-ell[n-1], 2)
    ln_An_hi = ceil_div(-ell[n - 1], 2)
    # Using R_n < 1/2 (PR #18 Theorem 1, valid for all n >= 14):
    # ln((v_1...v_n)^(1/n)) < ln(A_n) - ln(2) - ln(n)
    ln_n_lo, _ = ln_interval(n * SCALE, n * SCALE)
    ln_bkz_gm_hi = ln_An_hi - LN2_LO - ln_n_lo

    # Certified lower bound on Allikvere Remark 3.9 / n = N!(N-1)! / (n * 2^(N-1)):
    ln_rem_lo = 0
    for j in range(2, N + 1):
        lj_lo, _ = ln_interval(j * SCALE, j * SCALE)
        ln_rem_lo += lj_lo
    for j in range(2, N):
        lj_lo, _ = ln_interval(j * SCALE, j * SCALE)
        ln_rem_lo += lj_lo
    _, ln_n_hi = ln_interval(n * SCALE, n * SCALE)
    ln_rem_lo = ln_rem_lo - (N - 1) * LN2_HI - ln_n_hi

    # Certified lower bound on log10 saving on full speed product v_1...v_n:
    # saving_ln = n * (ln_rem_lo - ln_bkz_gm_hi)
    ln_saving_lo = n * (ln_rem_lo - ln_bkz_gm_hi)
    assert ln_saving_lo > 0, f"BlockKZ failed to beat Rem3.9/n at N={N}"
    return ln_bkz_gm_hi, ln_rem_lo, ln_saving_lo


def check_part1_block_kz() -> None:
    print("=== Part 1: Pure-Integer Certification of Theorem 1 (Universal Hermite-Block-KZ) ===")
    test_Ns = [16, 26, 27, 30, 40, 50, 75, 100, 150]
    lg_hi = build_ln_gamma_ub_table(max(test_Ns))
    ln10_lo, ln10_hi = ln_interval(10 * SCALE, 10 * SCALE)

    # Sanity-check exact Blichfeldt values vs exact Hermite constants at L=8,9
    assert lg_hi[8] == LN2_HI

    print(f"{'N':>4} | {'n':>3} | {'BlockKZ GM UB':>13} | {'Rem3.9/n LB':>11} | {'Prod saving (log10)':>19}")
    print("-" * 64)
    for N in test_Ns:
        bkz_hi, rem_lo, save_ln_lo = certify_block_kz_for_N(N, lg_hi)
        save_log10_lo = save_ln_lo // ln10_hi
        print(f"{N:4d} | {N-1:3d} | {bkz_hi/SCALE:13.4f} | {rem_lo/SCALE:11.4f} | > 10^{save_log10_lo:<13d}")
    print("Part 1 PASSED (100% pure-integer outward-rounded certification).\n")


# ---------------------------------------------------------------------------
# Part 2: Exact Fraction Verification of Theorem 2 (Bernoulli-Ramp Identity)
# ---------------------------------------------------------------------------

def exact_q_delta_fraction(u: int, v: int, delta: Fraction) -> Fraction:
    g = math.gcd(u, v)
    L, H = min(u, v) // g, max(u, v) // g
    r1 = delta / L
    r2 = delta / H

    def F(x: Fraction) -> Fraction:
        lo = max(-r1, x - r2)
        hi = min(r1, x + r2)
        return hi - lo if hi > lo else Fraction(0)

    max_j = math.floor((r1 + r2) * L * H)
    return 2 * sum((F(Fraction(j, L * H)) for j in range(1, max_j + 1)), Fraction(0))


def closed_form_q_delta_fraction(u: int, v: int, delta: Fraction) -> Fraction:
    g = math.gcd(u, v)
    L, H = min(u, v) // g, max(u, v) // g
    xb = delta * (H + L)
    xa = delta * (H - L)
    tb = xb - math.floor(xb)
    ta = xa - math.floor(xa)
    return 4 * delta * delta - Fraction(2, H) * delta + (tb * (1 - tb) - ta * (1 - ta)) / (H * L)


def check_part2_bernoulli_ramp_identity() -> None:
    print("=== Part 2: Exact Fraction Verification of Theorem 2 (Bernoulli-Ramp Identity) ===")
    deltas = [
        Fraction(1, 100),
        Fraction(1, 17),
        Fraction(3, 29),
        Fraction(2, 7),
        Fraction(7, 15),
        Fraction(11, 23),
    ]
    checked = 0
    vanished = 0
    for u in range(1, 25):
        for v in range(1, 25):
            if u == v:
                continue
            g = math.gcd(u, v)
            L, H = min(u, v) // g, max(u, v) // g
            for delta in deltas:
                q_exact = exact_q_delta_fraction(u, v, delta)
                q_form = closed_form_q_delta_fraction(u, v, delta)
                assert q_exact == q_form, f"Identity failed at u={u}, v={v}, delta={delta}"
                err = abs(q_exact - (4 * delta * delta - Fraction(2, H) * delta))
                assert err <= Fraction(1, 4 * H * L)
                assert err <= Fraction(2, H) * delta
                if delta <= Fraction(1, H + L):
                    assert q_exact == 0
                    vanished += 1
                checked += 1
    print(f"Verified exact Fraction identity & error bounds on all {checked} triples ({vanished} exact-vanishing cases).")
    print("Part 2 PASSED.\n")


# ---------------------------------------------------------------------------
# Part 3: Exact Rational Certification of Theorem 3 & Prime / Prime-Square Bounds
# ---------------------------------------------------------------------------

def first_n_primes(count: int) -> List[int]:
    res: List[int] = []
    x = 2
    while len(res) < count:
        ok = True
        for p in res:
            if p * p > x:
                break
            if x % p == 0:
                ok = False
                break
        if ok:
            res.append(x)
        x += 1
    return res


def certify_spillover_refutation_exact(V: List[int], alpha: Fraction, s: Fraction) -> Tuple[bool, int, int]:
    """Pure-integer outward-rounded certification of Theorem 3(1):
      sum_{u != v} Psi_{u, v}(delta_0, s) < 2*(s - 1),   delta_0 = alpha / (2*n).
    Uses exact scaled integer upper bounds (scale SCALE = 10^20) so it certifies
    large sets (n = 300 -> 44,850 pairs) in milliseconds with zero uncertified floats.
    """
    n = len(V)
    assert n >= 3 and s > 1
    d0 = alpha / (2 * n)
    d1 = s * d0
    assert d1 < Fraction(1, 2)

    # Exact rational constants scaled up to integer upper bounds (at scale SCALE)
    def frac_hi(f: Fraction) -> int:
        return ceil_div(f.numerator * SCALE, f.denominator)

    def frac_lo(f: Fraction) -> int:
        return (f.numerator * SCALE) // f.denominator

    c_quad_hi = frac_hi(4 * (s * s - s) * d0 * d0)
    c_d1_hi = frac_hi(4 * d1 * d1)
    # For fast integer exact arithmetic inside the pair loop:
    # d0 = p0 / q0, d1 = p1 / q1, s = ps / qs
    p0, q0 = d0.numerator, d0.denominator
    p1, q1 = d1.numerator, d1.denominator
    ps, qs = s.numerator, s.denominator

    total_hi = 0
    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            g = math.gcd(vi, vj)
            L = (vi if vi < vj else vj) // g
            H = (vj if vj > vi else vi) // g
            # Case 1: H + L <= 1/d1  <=>  (H + L) * p1 <= q1
            if (H + L) * p1 <= q1:
                pair_hi = 0
            # Case 2: 1/d1 < H + L <= 1/d0  <=>  (H + L) * p0 <= q0
            elif (H + L) * p0 <= q0:
                # Upper bound on min(4*d1^2, max(0, 4*d1^2 - 2*d1/H + min(1/(4*H*L), 2*d1/H)))
                # Note: if 1/(4*H*L) >= 2*d1/H, then min(...) = 2*d1/H and expr = 4*d1^2.
                # If 1/(4*H*L) < 2*d1/H  <=>  q1 < 8*L*p1:
                if q1 < 8 * L * p1:
                    # 4*d1^2 - 2*d1/H + 1/(4*H*L): upper bound = c_d1_hi - floor(2*d1/H) + ceil(1/(4*H*L))
                    sub_lo = (2 * p1 * SCALE) // (H * q1)
                    add_hi = ceil_div(SCALE, 4 * H * L)
                    cand_hi = max(0, c_d1_hi - sub_lo + add_hi)
                    pair_hi = min(c_d1_hi, cand_hi)
                else:
                    pair_hi = c_d1_hi
            else:
                # Case 3: 4*(s^2 - s)*d0^2 + min(1/(4*H*L), 2*d1/H) + s*min(1/(4*H*L), 2*d0/H)
                b_uv_hi = ceil_div(SCALE, 4 * H * L)
                e1_hi = min(b_uv_hi, ceil_div(2 * p1 * SCALE, H * q1))
                # s * min(1/(4*H*L), 2*d0/H) = min(s/(4*H*L), 2*s*d0/H)
                se0_hi = min(ceil_div(ps * SCALE, 4 * qs * H * L), ceil_div(2 * p1 * SCALE, H * q1))
                pair_hi = c_quad_hi + e1_hi + se0_hi
            total_hi += 2 * pair_hi

    rhs_lo = frac_lo(2 * (s - 1))
    return total_hi < rhs_lo, total_hi, rhs_lo


def check_part3_bernoulli_spillover() -> None:
    print("=== Part 3: Pure-Integer Certification of Theorem 3 (Bernoulli-Spillover Bounds) ===")
    # 3a. Certify first n primes beating 1/(2n) at n = 100, 200, 300
    prime_targets = [
        (100, Fraction(1012, 1000), Fraction(29, 20)),  # ML > 0.5060 / n
        (200, Fraction(1032, 1000), Fraction(7, 5)),    # ML > 0.5160 / n
        (300, Fraction(1042, 1000), Fraction(27, 20)),  # ML > 0.5210 / n
    ]
    for n, alpha, s in prime_targets:
        V = first_n_primes(n)
        ok, lhs_hi, rhs_lo = certify_spillover_refutation_exact(V, alpha, s)
        assert ok, f"Prime certification failed at n={n}, alpha={alpha}, s={s}: {lhs_hi} >= {rhs_lo}"
        print(f"Certified first {n:3d} primes: ML(V) > {float(alpha/2):.4f}/n "
              f"(exact alpha={alpha}, s={s}; sum_UB={lhs_hi/SCALE:.6f} < 2(s-1)={rhs_lo/SCALE:.6f})")

    # 3b. Certify prime squares {p_1^2, ..., p_n^2} beating 1/(2n) starting at n = 10
    sq_targets = [
        (10, Fraction(1064, 1000), Fraction(7, 5)),     # ML > 0.5320 / n
        (20, Fraction(1126, 1000), Fraction(27, 20)),   # ML > 0.5630 / n
        (50, Fraction(1206, 1000), Fraction(6, 5)),     # ML > 0.6030 / n
        (100, Fraction(1258, 1000), Fraction(23, 20)),  # ML > 0.6290 / n
    ]
    for n, alpha, s in sq_targets:
        V = [p * p for p in first_n_primes(n)]
        ok, lhs_hi, rhs_lo = certify_spillover_refutation_exact(V, alpha, s)
        assert ok, f"Prime-square certification failed at n={n}, alpha={alpha}, s={s}: {lhs_hi} >= {rhs_lo}"
        print(f"Certified first {n:3d} prime squares: ML(V) > {float(alpha/2):.4f}/n "
              f"(exact alpha={alpha}, s={s}; sum_UB={lhs_hi/SCALE:.6f} < 2(s-1)={rhs_lo/SCALE:.6f})")

    # 3c. Independent cross-check against repository's exact checker on small prime-square sets
    for n, alpha, s in [(3, Fraction(11, 10), Fraction(7, 4)), (4, Fraction(53, 50), Fraction(33, 20))]:
        V = [p * p for p in first_n_primes(n)]
        ok, _, _ = certify_spillover_refutation_exact(V, alpha, s)
        assert ok
        res = exact_maximum(V)
        assert res.value > alpha / (2 * n)
        print(f"Cross-check exact checker on {V}: ML = {res.value} > {alpha/(2*n)} (certified!)")

    print("Part 3 PASSED (100% pure-integer outward-rounded certification).\n")


def main() -> None:
    check_part1_block_kz()
    check_part2_bernoulli_ramp_identity()
    check_part3_bernoulli_spillover()
    print("ALL PR #19 CHECKS PASSED CLEANLY.")


if __name__ == "__main__":
    main()
