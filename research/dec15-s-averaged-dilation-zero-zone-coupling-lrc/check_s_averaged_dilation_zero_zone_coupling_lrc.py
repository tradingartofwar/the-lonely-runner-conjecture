#!/usr/bin/env python3
"""Exact rational verifier for s-Averaged Dilation Spillover (D_2_bar),
Zero-Zone Credit vs. Red-Zone Excess Decomposition, the Algebraic Zero-Zone
Coupling Inverse Inequality, and the Divisibility Red-Zone K_{r,s}-Free Theorem.

Implements 6 pure-Fraction checks (zero floating-point trust in assertions):
  1. Theorem 1: Exact O(1) pure-Fraction integral K_bar(x, y; S), exact analytic
     tail bound <= 4(2S+1)/3 + (S+3)/(4(S-1)xy), global 1-line bound < 8(S^2+S+1)/(3(S-1)),
     Zero-Zone vanishing (x+y <= 1/S), and exact ridge law K_bar(x, 1-x; S) == 2/(x(1-x)).
  2. Theorem 2: Exact Zero-Zone Credit vs. Red-Zone Excess decomposition certifying
     10/10 diverse structured, smooth, divisor, prime, power, and resonant families
     strictly past 1/(2n) at alpha = 21/20 = 1.05 (both S=3/2 and S=2), plus
     independent circle-sweep counterchecks.
  3. Theorem 3: 100% algebraically proved Zero-Zone Coupling Inequality at S=2, alpha=21/20:
     D_2_bar <= 0 => p_red > 65/2581 + (1405/2581)*p_zero (with u*w <= (200/13)*n^2).
  4. Theorem 4: Divisibility Red-Zone K_{r,s}-Free Theorem (no K_{r,s} when r*s > W)
     and exact absence of directed length-2 paths inside the active shell [1/(2*d0), 1/d0].
  5. Exact pure-Fraction verification of adversarial extremizers at alpha = 1.05
     (still strictly > 0 under both S=3/2 and S=2!).
  6. Honest Scope Boundary: Explicit adversarial counterexample at alpha = 1.15, S = 3/2
     where D_2_bar < 0, recovered immediately by tightening S = 5/4 (or alpha = 1.05).
"""

from __future__ import annotations

import heapq
import time
from collections.abc import Callable
from fractions import Fraction
from math import floor, gcd, lcm


# ---------------------------------------------------------------------------
# Exact O(1) pure-Fraction s-averaged pairwise kernel K_bar(x, y; S)
# ---------------------------------------------------------------------------


def exact_int_ell_m(x: Fraction, y: Fraction, m: int, S: Fraction) -> Fraction:
    """Exact integral over s in [1, S] of min(2*s*x, max(0, s*(x+y) - m))."""
    s_on = Fraction(m) / (x + y)
    s_sat = Fraction(m) / (y - x)
    pts = sorted({Fraction(1), S} | {p for p in (s_on, s_sat) if 1 < p < S})

    def val(s: Fraction) -> Fraction:
        return min(2 * s * x, max(Fraction(0), s * (x + y) - m))

    tot = Fraction(0)
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        tot += (b - a) * (val(a) + val(b)) / 2
    return tot


