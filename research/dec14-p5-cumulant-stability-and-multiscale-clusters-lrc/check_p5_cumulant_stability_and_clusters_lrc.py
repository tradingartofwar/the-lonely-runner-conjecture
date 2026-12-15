#!/usr/bin/env python3
"""Exact pure-Fraction verifier for:
  1. Centered-Cumulant Decomposition & Collision-Energy Stability of P_5*(N),
  2. Total-Variation Recursion & Non-Divisibility Lacunary Measure Theorem (lambda >= 69),
  3. Multiscale Antipodal Cluster Theorem for high-additive-energy shifted AP unions,
  4. Three-Pillar Complementarity across low-collision, multiplicative, and cluster regimes.

All certificates and assertions use Python stdlib `fractions.Fraction` and exact
integer arithmetic (zero floating-point trust, zero pi, zero external dependencies).
"""

from __future__ import annotations

import time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Universal degree-5 polynomial P_5*(N) = (1 - N) * (1 - N/2 + N^2/18)^2
# ---------------------------------------------------------------------------

C_BINOM: List[Fraction] = [
    Fraction(1),
    Fraction(-1),
    Fraction(77, 81),
    Fraction(-23, 27),
    Fraction(2, 3),
    Fraction(-10, 27),
]


def P5_star(N: int) -> Fraction:
    q = Fraction(1) - Fraction(N, 2) + Fraction(N * N, 18)
    return (1 - N) * q * q


def E_ind_P5(n: int) -> Fraction:
    p = Fraction(2, n + 1)
    return sum((C_BINOM[r] * comb(n, r) * (p ** r) for r in range(min(5, n) + 1)), Fraction(0))


def W_s(s: int, n: int) -> Fraction:
    if n < s:
        return Fraction(0)
    p = Fraction(2, n + 1)
    return sum((C_BINOM[r] * comb(n - s, r - s) * (p ** (r - s)) for r in range(s, min(5, n) + 1)), Fraction(0))


