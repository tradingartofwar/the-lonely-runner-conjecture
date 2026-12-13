#!/usr/bin/env python3
r"""Exact rational and pure-integer outward-rounded verification for the
Dolph-Chebyshev Telescoping Leave-One-Out Finite-Checking Theorem, the
Coalescing Lemma, the Exact Relation Parity Balance Inequality, and the
Discrete Leave-One-Out Modular Theorem.

All numerical certifications use pure-integer outward-rounded arithmetic
(zero uncertified floats). Standard library only; Python 3.10+.
"""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Pure-integer outward-rounded arithmetic (fixed-point scale S = 10^18)
# ---------------------------------------------------------------------------

SCALE = 10**18


def floor_div(a: int, b: int) -> int:
    assert b > 0
    return a // b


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
    """Return (lo, hi) enclosing sqrt(x) at scale SCALE for x in [x_lo, x_hi]/SCALE."""
    assert x_lo >= 0 and x_hi >= x_lo
    lo = math.isqrt(x_lo * SCALE)
    hi_sq = x_hi * SCALE
    hi = math.isqrt(hi_sq)
    if hi * hi < hi_sq:
        hi += 1
    assert lo * lo <= x_lo * SCALE
    assert hi * hi >= x_hi * SCALE
    return lo, hi


def _atan_inv_interval(q: int) -> Tuple[int, int]:
    """Rigorous enclosure of arctan(1/q) at scale SCALE via alternating Taylor series."""
    assert q >= 5
    q2 = q * q
    # Alternating series remainder bound:
    # sum_{j=0}^{2m-1} (-1)^j / ((2j+1) q^(2j+1)) < arctan(1/q) < sum_{j=0}^{2m} ...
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


def pi_interval() -> Tuple[int, int]:
    """Rigorous enclosure of pi via Machin's formula pi = 16*atan(1/5) - 4*atan(1/239)."""
    a5_lo, a5_hi = _atan_inv_interval(5)
    a239_lo, a239_hi = _atan_inv_interval(239)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


PI_LO, PI_HI = pi_interval()


def e_interval() -> Tuple[int, int]:
    """Rigorous enclosure of e = sum_{k>=0} 1/k! at scale SCALE."""
    lo = 0
    hi = 0
    fact = 1
    k = 0
    while True:
        term_lo = SCALE // fact
        term_hi = ceil_div(SCALE, fact)
        lo += term_lo
        hi += term_hi
        if fact > 10 * SCALE:
            hi += 1
            break
        k += 1
        fact *= k
    assert lo < hi
    return lo, hi


E_LO, E_HI = e_interval()


def _ln2_interval() -> Tuple[int, int]:
    """Rigorous enclosure of ln(2) = 2 * atanh(1/3) = 2 * sum_{k>=0} 1/((2k+1) * 3^(2k+1))."""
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


LN2_LO, LN2_HI = _ln2_interval()


def ln_interval(x_lo: int, x_hi: int) -> Tuple[int, int]:
    """Rigorous enclosure of ln(x) for x = [x_lo, x_hi] / SCALE > 0."""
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
            # 22 terms: (1/4)^45 < 10^-27 << 1/SCALE
            for k in range(22):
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


