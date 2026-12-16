#!/usr/bin/env python3
"""Exact rational verifier for Spectral Odd-Quadrature Gram Matrices, Coherent-Beam
Sum-Rich Multi-Scale Products, and Scale-Tangled Full LRC.

Zero floating-point trust in certification: floating-point arithmetic is used ONLY to
propose integer weight vectors w in Z^{|F|} (via shifted power iteration) and to format
human-readable console summaries. Every mathematical identity, Gram quadratic form,
Laurent moment, trapezoid majorant, simplex bound L_{1/2}, scale-gap check, 5-body
band-separation check, and rational lonely-time witness is certified strictly in exact
Python integer and ``fractions.Fraction`` interval arithmetic.
"""

from __future__ import annotations

import math
import time
from collections import Counter
from fractions import Fraction
from math import comb, gcd


PI_LO = Fraction(31415926535, 10**10)
PI_HI = Fraction(31415926536, 10**10)


def _sin_taylor_bounds_first_quadrant(u: Fraction) -> tuple[Fraction, Fraction]:
    """Certified alternating-Taylor enclosure of sin(u) for 0 <= u < pi/2."""
    assert Fraction(0) <= u <= Fraction(16, 10)
    u2 = u * u
    t1 = u
    t3 = t1 * u2 / 6
    t5 = t3 * u2 / 20
    t7 = t5 * u2 / 42
    t9 = t7 * u2 / 72
    t11 = t9 * u2 / 110
    hi = t1 - t3 + t5 - t7 + t9
    lo = hi - t11
    return lo, hi


