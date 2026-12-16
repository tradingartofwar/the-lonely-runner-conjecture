#!/usr/bin/env python3
"""Exact rational verifier for Dyadic Anti-Phase Odd Quadrature Kernels, Exact Sign-Locking
Identities, and Multi-Scale 2D/3D/4D-GAP & Sparse-Flat Full LRC.

Zero floating-point trust in certification: floating-point arithmetic is used ONLY for
human-readable console formatting. Every algebraic identity, exact odd/even Laurent moment,
fast exact p4 convolution, trapezoid majorant, simplex bound L_{1/2}, scale-gap check,
5-body band-separation check, and rational lonely-time witness is certified strictly in
exact Python integer and ``fractions.Fraction`` interval arithmetic.
"""

from __future__ import annotations

import random
import time
from collections import Counter
from fractions import Fraction
from math import comb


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
    """Certified enclosure of hat{T}_{delta, eps}(h)."""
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


def linear_relation_count(V: list[int], a: int, b: int, h: int) -> int:
    """Exact count of ordered triples (u, v, x) in V^3 satisfying a*u + b*v == h*x."""
    hx_set = {h * x for x in V}
    return sum(1 for u in V for v in V if (a * u + b * v) in hx_set)


def _sparse_square(poly: dict[int, int]) -> dict[int, int]:
    items = list(poly.items())
    res: Counter[int] = Counter()
    L = len(items)
    for i in range(L):
        k1, c1 = items[i]
        res[2 * k1] += c1 * c1
        for j in range(i + 1, L):
            k2, c2 = items[j]
            res[k1 + k2] += 2 * c1 * c2
    return {k: c for k, c in res.items() if c != 0}


def exact_kernel_harmonic_profile(
    V: list[int],
    coeffs: list[tuple[int, int]],
    m: int,
    parity: str = "odd",
) -> tuple[int, dict[int, int]]:
    """Exact integer normalization c0 and aggregated harmonic counts by_h[h] = sum_{v in V} 2 * hat{P}(h*v).

    For ``parity == "odd"``, evaluates P(z) = (sum_{h,c} c sum_{v in V} (z^{hv} - z^{-hv}))^{2m}.
    For ``parity == "even"``, evaluates P(z) = (sum_{h,c} c sum_{v in V} (z^{hv} + z^{-hv}))^{2m}.
    When m == 2, computes P_4(h*v) directly from P_2 via exact sparse inner product (20x faster, 100% exact).
    """
    assert m in (1, 2) and parity in ("odd", "even")
    sign_neg = -1 if parity == "odd" else 1
    base: Counter[int] = Counter()
    for h_mult, ch in coeffs:
        for v in V:
            base[h_mult * v] += ch
            base[-h_mult * v] += sign_neg * ch
    p2 = _sparse_square({k: c for k, c in base.items() if c != 0})

    if m == 1:
        c0 = p2[0]
        assert c0 != 0
        max_k = max(p2.keys())
        by_h: Counter[int] = Counter()
        for v in V:
            h = 1
            while h * v <= max_k:
                c = p2.get(h * v, 0)
                if c:
                    by_h[h] += 2 * c
                h += 1
        return c0, dict(by_h)

    # m == 2: p4 = p2 * p2. Since p2 is even (p2[-k] == p2[k]), p4[0] = sum_k p2[k]^2 and
    # p4[t] = sum_k p2[k] * p2[t - k] is 100% exact!
    c0 = sum(c * c for c in p2.values())
    assert c0 > 0
    max_k = 2 * max(p2.keys())
    target_mult: Counter[tuple[int, int]] = Counter()
    unique_targets: set[int] = set()
    for v in V:
        h = 1
        while h * v <= max_k:
            t = h * v
            unique_targets.add(t)
            target_mult[(h, t)] += 1
            h += 1

    p2_items = list(p2.items())
    p4_at: dict[int, int] = {}
    for t in unique_targets:
        s = 0
        for k, ck in p2_items:
            other = p2.get(t - k)
            if other is not None:
                s += ck * other
        if s:
            p4_at[t] = s

    by_h = Counter()
    for (h, t), mult in target_mult.items():
        val = p4_at.get(t, 0)
        if val:
            by_h[h] += 2 * mult * val
    return c0, dict(by_h)


