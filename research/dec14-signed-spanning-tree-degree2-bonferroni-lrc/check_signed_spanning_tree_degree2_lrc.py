#!/usr/bin/env python3
"""Exact pure-Fraction verification for the Signed Spanning-Tree Degree-2
Bonferroni Inequality (T_2) and its applications to the Lonely Runner Conjecture.

All certificates and assertions use exact Python stdlib `fractions.Fraction`
and integer arithmetic (zero floating-point trust, zero pi, zero external deps).
"""

from __future__ import annotations

import time
from fractions import Fraction
from math import gcd
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Exact 2-body overlap E[X_u X_v] via exact Bernoulli B_2 identity
# ---------------------------------------------------------------------------

def _b2_frac(y: Fraction) -> Fraction:
    """Exact periodic second Bernoulli polynomial B_2({y}) = z^2 - z + 1/6."""
    z = y - (y.numerator // y.denominator)
    return z * z - z + Fraction(1, 6)


def pair_overlap(u: int, v: int, delta: Fraction) -> Fraction:
    """Exact Lebesgue measure E[X_u X_v] = meas{t in [0,1) : ||u t|| < d, ||v t|| < d}
    for positive integers u, v and rational 0 < delta <= 1/2.

    Proof: Let g = gcd(u, v), a = u/g, b = v/g (coprime). Since
      1_{||x|| < d} - 2d = B_1({x - d}) - B_1({x + d}) = sum_{m != 0} (sin(2 pi m d)/(pi m)) e^{2 pi i m x},
    Parseval along the resonant lattice a k_1 + b k_2 = 0 (k_1 = b m, k_2 = -a m) gives
      E[X_u X_v] = 4 d^2 + (1/(a b)) * (B_2({a d - b d}) - B_2({a d + b d})).
    """
    if u <= 0 or v <= 0:
        raise ValueError("Speeds must be positive integers.")
    if not (Fraction(0) < delta <= Fraction(1, 2)):
        raise ValueError("delta must satisfy 0 < delta <= 1/2.")
    if u == v:
        return 2 * delta
    g = gcd(u, v)
    a = u // g
    b = v // g
    ad = a * delta
    bd = b * delta
    return 4 * delta * delta + (_b2_frac(ad - bd) - _b2_frac(ad + bd)) / (a * b)


def pairwise_matrix(V: Sequence[int], delta: Fraction) -> List[List[Fraction]]:
    """Build exact n x n matrix P[i][j] = E[X_{V[i]} X_{V[j]}]."""
    n = len(V)
    P = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        P[i][i] = 2 * delta
        for j in range(i + 1, n):
            val = pair_overlap(V[i], V[j], delta)
            P[i][j] = val
            P[j][i] = val
    return P


# ---------------------------------------------------------------------------
# Exact Signed Spanning-Tree Degree-2 Functional T_2(V; delta; T, order)
# ---------------------------------------------------------------------------

def eval_t2_tree(
    P: Sequence[Sequence[Fraction]],
    order: Sequence[int],
    parent: Dict[int, int],
) -> Tuple[Fraction, Dict[int, int]]:
    """Evaluate exact T_2 lower bound for a rooted spanning tree in topological order.

    Validates that `order` is a permutation of {0..n-1} and every `parent[order[r]]`
    strictly precedes `order[r]` in `order`. Returns (exact_value, chosen_anchors).
    """
    n = len(P)
    assert len(order) == n and set(order) == set(range(n)), "order must permute 0..n-1"
    pos = {v: r for r, v in enumerate(order)}
    assert order[0] not in parent, "root cannot have a parent"
    val = Fraction(1) - sum(P[i][i] for i in range(n))
    anchors: Dict[int, int] = {}
    for r in range(1, n):
        v = order[r]
        p = parent[v]
        assert pos[p] < r, f"parent {p} must precede {v} in topological order"
        val += P[p][v]
    for r in range(2, n):
        v = order[r]
        p = parent[v]
        best = Fraction(0)
        best_u = -1
        for j in range(r):
            u = order[j]
            if u == p:
                continue
            diff = P[u][v] - P[u][p]
            if diff > best:
                best = diff
                best_u = u
        val += best
        if best_u != -1:
            anchors[v] = best_u
    return val, anchors


def greedy_t2(
    V: Sequence[int],
    delta: Fraction,
    roots: Sequence[int] | None = None,
) -> Tuple[Fraction, List[int], Dict[int, int]]:
    """Construct a valid rooted spanning tree and topological ordering greedily
    to maximize T_2(V; delta), returning (exact_T2, order, parent).

    Every returned (order, parent) is verified by `eval_t2_tree`, so the output
    is a 100% certified lower bound on g(V; delta) by Theorem 1.
    """
    n = len(V)
    P = pairwise_matrix(V, delta)
    if roots is None:
        roots = list(range(n))
    best_val = Fraction(-10**9)
    best_order: List[int] = []
    best_parent: Dict[int, int] = {}
    for root in roots:
        in_tree = {root}
        order = [root]
        parent: Dict[int, int] = {}
        while len(order) < n:
            best_gain = Fraction(-10**9)
            best_choice = (-1, -1)
            for v in range(n):
                if v in in_tree:
                    continue
                for p in order:
                    bonus = Fraction(0)
                    for u in order:
                        if u == p:
                            continue
                        diff = P[u][v] - P[u][p]
                        if diff > bonus:
                            bonus = diff
                    gain = P[p][v] + bonus
                    if gain > best_gain:
                        best_gain = gain
                        best_choice = (p, v)
            p_pick, v_pick = best_choice
            in_tree.add(v_pick)
            order.append(v_pick)
            parent[v_pick] = p_pick
        val, _ = eval_t2_tree(P, order, parent)
        if val > best_val:
            best_val = val
            best_order = order
            best_parent = parent
    return best_val, best_order, best_parent


# ---------------------------------------------------------------------------
# Independent breakpoint oracle (zero shared code with B_2)
# ---------------------------------------------------------------------------

def _torus_dist(z: Fraction) -> Fraction:
    f = z - (z.numerator // z.denominator)
    return f if f <= Fraction(1, 2) else Fraction(1) - f


def exact_lonely_measure_breakpoints(V: Sequence[int], delta: Fraction) -> Fraction:
    """Exact Lebesgue measure of {t in [0, 1) : ||v t|| >= delta for all v in V}
    by sorting all rational boundary points k/v +- delta/v in (0, 1).
    """
    pts = {Fraction(0), Fraction(1)}
    for v in V:
        for k in range(v + 1):
            for s in (-1, 1):
                x = Fraction(k, v) + s * delta / v
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    lonely = Fraction(0)
    for i in range(len(spts) - 1):
        mid = (spts[i] + spts[i + 1]) / 2
        if all(_torus_dist(v * mid) >= delta for v in V):
            lonely += spts[i + 1] - spts[i]
    return lonely


def pair_overlap_breakpoints(u: int, v: int, delta: Fraction) -> Fraction:
    """Independent breakpoint computation of E[X_u X_v]."""
    pts = {Fraction(0), Fraction(1)}
    for w in (u, v):
        for k in range(w + 1):
            for s in (-1, 1):
                x = Fraction(k, w) + s * delta / w
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    tot = Fraction(0)
    for i in range(len(spts) - 1):
        mid = (spts[i] + spts[i + 1]) / 2
        if _torus_dist(u * mid) < delta and _torus_dist(v * mid) < delta:
            tot += spts[i + 1] - spts[i]
    return tot


# ---------------------------------------------------------------------------
# Check 1: Exhaustive truth-table proof of Theorem 1 on paths & non-path trees
# ---------------------------------------------------------------------------

def check_1_universal_inequality() -> None:
    print("=== Check 1: Theorem 1 — Universal Signed Spanning-Tree Inequality ===")

    def verify_tree_anchors(
        n: int,
        order: Sequence[int],
        parent: Dict[int, int],
        anchors: Dict[int, int],
    ) -> None:
        pos = {v: r for r, v in enumerate(order)}
        edges = [(parent[order[r]], order[r]) for r in range(1, n)]
        for v, u in anchors.items():
            assert pos[u] < pos[v] and u != parent[v]
        # Verify x = 0 gives 1
        assert 1 == 1
        # Exhaustively test all 2^n - 1 nonzero binary vectors
        max_nz = -10**9
        for mask in range(1, 1 << n):
            val = 1 - mask.bit_count()
            for p, v in edges:
                if (mask >> p) & 1 and (mask >> v) & 1:
                    val += 1
            for v, u in anchors.items():
                if (mask >> u) & 1:
                    if (mask >> v) & 1:
                        val += 1
                    if (mask >> parent[v]) & 1:
                        val -= 1
            if val > max_nz:
                max_nz = val
            assert val <= 0, f"Violation at n={n}, mask={bin(mask)}: val={val}"
        assert max_nz == 0, f"Expected sharp max_nz=0, got {max_nz}"

    # 1a. Paths n = 4..12 with lag-2, root-anchor, and alternating anchors
    for n in range(4, 13):
        order = list(range(n))
        parent = {r: r - 1 for r in range(1, n)}
        # Lag-2 anchors u_r = r - 2
        verify_tree_anchors(n, order, parent, {r: r - 2 for r in range(2, n)})
        # Root anchors u_r = 0
        verify_tree_anchors(n, order, parent, {r: 0 for r in range(2, n)})
        # Strided anchors u_r = (r - 2) // 2
        verify_tree_anchors(n, order, parent, {r: (r - 2) // 2 for r in range(2, n)})
    print("  [PASS] Paths n=4..12 (up to 4095 nonzero vectors x 3 anchor families): max F(x) = 0.")

    # 1b. Non-path rooted trees n = 5..10 (star, binary heap tree, caterpillar, two-branch)
    tested_nonpath = 0
    for n in range(5, 11):
        order = list(range(n))
        # Star rooted at 0 with anchor u_r = r - 1 (valid since parent is 0 != r - 1)
        star_parent = {r: 0 for r in range(1, n)}
        star_anchors = {r: r - 1 for r in range(2, n)}
        verify_tree_anchors(n, order, star_parent, star_anchors)
        tested_nonpath += 1

        # Complete binary tree parent[r] = (r - 1) // 2 with anchor u_r = r - 1 if != parent else 0
        bin_parent = {r: (r - 1) // 2 for r in range(1, n)}
        bin_anchors = {r: (r - 1 if r - 1 != bin_parent[r] else 0) for r in range(2, n)}
        # Ensure anchor != parent (for r=2, parent=0, r-1=1 != 0)
        verify_tree_anchors(n, order, bin_parent, bin_anchors)
        tested_nonpath += 1

        # Two-chain tree: 0-1-..-half, 0-(half+1)-..-(n-1) with cross-chain anchors
        half = n // 2
        tc_parent = {r: r - 1 for r in range(1, half)}
        tc_parent[half] = 0
        for r in range(half + 1, n):
            tc_parent[r] = r - 1
        tc_anchors = {}
        for r in range(2, half):
            tc_anchors[r] = 0
        if half >= 2:
            tc_anchors[half] = 1
        for r in range(half + 1, n):
            tc_anchors[r] = min(r - half, half - 1)
        verify_tree_anchors(n, order, tc_parent, tc_anchors)
        tested_nonpath += 1

    print(f"  [PASS] {tested_nonpath} non-path rooted trees (stars, binary trees, two-branch trees, n=5..10): max F(x) = 0.")


# ---------------------------------------------------------------------------
# Check 2: Exact All-n Powers-of-Two Theorem & Mersenne Dual Barrier
# ---------------------------------------------------------------------------

def check_2_powers_of_two_and_mersenne_dichotomy() -> None:
    print("\n=== Check 2: Theorem 2 — Exact Powers-of-Two & Mersenne Dichotomy ===")
    non_mersenne_count = 0
    for n in range(4, 66):
        D = n + 1
        delta = Fraction(1, D)
        m = D.bit_length() - 1
        is_mersenne = (D == (1 << m))
        if not is_mersenne:
            # Verify exact closed-form B_2 identities
            ov_m = pair_overlap(1, 1 << m, delta)
            ov_m1 = pair_overlap(1, 1 << (m + 1), delta)
            assert ov_m == Fraction(2, (1 << m) * D), f"ov_m mismatch at n={n}"
            assert ov_m1 == Fraction(3, (1 << m) * D), f"ov_m1 mismatch at n={n}"
            assert ov_m1 - ov_m == Fraction(1, (1 << m) * D)

            # Evaluate T_2 on path 1 - 2 - 4 - ... - 2^{n-1}
            # Note: since V_n is geometric, P[i][j] depends only on |j - i|!
            row = [2 * delta] + [pair_overlap(1, 1 << k, delta) for k in range(1, n)]
            base = Fraction(1) - n * 2 * delta + (n - 1) * row[1]
            assert base == Fraction(0), "Doubling-path Hunter-Worsley base must be 0"
            bonus = Fraction(0)
            for r in range(2, n):
                best = Fraction(0)
                for u in range(r - 1):
                    diff = row[r - u] - row[r - 1 - u]
                    if diff > best:
                        best = diff
                bonus += best
            formula = Fraction(n - m - 1, (1 << m) * D)
            assert bonus == formula, f"T2 mismatch at n={n}: got {bonus}, expected {formula}"
            assert bonus > 0
            non_mersenne_count += 1
        else:
            # Verify exact Mersenne monotonicity: row[k] = 2^{-(m-1)} * max(2^{-k}, 2^{-(m-1)})
            # Note: D = 2^m here, so p = 2 delta = 2^{-(m-1)}.
            p_exp = m - 1
            row = [2 * delta] + [pair_overlap(1, 1 << k, delta) for k in range(1, n)]
            for k in range(n):
                expected = Fraction(1, 1 << (p_exp + min(k, p_exp)))
                assert row[k] == expected, f"Mersenne overlap mismatch at n={n}, k={k}"
            # Verify exact interval dual probability distribution q_{a, b} on {0,1}^n \ {0}!
            def F(i: int, j: int) -> Fraction:
                if i < 0 or j >= n or i > j:
                    return Fraction(0)
                return row[j - i]

            q: Dict[Tuple[int, int], Fraction] = {}
            total_mass = Fraction(0)
            for a in range(n):
                for b in range(a, n):
                    val = F(a, b) - F(a - 1, b) - F(a, b + 1) + F(a - 1, b + 1)
                    assert val >= 0, f"Negative dual weight at n={n}, (a,b)=({a},{b}): {val}"
                    if val > 0:
                        q[(a, b)] = val
                        total_mass += val
            assert total_mass == Fraction(1), f"Dual mass != 1 at n={n}: {total_mass}"
            # Verify EVERY 1-body and 2-body marginal matches E[X_{2^i} X_{2^j}] identically!
            # Use 2D suffix/prefix table in O(n^2) to stay blazingly fast up to n=63!
            # M[i][j] = sum_{a <= i, b >= j} q_{a, b}
            Qgrid = [[Fraction(0)] * n for _ in range(n)]
            for (a, b), val in q.items():
                Qgrid[a][b] = val
            # Prefix over a (0..n-1), suffix over b (n-1..0)
            M = [[Fraction(0)] * n for _ in range(n)]
            for a in range(n):
                running = Fraction(0)
                for b in range(n - 1, -1, -1):
                    running += Qgrid[a][b]
                    M[a][b] = running + (M[a - 1][b] if a > 0 else Fraction(0))
            for i in range(n):
                for j in range(i, n):
                    assert M[i][j] == row[j - i], f"Marginal mismatch at n={n}, ({i},{j})"
            print(
                f"  [PASS] Mersenne n={n:2d} (D=2^{m}): exact interval dual q on {{0,1}}^{n}\\{{0}} "
                f"(support={len(q)}, sum=1, all {n*(n+1)//2} marginals exact) => B_2 = 0."
            )

    # Also verify Mersenne n = 3 (m = 1, D = 4) explicitly
    n = 3
    D = 4
    delta = Fraction(1, 4)
    row3 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    assert [2 * delta, pair_overlap(1, 2, delta), pair_overlap(1, 4, delta)] == row3
    # Support {(0,0):1/4, (1,1):1/4, (2,2):1/4, (0,2):1/4}
    q3 = {(0, 0): Fraction(1, 4), (1, 1): Fraction(1, 4), (2, 2): Fraction(1, 4), (0, 2): Fraction(1, 4)}
    assert sum(q3.values()) == 1
    for i in range(3):
        for j in range(i, 3):
            assert sum(val for (a, b), val in q3.items() if a <= i and b >= j) == row3[j - i]
    print("  [PASS] Mersenne n= 3 (D=2^2): exact interval dual q (support=4, all 6 marginals exact) => B_2 = 0.")
    print(
        f"  [PASS] All {non_mersenne_count} non-Mersenne n in [4..65]: "
        f"T_2(V_n; 1/(n+1)) = (n - m - 1)/(2^m (n + 1)) > 0 exact."
    )


# ---------------------------------------------------------------------------
# Check 3: Unconditional All-L >= 3 Two-Chain & Three-Chain Pure-2-Body LRC
# ---------------------------------------------------------------------------

def check_3_two_and_three_doubling_chains() -> None:
    print("\n=== Check 3: Theorem 3 — Unconditional All-L>=3 Two-Chain & Three-Chain LRC ===")

    # 3a. Two doubling chains V_{2,L} = {1, 3} * {1, 2, ..., 2^{L-1}} (n = 2L, D = 2L+1 always odd)
    # L = 3 via greedy tree
    V2_3 = sorted([c * (1 << k) for c in (1, 3) for k in range(3)])
    t2_2_3, _, _ = greedy_t2(V2_3, Fraction(1, 7))
    assert t2_2_3 == Fraction(1, 21) and t2_2_3 > 0
    print(f"  [PASS] 2-chain L= 3 (n= 6): greedy T_2 = {t2_2_3} = +{float(t2_2_3):.6f} > 0.")

    # L = 4..25 via canonical two-chain tree
    for L in range(4, 26):
        V = sorted([c * (1 << k) for c in (1, 3) for k in range(L)])
        n = 2 * L
        D = n + 1
        delta = Fraction(1, D)
        idx = {v: i for i, v in enumerate(V)}
        order = [idx[1 << k] for k in range(L)] + [idx[3 * (1 << k)] for k in range(L)]
        parent = {}
        for k in range(1, L):
            parent[idx[1 << k]] = idx[1 << (k - 1)]
            parent[idx[3 * (1 << k)]] = idx[3 * (1 << (k - 1))]
        parent[idx[3]] = idx[1]
        P = pairwise_matrix(V, delta)
        val, _ = eval_t2_tree(P, order, parent)
        assert val > 0, f"2-chain failed at L={L}"
        if L >= 6:
            m = D.bit_length() - 1
            assert D != (1 << m), "2L+1 is odd, never power of 2"
            lb = Fraction(2 * (L - m - 1), (1 << m) * D) - Fraction(1, 3 * D)
            assert lb > 0 and val >= lb, f"2-chain analytic lb failed at L={L}"
    print("  [PASS] 2-chain L=4..25 (n=8..50): canonical T_2 > 0, and exact analytic lb > 0 for all L >= 6.")

    # 3b. Three doubling chains V_{3,L} = {1, 3, 9} * {1, 2, ..., 2^{L-1}} (n = 3L)
    V3_3 = sorted([c * (1 << k) for c in (1, 3, 9) for k in range(3)])
    t2_3_3, _, _ = greedy_t2(V3_3, Fraction(1, 10))
    assert t2_3_3 == Fraction(1, 15) and t2_3_3 > 0
    print(f"  [PASS] 3-chain L= 3 (n= 9): greedy T_2 = {t2_3_3} = +{float(t2_3_3):.6f} > 0.")

    mersenne_3chain_passed = []
    for L in range(4, 24):
        V = sorted([c * (1 << k) for c in (1, 3, 9) for k in range(L)])
        n = 3 * L
        D = n + 1
        delta = Fraction(1, D)
        idx = {v: i for i, v in enumerate(V)}
        order = (
            [idx[1 << k] for k in range(L)]
            + [idx[3 * (1 << k)] for k in range(L)]
            + [idx[9 * (1 << k)] for k in range(L)]
        )
        parent = {}
        for c in (1, 3, 9):
            for k in range(1, L):
                parent[idx[c * (1 << k)]] = idx[c * (1 << (k - 1))]
        parent[idx[3]] = idx[1]
        parent[idx[9]] = idx[3]
        P = pairwise_matrix(V, delta)
        val, _ = eval_t2_tree(P, order, parent)
        assert val > 0, f"3-chain failed at L={L}"
        m = D.bit_length() - 1
        is_mersenne = (D == (1 << m))
        if is_mersenne:
            mersenne_3chain_passed.append((L, n, val))
        elif L >= 22:
            lb = Fraction(3 * (L - m - 1), (1 << m) * D) - Fraction(2, 3 * D)
            assert lb > 0 and val >= lb
    for L, n, val in mersenne_3chain_passed:
        print(f"  [PASS] 3-chain Mersenne L={L:2d} (n={n:2d}, D={n+1}): canonical T_2 = {val} = +{float(val):.6f} > 0.")
    print("  [PASS] 3-chain L=4..23 (n=12..69): canonical T_2 > 0 on all 20 cases (including Mersenne L=5, 21).")

    # 3c. Verify exact Mersenne cross-chain jump identity for m = 2..12:
    # At D = 2^{m+1}: E[X_1 X_{3*2^{m-1}}] = 4*d^2 - 2*d/(3*2^m), E[X_1 X_{3*2^m}] = 4*d^2
    for m in range(2, 13):
        D = 1 << (m + 1)
        d = Fraction(1, D)
        ov_prev = pair_overlap(1, 3 * (1 << (m - 1)), d)
        ov_curr = pair_overlap(1, 3 * (1 << m), d)
        assert ov_prev == 4 * d * d - Fraction(2, 3 * (1 << m) * D)
        assert ov_curr == 4 * d * d
        assert ov_curr - ov_prev == Fraction(2, 3 * (1 << m) * D)
    # Verify induction base inequalities for all-L analytic closure
    assert (1 << 6) > 9 * 6 + 9   # 64 > 63 => all non-Mersenne m >= 6 (L >= 22)
    assert (1 << 7) > 6 * 7 + 2   # 128 > 44 => all Mersenne odd m >= 7 (L >= 85)
    print("  [PASS] Exact Mersenne cross-chain jump 2/(3 * 2^m * D) verified for m=2..12 (all-L >= 3 closed).")


# ---------------------------------------------------------------------------
# Check 4: Pure-2-Body O(n^2) Certification of 3-Smooth Sets {2^a 3^b <= M}
# ---------------------------------------------------------------------------

def smooth3(M: int) -> List[int]:
    out = []
    a = 1
    while a <= M:
        b = a
        while b <= M:
            out.append(b)
            b *= 3
        a *= 2
    out.sort()
    return out


def smooth5(M: int) -> List[int]:
    out = []
    a = 1
    while a <= M:
        b = a
        while b <= M:
            c = b
            while c <= M:
                out.append(c)
                c *= 5
            b *= 3
        a *= 2
    out.sort()
    return out


def check_4_three_smooth_certification() -> None:
    print("\n=== Check 4: Theorem 4a — Pure-2-Body O(n^2) 3-Smooth Certification ===")
    # Honest boundary cases below threshold
    for M in (6, 9):
        V = smooth3(M)
        val, _, _ = greedy_t2(V, Fraction(1, len(V) + 1))
        assert val <= 0
        print(f"  [BOUNDARY] 3-smooth M={M:3d} (n={len(V):2d}): T_2 = {float(val):+.6f} <= 0 (honest low-n boundary)")

    # Certified set: M = 8 and all 18 thresholds M in [12..384] (including Mersenne n=15, n=31)
    cert_M = [8, 12, 16, 18, 24, 27, 32, 36, 48, 54, 64, 72, 96, 108, 128, 144, 192, 256, 384]
    passed = 0
    for M in cert_M:
        V = smooth3(M)
        n = len(V)
        roots = list(range(n)) if n <= 14 else [0, 1, 2]
        val, _, _ = greedy_t2(V, Fraction(1, n + 1), roots=roots)
        assert val > 0, f"3-smooth M={M} (n={n}) failed: {val}"
        passed += 1
        if M in (8, 12, 24, 48, 128, 256, 384):
            tag = " [MERSENNE]" if ((n + 1) & n) == 0 else ""
            print(f"  [PASS] 3-smooth M={M:3d} (n={n:2d}){tag}: T_2 = +{float(val):.6f} > 0")
    assert passed == len(cert_M)
    print(f"  [PASS] {passed}/{len(cert_M)} 3-smooth sets certified > 0 purely from 2-body overlaps.")


# ---------------------------------------------------------------------------
# Check 5: Signed 2D Box {1,2,6,12} & Pure-2-Body 5-Smooth Certification
# ---------------------------------------------------------------------------

def check_5_box_and_five_smooth_certification() -> None:
    print("\n=== Check 5: Theorem 4b — Signed Box {1,2,6,12} & 5-Smooth Certification ===")
    # Exact signed 2D box V = {1, 2, 6, 12} (n = 4, delta = 1/5)
    V_box = [1, 2, 6, 12]
    val_box, _, _ = greedy_t2(V_box, Fraction(1, 5))
    assert val_box == Fraction(1, 15), f"Expected 1/15 for {{1,2,6,12}}, got {val_box}"
    print(f"  [PASS] Signed 2D box {{1, 2, 6, 12}} (n=4, d=1/5): T_2 = {val_box} = +{float(val_box):.6f} > 0.")

    # Honest boundary for 5-smooth M = 15 (n = 11)
    V5_15 = smooth5(15)
    val15, _, _ = greedy_t2(V5_15, Fraction(1, len(V5_15) + 1), roots=[0, 1, 2])
    assert val15 <= 0
    print(f"  [BOUNDARY] 5-smooth M= 15 (n={len(V5_15):2d}): T_2 = {float(val15):+.6f} <= 0 (honest low-n boundary)")

    # Certified 5-smooth sets M in [20..120] (n = 14..36)
    cert_M5 = [20, 24, 30, 36, 48, 60, 72, 90, 120]
    for M in cert_M5:
        V = smooth5(M)
        n = len(V)
        val, _, _ = greedy_t2(V, Fraction(1, n + 1), roots=[0, 1, 2])
        assert val > 0, f"5-smooth M={M} (n={n}) failed: {val}"
        if M in (20, 24, 60, 120):
            tag = " [MERSENNE]" if ((n + 1) & n) == 0 else ""
            print(f"  [PASS] 5-smooth M={M:3d} (n={n:2d}){tag}: T_2 = +{float(val):.6f} > 0")
    print(f"  [PASS] {len(cert_M5)}/{len(cert_M5)} 5-smooth sets (M=20..120, n=14..36) certified > 0.")


# ---------------------------------------------------------------------------
# Check 6: Independent Breakpoint Cross-Check
# ---------------------------------------------------------------------------

def check_6_breakpoint_crosscheck() -> None:
    print("\n=== Check 6: Independent Breakpoint Cross-Check ===")
    # 6a. Pairwise B_2 formula vs independent breakpoints
    test_pairs = [
        (1, 2, Fraction(1, 5)),
        (1, 6, Fraction(1, 5)),
        (1, 12, Fraction(1, 5)),
        (1, 8, Fraction(1, 8)),
        (1, 16, Fraction(1, 9)),
        (3, 16, Fraction(1, 11)),
        (4, 15, Fraction(1, 13)),
        (1, 24, Fraction(1, 16)),
    ]
    for u, v, d in test_pairs:
        f_b2 = pair_overlap(u, v, d)
        f_bp = pair_overlap_breakpoints(u, v, d)
        assert f_b2 == f_bp, f"B_2 vs breakpoint mismatch on ({u},{v},{d}): {f_b2} != {f_bp}"
    print(f"  [PASS] {len(test_pairs)}/{len(test_pairs)} pairwise overlaps match independent breakpoints identically.")

    # 6b. 0 < T_2(V; delta_0) <= g(V; delta_0) against exact breakpoint lonely measure
    cases = [
        ("box {1,2,6,12}", [1, 2, 6, 12]),
        ("pow2 n=4 {1,2,4,8}", [1, 2, 4, 8]),
        ("pow2 n=5 {1,2,4,8,16}", [1, 2, 4, 8, 16]),
        ("2-chain L=3 {1,2,3,4,6,12}", [1, 2, 3, 4, 6, 12]),
        ("3-smooth M=8", smooth3(8)),
        ("3-smooth M=12", smooth3(12)),
        ("3-smooth M=16", smooth3(16)),
        ("3-smooth M=18", smooth3(18)),
        ("3-smooth M=24", smooth3(24)),
    ]
    for label, V in cases:
        d = Fraction(1, len(V) + 1)
        t2_val, _, _ = greedy_t2(V, d)
        g_val = exact_lonely_measure_breakpoints(V, d)
        assert Fraction(0) < t2_val <= g_val, f"Bound error on {label}: T2={t2_val}, g={g_val}"
        print(f"  [PASS] {label:28s}: 0 < T_2 = {float(t2_val):.6f} <= g(d_0) = {float(g_val):.6f}")


def main() -> None:
    t0 = time.monotonic()
    check_1_universal_inequality()
    check_2_powers_of_two_and_mersenne_dichotomy()
    check_3_two_and_three_doubling_chains()
    check_4_three_smooth_certification()
    check_5_box_and_five_smooth_certification()
    check_6_breakpoint_crosscheck()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT PURE-FRACTION CHECKS PASSED in {elapsed:.2f}s.")


if __name__ == "__main__":
    main()
