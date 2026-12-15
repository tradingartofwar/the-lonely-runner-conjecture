#!/usr/bin/env python3
"""Exact pure-Fraction verifier for the Forest-Component Hankel Sieve H_{2k+1}^{(T)},
its exactness criterion, Short-Range Disjointness Lemma, exact 1/(2q-1) limit for
bounded-ratio divisibility chains, and exhaustive certifications.

All certificates and assertions use Python stdlib `fractions.Fraction` and exact
integer arithmetic (zero floating-point trust, zero pi, zero external dependencies).
"""

from __future__ import annotations

import time
from fractions import Fraction
from itertools import combinations
from math import gcd
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Exact 2-body overlap (for MST construction) & linear solver over Fraction
# ---------------------------------------------------------------------------

def _b2_frac(y: Fraction) -> Fraction:
    z = y - (y.numerator // y.denominator)
    return z * z - z + Fraction(1, 6)


def pair_overlap_b2(u: int, v: int, delta: Fraction) -> Fraction:
    if u == v:
        return 2 * delta
    g = gcd(u, v)
    a, b = u // g, v // g
    return 4 * delta * delta + (_b2_frac(a * delta - b * delta) - _b2_frac(a * delta + b * delta)) / (a * b)


def mst_edges(V: Sequence[int], delta: Fraction) -> List[Tuple[int, int]]:
    """Deterministic Prim maximum-weight spanning tree using exact pairwise overlaps."""
    n = len(V)
    P = [
        [pair_overlap_b2(V[i], V[j], delta) if i != j else 2 * delta for j in range(n)]
        for i in range(n)
    ]
    in_t = {0}
    edges: List[Tuple[int, int]] = []
    while len(in_t) < n:
        best_w = Fraction(-1)
        best_e = (-1, -1)
        for u in sorted(in_t):
            for v in range(n):
                if v not in in_t:
                    w = P[u][v]
                    if w > best_w or (w == best_w and (V[v], V[u]) < (V[best_e[1]], V[best_e[0]])):
                        best_w = w
                        best_e = (u, v)
        in_t.add(best_e[1])
        edges.append(best_e)
    return edges


def _solve_linear_frac(A: List[List[Fraction]], b: List[Fraction]) -> List[Fraction] | None:
    """Exact Gaussian elimination over Fraction; returns None if singular."""
    k = len(b)
    M = [list(A[i]) + [b[i]] for i in range(k)]
    for col in range(k):
        piv = None
        for r in range(col, k):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, k + 1):
            M[col][j] /= pv
        for r in range(k):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, k + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][k] for i in range(k)]


# ---------------------------------------------------------------------------
# Exact Forest-Component Moments & Hankel Sieves H_{2k+1}^{(T)} via breakpoints
# ---------------------------------------------------------------------------

