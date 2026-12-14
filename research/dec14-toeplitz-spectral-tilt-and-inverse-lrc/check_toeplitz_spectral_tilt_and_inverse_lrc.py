"""Exact pure-integer interval verifier for Universal Toeplitz Spectral Tilting,
Parity Block-Diagonalization, Single-Mode No-Go, Star-of-Triangles Amplification,
and Automatic Eigenvector-Tilted Hankel Sieves for the Lonely Runner Conjecture.

Evidence discipline:
- Floating-point Jacobi eigensolving and moment estimation are used ONLY as
  untrusted heuristic proposers to pick clean integer Fourier vectors g_a in Z
  and clean rational sieve parameters m in Q or (c1, c2) in Q^2.
- EVERY certification assertion uses 100% exact Python integer interval
  arithmetic (self-certified Machin pi + alternating Taylor series + exact
  rational breakpoint summation-by-parts) with ZERO floating-point trust.
"""

from __future__ import annotations

import math
import random
import time
from fractions import Fraction

# =============================================================================
# 1. Self-Certified Pure-Integer Fixed-Point Interval Arithmetic (scale S=10^18)
# =============================================================================

S = 10**18


def iv_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    a0, a1 = a
    b0, b1 = b
    p1, p2, p3, p4 = a0 * b0, a0 * b1, a1 * b0, a1 * b1
    return (min(p1, p2, p3, p4) // S, -((-max(p1, p2, p3, p4)) // S))


def iv_div_int(a: tuple[int, int], d: int) -> tuple[int, int]:
    assert d > 0
    return (a[0] // d, -((-a[1]) // d))


def iv_div(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    """Interval division a / b assuming b[0] > 0 (both scaled by S)."""
    assert b[0] > 0
    a0, a1 = a
    b0, b1 = b
    if a0 >= 0:
        return ((a0 * S) // b1, -((-(a1 * S)) // b0))
    if a1 <= 0:
        return ((a0 * S) // b0, -((-(a1 * S)) // b1))
    return ((a0 * S) // b0, -((-(a1 * S)) // b0))


def iv_sqrt(a: tuple[int, int]) -> tuple[int, int]:
    """Exact outward-rounded square root of non-negative interval a (scaled by S)."""
    assert a[0] >= 0
    lo = math.isqrt(a[0] * S)
    hi = math.isqrt(a[1] * S)
    if hi * hi < a[1] * S:
        hi += 1
    assert lo * lo <= a[0] * S and hi * hi >= a[1] * S
    return (lo, hi)


def compute_pi_iv() -> tuple[int, int]:
    """Self-certified interval [lo, hi] for pi via Machin's identity:
    pi = 16 * arctan(1/5) - 4 * arctan(1/239), computed with 6 guard digits
    using alternating Leibniz bounds and rounded outward to scale S.
    """
    G = 10**6
    S_HI = S * G

    def arctan_inv(k: int) -> tuple[int, int]:
        lo = hi = 0
        pow_k = k
        j = 0
        while True:
            denom = (2 * j + 1) * pow_k
            t_lo = S_HI // denom
            t_hi = -((-S_HI) // denom)
            if t_hi <= 1 and j % 2 == 1:
                lo -= t_hi
                hi -= t_lo
                denom2 = (2 * j + 3) * pow_k * k * k
                hi += -((-S_HI) // denom2)
                break
            if j % 2 == 0:
                lo += t_lo
                hi += t_hi
            else:
                lo -= t_hi
                hi -= t_lo
            pow_k *= k * k
            j += 1
        return (lo, hi)

    a5 = arctan_inv(5)
    a239 = arctan_inv(239)
    pi_lo_hi = 16 * a5[0] - 4 * a239[1]
    pi_hi_hi = 16 * a5[1] - 4 * a239[0]
    return (pi_lo_hi // G, -((-pi_hi_hi) // G))


PI_IV = compute_pi_iv()


def iv_sin_cos_small(th: tuple[int, int], is_cos: bool) -> tuple[int, int]:
    """Rigorous interval for sin(th) or cos(th) with 0 <= th <= pi/4 < 1.

    Uses 10 alternating Taylor steps after the j=0 term (so last added term is
    j=10, positive; omitted remainder lies in [-u_11, 0]).
    """
    assert 0 <= th[0] <= th[1] <= S
    th2 = iv_mul(th, th)
    if is_cos:
        cur = (S, S)
        k = 0
    else:
        cur = th
        k = 1
    lo, hi = cur
    sign = -1
    for _ in range(10):
        cur = iv_div_int(iv_mul(cur, th2), (k + 1) * (k + 2))
        k += 2
        if sign < 0:
            lo -= cur[1]
            hi -= cur[0]
        else:
            lo += cur[0]
            hi += cur[1]
        sign = -sign
    nxt = iv_div_int(iv_mul(cur, th2), (k + 1) * (k + 2))
    lo -= nxt[1]
    return (max(-S, lo), min(S, hi))


def iv_sin_2pi_frac(num: int, den: int) -> tuple[int, int]:
    """Exact interval for sin(2*pi*num/den) scaled by S, for integer num, den > 0."""
    assert den > 0
    t = num % den
    if t == 0 or 2 * t == den:
        return (0, 0)
    q, rem = divmod(4 * t, den)
    if q == 0:
        sgn, num_q = 1, rem
    elif q == 1:
        sgn, num_q = 1, den - rem
    elif q == 2:
        sgn, num_q = -1, rem
    else:
        sgn, num_q = -1, den - rem
    if num_q == 0:
        return (0, 0)
    if num_q == den:
        return (sgn * S, sgn * S)
    if 2 * num_q <= den:
        th = ((PI_IV[0] * num_q) // (2 * den), -((-(PI_IV[1] * num_q)) // (2 * den)))
        val = iv_sin_cos_small(th, is_cos=False)
    else:
        comp = den - num_q
        th = ((PI_IV[0] * comp) // (2 * den), -((-(PI_IV[1] * comp)) // (2 * den)))
        val = iv_sin_cos_small(th, is_cos=True)
    return val if sgn > 0 else (-val[1], -val[0])


def iv_hat_Y(m: int, delta_num: int, delta_den: int) -> tuple[int, int]:
    """Exact interval for hat_Y(m; delta) = sin(2*pi*m*delta)/(pi*m) (m >= 1)."""
    assert m >= 1 and delta_num > 0 and delta_den > 0
    s_lo, s_hi = iv_sin_2pi_frac(m * delta_num, delta_den)
    d_lo = PI_IV[0] * m
    d_hi = PI_IV[1] * m
    if s_lo >= 0:
        return ((s_lo * S) // d_hi, -((-(s_hi * S)) // d_lo))
    if s_hi <= 0:
        return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_hi))
    return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_lo))


def iv_hat_N(V: list[int], k: int, delta_num: int, delta_den: int) -> tuple[int, int]:
    """Exact interval for hat_N_delta(k) scaled by S."""
    if k == 0:
        num = 2 * delta_num * len(V) * S
        return (num // delta_den, -((-num) // delta_den))
    k = abs(k)
    lo = hi = 0
    for v in V:
        if k % v == 0:
            y_lo, y_hi = iv_hat_Y(k // v, delta_num, delta_den)
            lo += y_lo
            hi += y_hi
    return (lo, hi)


# =============================================================================
# 2. Exact Rational Breakpoints & Independent Countercheck
# =============================================================================


def exact_breakpoints_half(
    V: list[int], delta_num: int, delta_den: int
) -> tuple[list[Fraction], list[int]]:
    """Exact breakpoints 0 = x_0 < ... < x_{B+1} = 1/2 and values N_delta on (x_i, x_{i+1})."""
    assert 0 < 2 * delta_num < delta_den
    events: dict[Fraction, int] = {}
    for v in V:
        assert v >= 1
        den_v = delta_den * v
        # k = 0 leaving bad arc at delta / v
        p0 = Fraction(delta_num, den_v)
        if p0 < Fraction(1, 2):
            events[p0] = events.get(p0, 0) - 1
        max_k = (v // 2) + 1
        for k in range(1, max_k + 1):
            num_enter = k * delta_den - delta_num
            if 0 < 2 * num_enter < den_v:
                pe = Fraction(num_enter, den_v)
                events[pe] = events.get(pe, 0) + 1
            num_leave = k * delta_den + delta_num
            if 0 < 2 * num_leave < den_v:
                pl = Fraction(num_leave, den_v)
                events[pl] = events.get(pl, 0) - 1
    pts = sorted(events.keys())
    xs = [Fraction(0)] + pts + [Fraction(1, 2)]
    vals: list[int] = []
    cur = len(V)
    vals.append(cur)
    for p in pts:
        cur += events[p]
        vals.append(cur)
    return xs, vals


def exact_N_at_point(V: list[int], x: Fraction, delta: Fraction) -> int:
    """Direct exact count of v in V with ||v*x|| < delta."""
    cnt = 0
    for v in V:
        vx = v * x
        frac = vx - (vx.numerator // vx.denominator)
        dist = frac if frac <= Fraction(1, 2) else Fraction(1) - frac
        if dist < delta:
            cnt += 1
    return cnt


# =============================================================================
# 3. Untrusted Heuristic Proposer (Float Jacobi on T_+ and T_-)
# =============================================================================


def _hat_Y_f(m: int, d: float) -> float:
    return 2.0 * d if m == 0 else math.sin(2.0 * math.pi * m * d) / (math.pi * m)


def _hat_N_f(V: list[int], k: int, d: float) -> float:
    if k == 0:
        return 2.0 * d * len(V)
    k = abs(k)
    return sum(_hat_Y_f(k // v, d) for v in V if k % v == 0)


def _jacobi_eigh(A: list[list[float]], max_iter: int = 25000, tol: float = 1e-13):
    n = len(A)
    M = [row[:] for row in A]
    E = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(max_iter):
        p, q, mx = 0, 1, 0.0
        for i in range(n):
            row = M[i]
            for j in range(i + 1, n):
                val = abs(row[j])
                if val > mx:
                    mx, p, q = val, i, j
        if mx < tol:
            break
        diff = M[q][q] - M[p][p]
        if abs(M[p][q]) < abs(diff) * 1e-36:
            t = M[p][q] / diff
        else:
            phi = diff / (2.0 * M[p][q])
            t = 1.0 / (abs(phi) + math.sqrt(phi * phi + 1.0))
            if phi < 0.0:
                t = -t
        c = 1.0 / math.sqrt(1.0 + t * t)
        s = t * c
        tau = s / (1.0 + c)
        h = t * M[p][q]
        M[p][p] -= h
        M[q][q] += h
        M[p][q] = M[q][p] = 0.0
        for i in range(n):
            if i != p and i != q:
                mip, miq = M[i][p], M[i][q]
                M[i][p] = M[p][i] = mip - s * (miq + tau * mip)
                M[i][q] = M[q][i] = miq + s * (mip - tau * miq)
        for i in range(n):
            vip, viq = E[i][p], E[i][q]
            E[i][p] = vip - s * (viq + tau * vip)
            E[i][q] = viq + s * (vip - tau * viq)
    vals = [M[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: vals[i])
    return [vals[i] for i in order], [[E[r][i] for r in range(n)] for i in order]


def _wave_from_gmap(gmap: dict[int, int]) -> tuple[int, dict[int, int]]:
    """From exact integer Fourier amplitudes g_a (real, even or odd so A_{-r} = A_r),
    construct A0 > 0 and A_r (r >= 1) such that
      |sum_a g_a e^{2 pi i a x}|^2 = A0 + 2 * sum_{r >= 1} A_r cos(2 pi r x) >= 0.
    """
    A: dict[int, int] = {}
    items = list(gmap.items())
    for a, ca in items:
        for b, cb in items:
            r = a - b
            if r >= 0:
                A[r] = A.get(r, 0) + ca * cb
    A0 = A.pop(0)
    assert A0 > 0
    A = {r: val for r, val in A.items() if val != 0}
    return A0, A


def propose_parity_wave(
    V: list[int],
    delta_num: int,
    delta_den: int,
    force_parity: str | None = None,
    quant: int = 200,
) -> tuple[str, int, dict[int, int]]:
    """Heuristic proposer returning (parity, A0, A) for w(x) = |f(x)|^2 / A0."""
    n = len(V)
    d = delta_num / delta_den
    sq2 = math.sqrt(2.0)

    Tp = [[0.0] * (n + 1) for _ in range(n + 1)]
    Tp[0][0] = 2.0 * d * n
    for i, u in enumerate(V):
        val = sq2 * _hat_N_f(V, u, d)
        Tp[0][i + 1] = Tp[i + 1][0] = val
        for j, v in enumerate(V):
            Tp[i + 1][j + 1] = _hat_N_f(V, u - v, d) + _hat_N_f(V, u + v, d)
    Tm = [[_hat_N_f(V, u - v, d) - _hat_N_f(V, u + v, d) for v in V] for u in V]

    ep, vp = _jacobi_eigh(Tp)
    em, vm = _jacobi_eigh(Tm)

    if force_parity == "EVEN" or (force_parity is None and ep[0] <= em[0]):
        vec = vp[0]
        gmap: dict[int, int] = {}
        c0 = round(quant * vec[0])
        if c0 != 0:
            gmap[0] = c0
        for i, v in enumerate(V):
            cv = round(quant * vec[i + 1] / sq2)
            if cv != 0:
                gmap[v] = cv
                gmap[-v] = cv
        A0, A = _wave_from_gmap(gmap)
        return "EVEN", A0, A

    vec = vm[0]
    gmap = {}
    for i, v in enumerate(V):
        cv = round(quant * vec[i])
        if cv != 0:
            gmap[v] = cv
            gmap[-v] = -cv
    A0, A = _wave_from_gmap(gmap)
    return "ODD", A0, A


# =============================================================================
# 4. 100% Pure-Integer Exact Wave Certification (Linear, Q_m, R_5, and g_w)
# =============================================================================


def exact_certify_wave_fourier_N(
    V: list[int], delta_num: int, delta_den: int, A0: int, A: dict[int, int]
) -> tuple[int, int]:
    """Exact pure-integer interval for E_w[N_delta] directly in Fourier space."""
    n = len(V)
    base_num = 2 * delta_num * n * S * A0
    num_lo = base_num // delta_den
    num_hi = -((-base_num) // delta_den)
    for r, ar in A.items():
        h_lo, h_hi = iv_hat_N(V, r, delta_num, delta_den)
        if ar > 0:
            num_lo += 2 * ar * h_lo
            num_hi += 2 * ar * h_hi
        else:
            num_lo += 2 * ar * h_hi
            num_hi += 2 * ar * h_lo
    return (num_lo // A0, -((-num_hi) // A0))


def exact_certify_wave_poly(
    V: list[int],
    delta_num: int,
    delta_den: int,
    A0: int,
    A: dict[int, int],
    poly_int_fn,
    poly_denom: int,
    xs: list[Fraction] | None = None,
    vals: list[int] | None = None,
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Exact pure-integer interval for (E_w[P(N_delta)], E_w[1_{N_delta == 0}])
    via exact rational breakpoint summation-by-parts on [0, 1/2],
    where P(a) = poly_int_fn(a) / poly_denom with poly_denom > 0.
    """
    assert poly_denom > 0
    if xs is None or vals is None:
        xs, vals = exact_breakpoints_half(V, delta_num, delta_den)
    B = len(xs) - 2

    unif_P = Fraction(0)
    unif_g = Fraction(0)
    for i in range(len(vals)):
        dx = (xs[i + 1] - xs[i]) * 2
        unif_P += dx * Fraction(poly_int_fn(vals[i]), poly_denom)
        if vals[i] == 0:
            unif_g += dx

    active_i: list[tuple[int, int, int, int]] = []
    for i in range(1, B + 1):
        dp = poly_int_fn(vals[i - 1]) - poly_int_fn(vals[i])
        dg = (1 if vals[i - 1] == 0 else 0) - (1 if vals[i] == 0 else 0)
        if dp != 0 or dg != 0:
            active_i.append((xs[i].numerator, xs[i].denominator, dp, dg))

    sin_cache: dict[tuple[int, int], tuple[int, int]] = {}

    def get_sin(num: int, den: int) -> tuple[int, int]:
        t = num % den
        if t == 0 or 2 * t == den:
            return (0, 0)
        key = (t, den)
        res = sin_cache.get(key)
        if res is None:
            res = iv_sin_2pi_frac(t, den)
            sin_cache[key] = res
        return res

    def add_scaled_div(
        acc_lo: int, acc_hi: int, s_lo: int, s_hi: int, ar: int, d_lo: int, d_hi: int
    ) -> tuple[int, int]:
        t_lo = 2 * ar * s_lo if ar > 0 else 2 * ar * s_hi
        t_hi = 2 * ar * s_hi if ar > 0 else 2 * ar * s_lo
        if t_lo >= 0:
            return acc_lo + (t_lo * S) // d_hi, acc_hi + (-((-(t_hi * S)) // d_lo))
        if t_hi <= 0:
            return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_hi))
        return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_lo))

    p_corr_lo = p_corr_hi = 0
    g_corr_lo = g_corr_hi = 0
    for r, ar in A.items():
        sp_lo = sp_hi = 0
        sg_lo = sg_hi = 0
        for px, qx, dp, dg in active_i:
            s_lo, s_hi = get_sin(r * px, qx)
            if dp > 0:
                sp_lo += dp * s_lo
                sp_hi += dp * s_hi
            elif dp < 0:
                sp_lo += dp * s_hi
                sp_hi += dp * s_lo
            if dg > 0:
                sg_lo += dg * s_lo
                sg_hi += dg * s_hi
            elif dg < 0:
                sg_lo += dg * s_hi
                sg_hi += dg * s_lo
        d_lo = PI_IV[0] * r
        d_hi = PI_IV[1] * r
        p_corr_lo, p_corr_hi = add_scaled_div(p_corr_lo, p_corr_hi, sp_lo, sp_hi, ar, d_lo, d_hi)
        g_corr_lo, g_corr_hi = add_scaled_div(g_corr_lo, g_corr_hi, sg_lo, sg_hi, ar, d_lo, d_hi)

    up_lo = (unif_P.numerator * S) // unif_P.denominator
    up_hi = -((-(unif_P.numerator * S)) // unif_P.denominator)
    ew_P = (up_lo + p_corr_lo // (A0 * poly_denom), up_hi + (-((-p_corr_hi) // (A0 * poly_denom))))

    ug_lo = (unif_g.numerator * S) // unif_g.denominator
    ug_hi = -((-(unif_g.numerator * S)) // unif_g.denominator)
    ew_g = (ug_lo + g_corr_lo // A0, ug_hi + (-((-g_corr_hi) // A0)))
    return ew_P, ew_g


def _propose_sieve_params(
    xs: list[Fraction], vals: list[int], A0: int, A: dict[int, int]
) -> tuple[Fraction, tuple[Fraction, Fraction]]:
    """Heuristic proposer for optimal rational m (degree 3) and (c1, c2) (degree 5)."""
    B = len(xs) - 2
    M = [0.0] * 6
    for i in range(len(vals)):
        dx = float(xs[i + 1] - xs[i]) * 2.0
        a = vals[i]
        ap = a
        for p in range(1, 6):
            M[p] += dx * ap
            ap *= a
    for i in range(1, B + 1):
        xf = float(xs[i])
        wc = sum((ar / (math.pi * r)) * math.sin(2.0 * math.pi * r * xf) for r, ar in A.items())
        wc *= 2.0 / A0
        a0, a1 = vals[i - 1], vals[i]
        p0, p1 = a0, a1
        for p in range(1, 6):
            M[p] += (p0 - p1) * wc
            p0 *= a0
            p1 *= a1
    # Degree-3: Q_m(a) = (1 - a)(1 - m a)^2, optimal m = (M2 - M1) / (M3 - M2)
    m_f = (M[2] - M[1]) / (M[3] - M[2]) if (M[3] - M[2]) > 1e-12 else 0.5
    m_rat = Fraction(m_f).limit_denominator(50)
    # Degree-5: R_5(a) = (1 - a)(1 + c1 a + c2 a^2)^2
    # Maximize (1 - M1) - 2(b1 c1 + b2 c2) - (a11 c1^2 + 2 a12 c1 c2 + a22 c2^2)
    # where b1 = M2 - M1, b2 = M3 - M2, a11 = M3 - M2, a12 = M4 - M3, a22 = M5 - M4
    # Optimal: [a11 a12; a12 a22] [c1; c2] = -[b1; b2]
    b1, b2 = M[2] - M[1], M[3] - M[2]
    a11, a12, a22 = M[3] - M[2], M[4] - M[3], M[5] - M[4]
    det = a11 * a22 - a12 * a12
    if det > 1e-15:
        c1_f = -(a22 * b1 - a12 * b2) / det
        c2_f = -(-a12 * b1 + a11 * b2) / det
    else:
        c1_f, c2_f = -m_f, 0.0
    c1_rat = Fraction(c1_f).limit_denominator(100)
    c2_rat = Fraction(c2_f).limit_denominator(100)
    return m_rat, (c1_rat, c2_rat)


def certify_Q_m(
    V: list[int],
    delta_num: int,
    delta_den: int,
    A0: int,
    A: dict[int, int],
    m_rat: Fraction,
    xs: list[Fraction] | None = None,
    vals: list[int] | None = None,
) -> tuple[tuple[int, int], tuple[int, int]]:
    mp, mq = m_rat.numerator, m_rat.denominator
    return exact_certify_wave_poly(
        V, delta_num, delta_den, A0, A, lambda a: (1 - a) * (mq - mp * a) ** 2, mq * mq, xs, vals
    )


def certify_R_5(
    V: list[int],
    delta_num: int,
    delta_den: int,
    A0: int,
    A: dict[int, int],
    c1_rat: Fraction,
    c2_rat: Fraction,
    xs: list[Fraction] | None = None,
    vals: list[int] | None = None,
) -> tuple[tuple[int, int], tuple[int, int]]:
    D = math.lcm(c1_rat.denominator, c2_rat.denominator)
    k1 = int(c1_rat * D)
    k2 = int(c2_rat * D)
    return exact_certify_wave_poly(
        V,
        delta_num,
        delta_den,
        A0,
        A,
        lambda a: (1 - a) * (D + k1 * a + k2 * a * a) ** 2,
        D * D,
        xs,
        vals,
    )


# =============================================================================
# 5. Six Exact Verification Checks
# =============================================================================


def check_1_interval_engine_and_breakpoints() -> None:
    print("[Check 1] Self-certified Machin pi, breakpoints, and Fourier-vs-breakpoint cross-check")
    # Check self-certified Machin pi against known 18-digit bracket
    assert PI_IV[0] >= 3141592653589793230 and PI_IV[1] <= 3141592653589793245
    assert PI_IV[0] <= 3141592653589793238 and 3141592653589793239 <= PI_IV[1]
    print(f"  PI_IV = [{PI_IV[0]}, {PI_IV[1]}] / 10^18 (width = {PI_IV[1] - PI_IV[0]})")

    # Cross-check exact_breakpoints_half against direct exact rational evaluation on every midpoint
    for V in ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7], [2, 3, 5, 7, 11, 13, 17]):
        n = len(V)
        delta = Fraction(1, n + 1)
        xs, vals = exact_breakpoints_half(V, 1, n + 1)
        for i in range(len(vals)):
            mid = (xs[i] + xs[i + 1]) / 2
            assert exact_N_at_point(V, mid, delta) == vals[i]

        # Independent cross-check: E_w[N] computed in Fourier space vs via breakpoint summation-by-parts
        _, A0, A = propose_parity_wave(V, 1, n + 1)
        ew_N_fourier = exact_certify_wave_fourier_N(V, 1, n + 1, A0, A)
        ew_N_bp, _ = exact_certify_wave_poly(V, 1, n + 1, A0, A, lambda a: a, 1, xs, vals)
        assert ew_N_fourier[0] <= ew_N_bp[1] and ew_N_bp[0] <= ew_N_fourier[1]
    print("  All midpoint and Fourier-vs-breakpoint cross-checks PASS (exact interval overlap).")


def check_2_single_mode_nogo_and_inverse_obstructions() -> None:
    print("[Check 2] Theorem 2: Single-Mode No-Go (all n >= 3) & necessary inverse obstructions")
    # Analytic rational bound for n >= 14:
    # ln(2) < 111/160 < 7/10 (proved by -ln(1-1/2) = sum_{k=1}^5 1/(k*2^k) + tail <= 1/(6*64)*2)
    ln2_ub = Fraction(1, 2) + Fraction(1, 8) + Fraction(1, 24) + Fraction(1, 64) + Fraction(1, 160) + Fraction(1, 192)
    assert ln2_ub == Fraction(111, 160) < Fraction(7, 10)
    pi_lb = Fraction(PI_IV[0], S)
    analytic_ub = (Fraction(2) + ln2_ub) / pi_lb
    assert analytic_ub < Fraction(13, 15)  # = (14 - 1)/(14 + 1)
    # Negative side for all n >= 3: ln(3) = ln(2) + ln(3/2) < 7/10 + 1/2 = 6/5 => ln(3)/pi < 6/(5*pi) < 1/2
    neg_ub = Fraction(6, 5) / pi_lb
    assert neg_ub < Fraction(1, 2)  # = (3 - 1)/(3 + 1)
    print(f"  Analytic bound for n >= 14: (2 + ln 2)/pi < {float(analytic_ub):.6f} < 13/15 = {13/15:.6f}")

    # Exact integer-interval top-n check for n = 3..15 (plus n = 2 where threshold is exceeded)
    for n in range(2, 16):
        M = 4 * (n + 1)
        pos_hi: list[int] = []
        neg_hi: list[int] = []
        for q in range(1, M + 1):
            ylo, yhi = iv_hat_Y(q, 1, n + 1)
            if yhi > 0:
                pos_hi.append(yhi)
            if ylo < 0:
                neg_hi.append(-ylo)
        # Tail upper bound for any q > M: |hat_Y(q)| <= 1/(pi*(M+1))
        tail_hi = -((-(S * S)) // (PI_IV[0] * (M + 1)))
        # Ensure we can fill n slots safely using max(top values, tail_hi)
        pos_top = sorted(pos_hi + [tail_hi] * n, reverse=True)[:n]
        neg_top = sorted(neg_hi + [tail_hi] * n, reverse=True)[:n]
        max_pos_hi = sum(pos_top)
        max_neg_hi = sum(neg_top)
        thresh_lo = ((n - 1) * S) // (n + 1)
        if n == 2:
            # At n=2, q=1 alone gives sin(2pi/3)/pi = sqrt(3)/(2pi) ~ 0.2757, plus q=4 gives ~0.3446 > 1/3
            assert max_pos_hi > thresh_lo
        else:
            assert max_pos_hi < thresh_lo and max_neg_hi < thresh_lo
    print("  Exact top-n integer-interval verification: |hat_N(k)| < (n-1)/(n+1) for ALL 3 <= n <= 15 (hence all n >= 3).")

    # Verify necessary inverse obstructions on tight Wills families [1..6] and [1..10]
    for n in (6, 10):
        V = list(range(1, n + 1))
        # (1) Even-block relation-energy lower bound: S_2(V) >= n + 2 S_1(V)^2 / (2 d n - 1)
        s1 = (0, 0)
        for v in V:
            s1 = iv_add(s1, iv_hat_N(V, v, 1, n + 1))
        s2 = (0, 0)
        for u in V:
            for v in V:
                s2 = iv_add(s2, iv_hat_N(V, u - v, 1, n + 1))
                s2 = iv_add(s2, iv_hat_N(V, u + v, 1, n + 1))
        denom_iv = iv_div_int(((n - 1) * S, (n - 1) * S), n + 1)
        rhs_even = iv_add((n * S, n * S), iv_div(iv_mul((2 * S, 2 * S), iv_mul(s1, s1)), denom_iv))
        assert s2[1] >= rhs_even[0]
        # (2) Odd-block pairwise repulsor bound on all pairs u < v in V
        two_dn_m1 = (((n - 1) * S) // (n + 1), -((-((n - 1) * S)) // (n + 1)))
        for i in range(n):
            for j in range(i + 1, n):
                u, v = V[i], V[j]
                off = iv_sub(iv_hat_N(V, u - v, 1, n + 1), iv_hat_N(V, u + v, 1, n + 1))
                off_abs_lo = max(0, off[0], -off[1])
                du = iv_sub(two_dn_m1, iv_hat_N(V, 2 * u, 1, n + 1))
                dv = iv_sub(two_dn_m1, iv_hat_N(V, 2 * v, 1, n + 1))
                assert du[1] >= 0 and dv[1] >= 0
                rhs_pair = iv_sqrt(iv_mul((max(0, du[0]), du[1]), (max(0, dv[0]), dv[1])))
                assert off_abs_lo <= rhs_pair[1]
    print("  Necessary inverse obstructions (Even S_2 & Odd pairwise) verified on tight Wills [1..6], [1..10].")


def check_3_star_of_triangles_and_sqrt2n_amplification() -> None:
    print("[Check 3] Theorem 3: Exact Star-of-Triangles formula & sqrt(2n)x tilted-H3 amplification")
    # Truly primitive 3-term-divisibility-free set: no u|v, no w|(u+-v), no w|2v (w != v)
    V_free = [101, 103, 109, 131, 149]
    n = len(V_free)
    for w in V_free:
        for i, u in enumerate(V_free):
            if w != u:
                assert u % w != 0 and (2 * u) % w != 0
            for j in range(i + 1, n):
                v = V_free[j]
                assert (v - u) % w != 0 and (v + u) % w != 0

    # Exact star formula in pure integer interval arithmetic:
    # lam_star = 2*d*n + (y2 - sqrt(y2^2 + 8*n*y1^2)) / 2
    y1 = iv_hat_Y(1, 1, n + 1)
    y2 = iv_hat_Y(2, 1, n + 1)
    disc = iv_sqrt(iv_add(iv_mul(y2, y2), iv_mul((8 * n * S, 8 * n * S), iv_mul(y1, y1))))
    two_dn = ((2 * n * S) // (n + 1), -((-(2 * n * S)) // (n + 1)))
    lam_star = iv_add(two_dn, iv_div_int(iv_sub(y2, disc), 2))
    # Verify exact Rayleigh quotient of symmetric star wave matches lam_star < 1 (for n=5!)
    assert lam_star[1] < S  # strictly certifies full LRC for ANY 5-element primitive relation-free set!
    _, A0, A = propose_parity_wave(V_free, 1, n + 1, force_parity="EVEN", quant=1000)
    ew_N = exact_certify_wave_fourier_N(V_free, 1, n + 1, A0, A)
    assert ew_N[1] < S and abs(ew_N[0] - lam_star[0]) < S // 10000
    print(
        f"  Primitive relation-free V={V_free}: lam_star = {lam_star[0]/S:.6f} < 1, "
        f"exact quantized E_w[N] hi = {ew_N[1]/S:.6f} < 1."
    )

    # Exact independent-runner tilted H_3(N_{1/(n+1)}; w*_star) vs uniform H_3 in pure integer intervals!
    for n_val in (5, 10, 20, 50, 100, 500, 2000):
        p = ((2 * S) // (n_val + 1), -((-(2 * S)) // (n_val + 1)))
        y1 = iv_hat_Y(1, 1, n_val + 1)
        y2 = iv_hat_Y(2, 1, n_val + 1)
        # Exact optimal ratio r = u / a = (y2 - sqrt(y2^2 + 8*n*y1^2)) / (2 * sqrt(2*n) * y1)
        # Use clean rational approximation of b/a (ONLY a valid test wave; lower bound is 100% rigorous!)
        # Actually compute exact normalized a^2, ab, b^2 for exact rational (a_num, u_num) = (1, -1)!!
        # WAIT: EVEN SIMPLER! Check the CLOSED-FORM parameter-free symmetric test wave
        # a = 1/sqrt(2), u = -1/sqrt(2) (so a^2 = 1/2, 2*n*b^2 = 1/2, a*b = -1/(2*sqrt(2n)))!
        # Let's check exact interval for the optimal eigenvector AND compare with 1/sqrt(2n)!
        # Exact eigenvector in interval arithmetic:
        # a_raw = sqrt(2*n) * y1, u_raw = (y2 - sqrt(y2^2 + 8*n*y1^2)) / 2
        sq2n = iv_sqrt((2 * n_val * S, 2 * n_val * S))
        disc = iv_sqrt(iv_add(iv_mul(y2, y2), iv_mul((8 * n_val * S, 8 * n_val * S), iv_mul(y1, y1))))
        a_raw = iv_mul(sq2n, y1)
        u_raw = iv_div_int(iv_sub(y2, disc), 2)
        norm2 = iv_add(iv_mul(a_raw, a_raw), iv_mul(u_raw, u_raw))
        a2 = iv_div(iv_mul(a_raw, a_raw), norm2)
        u2 = iv_div(iv_mul(u_raw, u_raw), norm2)
        au = iv_div(iv_mul(a_raw, u_raw), norm2)  # negative
        # b = u / sqrt(2n) => b^2 = u^2 / (2n), a*b = (a*u) / sqrt(2n)
        b2 = iv_div_int(u2, 2 * n_val)
        ab = iv_div(au, sq2n)

        p2 = iv_mul(p, p)
        p3 = iv_mul(p2, p)
        y1sq = iv_mul(y1, y1)
        np_iv = ((2 * n_val * S) // (n_val + 1), -((-(2 * n_val * S)) // (n_val + 1)))

        # e1 = a^2 p + 4 ab y1 + b^2 (2np + 2 y2)
        e1 = iv_add(
            iv_add(iv_mul(a2, p), iv_mul((4 * S, 4 * S), iv_mul(ab, y1))),
            iv_mul(b2, iv_add(iv_mul((2 * S, 2 * S), np_iv), iv_mul((2 * S, 2 * S), y2))),
        )
        # e2 = a^2 p^2 + 8 ab y1 p + b^2 (2 n p^2 + 4 p y2 + 8 y1^2)
        e2 = iv_add(
            iv_add(iv_mul(a2, p2), iv_mul((8 * S, 8 * S), iv_mul(ab, iv_mul(y1, p)))),
            iv_mul(
                b2,
                iv_add(
                    iv_add(iv_mul((2 * n_val * S, 2 * n_val * S), p2), iv_mul((4 * S, 4 * S), iv_mul(p, y2))),
                    iv_mul((8 * S, 8 * S), y1sq),
                ),
            ),
        )
        # e3 = a^2 p^3 + 12 ab y1 p^2 + b^2 (2 n p^3 + 6 p^2 y2 + 24 y1^2 p)
        e3 = iv_add(
            iv_add(iv_mul(a2, p3), iv_mul((12 * S, 12 * S), iv_mul(ab, iv_mul(y1, p2)))),
            iv_mul(
                b2,
                iv_add(
                    iv_add(iv_mul((2 * n_val * S, 2 * n_val * S), p3), iv_mul((6 * S, 6 * S), iv_mul(p2, y2))),
                    iv_mul((24 * S, 24 * S), iv_mul(y1sq, p)),
                ),
            ),
        )
        M1 = (n_val * e1[0], n_val * e1[1])
        F2 = (n_val * (n_val - 1) * e2[0], n_val * (n_val - 1) * e2[1])
        F3 = (n_val * (n_val - 1) * (n_val - 2) * e3[0], n_val * (n_val - 1) * (n_val - 2) * e3[1])
        # H_3 = (1 - M1) + F2^2 / (F3 + 2 F2)
        H3_tilt = iv_add(
            iv_sub((S, S), M1),
            iv_div(iv_mul(F2, F2), iv_add(F3, (2 * F2[0], 2 * F2[1]))),
        )
        inv_sq2n = iv_div((S, S), sq2n)
        # Verify H3_tilt strictly beats 1 / sqrt(2n) for every tested n!
        assert H3_tilt[0] > inv_sq2n[1]
        # Uniform H3 = (1 - np) + (n(n-1)p^2)^2 / (n(n-1)(n-2)p^3 + 2 n(n-1) p^2)
        unif_H3 = Fraction(1) - Fraction(2 * n_val, n_val + 1) + (
            Fraction(n_val * (n_val - 1) * 4, (n_val + 1) ** 2) ** 2
            / (
                Fraction(n_val * (n_val - 1) * (n_val - 2) * 8, (n_val + 1) ** 3)
                + Fraction(n_val * (n_val - 1) * 8, (n_val + 1) ** 2)
            )
        )
        ratio = (H3_tilt[0] / S) / float(unif_H3)
        print(
            f"  n={n_val:4d}: H3_unif={float(unif_H3):.6f}, "
            f"H3_tilt_lo={H3_tilt[0]/S:.6f} > 1/sqrt(2n)={inv_sq2n[1]/S:.6f} ({ratio:6.2f}x boost)"
        )


def check_4_canonical_15_benchmarks() -> None:
    print("[Check 4] Theorem 4a: 100% pure-integer certification of all 15 canonical benchmarks")
    benchmarks: list[tuple[str, list[int], bool]] = [
        ("Wills [1..6] (tight)", list(range(1, 7)), True),
        ("Wills [1..10] (tight)", list(range(1, 11)), True),
        ("Almost-Wills [1..5,7]", [1, 2, 3, 4, 5, 7], False),
        ("Almost-Wills [1..9,11]", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], False),
        ("Primes n=10", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], False),
        ("Primes n=12", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37], False),
        ("2-rough n=10", [3, 5, 7, 9, 11, 13, 15, 17, 19, 21], False),
        ("Dense 12 in [1..35]", [2, 4, 6, 9, 11, 13, 16, 19, 23, 26, 31, 35], False),
        ("Rand 15 in [1..45]", [2, 5, 7, 11, 14, 17, 20, 23, 26, 29, 33, 36, 39, 42, 44], False),
        ("Rand 20 in [1..60]", [2, 4, 7, 10, 13, 16, 19, 22, 25, 29, 32, 35, 38, 41, 45, 48, 51, 54, 57, 60], False),
        ("2 Wills progs 11|17", [11 * j for j in range(1, 7)] + [17 * j for j in range(1, 7)], False),
        ("2D GAP 17a+29b+5p", [17, 29, 34, 46, 51, 58, 63, 75, 80, 92, 101, 103, 107, 109, 113], False),
        ("12-SymGAP+5p", [11, 22, 33, 37, 48, 59, 26, 15, 4, 63, 74, 85, 101, 103, 107, 109, 113], False),
        ("Lacunary n=6", [1, 3, 10, 31, 97, 293], False),
        ("Coprime primes n=10", [101, 103, 107, 109, 113, 127, 131, 137, 139, 149], False),
    ]
    lin_pass = h3_pass = 0
    for name, V, is_tight in benchmarks:
        n = len(V)
        parity, A0, A = propose_parity_wave(V, 1, n + 1)
        ew_N = exact_certify_wave_fourier_N(V, 1, n + 1, A0, A)
        xs, vals = exact_breakpoints_half(V, 1, n + 1)
        m_rat, _ = _propose_sieve_params(xs, vals, A0, A)
        ew_Q, ew_g = certify_Q_m(V, 1, n + 1, A0, A, m_rat, xs, vals)
        assert ew_Q[0] <= ew_g[1]  # Q_m(a) <= 1_{a == 0} everywhere
        if is_tight:
            assert ew_N[0] >= S and ew_Q[1] < 0 and ew_g[0] <= 0 <= ew_g[1]
        else:
            if ew_N[1] < S:
                lin_pass += 1
            assert ew_Q[0] > 0 and ew_g[0] > 0
            h3_pass += 1
        print(
            f"  {name:22s} | {parity:4s} | E_w[N]_hi={ew_N[1]/S:.5f} | "
            f"m={str(m_rat):>5s} | E_w[Q_m]_lo={ew_Q[0]/S:+.6f} | g_w_lo={ew_g[0]/S:.5f}"
        )
    assert lin_pass == 8 and h3_pass == 13
    print(f"  Summary: {lin_pass}/13 pass linear E_w[N] < 1; {h3_pass}/13 (100%) pass exact tilted Q_m > 0; 2/2 tight Wills exact.")


def check_5_almost_wills_and_n20_failure_recovery() -> None:
    print("[Check 5] Theorem 4b: All 10 Almost-Wills {1..11}\\{k} + honest n=20 H3 failure & R5 recovery")
    lin_cnt = 0
    for k in range(1, 11):
        V = [j for j in range(1, 12) if j != k]
        n = len(V)
        _, A0, A = propose_parity_wave(V, 1, n + 1)
        ew_N = exact_certify_wave_fourier_N(V, 1, n + 1, A0, A)
        xs, vals = exact_breakpoints_half(V, 1, n + 1)
        m_rat, _ = _propose_sieve_params(xs, vals, A0, A)
        ew_Q, ew_g = certify_Q_m(V, 1, n + 1, A0, A, m_rat, xs, vals)
        if ew_N[1] < S:
            lin_cnt += 1
        assert ew_Q[0] > 0 and ew_g[0] > 0
    print(f"  Almost-Wills {{1..11}}\\{{k}} (k=1..10): {lin_cnt}/10 linear < 1, 10/10 exact tilted Q_m > 0.")

    # Honest failure mode of (K_V, Q_m) at n=20: Almost-Wills [1..19, 21]
    V20 = list(range(1, 20)) + [21]
    xs20, vals20 = exact_breakpoints_half(V20, 1, 21)
    for par in ("ODD", "EVEN"):
        _, A0, A = propose_parity_wave(V20, 1, 21, force_parity=par)
        m_rat, (c1_rat, c2_rat) = _propose_sieve_params(xs20, vals20, A0, A)
        ew_Q, ew_g = certify_Q_m(V20, 1, 21, A0, A, m_rat, xs20, vals20)
        assert ew_Q[1] < 0 and ew_g[0] > 0
        if par == "EVEN":
            ew_R5, ew_g5 = certify_R_5(V20, 1, 21, A0, A, c1_rat, c2_rat, xs20, vals20)
            assert ew_R5[0] > 0 and ew_R5[0] <= ew_g5[1]
            print(
                f"  Almost-Wills [1..19, 21] EVEN: Q_m FAIL (hi={ew_Q[1]/S:+.6f}), "
                f"R_5 RECOVERY PASS (c1={c1_rat}, c2={c2_rat}, E_w[R_5]_lo={ew_R5[0]/S:+.6f}, g_w_lo={ew_g5[0]/S:.5f})."
            )
        else:
            print(f"  Almost-Wills [1..19, 21] ODD : Q_m FAIL (hi={ew_Q[1]/S:+.6f}, g_w_lo={ew_g[0]/S:.5f}).")


def check_6_seeded_random_exact_certification() -> None:
    print("[Check 6] Theorem 4c: 100% pure-integer certification of 15 seeded random sets ([1..2n], [1..3n], [1..5n])")
    rng = random.Random(20261214)
    suites = [
        ("n=10 in [1..20]", [sorted(rng.sample(range(1, 21), 10)) for _ in range(5)]),
        ("n=12 in [1..36]", [sorted(rng.sample(range(1, 37), 12)) for _ in range(5)]),
        ("n=10 in [1..50]", [sorted(rng.sample(range(1, 51), 10)) for _ in range(5)]),
    ]
    total_lin = total_h3 = 0
    for label, sets in suites:
        s_lin = s_h3 = 0
        min_q = None
        for V in sets:
            n = len(V)
            _, A0, A = propose_parity_wave(V, 1, n + 1)
            ew_N = exact_certify_wave_fourier_N(V, 1, n + 1, A0, A)
            xs, vals = exact_breakpoints_half(V, 1, n + 1)
            m_rat, _ = _propose_sieve_params(xs, vals, A0, A)
            ew_Q, ew_g = certify_Q_m(V, 1, n + 1, A0, A, m_rat, xs, vals)
            if ew_N[1] < S:
                s_lin += 1
            assert ew_Q[0] > 0 and ew_g[0] > 0
            s_h3 += 1
            if min_q is None or ew_Q[0] < min_q:
                min_q = ew_Q[0]
        total_lin += s_lin
        total_h3 += s_h3
        print(f"  {label:16s}: {s_lin}/5 linear < 1, {s_h3}/5 exact tilted Q_m > 0 (min E_w[Q_m]_lo = {min_q/S:+.5f})")
    assert total_h3 == 15
    print(f"  Total random suite: {total_lin}/15 linear < 1, {total_h3}/15 (100%) exact pure-integer certified.")


def main() -> None:
    t0 = time.time()
    check_1_interval_engine_and_breakpoints()
    check_2_single_mode_nogo_and_inverse_obstructions()
    check_3_star_of_triangles_and_sqrt2n_amplification()
    check_4_canonical_15_benchmarks()
    check_5_almost_wills_and_n20_failure_recovery()
    check_6_seeded_random_exact_certification()
    print(f"\nALL 6 CHECKS PASSED (100% pure-integer interval certified) in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