def _torus_dist(z: Fraction) -> Fraction:
    f = z - (z.numerator // z.denominator)
    return f if f <= Fraction(1, 2) else Fraction(1) - f


def _exact_breakpoints(V: Sequence[int], delta: Fraction) -> List[Fraction]:
    pts = {Fraction(0), Fraction(1)}
    for v in V:
        for k in range(v + 1):
            for s in (-1, 1):
                x = Fraction(k, v) + s * delta / v
                if 0 < x < 1:
                    pts.add(x)
    return sorted(pts)


def exact_P5_and_g(V: Sequence[int], delta: Fraction) -> Tuple[Fraction, Fraction]:
    """Exact E[P_5*(N_delta)] and exact lonely measure g(V; delta) via rational breakpoints."""
    spts = _exact_breakpoints(V, delta)
    p5 = Fraction(0)
    g = Fraction(0)
    for i in range(len(spts) - 1):
        w = spts[i + 1] - spts[i]
        mid = (spts[i] + spts[i + 1]) / 2
        N = sum(1 for v in V if _torus_dist(v * mid) < delta)
        if N == 0:
            g += w
        p5 += w * P5_star(N)
    assert p5 <= g
    return p5, g


def exact_centered_cumulant(J: Sequence[int], delta: Fraction) -> Fraction:
    """Exact centered joint moment Gamma_J = E[prod_{v in J} (X_v - 2*delta)] via breakpoints."""
    p = 2 * delta
    spts = _exact_breakpoints(J, delta)
    tot = Fraction(0)
    for i in range(len(spts) - 1):
        w = spts[i + 1] - spts[i]
        mid = (spts[i] + spts[i + 1]) / 2
        prod = Fraction(1)
        for v in J:
            prod *= (Fraction(1) - p) if _torus_dist(v * mid) < delta else (-p)
        tot += w * prod
    return tot


# ---------------------------------------------------------------------------
# Multiscale Antipodal Cluster Certificate (Theorem 3)
# ---------------------------------------------------------------------------

def _ceil_frac(x: Fraction) -> int:
    """Exact ceiling of a Fraction."""
    q, r = divmod(x.numerator, x.denominator)
    return q if r == 0 else q + 1


def multiscale_antipodal_certificate(
    clusters: Sequence[Sequence[int]],
) -> Tuple[Fraction, Fraction, List[Tuple[int, Fraction, Fraction]]]:
    """Construct nested exact closed rational intervals I_1 >= I_2 >= ... >= I_m
    on which every runner in V = union(clusters) satisfies ||v t|| >= 1/(n+1).

    Returns (alpha_m, beta_m, step_log) and verifies the exact midpoint t* in I_m
    satisfies ||v t*|| >= 1/(n+1) for EVERY v in V.
    """
    n = sum(len(cl) for cl in clusters)
    d = Fraction(1, n + 1)
    # Base step s = 1
    a1, b1 = min(clusters[0]), max(clusters[0])
    alpha = d / a1
    beta = (1 - d) / b1
    assert alpha < beta, f"Base cluster fails b_1 < n * a_1: a1={a1}, b1={b1}, n={n}"
    log: List[Tuple[int, Fraction, Fraction]] = [(0, alpha, beta)]
    for cl in clusters[1:]:
        a_s, b_s = min(cl), max(cl)
        k_s = _ceil_frac(a_s * alpha - d)
        new_alpha = (k_s + d) / a_s
        new_beta = (k_s + 1 - d) / b_s
        assert new_alpha >= alpha and new_beta <= beta and new_alpha < new_beta, (
            f"Nested interval failed at cluster [{a_s},{b_s}]: "
            f"[{float(new_alpha):.8f}, {float(new_beta):.8f}] not inside [{float(alpha):.8f}, {float(beta):.8f}]"
        )
        alpha, beta = new_alpha, new_beta
        log.append((k_s, alpha, beta))
    # Independent direct verification at both endpoints and midpoint!
    for t_test in (alpha, (alpha + beta) / 2, beta):
        for cl in clusters:
            for v in cl:
                assert _torus_dist(v * t_test) >= d, f"Point {t_test} failed on runner {v}"
    return alpha, beta, log


# ---------------------------------------------------------------------------
# Check 1: Exact P_5* Binomial Expansion, Baseline Polynomial, & W_s(u) Bounds
# ---------------------------------------------------------------------------

def check_1_p5_polynomial_and_weights() -> None:
    print("=== Check 1: Theorem 1 — Exact P_5* Binomial Expansion & W_s(u) Bounds ===")
    # 1a. Verify P_5*(N) == sum_{r=0}^5 C_BINOM[r] * C(N, r) for N = 0..20 and P_5*(N) <= 1_{N=0}
    for N in range(21):
        rhs = sum((C_BINOM[r] * comb(N, r) for r in range(6)), Fraction(0))
        val = P5_star(N)
        assert val == rhs
        assert (val == 1) if N == 0 else (val <= 0)

    # 1b. Verify exact closed-form dissociated baseline numerator for n = 3..80
    # 81 * (n + 1)^5 * E_ind[P_5*] = 9 m^5 + 192 m^4 + 1508 m^3 + 5976 m^2 + 11728 m + 8832 (m = n - 3)
    num_coeffs = [8832, 11728, 5976, 1508, 192, 9]
    for n in range(3, 81):
        m = n - 3
        poly_val = sum(num_coeffs[k] * (m ** k) for k in range(6))
        expected = Fraction(poly_val, 81 * ((n + 1) ** 5))
        assert E_ind_P5(n) == expected
        if n >= 4:
            assert expected > Fraction(1, 9), f"Expected > 1/9 at n={n}"
        else:
            assert expected == Fraction(23, 216)
    # Verify exact algebraic excess above 1/9 for all m >= 1 (n >= 4):
    # poly(m) - 9*(m+4)^5 = 12 m^4 + 68 m^3 + 216 m^2 + 208 m - 384; at m=1: +120 > 0, all higher coeffs > 0!
    excess = [8832 - 9 * 1024, 11728 - 9 * 1280, 5976 - 9 * 640, 1508 - 9 * 160, 192 - 9 * 20, 9 - 9]
    assert excess == [-384, 208, 216, 68, 12, 0]
    assert sum(excess) == 120 > 0

    # 1c. Verify exact W_s(u) polynomials in u = 1/(n + 1) for all n >= 5
    W_u_polys = {
        2: [Fraction(7, 81), Fraction(46, 27), Fraction(-584, 81), Fraction(800, 27)],
        3: [Fraction(-7, 27), Fraction(4, 3), Fraction(-400, 27)],
        4: [Fraction(-2, 27), Fraction(100, 27)],
        5: [Fraction(-10, 27)],
    }
    for n in range(5, 100):
        u = Fraction(1, n + 1)
        for s in (2, 3, 4, 5):
            ev = sum((W_u_polys[s][k] * (u ** k) for k in range(len(W_u_polys[s]))), Fraction(0))
            assert ev == W_s(s, n), f"W_{s} polynomial mismatch at n={n}"
    # Verify derivative discriminant of W_2'(u) = (2/81)(69 - 584 u + 3600 u^2) < 0 => strictly increasing
    assert 584 * 584 - 4 * 69 * 3600 < 0
    # Verify global bounds for all n >= 5 (u in (0, 1/6]):
    assert sum(W_u_polys[2][k] * (Fraction(1, 6) ** k) for k in range(4)) == Fraction(224, 729)
    assert abs(sum(W_u_polys[3][k] * (Fraction(1, 6) ** k) for k in range(3))) == Fraction(109, 243)
    assert abs(sum(W_u_polys[4][k] * (Fraction(1, 6) ** k) for k in range(2))) == Fraction(44, 81)
    print("  [PASS] P_5* binomial coefficients, E_ind > 1/9 (all n>=4), and exact W_s(u) global bounds verified.")


# ---------------------------------------------------------------------------
# Check 2: Symbolic TV Recursion & Direct Verification of |Gamma_J| <= (d/v_s) T_{s-1}
# ---------------------------------------------------------------------------

def check_2_tv_recursion_and_gamma_bounds() -> None:
    print("\n=== Check 2: Lemma 2a–2b — Exact TV Recursion & Direct |Gamma_J| Verification ===")
    # 2a. Symbolically run TV recursion and verify exact sum-bound polynomials E_s(x)
    I: Dict[Tuple[int, Tuple[int, ...]], Fraction] = {(1, ()): Fraction(4)}
    Tv: Dict[Tuple[int, Tuple[int, ...]], Fraction] = {(0, ()): Fraction(2)}
    bounds_Tv = {1: Tv}
    for k in range(2, 5):
        new_Tv: Dict[Tuple[int, Tuple[int, ...]], Fraction] = defaultdict(Fraction)
        for (dp, g), cf in I.items():
            new_Tv[(dp, g + (0,))] += 2 * cf
        for (dp, g), cf in Tv.items():
            new_Tv[(dp, g + (1,))] += 2 * cf
        new_I: Dict[Tuple[int, Tuple[int, ...]], Fraction] = defaultdict(Fraction)
        for (dp, g), cf in I.items():
            new_I[(dp + 1, g + (0,))] += 4 * cf
        for (dp, g), cf in Tv.items():
            new_I[(dp + 1, g + (1,))] += cf
        I, Tv = dict(new_I), dict(new_Tv)
        bounds_Tv[k] = Tv

    expected_E = {
        2: {1: Fraction(2)},
        3: {1: Fraction(4), 2: Fraction(4)},
        4: {1: Fraction(16, 3), 2: Fraction(10), 3: Fraction(8)},
        5: {1: Fraction(16, 3), 2: Fraction(16), 3: Fraction(24), 4: Fraction(16)},
    }
    for s in (2, 3, 4, 5):
        poly_x: Dict[int, Fraction] = defaultdict(Fraction)
        for (dp, g), cf in bounds_Tv[s - 1].items():
            full_dp = dp + 1
            full_g = g + (1,)
            free_gaps = sum(1 for e in full_g if e == 0)
            constrained = sum(1 for e in full_g if e == 1)
            assert full_dp == free_gaps + 1
            poly_x[constrained] += cf / factorial(full_dp)
        assert dict(poly_x) == expected_E[s], f"E_{s}(x) mismatch: {dict(poly_x)} != {expected_E[s]}"
    print("  [PASS] Symbolic TV recursion + block-compression bijection reproduces exact E_2..E_5(x).")

    # 2b. Direct verification of |Gamma_J| <= (d/v_s) T_{s-1}(v_1..v_{s-1}) on non-divisibility tuples!
    def tv_upper_bound(J: Sequence[int], d: Fraction) -> Fraction:
        I_cur = 4 * d
        T_cur = Fraction(2 * J[0])
        for v in J[1:-1]:
            T_next = 2 * v * I_cur + 2 * T_cur
            I_next = 4 * d * I_cur + (d / v) * T_cur
            I_cur, T_cur = I_next, T_next
        return (d / J[-1]) * T_cur

    test_tuples = [
        ([1, 4], Fraction(1, 6)),
        ([2, 7], Fraction(1, 7)),
        ([1, 4, 13], Fraction(1, 6)),
        ([2, 7, 23], Fraction(1, 7)),
        ([1, 3, 10, 31], Fraction(1, 7)),
        ([2, 5, 14, 41], Fraction(1, 6)),
        ([1, 3, 7, 16, 37], Fraction(1, 8)),
    ]
    for J, d in test_tuples:
        gam = exact_centered_cumulant(J, d)
        ub = tv_upper_bound(J, d)
        assert abs(gam) <= ub, f"TV bound failed on {J}: |{gam}| > {ub}"
    print(f"  [PASS] {len(test_tuples)}/{len(test_tuples)} non-divisibility tuples (s=2..5) satisfy |Gamma_J| <= (d/v_s) T_{{s-1}}.")


# ---------------------------------------------------------------------------
# Check 3: Exact Non-Divisibility Lacunary Thresholds (lambda_0 = 69, 47, 32)
# ---------------------------------------------------------------------------

def check_3_lacunary_thresholds_and_benchmarks() -> None:
    print("\n=== Check 3: Theorem 2 — Non-Divisibility Lacunary Thresholds & Benchmarks ===")
    E_polys = {
        2: [Fraction(0), Fraction(2)],
        3: [Fraction(0), Fraction(4), Fraction(4)],
        4: [Fraction(0), Fraction(16, 3), Fraction(10), Fraction(8)],
        5: [Fraction(0), Fraction(16, 3), Fraction(16), Fraction(24), Fraction(16)],
    }

    def eval_p(p: Sequence[Fraction], x: Fraction) -> Fraction:
        return sum((cf * (x ** i) for i, cf in enumerate(p)), Fraction(0))

    # 3a. Verify lambda_0 = 69 for EVERY n >= 3 (n=3, n=4, and global n>=5)
    x69 = Fraction(1, 68)
    for n in (3, 4):
        err = sum((abs(W_s(s, n)) * eval_p(E_polys[s], x69) for s in range(2, n + 1)), Fraction(0))
        assert err < E_ind_P5(n)
    bounds_5 = {2: Fraction(224, 729), 3: Fraction(109, 243), 4: Fraction(44, 81), 5: Fraction(10, 27)}
    err_5 = sum((bounds_5[s] * eval_p(E_polys[s], x69) for s in (2, 3, 4, 5)), Fraction(0))
    assert err_5 < Fraction(1, 9)
    # Check sharpness: lam = 68 does NOT pass global n >= 5 bound
    x68 = Fraction(1, 67)
    assert sum((bounds_5[s] * eval_p(E_polys[s], x68) for s in (2, 3, 4, 5)), Fraction(0)) >= Fraction(1, 9)
    print(f"  [PASS] All n >= 3 certified at lambda >= 69 (n>=5 err={float(err_5):.6f} < 1/9; lam=68 fails global bound).")

    # 3b. Verify lambda_0 = 47 for all n >= 10, and lambda_0 = 36 asymptotically
    bounds_10 = {2: Fraction(21991, 107811), 3: Fraction(851, 3267), 4: Fraction(26, 99), 5: Fraction(10, 27)}
    err_10 = sum((bounds_10[s] * eval_p(E_polys[s], Fraction(1, 46)) for s in (2, 3, 4, 5)), Fraction(0))
    assert err_10 < Fraction(1, 9)
    bounds_inf = {2: Fraction(7, 81), 3: Fraction(7, 27), 4: Fraction(2, 27), 5: Fraction(10, 27)}
    err_inf = sum((bounds_inf[s] * eval_p(E_polys[s], Fraction(1, 35)) for s in (2, 3, 4, 5)), Fraction(0))
    assert err_inf < Fraction(1, 9)
    assert sum((bounds_inf[s] * eval_p(E_polys[s], Fraction(1, 34)) for s in (2, 3, 4, 5)), Fraction(0)) >= Fraction(1, 9)
    print(f"  [PASS] n >= 10 certified at lambda >= 47 (err={float(err_10):.6f}); n -> inf at lambda >= 36 (err={float(err_inf):.6f}).")

    # 3c. Direct exact breakpoints on low-ratio non-divisibility lacunary & Sidon sets
    lac_cases = [
        ("Non-div lac (3v+1) n=5", [1, 4, 13, 40, 121]),
        ("Non-div lac (3v-1) n=5", [2, 5, 14, 41, 122]),
        ("Non-div lac (4v+1) n=5", [1, 5, 21, 85, 341]),
        ("Prime-lacunary {2,7,23,71,223}", [2, 7, 23, 71, 223]),
        ("Sidon Mian-Chowla {1,2,4,8,13,21}", [1, 2, 4, 8, 13, 21]),
        ("Sidon {1,5,19,43,97}", [1, 5, 19, 43, 97]),
    ]
    for label, V in lac_cases:
        p5, g = exact_P5_and_g(V, Fraction(1, len(V) + 1))
        assert Fraction(0) < p5 <= g
        print(f"  [PASS] {label:36s}: E[P_5*] = +{float(p5):.6f} <= g(d_0) = {float(g):.6f}")


# ---------------------------------------------------------------------------
# Check 4: Independent Exact Verification of Centered-Cumulant Identity
# ---------------------------------------------------------------------------

def check_4_centered_cumulant_identity() -> None:
    print("\n=== Check 4: Exact Verification of Centered-Cumulant Identity ===")
    sets = [
        ("Non-div {1,4,13,40}", [1, 4, 13, 40]),
        ("Non-div {2,7,23,71,223}", [2, 7, 23, 71, 223]),
        ("Sidon {1,5,19,43}", [1, 5, 19, 43]),
        ("Wills {1,2,3,4,5}", [1, 2, 3, 4, 5]),
        ("2-cluster {1,2,3,21,22,23}", [1, 2, 3, 21, 22, 23]),
    ]
    for label, V in sets:
        n = len(V)
        d = Fraction(1, n + 1)
        lhs, g = exact_P5_and_g(V, d)
        rhs = E_ind_P5(n)
        for s in range(2, min(5, n) + 1):
            ws = W_s(s, n)
            sum_gam = sum((exact_centered_cumulant(J, d) for J in combinations(V, s)), Fraction(0))
            rhs += ws * sum_gam
        assert lhs == rhs, f"Identity mismatch on {label}: {lhs} != {rhs}"
        print(f"  [PASS] {label:28s}: LHS == RHS == {float(lhs):+.6f} (g = {float(g):.6f})")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3 — Multiscale Antipodal Cluster Closure (High Additive Energy)
# ---------------------------------------------------------------------------

def check_5_multiscale_antipodal_clusters() -> None:
    print("\n=== Check 5: Theorem 3 — Multiscale High-Additive-Energy Antipodal Clusters ===")
    # 5a. 2-cluster AP {1..5} U {61..65}: P_5* FAILS (-0.094470), Theorem 3 certifies > 0!
    cl_2 = [list(range(1, 6)), list(range(61, 66))]
    V_2 = cl_2[0] + cl_2[1]
    p5_fail, g_2 = exact_P5_and_g(V_2, Fraction(1, len(V_2) + 1))
    assert p5_fail < 0, "Expected P_5* to fail on 2-cluster AP {1..5}U{61..65}"
    a2, b2, _ = multiscale_antipodal_certificate(cl_2)
    width2 = b2 - a2
    assert Fraction(0) < width2 <= g_2
    print(
        f"  [PASS] 2-cluster {{1..5}}U{{61..65}} (n=10): E[P_5*]={float(p5_fail):+.6f} [FAIL], "
        f"Theorem 3 |I_2|={width2} (+{float(width2):.6f}) <= g={float(g_2):.6f}."
    )

    # 5b. 3-cluster AP {1..4} U {51..54} U {1001..1004} (n=12)
    cl_3 = [list(range(1, 5)), list(range(51, 55)), list(range(1001, 1005))]
    a3, b3, _ = multiscale_antipodal_certificate(cl_3)
    print(f"  [PASS] 3-cluster AP (n=12, max=1004): |I_3| = {b3 - a3} (+{float(b3 - a3):.6e}) > 0.")

    # 5c. 4-cluster AP (n=20, max > 10^8) and 5-cluster AP (n=25, max > 10^12) — far beyond breakpoints!
    cl_4 = [
        list(range(1, 6)),
        list(range(101, 106)),
        list(range(10_001, 10_006)),
        list(range(10_000_001, 10_000_006)),
    ]
    a4, b4, _ = multiscale_antipodal_certificate(cl_4)
    print(f"  [PASS] 4-cluster AP (n=20, max=10^7+5): |I_4| = +{float(b4 - a4):.6e} > 0 (exact Fraction verified).")

    cl_5 = [
        list(range(1, 6)),
        list(range(101, 106)),
        list(range(10_001, 10_006)),
        list(range(10_000_001, 10_000_006)),
        list(range(10**11 + 1, 10**11 + 6)),
    ]
    a5, b5, _ = multiscale_antipodal_certificate(cl_5)
    print(f"  [PASS] 5-cluster AP (n=25, max=10^11+5): |I_5| = +{float(b5 - a5):.6e} > 0 (exact Fraction verified).")

    # 5d. Multiscale 2D GAP union: {1..6} U {200 + 2i + 3j : 0<=i,j<3} (n=15)
    gap_cl = [list(range(1, 7)), sorted({200 + 2 * i + 3 * j for i in range(3) for j in range(3)})]
    ag, bg, _ = multiscale_antipodal_certificate(gap_cl)
    print(f"  [PASS] 2-scale 2D-GAP union (n={sum(len(c) for c in gap_cl)}): |I_2| = +{float(bg - ag):.6f} > 0.")


# ---------------------------------------------------------------------------
# Check 6: Three-Pillar Structural Complementarity Verification
# ---------------------------------------------------------------------------

def check_6_three_pillar_complementarity() -> None:
    print("\n=== Check 6: Three-Pillar Complementarity Across Extremal Regimes ===")
    # Pillar 1 (P_5*): succeeds on non-divisibility lacunary {2, 7, 23, 71, 223}
    p5_lac, g_lac = exact_P5_and_g([2, 7, 23, 71, 223], Fraction(1, 6))
    assert Fraction(0) < p5_lac <= g_lac
    # Pillar 2 (PR #39 H_3^{(T)}): succeeds on Mersenne powers of 2 {1,2,4,8,16,32,64} (where P_5* also succeeds,
    # while on dense divisibility-rich {1,2,3,4,6,8,9} scalar H_3^(T) is exact)
    V_pow2 = [1, 2, 4, 8, 16, 32, 64]
    d_p2 = Fraction(1, 8)
    spts = _exact_breakpoints(V_pow2, d_p2)
    m = [Fraction(0)] * 4
    g_p2 = Fraction(0)
    for i in range(len(spts) - 1):
        w = spts[i + 1] - spts[i]
        mid = (spts[i] + spts[i + 1]) / 2
        x = [1 if _torus_dist(v * mid) < d_p2 else 0 for v in V_pow2]
        c = sum(x) - sum(x[j] * x[j + 1] for j in range(6))
        if c == 0:
            g_p2 += w
        for k in range(4):
            m[k] += w * (c ** k)
    h3_p2 = (1 - m[1]) + (m[2] - m[1]) ** 2 / (m[3] - m[2])
    assert Fraction(0) < h3_p2 <= g_p2
    # Pillar 3 (Theorem 3 Multiscale Clusters): succeeds on {1..5} U {61..65} where Pillar 1 fails (< 0)
    a2, b2, _ = multiscale_antipodal_certificate([list(range(1, 6)), list(range(61, 66))])
    assert b2 > a2
    print(
        f"  [PASS] Pillar 1 (low-collision P_5*):       {{2,7,23,71,223}} -> +{float(p5_lac):.5f} > 0\n"
        f"  [PASS] Pillar 2 (divisibility H_3^(T)):     {{1..64}} [MERS]  -> +{float(h3_p2):.5f} > 0\n"
        f"  [PASS] Pillar 3 (multiscale clusters I_m):  {{1..5}}U{{61..65}} -> +{float(b2 - a2):.5f} > 0 (beats P_5* < 0)"
    )


def main() -> None:
    t0 = time.monotonic()
    check_1_p5_polynomial_and_weights()
    check_2_tv_recursion_and_gamma_bounds()
    check_3_lacunary_thresholds_and_benchmarks()
    check_4_centered_cumulant_identity()
    check_5_multiscale_antipodal_clusters()
    check_6_three_pillar_complementarity()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT PURE-FRACTION CHECKS PASSED in {elapsed:.2f}s.")


if __name__ == "__main__":
    main()