def sin_2pi_bounds(q: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure [lo, hi] containing sin(2 * pi * q)."""
    r = q - (q.numerator // q.denominator)
    if r == 0 or r == Fraction(1, 2):
        return Fraction(0), Fraction(0)
    if r == Fraction(1, 4):
        return Fraction(1), Fraction(1)
    if r == Fraction(3, 4):
        return Fraction(-1), Fraction(-1)
    sign = 1
    if r > Fraction(1, 2):
        r = Fraction(1) - r
        sign = -1
    if r > Fraction(1, 4):
        r = Fraction(1, 2) - r
    u_lo = 2 * PI_LO * r
    u_hi = 2 * PI_HI * r
    lo, _ = _sin_taylor_bounds_first_quadrant(u_lo)
    _, hi = _sin_taylor_bounds_first_quadrant(u_hi)
    return (lo, hi) if sign == 1 else (-hi, -lo)


def cos_2pi_bounds(q: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure [lo, hi] containing cos(2 * pi * q) = sin(2*pi*(q + 1/4))."""
    return sin_2pi_bounds(q + Fraction(1, 4))


def interval_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    vals = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return min(vals), max(vals)


def interval_div_pos(a: tuple[Fraction, Fraction], pos_lo: Fraction, pos_hi: Fraction) -> tuple[Fraction, Fraction]:
    assert pos_lo > 0 and pos_lo <= pos_hi
    vals = [a[0] / pos_lo, a[0] / pos_hi, a[1] / pos_lo, a[1] / pos_hi]
    return min(vals), max(vals)


def c_h_bounds(h: int, delta: Fraction) -> tuple[Fraction, Fraction]:
    """Certified enclosure of c_h(delta) = sin(2*pi*h*delta) / (pi*h) for h >= 1."""
    assert h >= 1
    s_lo, s_hi = sin_2pi_bounds(delta * h)
    return interval_div_pos((s_lo, s_hi), PI_LO * h, PI_HI * h)


def trapezoid_hat_bounds(h: int, delta: Fraction, eps: Fraction) -> tuple[Fraction, Fraction]:
    """Certified enclosure of hat{T}_{delta, eps}(h) = sin(pi*h*(2*delta+eps))*sin(pi*h*eps) / (pi^2*h^2*eps)."""
    assert h >= 1
    s1 = sin_2pi_bounds(Fraction(h, 2) * (2 * delta + eps))
    s2 = sin_2pi_bounds(Fraction(h, 2) * eps)
    prod = interval_mul(s1, s2)
    return interval_div_pos(prod, PI_LO * PI_LO * h * h * eps, PI_HI * PI_HI * h * h * eps)


def L_half_exact(Lam: Fraction) -> Fraction:
    """Exact piecewise-linear universal simplex lower envelope L_{1/2}(Lam) on [0, 2] (from PR #62)."""
    assert Fraction(0) <= Lam <= Fraction(2)
    if Lam == Fraction(2):
        return Fraction(1, 16)
    k = int(2 * Lam)
    r = Lam - Fraction(k, 2)
    return Fraction(1, 2**k) * (Fraction(1) - r)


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


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def ordered_T3_count(A: list[int]) -> int:
    """Exact count of ordered triples (a, b, c) in A^3 with a + b = c."""
    A_set = set(A)
    return sum(1 for a in A for b in A if (a + b) in A_set)


def laurent_weighted_S_power(F: list[int], w: list[int], two_m: int) -> dict[int, int]:
    """Exact integer Laurent polynomial for (sum_{u in F} w_u (z^u - z^{-u}))^{2m}."""
    assert len(F) == len(w) and two_m >= 2 and two_m % 2 == 0
    base: Counter[int] = Counter()
    for u, wu in zip(F, w):
        if wu != 0:
            base[u] += wu
            base[-u] -= wu
    poly: dict[int, int] = {0: 1}
    for _ in range(two_m):
        nxt: Counter[int] = Counter()
        for k1, c1 in poly.items():
            for k2, c2 in base.items():
                nxt[k1 + k2] += c1 * c2
        poly = {k: c for k, c in nxt.items() if c != 0}
    return poly


def exact_E_mu_from_poly(V: list[int], poly: dict[int, int], delta: Fraction) -> tuple[Fraction, Fraction]:
    """Certified pure-Fraction enclosure of E_{mu}[M_V(delta)] from an integer Laurent polynomial."""
    c0 = poly[0]
    assert c0 != 0
    max_k = max(poly.keys())
    by_h: Counter[int] = Counter()
    for v in V:
        h = 1
        while h * v <= max_k:
            c = poly.get(h * v, 0)
            if c:
                by_h[h] += 2 * c
            h += 1
    lo = 2 * len(V) * delta
    hi = lo
    for h, tot in by_h.items():
        ratio = Fraction(tot, c0)
        ch_lo, ch_hi = c_h_bounds(h, delta)
        if ratio >= 0:
            lo += ratio * ch_lo
            hi += ratio * ch_hi
        else:
            lo += ratio * ch_hi
            hi += ratio * ch_lo
    return lo, hi


def exact_gram_rayleigh_bounds(
    V: list[int],
    F: list[int],
    w: list[int],
    delta: Fraction,
    eps_trap: Fraction | None = None,
) -> tuple[Fraction, Fraction]:
    """Certified pure-Fraction enclosure of w^T Q_F(V; delta) w / ||w||_2^2.

    If ``eps_trap`` is None, evaluates exact M_V(delta) via c_h_bounds.
    If ``eps_trap`` is given, evaluates the trapezoid majorant T_{delta, eps_trap} via trapezoid_hat_bounds.
    Aggregates integer coefficients by harmonic h BEFORE calling trig bounds for maximum tightness and speed.
    """
    assert len(F) == len(w)
    W2 = sum(x * x for x in w)
    assert W2 > 0
    # Expand w^T Q w = sum_{u,v in F} w_u w_v (hat{M}(|u-v|) - hat{M}(u+v))
    # First collect integer weight coeff_k for each k >= 0!
    coeff_k: Counter[int] = Counter()
    d = len(F)
    for i in range(d):
        wi = w[i]
        if wi == 0:
            continue
        ui = F[i]
        # Diagonal i == j
        coeff_k[0] += wi * wi
        coeff_k[2 * ui] -= wi * wi
        for j in range(i + 1, d):
            wj = w[j]
            if wj == 0:
                continue
            vj = F[j]
            prod2 = 2 * wi * wj
            coeff_k[abs(ui - vj)] += prod2
            coeff_k[ui + vj] -= prod2

    max_k = max(coeff_k.keys())
    # Group by harmonic h = k / v for v in V, k >= 1
    by_h: Counter[int] = Counter()
    for v in V:
        h = 1
        while h * v <= max_k:
            ck = coeff_k.get(h * v, 0)
            if ck:
                by_h[h] += ck
            h += 1

    # k = 0 term: coeff_k[0] == W2 (since F has distinct positive integers!)
    assert coeff_k[0] == W2
    if eps_trap is None:
        base = 2 * len(V) * delta
    else:
        base = len(V) * (2 * delta + eps_trap)
    lo = base
    hi = base
    for h, tot in by_h.items():
        ratio = Fraction(tot, W2)
        if eps_trap is None:
            bh_lo, bh_hi = c_h_bounds(h, delta)
        else:
            bh_lo, bh_hi = trapezoid_hat_bounds(h, delta, eps_trap)
        if ratio >= 0:
            lo += ratio * bh_lo
            hi += ratio * bh_hi
        else:
            lo += ratio * bh_hi
            hi += ratio * bh_lo
    return lo, hi


def propose_min_eigvec_int(
    V: list[int], F: list[int], delta: Fraction, scale: int = 1000, iters: int = 400
) -> list[int]:
    """Numerical candidate proposer (UNTRUSTED floats): returns integer vector w in Z^{|F|}."""
    d_flt = float(delta)
    max_k = 2 * max(F)
    M_hat = [0.0] * (max_k + 1)
    M_hat[0] = 2.0 * len(V) * d_flt
    for x in V:
        h = 1
        while h * x <= max_k:
            M_hat[h * x] += math.sin(2.0 * math.pi * h * d_flt) / (math.pi * h)
            h += 1
    d = len(F)
    Q = [[0.0] * d for _ in range(d)]
    for i in range(d):
        ui = F[i]
        for j in range(i, d):
            vj = F[j]
            val = M_hat[abs(ui - vj)] - M_hat[ui + vj]
            Q[i][j] = val
            Q[j][i] = val
    lam_ub = max(sum(abs(x) for x in row) for row in Q) + 1.0
    v = [math.sin(1.2345 * (i + 1) + 0.7) for i in range(d)]
    nrm = math.sqrt(sum(x * x for x in v))
    v = [x / nrm for x in v]
    for _ in range(iters):
        w = [lam_ub * v[i] - sum(Q[i][j] * v[j] for j in range(d)) for i in range(d)]
        nrm = math.sqrt(sum(x * x for x in w))
        v = [x / nrm for x in w]
    w_int = [int(round(scale * x)) for x in v]
    if all(x == 0 for x in w_int):
        w_int[0] = 1
    return w_int


def coherent_weights_int(A: list[int], t0: Fraction, scale: int = 1000) -> list[int]:
    """Deterministic integer coherent-beam weights w_v = round(scale * sin(2*pi*v*t0))."""
    return [int(round(scale * math.sin(2.0 * math.pi * v * float(t0)))) for v in A]


def theorem_3_sumrich_fusion_lower_bound(
    blocks_B: list[tuple[int, list[int], list[int]]],
    templates_R: list[tuple[int, list[int]]],
    eps_B_factor: int = 200,
    H_B_factor: int = 4000,
    eps_R_den: int = 2000,
    H_R_mult: int = 1000,
) -> tuple[Fraction, dict[str, Fraction | int]]:
    """Pure-Fraction certified lower bound of Theorem 3 (Sum-Rich Coherent Product + Block-Bonferroni Fusion).

    ``blocks_B`` is a list of ``(d_j, A_j, w_j)`` representing ``B_j = d_j * A_j`` with integer
    weights ``w_j`` on ``A_j``. ZERO flat-ratio or T_3=0 hypothesis required on ``A_j``!
    """
    n_B = sum(len(A) for _, A, _ in blocks_B)
    n_R = sum(len(S) for _, S in templates_R)
    n = n_B + n_R
    q = len(templates_R)
    d0 = Fraction(1, n + 1)

    eps_B = Fraction(1, eps_B_factor * (n + 1))
    max_A_all = max((max(A) for _, A, _ in blocks_B), default=1)
    H_B = max(H_B_factor * (n + 1) * (n + 1), 2 * max_A_all + 10)

    # 1. Verify single scale-gap condition d_{j+1} > H_B * max(B_j) + 2 * sum_{i<=j} max(B_i)
    cum_max_B = 0
    prev_max_B = 0
    for idx, (d_j, A_j, w_j) in enumerate(blocks_B):
        assert d_j >= 1 and len(A_j) == len(w_j) and len(A_j) == len(set(A_j))
        assert all(a >= 1 for a in A_j)
        assert H_B > 2 * max(A_j), "Need H_B > 2*max(A_j) for exact untruncated local Gram integral"
        max_Bj = d_j * max(A_j)
        if idx > 0:
            req = H_B * prev_max_B + 2 * cum_max_B
            assert d_j > req, f"Block B[{idx}] fails scale-gap: {d_j} <= {req}"
        prev_max_B = max_Bj
        cum_max_B += max_Bj
    K_P = 2 * cum_max_B

    # 2. Compute exact block measures & interval counts for R, verify band-separated 5-body non-resonance
    block_meas: list[Fraction] = []
    block_N: list[int] = []
    for u_a, S_a in templates_R:
        meas, N_a = exact_block_intervals_on_T(S_a, d0)
        block_meas.append(meas)
        block_N.append(N_a)
    N_tot = sum(block_N) if block_N else 1
    eps_R = Fraction(1, eps_R_den * N_tot)
    H_R = H_R_mult * N_tot * max(1, q) * max(1, q)

    u_sorted = sorted(u_a for u_a, _ in templates_R)
    if u_sorted:
        assert u_sorted[0] > K_P, f"u_1={u_sorted[0]} <= K_P={K_P}"
        cum_u = u_sorted[0]
        for a in range(1, len(u_sorted)):
            assert u_sorted[a] > H_R * cum_u + K_P, f"u_{a+1} fails 5-body non-resonance"
            cum_u += u_sorted[a]

    # 3. Exact R load vector p_a <= meas_a + 3 * N_a * eps_R and simplex lower bound L_{1/2}(Lam_R)
    p_vec = [block_meas[a] + 3 * block_N[a] * eps_R for a in range(q)]
    for p_a in p_vec:
        assert p_a <= Fraction(1, 2), f"Block load {float(p_a):.4f} > 1/2"
    Lam_R = sum(p_vec, Fraction(0))
    assert Lam_R <= Fraction(2), f"Total R load {float(Lam_R):.4f} > 2"
    psi5_lo = L_half_exact(Lam_R)

    # 4. Exact quartic Cubic B-Spline tail error E_tail(q, eta)
    N_max = max(block_N) if block_N else 0
    eta = (
        Fraction(2 * N_max, 3) / (PI_LO**4 * (eps_R**3) * ((H_R - 1) ** 3))
        if q > 0
        else Fraction(0)
    )
    E_tail = Fraction(0)
    if q > 0:
        for d in range(1, min(5, q) + 1):
            E_tail += eta * d * comb(q, d) * ((Fraction(1) + eta) ** (d - 1))

    # 5. Exact scale-invariant degree m=1 Coherent Gram Trapezoid upper bound U_B^{coh}
    tail_B_per_runner = Fraction(2, 1) / (PI_LO * PI_LO * eps_B * (H_B - 1))
    U_B_hi = Fraction(0)
    cache: dict[tuple[tuple[int, ...], tuple[int, ...]], Fraction] = {}
    for _, A_j, w_j in blocks_B:
        key = (tuple(A_j), tuple(w_j))
        if key not in cache:
            _, q_hi = exact_gram_rayleigh_bounds(A_j, A_j, w_j, d0, eps_trap=eps_B)
            cache[key] = q_hi
        U_B_hi += cache[key] + len(A_j) * tail_B_per_runner

    net_lo = psi5_lo - E_tail - U_B_hi
    return net_lo, {
        "psi5_lo": psi5_lo,
        "E_tail": E_tail,
        "U_B_hi": U_B_hi,
        "Lam_R": Lam_R,
        "n": n,
        "K_P": K_P,
    }


def build_sumrich_multiscale_instance(
    A_specs: list[tuple[list[int], Fraction]],
    R_species: list[list[int]],
    H_B_factor: int = 4000,
    H_R_mult: int = 1000,
) -> tuple[list[tuple[int, list[int], list[int]]], list[tuple[int, list[int]]]]:
    """Construct exact lacunary dilated sum-rich blocks B_j = d_j * A_j and base-separated R."""
    n_B = sum(len(A) for A, _ in A_specs)
    n_R = sum(len(S) for S in R_species)
    n = n_B + n_R
    q = len(R_species)
    d0 = Fraction(1, n + 1)
    max_A_all = max((max(A) for A, _ in A_specs), default=1)
    H_B = max(H_B_factor * (n + 1) * (n + 1), 2 * max_A_all + 10)

    blocks_B: list[tuple[int, list[int], list[int]]] = []
    cum_max_B = 0
    prev_max_B = 0
    for idx, (A_j, t0_j) in enumerate(A_specs):
        w_j = coherent_weights_int(A_j, t0_j, scale=1000)
        if idx == 0:
            d_j = 1
        else:
            d_j = H_B * prev_max_B + 2 * cum_max_B + 11
        blocks_B.append((d_j, A_j, w_j))
        prev_max_B = d_j * max(A_j)
        cum_max_B += prev_max_B

    K_P = 2 * cum_max_B
    N_tot = sum(exact_block_intervals_on_T(S, d0)[1] for S in R_species) if R_species else 1
    H_R = H_R_mult * N_tot * max(1, q) * max(1, q)

    templates_R: list[tuple[int, list[int]]] = []
    cum_u = 0
    for idx, S in enumerate(R_species):
        u = K_P + 17 if idx == 0 else H_R * cum_u + K_P + 17
        templates_R.append((u, S))
        cum_u += u
    return blocks_B, templates_R


def check_1_gram_and_coherent_identities() -> None:
    """Check 1: Exact Odd-Quadrature Gram Identity (Theorem 1A) & Coherent-Beam Identity (Theorem 2A)."""
    print("=== Check 1: Theorem 1A (Exact Odd-Quadrature Gram Identity) & Theorem 2A (Coherent-Beam Identity) ===")
    cases = [
        ("Mixed non-flat V", [2, 5, 7, 12, 19], [1, 2, 5, 7, 9, 12, 19], [3, -7, 11, 0, -5, 13, -2]),
        ("Pure Wills {1..8}", list(range(1, 9)), list(range(1, 13)), [4, -1, 8, -3, 2, 5, -6, 7, -9, 1, -2, 3]),
    ]
    for label, V, F, w in cases:
        d0 = Fraction(1, len(V) + 1)
        g_lo, g_hi = exact_gram_rayleigh_bounds(V, F, w, d0)
        poly = laurent_weighted_S_power(F, w, two_m=2)
        p_lo, p_hi = exact_E_mu_from_poly(V, poly, d0)
        # Exact algebraic identity: both methods produce the IDENTICAL rational interval!
        assert g_lo == p_lo and g_hi == p_hi, f"Mismatch on {label}: [{g_lo},{g_hi}] vs [{p_lo},{p_hi}]"
        assert g_hi - g_lo < Fraction(1, 10**4)
        print(f"  [PASS] 1A Gram == Laurent S_w^2 (exact Fraction identity) on {label:18s}: [{float(g_lo):.7f}, {float(g_hi):.7f}]")

    # Theorem 2A: Coherent-beam identity S_{w(t0)}(t) == (C_A(t - t0) - C_A(t + t0)) / 2
    A = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    t0 = Fraction(3, 44)
    for t in [Fraction(1, 17), Fraction(5, 31), Fraction(7, 19), Fraction(0)]:
        lhs_lo, lhs_hi = Fraction(0), Fraction(0)
        rhs_lo, rhs_hi = Fraction(0), Fraction(0)
        for v in A:
            s0 = sin_2pi_bounds(v * t0)
            st = sin_2pi_bounds(v * t)
            p_lo, p_hi = interval_mul(s0, st)
            lhs_lo += p_lo
            lhs_hi += p_hi
            cm_lo, cm_hi = cos_2pi_bounds(v * (t - t0))
            cp_lo, cp_hi = cos_2pi_bounds(v * (t + t0))
            rhs_lo += (cm_lo - cp_hi) / 2
            rhs_hi += (cm_hi - cp_lo) / 2
        assert lhs_lo <= rhs_hi and rhs_lo <= lhs_hi, f"Coherent identity mismatch at t={t}"
        assert max(lhs_hi - lhs_lo, rhs_hi - rhs_lo) < Fraction(1, 10**3)
        if t == 0:
            assert lhs_lo == 0 and lhs_hi == 0
    print("  [PASS] 2A Coherent-Beam identity S_{w(t0)}(t) == (C_A(t-t0) - C_A(t+t0))/2 & S(0)==0 certified.")


def check_2_sumrich_wills_local_defect() -> None:
    """Check 2: Theorem 2B — Pure Wills {1..L} & Shifted-Wills {2..L+1} beat kappa < 1/2 at degree m = 1."""
    print("=== Check 2: Theorem 2B (Sum-Rich Pure Wills & Shifted-Wills Local Defect kappa_1^{(w)} < 1/2 at m=1) ===")
    for L in [10, 20, 40]:
        A_wills = list(range(1, L + 1))
        T3_w = ordered_T3_count(A_wills)
        assert T3_w == L * (L - 1) // 2 and max(A_wills) // min(A_wills) == L
        # 1) t0 = 3 / (4*(L+1)) works even at 50% block share (n = 2L) AND 20% share (n = 5L)!
        t0_34 = Fraction(3, 4 * (L + 1))
        w_34 = coherent_weights_int(A_wills, t0_34)
        for mult, cap in [(2, Fraction(45, 100)), (5, Fraction(34, 100))]:
            d0 = Fraction(1, mult * L + 1)
            lo, hi = exact_gram_rayleigh_bounds(A_wills, A_wills, w_34, d0)
            kap_lo, kap_hi = lo / (L * d0), hi / (L * d0)
            assert kap_hi < cap < Fraction(1, 2), f"Wills L={L} mult={mult} failed: {float(kap_hi)}"
            print(
                f"  [PASS] Pure Wills {{1..{L:2d}}} (T3={T3_w:3d}, ratio={L:2d}x) t0=3/(4(L+1)) n={mult*L:3d}: "
                f"kappa_1 in [{float(kap_lo):.5f}, {float(kap_hi):.5f}] < {float(cap):.2f}"
            )
        # 2) t0 = 1 / (2*(L+1)) at 10% share (n = 10L) achieves kappa_1 < 0.19 < 1/5 (beats uniform AP m=3!)
        t0_12 = Fraction(1, 2 * (L + 1))
        w_12 = coherent_weights_int(A_wills, t0_12)
        d0_10 = Fraction(1, 10 * L + 1)
        lo, hi = exact_gram_rayleigh_bounds(A_wills, A_wills, w_12, d0_10)
        kap_lo, kap_hi = lo / (L * d0_10), hi / (L * d0_10)
        assert kap_hi < Fraction(19, 100) < Fraction(1, 5), f"Wills L={L} t0=1/2(L+1) failed: {float(kap_hi)}"
        print(
            f"  [PASS] Pure Wills {{1..{L:2d}}} (T3={T3_w:3d}, ratio={L:2d}x) t0=1/(2(L+1)) n={10*L:3d}: "
            f"kappa_1 in [{float(kap_lo):.5f}, {float(kap_hi):.5f}] < 0.19 (< AP m=3!)"
        )

    for L in [10, 20, 40]:
        A_sh = list(range(2, L + 2))
        T3_s = ordered_T3_count(A_sh)
        assert T3_s == (L - 2) * (L - 1) // 2
        t0 = Fraction(3, 4 * (L + 1))
        w = coherent_weights_int(A_sh, t0)
        d0 = Fraction(1, 5 * L + 1)
        lo, hi = exact_gram_rayleigh_bounds(A_sh, A_sh, w, d0)
        kap_lo, kap_hi = lo / (L * d0), hi / (L * d0)
        assert kap_hi < Fraction(43, 100) < Fraction(1, 2)
        print(
            f"  [PASS] Shifted-Wills {{2..{L+1:2d}}} (T3={T3_s:3d}) t0=3/(4(L+1)) n={5*L:3d}: "
            f"kappa_1 in [{float(kap_lo):.5f}, {float(kap_hi):.5f}] < 0.43"
        )


def check_3_multiscale_sumrich_and_fusion() -> None:
    """Check 3: Theorem 3 — Multi-Scale Pure-Wills Product Quadrature + Block-Bonferroni Fusion at m = 1."""
    print("=== Check 3: Theorem 3 (Multi-Scale Pure-Wills Product + Block-Bonferroni Fusion at Degree m=1) ===")

    # 3A. Pure first-moment (ZERO Q_5, ZERO combs, ZERO structure on R!):
    # 5 lacunary Pure Wills scales {1..20} (100 runners, 60.2%) + 66 COMPLETELY ARBITRARY high-freq R (39.8%, N=167)!
    A20 = list(range(1, 21))
    n_B = 100
    n_R_arb = 66
    n_tot = n_B + n_R_arb
    d0 = Fraction(1, n_tot + 1)
    eps_B = Fraction(1, 200 * (n_tot + 1))
    H_B = 4000 * (n_tot + 1) * (n_tot + 1)
    # Use t0 = 1/(2*(20+1)) = 1/42 since each scale is 20/166 = 12% of n!
    w20_half = coherent_weights_int(A20, Fraction(1, 42))
    # Explicitly construct and verify all 5 lacunary scales d_1..d_5 and concrete shifted-Wills R with min(R) > K_P:
    d_scales: list[int] = []
    cum_max_B = 0
    prev_max_B = 0
    for j in range(5):
        d_j = 1 if j == 0 else H_B * prev_max_B + 2 * cum_max_B + 11
        if j > 0:
            assert d_j > H_B * prev_max_B + 2 * cum_max_B
        d_scales.append(d_j)
        prev_max_B = d_j * max(A20)
        cum_max_B += prev_max_B
    K_P_3A = 2 * cum_max_B
    R_arb = [K_P_3A + 1 + j for j in range(n_R_arb)]  # 66 consecutive speeds (arbitrary high-freq Wills shift!)
    assert min(R_arb) > K_P_3A and len(R_arb) == n_R_arb
    _, q_hi = exact_gram_rayleigh_bounds(A20, A20, w20_half, d0, eps_trap=eps_B)
    tail_B = Fraction(2, 1) / (PI_LO * PI_LO * eps_B * (H_B - 1))
    U_B_5 = 5 * (q_hi + 20 * tail_B)
    # Since min(R_arb) > K_P = deg(P_w), every harmonic h*r (h>=1, r in R_arb) has hat{P_w}(h*r) == 0 identically,
    # so E_{mu_{P_w}}[M_{R_arb}(d0)] == 2 * |R_arb| * d0 EXACTLY regardless of the internal structure of R_arb!
    E_M_total_hi = U_B_5 + 2 * n_R_arb * d0
    assert E_M_total_hi < Fraction(1), f"3A pure first-moment failed: {float(E_M_total_hi)}"
    print(
        f"  [PASS] 3A Pure First-Moment (ZERO Q5/combs, N={n_tot+1}): 5 Pure-Wills {{1..20}} scales (100) + "
        f"{n_R_arb} arbitrary high-freq R ({100*n_R_arb/n_tot:.1f}%): E[M_V] <= {float(E_M_total_hi):.6f} < 1"
    )

    # 3B. Full alpha-sweep (alpha = 0.10, 0.25, 0.50, 0.75, 0.90 — 90% down to 10% remainder R!)
    # Every B-block is PURE WILLS {1..20} (T3=190, ratio 20x!) at degree m = 1!
    sweep_configs = [
        ("alpha=0.10 (90% R)", [(A20, Fraction(1, 42))] * 1, [[1, 2]] * 90),
        ("alpha=0.25 (75% R)", [(A20, Fraction(1, 42))] * 2, [[1, 2]] * 60),
        ("alpha=0.50 (50% R)", [(A20, Fraction(1, 42))] * 5, [[1, 2]] * 50),
        ("alpha=0.75 (25% R)", [(A20, Fraction(3, 84))] * 5, [[1, 2]] * 16 + [[1]]),
        ("alpha=0.90 (10% R)", [(A20, Fraction(3, 84))] * 5, [[1, 2]] * 5 + [[1]]),
    ]
    for lbl, A_specs, R_species in sweep_configs:
        blocks_B, templates_R = build_sumrich_multiscale_instance(A_specs, R_species)
        net_lo, info = theorem_3_sumrich_fusion_lower_bound(blocks_B, templates_R)
        assert net_lo > Fraction(0), f"3B failed on {lbl}: {float(net_lo)}"
        print(
            f"  [PASS] 3B {lbl:19s} (N={int(info['n'])+1:3d}, s={len(A_specs)} Wills scales): "
            f"L1/2={float(info['psi5_lo']):.5f} - U_B={float(info['U_B_hi']):.5f} - E_tail={float(info['E_tail']):.2e} "
            f"=> net >= +{float(net_lo):.5f} > 0"
        )

    # 3C. N = 201 Pure-Wills + 4-Species Cocktail Blockbuster at Degree m = 1!
    # 5 Pure Wills {1..20} scales (100 runners, 50%) + 100 runners of 4-species Block-Bonferroni cocktail R:
    # 15 pairs {1,2} (30) + 10 triples {1,2,3} (30) + 5 quads {1,2,3,4} (20) + 20 singletons {1} (20) = 100!
    R_cocktail = [[1, 2]] * 15 + [[1, 2, 3]] * 10 + [[1, 2, 3, 4]] * 5 + [[1]] * 20
    A_specs_201 = [(A20, Fraction(1, 42))] * 5
    blocks_B, templates_R = build_sumrich_multiscale_instance(A_specs_201, R_cocktail)
    net_lo, info = theorem_3_sumrich_fusion_lower_bound(blocks_B, templates_R)
    assert info["n"] == 200 and net_lo > Fraction(1, 10)
    print(
        f"  [PASS] 3C N=201 Pure-Wills + 4-Species Cocktail (m=1, 5x{{1..20}} + 50% cocktail R): "
        f"L1/2={float(info['psi5_lo']):.5f}, U_B={float(info['U_B_hi']):.5f}, net >= +{float(net_lo):.5f} > +0.10 > 0"
    )


HARD_BENCHMARK_SETS: list[tuple[str, list[int], str, bool, Fraction]] = [
    (
        "10 AP(210) + 10 Wills{1..10}",
        list(range(1, 11)) + [210 + i for i in range(10)],
        "V",
        True,
        Fraction(15, 32),
    ),
    (
        "Scale-tangled 3-layer [10..60]",
        [10, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 27, 48, 50, 52, 54, 56, 58, 60],
        "V",
        True,
        Fraction(1, 31),
    ),
    (
        "100% 4-Quads 4 scales (n=16)",
        [10, 20, 30, 40, 13, 26, 39, 52, 17, 34, 51, 68, 23, 46, 69, 92],
        "V",
        True,
        Fraction(5, 18),
    ),
    (
        "100% Doubling 8 wide pairs (n=16)",
        sorted([b for b in [17, 18, 20, 25, 42, 55, 79, 103]] + [2 * b for b in [17, 18, 20, 25, 42, 55, 79, 103]]),
        "V+top2n",
        False,
        Fraction(2, 19),
    ),
    (
        "Almost-Wills {1..19, 21}",
        list(range(1, 20)) + [21],
        "1..63",
        False,
        Fraction(22, 63),
    ),
]


def _build_bank(V: list[int], mode: str) -> list[int]:
    n = len(V)
    if mode == "V":
        return list(V)
    if mode == "V+top2n":
        c = Counter(a + b for a in V for b in V)
        top = [k for k, _ in c.most_common(2 * n) if k not in V]
        return sorted(set(V) | set(top))
    if mode == "1..63":
        return list(range(1, 64))
    raise ValueError(mode)


def check_4_unpartitioned_blind_spectral_certifications() -> None:
    """Check 4: Theorem 4 — Unpartitioned blind spectral certifications where PR #61 uniform S_V^4 fails."""
    print("=== Check 4: Theorem 4 (Unpartitioned Blind Spectral Pure-Fraction Certifications, Zero Labels) ===")
    for name, V, fmode, do_m2, _ in HARD_BENCHMARK_SETS:
        n = len(V)
        d0 = Fraction(1, n + 1)
        # 1. Confirm naive rational probes fail (triv == [])
        probes = [d0, Fraction(1, 3 * min(V))] + [Fraction(1, q) for q in range(2, 7)]
        for t_probe in probes:
            assert min_dist_exact(V, t_probe) < d0, f"Trivial probe {t_probe} passed on {name}!"

        # 2. Certify in pure Fraction that PR #61 uniform S_V^4 FAILS (> 1)!
        poly_unif = laurent_weighted_S_power(V, [1] * n, two_m=4)
        u4_lo, u4_hi = exact_E_mu_from_poly(V, poly_unif, d0)
        assert u4_lo > Fraction(1), f"Uniform S_V^4 did not fail on {name}: {float(u4_lo)}"

        # 3. Propose integer eigenvector w in Z^{|F|} and certify STRICTLY < 1 in pure Fraction!
        F = _build_bank(V, fmode)
        w_int = propose_min_eigvec_int(V, F, d0, scale=1000, iters=450)
        m1_lo, m1_hi = exact_gram_rayleigh_bounds(V, F, w_int, d0)
        assert m1_hi < Fraction(1), f"Spectral m=1 failed on {name}: {float(m1_hi)}"

        m2_str = ""
        if do_m2:
            poly_w4 = laurent_weighted_S_power(F, w_int, two_m=4)
            m2_lo, m2_hi = exact_E_mu_from_poly(V, poly_w4, d0)
            assert m2_hi < m1_lo and m2_hi < Fraction(6, 10), f"Spectral m=2 failed on {name}: {float(m2_hi)}"
            m2_str = f" | m=2 S_w^4 in [{float(m2_lo):.5f}, {float(m2_hi):.5f}]"

        print(
            f"  [PASS] {name:34s} (|F|={len(F):2d}): unif S_V^4>={float(u4_lo):.4f} (FAIL) => "
            f"spec m=1 in [{float(m1_lo):.5f}, {float(m1_hi):.5f}] < 1{m2_str}"
        )


def check_5_independent_rational_witnesses() -> None:
    """Check 5: Independent pure-Fraction rational lonely-time witnesses for all 5 Check 4 sets."""
    print("=== Check 5: Independent Pure-Fraction Rational Lonely-Time Witness Countercheck ===")
    for name, V, _, _, t_star in HARD_BENCHMARK_SETS:
        d0 = Fraction(1, len(V) + 1)
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:34s}: t* = {str(t_star):6s}, min||v*t*|| = {str(md):6s} >= {d0}")