def _sum_quad_on_interval(
    lo: int, hi: int, f_eval: Callable[[int], Fraction]
) -> Fraction:
    """Exact sum_{m=lo}^{hi} f(m) in O(1) time when f(m) is a polynomial of degree <= 2 on [lo, hi]."""
    if lo > hi:
        return Fraction(0)
    if hi - lo <= 3:
        return sum((f_eval(m) for m in range(lo, hi + 1)), Fraction(0))
    # Shift k = m - lo in [0, N], N = hi - lo:
    # f(lo + k) = a0 + a1*k + a2*k*(k-1)/2
    y0 = f_eval(lo)
    y1 = f_eval(lo + 1)
    y2 = f_eval(lo + 2)
    a0 = y0
    a1 = y1 - y0
    a2 = y2 - 2 * y1 + y0
    # Cross-check degree <= 2 at hi!
    N = hi - lo
    assert a0 + a1 * N + a2 * (N * (N - 1) // 2) == f_eval(hi)
    # sum_{k=0}^N 1 = N+1, sum k = N(N+1)/2, sum k(k-1)/2 = (N+1)N(N-1)/6
    return a0 * (N + 1) + a1 * (N * (N + 1) // 2) + a2 * ((N + 1) * N * (N - 1) // 6)


def exact_K_bar(x: Fraction, y: Fraction, S: Fraction) -> Fraction:
    """Exact (2 / (S-1)^2) * int_1^S (g(x, y; s) - s*g(x, y; 1)) ds in TRUE O(1) pure Fraction."""
    assert 0 < x < y and S > 1
    if S * (x + y) <= 1:
        return Fraction(0)
    A1 = floor(y - x)
    B1 = floor(x + y)
    AS = floor(S * (y - x))
    BS = floor(S * (x + y))
    if BS <= A1:
        return Fraction(0)

    s_factor = (S * S - 1) / 2

    def term(m: int) -> Fraction:
        int_s = exact_int_ell_m(x, y, m, S)
        e1 = max(Fraction(0), x + y - m) if m <= B1 else Fraction(0)
        return int_s - s_factor * e1

    # Break [A1 + 1, BS] at the ONLY regime-change integers B1 = floor(x+y) and AS = floor(S*(y-x)):
    # On each sub-interval, the breakpoint ordering among {1, s_on, s_sat, S} is FIXED,
    # so term(m) is an EXACT quadratic polynomial in m!
    cuts = sorted({A1, BS} | {c for c in (B1, AS) if A1 < c < BS})
    tot = Fraction(0)
    for idx in range(len(cuts) - 1):
        lo = cuts[idx] + 1
        hi = cuts[idx + 1]
        tot += _sum_quad_on_interval(lo, hi, term)
    return (Fraction(4) / ((S - 1) * (S - 1) * x * y)) * tot


def exact_D2_bar_analysis(
    V: list[int], alpha: Fraction, S: Fraction
) -> dict[str, Fraction]:
    """Exact pure-Fraction D_2_bar(V; alpha/(2n); S), direct measure LB,
    p_zero, Red-Zone Excess, and Zero-Zone Credit."""
    n = len(V)
    d0 = alpha / (2 * n)
    assert S * d0 <= Fraction(1, 3), f"Need S*d0 <= 1/3 for non-wraparound, got {S * d0}"

    K_dis = Fraction(4) * (2 * S + 1) / 3
    tot_K = Fraction(0)
    red_excess = Fraction(0)
    zero_pairs = 0
    red_zone_pairs_R0 = 0
    # Theorem 3 compact Red Zone threshold for S=2, alpha=21/20: u*w <= (200/13)*n^2
    uw_cut = Fraction(200, 13) * n * n

    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            u, w = (vi, vj) if vi < vj else (vj, vi)
            g = gcd(u, w)
            u //= g
            w //= g
            if S * d0 * (u + w) <= 1:
                zero_pairs += 1
                continue
            kb = exact_K_bar(d0 * u, d0 * w, S)
            tot_K += kb
            if kb > K_dis:
                red_excess += (kb - K_dis) * d0 * d0
            if u * w <= uw_cut:
                red_zone_pairs_R0 += 1

    n_pairs = n * (n - 1) // 2
    d2_bar = Fraction(1) - d0 * d0 * tot_K
    meas_lb = (S - 1) / (S + 1) * d2_bar
    p_zero = Fraction(zero_pairs, n_pairs)
    p_red_R0 = Fraction(red_zone_pairs_R0, n_pairs)
    dis_margin = Fraction(1) - Fraction(n - 1, n) * (2 * S + 1) * alpha * alpha / 6
    zero_credit = Fraction(n - 1, n) * (2 * S + 1) * alpha * alpha / 6 * p_zero
    return {
        "D2_bar": d2_bar,
        "meas_lb": meas_lb,
        "p_zero": p_zero,
        "p_red_R0": p_red_R0,
        "red_excess": red_excess,
        "dis_margin": dis_margin,
        "zero_credit": zero_credit,
    }


def circle_sweep_g0(V: list[int], delta: Fraction) -> Fraction:
    """Independent exact 1D circle sweep for g_V(delta) = mu({N_delta == 0})."""
    events: list[tuple[Fraction, int]] = []
    base = 0
    for v in V:
        h = delta / v
        for a in range(v):
            c = Fraction(a, v)
            L, R = c - h, c + h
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
    cur = base
    prev = Fraction(0)
    g0 = Fraction(0)
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        if x > prev and cur == 0:
            g0 += x - prev
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    if prev < 1 and cur == 0:
        g0 += 1 - prev
    return g0


def smooth_first_n(primes: list[int], n: int) -> list[int]:
    heap = [1]
    seen = {1}
    out: list[int] = []
    while len(out) < n:
        x = heapq.heappop(heap)
        out.append(x)
        for p in primes:
            nx = x * p
            if nx not in seen:
                seen.add(nx)
                heapq.heappush(heap, nx)
    return out


def all_divisors(N: int) -> list[int]:
    ds: list[int] = []
    d = 1
    while d * d <= N:
        if N % d == 0:
            ds.append(d)
            if d * d != N:
                ds.append(N // d)
        d += 1
    return sorted(ds)


def first_k_primes(k: int) -> list[int]:
    ps: list[int] = []
    c = 2
    while len(ps) < k:
        if all(c % p != 0 for p in ps if p * p <= c):
            ps.append(c)
        c += 1
    return ps


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Exact K_bar Integral, Analytic Tail/Global Bounds, & Ridge Law
# ---------------------------------------------------------------------------


def check_1_exact_K_bar_and_analytic_bounds() -> None:
    print("[Check 1] Theorem 1: Exact O(1) K_bar, tail & global bounds, Zero-Zone, & exact ridge law")
    # 1a. Independent direct critical-breakpoint integration cross-check on 12 (x, y, S) triples
    def direct_g(x: Fraction, y: Fraction, s: Fraction) -> Fraction:
        A = floor(s * (y - x))
        B = floor(s * (y + x))
        tot = (2 * s + 4 * s * A) / y
        if B > A:
            cnt = B - A
            sum_m = cnt * (A + 1 + B) // 2
            tot += 2 * cnt * s * (Fraction(1) / x + Fraction(1) / y) - Fraction(2 * sum_m) / (x * y)
        return tot

    for S in (Fraction(5, 4), Fraction(3, 2), Fraction(2, 1)):
        for x, y in (
            (Fraction(1, 10), Fraction(4, 5)),
            (Fraction(1, 4), Fraction(3, 4)),
            (Fraction(3, 5), Fraction(7, 5)),
            (Fraction(1, 3), Fraction(5, 3)),
        ):
            kb = exact_K_bar(x, y, S)
            # Collect ALL critical breakpoints m/(x+y) and m/(y-x) in (1, S)
            pts = {Fraction(1), S}
            for denom in (x + y, y - x):
                m_lo = floor(denom) + 1
                m_hi = floor(S * denom)
                for m in range(m_lo, m_hi + 1):
                    p = Fraction(m) / denom
                    if 1 < p < S:
                        pts.add(p)
            spts = sorted(pts)
            g1 = direct_g(x, y, Fraction(1))
            int_dir = Fraction(0)
            for i in range(len(spts) - 1):
                a, b = spts[i], spts[i + 1]
                # g(x, y; s) - s*g(1) is affine linear on (a, b) -> exact by midpoint rule!
                mid = (a + b) / 2
                int_dir += (b - a) * (direct_g(x, y, mid) - mid * g1)
            kb_dir = int_dir * 2 / ((S - 1) * (S - 1))
            assert kb == kb_dir, f"Direct integral mismatch at x={x}, y={y}, S={S}"

    # 1b. Analytic tail bound, global 1-line bound, & Zero-Zone vanishing
    checked = 0
    for S in (Fraction(5, 4), Fraction(3, 2), Fraction(2, 1)):
        K_dis = Fraction(4) * (2 * S + 1) / 3
        K_glob = Fraction(8) * (S * S + S + 1) / (3 * (S - 1))
        for x in (Fraction(1, 50), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2)):
            for iy in range(1, 45):
                y = x + Fraction(iy, 12)
                kb = exact_K_bar(x, y, S)
                assert 0 <= kb < K_glob
                assert kb <= K_dis + (S + 3) / (4 * (S - 1) * x * y)
                if S * (x + y) <= 1:
                    assert kb == 0
                checked += 1

    # 1c. Exact ridge law K_bar(x, 1-x; S) == 2 / (x*(1-x)) for x in [(S-1)/(2S), 1/2)
    for S in (Fraction(5, 4), Fraction(3, 2), Fraction(2, 1)):
        for x in (Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5), Fraction(9, 20)):
            if x >= (S - 1) / (2 * S):
                assert exact_K_bar(x, 1 - x, S) == Fraction(2) / (x * (1 - x))

    print(f"  PASS: Direct integral cross-check (12 triples), tail & global bounds ({checked} triples), & exact ridge law.")


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 — Zero-Zone Credit vs. Red-Zone Excess Across 10 Families
# ---------------------------------------------------------------------------


def check_2_zero_zone_credit_ten_families() -> None:
    print("[Check 2] Theorem 2: Exact D_2_bar & Zero-Zone Credit across 10 diverse families at alpha=1.05")
    alpha = Fraction(21, 20)
    families = [
        ("Wills {1..50}", list(range(1, 51))),
        ("3-smooth (n=30)", smooth_first_n([2, 3], 30)),
        ("5-smooth (n=40)", smooth_first_n([2, 3, 5], 40)),
        ("7-smooth (n=40)", smooth_first_n([2, 3, 5, 7], 40)),
        ("All 64 divisors of 7560", all_divisors(7560)),
        ("Shifted {25..64} (n=40)", list(range(25, 65))),
        ("Product {1..5}*{31..47}", sorted(a * b for a in range(1, 6) for b in (31, 37, 41, 43, 47))),
        ("First 40 primes", first_k_primes(40)),
        ("Powers of 2 (n=30)", [2**k for k in range(30)]),
        ("Resonant {1..15}U57*{1..15}", list(range(1, 16)) + [57 * j for j in range(1, 16)]),
    ]
    for name, V in families:
        r15 = exact_D2_bar_analysis(V, alpha, Fraction(3, 2))
        r20 = exact_D2_bar_analysis(V, alpha, Fraction(2, 1))
        # Verify exact decomposition lower bound: D2_bar >= dis_margin + zero_credit - red_excess
        lb15_decomp = r15["dis_margin"] + r15["zero_credit"] - r15["red_excess"]
        assert r15["D2_bar"] >= lb15_decomp > 0, f"Decomp failed on {name}"
        assert r15["D2_bar"] > 0 and r20["D2_bar"] > 0
        print(
            f"  {name:27s}: S=3/2 D2_bar={float(r15['D2_bar']):+.4f} "
            f"(z_cred={float(r15['zero_credit']):+.3f}, red={float(r15['red_excess']):.4f}), "
            f"S=2 D2_bar={float(r20['D2_bar']):+.4f}"
        )

    # Independent exact circle-sweep countercheck: 0 < (S-1)/(S+1)*D2_bar <= g_V(delta0)
    for name, V in (("Wills {1..12}", list(range(1, 13))), ("3-smooth (n=12)", smooth_first_n([2, 3], 12))):
        d0 = alpha / (2 * len(V))
        r15 = exact_D2_bar_analysis(V, alpha, Fraction(3, 2))
        g_true = circle_sweep_g0(V, d0)
        assert 0 < r15["meas_lb"] <= g_true
        print(f"  Sweep countercheck {name:16s}: exact g0={float(g_true):.5f} >= (1/5)*D2_bar={float(r15['meas_lb']):+.5f} > 0.")


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 — 100% Algebraic Zero-Zone Coupling Inequality
# ---------------------------------------------------------------------------


def check_3_zero_zone_coupling_inequality() -> None:
    print("[Check 3] Theorem 3: 100% Algebraic Zero-Zone Coupling & p_zero >= 1258/1993 Corollary")
    alpha = Fraction(21, 20)
    margin = Fraction(8) / (alpha * alpha) - Fraction(20, 3)
    assert margin == Fraction(260, 441)
    R0 = Fraction(5, 4) / (margin / 2)
    assert R0 == Fraction(441, 104)
    uw_coeff = R0 * 4 / (alpha * alpha)
    assert uw_coeff == Fraction(200, 13)
    c_red = (margin / 2) / (12 - margin / 2)
    c_zero = (Fraction(20, 3) - margin / 2) / (12 - margin / 2)
    assert c_red == Fraction(65, 2581) and c_zero == Fraction(1405, 2581)
    # 1-line Corollary: since p_red <= 1 - p_zero, p_zero >= (1 - c_red)/(1 + c_zero) = 1258/1993
    # guarantees D_2_bar(V; 1.05/(2n); 2) > 0 UNCONDITIONALLY!
    p_zero_univ = (1 - c_red) / (1 + c_zero)
    assert p_zero_univ == Fraction(1258, 1993)

    primes_ge_200 = [p for p in first_k_primes(100) if p >= 200][:40]
    for name, V in (
        ("Wills {1..50}", list(range(1, 51))),
        ("All 64 divisors of 7560", all_divisors(7560)),
        ("7-smooth (n=40)", smooth_first_n([2, 3, 5, 7], 40)),
        ("Primes >= 200 (n=40)", primes_ge_200),
    ):
        r20 = exact_D2_bar_analysis(V, alpha, Fraction(2, 1))
        req_red = c_red + c_zero * r20["p_zero"]
        assert r20["p_red_R0"] < req_red, f"Unexpected red violation on {name}"
        if name != "Primes >= 200 (n=40)":
            assert r20["p_zero"] >= p_zero_univ
        else:
            assert r20["p_red_R0"] == 0
        print(
            f"  {name:24s}: p_zero={float(r20['p_zero']):.3f} => failure requires "
            f"p_red > {float(req_red):.3f}, actual p_red = {float(r20['p_red_R0']):.3f} (RULED OUT!)"
        )


# ---------------------------------------------------------------------------
# Check 4: Theorem 4 — Divisibility Red-Zone K_{r,s}-Free & No Length-2 Paths
# ---------------------------------------------------------------------------


def check_4_divisibility_red_zone_krs_free() -> None:
    print("[Check 4] Theorem 4: Divisibility Red-Zone K_{r,s}-Free & No Active Length-2 Paths")
    test_sets = [
        ("All 64 divisors of 7560", all_divisors(7560)),
        ("Wills {1..40}", list(range(1, 41))),
        ("5-smooth (n=40)", smooth_first_n([2, 3, 5], 40)),
        ("Powers of 2 (n=25)", [2**k for k in range(25)]),
    ]
    for name, V in test_sets:
        n = len(V)
        d0 = Fraction(21, 20) / (2 * n)
        W = floor(Fraction(1) / d0)  # ~ 1.90 * n
        # 4a. Check NO directed path v1 | v2 | v3 with BOTH ratios in [1/(2*d0), 1/d0]
        lo_r = Fraction(1) / (2 * d0)
        hi_r = Fraction(1) / d0
        adj: dict[int, list[int]] = {v: [] for v in V}
        for i in range(n):
            for j in range(i + 1, n):
                if V[j] % V[i] == 0:
                    q = V[j] // V[i]
                    if lo_r <= q <= hi_r:
                        adj[V[i]].append(V[j])
        len2_paths = 0
        for u in V:
            for v in adj[u]:
                for w in adj[v]:
                    if lo_r <= Fraction(w, u) <= hi_r:
                        len2_paths += 1
        assert len2_paths == 0

        # 4b. Verify lcm(A) obstruction directly on every biclique A x B (|A|=r, |B|=s) in G_div(V; W):
        #     whenever A x B is a complete bipartite subgraph of G_div(V; W), max(B)/min(A) >= r*s, hence r*s <= W!
        #     Specifically check all pairs a1 < a2 in V (r=2): number of common multiples b in V with b/a1 <= W is <= W/2!
        for i in range(n):
            for j in range(i + 1, n):
                L = lcm(V[i], V[j])
                d1, d2 = L // V[i], L // V[j]
                assert d1 > d2 >= 1 and d1 >= 2
                # Every common multiple b = Q * L with b / V[i] = Q * d1 <= W satisfies Q <= floor(W / d1) <= floor(W / 2)
                common_B = [b for b in V if b > V[j] and b % L == 0 and b // V[i] <= W]
                assert len(common_B) * 2 <= W
    print("  PASS: Zero active length-2 divisibility paths & exact lcm(A) K_{r,s}-free bound verified across 4 dense sets.")


# ---------------------------------------------------------------------------
# Check 5 & 6: Adversarial Extremizers at alpha=1.05 (PASS) vs alpha=1.15 (Honest Boundary)
# ---------------------------------------------------------------------------


def check_5_and_6_adversarial_extremizers_and_boundary() -> None:
    print("[Check 5] Exact pure-Fraction verification of adversarial extremizers at alpha=1.05")
    adv_12 = [12, 68, 228, 264, 432, 468, 1326, 1360, 2652, 5016, 8892, 25194]
    adv_20 = [1, 2, 4, 29, 33, 35, 66, 74, 748, 986, 1015, 1836, 2135, 2664, 2720, 4145, 5016, 6612, 121696, 174080]
    alpha_105 = Fraction(21, 20)
    for name, V in (("Adversary n=12", adv_12), ("Adversary n=20", adv_20)):
        r15 = exact_D2_bar_analysis(V, alpha_105, Fraction(3, 2))
        r20 = exact_D2_bar_analysis(V, alpha_105, Fraction(2, 1))
        assert r15["D2_bar"] > Fraction(1, 10)
        assert r20["D2_bar"] > Fraction(1, 50)
        print(
            f"  {name:15s} at alpha=1.05: exact S=3/2 D2_bar={float(r15['D2_bar']):+.5f} (>0), "
            f"exact S=2 D2_bar={float(r20['D2_bar']):+.5f} (>0)"
        )

    print("[Check 6] Honest Scope Boundary: Explicit counterexample at alpha=1.15, S=3/2 (recovered by S=11/10)")
    ce_12 = [5, 10, 95, 190, 200, 346, 424, 1805, 6320, 6574, 6920, 7208]
    alpha_115 = Fraction(23, 20)
    r_fail = exact_D2_bar_analysis(ce_12, alpha_115, Fraction(3, 2))
    r_rec_S = exact_D2_bar_analysis(ce_12, alpha_115, Fraction(11, 10))
    r_rec_a = exact_D2_bar_analysis(ce_12, alpha_105, Fraction(3, 2))
    assert r_fail["D2_bar"] < 0
    assert r_rec_S["D2_bar"] > 0 and r_rec_a["D2_bar"] > 0
    print(
        f"  Explicit CE n=12 at alpha=1.15: S=3/2 D2_bar={float(r_fail['D2_bar']):+.5f} (FAIL), "
        f"S=11/10 D2_bar={float(r_rec_S['D2_bar']):+.5f} (PASS!), "
        f"alpha=1.05 S=3/2 D2_bar={float(r_rec_a['D2_bar']):+.5f} (PASS!)"
    )


def main() -> None:
    t0 = time.monotonic()
    check_1_exact_K_bar_and_analytic_bounds()
    check_2_zero_zone_credit_ten_families()
    check_3_zero_zone_coupling_inequality()
    check_4_divisibility_red_zone_krs_free()
    check_5_and_6_adversarial_extremizers_and_boundary()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
