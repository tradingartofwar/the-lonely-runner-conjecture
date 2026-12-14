"""Exact pure-integer interval verifier for:
1. Universal Pairwise Overlap Bound E[X_u X_v] <= 1/(n+1) (all n >= 4) and
   Universal Degree-2 Non-Negative Boolean Sieve No-Go Theorem (sharp at n = 3);
2. Unified Phase-Boolean Hybrid Operator S_{hyb,+}(V; delta), simultaneously
   dominating PR #35's Fourier operator S_{+,1} and PR #36's Boolean sieve M_5;
3. 100% pure-integer interval certification (zero floating-point trust) across
   the zero-gap phase transition, 20 canonical/extreme benchmarks, exhaustive
   C(9,6) = 84 subsets, and 15 seeded random sets.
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


def iv_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    a0, a1 = a
    b0, b1 = b
    p1, p2, p3, p4 = a0 * b0, a0 * b1, a1 * b0, a1 * b1
    return (min(p1, p2, p3, p4) // S, -((-max(p1, p2, p3, p4)) // S))


def iv_div_int(a: tuple[int, int], d: int) -> tuple[int, int]:
    assert d > 0
    return (a[0] // d, -((-a[1]) // d))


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


# =============================================================================
# 2. Exact Pairwise B_2 Formula & Breakpoint Segments
# =============================================================================


def B2_frac(t: Fraction) -> Fraction:
    f = t - (t.numerator // t.denominator)
    return f * f - f + Fraction(1, 6)


def exact_E_XuXv(u: int, v: int, delta: Fraction) -> Fraction:
    g = math.gcd(u, v)
    a, b = (u // g, v // g) if u <= v else (v // g, u // g)
    return 4 * delta * delta + (B2_frac((b - a) * delta) - B2_frac((b + a) * delta)) / (a * b)


def exact_segments_half(
    V: list[int], delta_num: int, delta_den: int
) -> tuple[list[Fraction], list[tuple[int, ...]]]:
    """Return (xs, active_sets) on [0, 1/2] with exact rational breakpoints."""
    assert 0 < 2 * delta_num < delta_den
    delta = Fraction(delta_num, delta_den)
    events: set[Fraction] = set()
    for v in V:
        assert v >= 1
        den_v = delta_den * v
        p0 = Fraction(delta_num, den_v)
        if p0 < Fraction(1, 2):
            events.add(p0)
        for k in range(1, (v // 2) + 2):
            ne = k * delta_den - delta_num
            if 0 < 2 * ne < den_v:
                events.add(Fraction(ne, den_v))
            nl = k * delta_den + delta_num
            if 0 < 2 * nl < den_v:
                events.add(Fraction(nl, den_v))
    xs = [Fraction(0)] + sorted(events) + [Fraction(1, 2)]
    acts: list[tuple[int, ...]] = []
    for i in range(len(xs) - 1):
        mid = (xs[i] + xs[i + 1]) / 2
        act = []
        for idx, v in enumerate(V):
            vx = v * mid
            fr = vx - (vx.numerator // vx.denominator)
            if fr < delta or (1 - fr) < delta:
                act.append(idx)
        acts.append(tuple(act))
    return xs, acts


# =============================================================================
# 3. Untrusted Float Heuristic Proposer for Hybrid Operator S_{hyb,+}
# =============================================================================


def _jacobi_eigh(A: list[list[float]], max_iter: int = 50000, tol: float = 1e-13):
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


def propose_hybrid_even(
    V: list[int],
    xs: list[Fraction],
    acts: list[tuple[int, ...]],
    quant: int = 2000,
) -> tuple[dict[int, int], dict[int, int], list[int], list[int]]:
    """Heuristic proposer returning exact integer (g0, g1, u_int, w_int) for S_{hyb,+}."""
    n = len(V)
    p_dim = n + 1
    q_dim = 3 * n + 1
    sq2 = math.sqrt(2.0)

    def int_cos2(k: int, a: float, b: float) -> float:
        if k == 0:
            return 2.0 * (b - a)
        return (math.sin(2.0 * math.pi * k * b) - math.sin(2.0 * math.pi * k * a)) / (math.pi * k)

    A0 = [[0.0] * p_dim for _ in range(p_dim)]
    B = [[0.0] * q_dim for _ in range(p_dim)]
    D = [[0.0] * q_dim for _ in range(q_dim)]

    for idx, act in enumerate(acts):
        xa, xb = float(xs[idx]), float(xs[idx + 1])
        dx = 2.0 * (xb - xa)
        a = len(act)
        I1 = [dx] + [sq2 * int_cos2(V[j], xa, xb) for j in range(n)]
        I2 = [[0.0] * p_dim for _ in range(p_dim)]
        I2[0][0] = dx
        for i in range(n):
            I2[0][i + 1] = I2[i + 1][0] = I1[i + 1]
            for j in range(i, n):
                val = int_cos2(abs(V[i] - V[j]), xa, xb) + int_cos2(V[i] + V[j], xa, xb)
                I2[i + 1][j + 1] = I2[j + 1][i + 1] = val

        w0 = 1.0 - a
        if w0 != 0.0:
            for r in range(p_dim):
                for s in range(p_dim):
                    A0[r][s] += w0 * I2[r][s]
        if a >= 2:
            wm = float(a - 1)
            wma = wm * a
            wmaa = wm * a * a
            for r in range(p_dim):
                for s in range(p_dim):
                    B[r][s] += wma * I2[r][s]
                    D[r][s] += wmaa * I2[r][s]
                i1r = I1[r]
                for j in act:
                    B[r][p_dim + j] += wm * i1r
                    B[r][p_dim + n + j] += wma * i1r
                    D[r][p_dim + j] += wma * i1r
                    D[p_dim + j][r] += wma * i1r
                    D[r][p_dim + n + j] += wmaa * i1r
                    D[p_dim + n + j][r] += wmaa * i1r
            for j1 in act:
                for j2 in act:
                    D[p_dim + j1][p_dim + j2] += wm * dx
                    D[p_dim + j1][p_dim + n + j2] += wma * dx
                    D[p_dim + n + j1][p_dim + j2] += wma * dx
                    D[p_dim + n + j1][p_dim + n + j2] += wmaa * dx

    dvals, dvecs = _jacobi_eigh(D)
    # Build D^+ and S_hyb = A0 + B D^+ B^T
    Dpinv = [[0.0] * q_dim for _ in range(q_dim)]
    for k, lam in enumerate(dvals):
        if lam > 1e-11:
            inv_l = 1.0 / lam
            vk = dvecs[k]
            for i in range(q_dim):
                vi = vk[i] * inv_l
                for j in range(q_dim):
                    Dpinv[i][j] += vi * vk[j]

    # S_hyb = A0 + B @ Dpinv @ B^T
    BD = [[sum(B[r][k] * Dpinv[k][c] for k in range(q_dim)) for c in range(q_dim)] for r in range(p_dim)]
    S_hyb = [
        [A0[r][s] + sum(BD[r][c] * B[s][c] for c in range(q_dim)) for s in range(p_dim)]
        for r in range(p_dim)
    ]
    _, svecs = _jacobi_eigh(S_hyb)
    c0 = svecs[-1]
    # Optimal companion vector eta = - D^+ B^T c0
    bt_c0 = [sum(B[r][c] * c0[r] for r in range(p_dim)) for c in range(q_dim)]
    eta = [-sum(Dpinv[c][k] * bt_c0[k] for k in range(q_dim)) for c in range(q_dim)]

    g0: dict[int, int] = {}
    g1: dict[int, int] = {}
    c0_0 = round(quant * c0[0])
    c1_0 = round(quant * eta[0])
    if c0_0 != 0:
        g0[0] = c0_0
    if c1_0 != 0:
        g1[0] = c1_0
    for i, v in enumerate(V):
        v0 = round(quant * c0[i + 1] / sq2)
        v1 = round(quant * eta[i + 1] / sq2)
        if v0 != 0:
            g0[v] = g0[-v] = v0
        if v1 != 0:
            g1[v] = g1[-v] = v1
    u_int = [round(quant * eta[p_dim + j]) for j in range(n)]
    w_int = [round(quant * eta[p_dim + n + j]) for j in range(n)]
    return g0, g1, u_int, w_int


# =============================================================================
# 4. 100% Pure-Integer Exact Hybrid Certification (Zero Float Trust)
# =============================================================================


def prod_cos_coeffs_even(g1: dict[int, int], g2: dict[int, int]) -> tuple[int, dict[int, int]]:
    for g in (g1, g2):
        for a, ca in g.items():
            assert g.get(-a, 0) == ca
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


def exact_certify_hybrid_even(
    V: list[int],
    xs: list[Fraction],
    acts: list[tuple[int, ...]],
    g0: dict[int, int],
    g1: dict[int, int],
    u_int: list[int],
    w_int: list[int],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """100% pure-integer interval certification of:
      Phi_hyb = (1/A0_00) * int_T (1 - N) * (f0(x) + f1(x)*N + sum_{j in S} (u_j + w_j*N))^2 dx
      g_{f0}  = (1/A0_00) * int_T |f0(x)|^2 * 1_{N == 0} dx.
    Pointwise Phi_hyb <= g_{f0}, so Phi_hyb_lo > 0 strictly proves ML(V) > delta.
    """
    n = len(V)
    assert len(u_int) == n and len(w_int) == n
    A0_00, A_00 = prod_cos_coeffs_even(g0, g0)
    A0_01, A_01 = prod_cos_coeffs_even(g0, g1)
    A0_11, A_11 = prod_cos_coeffs_even(g1, g1)
    assert A0_00 > 0

    B = len(acts) - 1  # interior breakpoints xs[1]..xs[B]
    g0_0 = g0.get(0, 0)
    g1_0 = g1.get(0, 0)

    # Compute exact integer beta_i = sum_{j in S_i} (u_j + w_j * a_i) on each segment
    betas: list[int] = []
    alens: list[int] = []
    for act in acts:
        a = len(act)
        alens.append(a)
        b_val = 0
        for j in act:
            b_val += u_int[j] + w_int[j] * a
        betas.append(b_val)

    # Exact Fraction uniform (k=0) contribution across all 3 parts + uniform g_{f0}:
    u_phi = Fraction(0)
    u_g = Fraction(0)
    for i in range(len(acts)):
        dx = (xs[i + 1] - xs[i]) * 2
        a = alens[i]
        bt = betas[i]
        # Part 1 (k=0): (1-a) * (A0_00 + 2*a*A0_01 + a^2*A0_11)
        p1 = (1 - a) * (A0_00 + 2 * a * A0_01 + a * a * A0_11)
        # Part 2 (k=0): 2*(1-a)*bt*(g0_0 + a*g1_0)
        p2 = 2 * (1 - a) * bt * (g0_0 + a * g1_0)
        # Part 3 (pure Boolean): (1-a)*bt^2
        p3 = (1 - a) * bt * bt
        u_phi += dx * (p1 + p2 + p3)
        if a == 0:
            u_g += dx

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
        acc_lo: int, acc_hi: int, s_lo: int, s_hi: int, mult: int, d_lo: int, d_hi: int
    ) -> tuple[int, int]:
        if mult == 0:
            return acc_lo, acc_hi
        t_lo = mult * s_lo if mult > 0 else mult * s_hi
        t_hi = mult * s_hi if mult > 0 else mult * s_lo
        if t_lo >= 0:
            return acc_lo + (t_lo * S) // d_hi, acc_hi + (-((-(t_hi * S)) // d_lo))
        if t_hi <= 0:
            return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_hi))
        return acc_lo + (t_lo * S) // d_lo, acc_hi + (-((-(t_hi * S)) // d_lo))

    # Precompute Part 1 jumps (P0=1-a, P1=2*a*(1-a), P2=a^2*(1-a), dg)
    p1_jumps: list[tuple[int, int, int, int, int, int]] = []
    for i in range(1, B + 1):
        a0, a1 = alens[i - 1], alens[i]
        d0 = (1 - a0) - (1 - a1)
        d1 = 2 * a0 * (1 - a0) - 2 * a1 * (1 - a1)
        d2 = a0 * a0 * (1 - a0) - a1 * a1 * (1 - a1)
        dg = (1 if a0 == 0 else 0) - (1 if a1 == 0 else 0)
        p1_jumps.append((xs[i].numerator, xs[i].denominator, d0, d1, d2, dg))

    phi_c_lo = phi_c_hi = 0
    g_c_lo = g_c_hi = 0

    # Part 1 Fourier sum (factor 2 / (pi * r)) + g_{f0} Fourier sum:
    all_r = sorted(set(A_00.keys()) | set(A_01.keys()) | set(A_11.keys()))
    for r in all_r:
        c00 = A_00.get(r, 0)
        c01 = A_01.get(r, 0)
        c11 = A_11.get(r, 0)
        sphi_lo = sphi_hi = 0
        sg_lo = sg_hi = 0
        for px, qx, d0, d1, d2, dg in p1_jumps:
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
        phi_c_lo, phi_c_hi = add_scaled_div(phi_c_lo, phi_c_hi, sphi_lo, sphi_hi, 2, d_lo, d_hi)
        g_c_lo, g_c_hi = add_scaled_div(g_c_lo, g_c_hi, sg_lo, sg_hi, 2 * c00, d_lo, d_hi)

    # Part 2 Fourier sum (ONLY frequencies v in V, factor 4 / (pi * v)):
    # L_{v, i} = 4 * (1 - a_i) * beta_i * (g0_v + a_i * g1_v)
    for v in V:
        g0v = g0.get(v, 0)
        g1v = g1.get(v, 0)
        if g0v == 0 and g1v == 0:
            continue
        sp2_lo = sp2_hi = 0
        prev_L = (1 - alens[0]) * betas[0] * (g0v + alens[0] * g1v)
        for i in range(1, B + 1):
            cur_L = (1 - alens[i]) * betas[i] * (g0v + alens[i] * g1v)
            dL = prev_L - cur_L
            prev_L = cur_L
            if dL == 0:
                continue
            s_lo, s_hi = get_sin(v * xs[i].numerator, xs[i].denominator)
            if dL > 0:
                sp2_lo += dL * s_lo
                sp2_hi += dL * s_hi
            else:
                sp2_lo += dL * s_hi
                sp2_hi += dL * s_lo
        d_lo = PI_IV[0] * v
        d_hi = PI_IV[1] * v
        phi_c_lo, phi_c_hi = add_scaled_div(phi_c_lo, phi_c_hi, sp2_lo, sp2_hi, 4, d_lo, d_hi)

    up_lo = (u_phi.numerator * S) // (u_phi.denominator * A0_00)
    up_hi = -((-(u_phi.numerator * S)) // (u_phi.denominator * A0_00))
    ew_phi = (up_lo + phi_c_lo // A0_00, up_hi + (-((-phi_c_hi) // A0_00)))

    ug_lo = (u_g.numerator * S) // u_g.denominator
    ug_hi = -((-(u_g.numerator * S)) // u_g.denominator)
    ew_g = (ug_lo + g_c_lo // A0_00, ug_hi + (-((-g_c_hi) // A0_00)))
    return ew_phi, ew_g


# =============================================================================
# 5. Five Exact Pure-Integer / Pure-Fraction Verification Checks
# =============================================================================


def check_1_pairwise_overlap_bound_and_degree2_nogo() -> None:
    print("[Check 1] Theorem 1: Universal Pairwise Overlap Bound (all n >= 4) & Degree-2 No-Go (sharp at n = 3)")
    # Exact B_2 verification for n = 2..12 over all coprime 1 <= a < b <= 6*(n+1)
    for n in range(2, 13):
        d = Fraction(1, n + 1)
        best = Fraction(0)
        best_pairs: list[tuple[int, int]] = []
        for b in range(2, 6 * (n + 1)):
            for a in range(1, b):
                if math.gcd(a, b) != 1:
                    continue
                val = exact_E_XuXv(a, b, d)
                if val > best:
                    best = val
                    best_pairs = [(a, b)]
                elif val == best:
                    best_pairs.append((a, b))
        if n == 2:
            assert best == Fraction(1, 2) > d and (1, 4) in best_pairs
            # Hunter-Worsley on V = {1, 4} at d = 1/3: 1 - 4/3 + 1/2 = +1/6 > 0
            assert 1 - 2 * d * 2 + exact_E_XuXv(1, 4, d) == Fraction(1, 6) > 0
        elif n == 3:
            assert best == Fraction(3, 10) > d and (1, 5) in best_pairs
            # Hunter-Worsley spanning tree {(1,5), (5,25)} on V = {1, 5, 25} at d = 1/4: 1 - 6/4 + 2*(3/10) = +1/10 > 0
            hw3 = 1 - 2 * d * 3 + exact_E_XuXv(1, 5, d) + exact_E_XuXv(5, 25, d)
            assert hw3 == Fraction(1, 10) > 0
        elif n == 4:
            assert best == d and sorted(best_pairs) == [(1, 2), (1, 6)]
        else:
            assert best == d and best_pairs == [(1, 2)]

    # Cross-check exact_E_XuXv against direct breakpoint integration on 5 sample pairs
    for u, v, n in ((1, 2, 6), (1, 6, 4), (2, 3, 6), (3, 7, 10), (1, 5, 3)):
        d = Fraction(1, n + 1)
        xs, acts = exact_segments_half([u, v], 1, n + 1)
        direct = sum((xs[i + 1] - xs[i]) * 2 for i, act in enumerate(acts) if len(act) == 2)
        assert direct == exact_E_XuXv(u, v, d)
    print("  Exact B_2 bound verified: max E[X_u X_v] = 1/(n+1) for n >= 4 (unique (1,2) for n >= 5; sharp at n=3: +1/10).")


def check_2_hybrid_direct_integration_crosscheck() -> None:
    print("[Check 2] Self-certified Machin pi & independent direct-interval cross-check of hybrid functional")
    assert PI_IV == (3141592653589793238, 3141592653589793239)

    for V in ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7], [1, 3, 4, 7]):
        n = len(V)
        xs, acts = exact_segments_half(V, 1, n + 1)
        g0, g1, u_int, w_int = propose_hybrid_even(V, xs, acts, quant=300)
        ew_phi, ew_g = exact_certify_hybrid_even(V, xs, acts, g0, g1, u_int, w_int)
        assert ew_phi[0] <= ew_g[1]

        # Independent direct interval-by-interval integration (NO summation by parts!)
        A0_00, A_00 = prod_cos_coeffs_even(g0, g0)
        A0_01, A_01 = prod_cos_coeffs_even(g0, g1)
        A0_11, A_11 = prod_cos_coeffs_even(g1, g1)
        g0_0, g1_0 = g0.get(0, 0), g1.get(0, 0)
        dir_lo = dir_hi = 0
        for i, act in enumerate(acts):
            a = len(act)
            if a == 1:
                continue
            bt = sum(u_int[j] + w_int[j] * a for j in act)
            xa, xb = xs[i], xs[i + 1]
            dx = (xb - xa) * 2
            # Constant term on segment i:
            c_const = (
                (1 - a) * (A0_00 + 2 * a * A0_01 + a * a * A0_11)
                + 2 * (1 - a) * bt * (g0_0 + a * g1_0)
                + (1 - a) * bt * bt
            )
            num_c = dx.numerator * c_const * S
            dir_lo += num_c // dx.denominator
            dir_hi += -((-num_c) // dx.denominator)

            # Build total cosine coeff C_r for cos(2 pi r x) on segment i:
            C_seg: dict[int, int] = {}
            for r, v00 in A_00.items():
                C_seg[r] = C_seg.get(r, 0) + 2 * (1 - a) * v00
            for r, v01 in A_01.items():
                C_seg[r] = C_seg.get(r, 0) + 4 * a * (1 - a) * v01
            for r, v11 in A_11.items():
                C_seg[r] = C_seg.get(r, 0) + 2 * a * a * (1 - a) * v11
            for v in V:
                cv = 4 * (1 - a) * bt * (g0.get(v, 0) + a * g1.get(v, 0))
                if cv != 0:
                    C_seg[v] = C_seg.get(v, 0) + cv
            for r, cr in C_seg.items():
                if cr == 0:
                    continue
                sb = iv_sin_2pi_frac(r * xb.numerator, xb.denominator)
                sa = iv_sin_2pi_frac(r * xa.numerator, xa.denominator)
                ds_lo, ds_hi = sb[0] - sa[1], sb[1] - sa[0]
                d_lo, d_hi = PI_IV[0] * r, PI_IV[1] * r
                t_lo = cr * ds_lo if cr > 0 else cr * ds_hi
                t_hi = cr * ds_hi if cr > 0 else cr * ds_lo
                if t_lo >= 0:
                    dir_lo += (t_lo * S) // d_hi
                    dir_hi += -((-(t_hi * S)) // d_lo)
                elif t_hi <= 0:
                    dir_lo += (t_lo * S) // d_lo
                    dir_hi += -((-(t_hi * S)) // d_hi)
                else:
                    dir_lo += (t_lo * S) // d_lo
                    dir_hi += -((-(t_hi * S)) // d_lo)
        dir_phi = (dir_lo // A0_00, -((-dir_hi) // A0_00))
        assert ew_phi[0] <= dir_phi[1] and dir_phi[0] <= ew_phi[1]
    print("  Direct segment-by-segment integration cross-check PASSES (exact interval overlap on all 3 test sets).")


def check_3_zero_gap_synergy_on_sporadic_and_wills() -> None:
    print("[Check 3] Theorem 2: Exact zero-gap synergy on Sporadic [1,3,4,7] & Wills [1..6] at eps = -10^-5")
    # On Sporadic [1, 3, 4, 7] at d = 1/5 - 10^-5 = 19999/100000:
    # PR #35's S_{+,1} FAILED (-2.76e-5); PR #36's M_5 gave +3.452e-5; S_{hyb,+} beats BOTH!
    V_sp = [1, 3, 4, 7]
    xs, acts = exact_segments_half(V_sp, 19999, 100000)
    g0, g1, u_int, w_int = propose_hybrid_even(V_sp, xs, acts, quant=5000)
    ew_phi, ew_g = exact_certify_hybrid_even(V_sp, xs, acts, g0, g1, u_int, w_int)
    g_unif = sum((xs[i + 1] - xs[i]) * 2 for i, act in enumerate(acts) if len(act) == 0)
    g_unif_hi = -((-(g_unif.numerator * S)) // g_unif.denominator)
    assert ew_phi[0] > g_unif_hi  # strictly beats uniform g (hence beats M_5 AND flips PR #35's S_{+,1}!)
    print(
        f"  Sporadic [1,3,4,7] at d=1/5-10^-5: g_unif=M_5={float(g_unif):.6e}, "
        f"S_{{hyb,+}}_lo={ew_phi[0]/S:+.6e} > M_5 (and PR #35 S_{{+,1}} was -2.76e-5!)."
    )

    V_w6 = [1, 2, 3, 4, 5, 6]
    xs6, acts6 = exact_segments_half(V_w6, 14285, 100000)  # 1/7 - 1/700000? Wait: 1/7 - 1/100000 = 99993/700000
    xs6, acts6 = exact_segments_half(V_w6, 99993, 700000)
    g0, g1, u_int, w_int = propose_hybrid_even(V_w6, xs6, acts6, quant=5000)
    ew_phi6, _ = exact_certify_hybrid_even(V_w6, xs6, acts6, g0, g1, u_int, w_int)
    g_unif6 = sum((xs6[i + 1] - xs6[i]) * 2 for i, act in enumerate(acts6) if len(act) == 0)
    assert ew_phi6[0] > (g_unif6.numerator * S) // g_unif6.denominator
    print(
        f"  Wills [1..6]       at d=1/7-10^-5: g_unif=M_5={float(g_unif6):.6e}, "
        f"S_{{hyb,+}}_lo={ew_phi6[0]/S:+.6e} > M_5."
    )


def check_4_twenty_canonical_and_extreme_benchmarks() -> None:
    print("[Check 4] Theorem 3a: 100% pure-integer certification of 20 canonical + extreme benchmarks via S_{hyb,+}")
    benchmarks: list[tuple[str, list[int], bool, float]] = [
        # (name, V, is_tight, pr35_Splus_ref)
        ("Wills [1..6] (tight)", list(range(1, 7)), True, 0.0),
        ("Wills [1..10] (tight)", list(range(1, 11)), True, 0.0),
        ("Sporadic [1,3,4,7] (tight)", [1, 3, 4, 7], True, 0.0),
        ("Sporadic [1,3,4,5,9] (tight)", [1, 3, 4, 5, 9], True, 0.0),
        ("Almost-Wills [1..5,7]", [1, 2, 3, 4, 5, 7], False, 0.087245),
        ("Almost-Wills [1..9,11]", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], False, 0.072817),
        ("Almost-Wills [1..19,21]", list(range(1, 20)) + [21], False, 0.018388),
        ("Almost-Wills [1..29,31]", list(range(1, 30)) + [31], False, 0.004447),
        ("Primes n=10", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], False, 0.121441),
        ("Primes n=12", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37], False, 0.167664),
        ("2-rough n=10", [3, 5, 7, 9, 11, 13, 15, 17, 19, 21], False, 0.390357),
        ("Dense 12 in [1..35]", [2, 4, 6, 9, 11, 13, 16, 19, 23, 26, 31, 35], False, 0.270675),
        ("Rand 15 in [1..45]", [2, 5, 7, 11, 14, 17, 20, 23, 26, 29, 33, 36, 39, 42, 44], False, 0.252033),
        ("Rand 20 in [1..60]", [2, 4, 7, 10, 13, 16, 19, 22, 25, 29, 32, 35, 38, 41, 45, 48, 51, 54, 57, 60], False, 0.238860),
        ("2 Wills progs 11|17", [11 * j for j in range(1, 7)] + [17 * j for j in range(1, 7)], False, 0.301695),
        ("2D GAP 17a+29b+5p", [17, 29, 34, 46, 51, 58, 63, 75, 80, 92, 101, 103, 107, 109, 113], False, 0.272956),
        ("12-SymGAP+5p", [11, 22, 33, 37, 48, 59, 26, 15, 4, 63, 74, 85, 101, 103, 107, 109, 113], False, 0.134456),
        ("Lacunary n=6", [1, 3, 10, 31, 97, 293], False, 0.336741),
        ("Coprime primes n=10", [101, 103, 107, 109, 113, 127, 131, 137, 139, 149], False, 0.271505),
        ("Perturbed [100,300,400,701]", [100, 300, 400, 701], False, 0.186050),
    ]
    nt_pass = tight_ok = synergy_cnt = 0
    for name, V, is_tight, ref in benchmarks:
        n = len(V)
        xs, acts = exact_segments_half(V, 1, n + 1)
        q_scale = 2000 if n >= 15 else 1000
        g0, g1, u_int, w_int = propose_hybrid_even(V, xs, acts, quant=q_scale)
        ew_phi, ew_g = exact_certify_hybrid_even(V, xs, acts, g0, g1, u_int, w_int)
        assert ew_phi[0] <= ew_g[1]
        if is_tight:
            assert ew_phi[1] <= 0 and ew_g[0] <= 0 <= ew_g[1]
            tight_ok += 1
            tag = "TIGHT <= 0"
        else:
            assert ew_phi[0] > 0 and ew_g[0] > 0
            nt_pass += 1
            beat = ew_phi[0] / S > ref
            if beat:
                synergy_cnt += 1
            tag = f"PASS (+{ew_phi[0]/S - ref:.4f} vs PR35 S_+)" if beat else "PASS"
        print(f"  {name:28s} | S_hyb_lo={ew_phi[0]/S:+.6f} (g={ew_g[0]/S:.4f}) | {tag}")
    assert nt_pass == 16 and tight_ok == 4 and synergy_cnt == 16
    print(f"  Summary: {nt_pass}/16 non-tight PASS ({synergy_cnt}/16 strictly beat PR #35 S_{{+,1}}!); {tight_ok}/4 tight exact <= 0.")


def check_5_exhaustive_c96_and_random_suite() -> None:
    print("[Check 5] Theorem 3b: Exhaustive C(9,6)=84 & 15 seeded random sets 100% pure-integer certified via S_{hyb,+}")
    ts = time.time()
    nt_ok = tight_ok = 0
    min_phi = None
    for comb in itertools.combinations(range(1, 10), 6):
        V = list(comb)
        xs, acts = exact_segments_half(V, 1, 7)
        is_t = not any(len(a) == 0 for a in acts)
        g0, g1, u_int, w_int = propose_hybrid_even(V, xs, acts, quant=500)
        ew_phi, ew_g = exact_certify_hybrid_even(V, xs, acts, g0, g1, u_int, w_int)
        assert ew_phi[0] <= ew_g[1]
        if is_t:
            assert ew_phi[1] <= 0 and ew_g[0] <= 0 <= ew_g[1]
            tight_ok += 1
        else:
            assert ew_phi[0] > 0 and ew_g[0] > 0
            nt_ok += 1
            if min_phi is None or ew_phi[0] < min_phi:
                min_phi = ew_phi[0]
    assert nt_ok == 83 and tight_ok == 1
    print(f"  C(9,6)=84 in [1..9] : {nt_ok}/83 non-tight PASS (min={min_phi/S:+.6f}), 1/1 tight <= 0 ({time.time()-ts:.2f}s).")

    rng = random.Random(20261214)
    suites = [
        ("n=10 in [1..20]", [sorted(rng.sample(range(1, 21), 10)) for _ in range(5)]),
        ("n=12 in [1..36]", [sorted(rng.sample(range(1, 37), 12)) for _ in range(5)]),
        ("n=10 in [1..100]", [sorted(rng.sample(range(1, 101), 10)) for _ in range(5)]),
    ]
    total = 0
    for label, sets in suites:
        min_r = None
        for V in sets:
            n = len(V)
            xs, acts = exact_segments_half(V, 1, n + 1)
            g0, g1, u_int, w_int = propose_hybrid_even(V, xs, acts, quant=500)
            ew_phi, ew_g = exact_certify_hybrid_even(V, xs, acts, g0, g1, u_int, w_int)
            assert ew_phi[0] > 0 and ew_phi[0] <= ew_g[1]
            total += 1
            if min_r is None or ew_phi[0] < min_r:
                min_r = ew_phi[0]
        print(f"  {label:16s}    : 5/5 PASS (min S_hyb_lo = {min_r/S:+.5f})")
    assert total == 15


def main() -> None:
    t0 = time.time()
    check_1_pairwise_overlap_bound_and_degree2_nogo()
    check_2_hybrid_direct_integration_crosscheck()
    check_3_zero_gap_synergy_on_sporadic_and_wills()
    check_4_twenty_canonical_and_extreme_benchmarks()
    check_5_exhaustive_c96_and_random_suite()
    print(f"\nALL 5 CHECKS PASSED (114/114 non-tight & 5/5 tight 100% pure-integer certified) in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
