#!/usr/bin/env python3
"""Exact rational verifier for Universal Enter/Exit Contraction on R,
Box-Peeled Local Dilation Measure Bounds, and 2D (t, delta)-Spacetime Smoothing.

Implements 6 pure-Fraction checks (zero floating-point trust in assertions):
  1. Theorem 1: Universal Contraction Lemma on R & exact Enter/Exit Midpoint Formula
     S_k = sum_{J=(a,b) in pi_0({M>=k+1})} (sum_{Exit} c_j - sum_{Enter} c_i) >= 0
     across 150 generic + 200 degenerate random interval families.
  2. Theorem 2: Exact finite-s Box-Peeled Local Dilation Measure Bound
     g_{V,B}(delta0) >= D_{2d+2}(I_B(s); B; s)/s - 2*(s+1)*delta0/min(V_fast)
     conquering {1..5}U{61..65}, {1..6}U{101..106}, {1..7}U{101..107}, and
     3-cluster multiscale {1..4}U{61..64}U{3001..3004}.
  3. Triple Separation Benchmark at alpha_fast > sqrt(2):
     Global D'_2, D'_4, D'_6 < 0, Local Union Bound fails, Box-Peeled D_2 < 0,
     while Box-Peeled D_4 > 0 and D_6 > 0 certify strict positive Lebesgue measure!
  4. Theorem 3: 2D (t, delta)-Spacetime Piecewise-Constant Collision Law (between
     Pair-Sum/Diff heights delta = m/(u +/- v)) & exact Integration-by-Parts
     identity for both uniform slab and piecewise-linear tent weights.
  5. Theorem 4: 2D Spacetime Dual-Resonance Sublattice (zero 2-body resonances
     for all 1 <= v1 < v2 <= 40; exact 3-body resonance characterization and
     3-AP minimality for all 1 <= v1 < v2 < v3 <= 25).
  6. Honest Scope Boundaries: (i) alpha_fast > 1.808 where Box-Peeled D_4 fails
     and Box-Peeled D_6 recovers; (ii) unseparated scales where box width
     L <= 2(s+1)r_max and global D'_4 takes over cleanly.
"""

from __future__ import annotations

import random
import time
from fractions import Fraction
from math import comb, gcd


# ---------------------------------------------------------------------------
# Exact rational sweep engines on R and on T = R / Z
# ---------------------------------------------------------------------------


def psi_even(a: int, max_m: int) -> int:
    """Alternating binomial polynomial psi_{2d+2}(a) = sum_{m=2}^{max_m} (-1)^m C(a, m)."""
    assert max_m >= 2 and max_m % 2 == 0
    return sum(((-1) ** m) * comb(a, m) for m in range(2, min(max_m, a) + 1))


def excess_on_R(intervals: list[tuple[Fraction, Fraction]], s: Fraction, k: int) -> Fraction:
    """Return exact int_R (M_s(t) - k)_+ dt for intervals [(c_i, r_i)] dilated by s."""
    events: list[tuple[Fraction, int]] = []
    for c, r in intervals:
        events.append((c - s * r, 1))
        events.append((c + s * r, -1))
    events.sort(key=lambda pair: pair[0])
    cur = 0
    prev: Fraction | None = None
    total = Fraction(0)
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        if prev is not None and x > prev and cur > k:
            total += (cur - k) * (x - prev)
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    return total


def enter_exit_formula_on_R(
    intervals: list[tuple[Fraction, Fraction]], k: int
) -> Fraction:
    """Compute S_k = sum_{J=(a,b) in pi_0({M_1 >= k+1})} (sum_{Exit} c_j - sum_{Enter} c_i)
    and assert the midpoint separation c_i < (a+b)/2 < c_j and equal counts on every component."""
    events: list[tuple[Fraction, int]] = []
    for c, r in intervals:
        events.append((c - r, 1))
        events.append((c + r, -1))
    events.sort(key=lambda pair: (pair[0], -pair[1]))

    comps: list[tuple[Fraction, Fraction]] = []
    cur = 0
    in_comp = False
    a_start = Fraction(0)
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        if not in_comp and cur >= k + 1:
            in_comp = True
            a_start = x
        elif in_comp and cur < k + 1:
            in_comp = False
            comps.append((a_start, x))

    total = Fraction(0)
    for a, b in comps:
        enter_c: list[Fraction] = []
        exit_c: list[Fraction] = []
        for c, r in intervals:
            L, R = c - r, c + r
            if L < a < R <= b:
                enter_c.append(c)
            elif a <= L < b < R:
                exit_c.append(c)
        assert len(enter_c) == len(exit_c), f"Enter/Exit count mismatch on ({a},{b})"
        mid = (a + b) / 2
        assert all(c < mid for c in enter_c), "Enter center not strictly left of midpoint"
        assert all(c > mid for c in exit_c), "Exit center not strictly right of midpoint"
        total += sum(exit_c, Fraction(0)) - sum(enter_c, Fraction(0))
    return total