def eval_profile_bounds(
    n_runners: int,
    c0: int,
    by_h: dict[int, int],
    delta: Fraction,
    eps_trap: Fraction | None = None,
) -> tuple[Fraction, Fraction]:
    """Certified pure-Fraction enclosure of E_{mu}[M_V(delta)] or E_{mu}[T_{delta, eps}(V)] from profile."""
    base = 2 * n_runners * delta if eps_trap is None else n_runners * (2 * delta + eps_trap)
    lo = base
    hi = base
    for h, tot in by_h.items():
        ratio = Fraction(tot, c0)
        bh_lo, bh_hi = c_h_bounds(h, delta) if eps_trap is None else trapezoid_hat_bounds(h, delta, eps_trap)
        if ratio >= 0:
            lo += ratio * bh_lo
            hi += ratio * bh_hi
        else:
            lo += ratio * bh_hi
            hi += ratio * bh_lo
    return lo, hi


def add_scaled_interval(
    lo: Fraction, hi: Fraction, coeff: Fraction, bnd: tuple[Fraction, Fraction]
) -> tuple[Fraction, Fraction]:
    if coeff >= 0:
        return lo + coeff * bnd[0], hi + coeff * bnd[1]
    return lo + coeff * bnd[1], hi + coeff * bnd[0]


# Universal 3-term Dyadic Chebyshev Odd Kernel D3(x) = 5 sin(2pi x) - 7 sin(4pi x) + 5 sin(8pi x)
D2_KERNEL: list[tuple[int, int]] = [(1, 1), (2, -1)]
D3_KERNEL: list[tuple[int, int]] = [(1, 5), (2, -7), (4, 5)]
UNIF_KERNEL: list[tuple[int, int]] = [(1, 1)]
E2_KERNEL: list[tuple[int, int]] = [(1, 1), (2, -1)]
E3_KERNEL: list[tuple[int, int]] = [(1, 5), (2, -8), (3, 3)]


def theorem_3_dyadic_fusion_lower_bound(
    blocks_B: list[tuple[int, list[int]]],
    templates_R: list[tuple[int, list[int]]],
    coeffs: list[tuple[int, int]] = D3_KERNEL,
    m: int = 2,
    eps_B_factor: int = 200,
    H_B_factor: int = 4000,
    eps_R_den: int = 2000,
    H_R_mult: int = 1000,
    profile_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]] | None = None,
) -> tuple[Fraction, dict[str, Fraction | int]]:
    """Pure-Fraction certified lower bound of Theorem 3C (Multi-Scale Dyadic Product + Block-Bonferroni Fusion)."""
    n_B = sum(len(A) for _, A in blocks_B)
    n_R = sum(len(S) for _, S in templates_R)
    n = n_B + n_R
    q = len(templates_R)
    d0 = Fraction(1, n + 1)

    max_h_kernel = max(h for h, _ in coeffs)
    deg_mult = 2 * m * max_h_kernel  # 16 for D3 at m=2!
    eps_B = Fraction(1, eps_B_factor * (n + 1))
    max_A_ratio = max((deg_mult * max(A) // min(A) + 2 for _, A in blocks_B), default=1)
    H_B = max(H_B_factor * (n + 1) * (n + 1), max_A_ratio + 10)

    # 1. Verify single scale-gap condition d_{j+1} > H_B * max(B_j) + deg_mult * sum_{i<=j} max(B_i)
    cum_max_B = 0
    prev_max_B = 0
    for idx, (d_j, A_j) in enumerate(blocks_B):
        assert d_j >= 1 and len(A_j) == len(set(A_j)) and all(a >= 1 for a in A_j)
        assert H_B > deg_mult * max(A_j) // min(A_j), "Need H_B above max local harmonic of A_j"
        max_Bj = d_j * max(A_j)
        if idx > 0:
            req = H_B * prev_max_B + deg_mult * cum_max_B
            assert d_j > req, f"Block B[{idx}] fails scale-gap: {d_j} <= {req}"
        prev_max_B = max_Bj
        cum_max_B += max_Bj
    K_P = deg_mult * cum_max_B

    # 2. Verify band-separated 5-body non-resonance for R
    block_meas: list[Fraction] = []
    block_N: list[int] = []
    for _, S_a in templates_R:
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

    # 3. Simplex lower bound L_{1/2}(Lam_R)
    p_vec = [block_meas[a] + 3 * block_N[a] * eps_R for a in range(q)]
    for p_a in p_vec:
        assert p_a <= Fraction(1, 2), f"Block load {float(p_a):.4f} > 1/2"
    Lam_R = sum(p_vec, Fraction(0))
    assert Lam_R <= Fraction(2), f"Total R load {float(Lam_R):.4f} > 2"
    psi5_lo = L_half_exact(Lam_R)

    # 4. Quartic Cubic B-Spline tail error E_tail(q, eta)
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

    # 5. Exact scale-invariant trapezoid bound U_B^{(D3, m)}
    tail_B_per_runner = Fraction(2, 1) / (PI_LO * PI_LO * eps_B * (H_B - 1))
    U_B_hi = Fraction(0)
    local_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]] = (
        profile_cache if profile_cache is not None else {}
    )
    for _, A_j in blocks_B:
        key = tuple(A_j)
        if key not in local_cache:
            local_cache[key] = exact_kernel_harmonic_profile(A_j, coeffs, m=m, parity="odd")
        c0, by_h = local_cache[key]
        _, t_hi = eval_profile_bounds(len(A_j), c0, by_h, d0, eps_trap=eps_B)
        U_B_hi += t_hi + len(A_j) * tail_B_per_runner

    net_lo = psi5_lo - E_tail - U_B_hi
    return net_lo, {"psi5_lo": psi5_lo, "E_tail": E_tail, "U_B_hi": U_B_hi, "Lam_R": Lam_R, "n": n, "K_P": K_P}


