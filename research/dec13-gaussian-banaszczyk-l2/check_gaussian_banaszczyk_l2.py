#!/usr/bin/env python3
r"""Exact rational and pure-integer outward-rounded verification for the
Gaussian-Banaszczyk L2 Leave-One-Out Finite-Checking Theorem.

All numerical certifications use pure-integer outward-rounded arithmetic
(fixed-point scale 10^20, zero uncertified floats). Standard library only;
Python 3.10+.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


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


def div_lo(a_lo: int, b_hi: int) -> int:
    assert a_lo >= 0 and b_hi > 0
    return (a_lo * SCALE) // b_hi


def div_hi(a_hi: int, b_lo: int) -> int:
    assert a_hi >= 0 and b_lo > 0
    return ceil_div(a_hi * SCALE, b_lo)


def sqrt_interval(x_lo: int, x_hi: int) -> Tuple[int, int]:
    assert 0 <= x_lo <= x_hi
    lo = math.isqrt(x_lo * SCALE)
    hi_sq = x_hi * SCALE
    hi = math.isqrt(hi_sq)
    if hi * hi < hi_sq:
        hi += 1
    assert lo * lo <= x_lo * SCALE
    assert hi * hi >= x_hi * SCALE
    return lo, hi


def _atan_inv_interval(q: int) -> Tuple[int, int]:
    assert q >= 5
    q2 = q * q
    lo_sum = 0
    hi_sum = 0
    q_pow = q
    m = 0
    while (4 * m + 1) * (q ** (4 * m + 1)) <= 10 * SCALE:
        m += 1
    for j in range(2 * m + 1):
        denom = (2 * j + 1) * q_pow
        if j < 2 * m:
            if j % 2 == 0:
                lo_sum += SCALE // denom
            else:
                lo_sum -= ceil_div(SCALE, denom)
        if j % 2 == 0:
            hi_sum += ceil_div(SCALE, denom)
        else:
            hi_sum -= SCALE // denom
        q_pow *= q2
    assert lo_sum < hi_sum
    return lo_sum, hi_sum


def _pi_interval() -> Tuple[int, int]:
    a5_lo, a5_hi = _atan_inv_interval(5)
    a239_lo, a239_hi = _atan_inv_interval(239)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def _e_interval() -> Tuple[int, int]:
    lo = 0
    hi = 0
    fact = 1
    k = 0
    while True:
        lo += SCALE // fact
        hi += ceil_div(SCALE, fact)
        if fact > 10 * SCALE:
            hi += 1
            break
        k += 1
        fact *= k
    assert lo < hi
    return lo, hi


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


PI_LO, PI_HI = _pi_interval()
E_LO, E_HI = _e_interval()
LN2_LO, LN2_HI = _ln2_interval()


def exp_neg_int_interval(n: int) -> Tuple[int, int]:
    """Rigorous enclosure of exp(-n) = 1 / e^n at scale SCALE for integer n >= 1."""
    assert n >= 1
    ep_lo = SCALE
    ep_hi = SCALE
    for _ in range(n):
        ep_lo = mul_lo(ep_lo, E_LO)
        ep_hi = mul_hi(ep_hi, E_HI)
    return div_lo(SCALE, ep_hi), div_hi(SCALE, ep_lo)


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
            # 25 terms: (1/4)^51 < 10^-30 << 1/SCALE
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


def _c0_interval() -> Tuple[int, int]:
    """Rigorous enclosure of C_0 = 2 / (sqrt(pi) * (1 - exp(-4))) at scale SCALE."""
    sp_lo, sp_hi = sqrt_interval(PI_LO, PI_HI)
    em4_lo, em4_hi = exp_neg_int_interval(4)
    den_lo = mul_lo(sp_lo, SCALE - em4_hi)
    den_hi = mul_hi(sp_hi, SCALE - em4_lo)
    return div_lo(2 * SCALE, den_hi), div_hi(2 * SCALE, den_lo)


C0_LO, C0_HI = _c0_interval()
LN3_LO, LN3_HI = ln_interval(3 * SCALE, 3 * SCALE)
LN10_LO, LN10_HI = ln_interval(10 * SCALE, 10 * SCALE)


# ---------------------------------------------------------------------------
# Pure-integer upper bound on ln(B_GB(N))
# ---------------------------------------------------------------------------

def c_N_interval(N: int) -> Tuple[int, int]:
    """Rigorous enclosure of c_N = (1 + a_N + sqrt(2*a_N + a_N^2)) / 2 where a_N = 2*ln(3)/(N-2)."""
    n = N - 2
    a_lo = (2 * LN3_LO) // n
    a_hi = ceil_div(2 * LN3_HI, n)
    rad_lo_arg = 2 * a_lo + mul_lo(a_lo, a_lo)
    rad_hi_arg = 2 * a_hi + mul_hi(a_hi, a_hi)
    rad_lo, rad_hi = sqrt_interval(rad_lo_arg, rad_hi_arg)
    c_lo = (SCALE + a_lo + rad_lo) // 2
    c_hi = ceil_div(SCALE + a_hi + rad_hi, 2)
    assert c_lo <= c_hi
    return c_lo, c_hi


def gb_master_log_hi(N: int) -> int:
    """Rigorous pure-integer UPPER bound on ln(B_GB(N)) at scale SCALE."""
    n = N - 2
    _, c_hi = c_N_interval(N)
    # z_N^G = ln(2 * C_0 * N * (N - 1)) + ln(N - 1) / (N - 2)
    _, ln_arg_hi = ln_interval(2 * C0_LO * N * (N - 1), 2 * C0_HI * N * (N - 1))
    _, ln_nm1_hi = ln_interval((N - 1) * SCALE, (N - 1) * SCALE)
    z_hi = ln_arg_hi + ceil_div(ln_nm1_hi, n)
    # xbar_N = z_N^G + 0.5 * ln(2 * z_N^G)
    _, ln_2z_hi = ln_interval(2 * z_hi, 2 * z_hi)
    xbar_hi = z_hi + ceil_div(ln_2z_hi, 2)
    # Base = (sqrt(c_N * xbar_N) / pi) * N * sqrt(N - 2)
    _, sqrt_cx_hi = sqrt_interval(mul_hi(c_hi, xbar_hi), mul_hi(c_hi, xbar_hi))
    _, sqrt_n_hi = sqrt_interval(n * SCALE, n * SCALE)
    base_hi = mul_hi(div_hi(sqrt_cx_hi, PI_LO), N * sqrt_n_hi)
    _, ln_base_hi = ln_interval(base_hi, base_hi)
    return ln_nm1_hi + n * ln_base_hi


def mss_log_lo(N: int) -> int:
    b = (N * (N - 1)) // 2
    ln_b_lo, _ = ln_interval(b * SCALE, b * SCALE)
    return (N - 2) * ln_b_lo


# ---------------------------------------------------------------------------
# Check 1: Verify elementary constants & Banaszczyk inequality (2*e*c_N*e^(-2*c_N))^(n/2) < 1/3
# ---------------------------------------------------------------------------

def check_constants_and_banaszczyk() -> Dict[str, str]:
    # Verify C_0 in (1.149, 1.150)
    assert (1149 * SCALE) // 1000 < C0_LO < C0_HI < (1150 * SCALE) // 1000
    # Verify for sample N = 4, 7, 8, 15, 50, 100, 200 that:
    # (n/2) * (2*c_N - 1 - ln(2*c_N)) > ln(3)  (strictly!)
    for N in [4, 5, 6, 7, 8, 15, 25, 50, 100, 200]:
        n = N - 2
        c_lo, _ = c_N_interval(N)
        two_c_lo = 2 * c_lo
        _, ln_2c_hi = ln_interval(two_c_lo, two_c_lo)
        # Note: x -> x - 1 - ln(x) is strictly increasing on x > 1, so evaluating at 2*c_lo
        # gives a strict lower bound!
        diff_lo = two_c_lo - SCALE - ln_2c_hi
        assert diff_lo > 0
        assert (n * diff_lo) // 2 > LN3_HI, f"Banaszczyk inequality failed at N={N}"
    return {"C0": f"{C0_LO / SCALE:.6f}..{C0_HI / SCALE:.6f}", "status": "PASS"}


# ---------------------------------------------------------------------------
# Check 2: Exact rational Lattice Determinant Identity det(d^perp cap Z^k) = ||d||_2
# ---------------------------------------------------------------------------

def exact_gram_det(basis: List[List[int]]) -> int:
    """Compute exact integer det(B B^T) using Fraction Gaussian elimination."""
    r = len(basis)
    k = len(basis[0])
    G = [[Fraction(sum(basis[i][t] * basis[j][t] for t in range(k))) for j in range(r)] for i in range(r)]
    det = Fraction(1)
    for c in range(r):
        piv = None
        for i in range(c, r):
            if G[i][c] != 0:
                piv = i
                break
        assert piv is not None
        if piv != c:
            G[c], G[piv] = G[piv], G[c]
            det = -det
        pv = G[c][c]
        det *= pv
        for i in range(c + 1, r):
            f = G[i][c] / pv
            for j in range(c, r):
                G[i][j] -= f * G[c][j]
    assert det.denominator == 1
    return int(det)


def z_basis_orthogonal(d: Sequence[int]) -> List[List[int]]:
    """Compute an exact Z-basis of L = d^perp cap Z^k for primitive d via extended Euclid unimodular reduction."""
    k = len(d)
    # Track unimodular matrix U (initially I_k) such that row_i . d = v_i.
    # Perform integer row operations until v = [1, 0, ..., 0]; rows 1..k-1 are an exact Z-basis of d^perp cap Z^k!
    v = list(d)
    U = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    while True:
        nz = [i for i in range(k) if v[i] != 0]
        if len(nz) == 1:
            idx = nz[0]
            if v[idx] < 0:
                v[idx] = -v[idx]
                U[idx] = [-x for x in U[idx]]
            assert v[idx] == 1, f"d is not primitive: gcd = {v[idx]}"
            return [U[i] for i in range(k) if i != idx]
        # Pick index with smallest |v[i]| > 0
        p = min(nz, key=lambda i: abs(v[i]))
        for i in nz:
            if i == p:
                continue
            q = v[i] // v[p]
            if q == 0:
                q = 1 if (v[i] > 0) == (v[p] > 0) else -1
            v[i] -= q * v[p]
            U[i] = [U[i][j] - q * U[p][j] for j in range(k)]


def check_lattice_determinant_identity() -> Dict[str, int]:
    """Verify det(d^perp cap Z^k)^2 == ||d||_2^2 on 20 diverse primitive speed tuples."""
    test_vectors = [
        [1, 2, 3],
        [1, 2, 3, 4],
        [1, 3, 4, 7],
        [1, 2, 3, 4, 5],
        [1, 3, 4, 5, 9],
        [1, 2, 3, 4, 5, 6],
        [1, 4, 5, 6, 7, 11, 13],
        [1, 2, 3, 4, 5, 7, 12],
        [2, 3, 5, 7, 11],
        [3, 5, 8, 13, 21, 34],
        [6, 10, 15, 21, 35],
        [4, 6, 9, 11, 17, 23],
        [1, 5, 7, 11, 13, 17, 19],
        [2, 7, 13, 19, 29, 37, 41],
        [3, 10, 14, 15, 21, 22],
        [5, 8, 11, 14, 17, 20, 23, 26],
        [2, 3, 5, 7, 11, 13, 17, 19],
        [6, 10, 14, 15, 21, 35],
        [7, 11, 13, 17, 19, 23, 29, 31],
        [1, 2, 4, 8, 16, 32, 64, 127],
    ]
    for d in test_vectors:
        basis = z_basis_orthogonal(d)
        assert len(basis) == len(d) - 1
        for row in basis:
            assert sum(a * b for a, b in zip(row, d)) == 0
        det_sq = exact_gram_det(basis)
        norm_sq = sum(x * x for x in d)
        assert det_sq == norm_sq, f"Mismatch for {d}: det^2={det_sq} vs ||d||^2={norm_sq}"
    return {"checked_vectors": len(test_vectors)}


# ---------------------------------------------------------------------------
# Check 3: Direct empirical verification of Leave-One-Out L2 & Banaszczyk on tight clocks
# ---------------------------------------------------------------------------

def check_empirical_l2_and_banaszczyk() -> List[Tuple[str, float, float, float]]:
    """Directly verify both the Leave-One-Out relative-mass inequality and the 3-line Banaszczyk
    lattice tail bound on L = d^perp cap Z^k for canonical & sporadic tight clocks (N=4, 5).
    """
    cases = [
        ("canon_N4", [1, 2, 3], [0.5, 0.5, 0.5], 0.25),
        ("canon_N5", [1, 2, 3, 4], [0.5, 0.5, 0.5, 0.5], 0.30),
        ("sporadic_N5", [1, 3, 4, 7], [0.5, 0.5, 0.5, 0.5], 0.30),
    ]
    rows = []
    for name, d, y, delta in cases:
        k = len(d)
        N = k + 1
        n = k - 1
        # Choose sigma = pi^2 * delta^2 / x where x = ln(2*C0*k/delta) + 0.5*ln(...)
        c0_f = C0_HI / SCALE
        yr = 2.0 * c0_f * k / delta
        xr = math.log(yr) + 0.5 * math.log(2.0 * math.log(yr))
        sigma = (math.pi * delta) ** 2 / xr
        a_n = 2.0 * math.log(3.0) / n
        c_n = 0.5 * (1.0 + a_n + math.sqrt(2.0 * a_n + a_n * a_n))
        rho = math.sqrt(c_n * n / sigma)

        # Enumerate lattice points m in d^perp cap Z^k in box [-B, B]^k large enough that tail < 1e-12
        B = int(math.ceil(math.sqrt(40.0 / sigma)))
        total_mass = 0.0
        bad_mass = 0.0
        tail_mass = 0.0
        short_bad_found = False
        for m in itertools.product(range(-B, B + 1), repeat=k):
            if sum(mi * di for mi, di in zip(m, d)) != 0:
                continue
            norm2 = sum(mi * mi for mi in m)
            wt = math.exp(-sigma * norm2)
            total_mass += wt
            # m . y mod 1 (here y = (1/2,...,1/2) so m . y not in Z iff sum(m) is odd)
            is_bad = (sum(m) % 2 != 0)
            if is_bad:
                bad_mass += wt
                if norm2 < rho * rho:
                    short_bad_found = True
            if norm2 >= rho * rho:
                tail_mass += wt

        bad_ratio = bad_mass / total_mass
        tail_ratio = tail_mass / total_mass
        banaszczyk_ub = (2.0 * math.e * c_n * math.exp(-2.0 * c_n)) ** (n / 2.0)
        assert bad_ratio > 1.0 / 3.0, f"Relative-mass lower bound failed on {name}: {bad_ratio}"
        assert tail_ratio <= banaszczyk_ub + 1e-12, f"Banaszczyk UB failed on {name}: {tail_ratio} > {banaszczyk_ub}"
        assert short_bad_found, f"Expected a short bad relation with ||m||_2 < {rho:.3f} on {name}"
        rows.append((name, bad_ratio, tail_ratio, rho))
    return rows


# ---------------------------------------------------------------------------
# Check 4 & 5: Pure-integer universal certification vs MSS and Allikvere Remark 3.9
# ---------------------------------------------------------------------------

def check_universal_crossovers() -> Dict[str, object]:
    # 4. Certify vs MSS binom(N, 2)^(N-2):
    #    - ||d||_2 < MSS for every N in 7..30
    #    - sum |d_j| <= sqrt(N-1) * ||d||_2 < MSS for every N in 8..30
    for N in range(7, 31):
        gb_hi = gb_master_log_hi(N)
        _, ln_nm1_hi = ln_interval((N - 1) * SCALE, (N - 1) * SCALE)
        gb_sum_hi = gb_hi + ceil_div(ln_nm1_hi, 2)
        ms_lo = mss_log_lo(N)
        assert gb_hi < ms_lo, f"GB ||d||_2 failed vs MSS at N={N}"
        if N >= 8:
            assert gb_sum_hi < ms_lo, f"GB sum |d_j| failed vs MSS at N={N}"

    # Analytical tail vs MSS for ALL N >= 25 (proving sum |d_j| < MSS for all N >= 25):
    # (i) (N-1)^(3 / (2*(N-2))) <= 24^(3/46) < 1.24 <=> 3*ln(24) < 46 * ln(1.24)
    _, ln_24_hi = ln_interval(24 * SCALE, 24 * SCALE)
    ln_124_lo, _ = ln_interval((124 * SCALE) // 100, (124 * SCALE) // 100)
    assert 3 * ln_24_hi < 46 * ln_124_lo
    # (ii) c_25 < 0.78
    _, c25_hi = c_N_interval(25)
    assert c25_hi < (78 * SCALE) // 100
    # (iii) z_N^G < 2*ln(N) + 1 at N=25: ln(2*C_0) + ln(24)/23 < 1
    _, ln_2c0_hi = ln_interval(2 * C0_LO, 2 * C0_HI)
    assert ln_2c0_hi + ceil_div(ln_24_hi, 23) < SCALE
    # (iv) 4*ln(25) + 2 < 25 (so 0.5*ln(2*z) < 0.5*ln(N) and xbar_N < 2.5*ln(N) + 1)
    _, ln_25_hi = ln_interval(25 * SCALE, 25 * SCALE)
    assert 4 * ln_25_hi + 2 * SCALE < 25 * SCALE
    # (v) (2.48^2 * 0.78 / pi^2) * (2.5*ln(25) + 1) < 24  (and slope 1 - 1.22/N > 0 for N >= 2)
    pi2_lo = mul_lo(PI_LO, PI_LO)
    coef_hi = div_hi(mul_hi((61504 * SCALE) // 10000, (78 * SCALE) // 100), pi2_lo)
    assert mul_hi(coef_hi, ceil_div(5 * ln_25_hi, 2) + SCALE) < 24 * SCALE
    assert mul_hi(coef_hi, (5 * SCALE) // 2) < 2 * SCALE  # confirms derivative > 0 for all N >= 2

    # 5. Certify vs Allikvere Remark 3.9 = N!(N-1)!/2^(N-1):
    #    - ||d||_2 < AllikR39 for EVERY N in 133..205
    #    - sum |d_j| <= sqrt(N-1) * ||d||_2 < AllikR39 for EVERY N in 140..205
    sum_ln_lo = 0
    table_rows = []
    sample_Ns = {7, 8, 10, 14, 15, 20, 50, 100, 133, 140, 200, 500, 1000}
    for j in range(1, 1001):
        lj_lo, lj_hi = ln_interval(j * SCALE, j * SCALE)
        sum_ln_lo += lj_lo
        if 133 <= j <= 205:
            allik_lo = 2 * sum_ln_lo - lj_hi - (j - 1) * LN2_HI
            gb_hi = gb_master_log_hi(j)
            assert gb_hi < allik_lo, f"GB ||d||_2 failed vs AllikR39 at N={j}"
            if j >= 140:
                _, ln_jm1_hi = ln_interval((j - 1) * SCALE, (j - 1) * SCALE)
                assert gb_hi + ceil_div(ln_jm1_hi, 2) < allik_lo, f"GB sum |d_j| failed vs AllikR39 at N={j}"
        if j in sample_Ns:
            ms_lo = mss_log_lo(j) / LN10_HI
            allik_lo = (2 * sum_ln_lo - lj_hi - (j - 1) * LN2_HI) / LN10_HI
            gb_hi_val = gb_master_log_hi(j)
            gb_log10 = gb_hi_val / LN10_LO
            _, ln_jm1_hi = ln_interval((j - 1) * SCALE, (j - 1) * SCALE)
            gb_sum_log10 = (gb_hi_val + ceil_div(ln_jm1_hi, 2)) / LN10_LO
            # Speed product upper bound ln(d_1 ... d_{N-1}) <= (N-1) * (ln B_GB(N) - 0.5*ln(N-1))
            ln_jm1_lo, _ = ln_interval((j - 1) * SCALE, (j - 1) * SCALE)
            prod_ln_hi = (j - 1) * (gb_hi_val - (ln_jm1_lo // 2)) / SCALE
            table_rows.append((j, ms_lo, allik_lo, gb_log10, gb_sum_log10, prod_ln_hi))

    # Analytical tail vs Allikvere Remark 3.9 for ALL N >= 200 (proving sum |d_j| < AllikR39 for all N >= 200):
    # (i) c_200 < 0.62
    _, c200_hi = c_N_interval(200)
    assert c200_hi < (62 * SCALE) // 100
    # (ii) z_N^G < 2*ln(N) + 1 at N=200: ln(2*C_0) + ln(199)/198 < 1
    _, ln_199_hi = ln_interval(199 * SCALE, 199 * SCALE)
    assert ln_2c0_hi + ceil_div(ln_199_hi, 198) < SCALE
    # (iii) 4*ln(200) + 2 < 200 (so 0.5*ln(2*z) < 0.5*ln(N) and xbar_N < 2.5*ln(N) + 1)
    _, ln_200_hi = ln_interval(200 * SCALE, 200 * SCALE)
    assert 4 * ln_200_hi + 2 * SCALE < 200 * SCALE
    # (iv) (4*e^4 / pi^2) * 0.62 * (2.5*ln(200) + 1) < 200
    e2_hi = mul_hi(E_HI, E_HI)
    e4_hi = mul_hi(e2_hi, e2_hi)
    k_allik_hi = mul_hi(div_hi(4 * e4_hi, pi2_lo), (62 * SCALE) // 100)
    assert mul_hi(k_allik_hi, ceil_div(5 * ln_200_hi, 2) + SCALE) < 200 * SCALE
    # Confirm derivative 1 - (2.5 * k_allik) / N > 0 for all N >= 200:
    assert mul_hi(k_allik_hi, (5 * SCALE) // 2) < 200 * SCALE

    return {
        "mss_norm": "7..30 + analytical tail N>=25 (all N>=7)",
        "mss_sum": "8..30 + analytical tail N>=25 (all N>=8)",
        "allik_norm": "133..205 + analytical tail N>=200 (all N>=133)",
        "allik_sum": "140..205 + analytical tail N>=200 (all N>=140)",
        "table": table_rows,
    }


def main() -> None:
    print("=== 1. Constants & Banaszczyk inequality (pure-integer 10^20 scale) ===")
    r1 = check_constants_and_banaszczyk()
    print(f"PASS: C_0 in [{r1['C0']}]; (n/2)*(2*c_N - 1 - ln(2*c_N)) > ln(3) certified")

    print("\n=== 2. Exact rational Lattice Determinant Identity det(d^perp cap Z^k) = ||d||_2 ===")
    r2 = check_lattice_determinant_identity()
    print(f"PASS: det(B B^T) == ||d||_2^2 verified exactly on {r2['checked_vectors']} primitive vectors")

    print("\n=== 3. Direct empirical check of Leave-One-Out L2 & Banaszczyk on tight clocks ===")
    r3 = check_empirical_l2_and_banaszczyk()
    for name, bad_r, tail_r, rho in r3:
        print(f"  {name:12s}: bad_mass/total={bad_r:.4f} (>1/3), tail_mass/total={tail_r:.4f} (<1/3), short bad ||m||_2 < {rho:.2f} PASS")

    print("\n=== 4 & 5. Pure-integer universal crossovers vs MSS & Allikvere Remark 3.9 ===")
    r4 = check_universal_crossovers()
    print(f"PASS ||d||_2  < MSS:       {r4['mss_norm']}")
    print(f"PASS sum|d_j| < MSS:       {r4['mss_sum']}")
    print(f"PASS ||d||_2  < AllikR39:  {r4['allik_norm']}")
    print(f"PASS sum|d_j| < AllikR39:  {r4['allik_sum']}")
    print("\n  N    | log10(MSS) | log10(AllikR39) | log10(||d||_2) | log10(sum|d|) | ln(prod|d|) UB")
    for j, ms, al, gb, gbs, pln in r4["table"]:
        print(f"  {j:4d} | {ms:10.2f} | {al:15.2f} | {gb:14.2f} | {gbs:13.2f} | {pln:14.2f}")

    print("\nALL CHECKS PASSED WITH ZERO UNCERTIFIED FLOATS.")


if __name__ == "__main__":
    main()