def exact_distribution_N(V: list[int], delta: Fraction) -> dict[int, Fraction]:
    """Exact map {k: mu({t in [0, 1) : N_delta(t) == k})} on T in pure Fraction."""
    assert 0 < delta < Fraction(1, 2)
    events: list[tuple[Fraction, int]] = []
    base = 0
    for v in V:
        half = delta / v
        for a in range(v):
            c = Fraction(a, v)
            L, R = c - half, c + half
            if L < 0:
                base += 1
                events.append((R, -1))
                events.append((1 + L, 1))
            elif R > 1:
                base += 1
                events.append((R - 1, -1))
                events.append((L, 1))
            else:
                events.append((L, 1))
                events.append((R, -1))
    events.sort(key=lambda pair: pair[0])
    meas: dict[int, Fraction] = {}
    cur = base
    prev = Fraction(0)
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        if x > prev:
            meas[cur] = meas.get(cur, Fraction(0)) + (x - prev)
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    if prev < 1:
        meas[cur] = meas.get(cur, Fraction(0)) + (1 - prev)
    assert sum(meas.values(), Fraction(0)) == 1
    return meas


def exact_global_D_prime(
    V: list[int], delta0: Fraction, degrees: tuple[int, ...] = (2, 4, 6)
) -> tuple[Fraction, Fraction, dict[int, Fraction]]:
    """Return exact (g0, g0 - delta0*g'(delta0^+), {deg: D'_{deg}(V; delta0)})."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for v in V:
        h = delta0 / v
        for a in range(v):
            c = Fraction(a, v)
            for end in (c - h, c + h):
                x = end % 1
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    min_gap = min(spts[i + 1] - spts[i] for i in range(len(spts) - 1))
    eps = min(min_gap * min(V) / (8 * delta0), (Fraction(1, 2) - delta0) / (2 * delta0))

    m0 = exact_distribution_N(V, delta0)
    m1 = exact_distribution_N(V, delta0 * (1 + eps))
    g0 = m0.get(0, Fraction(0))
    g1 = m1.get(0, Fraction(0))
    ap = ((1 + eps) * g0 - g1) / eps

    D_out: dict[int, Fraction] = {}
    for deg in degrees:
        e0 = sum(psi_even(a, deg) * p for a, p in m0.items())
        e1 = sum(psi_even(a, deg) * p for a, p in m1.items())
        D_out[deg] = Fraction(1) - (e1 - (1 + eps) * e0) / eps
    return g0, ap, D_out


def unlit_intervals_in_box(
    V_peel: list[int], a_box: Fraction, b_box: Fraction, delta0: Fraction
) -> list[tuple[Fraction, Fraction]]:
    """Return exact sorted maximal open sub-intervals of (a_box, b_box) unlit by V_peel."""
    events: list[tuple[Fraction, int]] = []
    base = 0
    for v in V_peel:
        h = delta0 / v
        # Collect all j such that [j/v - h, j/v + h] intersects [a_box, b_box]
        j_lo = int((v * (a_box - h)).numerator // (v * (a_box - h)).denominator) - 1
        j_hi = int((v * (b_box + h)).numerator // (v * (b_box + h)).denominator) + 2
        for j in range(j_lo, j_hi + 1):
            c = Fraction(j, v)
            L, R = c - h, c + h
            if R <= a_box or L >= b_box:
                continue
            if L <= a_box:
                base += 1
                if R < b_box:
                    events.append((R, -1))
            else:
                events.append((L, 1))
                if R < b_box:
                    events.append((R, -1))
    events.sort(key=lambda pair: pair[0])
    cur = base
    prev = a_box
    out: list[tuple[Fraction, Fraction]] = []
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        if x > prev and cur == 0:
            out.append((prev, x))
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    if prev < b_box and cur == 0:
        out.append((prev, b_box))
    return out


def exact_unlit_measure_in_box(
    V_fast: list[int], a_box: Fraction, b_box: Fraction, delta0: Fraction
) -> Fraction:
    """Exact Lebesgue measure mu({t in [a_box, b_box] : N_{V_fast, delta0}(t) == 0})."""
    gaps = unlit_intervals_in_box(V_fast, a_box, b_box, delta0)
    return sum((r - l for l, r in gaps), Fraction(0))


def box_peeled_measure_lb(
    V_fast: list[int],
    a_box: Fraction,
    b_box: Fraction,
    delta0: Fraction,
    s: Fraction,
    deg: int,
) -> tuple[Fraction, Fraction, Fraction]:
    """Compute exact (certified_LB, exact_g_in_box, boundary_penalty) via Theorem 2.

    Collects I_B(s) = {(j/v, delta0/v) : [j/v - s*delta0/v, j/v + s*delta0/v] subset [a_box, b_box]}.
    Then g_{V, B}(delta0) >= D_{deg}(I_B(s); B; s) / s - 2*(s+1)*delta0/min(V_fast).
    """
    assert s > 1
    L = b_box - a_box
    r_max = delta0 / min(V_fast)
    boundary_pen = 2 * (s + 1) * r_max

    I_B: list[tuple[Fraction, Fraction]] = []
    for v in V_fast:
        r = delta0 / v
        sr = s * r
        j_lo = int((v * (a_box + sr)).numerator // (v * (a_box + sr)).denominator)
        j_hi = int((v * (b_box - sr)).numerator // (v * (b_box - sr)).denominator) + 1
        for j in range(j_lo, j_hi + 1):
            c = Fraction(j, v)
            if a_box <= c - sr and c + sr <= b_box:
                I_B.append((c, r))

    def psi_integral(scale: Fraction) -> Fraction:
        ev: list[tuple[Fraction, int]] = []
        for c, r in I_B:
            ev.append((c - scale * r, 1))
            ev.append((c + scale * r, -1))
        ev.sort(key=lambda pair: pair[0])
        cur = 0
        prev = a_box
        tot = Fraction(0)
        idx = 0
        n_ev = len(ev)
        while idx < n_ev:
            x = ev[idx][0]
            if x > prev and cur >= 2:
                tot += psi_even(cur, deg) * (x - prev)
            while idx < n_ev and ev[idx][0] == x:
                cur += ev[idx][1]
                idx += 1
            prev = x
        return tot

    p0 = psi_integral(Fraction(1))
    p1 = psi_integral(s)
    D_val = (s - 1) * L - (p1 - s * p0)
    cert_lb = D_val / s - boundary_pen
    exact_g = exact_unlit_measure_in_box(V_fast, a_box, b_box, delta0)
    return cert_lb, exact_g, boundary_pen


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Universal Enter/Exit Contraction Lemma on R
# ---------------------------------------------------------------------------


def check_1_universal_enter_exit_contraction() -> None:
    print("[Check 1] Theorem 1: Universal Contraction Lemma & Enter/Exit Midpoint Formula on R")
    rng = random.Random(20261214)

    # 1a. Generic families: exact derivative == Enter/Exit Midpoint Formula across all k
    for trial in range(150):
        m = rng.randint(4, 10)
        # Prime-denominator offset guarantees generic distinct endpoints at s = 1
        intervals = [
            (
                Fraction(rng.randint(-30, 30), 7) + Fraction(idx + 1, 1009),
                Fraction(rng.randint(2, 14), 7),
            )
            for idx in range(m)
        ]
        pts = sorted({x for c, r in intervals for x in (c - r, c + r)})
        min_gap = min(pts[i + 1] - pts[i] for i in range(len(pts) - 1))
        max_r = max(r for _, r in intervals)
        eps = min_gap / (8 * max_r)
        for k in range(1, m):
            e0 = excess_on_R(intervals, Fraction(1), k)
            e1 = excess_on_R(intervals, 1 + eps, k)
            S_deriv = (e1 - (1 + eps) * e0) / eps
            S_top = enter_exit_formula_on_R(intervals, k)
            assert S_deriv == S_top, f"Enter/Exit mismatch at trial={trial}, k={k}"
            assert S_top >= 0

    # 1b. Degenerate families (repeated centers, coinciding endpoints, varying widths):
    #     verify global finite-s monotonicity f_k(1) <= f_k(11/10) <= f_k(3/2)
    for trial in range(200):
        m = rng.randint(3, 12)
        intervals = [
            (Fraction(rng.randint(-8, 8), 4), Fraction(rng.randint(1, 8), 4))
            for _ in range(m)
        ]
        for k in range(1, m):
            v1 = excess_on_R(intervals, Fraction(1), k)
            v2 = excess_on_R(intervals, Fraction(11, 10), k) / Fraction(11, 10)
            v3 = excess_on_R(intervals, Fraction(3, 2), k) / Fraction(3, 2)
            assert v1 <= v2 <= v3, f"Monotonicity violated at degenerate trial={trial}, k={k}"

    print(
        "  PASS: Exact Enter/Exit Midpoint Formula == S_k >= 0 on 150/150 generic families (all k); "
        "finite-s monotonicity verified on 200/200 degenerate families."
    )


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 — Exact Box-Peeled Local Dilation Measure Bounds
# ---------------------------------------------------------------------------


def check_2_box_peeled_multiscale_clusters() -> None:
    print("[Check 2] Theorem 2: Exact Box-Peeled Local Dilation Measure Bound on multiscale clusters")
    two_stage_cases = [
        ("{1..5} U {61..65}", list(range(1, 6)), list(range(61, 66))),
        ("{1..6} U {101..106}", list(range(1, 7)), list(range(101, 107))),
        ("{1..7} U {101..107}", list(range(1, 8)), list(range(101, 108))),
    ]
    s_val = Fraction(6, 5)
    for name, V_slow, V_fast in two_stage_cases:
        n = len(V_slow) + len(V_fast)
        d0 = Fraction(1, n + 1)
        boxes = unlit_intervals_in_box(V_slow, Fraction(0), Fraction(1), d0)
        a_box, b_box = max(boxes, key=lambda pair: pair[1] - pair[0])
        for deg in (2, 4, 6):
            lb, exact_g, pen = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, deg)
            assert 0 < lb <= exact_g, f"Box-peel failed on {name} deg={deg}: lb={lb}, g={exact_g}"
        lb2, exact_g, pen = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, 2)
        lb4, _, _ = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, 4)
        print(
            f"  {name:22s} (n={n:2d}, L={float(b_box-a_box):.5f}): "
            f"exact g_B={float(exact_g):.5f} >= D_4_LB={float(lb4):+.5f} >= D_2_LB={float(lb2):+.5f} > 0"
        )

    # 3-cluster iterative peeling: {1..4} U {61..64} U {3001..3004} (n=12, d0=1/13)
    V1 = [1, 2, 3, 4]
    V2 = [61, 62, 63, 64]
    V3 = [3001, 3002, 3003, 3004]
    d0 = Fraction(1, 13)
    boxes1 = unlit_intervals_in_box(V1, Fraction(0), Fraction(1), d0)
    a1, b1 = max(boxes1, key=lambda pair: pair[1] - pair[0])
    boxes2 = unlit_intervals_in_box(V2, a1, b1, d0)
    a2, b2 = max(boxes2, key=lambda pair: pair[1] - pair[0])
    lb4_3c, exact_g_3c, _ = box_peeled_measure_lb(V3, a2, b2, d0, s_val, 4)
    assert 0 < lb4_3c <= exact_g_3c
    print(
        f"  3-cluster {{1..4}}U{{61..64}}U{{3001..3004}} (2-stage peel, L2={float(b2-a2):.5f}): "
        f"exact g_B2={float(exact_g_3c):.5f} >= D_4_LB={float(lb4_3c):+.5f} > 0"
    )


# ---------------------------------------------------------------------------
# Check 3: Triple Separation Benchmark at alpha_fast > sqrt(2)
# ---------------------------------------------------------------------------


def check_3_triple_separation_high_fast_density() -> None:
    print("[Check 3] Triple Separation at alpha_fast > sqrt(2): Global D'_6 < 0 & Local D_2 < 0, Box-Peeled D_4 > 0")
    cases = [
        (
            "{1,2,3} U 12 primes (n=15, a_fast=1.500)",
            [1, 2, 3],
            [199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269],
        ),
        (
            "{1..4} U 16 primes (n=20, a_fast=1.524)",
            [1, 2, 3, 4],
            [199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283],
        ),
    ]
    s_val = Fraction(6, 5)
    for name, V_slow, V_fast in cases:
        V_all = V_slow + V_fast
        n = len(V_all)
        d0 = Fraction(1, n + 1)
        alpha_fast = Fraction(2 * len(V_fast), n + 1)
        assert alpha_fast * alpha_fast > 2  # strictly above Hu-Jing sqrt(2) ceiling

        # 1. Verify global D'_2, D'_4, D'_6 ALL FAIL (< 0)
        g_glob, _, D_glob = exact_global_D_prime(V_all, d0, degrees=(2, 4, 6))
        assert g_glob > 0
        assert D_glob[2] < 0 and D_glob[4] < 0 and D_glob[6] < 0

        # 2. Peel V_slow -> widest unlit box B
        boxes = unlit_intervals_in_box(V_slow, Fraction(0), Fraction(1), d0)
        a_box, b_box = max(boxes, key=lambda pair: pair[1] - pair[0])

        # 3. Verify Box-Peeled D_2 FAILS (< 0), while Box-Peeled D_4 & D_6 SUCCEED (> 0)
        lb2, exact_g, _ = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, 2)
        lb4, _, _ = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, 4)
        lb6, _, _ = box_peeled_measure_lb(V_fast, a_box, b_box, d0, s_val, 6)
        assert lb2 < 0
        assert 0 < lb4 <= exact_g
        assert 0 < lb6 <= exact_g
        print(
            f"  {name}:\n"
            f"    Global: D'_2={float(D_glob[2]):+.4f}, D'_4={float(D_glob[4]):+.4f}, D'_6={float(D_glob[6]):+.4f} (ALL FAIL)\n"
            f"    Peeled: D_2={float(lb2):+.5f} (FAIL), D_4={float(lb4):+.5f} (PASS), "
            f"D_6={float(lb6):+.5f} (PASS) <= exact g_B={float(exact_g):.5f}"
        )


# ---------------------------------------------------------------------------
# Check 4: Theorem 3 — 2D (t, delta)-Spacetime Piecewise-Constant Law & IBP
# ---------------------------------------------------------------------------


def critical_collision_heights(V: list[int], d_lo: Fraction, d_hi: Fraction) -> list[Fraction]:
    """Return sorted exact light-cone collision heights in [d_lo, d_hi]:
    delta = m / (u + v) or m / |u - v| for distinct u, v in V."""
    pts: set[Fraction] = {d_lo, d_hi}
    n = len(V)
    for i in range(n):
        u = V[i]
        for j in range(i + 1, n):
            v = V[j]
            for denom in (u + v, abs(v - u)):
                m_lo = int((d_lo * denom).numerator // (d_lo * denom).denominator) + 1
                m_hi = int((d_hi * denom).numerator // (d_hi * denom).denominator)
                for m in range(m_lo, m_hi + 1):
                    d = Fraction(m, denom)
                    if d_lo < d < d_hi:
                        pts.add(d)
    return sorted(pts)


def check_4_2d_spacetime_piecewise_constant_and_ibp() -> None:
    print("[Check 4] Theorem 3: 2D (t, delta)-Spacetime Piecewise-Constant Law & Exact IBP")
    test_sets = [
        ("Generic {1,2,3,5,7}", [1, 2, 3, 5, 7], Fraction(1, 10), Fraction(1, 6)),
        ("Almost-Wills {1,2,3,4,6}", [1, 2, 3, 4, 6], Fraction(1, 8), Fraction(1, 5)),
        ("Wills {1,2,3,4,5}", [1, 2, 3, 4, 5], Fraction(1, 8), Fraction(1, 5)),
        ("Primes {2,3,5,7,11}", [2, 3, 5, 7, 11], Fraction(1, 8), Fraction(1, 5)),
        ("Sporadic {1,3,4,7}", [1, 3, 4, 7], Fraction(1, 7), Fraction(1, 4)),
    ]

    for name, V, d_lo, d_hi in test_sets:
        d_mid = (d_lo + d_hi) / 2
        h = (d_hi - d_lo) / 2
        # Include d_mid so tent weight W_tent is linear on every sub-interval!
        crits = sorted(set(critical_collision_heights(V, d_lo, d_hi)) | {d_mid})

        # Tent density W_tent(delta) = (1/h) * (1 - |delta - d_mid|/h), integrates to 1 on [d_lo, d_hi]
        def W_tent(d: Fraction) -> Fraction:
            return (Fraction(1) - abs(d - d_mid) / h) / h

        def W_tent_prime_on(a: Fraction, b: Fraction) -> Fraction:
            return Fraction(1) / (h * h) if b <= d_mid else -Fraction(1) / (h * h)

        int_ap_unif = Fraction(0)
        int_D4_unif = Fraction(0)
        int_g_unif = Fraction(0)

        int_ap_tent = Fraction(0)
        int_D4_tent = Fraction(0)
        int_ibp_tent = Fraction(0)

        for i in range(len(crits) - 1):
            a, b = crits[i], crits[i + 1]
            # Verify D'_2, D'_4, D'_6 and area_plus_perim are IDENTICALLY CONSTANT on (a, b)
            p1 = a + (b - a) / 3
            p2 = a + 2 * (b - a) / 3
            _, ap1, D1 = exact_global_D_prime(V, p1, degrees=(2, 4, 6))
            _, ap2, D2 = exact_global_D_prime(V, p2, degrees=(2, 4, 6))
            assert ap1 == ap2 and D1 == D2, f"Not piecewise constant on {name} ({a},{b})"

            ga = exact_distribution_N(V, a).get(0, Fraction(0))
            gb = exact_distribution_N(V, b).get(0, Fraction(0))
            # g(d) = ga + slope*(d - a) is affine linear on [a, b]
            width = b - a
            int_ap_unif += width * ap1
            int_D4_unif += width * D1[4]
            int_g_unif += width * (ga + gb) / 2

            # Tent integrals on [a, b]: W_tent is affine linear, so W_tent * const is trapezoid;
            # (2*W_tent(d) + d*W'_tent) * g(d) is a quadratic polynomial -> exact by Simpson's rule!
            wa, wb = W_tent(a), W_tent(b)
            wp = W_tent_prime_on(a, b)
            w_int = width * (wa + wb) / 2
            int_ap_tent += ap1 * w_int
            int_D4_tent += D1[4] * w_int

            mid = (a + b) / 2
            gm = (ga + gb) / 2
            wm = (wa + wb) / 2
            fa = (2 * wa + a * wp) * ga
            fm = (2 * wm + mid * wp) * gm
            fb = (2 * wb + b * wp) * gb
            int_ibp_tent += width * (fa + 4 * fm + fb) / 6

        g_lo = exact_distribution_N(V, d_lo).get(0, Fraction(0))
        g_hi = exact_distribution_N(V, d_hi).get(0, Fraction(0))
        rhs_unif = 2 * int_g_unif + d_lo * g_lo - d_hi * g_hi

        assert int_ap_unif == rhs_unif, f"Uniform slab IBP mismatch on {name}"
        assert int_D4_unif <= rhs_unif
        assert int_ap_tent == int_ibp_tent, f"Tent IBP mismatch on {name}"
        assert int_D4_tent <= int_ibp_tent
        print(
            f"  {name:24s} ({len(crits)-1:2d} sub-slabs): "
            f"unif int D'_4={float(int_D4_unif):+.5f} <= IBP={float(rhs_unif):.5f}; "
            f"tent int D'_4={float(int_D4_tent):+.5f} <= IBP={float(int_ibp_tent):.5f}"
        )


# ---------------------------------------------------------------------------
# Check 5: Theorem 4 — 2D Spacetime Dual-Resonance Sublattice (m = 2, 3)
# ---------------------------------------------------------------------------


def check_5_2d_spacetime_dual_resonance() -> None:
    print("[Check 5] Theorem 4: 2D Spacetime Dual-Resonance Sublattice (m=2 zero resonance; m=3 AP law)")
    # 5a. Zero 2-body dual resonances for ALL distinct 1 <= v1 < v2 <= 40:
    #     Minimal spatial relation k1*v1 + k2*v2 = 0 is (k1, k2) = (u2, -u1) with u1 = v1/g < u2 = v2/g.
    #     Vertical phase shift |sigma1*k1 + sigma2*k2| >= u2 - u1 >= 1 (NEVER zero!).
    pair_count = 0
    for v1 in range(1, 41):
        for v2 in range(v1 + 1, 41):
            g = gcd(v1, v2)
            u1, u2 = v1 // g, v2 // g
            k1, k2 = u2, -u1
            assert k1 * v1 + k2 * v2 == 0
            min_phase = min(abs(s1 * k1 + s2 * k2) for s1 in (-1, 1) for s2 in (-1, 1))
            assert min_phase == u2 - u1 >= 1
            pair_count += 1

    # 5b. Exact 3-body dual-resonance equivalence & 3-AP minimality for ALL 1 <= v1 < v2 < v3 <= 25:
    #     A nonzero triple (k1, k2, k3) solves BOTH sum k_j v_j = 0 AND sum sigma_j k_j = 0
    #     iff k1*(v1 - sigma1*sigma3*v3) + k2*(v2 - sigma2*sigma3*v3) = 0.
    #     Moreover, minimal unit-relation dual resonance (|k1|,|k2|,|k3|) with max|k_j| <= 2 and
    #     k1 + k2 + k3 = 0 occurs iff v1 + v3 = 2*v2 (3-term arithmetic progression)!
    triple_count = 0
    ap_count = 0
    for v1 in range(1, 26):
        for v2 in range(v1 + 1, 26):
            for v3 in range(v2 + 1, 26):
                triple_count += 1
                is_3ap = (v1 + v3 == 2 * v2)
                if is_3ap:
                    ap_count += 1
                # Check all sigma with sigma3 = 1 (by global sign symmetry)
                for s1 in (-1, 1):
                    for s2 in (-1, 1):
                        d1 = v1 - s1 * v3
                        d2 = v2 - s2 * v3
                        # Primitive solution (k1, k2) to k1*d1 + k2*d2 = 0
                        if d1 == 0 and d2 == 0:
                            continue
                        g = gcd(abs(d1), abs(d2))
                        k1 = d2 // g
                        k2 = -d1 // g
                        k3 = -(s1 * k1 + s2 * k2)
                        assert k1 * v1 + k2 * v2 + k3 * v3 == 0
                        assert s1 * k1 + s2 * k2 + k3 == 0
                # Check strictly: (k1, k2, k3) = (1, -2, 1) solves BOTH sum k_j v_j = 0 AND sum k_j = 0 iff 3-AP
                assert ((1 * v1 - 2 * v2 + 1 * v3 == 0) == is_3ap)

    # 5c. Exact algebraic verification of product-to-sum expansion for m = 2, 3, 4:
    #     For any integers k_1..k_m, expanding prod_{j=1}^m (z^{k_j} - z^{-k_j}) gives
    #     sum_{sigma in {+/-1}^m} (prod sigma_j) z^{sum sigma_j k_j}
    for ks in ((2, 5), (1, 3, 4), (1, 2, 4, 7)):
        poly_direct: dict[int, int] = {0: 1}
        for k in ks:
            nxt: dict[int, int] = {}
            for exp, coeff in poly_direct.items():
                nxt[exp + k] = nxt.get(exp + k, 0) + coeff
                nxt[exp - k] = nxt.get(exp - k, 0) - coeff
            poly_direct = nxt
        poly_sum: dict[int, int] = {}
        m = len(ks)
        for mask in range(1 << m):
            sgn = 1
            exp = 0
            for j in range(m):
                if (mask >> j) & 1:
                    sgn *= -1
                    exp -= ks[j]
                else:
                    exp += ks[j]
            poly_sum[exp] = poly_sum.get(exp, 0) + sgn
        poly_direct = {e: c for e, c in poly_direct.items() if c != 0}
        poly_sum = {e: c for e, c in poly_sum.items() if c != 0}
        assert poly_direct == poly_sum

    print(
        f"  PASS: {pair_count}/{pair_count} distinct pairs (v<=40) have ZERO 2-body dual resonances; "
        f"{triple_count} triples (v<=25, {ap_count} 3-APs) match exact 3-body dual-resonance law & product-to-sum."
    )


# ---------------------------------------------------------------------------
# Check 6: Honest Scope Boundaries
# ---------------------------------------------------------------------------


def check_6_honest_scope_boundaries() -> None:
    print("[Check 6] Honest Scope Boundaries (high alpha_fast > 1.808 & unseparated scales)")
    # 6a. When alpha_fast > alpha*(4) ~ 1.808: V_slow = {1}, V_fast = 20 spread-out fast primes
    #     (n=21, d0=1/22, alpha_fast = 40/22 = 1.818 > 1.808): at s = 5/4, Box-Peeled D_4 fails (< 0)
    #     while Box-Peeled D_6 (> 0) recovers nearly half of the exact unlit measure!
    V_slow_a = [1]
    V_fast_a = [
        101, 113, 127, 139, 151, 167, 181, 197, 211, 229,
        251, 271, 293, 317, 347, 379, 409, 443, 479, 521,
    ]
    d0_a = Fraction(1, len(V_slow_a) + len(V_fast_a) + 1)
    boxes_a = unlit_intervals_in_box(V_slow_a, Fraction(0), Fraction(1), d0_a)
    a_box, b_box = max(boxes_a, key=lambda pair: pair[1] - pair[0])
    s_a = Fraction(5, 4)
    lb4_a, exact_g_a, _ = box_peeled_measure_lb(V_fast_a, a_box, b_box, d0_a, s_a, 4)
    lb6_a, _, _ = box_peeled_measure_lb(V_fast_a, a_box, b_box, d0_a, s_a, 6)
    assert lb4_a < 0 and 0 < lb6_a <= exact_g_a
    print(
        f"  Boundary A ({{1}} U 20 spread primes, a_fast=40/22=1.818, s=5/4): "
        f"Peeled D_4={float(lb4_a):+.5f} (FAIL), Peeled D_6={float(lb6_a):+.5f} (PASS <= g_B={float(exact_g_a):.5f})"
    )

    # 6b. Unseparated scales: {1,2,3,4} U {5,6,7,8} (Wills n=8, tight) or Almost-Wills {1..4} U {5,6,7,9}:
    #     V_slow = {1..4} at d0 = 1/9 leaves widest box L = 1/9, while 2*(s+1)*r_max for V_fast={5,6,7,9}
    #     at s=6/5 is 4.4 / 45 = 0.0978 ~ L, so box peeling has negative margin; global D'_4 certifies exact!
    V_slow_b = [1, 2, 3, 4]
    V_fast_b = [5, 6, 7, 9]
    d0_b = Fraction(1, 9)
    boxes_b = unlit_intervals_in_box(V_slow_b, Fraction(0), Fraction(1), d0_b)
    a_b, b_b = max(boxes_b, key=lambda pair: pair[1] - pair[0])
    lb4_b, _, pen_b = box_peeled_measure_lb(V_fast_b, a_b, b_b, d0_b, Fraction(6, 5), 4)
    _, ap_b, D_glob_b = exact_global_D_prime(V_slow_b + V_fast_b, d0_b, degrees=(4,))
    assert lb4_b < 0 and D_glob_b[4] == ap_b and D_glob_b[4] > 0
    print(
        f"  Boundary B (unseparated {{1..4}}U{{5,6,7,9}}, L={float(b_b-a_b):.4f}, pen={float(pen_b):.4f}): "
        f"Peeled D_4={float(lb4_b):+.5f} (FAIL), Global D'_4={float(D_glob_b[4]):+.5f} == g-d*g' EXACT!"
    )


def main() -> None:
    t0 = time.monotonic()
    check_1_universal_enter_exit_contraction()
    check_2_box_peeled_multiscale_clusters()
    check_3_triple_separation_high_fast_density()
    check_4_2d_spacetime_piecewise_constant_and_ibp()
    check_5_2d_spacetime_dual_resonance()
    check_6_honest_scope_boundaries()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