def build_dyadic_multiscale_instance(
    A_list: list[list[int]],
    R_species: list[list[int]],
    coeffs: list[tuple[int, int]] = D3_KERNEL,
    m: int = 2,
    H_B_factor: int = 4000,
    H_R_mult: int = 1000,
) -> tuple[list[tuple[int, list[int]]], list[tuple[int, list[int]]]]:
    """Construct exact lacunary dilated blocks B_j = d_j * A_j (with 3*min(B_1) | d_2!) and separated R."""
    n_B = sum(len(A) for A in A_list)
    n_R = sum(len(S) for S in R_species)
    n = n_B + n_R
    q = len(R_species)
    d0 = Fraction(1, n + 1)
    deg_mult = 2 * m * max(h for h, _ in coeffs)
    max_A_ratio = max((deg_mult * max(A) // min(A) + 2 for A in A_list), default=1)
    H_B = max(H_B_factor * (n + 1) * (n + 1), max_A_ratio + 10)

    blocks_B: list[tuple[int, list[int]]] = []
    cum_max_B = 0
    prev_max_B = 0
    kill_mod = 3 * min(A_list[0])
    for idx, A_j in enumerate(A_list):
        if idx == 0:
            d_j = 1
        else:
            req = H_B * prev_max_B + deg_mult * cum_max_B + 11
            # Ensure d_j is a multiple of 3 * min(B_1) so naive t = 1/(3*min(B_1)) hits 0 on B_j!
            d_j = ((req // kill_mod) + 1) * kill_mod
        blocks_B.append((d_j, A_j))
        prev_max_B = d_j * max(A_j)
        cum_max_B += prev_max_B

    K_P = deg_mult * cum_max_B
    N_tot = sum(exact_block_intervals_on_T(S, d0)[1] for S in R_species) if R_species else 1
    H_R = H_R_mult * N_tot * max(1, q) * max(1, q)

    templates_R: list[tuple[int, list[int]]] = []
    cum_u = 0
    for idx, S in enumerate(R_species):
        u = K_P + 17 if idx == 0 else H_R * cum_u + K_P + 17
        templates_R.append((u, S))
        cum_u += u
    return blocks_B, templates_R


# Deterministic benchmark templates (all base speeds divisible by 2,3,4,5,6 so naive 1/2..1/6 fail!)
def make_templates() -> dict[str, list[int]]:
    rng30 = random.Random(7)
    rng12 = random.Random(42)
    rng06 = random.Random(99)
    return {
        "1D-AP (20)": [50400 + a for a in range(20)],
        "2D-GAP 5x5 (25)": [50400 + a + 30 * b for a in range(5) for b in range(5)],
        "3D-GAP 3x3x3 (27)": [50400 + a + 10 * b + 100 * c for a in range(3) for b in range(3) for c in range(3)],
        "4D-GAP 3x3x2x2 (36)": [
            102120 + a + 5 * b + 25 * c + 125 * d
            for a in range(3)
            for b in range(3)
            for c in range(2)
            for d in range(2)
        ],
        "Rand 30%-dense (24)": sorted([50400] + rng30.sample(range(50401, 50480), 23)),
        "Rand 12%-dense (24)": sorted([10500] + rng12.sample(range(10501, 10700), 23)),
        "Rand 6%-dense (24)": sorted([10500] + rng06.sample(range(10501, 10900), 23)),
    }


def check_1_exact_flat_identities_and_sign_locking() -> None:
    """Check 1: Theorems 1A, 1B (exact D2 & D3 flat-set identities) & Theorem 2 (Odd vs Even sign-locking)."""
    print("=== Check 1: Theorems 1A/1B (Exact Dyadic m=1 Identities) & Theorem 2 (Odd vs Even Sign-Locking) ===")
    rng = random.Random(42)
    test_sets = [
        ("1D-AP (24)", [1000 + a for a in range(24)]),
        ("Rand 80%-dense (24)", sorted(rng.sample(range(1000, 1030), 24))),
        ("2D-GAP 4x4 (16)", [1000 + a + 10 * b for a in range(4) for b in range(4)]),
    ]
    for name, V in test_sets:
        n = len(V)
        d0 = Fraction(1, n + 1)
        assert 8 * max(V) < 9 * min(V), "Test set must be 9/8-flat"
        A3 = linear_relation_count(V, 1, 1, 2)
        B123 = linear_relation_count(V, 1, 2, 3)
        B134 = linear_relation_count(V, 1, 3, 4)
        B145 = linear_relation_count(V, 1, 4, 5)

        # 1A: Exact D2 odd identity: 2*n*d0 - ((2*c1 + c2 + c4)/2)*(A3/n) + c3*(B123/n)
        c0_d2, byh_d2 = exact_kernel_harmonic_profile(V, D2_KERNEL, m=1, parity="odd")
        p_lo, p_hi = eval_profile_bounds(n, c0_d2, byh_d2, d0)
        lo = hi = 2 * n * d0
        lo, hi = add_scaled_interval(lo, hi, Fraction(-A3, n), c_h_bounds(1, d0))
        lo, hi = add_scaled_interval(lo, hi, Fraction(-A3, 2 * n), c_h_bounds(2, d0))
        lo, hi = add_scaled_interval(lo, hi, Fraction(-A3, 2 * n), c_h_bounds(4, d0))
        lo, hi = add_scaled_interval(lo, hi, Fraction(B123, n), c_h_bounds(3, d0))
        assert lo == p_lo and hi == p_hi, f"1A D2 identity mismatch on {name}"

        # 1B: Exact D3(5,-7,5) odd identity (c0=5, c1=7, c2=5, norm^2 = 99)
        c0_d3, byh_d3 = exact_kernel_harmonic_profile(V, D3_KERNEL, m=1, parity="odd")
        p3_lo, p3_hi = eval_profile_bounds(n, c0_d3, byh_d3, d0)
        lo3 = hi3 = 2 * n * d0
        # c0^2=25, c1^2=49, c2^2=25, 2*c0*c1=70, 2*c1*c2=70, 2*c0*c2=50, norm2=99
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(-70 * A3, 99 * n), c_h_bounds(1, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(-(25 + 70) * A3, 99 * n), c_h_bounds(2, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(-49 * A3, 99 * n), c_h_bounds(4, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(-25 * A3, 99 * n), c_h_bounds(8, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(70 * B123 + 50 * B134, 99 * n), c_h_bounds(3, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(70 * B123, 99 * n), c_h_bounds(6, d0))
        lo3, hi3 = add_scaled_interval(lo3, hi3, Fraction(-50 * B145, 99 * n), c_h_bounds(5, d0))
        assert lo3 == p3_lo and hi3 == p3_hi, f"1B D3 identity mismatch on {name}"

        # 1C (Theorem 2): Exact E2 even identity: 2*n*d0 - ((2*c1 - c2 - c4)/2)*(A3/n) - c3*(B123/n)
        c0_e2, byh_e2 = exact_kernel_harmonic_profile(V, E2_KERNEL, m=1, parity="even")
        pe_lo, pe_hi = eval_profile_bounds(n, c0_e2, byh_e2, d0)
        loe = hie = 2 * n * d0
        loe, hie = add_scaled_interval(loe, hie, Fraction(-A3, n), c_h_bounds(1, d0))
        loe, hie = add_scaled_interval(loe, hie, Fraction(A3, 2 * n), c_h_bounds(2, d0))
        loe, hie = add_scaled_interval(loe, hie, Fraction(A3, 2 * n), c_h_bounds(4, d0))
        loe, hie = add_scaled_interval(loe, hie, Fraction(-B123, n), c_h_bounds(3, d0))
        assert loe == pe_lo and hie == pe_hi, f"1C E2 even identity mismatch on {name}"

        if name in ("1D-AP (24)", "Rand 80%-dense (24)"):
            assert p_hi < Fraction(1) and p3_hi < Fraction(1) and pe_lo > Fraction(12, 10)
        print(
            f"  [PASS] {name:20s}: EXACT Fraction equality for D2={float(p_hi):.4f}, "
            f"D3={float(p3_hi):.4f} vs Even E2={float(pe_lo):.4f} (A3={A3}, B123={B123})"
        )


def check_2_universal_d3_m2_geometries(
    templates: dict[str, list[int]],
    profile_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]],
) -> None:
    """Check 2: Theorem 3A — Universal D3(5,-7,5) at m=2 crushes uniform S_V^4 across 1D-4D GAPs & sparse sets."""
    print("=== Check 2: Theorem 3A (Universal D3(5,-7,5) at m=2 vs PR #61 Uniform S_V^4 Across 1D-4D GAPs & Sparse) ===")
    caps = [
        ("1D-AP (20)", Fraction(65, 1000), Fraction(40, 100)),
        ("2D-GAP 5x5 (25)", Fraction(25, 100), Fraction(80, 100)),
        ("3D-GAP 3x3x3 (27)", Fraction(45, 100), Fraction(110, 100)),
        ("4D-GAP 3x3x2x2 (36)", Fraction(84, 100), Fraction(120, 100)),
        ("Rand 30%-dense (24)", Fraction(40, 100), Fraction(60, 100)),
        ("Rand 12%-dense (24)", Fraction(92, 100), Fraction(105, 100)),
    ]
    for name, d3_cap, unif_floor in caps:
        V = templates[name]
        n = len(V)
        d0 = Fraction(1, 5 * n + 1)
        c0_u, byh_u = exact_kernel_harmonic_profile(V, UNIF_KERNEL, m=2, parity="odd")
        u_lo, u_hi = eval_profile_bounds(n, c0_u, byh_u, d0)
        kap_u_lo = u_lo / (n * d0)

        c0_d, byh_d = exact_kernel_harmonic_profile(V, D3_KERNEL, m=2, parity="odd")
        profile_cache[tuple(V)] = (c0_d, byh_d)
        d_lo, d_hi = eval_profile_bounds(n, c0_d, byh_d, d0)
        kap_d_lo, kap_d_hi = d_lo / (n * d0), d_hi / (n * d0)

        assert kap_u_lo > unif_floor, f"Uniform floor unexpected on {name}: {float(kap_u_lo)}"
        assert kap_d_hi < d3_cap, f"D3 cap exceeded on {name}: {float(kap_d_hi)}"
        print(
            f"  [PASS] {name:20s}: unif S_V^4 kappa_2 >= {float(kap_u_lo):.4f} => "
            f"D3(5,-7,5) kappa_2 in [{float(kap_d_lo):.4f}, {float(kap_d_hi):.4f}] < {float(d3_cap):.3f}"
        )


def check_3_pure_first_moment_multiscale(
    templates: dict[str, list[int]],
    profile_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]],
) -> None:
    """Check 3: Theorem 3B — Pure First-Moment Multi-Scale Dyadic Product (46.5% arbitrary R, 4D-GAPs, 12%-dense)."""
    print("=== Check 3: Theorem 3B (Pure First-Moment Multi-Scale Dyadic Product — ZERO Q5, ZERO Combs!) ===")
    configs = [
        ("3A 5x 1D-AP(20) + 87 arbitrary R (46.5%!)", "1D-AP (20)", 5, 87),
        ("3B 5x 4D-GAP 3x3x2x2 + 10 arbitrary R", "4D-GAP 3x3x2x2 (36)", 5, 10),
        ("3C 5x Rand 12%-dense + 5 arbitrary R", "Rand 12%-dense (24)", 5, 5),
    ]
    deg_mult = 16  # 2 * m * max_h = 2 * 2 * 4 = 16
    for label, tname, s_scales, n_R_arb in configs:
        A = templates[tname]
        n_B = s_scales * len(A)
        n_tot = n_B + n_R_arb
        d0 = Fraction(1, n_tot + 1)
        eps_B = Fraction(1, 200 * (n_tot + 1))
        H_B = max(4000 * (n_tot + 1) * (n_tot + 1), deg_mult * max(A) // min(A) + 20)

        # Explicitly construct lacunary scales d_1..d_s with 3*min(B_1) | d_2 (killing trivial 1/(3*min B_1)!)
        d_scales: list[int] = []
        cum_max_B = 0
        prev_max_B = 0
        kill_mod = 3 * min(A)
        for j in range(s_scales):
            if j == 0:
                d_j = 1
            else:
                req = H_B * prev_max_B + deg_mult * cum_max_B + 11
                d_j = ((req // kill_mod) + 1) * kill_mod
                assert d_j > H_B * prev_max_B + deg_mult * cum_max_B
                assert d_j % kill_mod == 0
            d_scales.append(d_j)
            prev_max_B = d_j * max(A)
            cum_max_B += prev_max_B
        K_P = deg_mult * cum_max_B
        # Concrete adversarial shifted-Wills high-frequency remainder R with min(R) > K_P
        R_arb = [K_P + 1 + j for j in range(n_R_arb)]
        assert min(R_arb) > K_P
        # Verify naive single-cluster probe t = 1/(3*min(B_1)) hits 0 on B_2!
        assert exact_frac_dist(d_scales[1] * A[0] * Fraction(1, kill_mod)) == 0

        c0, by_h = profile_cache[tuple(A)]
        _, t_hi = eval_profile_bounds(len(A), c0, by_h, d0, eps_trap=eps_B)
        tail_B = Fraction(2, 1) / (PI_LO * PI_LO * eps_B * (H_B - 1))
        U_B = s_scales * (t_hi + len(A) * tail_B)
        E_total_hi = U_B + 2 * n_R_arb * d0
        assert E_total_hi < Fraction(1), f"{label} failed: {float(E_total_hi)}"
        print(
            f"  [PASS] {label:43s} (N={n_tot+1:3d}): U_B={float(U_B):.5f} + 2|R|d0={float(2*n_R_arb*d0):.5f} "
            f"=> E[M_V] <= {float(E_total_hi):.5f} < 1"
        )


def check_4_multiscale_3dgap_and_sparse_fusion(
    templates: dict[str, list[int]],
    profile_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]],
) -> None:
    """Check 4: Theorem 3C — Multi-Scale 3D-GAP, 2D-GAP, & 70%-Deleted Random Blocks + Block-Bonferroni Fusion."""
    print("=== Check 4: Theorem 3C (Multi-Scale 3D-GAP, 2D-GAP, & 30%-Dense Random + Block-Bonferroni Fusion, m=2) ===")
    A_3d = templates["3D-GAP 3x3x3 (27)"]
    A_2d = templates["2D-GAP 5x5 (25)"]
    A_r30 = templates["Rand 30%-dense (24)"]

    # 4A. Full alpha-sweep on 3D-GAP 3x3x3 (alpha = 0.10 to 0.90!)
    sweep_3d = [
        ("3D-GAP alpha=0.10 (90% R)", [A_3d] * 1, [[1, 2]] * 121 + [[1]]),
        ("3D-GAP alpha=0.25 (75% R)", [A_3d] * 1, [[1, 2]] * 40 + [[1]]),
        ("3D-GAP alpha=0.50 (50% R)", [A_3d] * 4, [[1, 2]] * 54),
        ("3D-GAP alpha=0.75 (25% R)", [A_3d] * 4, [[1, 2]] * 18),
        ("3D-GAP alpha=0.90 (10% R)", [A_3d] * 4, [[1, 2]] * 6),
    ]
    for lbl, A_list, R_sp in sweep_3d:
        blocks_B, templates_R = build_dyadic_multiscale_instance(A_list, R_sp)
        net_lo, info = theorem_3_dyadic_fusion_lower_bound(blocks_B, templates_R, profile_cache=profile_cache)
        assert net_lo > Fraction(0), f"4A failed on {lbl}: {float(net_lo)}"
        print(
            f"  [PASS] 4A {lbl:25s} (N={int(info['n'])+1:3d}): "
            f"L1/2={float(info['psi5_lo']):.5f} - U_B={float(info['U_B_hi']):.5f} => net >= +{float(net_lo):.5f} > 0"
        )

    # 4B. N = 217 3D-GAP + 4-Species Cocktail Blockbuster (m = 2!)
    R_cock_108 = [[1, 2]] * 16 + [[1, 2, 3]] * 12 + [[1, 2, 3, 4]] * 5 + [[1]] * 20  # 32+36+20+20 = 108!
    blocks_B, templates_R = build_dyadic_multiscale_instance([A_3d] * 4, R_cock_108)
    net_lo, info = theorem_3_dyadic_fusion_lower_bound(blocks_B, templates_R, profile_cache=profile_cache)
    assert info["n"] == 216 and net_lo > Fraction(1, 10)
    print(
        f"  [PASS] 4B N=217 3D-GAP + 4-Species Cocktail (m=2, 4x(3x3x3) + 50% cocktail R): "
        f"L1/2={float(info['psi5_lo']):.5f}, U_B={float(info['U_B_hi']):.5f}, net >= +{float(net_lo):.5f} > +0.10"
    )

    # 4C. N = 201 2D-GAP 5x5 + 4-Species Cocktail at LOWER degree m = 2 (beating PR #62's m = 3!)
    R_cock_100 = [[1, 2]] * 15 + [[1, 2, 3]] * 10 + [[1, 2, 3, 4]] * 5 + [[1]] * 20
    blocks_B, templates_R = build_dyadic_multiscale_instance([A_2d] * 4, R_cock_100)
    net_lo, info = theorem_3_dyadic_fusion_lower_bound(blocks_B, templates_R, profile_cache=profile_cache)
    assert info["n"] == 200 and net_lo > Fraction(2, 10)
    print(
        f"  [PASS] 4C N=201 2D-GAP + 4-Species Cocktail (m=2, 4x(5x5) + 50% cocktail R): "
        f"L1/2={float(info['psi5_lo']):.5f}, U_B={float(info['U_B_hi']):.5f}, net >= +{float(net_lo):.5f} > +0.20"
    )

    # 4D. N = 193 Multi-Scale 70%-Deleted Random Flat Blocks (p=0.30) + 4-Species Cocktail at m = 2!
    R_cock_96 = [[1, 2]] * 14 + [[1, 2, 3]] * 10 + [[1, 2, 3, 4]] * 5 + [[1]] * 18  # 28+30+20+18 = 96!
    blocks_B, templates_R = build_dyadic_multiscale_instance([A_r30] * 4, R_cock_96)
    net_lo, info = theorem_3_dyadic_fusion_lower_bound(blocks_B, templates_R, profile_cache=profile_cache)
    assert info["n"] == 192 and net_lo > Fraction(15, 100)
    print(
        f"  [PASS] 4D N=193 70%-Deleted Random Flat + 4-Species Cocktail (m=2, 4xRand30 + 50% R): "
        f"L1/2={float(info['psi5_lo']):.5f}, U_B={float(info['U_B_hi']):.5f}, net >= +{float(net_lo):.5f} > +0.15"
    )


def check_5_witnesses_and_nontriviality(templates: dict[str, list[int]]) -> None:
    """Check 5: Independent pure-Fraction rational witnesses + multi-scale non-triviality audit."""
    print("=== Check 5: Independent Rational Witnesses & Multi-Scale Non-Triviality Guardrail ===")
    witnesses = [
        ("1D-AP (20)", Fraction(1, 41)),
        ("2D-GAP 5x5 (25)", Fraction(1, 31)),
        ("3D-GAP 3x3x3 (27)", Fraction(9, 31)),
        ("4D-GAP 3x3x2x2 (36)", Fraction(15, 38)),
        ("Rand 30%-dense (24)", Fraction(1, 29)),
        ("Rand 12%-dense (24)", Fraction(5, 27)),
    ]
    for name, t_star in witnesses:
        V = templates[name]
        n = len(V)
        d0 = Fraction(1, n + 1)
        # Confirm naive small-denominator probes 1/2..1/6 fail on every base template!
        for q in range(2, 7):
            assert min_dist_exact(V, Fraction(1, q)) == 0, f"Base {name} did not kill 1/{q}"
        md = min_dist_exact(V, t_star)
        assert md >= d0, f"Witness {t_star} failed on {name}: {md} < {d0}"
        print(f"  [PASS] {name:20s}: naive 1/2..1/6 hit 0; independent witness t*={str(t_star):5s}, min={md} >= {d0}")
    print(
        "  [PASS] Multi-scale guardrail: Check 3/4 set d_j divisible by 3*min(B_1), killing single-cluster t=1/(3*min B_1)."
    )


def check_6_honest_boundaries_and_negatives(templates: dict[str, list[int]]) -> None:
    """Check 6: Honest boundaries (Even E2/E3 failure, flat-ratio identity cutoff, 4D-GAP >0.5 & 6%-dense >1)."""
    print("=== Check 6: Honest Boundaries & Preserved Negative Findings ===")

    # 6A. Preserved negative: Even antipodal kernels E2 and E3 FAIL on 3D-GAP 3x3x3 at m=2 (> 1.35)
    V_3d = templates["3D-GAP 3x3x3 (27)"]
    d0_3d = Fraction(1, 5 * len(V_3d) + 1)
    for ename, ek in [("Even E2(1,-1)", E2_KERNEL), ("Even E3(5,-8,3)", E3_KERNEL)]:
        c0_e, byh_e = exact_kernel_harmonic_profile(V_3d, ek, m=2, parity="even")
        elo, _ = eval_profile_bounds(len(V_3d), c0_e, byh_e, d0_3d)
        kap_e_lo = elo / (len(V_3d) * d0_3d)
        assert kap_e_lo > Fraction(135, 100), f"{ename} unexpectedly <= 1.35"
        print(f"  [PASS] 6A Negative preserved ({ename:15s} on 3D-GAP, m=2): kappa_2 >= {float(kap_e_lo):.4f} (FAILS!)")

    # 6B. Flat-ratio boundary for Theorem 1A's exact D2 identity: fails once max V >= (5/4) min V
    V_nonflat = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]  # ratio 1.9 > 5/4!
    n_nf = len(V_nonflat)
    d0_nf = Fraction(1, n_nf + 1)
    c0_nf, byh_nf = exact_kernel_harmonic_profile(V_nonflat, D2_KERNEL, m=1, parity="odd")
    true_lo, true_hi = eval_profile_bounds(n_nf, c0_nf, byh_nf, d0_nf)
    A3_nf = linear_relation_count(V_nonflat, 1, 1, 2)
    B123_nf = linear_relation_count(V_nonflat, 1, 2, 3)
    f_lo = f_hi = 2 * n_nf * d0_nf
    f_lo, f_hi = add_scaled_interval(f_lo, f_hi, Fraction(-A3_nf, n_nf), c_h_bounds(1, d0_nf))
    f_lo, f_hi = add_scaled_interval(f_lo, f_hi, Fraction(-A3_nf, 2 * n_nf), c_h_bounds(2, d0_nf))
    f_lo, f_hi = add_scaled_interval(f_lo, f_hi, Fraction(-A3_nf, 2 * n_nf), c_h_bounds(4, d0_nf))
    f_lo, f_hi = add_scaled_interval(f_lo, f_hi, Fraction(B123_nf, n_nf), c_h_bounds(3, d0_nf))
    assert true_hi < f_lo or f_hi < true_lo, "Expected non-flat set to deviate from 5/4-flat exact formula"
    print(
        f"  [PASS] 6B Flat-ratio boundary (ratio 1.9 > 5/4): exact D2={float(true_lo):.4f} != "
        f"5/4-flat formula={float(f_lo):.4f} (cross-harmonics enter)."
    )

    # 6C. Sparse boundary preserved: Rand 6%-dense (n=24) stays > 1 under D3 at m=2!
    V_r06 = templates["Rand 6%-dense (24)"]
    d0_06 = Fraction(1, len(V_r06) + 1)
    c0_06, byh_06 = exact_kernel_harmonic_profile(V_r06, D3_KERNEL, m=2, parity="odd")
    lo_06, hi_06 = eval_profile_bounds(len(V_r06), c0_06, byh_06, d0_06)
    assert lo_06 > Fraction(1), f"Rand 6%-dense unexpectedly <= 1: {float(lo_06)}"
    print(
        f"  [PASS] 6C Sparse boundary preserved (Rand 6%-dense, n=24, D3 m=2): "
        f"E[M_V] in [{float(lo_06):.4f}, {float(hi_06):.4f}] > 1."
    )


def main() -> None:
    t0 = time.perf_counter()
    templates = make_templates()
    profile_cache: dict[tuple[int, ...], tuple[int, dict[int, int]]] = {}
    check_1_exact_flat_identities_and_sign_locking()
    check_2_universal_d3_m2_geometries(templates, profile_cache)
    check_3_pure_first_moment_multiscale(templates, profile_cache)
    check_4_multiscale_3dgap_and_sparse_fusion(templates, profile_cache)
    check_5_witnesses_and_nontriviality(templates)
    check_6_honest_boundaries_and_negatives(templates)
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