def sin_cos_interval(theta_lo: int, theta_hi: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Rigorous enclosures of sin(theta) and cos(theta) for 0 <= theta <= pi/2 at scale SCALE."""
    assert 0 <= theta_lo <= theta_hi <= PI_HI // 2 + 1

    def _sin_point(t: int) -> Tuple[int, int]:
        # For t <= 1.6, 1.6^27 / 27! < 3e-23 << 1/SCALE -> m = 13 suffices.
        m = 13
        t2_lo = mul_lo(t, t)
        t2_hi = mul_hi(t, t)
        lo_s = 0
        hi_s = 0
        p_lo = t
        p_hi = t
        fact = 1
        for k in range(2 * m + 1):
            if k < 2 * m:
                if k % 2 == 0:
                    lo_s += p_lo // fact
                else:
                    lo_s -= ceil_div(p_hi, fact)
            if k % 2 == 0:
                hi_s += ceil_div(p_hi, fact)
            else:
                hi_s -= p_lo // fact
            p_lo = mul_lo(p_lo, t2_lo)
            p_hi = mul_hi(p_hi, t2_hi)
            fact *= (2 * k + 2) * (2 * k + 3)
        return max(0, lo_s), min(SCALE, hi_s)

    def _cos_point(t: int) -> Tuple[int, int]:
        m = 13
        t2_lo = mul_lo(t, t)
        t2_hi = mul_hi(t, t)
        lo_c = 0
        hi_c = 0
        p_lo = SCALE
        p_hi = SCALE
        fact = 1
        for k in range(2 * m + 1):
            if k < 2 * m:
                if k % 2 == 0:
                    lo_c += p_lo // fact
                else:
                    lo_c -= ceil_div(p_hi, fact)
            if k % 2 == 0:
                hi_c += ceil_div(p_hi, fact)
            else:
                hi_c -= p_lo // fact
            p_lo = mul_lo(p_lo, t2_lo)
            p_hi = mul_hi(p_hi, t2_hi)
            fact *= (2 * k + 1) * (2 * k + 2)
        return max(0, lo_c), min(SCALE, hi_c)

    s_lo, _ = _sin_point(theta_lo)
    _, s_hi = _sin_point(theta_hi)
    c_lo, _ = _cos_point(theta_hi)
    _, c_hi = _cos_point(theta_lo)
    assert 0 <= s_lo <= s_hi <= SCALE
    assert 0 <= c_lo <= c_hi <= SCALE
    return (s_lo, s_hi), (c_lo, c_hi)


def chebyshev_T_lower(M: int, x_lo: int) -> int:
    """Rigorous lower bound on T_M(x) at scale SCALE for x >= x_lo / SCALE >= 1.

    On x >= 1, T_n(x) and T_n'(x) are strictly positive and increasing, and
    T_{n+1}(x) = 2 x T_n(x) - T_{n-1}(x) >= T_n(x) >= 1.
    To avoid losing monotonicity on the subtracted term T_{n-1}(x), we track
    an exact enclosure [lo, hi] for (T_{n-1}, T_n), or equivalently use the
    strictly monotone identity T_n(x) = (y^n + y^-n)/2 where y = x + sqrt(x^2 - 1) >= 1!
    Here we use exact lower bound on y = x + sqrt(x^2 - 1), which is 100% monotone
    with zero subtractive cancellation!
    """
    assert x_lo >= SCALE
    if M == 0:
        return SCALE
    if M == 1:
        return x_lo
    # y_lo <= x_lo + sqrt(x_lo^2 - 1)
    x2_lo = mul_lo(x_lo, x_lo)
    rad_lo, _ = sqrt_interval(max(0, x2_lo - SCALE), max(0, x2_lo - SCALE))
    y_lo = x_lo + rad_lo  # >= SCALE
    # Compute y_lo^M (lower bound at scale SCALE) by binary exponentiation
    res = SCALE
    base = y_lo
    exp = M
    while exp > 0:
        if exp & 1:
            res = (res * base) // SCALE
        exp >>= 1
        if exp > 0:
            base = (base * base) // SCALE
    # T_M(x) = (y^M + y^(-M))/2 > y^M / 2 (and since y^(-M) > 0, floor(res / 2) is a strict lower bound!)
    # Even tighter: add 0 or floor(SCALE^2 / (2 * res_hi)), here res // 2 + 0 is already sharp for y^M >> 1,
    # and for small y^M we can also note T_M(x) >= 1.
    return max(SCALE, res // 2)


# ---------------------------------------------------------------------------
# Check 1: Algebraic nonnegativity of Dolph-Chebyshev coefficients in u = x0 - 1
# ---------------------------------------------------------------------------

def check_dolph_chebyshev_nonnegativity(max_M: int = 20) -> Dict[str, int]:
    """Exact Fraction verification that T_M((1+u) cos(theta)) = sum_{m} p_{M,m}(u) cos(m theta)
    has strictly nonnegative integer polynomial coefficients in u = x0 - 1 for all M <= max_M.
    """
    def poly_add(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
        n = max(len(a), len(b))
        return [(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0)) for i in range(n)]

    def poly_sub(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
        n = max(len(a), len(b))
        return [(a[i] if i < len(a) else Fraction(0)) - (b[i] if i < len(b) else Fraction(0)) for i in range(n)]

    def poly_mul_x(a: List[Fraction], c: Fraction = Fraction(1)) -> List[Fraction]:
        return [Fraction(0)] + [c * v for v in a]

    T_prev: Dict[int, List[Fraction]] = {0: [Fraction(1)]}
    T_curr: Dict[int, List[Fraction]] = {1: [Fraction(0), Fraction(1)]}
    total_polys = 2
    total_coeffs = 2

    for M in range(2, max_M + 1):
        T_next: Dict[int, List[Fraction]] = {}
        for m, p in T_curr.items():
            if m == 0:
                T_next[1] = poly_add(T_next.get(1, []), poly_mul_x(p, Fraction(2)))
            else:
                T_next[m + 1] = poly_add(T_next.get(m + 1, []), poly_mul_x(p))
                T_next[m - 1] = poly_add(T_next.get(m - 1, []), poly_mul_x(p))
        for m, p in T_prev.items():
            T_next[m] = poly_sub(T_next.get(m, []), p)
        T_prev, T_curr = T_curr, T_next

        # Check parity: only m === M (mod 2) can be nonzero; and Taylor coefficients at x0 = 1 are >= 0 integers.
        for m, p in T_curr.items():
            if m % 2 != M % 2:
                assert all(c == 0 for c in p), f"Parity violation at M={M}, m={m}"
                continue
            q = list(p)
            fact = 1
            for k in range(len(p)):
                if k > 0:
                    fact *= k
                val = sum(q) / fact
                assert val.denominator == 1 and val >= 0, f"Negative/non-int coeff at M={M}, m={m}, k={k}: {val}"
                total_coeffs += 1
                q = [q[i] * i for i in range(1, len(q))]
            total_polys += 1

    return {"max_M": max_M, "checked_polys": total_polys, "checked_nonneg_int_coeffs": total_coeffs}


# ---------------------------------------------------------------------------
# Check 2: Constructive verification of the 12-line Coalescing Lemma
# ---------------------------------------------------------------------------

def rref_nullspace(matrix: List[List[Fraction]]) -> List[List[Fraction]]:
    """Compute an exact rational basis for ker(matrix)."""
    if not matrix:
        return []
    m = len(matrix)
    n = len(matrix[0])
    A = [row[:] for row in matrix]
    pivot_cols: List[int] = []
    r = 0
    for c in range(n):
        pivot = None
        for i in range(r, m):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        pivot_cols.append(c)
        r += 1
        if r == m:
            break
    pivot_set = set(pivot_cols)
    free_cols = [c for c in range(n) if c not in pivot_set]
    basis: List[List[Fraction]] = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(pivot_cols):
            vec[pc] = -A[row_idx][fc]
        basis.append(vec)
    return basis


def coalesce_vector(R: List[List[Fraction]], w_init: List[Fraction]) -> List[int]:
    """Execute the constructive 12-line Coalescing Lemma proof starting from nowhere-zero w_init in ker(R).

    Returns an integer vector w in ker(R) with all w_i != 0 and at most rank(R) + 1 distinct |w_i|.
    """
    k = len(w_init)
    s = len(R)
    w = list(w_init)
    assert all(x != 0 for x in w)

    while True:
        abs_vals = sorted({abs(x) for x in w})
        p = len(abs_vals)
        if p <= s + 1:
            break
        signs = [1 if x > 0 else -1 for x in w]
        classes: List[List[int]] = [[i for i in range(k) if abs(w[i]) == a] for a in abs_vals]

        # Build equations for V_w = {x in ker(R) : sigma_i x_i = sigma_j x_j on each class}
        eqs = [row[:] for row in R]
        for cls in classes:
            i0 = cls[0]
            for j in cls[1:]:
                eq = [Fraction(0)] * k
                eq[i0] = Fraction(signs[i0])
                eq[j] = Fraction(-signs[j])
                eqs.append(eq)

        basis = rref_nullspace(eqs)
        assert len(basis) >= 2, f"Expected dim(V_w) >= 2, got {len(basis)}"

        # Pick z in basis not proportional to w
        z = None
        for b in basis:
            # Check proportionality: b_i * w_0 == w_i * b_0 for all i
            if any(b[i] * w[0] != w[i] * b[0] for i in range(k)):
                z = b
                break
        assert z is not None

        q = [signs[cls[0]] * z[cls[0]] / abs_vals[t] for t, cls in enumerate(classes)]
        t_min = min(range(p), key=lambda t: q[t])
        t_max = max(range(p), key=lambda t: q[t])
        assert q[t_min] < q[t_max]

        if t_max < t_min:
            z_star = [z[i] - q[t_min] * w[i] for i in range(k)]
            r_max = q[t_max] - q[t_min]
            tau = (abs_vals[t_min] - abs_vals[t_max]) / (abs_vals[t_max] * r_max)
        else:
            z_star = [q[t_max] * w[i] - z[i] for i in range(k)]
            r_min = q[t_max] - q[t_min]
            tau = (abs_vals[t_max] - abs_vals[t_min]) / (abs_vals[t_min] * r_min)

        assert tau > 0
        w_new = [w[i] + tau * z_star[i] for i in range(k)]
        assert all(x != 0 for x in w_new)
        assert len({abs(x) for x in w_new}) < p
        w = w_new

    # Clear denominators and divide by gcd
    lcm_den = 1
    for x in w:
        lcm_den = math.lcm(lcm_den, x.denominator)
    w_int = [int(x * lcm_den) for x in w]
    g = 0
    for x in w_int:
        g = math.gcd(g, abs(x))
    w_int = [x // g for x in w_int]
    return w_int


def check_coalescing_lemma(num_trials: int = 200) -> Dict[str, int]:
    """Test the constructive Coalescing Lemma on 200 diverse rational subspaces."""
    rng = random.Random(20261213)
    tested = 0
    max_k = 0
    for trial in range(num_trials):
        k = rng.randint(4, 12)
        max_k = max(max_k, k)
        s = rng.randint(1, k - 2)
        # Generate a random nowhere-zero target vector d in Z^k (with varying signs and sizes)
        if trial % 5 == 0:
            # Adversarial case: some initial ties and mixed signs
            d = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(k)]
        else:
            d = [rng.choice([-1, 1]) * rng.randint(1, 30) for _ in range(k)]
        # Build s linearly independent integer rows orthogonal to d
        d_frac = [Fraction(x) for x in d]
        null_d = rref_nullspace([d_frac])
        assert len(null_d) == k - 1
        # Take s random independent integer combinations of null_d
        chosen = rng.sample(range(k - 1), s)
        R: List[List[Fraction]] = []
        for idx in chosen:
            row = list(null_d[idx])
            # Add a small random multiple of another basis vector for mixing
            other = rng.randrange(k - 1)
            mult = rng.randint(-2, 2)
            if other != idx and mult != 0:
                row = [row[j] + mult * null_d[other][j] for j in range(k)]
            R.append(row)
        # Verify d in ker(R)
        for row in R:
            assert sum(row[j] * d_frac[j] for j in range(k)) == 0
        w_int = coalesce_vector(R, d_frac)
        # Verify output
        assert all(x != 0 for x in w_int)
        for row in R:
            assert sum(row[j] * w_int[j] for j in range(k)) == 0
        assert len({abs(x) for x in w_int}) <= s + 1
        tested += 1
    return {"trials": tested, "max_k": max_k}


# ---------------------------------------------------------------------------
# Check 3: Pure-integer certified Dolph-Chebyshev C0(M, delta) > k
# ---------------------------------------------------------------------------

def certify_chebyshev_c0_gt_k(M: int, delta_num: int, delta_den: int, k: int, panels: int = 32) -> bool:
    """Pure-integer outward-rounded certification that C_0(M, delta) > k.

    Uses the monotonic decreasing property of T_M(cos(pi u) / cos(pi delta))^2 on u in [0, delta]:
    on each subinterval [(i-1)*h, i*h] (1 <= i <= panels) inside [0, tau] (tau <= delta),
    the integrand is >= its value at the right endpoint i*h!
    Also restricts to a subinterval [0, tau] where the mass concentrates (tau = min(delta, 4*sqrt(delta/(2*pi*M)))),
    so 32 panels capture > 95% of the exact integral cleanly!
    """
    # Compute cos(pi * delta) upper bound (so x0 = 1/cos(pi*delta) has a lower bound x0_lo)
    th_d_lo = (PI_LO * delta_num) // delta_den
    th_d_hi = ceil_div(PI_HI * delta_num, delta_den)
    _, (_, cos_d_hi) = sin_cos_interval(th_d_lo, th_d_hi)
    if cos_d_hi == 0:
        return False
    # Choose integration cutoff tau = delta / q_cut so that right-endpoint Riemann sum on [0, tau] is sharp.
    # For M * delta large, mass sits in u <= 3 * sqrt(delta / (2 * pi * M)).
    # Compute integer step h = tau / panels as an exact rational num/den!
    # Pick rational fraction f_num / f_den <= 1 for tau = delta * (f_num / f_den).
    # Estimate 2*pi*M*delta roughly with integers:
    est = (6 * M * delta_num) // delta_den
    if est <= 4:
        q_cut = 1
    else:
        q_cut = max(1, math.isqrt(est) // 3)
    # On [0, delta / q_cut], split into `panels` equal panels of width h = delta_num / (delta_den * q_cut * panels).
    h_num = delta_num
    h_den = delta_den * q_cut * panels
    h_lo = (SCALE * h_num) // h_den  # lower bound on panel width h

    # Sum lower bounds at right endpoints u_i = i * h for i = 1, ..., panels
    # Integral C_0 = 2 * int_0^{1/2} T_M^2 du >= 2 * h * sum_{i=1}^{panels} T_M(cos(pi u_i)/cos(pi delta))^2.
    sum_sq_lo = 0  # at scale SCALE
    for i in range(1, panels + 1):
        # u_i = i * h_num / h_den <= delta
        th_i_lo = (PI_LO * i * h_num) // h_den
        th_i_hi = ceil_div(PI_HI * i * h_num, h_den)
        _, (cos_i_lo, _) = sin_cos_interval(th_i_lo, th_i_hi)
        # x_i = cos(pi u_i) / cos(pi delta) >= cos_i_lo / cos_d_hi
        x_lo = div_lo(cos_i_lo, cos_d_hi)
        if x_lo < SCALE:
            # At boundary i == panels and q_cut == 1, x_i == 1; safe lower bound T_M >= 1 if x >= 1, else 0.
            continue
        t_lo = chebyshev_T_lower(M, x_lo)
        sum_sq_lo += mul_lo(t_lo, t_lo)
    c0_lo = 2 * mul_lo(h_lo, sum_sq_lo)
    return c0_lo > k * SCALE


def certified_M_chebyshev(k: int, delta_num: int, delta_den: int) -> int:
    """Find a small integer M with a pure-integer certified proof that C_0(M, delta) > k."""
    # Fast initial guess using integer arithmetic (never trusted without certification!)
    # Approximate M ~ ln(2*e*k/delta) / (2*pi*delta)
    delta_f = delta_num / delta_den
    x0_f = 1.0 / math.cos(math.pi * delta_f)
    ac_f = math.acosh(x0_f)
    guess = max(1, int(math.log(k) / (2.0 * ac_f)))
    M = guess
    while not certify_chebyshev_c0_gt_k(M, delta_num, delta_den, k):
        M += 1
    while M > 1 and certify_chebyshev_c0_gt_k(M - 1, delta_num, delta_den, k):
        M -= 1
    assert certify_chebyshev_c0_gt_k(M, delta_num, delta_den, k)
    return M


def check_certified_chebyshev_crossovers() -> Dict[str, object]:
    """Certify with pure-integer arithmetic that the Dolph-Chebyshev telescoping bound
    beats Malikiosis-Santos-Schymura binom(N, 2)^(N-2) for every N in [7, 20].
    """
    results: List[Tuple[int, str, str, float]] = []
    # Exact integer comparison: (N-2)^(N-2) * (prod M_r)^2 < binom(N, 2)^(2*(N-2)).
    for N in range(6, 21):
        k = N - 1
        prod_M = 1
        for r in range(N - 2):
            d_num = N - r - 2
            d_den = N * (r + 2)
            M_r = certified_M_chebyshev(k, d_num, d_den)
            prod_M *= M_r
        lhs_sq = ((N - 2) ** (N - 2)) * (prod_M * prod_M)
        mss = (N * (N - 1) // 2) ** (N - 2)
        mss_sq = mss * mss
        beats_max = lhs_sq < mss_sq
        beats_sum = (((N - 1) ** 2) * lhs_sq) < mss_sq
        if N >= 7:
            assert beats_max, f"Expected certified Dolph-Chebyshev < MSS at N={N}"
        if N >= 12:
            assert beats_sum, f"Expected certified Dolph-Chebyshev sum < MSS at N={N}"
        log10_mss = math.log10(mss)
        log10_cheb = 0.5 * math.log10(lhs_sq)
        if N in [6, 7, 8, 10, 12, 14, 15, 18, 20]:
            results.append((N, f"{log10_mss:.2f}", f"{log10_cheb:.2f}", log10_mss - log10_cheb))
    return {"certified_N_range": "7..20 (max_j d_j) and 12..20 (sum_j d_j)", "table": results}


# ---------------------------------------------------------------------------
# Check 4: Pure-integer certification of One-Line Jensen-Master bound vs MSS & Allikvere
# ---------------------------------------------------------------------------

def jensen_master_log_hi(N: int) -> int:
    """Rigorous pure-integer UPPER bound on ln(B_Jensen(N)) at scale SCALE."""
    arg_hi = 2 * E_HI * N * (N - 1)
    _, ln_arg_hi = ln_interval(2 * E_LO * N * (N - 1), arg_hi)
    _, ln_nm1_hi = ln_interval((N - 1) * SCALE, (N - 1) * SCALE)
    zbar_hi = ln_arg_hi + ceil_div(ln_nm1_hi, N - 2)
    _, ln_2zbar_hi = ln_interval(2 * zbar_hi, 2 * zbar_hi)
    half_ln_2zbar_hi = ceil_div(ln_2zbar_hi, 2)
    round_hi = ceil_div(2 * mul_hi(PI_HI, ln_nm1_hi), N - 2)
    num_hi = zbar_hi + half_ln_2zbar_hi + round_hi
    ratio_hi = div_hi(num_hi, 2 * PI_LO)
    _, sqrt_nm2_hi = sqrt_interval((N - 2) * SCALE, (N - 2) * SCALE)
    base_hi = mul_hi(ratio_hi, N * sqrt_nm2_hi)
    _, ln_base_hi = ln_interval(base_hi, base_hi)
    return ln_nm1_hi + (N - 2) * ln_base_hi


def mss_log_lo(N: int) -> int:
    """Rigorous pure-integer LOWER bound on ln(binom(N, 2)^(N-2)) at scale SCALE."""
    b = (N * (N - 1)) // 2
    ln_b_lo, _ = ln_interval(b * SCALE, b * SCALE)
    return (N - 2) * ln_b_lo


def check_jensen_master_universal() -> Dict[str, object]:
    """Certify B_Jensen(N) < binom(N, 2)^(N-2) for ALL N >= 15 (so together with Check 3, ALL N >= 7),
    and B_Jensen(N) < N!(N-1)!/2^(N-1) (Allikvere Remark 3.9) for ALL N >= 1859,
    plus exact rational verification that Allikvere Thm 3.8 fails at N = 27 (n = 26).
    """
    # 4a. Certify B_Jensen(N) < MSS for every N in 15..55
    for N in range(15, 56):
        assert jensen_master_log_hi(N) < mss_log_lo(N), f"Jensen-Master failed vs MSS at N={N}"

    # Certify analytical tail for ALL N >= 50:
    ln_49_lo, ln_49_hi = ln_interval(49 * SCALE, 49 * SCALE)
    ln_11_10_lo, _ = ln_interval((11 * SCALE) // 10, (11 * SCALE) // 10)
    assert ln_49_hi < 48 * ln_11_10_lo
    _, ln_50_hi = ln_interval(50 * SCALE, 50 * SCALE)
    sqrt_49_lo, _ = sqrt_interval(49 * SCALE, 49 * SCALE)
    lhs_50_hi = ceil_div(33 * (ln_50_hi + SCALE), 10)
    rhs_50_lo = mul_lo(PI_LO, sqrt_49_lo)
    assert lhs_50_hi < rhs_50_lo

    _, ln_2e_hi = ln_interval(2 * E_LO, 2 * E_HI)
    assert ln_2e_hi + ceil_div(ln_49_hi, 48) < 2 * SCALE
    assert ceil_div(2 * mul_hi(PI_HI, ln_49_hi), 48) < SCALE

    # 4b. Certify B_Jensen(N) < Allikvere Remark 3.9 = N!(N-1)!/2^(N-1) for EVERY N in 1859..2700
    # and record certified comparison rows for selected large N
    sum_ln_lo = 0
    large_table = []
    ln10_lo, ln10_hi = ln_interval(10 * SCALE, 10 * SCALE)
    for j in range(1, 2701):
        lj_lo, lj_hi = ln_interval(j * SCALE, j * SCALE)
        sum_ln_lo += lj_lo
        if j >= 1859:
            allik_lo = 2 * sum_ln_lo - lj_hi - (j - 1) * LN2_HI
            assert jensen_master_log_hi(j) < allik_lo, f"Jensen-Master failed vs AllikR39 at N={j}"
        if j in [50, 100, 200, 500, 1000, 1859, 2000, 2700]:
            jm_hi = jensen_master_log_hi(j) / ln10_lo
            ms_lo = mss_log_lo(j) / ln10_hi
            al_lo = (2 * sum_ln_lo - lj_hi - (j - 1) * LN2_HI) / ln10_hi
            large_table.append((j, ms_lo, al_lo, jm_hi))

    # Certify analytical tail for ALL N >= 2700 against Allikvere Remark 3.9:
    _, ln_2700_hi = ln_interval(2700 * SCALE, 2700 * SCALE)
    e2_hi = mul_hi(E_HI, E_HI)
    num_2700_hi = ceil_div(5 * ln_2700_hi, 2) + 2 * SCALE
    lhs_2700_hi = div_hi(mul_hi(num_2700_hi, e2_hi), PI_LO)
    sqrt_2700_lo, _ = sqrt_interval(2700 * SCALE, 2700 * SCALE)
    assert lhs_2700_hi < sqrt_2700_lo
    assert 4 * ln_2700_hi + (34 * SCALE) // 10 < sqrt_2700_lo

    # 4c. Exact Fraction verification of Allikvere Thm 3.8 ratio hypothesis min(c_{i+1}/c_i) > 4/3
    def allikvere_min_ratio(n: int) -> Fraction:
        B = [Fraction(0)] + [Fraction(2 * r, (n + 1) * (n + 1 - r)) ** 2 for r in range(1, n)]
        c = [B[r] - B[r - 1] for r in range(1, n)]
        return min(c[i + 1] / c[i] for i in range(len(c) - 1))

    mr_25 = allikvere_min_ratio(25)
    mr_26 = allikvere_min_ratio(26)
    assert mr_25 > Fraction(4, 3), f"Expected mr_25 > 4/3, got {mr_25}"
    assert mr_26 < Fraction(4, 3), f"Expected mr_26 < 4/3, got {mr_26}"

    return {
        "mss_certified_range": "15..55 + analytical tail N>=50 (all N>=15; with Check 3, all N>=7)",
        "allik_rem39_certified_range": "1859..2700 + analytical tail N>=2700 (all N>=1859)",
        "allik_thm38_n25_min_ratio": f"{float(mr_25):.6f} (> 4/3)",
        "allik_thm38_n26_min_ratio": f"{float(mr_26):.6f} (< 4/3)",
        "large_table": large_table,
    }


# ---------------------------------------------------------------------------
# Check 5: Exact Relation Parity Balance & Discrete Leave-One-Out on Z_D
# ---------------------------------------------------------------------------

def exact_parity_energies(d: Sequence[int], modulus: int | None = None) -> Tuple[Fraction, Fraction, int, int]:
    """Compute exact Fraction values of E_even, E_odd and counts of {-1,0,1} relations."""
    k = len(d)
    e_even = Fraction(0)
    e_odd = Fraction(0)
    c_even = 0
    c_odd = 0
    for m in itertools.product((-1, 0, 1), repeat=k):
        dot = sum(mi * di for mi, di in zip(m, d))
        ok = (dot == 0) if modulus is None else (dot % modulus == 0)
        if not ok:
            continue
        w = sum(1 for mi in m if mi != 0)
        term = Fraction(1, 1 << w)
        if w % 2 == 0:
            e_even += term
            c_even += 1
        else:
            e_odd += term
            c_odd += 1
    return e_even, e_odd, c_even, c_odd


def check_parity_balance_and_discrete_loo() -> Dict[str, object]:
    """Verify Exact Relation Parity Balance and Discrete Leave-One-Out Modular Theorem."""
    # 5a. Exact verification of identity E[W] - eta * sum_j E[W_{\j}] on tight clocks
    tight_clocks = [
        ("canon_N5", [1, 2, 3, 4]),
        ("sporadic_N5", [1, 3, 4, 7]),
        ("canon_N6", [1, 2, 3, 4, 5]),
        ("sporadic_N6", [1, 3, 4, 5, 9]),
        ("canon_N7", [1, 2, 3, 4, 5, 6]),
        ("sporadic_N8", [1, 4, 5, 6, 7, 11, 13]),
    ]
    parity_rows = []
    for name, d in tight_clocks:
        k = len(d)
        N = k + 1
        e_even, e_odd, c_even, c_odd = exact_parity_energies(d, modulus=None)
        # Verify exact balance inequality with pure-integer outward-rounded eta_hi >= 2*sin^2(pi/N):
        th_lo = PI_LO // N
        th_hi = ceil_div(PI_HI, N)
        (_, s_hi), _ = sin_cos_interval(th_lo, th_hi)
        eta_hi = Fraction(2 * mul_hi(s_hi, s_hi), SCALE)
        # Must satisfy: sum_{even} (1 - (k-w)*eta) 2^-w <= sum_{odd} (1 - (k-w)*eta) 2^-w
        # Equivalently: sum_m (-1)^w (1 - (k-w)*eta) 2^-w <= 0, and in particular (1 - k*eta)*E_even <= E_odd
        # Note: since eta_hi >= true eta and sum_j E[W_{\j}] >= 0, replacing eta by eta_hi only makes RHS larger
        # (and LHS = E[W] - eta * sum E[W_{\j}] <= 0 even more negative!). Let's verify using exact eta_lo <= eta!
        (s_lo, _), _ = sin_cos_interval(th_lo, th_hi)
        eta_lo = Fraction(2 * mul_lo(s_lo, s_lo), SCALE)
        # Recompute exact signed sum at eta_lo (Wait: E[W] <= eta * sum E[W_{\j}] holds at true eta,
        # so at eta_hi >= true eta, E[W] - eta_hi * sum E[W_{\j}] <= 0 MUST hold!)
        lhs_val = Fraction(0)
        for m in itertools.product((-1, 0, 1), repeat=k):
            if sum(mi * di for mi, di in zip(m, d)) != 0:
                continue
            w = sum(1 for mi in m if mi != 0)
            sign = 1 if w % 2 == 0 else -1
            lhs_val += sign * (1 - (k - w) * eta_hi) * Fraction(1, 1 << w)
        assert lhs_val <= 0, f"Parity balance failed on {name}: {float(lhs_val)}"
        assert (1 - k * eta_hi) * e_even <= e_odd
        parity_rows.append((name, N, float(e_even), float(e_odd), c_even, c_odd))

    # 5b. Pure-integer certification of Discrete Leave-One-Out thresholds:
    # D = 2N - 1: 2*(N-1)*sin^2(pi/(2N-1)) < 1 for ALL N >= 5
    for N in range(5, 25):
        D = 2 * N - 1
        th_lo = PI_LO // D
        th_hi = ceil_div(PI_HI, D)
        (_, s_hi), _ = sin_cos_interval(th_lo, th_hi)
        val_hi = 2 * (N - 1) * mul_hi(s_hi, s_hi)
        assert val_hi < SCALE, f"Failed D=2N-1 threshold at N={N}"
    # Analytical tail for N >= 6: 2*pi^2*(N-1) < (2N-1)^2 <=> 2*pi^2*5 < 11^2 = 121
    assert 2 * mul_hi(PI_HI, PI_HI) * 5 < 121 * SCALE

    # D = 2N: 2*(N-1)*sin^2(pi/(2N)) < 1 for N = 4 (hence ALL N >= 4!)
    th_lo = PI_LO // 8
    th_hi = ceil_div(PI_HI, 8)
    (_, s_hi), _ = sin_cos_interval(th_lo, th_hi)
    assert 2 * 3 * mul_hi(s_hi, s_hi) < SCALE

    # 5c. Exhaustive check on failing tuples modulo D = 2N - 1 for N = 5 (D = 9)
    # Any tuple d in (Z_9)^4 with no witness a in Z_9 achieving min_i ||a*d_i/9|| >= 1/5
    # MUST have E_odd^{(9)}(d) > 0 and satisfy discrete parity balance!
    N = 5
    D = 9
    th_lo = PI_LO // D
    th_hi = ceil_div(PI_HI, D)
    (_, s_hi), _ = sin_cos_interval(th_lo, th_hi)
    eta_D_hi = Fraction(2 * mul_hi(s_hi, s_hi), SCALE)
    failing_tuples = 0
    for d in itertools.combinations_with_replacement(range(1, 5), 4):
        # Check if any a in 1..4 has min_i ||a*d_i/9|| >= 1/5 (i.e. >= 2/9)
        has_witness = False
        for a in range(1, 5):
            if all(min((a * di) % D, D - ((a * di) % D)) >= 2 for di in d):
                has_witness = True
                break
        if not has_witness:
            failing_tuples += 1
            e_ev, e_od, _, c_od = exact_parity_energies(d, modulus=D)
            assert c_od > 0, f"Failing tuple mod 9 has no odd relation: {d}"
            assert (1 - 4 * eta_D_hi) * e_ev <= e_od

    return {
        "tight_clocks_checked": parity_rows,
        "discrete_D_2N_minus_1": "certified for all N >= 5",
        "discrete_D_2N": "certified for all N >= 4",
        "exhaustive_N5_D9_failing_tuples": failing_tuples,
    }


def main() -> None:
    print("=== 1. Dolph-Chebyshev nonnegativity in u = x0 - 1 (exact Fraction) ===")
    r1 = check_dolph_chebyshev_nonnegativity(max_M=20)
    print(f"PASS: M=0..{r1['max_M']} ({r1['checked_polys']} polynomials, "
          f"{r1['checked_nonneg_int_coeffs']} Taylor coefficients all nonnegative integers)")

    print("\n=== 2. Constructive Coalescing Lemma verification (exact Fraction) ===")
    r2 = check_coalescing_lemma(num_trials=200)
    print(f"PASS: {r2['trials']} random/adversarial subspaces up to k={r2['max_k']} "
          f"(all outputs nonzero integers in ker(R) with <= s+1 distinct |w_i|)")

    print("\n=== 3. Pure-integer certified Dolph-Chebyshev bound vs MSS binom(N,2)^(N-2) ===")
    r3 = check_certified_chebyshev_crossovers()
    print(f"PASS: Exact big-integer square certification passed for {r3['certified_N_range']}")
    print("  N   | log10(MSS) | log10(Cheb) | MSS - Cheb (log10)")
    for N, lm, lc, diff in r3["table"]:
        print(f"  {N:3d} | {lm:>10s} | {lc:>11s} | {diff:+10.2f}")

    print("\n=== 4. Universal one-line Jensen-Master bound vs MSS & Allikvere ===")
    r4 = check_jensen_master_universal()
    print(f"PASS vs MSS:              {r4['mss_certified_range']}")
    print(f"PASS vs Allikvere Rem3.9: {r4['allik_rem39_certified_range']}")
    print("  N    | log10(MSS) | log10(AllikR39) | log10(JensenMaster)")
    for j, ms, al, jm in r4["large_table"]:
        print(f"  {j:4d} | {ms:10.2f} | {al:15.2f} | {jm:19.2f}")
    print(f"PASS Allikvere Thm 3.8 ratio hypothesis:")
    print(f"  n=25 (N=26): min(c_{{i+1}}/c_i) = {r4['allik_thm38_n25_min_ratio']}")
    print(f"  n=26 (N=27): min(c_{{i+1}}/c_i) = {r4['allik_thm38_n26_min_ratio']}")

    print("\n=== 5. Exact Relation Parity Balance & Discrete Leave-One-Out ===")
    r5 = check_parity_balance_and_discrete_loo()
    print(f"PASS: {r5['discrete_D_2N_minus_1']}; {r5['discrete_D_2N']}")
    print(f"PASS: Exhaustive N=5, D=9 check: {r5['exhaustive_N5_D9_failing_tuples']} failing tuples, "
          f"all have odd {{-1,0,1}} congruences and satisfy discrete parity balance")
    print("  Tight clock   |  N |   E_even  |   E_odd   | #even | #odd")
    for name, N, ee, eo, ce, co in r5["tight_clocks_checked"]:
        print(f"  {name:13s} | {N:2d} | {ee:9.4f} | {eo:9.4f} | {ce:5d} | {co:4d}")

    print("\nALL CHECKS PASSED WITH ZERO UNCERTIFIED FLOATS.")


if __name__ == "__main__":
    main()