def check_6_honest_boundaries_and_negatives() -> None:
    """Check 6: Honest boundaries (Szego tight-set converse, center-tapering negative, single-block guardrail)."""
    print("=== Check 6: Honest Boundaries & Preserved Negative Findings ===")

    # 6A. Szego converse boundary: tight Wills {1..15} has g_V(1/16) = 0, so every finite-bank S_w^2 stays > 1!
    V_tight = list(range(1, 16))
    d0_tight = Fraction(1, 16)
    for lbl, fmode in [("F=V (|F|=15)", "V"), ("F=V+top2n(V+V) (|F|=39)", "V+top2n")]:
        F_t = _build_bank(V_tight, fmode)
        w_t = propose_min_eigvec_int(V_tight, F_t, d0_tight, scale=1000, iters=500)
        lo, hi = exact_gram_rayleigh_bounds(V_tight, F_t, w_t, d0_tight)
        assert lo > Fraction(1), f"Tight Wills unexpectedly <= 1 on {lbl}: {float(lo)}"
        print(f"  [PASS] 6A Tight Wills {{1..15}} ({lbl:23s}): E[M] in [{float(lo):.5f}, {float(hi):.5f}] > 1 (g=0!)")

    # 6B. Negative finding preserved: center-tapered weights on flat AP {200..219} WORSEN kappa_2 vs uniform!
    V_ap = [200 + j for j in range(20)]
    d0_ap = Fraction(1, 201)
    # Uniform weights
    p_u = laurent_weighted_S_power(V_ap, [1] * 20, two_m=4)
    u_lo, u_hi = exact_E_mu_from_poly(V_ap, p_u, d0_ap)
    kap_u_hi = u_hi / (20 * d0_ap)
    assert kap_u_hi < Fraction(45, 100)
    tapers = [
        ("triangle", [min(j + 1, 20 - j) for j in range(20)]),
        ("sin", [int(round(100 * math.sin(math.pi * (j + 1) / 21))) for j in range(20)]),
        ("sin^2", [int(round(100 * (math.sin(math.pi * (j + 1) / 21) ** 2))) for j in range(20)]),
    ]
    for tname, wt in tapers:
        p_t = laurent_weighted_S_power(V_ap, wt, two_m=4)
        t_lo, t_hi = exact_E_mu_from_poly(V_ap, p_t, d0_ap)
        kap_t_lo = t_lo / (20 * d0_ap)
        assert kap_t_lo > Fraction(60, 100) > kap_u_hi
        print(
            f"  [PASS] 6B Negative preserved ({tname:8s} taper on AP_20, m=2): "
            f"kappa_2 >= {float(kap_t_lo):.4f} WORSE than uniform <= {float(kap_u_hi):.4f}"
        )

    # 6C. Single-block triviality guardrail: {1..20} alone at d0 = 1/101 is trivially solved by t0 = 3/84
    A20 = list(range(1, 21))
    assert min_dist_exact(A20, Fraction(3, 84)) == Fraction(3, 84) > Fraction(1, 101)
    print(
        "  [PASS] 6C Triviality guardrail: single block {1..20} alone is solved directly by t0=3/84; "
        "non-trivial content is Theorem 3 (multi-scale + R) & Theorem 4 (all 5 sets fail naive probes)."
    )


def main() -> None:
    t0 = time.perf_counter()
    check_1_gram_and_coherent_identities()
    check_2_sumrich_wills_local_defect()
    check_3_multiscale_sumrich_and_fusion()
    check_4_unpartitioned_blind_spectral_certifications()
    check_5_independent_rational_witnesses()
    check_6_honest_boundaries_and_negatives()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