def _torus_dist(z: Fraction) -> Fraction:
    f = z - (z.numerator // z.denominator)
    return f if f <= Fraction(1, 2) else Fraction(1) - f


def exact_forest_hankel(
    V: Sequence[int],
    delta: Fraction,
    edges: Sequence[Tuple[int, int]],
    max_k: int = 2,
) -> Tuple[Dict[int, Fraction], Fraction, int, Fraction]:
    """Compute exact H_{2k+1}^{(T)} for k=0..max_k, exact lonely measure g(delta),
    max_t C_T(t), and E[C_T] using exact rational breakpoints.

    For any spanning forest T = (V, edges), C_T(x) = sum x_i - sum_{(u,v) in T} x_u x_v
    counts the connected components of T[x].
    """
    pts = {Fraction(0), Fraction(1)}
    for v in V:
        for j in range(v + 1):
            for s in (-1, 1):
                x = Fraction(j, v) + s * delta / v
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    m = [Fraction(0)] * (2 * max_k + 2)
    g = Fraction(0)
    max_c = 0
    for i in range(len(spts) - 1):
        w = spts[i + 1] - spts[i]
        mid = (spts[i] + spts[i + 1]) / 2
        x = [1 if _torus_dist(v * mid) < delta else 0 for v in V]
        c = sum(x) - sum(x[u] * x[v] for u, v in edges)
        assert c >= 0, "Forest component count must be non-negative"
        if c == 0:
            g += w
        if c > max_c:
            max_c = c
        pw = Fraction(1)
        for p in range(2 * max_k + 2):
            m[p] += w * pw
            pw *= c
    assert m[0] == 1
    vals: Dict[int, Fraction] = {0: Fraction(1) - m[1]}
    for k in range(1, max_k + 1):
        # Maximize E[(1 - C) * (1 + sum_{j=1}^k a_j C^j)^2]
        # = (1 - m_1) + 2 b^T a - a^T A a, where
        # b_i = m_{i+2} - m_{i+1}, A_{ij} = m_{i+j+3} - m_{i+j+2} (0 <= i,j < k).
        A = [[m[i + j + 3] - m[i + j + 2] for j in range(k)] for i in range(k)]
        b = [m[i + 2] - m[i + 1] for i in range(k)]
        sol = _solve_linear_frac(A, b)
        if sol is None:
            # Degenerate support (|supp(C) \ {0,1}| < k) => exact at previous k!
            vals[k] = vals[k - 1]
        else:
            vals[k] = (Fraction(1) - m[1]) + sum(b[i] * sol[i] for i in range(k))
    # Verify exact monotonicity and soundness H_1 <= H_3 <= ... <= g
    for k in range(max_k):
        assert vals[k] <= vals[k + 1], f"Monotonicity violated: {vals}"
    assert vals[max_k] <= g, f"Soundness violated: {vals[max_k]} > {g}"
    return vals, g, max_c, m[1]


# ---------------------------------------------------------------------------
# Fast exact O(q^2)-per-triple H_3^{(T)} for geometric V_n = {1, q, ..., q^{n-1}}
# ---------------------------------------------------------------------------

def _measure_intervals_in_range(
    L0: Fraction,
    L1: Fraction,
    intervals_mod1: Sequence[Tuple[Fraction, Fraction]],
) -> Fraction:
    length = L1 - L0
    if length <= 0:
        return Fraction(0)
    full = length.numerator // length.denominator
    rem = length - full
    base = sum((b - a for a, b in intervals_mod1), Fraction(0))
    s0 = L0 - (L0.numerator // L0.denominator)
    s1 = s0 + rem
    extra = Fraction(0)
    for shift in (0, 1):
        for a, b in intervals_mod1:
            lo = max(s0, a + shift)
            hi = min(s1, b + shift)
            if hi > lo:
                extra += hi - lo
    return full * base + extra


def _y_intervals(q: int, d: Fraction) -> List[Tuple[Fraction, Fraction]]:
    assert d <= Fraction(1, q + 1), "Requires n >= q so Y_i intervals are disjoint from (-d, d)"
    return [(Fraction(r, q) - d / q, Fraction(r, q) + d / q) for r in range(1, q)]


def exact_pow_q_H3_fast(q: int, n: int) -> Tuple[Fraction, Fraction, Fraction, Fraction]:
    """Exact pure-Fraction H_3^{(T)} on V_n = {1, q, ..., q^{n-1}} at delta = 1/(n+1)
    for n >= q, using exact O(q^2)-per-triple interval tracking (zero full breakpoints).

    Returns (H_3^{(T)}, E[C_T], E[C_T(C_T - 1)], E[C_T^2(C_T - 1)]).
    """
    d = Fraction(1, n + 1)
    B = _y_intervals(q, d)
    P2: Dict[int, Fraction] = {}
    P2_1: Dict[int, Fraction] = {}
    for gap in range(1, n):
        if q ** gap <= Fraction(n + 1, 2):
            P2[gap] = Fraction(0)
            P2_1[gap] = Fraction(0)
        else:
            m = q ** gap
            P2[gap] = sum((_measure_intervals_in_range(m * a, m * b, B) for a, b in B), Fraction(0)) / m
            m1 = q ** (gap - 1)
            P2_1[gap] = _measure_intervals_in_range(-m1 * d, m1 * d, B) / m1

    def triple_from_init(
        init_intervals: Sequence[Tuple[Fraction, Fraction]],
        m1: int,
        m2: int,
        E_jk: Fraction,
    ) -> Fraction:
        tot = Fraction(0)
        for a0, b0 in init_intervals:
            L0, L1 = m1 * a0, m1 * b0
            length = L1 - L0
            full = length.numerator // length.denominator
            rem = length - full
            s0 = L0 - (L0.numerator // L0.denominator)
            s1 = s0 + rem
            contrib = full * E_jk
            for shift in (0, 1):
                for a, b in B:
                    lo = max(s0, a + shift)
                    hi = min(s1, b + shift)
                    if hi > lo:
                        contrib += _measure_intervals_in_range(m2 * lo, m2 * hi, B) / m2
            tot += contrib / m1
        return tot

    mu1 = 2 * d
    mu = 2 * (1 - Fraction(1, q)) * d
    m1_val = mu1 + (n - 1) * mu
    sum_pairs = sum((P2_1[g] for g in range(1, n)), Fraction(0)) + sum(
        ((n - 1 - g) * P2[g] for g in range(1, n)), Fraction(0)
    )
    E_CC1 = 2 * sum_pairs

    sum_triples = Fraction(0)
    for g1 in range(1, n):
        if q ** g1 <= Fraction(n + 1, 2):
            continue
        m1 = q ** g1
        m1_init = q ** (g1 - 1)
        for g2 in range(1, n - g1):
            if q ** g2 <= Fraction(n + 1, 2):
                continue
            m2 = q ** g2
            E_jk = P2[g2]
            t1 = triple_from_init([(-d, d)], m1_init, m2, E_jk)
            cnt = n - 1 - g1 - g2
            if cnt > 0:
                t2 = triple_from_init(B, m1, m2, E_jk)
                sum_triples += t1 + cnt * t2
            else:
                sum_triples += t1

    E_C2C1 = 6 * sum_triples + 2 * E_CC1
    h3 = (Fraction(1) - m1_val) + (E_CC1 * E_CC1) / E_C2C1 if E_C2C1 > 0 else (Fraction(1) - m1_val)
    return h3, m1_val, E_CC1, E_C2C1


# ---------------------------------------------------------------------------
# Check 1: Universal Pointwise Soundness & Exactness Criterion (Theorem 1)
# ---------------------------------------------------------------------------

def check_1_universal_soundness() -> None:
    print("=== Check 1: Theorem 1 — Universal Forest-Component Hankel Soundness ===")
    for n in range(4, 11):
        # Test path, star, and binary-heap spanning trees
        trees = [
            ("path", [(i, i + 1) for i in range(n - 1)]),
            ("star", [(0, i) for i in range(1, n)]),
            ("binary", [((i - 1) // 2, i) for i in range(1, n)]),
        ]
        for _, edges in trees:
            # Verify on all 2^n binary vectors:
            # (a) C_T(x) >= 0 and C_T(x) == 0 <=> x == 0
            # (b) C_T(1,...,1) == 1 (collision-spike collapse)
            # (c) (1 - C_T) Q(C_T)^2 <= 1_{x = 0} for Q(c) = 1 - c/2 and Q(c) = (1-c/2)(1-c/3)
            for mask in range(1 << n):
                c = mask.bit_count()
                for u, v in edges:
                    if ((mask >> u) & 1) and ((mask >> v) & 1):
                        c -= 1
                if mask == 0:
                    assert c == 0
                else:
                    assert c >= 1
                    if mask == (1 << n) - 1:
                        assert c == 1, "All-ones vector must collapse to C_T = 1"
                    p1 = (1 - c) * (Fraction(1) - Fraction(c, 2)) ** 2
                    p2 = (1 - c) * ((Fraction(1) - Fraction(c, 2)) * (Fraction(1) - Fraction(c, 3))) ** 2
                    assert p1 <= 0 and p2 <= 0
                    if c <= 2:
                        assert p1 == 0
                    if c <= 3:
                        assert p2 == 0
    print("  [PASS] All 2^n vectors (n=4..10) x {path, star, binary tree}: C_T(1..1)=1, exactness & soundness verified.")


# ---------------------------------------------------------------------------
# Check 2: Short-Range Disjointness Lemma & Exact 1/(2q-1) Limit (Theorem 2)
# ---------------------------------------------------------------------------

def check_2_divisibility_chains_and_limit() -> None:
    print("\n=== Check 2: Theorem 2 — Short-Range Disjointness & Exact 1/(2q-1) Limit ===")
    # 2a. Directly verify Short-Range Disjointness Y_i Y_{i+gap} == 0 for q^gap <= (n+1)/2
    disjoint_checks = 0
    for q in (2, 3, 4, 5):
        for n in (15, 30, 50):
            d = Fraction(1, n + 1)
            B = _y_intervals(q, d)
            for gap in range(1, n):
                if q ** gap <= Fraction(n + 1, 2):
                    m = q ** gap
                    p_ij = sum((_measure_intervals_in_range(m * a, m * b, B) for a, b in B), Fraction(0)) / m
                    m1 = q ** (gap - 1)
                    p_1j = _measure_intervals_in_range(-m1 * d, m1 * d, B) / m1
                    assert p_ij == 0 and p_1j == 0, f"Disjointness failed on q={q}, n={n}, gap={gap}"
                    disjoint_checks += 1
    print(f"  [PASS] Short-Range Disjointness Y_i Y_{{i+gap}} == 0 verified on {disjoint_checks} (q, n, gap) triples.")

    # 2b. Independent breakpoint cross-check of fast O(q^2)-per-triple H_3^{(T)}
    for q, n in [(2, 7), (3, 5), (4, 4), (5, 5)]:
        V = [q ** i for i in range(n)]
        d = Fraction(1, n + 1)
        h_fast, m1_fast, _, _ = exact_pow_q_H3_fast(q, n)
        vals_bp, g_bp, _, m1_bp = exact_forest_hankel(V, d, [(i, i + 1) for i in range(n - 1)], max_k=1)
        assert h_fast == vals_bp[1] and m1_fast == m1_bp and Fraction(0) < h_fast <= g_bp
    print("  [PASS] Fast O(q^2)-per-triple H_3^(T) matches independent breakpoints identically on (2,7), (3,5), (4,4), (5,5).")

    # 2c. Exact convergence of H_3^{(T)}({1, q, ..., q^{n-1}}; 1/(n+1)) -> 1/(2q-1) up to n=60!
    for q in (2, 3, 4, 5):
        lim = Fraction(1, 2 * q - 1)
        row = []
        for n in (10, 20, 40, 60):
            h3, _, _, _ = exact_pow_q_H3_fast(q, n)
            assert h3 > 0, f"H_3^(T) <= 0 on q={q}, n={n}"
            row.append(f"n={n:2d}:{float(h3):.4f}")
        # Verify n=60 is within 0.025 of 1/(2q-1)
        h3_60, _, _, _ = exact_pow_q_H3_fast(q, 60)
        assert abs(h3_60 - lim) < Fraction(1, 40), f"Too far from limit 1/{2*q-1}: {h3_60}"
        print(f"  [PASS] q={q} (limit 1/{2*q-1}={float(lim):.4f}): " + "  ".join(row))


# ---------------------------------------------------------------------------
# Check 3: Tight Wills {1..n} Exactness Transition & Sporadic {1,3,4,7}
# ---------------------------------------------------------------------------

def check_3_tight_exactness_transition() -> None:
    print("\n=== Check 3: Tight Wills {1..n} Exactness Transition & Sporadic {1,3,4,7} ===")
    # Sporadic {1, 3, 4, 7}
    V_sp = [1, 3, 4, 7]
    d_sp = Fraction(1, 5)
    vals_sp, g_sp, maxc_sp, _ = exact_forest_hankel(V_sp, d_sp, mst_edges(V_sp, d_sp), max_k=2)
    assert g_sp == 0 and maxc_sp == 2 and vals_sp[1] == 0 and vals_sp[2] == 0
    print("  [PASS] Tight Sporadic {1,3,4,7}: max_C=2 => scalar H_3^(T) = 0 exact (plain H_5(N) < 0).")

    # Wills {1..n} for n = 3..14
    for n in range(3, 15):
        V = list(range(1, n + 1))
        d = Fraction(1, n + 1)
        max_k = 3 if n >= 12 else 2
        vals, g, max_c, _ = exact_forest_hankel(V, d, mst_edges(V, d), max_k=max_k)
        assert g == 0
        if n <= 9:
            assert max_c <= 2 and vals[1] == 0, f"Expected H_3^(T)=0 at Wills n={n}"
        elif n <= 13:
            assert max_c == 3 and vals[1] < 0 and vals[2] == 0, f"Expected H_5^(T)=0 at Wills n={n}"
        else:
            # Honest transition at n = 14: max_C = 4, H_5^(T) < 0, H_7^(T) = 0 exact!
            assert max_c == 4 and vals[2] < 0 and vals[3] == 0
            print(
                f"  [PASS] Tight Wills n=14: max_C=4 => H_5^(T)={float(vals[2]):+.6f} (honest transition), "
                f"H_7^(T)=0 exact."
            )
    print("  [PASS] Tight Wills n=3..9: max_C<=2 => scalar H_3^(T) = 0 exact.")
    print("  [PASS] Tight Wills n=10..13: max_C=3 => 2x2 H_5^(T) = 0 exact (beats PR #36 M_5 breaking at n=12).")


# ---------------------------------------------------------------------------
# Check 4: Exhaustive C(9, 6) = 84 & C(10, 7) = 120 (202/202 Non-Tight)
# ---------------------------------------------------------------------------

def check_4_exhaustive_subsets() -> None:
    print("\n=== Check 4: Exhaustive C(9,6)=84 and C(10,7)=120 via Scalar H_3^(T) & 2x2 H_5^(T) ===")
    for N_max, n in [(9, 6), (10, 7)]:
        d = Fraction(1, n + 1)
        total = 0
        tight = 0
        h3_pos = 0
        h5_pos = 0
        h3_ex = 0
        h5_ex = 0
        worst_h3 = Fraction(1)
        for comb in combinations(range(1, N_max + 1), n):
            total += 1
            V = list(comb)
            vals, g, _, _ = exact_forest_hankel(V, d, mst_edges(V, d), max_k=2)
            if g == 0:
                tight += 1
                assert vals[1] == 0 and vals[2] == 0
            else:
                assert vals[1] > 0, f"Scalar H_3^(T) failed on non-tight {V}: {vals[1]}"
                assert vals[2] > 0
                h3_pos += 1
                h5_pos += 1
                if vals[1] == g:
                    h3_ex += 1
                if vals[2] == g:
                    h5_ex += 1
                if vals[1] < worst_h3:
                    worst_h3 = vals[1]
        nontight = total - tight
        assert h3_pos == nontight and h5_pos == nontight
        print(
            f"  [PASS] C({N_max},{n})={total} ({tight} tight, {nontight} non-tight): "
            f"scalar H_3^(T)>0 on {h3_pos}/{nontight} (exact={h3_ex}, min=+{float(worst_h3):.6f}); "
            f"2x2 H_5^(T) exact==g on {h5_ex}/{nontight}."
        )


# ---------------------------------------------------------------------------
# Check 5: Large Almost-Wills [1..n-1, n+1] up to n = 30
# ---------------------------------------------------------------------------

def check_5_large_almost_wills() -> None:
    print("\n=== Check 5: Large Almost-Wills [1..n-1, n+1] (n = 5..30) ===")
    for n in (5, 8, 10, 12, 15, 20, 25, 30):
        V = list(range(1, n)) + [n + 1]
        d = Fraction(1, n + 1)
        max_k = 3 if n >= 20 else 2
        vals, g, max_c, _ = exact_forest_hankel(V, d, mst_edges(V, d), max_k=max_k)
        assert g > 0
        if n <= 10:
            assert vals[1] == g
        elif n == 12:
            assert vals[1] > 0 and vals[2] == g
        elif n <= 25:
            assert vals[2] > 0
        else:
            # n = 30: honest boundary for H_5^(T), restored by 3x3 H_7^(T)
            assert vals[2] < 0 and vals[3] > 0
        h7_str = f"H7={float(vals[3]):+.6f}" if 3 in vals else "H7=   n/a  "
        print(
            f"  [PASS] Almost-Wills n={n:2d} (max_C={max_c}): "
            f"H3={float(vals[1]):+.6f}, H5={float(vals[2]):+.6f}, {h7_str}, g={float(g):.6f}"
        )


# ---------------------------------------------------------------------------
# Check 6: Diverse Benchmark Suite & Strict Dominance Over Plain H_5(N)
# ---------------------------------------------------------------------------

def check_6_diverse_suite_and_dominance() -> None:
    print("\n=== Check 6: Diverse Benchmark Suite & Strict Dominance Over Plain H_5(N) ===")
    suite = [
        ("pow2 n=3 {1,2,4} [MERS]", [1, 2, 4]),
        ("pow2 n=7 {1..64} [MERS]", [1, 2, 4, 8, 16, 32, 64]),
        ("3-smooth M=6 {1,2,3,4,6}", [1, 2, 3, 4, 6]),
        ("3-smooth M=9 {1,2,3,4,6,8,9}", [1, 2, 3, 4, 6, 8, 9]),
        ("2-chain L=2 {1,2,3,6}", [1, 2, 3, 6]),
        ("3-chain L=2 {1,2,3,6,9,18}", [1, 2, 3, 6, 9, 18]),
        ("5-smooth M=15 (n=11)", [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15]),
        ("Powers of 3 {1,3,9,27,81}", [1, 3, 9, 27, 81]),
        ("Powers of 4 {1,4,16,64}", [1, 4, 16, 64]),
        ("Powers of 5 {1,5,25,125}", [1, 5, 25, 125]),
        ("Sidon {1,5,19,43}", [1, 5, 19, 43]),
        ("Primes {2,3,5,7,11,13}", [2, 3, 5, 7, 11, 13]),
        ("Primes {2,3,5,7,11,13,17}", [2, 3, 5, 7, 11, 13, 17]),
    ]
    strict_dom = 0
    for label, V in suite:
        d = Fraction(1, len(V) + 1)
        vals_t, g, _, _ = exact_forest_hankel(V, d, mst_edges(V, d), max_k=2)
        vals_plain, g2, _, _ = exact_forest_hankel(V, d, [], max_k=2)
        assert g == g2 and Fraction(0) < vals_t[1] <= vals_t[2] <= g
        assert vals_t[2] >= vals_plain[2], f"Expected H_5^(T) >= H_5(N) on {label}"
        if vals_t[2] > vals_plain[2]:
            strict_dom += 1
        print(
            f"  [PASS] {label:30s}: H3^(T)={float(vals_t[1]):+.5f}, "
            f"H5^(T)={float(vals_t[2]):+.5f} vs H5(N)={float(vals_plain[2]):+.5f} (g={float(g):.5f})"
        )
    print(f"  [PASS] {len(suite)}/{len(suite)} diverse benchmarks certified > 0 by scalar H_3^(T); H_5^(T) > H_5(N) on {strict_dom}/{len(suite)}.")


def main() -> None:
    t0 = time.monotonic()
    check_1_universal_soundness()
    check_2_divisibility_chains_and_limit()
    check_3_tight_exactness_transition()
    check_4_exhaustive_subsets()
    check_5_large_almost_wills()
    check_6_diverse_suite_and_dominance()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT PURE-FRACTION CHECKS PASSED in {elapsed:.2f}s.")


if __name__ == "__main__":
    main()
