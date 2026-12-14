"""Exact pure-integer interval verifier for the Operator-Valued Block-Toeplitz-Hankel
Sieve S_{K, k}(V; delta) = (I - T_K) + B_K^* D_K^{-1} B_K, Spatially Adaptive
Annihilation, Strict Tight-Set Negative-Definiteness, Single-Mode Barrier Breaking,
and Exhaustive Pure-Integer Certification for the Lonely Runner Conjecture.

Evidence discipline:
- Floating-point Cholesky and Jacobi are used ONLY as untrusted heuristic
  proposers to produce integer Fourier amplitude pairs (g0, g1) on K_V.
- EVERY certification assertion uses 100% exact Python integer interval
  arithmetic (self-certified 1-ulp Machin pi + alternating Taylor bounds +
  exact rational breakpoint summation-by-parts) with ZERO floating-point trust.
"""

from __future__ import annotations

import itertools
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
    assert b[0] > 0
    a0, a1 = a
    b0, b1 = b
    if a0 >= 0:
        return ((a0 * S) // b1, -((-(a1 * S)) // b0))
    if a1 <= 0:
        return ((a0 * S) // b0, -((-(a1 * S)) // b1))
    return ((a0 * S) // b0, -((-(a1 * S)) // b0))


def iv_sqrt(a: tuple[int, int]) -> tuple[int, int]:
    assert a[0] >= 0
    lo = math.isqrt(a[0] * S)
    hi = math.isqrt(a[1] * S)
    if hi * hi < a[1] * S:
        hi += 1
    assert lo * lo <= a[0] * S and hi * hi >= a[1] * S
    return (lo, hi)


def compute_pi_iv() -> tuple[int, int]:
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
                hi += -((-S_HI) // ((2 * j + 3) * pow_k * k * k))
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
    return ((16 * a5[0] - 4 * a239[1]) // G, -((-(16 * a5[1] - 4 * a239[0])) // G))


PI_IV = compute_pi_iv()


def iv_sin_cos_small(th: tuple[int, int], is_cos: bool) -> tuple[int, int]:
    assert 0 <= th[0] <= th[1] <= S
    th2 = iv_mul(th, th)
    cur = (S, S) if is_cos else th
    k = 0 if is_cos else 1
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
    assert m >= 1 and delta_num > 0 and delta_den > 0
    s_lo, s_hi = iv_sin_2pi_frac(m * delta_num, delta_den)
    d_lo = PI_IV[0] * m
    d_hi = PI_IV[1] * m
    if s_lo >= 0:
        return ((s_lo * S) // d_hi, -((-(s_hi * S)) // d_lo))
    if s_hi <= 0:
        return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_hi))
    return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_lo))


# =============================================================================
# 2. Exact Rational Breakpoints & Direct Pointwise Verification
# =============================================================================


def exact_breakpoints_half(
    V: list[int], delta_num: int, delta_den: int
) -> tuple[list[Fraction], list[int]]:
    assert 0 < 2 * delta_num < delta_den
    events: dict[Fraction, int] = {}
    for v in V:
        assert v >= 1
        den_v = delta_den * v
        p0 = Fraction(delta_num, den_v)
        if p0 < Fraction(1, 2):
            events[p0] = events.get(p0, 0) - 1
        for k in range(1, (v // 2) + 2):
            ne = k * delta_den - delta_num
            if 0 < 2 * ne < den_v:
                pe = Fraction(ne, den_v)
                events[pe] = events.get(pe, 0) + 1
            nl = k * delta_den + delta_num
            if 0 < 2 * nl < den_v:
                pl = Fraction(nl, den_v)
                events[pl] = events.get(pl, 0) - 1
    pts = sorted(events.keys())
    xs = [Fraction(0)] + pts + [Fraction(1, 2)]
    vals: list[int] = [len(V)]
    cur = len(V)
    for p in pts:
        cur += events[p]
        vals.append(cur)
    return xs, vals


def exact_N_at_point(V: list[int], x: Fraction, delta: Fraction) -> int:
    cnt = 0
    for v in V:
        vx = v * x
        frac = vx - (vx.numerator // vx.denominator)
        dist = frac if frac <= Fraction(1, 2) else Fraction(1) - frac
        if dist < delta:
            cnt += 1
    return cnt


def iv_hat_poly_N(
    xs: list[Fraction], vals: list[int], poly_int_fn, poly_denom: int, k: int
) -> tuple[int, int]:
    """Exact pure-integer interval for hat_{P(N)}(k) where P(a) = poly_int_fn(a)/poly_denom."""
    assert poly_denom > 0
    k = abs(k)
    if k == 0:
        u = Fraction(0)
        for i in range(len(vals)):
            u += (xs[i + 1] - xs[i]) * 2 * Fraction(poly_int_fn(vals[i]), poly_denom)
        return ((u.numerator * S) // u.denominator, -((-(u.numerator * S)) // u.denominator))
    B = len(xs) - 2
    s_lo = s_hi = 0
    for i in range(1, B + 1):
        dp = poly_int_fn(vals[i - 1]) - poly_int_fn(vals[i])
        if dp == 0:
            continue
        sn_lo, sn_hi = iv_sin_2pi_frac(k * xs[i].numerator, xs[i].denominator)
        if dp > 0:
            s_lo += dp * sn_lo
            s_hi += dp * sn_hi
        else:
            s_lo += dp * sn_hi
            s_hi += dp * sn_lo
    d_lo = PI_IV[0] * k * poly_denom
    d_hi = PI_IV[1] * k * poly_denom
    if s_lo >= 0:
        return ((s_lo * S) // d_hi, -((-(s_hi * S)) // d_lo))
    if s_hi <= 0:
        return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_hi))
    return ((s_lo * S) // d_lo, -((-(s_hi * S)) // d_lo))


# =============================================================================
# 3. Untrusted Float Heuristic Proposer for Operator Schur Complement S_{K_V, 1}
# =============================================================================


def _jacobi_eigh(A: list[list[float]], max_iter: int = 35000, tol: float = 1e-13):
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


def _cholesky_solve(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    m = len(A)
    L = [[0.0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1):
            s = A[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = math.sqrt(max(s, 1e-15)) if i == j else s / L[j][j]
    p = len(B[0])
    Y = [[0.0] * p for _ in range(m)]
    for i in range(m):
        inv_d = 1.0 / L[i][i]
        for col in range(p):
            Y[i][col] = (B[i][col] - sum(L[i][k] * Y[k][col] for k in range(i))) * inv_d
    X = [[0.0] * p for _ in range(m)]
    for i in range(m - 1, -1, -1):
        inv_d = 1.0 / L[i][i]
        for col in range(p):
            X[i][col] = (Y[i][col] - sum(L[k][i] * X[k][col] for k in range(i + 1, m))) * inv_d
    return X


def _hat_fn_f(xs: list[Fraction], vals: list[int], fn, freqs: set[int]) -> dict[int, float]:
    B = len(xs) - 2
    pvals = [fn(a) for a in vals]
    res = {0: sum(2.0 * float(xs[i + 1] - xs[i]) * pvals[i] for i in range(len(vals)))}
    jumps = [
        (float(xs[i]), pvals[i - 1] - pvals[i])
        for i in range(1, B + 1)
        if pvals[i - 1] != pvals[i]
    ]
    for k in freqs:
        ak = abs(k)
        if ak == 0 or ak in res:
            continue
        res[ak] = sum(dp * math.sin(2.0 * math.pi * ak * x) for x, dp in jumps) / (math.pi * ak)
    return res


def _build_parity_blocks(V: list[int], h: dict[int, float]):
    n = len(V)
    sq2 = math.sqrt(2.0)
    Mp = [[0.0] * (n + 1) for _ in range(n + 1)]
    Mp[0][0] = h[0]
    for i, u in enumerate(V):
        Mp[0][i + 1] = Mp[i + 1][0] = sq2 * h[u]
        for j, v in enumerate(V):
            Mp[i + 1][j + 1] = h[abs(u - v)] + h[u + v]
    Mm = [[h[abs(u - v)] - h[u + v] for v in V] for u in V]
    return Mp, Mm


def propose_two_waves(
    V: list[int],
    xs: list[Fraction],
    vals: list[int],
    force_parity: str | None = None,
    quant: int = 1000,
) -> tuple[str, dict[int, int], dict[int, int]]:
    """Heuristic proposer returning (parity, g0, g1) on K_V = {0} U (+-V)."""
    n = len(V)
    sq2 = math.sqrt(2.0)
    freqs = {0}
    for u in V:
        freqs.add(u)
        for v in V:
            freqs.add(abs(u - v))
            freqs.add(u + v)
    h0 = _hat_fn_f(xs, vals, lambda a: 1 - a, freqs)
    h1 = _hat_fn_f(xs, vals, lambda a: a * (a - 1), freqs)
    h2 = _hat_fn_f(xs, vals, lambda a: a * a * (a - 1), freqs)
    A0p, A0m = _build_parity_blocks(V, h0)
    B1p, B1m = _build_parity_blocks(V, h1)
    B2p, B2m = _build_parity_blocks(V, h2)
    Xp = _cholesky_solve(B2p, B1p)
    Xm = _cholesky_solve(B2m, B1m)
    Sp = [
        [A0p[i][j] + sum(B1p[i][k] * Xp[k][j] for k in range(n + 1)) for j in range(n + 1)]
        for i in range(n + 1)
    ]
    Sm = [
        [A0m[i][j] + sum(B1m[i][k] * Xm[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]
    ep, vp = _jacobi_eigh(Sp)
    em, vm = _jacobi_eigh(Sm)

    use_even = (force_parity == "EVEN") or (force_parity is None and ep[-1] >= em[-1])
    if use_even:
        c0 = vp[-1]
        c1 = [-sum(Xp[i][j] * c0[j] for j in range(n + 1)) for i in range(n + 1)]
        g0: dict[int, int] = {}
        g1: dict[int, int] = {}
        c0_0 = round(quant * c0[0])
        c1_0 = round(quant * c1[0])
        if c0_0 != 0:
            g0[0] = c0_0
        if c1_0 != 0:
            g1[0] = c1_0
        for i, v in enumerate(V):
            v0 = round(quant * c0[i + 1] / sq2)
            v1 = round(quant * c1[i + 1] / sq2)
            if v0 != 0:
                g0[v] = g0[-v] = v0
            if v1 != 0:
                g1[v] = g1[-v] = v1
        return "EVEN", g0, g1

    c0 = vm[-1]
    c1 = [-sum(Xm[i][j] * c0[j] for j in range(n)) for i in range(n)]
    g0 = {}
    g1 = {}
    for i, v in enumerate(V):
        v0 = round(quant * c0[i])
        v1 = round(quant * c1[i])
        if v0 != 0:
            g0[v] = v0
            g0[-v] = -v0
        if v1 != 0:
            g1[v] = v1
            g1[-v] = -v1
    return "ODD", g0, g1


# =============================================================================
# 4. 100% Pure-Integer Exact Two-Wave Certification (Zero Float Trust)
# =============================================================================


def _assert_same_parity(parity: str, g0: dict[int, int], g1: dict[int, int]) -> None:
    assert parity in ("EVEN", "ODD")
    for g in (g0, g1):
        if parity == "EVEN":
            for a, ca in g.items():
                assert g.get(-a, 0) == ca
        else:
            assert g.get(0, 0) == 0
            for a, ca in g.items():
                assert g.get(-a, 0) == -ca


def prod_cos_coeffs(g1: dict[int, int], g2: dict[int, int]) -> tuple[int, dict[int, int]]:
    """For two real-even or two real-odd Fourier dicts on K, return (A0, {r: A_r})
    such that f1(x)*conj(f2(x)) = A0 + 2 * sum_{r >= 1} A_r cos(2 pi r x) identically.
    """
    A: dict[int, int] = {}
    i1, i2 = list(g1.items()), list(g2.items())
    for a, ca in i1:
        for b, cb in i2:
            r = a - b
            if r >= 0:
                A[r] = A.get(r, 0) + ca * cb
    A0 = A.pop(0, 0)
    A = {r: v for r, v in A.items() if v != 0}
    return A0, A


def exact_certify_two_waves(
    parity: str,
    xs: list[Fraction],
    vals: list[int],
    g0: dict[int, int],
    g1: dict[int, int],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """100% pure-integer interval certification of:
      Phi = (1/A0_00) * int_T (1 - N_delta(x)) * |f0(x) + f1(x) N_delta(x)|^2 dx
      g   = (1/A0_00) * int_T |f0(x)|^2 * 1_{N_delta(x) == 0} dx.
    Pointwise (1 - N)|f0 + f1 N|^2 <= |f0|^2 * 1_{N == 0}, so Phi_lo > 0
    strictly proves ML(V) > delta.
    """
    _assert_same_parity(parity, g0, g1)
    A0_00, A_00 = prod_cos_coeffs(g0, g0)
    A0_01, A_01 = prod_cos_coeffs(g0, g1)
    A0_11, A_11 = prod_cos_coeffs(g1, g1)
    assert A0_00 > 0

    B = len(xs) - 2
    u_phi = Fraction(0)
    u_g = Fraction(0)
    for i in range(len(vals)):
        dx = (xs[i + 1] - xs[i]) * 2
        a = vals[i]
        u_phi += dx * (A0_00 * (1 - a) - 2 * A0_01 * a * (a - 1) - A0_11 * a * a * (a - 1))
        if a == 0:
            u_g += dx

    active: list[tuple[int, int, int, int, int, int]] = []
    for i in range(1, B + 1):
        a0, a1 = vals[i - 1], vals[i]
        d0 = (1 - a0) - (1 - a1)
        d1 = -2 * (a0 * (a0 - 1) - a1 * (a1 - 1))
        d2 = -(a0 * a0 * (a0 - 1) - a1 * a1 * (a1 - 1))
        dg = (1 if a0 == 0 else 0) - (1 if a1 == 0 else 0)
        active.append((xs[i].numerator, xs[i].denominator, d0, d1, d2, dg))

    all_r = sorted(set(A_00.keys()) | set(A_01.keys()) | set(A_11.keys()))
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
        acc_lo: int, acc_hi: int, s_lo: int, s_hi: int, coeff: int, d_lo: int, d_hi: int
    ) -> tuple[int, int]:
        if coeff == 0:
            return acc_lo, acc_hi
        t_lo = 2 * coeff * s_lo if coeff > 0 else 2 * coeff * s_hi
        t_hi = 2 * coeff * s_hi if coeff > 0 else 2 * coeff * s_lo
        if t_lo >= 0:
            return acc_lo + (t_lo * S) // d_hi, acc_hi + (-((-(t_hi * S)) // d_lo))
        if t_hi <= 0:
            return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_hi))
        return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_lo))

    phi_c_lo = phi_c_hi = 0
    g_c_lo = g_c_hi = 0
    for r in all_r:
        c00 = A_00.get(r, 0)
        c01 = A_01.get(r, 0)
        c11 = A_11.get(r, 0)
        sphi_lo = sphi_hi = 0
        sg_lo = sg_hi = 0
        for px, qx, d0, d1, d2, dg in active:
            dp = c00 * d0 + c01 * d1 + c11 * d2
            if dp == 0 and (c00 == 0 or dg == 0):
                continue
            s_lo, s_hi = get_sin(r * px, qx)
            if dp > 0:
                sphi_lo += dp * s_lo
                sphi_hi += dp * s_hi
            elif dp < 0:
                sphi_lo += dp * s_hi
                sphi_hi += dp * s_lo
            if c00 != 0 and dg != 0:
                if dg > 0:
                    sg_lo += dg * s_lo
                    sg_hi += dg * s_hi
                else:
                    sg_lo += dg * s_hi
                    sg_hi += dg * s_lo
        d_lo = PI_IV[0] * r
        d_hi = PI_IV[1] * r
        phi_c_lo, phi_c_hi = add_scaled_div(phi_c_lo, phi_c_hi, sphi_lo, sphi_hi, 1, d_lo, d_hi)
        g_c_lo, g_c_hi = add_scaled_div(g_c_lo, g_c_hi, sg_lo, sg_hi, c00, d_lo, d_hi)

    up_lo = (u_phi.numerator * S) // (u_phi.denominator * A0_00)
    up_hi = -((-(u_phi.numerator * S)) // (u_phi.denominator * A0_00))
    ew_phi = (up_lo + phi_c_lo // A0_00, up_hi + (-((-phi_c_hi) // A0_00)))

    ug_lo = (u_g.numerator * S) // u_g.denominator
    ug_hi = -((-(u_g.numerator * S)) // u_g.denominator)
    ew_g = (ug_lo + g_c_lo // A0_00, ug_hi + (-((-g_c_hi) // A0_00)))
    return ew_phi, ew_g


# =============================================================================
# 5. Six Exact Pure-Integer Verification Checks
# =============================================================================


def check_1_interval_engine_and_matrix_crosscheck() -> None:
    print("[Check 1] Self-certified Machin pi, breakpoints, and direct matrix quadratic-form cross-check")
    assert PI_IV == (3141592653589793238, 3141592653589793239)
    print(f"  PI_IV = [{PI_IV[0]}, {PI_IV[1]}] / 10^18 (exact 1-ulp width)")

    for V in ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7], [1, 3, 4, 7]):
        n = len(V)
        delta = Fraction(1, n + 1)
        xs, vals = exact_breakpoints_half(V, 1, n + 1)
        for i in range(len(vals)):
            mid = (xs[i] + xs[i + 1]) / 2
            assert exact_N_at_point(V, mid, delta) == vals[i]

        # Independent cross-check: exact_certify_two_waves vs direct double sum
        #   sum_{a,b} g0_a g0_b hat_{1-N}(a-b) - 2 sum g0_a g1_b hat_{N(N-1)}(a-b) - sum g1_a g1_b hat_{N^2(N-1)}(a-b)
        for par in ("EVEN", "ODD"):
            _, g0, g1 = propose_two_waves(V, xs, vals, force_parity=par, quant=200)
            ew_phi, ew_g = exact_certify_two_waves(par, xs, vals, g0, g1)
            assert ew_phi[0] <= ew_g[1]
            A0_00 = sum(c * c for c in g0.values())
            cache0: dict[int, tuple[int, int]] = {}
            cache1: dict[int, tuple[int, int]] = {}
            cache2: dict[int, tuple[int, int]] = {}
            tot_lo = tot_hi = 0
            for a, c0a in g0.items():
                for b, c0b in g0.items():
                    k = abs(a - b)
                    if k not in cache0:
                        cache0[k] = iv_hat_poly_N(xs, vals, lambda m: 1 - m, 1, k)
                    w = c0a * c0b
                    lo, hi = cache0[k]
                    tot_lo += w * lo if w >= 0 else w * hi
                    tot_hi += w * hi if w >= 0 else w * lo
            for a, c0a in g0.items():
                for b, c1b in g1.items():
                    k = abs(a - b)
                    if k not in cache1:
                        cache1[k] = iv_hat_poly_N(xs, vals, lambda m: m * (m - 1), 1, k)
                    w = -2 * c0a * c1b
                    lo, hi = cache1[k]
                    tot_lo += w * lo if w >= 0 else w * hi
                    tot_hi += w * hi if w >= 0 else w * lo
            for a, c1a in g1.items():
                for b, c1b in g1.items():
                    k = abs(a - b)
                    if k not in cache2:
                        cache2[k] = iv_hat_poly_N(xs, vals, lambda m: m * m * (m - 1), 1, k)
                    w = -c1a * c1b
                    lo, hi = cache2[k]
                    tot_lo += w * lo if w >= 0 else w * hi
                    tot_hi += w * hi if w >= 0 else w * lo
            mat_phi = (tot_lo // A0_00, -((-tot_hi) // A0_00))
            assert ew_phi[0] <= mat_phi[1] and mat_phi[0] <= ew_phi[1]
    print("  All midpoint and direct matrix-quadratic-form cross-checks PASS (exact interval overlap).")


def check_2_single_mode_breakthrough_and_odd_diagonal_obstruction() -> None:
    print("[Check 2] Theorem 2: Breaking the Single-Mode No-Go barrier & Odd-Block diagonal obstruction")
    # On Almost-Wills [1,2,3,4,5,7] (n=6), linear single-mode T_{0,k} is IMPOSSIBLE (Theorem 2 of PR #34),
    # yet 2x2 Sieve-Toeplitz M_{{0, 1}}^{(Q_{1/2})} strictly certifies ML(V) > 1/7!
    V_aw = [1, 2, 3, 4, 5, 7]
    xs, vals = exact_breakpoints_half(V_aw, 1, 7)
    # Q_{1/2}(a) = (1 - a)(2 - a)^2 / 4
    h0 = iv_hat_poly_N(xs, vals, lambda a: (1 - a) * (2 - a) ** 2, 4, 0)
    h1 = iv_hat_poly_N(xs, vals, lambda a: (1 - a) * (2 - a) ** 2, 4, 1)
    # Top eigenvalue of 2x2 [[h0, h1], [h1, h0]] is h0 + |h1|
    abs_h1_lo = max(0, h1[0], -h1[1])
    lam_2x2_lo = h0[0] + abs_h1_lo
    assert lam_2x2_lo > 0
    print(
        f"  Single-mode K={{0, 1}} on Almost-Wills [1..5,7]: E[Q_{{1/2}}] = {h0[0]/S:+.5f}, "
        f"|hat_Q(1)| = {abs_h1_lo/S:.5f} => lam_max(M_{{0,1}}) >= {lam_2x2_lo/S:+.6f} > 0 (PASS!)."
    )

    # Verify strict Odd-Block diagonal inverse obstruction on tight Wills [1..6] and sporadic [1,3,4,7]:
    # For EVERY v in V and m = 1/2: E[2 sin^2(2pi v x) Q_{1/2}(N)] = hat_Q(0) - hat_Q(2v) < 0!
    for name, V_t in (("Wills [1..6]", [1, 2, 3, 4, 5, 6]), ("Sporadic [1,3,4,7]", [1, 3, 4, 7])):
        n = len(V_t)
        xst, valst = exact_breakpoints_half(V_t, 1, n + 1)
        q0 = iv_hat_poly_N(xst, valst, lambda a: (1 - a) * (2 - a) ** 2, 4, 0)
        max_diag_hi = None
        for v in V_t:
            q2v = iv_hat_poly_N(xst, valst, lambda a: (1 - a) * (2 - a) ** 2, 4, 2 * v)
            diag = iv_sub(q0, q2v)
            assert diag[1] < 0
            if max_diag_hi is None or diag[1] > max_diag_hi:
                max_diag_hi = diag[1]
        print(f"  Odd-block strict diagonal obstruction on {name:18s}: max_v (M_-)_{{v,v}} <= {max_diag_hi/S:+.6f} < 0.")


def check_3_dissociated_operator_spectrum() -> None:
    print("[Check 3] Theorem 3: Exact dissociated operator spectrum S_{+,1} and S_{-,1} in pure integer intervals")
    for n in (5, 10, 20, 50, 100, 500, 2000):
        # Exact Fraction binomial moments for N ~ Bin(n, p), N' ~ Bin(n-1, p), N'' ~ Bin(n-2, p)
        # where p = 2 / (n + 1). Since G(a) is degree <= 3, we ONLY need exact factorial moments!
        # WAIT: Exact closed-form for Bin(m, p) factorial moments: E[(X)_r] = (m)_r p^r!
        # Let's compute alpha, d1, d2 in EXACT Fraction arithmetic (ZERO truncation error!!):
        p = Fraction(2, n + 1)

        def binom_expect_poly(m: int, coeffs: list[Fraction]) -> Fraction:
            """Exact E[sum_{r=0}^3 coeffs[r] * (X)_r] for X ~ Bin(m, p)."""
            tot = Fraction(0)
            fall = 1
            pr = Fraction(1)
            for r, c in enumerate(coeffs):
                tot += c * fall * pr
                fall *= (m - r)
                pr *= p
            return tot

        # Convert polynomials to falling-factorial basis:
        # 1) G0(a) = 1 - a:
        #    G0(a) = 1 - (a)_1
        #    D1 G0(a) = G0(a+1) - G0(a) = -1
        #    D2 G0(a) = 0
        # 2) G1(a) = a(a - 1) = (a)_2:
        #    D1 G1(a) = (a+1)a - a(a-1) = 2 a = 2 (a)_1
        #    D2 G1(a) = 2
        # 3) G2(a) = a^2(a - 1) = (a)_3 + 2 (a)_2:
        #    D1 G2(a) = 3 (a)_2 + 4 (a)_1
        #    D2 G2(a) = 6 (a)_1 + 4
        # Verify those finite-difference identities on a = 0..5!
        for a in range(6):
            assert (a + 1) * a - a * (a - 1) == 2 * a
            assert (a + 1) ** 2 * a - a * a * (a - 1) == 3 * a * (a - 1) + 4 * a
            assert (a + 2) ** 2 * (a + 1) - 2 * (a + 1) ** 2 * a + a * a * (a - 1) == 6 * a + 4

        specs = [
            ([Fraction(1), Fraction(-1)], [Fraction(-1)], [Fraction(0)]),
            ([Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(2)], [Fraction(2)]),
            ([Fraction(0), Fraction(0), Fraction(2), Fraction(1)], [Fraction(0), Fraction(4), Fraction(3)], [Fraction(4), Fraction(6)]),
        ]

        y1 = iv_hat_Y(1, 1, n + 1)
        y2 = iv_hat_Y(2, 1, n + 1)
        sq2n = iv_sqrt((2 * n * S, 2 * n * S))
        y1sq = iv_mul(y1, y1)

        def frac_to_iv(fr: Fraction) -> tuple[int, int]:
            return ((fr.numerator * S) // fr.denominator, -((-(fr.numerator * S)) // fr.denominator))

        mats = []
        odd_vals = []
        for c_val, c_d1, c_d2 in specs:
            al = frac_to_iv(binom_expect_poly(n, c_val))
            d1 = frac_to_iv(binom_expect_poly(n - 1, c_d1))
            d2 = frac_to_iv(binom_expect_poly(n - 2, c_d2))
            # 2x2 symmetric star block: [[al, sqrt(2n)*y1*d1], [sqrt(2n)*y1*d1, al + y2*d1 + 2*(n-1)*y1^2*d2]]
            off = iv_mul(sq2n, iv_mul(y1, d1))
            diag11 = iv_add(
                iv_add(al, iv_mul(y2, d1)),
                iv_mul((2 * (n - 1) * S, 2 * (n - 1) * S), iv_mul(y1sq, d2)),
            )
            mats.append(((al, off), (off, diag11)))
            odd_vals.append(iv_sub(al, iv_mul(y2, d1)))

        A0, B1, B2 = mats
        # Odd block scalar S_{-,1} = a0_o + b1_o^2 / b2_o
        a0_o, b1_o, b2_o = odd_vals
        s_odd = iv_add(a0_o, iv_div(iv_mul(b1_o, b1_o), b2_o))
        # Exact 2x2 Schur complement S_{+,1} = A0 + B1 B2^{-1} B1
        det = iv_sub(iv_mul(B2[0][0], B2[1][1]), iv_mul(B2[0][1], B2[1][0]))
        assert det[0] > 0
        invB2 = (
            (iv_div(B2[1][1], det), iv_div((-B2[0][1][1], -B2[0][1][0]), det)),
            (iv_div((-B2[1][0][1], -B2[1][0][0]), det), iv_div(B2[0][0], det)),
        )

        def mul2(X, Y):
            return (
                (
                    iv_add(iv_mul(X[0][0], Y[0][0]), iv_mul(X[0][1], Y[1][0])),
                    iv_add(iv_mul(X[0][0], Y[0][1]), iv_mul(X[0][1], Y[1][1])),
                ),
                (
                    iv_add(iv_mul(X[1][0], Y[0][0]), iv_mul(X[1][1], Y[1][0])),
                    iv_add(iv_mul(X[1][0], Y[0][1]), iv_mul(X[1][1], Y[1][1])),
                ),
            )

        corr = mul2(mul2(B1, invB2), B1)
        S2 = (
            (iv_add(A0[0][0], corr[0][0]), iv_add(A0[0][1], corr[0][1])),
            (iv_add(A0[1][0], corr[1][0]), iv_add(A0[1][1], corr[1][1])),
        )
        tr = iv_add(S2[0][0], S2[1][1])
        diff = iv_sub(S2[0][0], S2[1][1])
        disc = iv_sqrt(iv_add(iv_mul(diff, diff), iv_mul((4 * S, 4 * S), iv_mul(S2[0][1], S2[1][0]))))
        lam_even = iv_div_int(iv_add(tr, disc), 2)

        inv_sq2n = iv_div((S, S), sq2n)
        unif_h3_frac = (
            binom_expect_poly(n, specs[0][0])
            + binom_expect_poly(n, specs[1][0]) ** 2 / binom_expect_poly(n, specs[2][0])
        )
        unif_h3_iv = frac_to_iv(unif_h3_frac)
        assert lam_even[0] > inv_sq2n[1]
        assert s_odd[0] > unif_h3_iv[1]
        if n >= 50:
            assert s_odd[0] > (99 * S) // (100 * (n + 1))
        unif_h3 = float(unif_h3_frac)
        print(
            f"  n={n:4d}: unif_H3={unif_h3:.6f} | S_-={s_odd[0]/S:.6f} ({(s_odd[0]/S)/unif_h3:.2f}x) | "
            f"S_+={lam_even[0]/S:.6f} > 1/sqrt(2n)={inv_sq2n[1]/S:.6f} ({(lam_even[0]/S)/unif_h3:5.2f}x)"
        )


def check_4_twenty_canonical_and_adversarial_benchmarks() -> None:
    print("[Check 4] Theorem 4a: 100% pure-integer certification of 20 canonical + adversarial benchmarks (BOTH parities)")
    benchmarks: list[tuple[str, list[int], bool]] = [
        ("Wills [1..6] (tight)", list(range(1, 7)), True),
        ("Wills [1..10] (tight)", list(range(1, 11)), True),
        ("Sporadic [1,3,4,7] (tight)", [1, 3, 4, 7], True),
        ("Sporadic [1,3,4,5,9] (tight)", [1, 3, 4, 5, 9], True),
        ("Almost-Wills [1..5,7]", [1, 2, 3, 4, 5, 7], False),
        ("Almost-Wills [1..9,11]", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], False),
        ("Almost-Wills [1..19,21]", list(range(1, 20)) + [21], False),
        ("Almost-Wills [1..29,31]", list(range(1, 30)) + [31], False),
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
        ("Perturbed [100,300,400,701]", [100, 300, 400, 701], False),
    ]
    nt_both = tight_ok = 0
    for name, V, is_tight in benchmarks:
        n = len(V)
        xs, vals = exact_breakpoints_half(V, 1, n + 1)
        q_scale = 2000 if n >= 20 else 500
        _, g0p, g1p = propose_two_waves(V, xs, vals, force_parity="EVEN", quant=q_scale)
        phi_p, gp = exact_certify_two_waves("EVEN", xs, vals, g0p, g1p)
        _, g0m, g1m = propose_two_waves(V, xs, vals, force_parity="ODD", quant=q_scale)
        phi_m, gm = exact_certify_two_waves("ODD", xs, vals, g0m, g1m)
        assert phi_p[0] <= gp[1] and phi_m[0] <= gm[1]
        if is_tight:
            assert phi_p[1] < 0 and phi_m[1] < 0
            assert gp[0] <= 0 <= gp[1] and gm[0] <= 0 <= gm[1]
            tight_ok += 1
        else:
            assert phi_p[0] > 0 and phi_m[0] > 0
            nt_both += 1
        print(
            f"  {name:28s} | S_+_lo={phi_p[0]/S:+.6f} (g={gp[0]/S:.4f}) | "
            f"S_-_lo={phi_m[0]/S:+.6f} (g={gm[0]/S:.4f})"
        )
    assert nt_both == 16 and tight_ok == 4
    print(f"  Summary: {nt_both}/16 non-tight PASS on BOTH parities independently; {tight_ok}/4 tight strictly < 0.")


def check_5_exhaustive_c96_and_c107_pure_integer() -> None:
    print("[Check 5] Theorem 4b: Exhaustive 100% pure-integer certification of ALL C(9,6)=84 and C(10,7)=120 sets")
    for label, M, n in (("C(9,6)=84 in [1..9]", 9, 6), ("C(10,7)=120 in [1..10]", 10, 7)):
        ts = time.time()
        nt_ok = tight_ok = 0
        min_nt = None
        for comb in itertools.combinations(range(1, M + 1), n):
            V = list(comb)
            xs, vals = exact_breakpoints_half(V, 1, n + 1)
            is_t = not any(a == 0 for a in vals)
            par, g0, g1 = propose_two_waves(V, xs, vals, quant=500)
            ew_phi, ew_g = exact_certify_two_waves(par, xs, vals, g0, g1)
            assert ew_phi[0] <= ew_g[1]
            if is_t:
                assert ew_phi[1] < 0 and ew_g[0] <= 0 <= ew_g[1]
                tight_ok += 1
            else:
                assert ew_phi[0] > 0 and ew_g[0] > 0
                nt_ok += 1
                if min_nt is None or ew_phi[0] < min_nt:
                    min_nt = ew_phi[0]
        expected_nt = math.comb(M, n) - 1
        assert nt_ok == expected_nt and tight_ok == 1
        print(
            f"  {label:24s}: {nt_ok}/{expected_nt} non-tight PASS (min Phi_lo={min_nt/S:+.6f}), "
            f"{tight_ok}/1 tight < 0 ({time.time() - ts:.2f}s)."
        )


def check_6_seeded_random_pure_integer() -> None:
    print("[Check 6] Theorem 4c: 100% pure-integer certification of 15 seeded random sets ([1..2n], [1..3n], [1..10n])")
    rng = random.Random(20261214)
    suites = [
        ("n=10 in [1..20]", [sorted(rng.sample(range(1, 21), 10)) for _ in range(5)]),
        ("n=12 in [1..36]", [sorted(rng.sample(range(1, 37), 12)) for _ in range(5)]),
        ("n=10 in [1..100]", [sorted(rng.sample(range(1, 101), 10)) for _ in range(5)]),
    ]
    total = 0
    for label, sets in suites:
        min_phi = None
        for V in sets:
            n = len(V)
            xs, vals = exact_breakpoints_half(V, 1, n + 1)
            par, g0, g1 = propose_two_waves(V, xs, vals, quant=500)
            ew_phi, ew_g = exact_certify_two_waves(par, xs, vals, g0, g1)
            assert ew_phi[0] > 0 and ew_phi[0] <= ew_g[1]
            total += 1
            if min_phi is None or ew_phi[0] < min_phi:
                min_phi = ew_phi[0]
        print(f"  {label:16s}: 5/5 PASS (min Phi_lo = {min_phi/S:+.5f})")
    assert total == 15
    print("  Total random suite: 15/15 (100%) pure-integer certified.")


def main() -> None:
    t0 = time.time()
    check_1_interval_engine_and_matrix_crosscheck()
    check_2_single_mode_breakthrough_and_odd_diagonal_obstruction()
    check_3_dissociated_operator_spectrum()
    check_4_twenty_canonical_and_adversarial_benchmarks()
    check_5_exhaustive_c96_and_c107_pure_integer()
    check_6_seeded_random_pure_integer()
    print(f"\nALL 6 CHECKS PASSED (233/233 non-tight & 6/6 tight 100% pure-integer certified) in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
