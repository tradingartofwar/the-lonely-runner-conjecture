#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #52:
Latent-Torus T^D Unwrapping Theorem for D-Dimensional Generalized Arithmetic
Progressions (D-GAPs), Bezout Phase-Locked Exact Degree-6 Contraction up to
n = 104 Runners at Full LRC delta_0 = 1/(n+1), Wide L_1-Class Farey Bands,
and 3D-GAP (Latent T^3) Exact Verification.

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import math
import time
from fractions import Fraction


# ---------------------------------------------------------------------------
# Pure-Fraction Stripping, Window D_{2d+2}^{loc}, and Exact Window Sweep
# ---------------------------------------------------------------------------

def stripped_q_map(V: list[int]) -> dict[int, set[int]]:
    """Concentric Type-I stripping: reduced denominator q survives on v_min(q)."""
    best_v_for_q: dict[int, int] = {}
    for v in sorted(V):
        d = 1
        while d * d <= v:
            if v % d == 0:
                if d not in best_v_for_q:
                    best_v_for_q[d] = v
                q2 = v // d
                if q2 not in best_v_for_q:
                    best_v_for_q[q2] = v
            d += 1
    v_qs: dict[int, set[int]] = {}
    for q, v in best_v_for_q.items():
        v_qs.setdefault(v, set()).add(q)
    return v_qs


def psi_int(m: int, order: int) -> int:
    if m <= 1:
        return 0
    if order == 0:
        return m - 1
    c2 = m * (m - 1) // 2
    c3 = c2 * (m - 2) // 3
    c4 = c3 * (m - 3) // 4
    if order == 4:
        return c2 - c3 + c4
    c5 = c4 * (m - 4) // 5
    c6 = c5 * (m - 5) // 6
    if order == 6:
        return c2 - c3 + c4 - c5 + c6
    raise ValueError(f"Unsupported order {order}")


def is_window_disjoint_exact(V_slow: list[int], J: tuple[Fraction, Fraction], d0: Fraction) -> bool:
    L, R = J
    for v in V_slow:
        r = d0 / v
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            c = Fraction(a, v)
            if c + r > L and c - r < R:
                return False
    return True


def eval_window_exact(
    v_qs: dict[int, set[int]],
    J: tuple[Fraction, Fraction],
    d0: Fraction,
    s: Fraction,
    orders: tuple[int, ...] = (0, 6),
) -> tuple[dict[int, Fraction], int, Fraction]:
    L, R = J
    iv: list[tuple[Fraction, Fraction, Fraction]] = []
    K_L, K_R = L, R
    for v, qs in v_qs.items():
        r0 = d0 / v
        rs = s * r0
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            if (v // math.gcd(a, v)) not in qs:
                continue
            c = Fraction(a, v)
            if c + r0 > L and c - r0 < R:
                iv.append((c, r0, rs))
                if c - rs < K_L:
                    K_L = c - rs
                if c + rs > K_R:
                    K_R = c + rs
    W_s = (L - K_L) + (K_R - R)
    K_len = K_R - K_L
    if not iv:
        return {o: R - L for o in orders}, 0, Fraction(0)

    def sweep(use_s: bool) -> tuple[dict[int, Fraction], int]:
        ev: list[tuple[Fraction, int]] = []
        for c, r0, rs in iv:
            rad = rs if use_s else r0
            ev.append((c - rad, 1))
            ev.append((c + rad, -1))
        ev.sort()
        cur = 0
        max_m = 0
        tots = {o: Fraction(0) for o in orders}
        for i in range(len(ev) - 1):
            cur += ev[i][1]
            if cur > max_m:
                max_m = cur
            dx = ev[i + 1][0] - ev[i][0]
            if dx > 0 and cur >= 2:
                for o in orders:
                    tots[o] += dx * psi_int(cur, o)
        return tots, max_m

    p0, _ = sweep(False)
    ps, max_m_s = sweep(True)
    lbs = {o: ((s - 1) * K_len - (ps[o] - s * p0[o])) / s - W_s for o in orders}
    return lbs, max_m_s, W_s


def exact_lonely_measure_window(V: list[int], J: tuple[Fraction, Fraction], d0: Fraction) -> Fraction:
    L, R = J
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = d0 / v
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            c = Fraction(a, v)
            lo = c - r if c - r > L else L
            hi = c + r if c + r < R else R
            if hi > lo:
                segs.append((lo, hi))
    if not segs:
        return R - L
    segs.sort()
    cov = Fraction(0)
    cl, cr = segs[0]
    for l, r in segs[1:]:
        if l <= cr:
            if r > cr:
                cr = r
        else:
            cov += cr - cl
            cl, cr = l, r
    cov += cr - cl
    return (R - L) - cov


def delta_min_exact(thetas: list[Fraction], Ls: list[int]) -> Fraction:
    """Exact D-dimensional nested cyclic spacing Delta_min(t) from Theorem 1."""
    D = len(thetas)
    gaps: list[Fraction] = [thetas[-1]]
    for k in range(1, D):
        tail = sum((Ls[j] - 1) * thetas[j] for j in range(k, D))
        gaps.append(thetas[k - 1] - tail)
    wrap = Fraction(1) - sum((Ls[j] - 1) * thetas[j] for j in range(D))
    gaps.append(wrap)
    return min(gaps)


# ---------------------------------------------------------------------------
# Six Exact Pure-Fraction Checks
# ---------------------------------------------------------------------------

def check_1_origin_window_failure_on_2d_gaps() -> None:
    print("[Check 1] Honest failure of PR #49/#51 origin inset (2d0, 5d0) on high-step 2D-GAP fast clusters")
    cases = [
        ("G1 1+{1000+7a+29b, 5x6} (n=31)", [1], 1000, 7, 29, 5, 6),
        ("G2 {1..3}+{1000+7a+29b, 5x6} (n=33)", [1, 2, 3], 1000, 7, 29, 5, 6),
        ("G3 1+{2000+11a+47b, 6x6} (n=37)", [1], 2000, 11, 47, 6, 6),
        ("G4 {1..4}+{2000+13a+53b, 6x6} (n=40)", [1, 2, 3, 4], 2000, 13, 53, 6, 6),
        ("G5 1+{5000+17a+71b, 7x6} (n=43)", [1], 5000, 17, 71, 7, 6),
    ]
    s = Fraction(5, 4)
    for name, V_slow, M, d1, d2, L1, L2 in cases:
        V_fast = sorted({M + d1 * a + d2 * b for a in range(L1) for b in range(L2)})
        V = sorted(set(V_slow + V_fast))
        n = len(V)
        d0 = Fraction(1, n + 1)
        lbs, mm, _ = eval_window_exact(stripped_q_map(V), (2 * d0, 5 * d0), d0, s, orders=(6,))
        assert lbs[6] < 0, f"Expected origin failure on {name}, got {float(lbs[6])}"
        print(f"  {name:38s}: origin (2d0,5d0) D6_loc = {float(lbs[6]):+.5f} < 0 (maxM={mm})")
    print("  PASS\n")


def check_2_wide_l1_class_farey_bands() -> None:
    print("[Check 2] Theorem 3: Wide L_1-Class Farey Band on all 7 L_1 <= 6 2D-GAPs (maxM <= L_1 <= 6, D6==exact)")
    cases = [
        ("G1 1+{1000+7a+29b, 5x6} (n=31)", [1], 1000, 7, 29, 5, 6),
        ("G2 {1..3}+{1000+7a+29b, 5x6} (n=33)", [1, 2, 3], 1000, 7, 29, 5, 6),
        ("G3 1+{2000+11a+47b, 6x6} (n=37)", [1], 2000, 11, 47, 6, 6),
        ("G4 {1..4}+{2000+13a+53b, 6x6} (n=40)", [1, 2, 3, 4], 2000, 13, 53, 6, 6),
        ("G6 {1..5}+{3000+5a+37b, 5x7} (n=40)", [1, 2, 3, 4, 5], 3000, 5, 37, 5, 7),
        ("G7 1+{1000+1a+101b, 5x6} (n=31)", [1], 1000, 1, 101, 5, 6),
        ("G8 {1..3}+{1000+3a+31b, 5x6} (n=33)", [1, 2, 3], 1000, 3, 31, 5, 6),
    ]
    s = Fraction(5, 4)
    for name, V_slow, M, d1, d2, L1, L2 in cases:
        V_fast = sorted({M + d1 * a + d2 * b for a in range(L1) for b in range(L2)})
        V = sorted(set(V_slow + V_fast))
        n = len(V)
        d0 = Fraction(1, n + 1)
        assert math.gcd(d1, d2) == 1 and L1 <= 6
        r = d2 // L1
        p = (r * pow(d1, -1, d2)) % d2
        tau_lo = (2 * s * d0) / d2
        tau_hi = (Fraction(1) - 2 * s * d0) / ((L2 - 1) * d2)
        J = (Fraction(p, d2) + tau_lo + (2 * s * d0) / M, Fraction(p, d2) + tau_hi - (2 * s * d0) / M)
        assert J[1] > J[0]
        assert is_window_disjoint_exact(V_slow, J, d0), f"Disjointness failed on {name}"
        lbs, mm, _ = eval_window_exact(stripped_q_map(V_fast), J, d0, s, orders=(0, 6))
        assert mm <= L1 <= 6, f"Expected maxM <= {L1} on {name}, got {mm}"
        assert lbs[6] == lbs[0], f"Exactness mismatch on {name}"
        assert lbs[6] > 0, f"Expected D6_loc > 0 on {name}, got {float(lbs[6])}"
        g_win = exact_lonely_measure_window(V, J, d0)
        assert lbs[6] <= g_win
        print(
            f"  {name:38s}: p/d2={p:2d}/{d2:3d}, maxM={mm}<={L1} | "
            f"D6==exact={float(lbs[6]):+.6f} <= g_win={float(g_win):.6f}"
        )
    print("  PASS\n")


def check_3_bezout_huge_2d_gaps_to_n104() -> None:
    print("[Check 3] Theorem 2: Bezout Phase-Locked Exact D6_loc on Huge L_1 > 6 2D-GAPs up to n = 104 at Full LRC!")
    cases = [
        ("H1 1+{5000+17a+71b, 7x6} (n=43)", [1], 5000, 17, 71, 7, 6),
        ("H2 {1..3}+{10000+19a+83b, 8x8} (n=67)", [1, 2, 3], 10000, 19, 83, 8, 8),
        ("H3 1+{20000+23a+101b, 10x10} (n=101)", [1], 20000, 23, 101, 10, 10),
        ("H4 {1..4}+{30000+11a+107b, 10x10} (n=104)", [1, 2, 3, 4], 30000, 11, 107, 10, 10),
    ]
    s = Fraction(5, 4)
    for name, V_slow, M, d1, d2, L1, L2 in cases:
        V_fast = sorted({M + d1 * a + d2 * b for a in range(L1) for b in range(L2)})
        V = sorted(set(V_slow + V_fast))
        n = len(V)
        d0 = Fraction(1, n + 1)
        assert math.gcd(d1, d2) == 1 and L1 > 6
        r = d2 // L1
        p = (r * pow(d1, -1, d2)) % d2
        tau_lo = (s * d0) / (3 * d2)
        tau_hi = (Fraction(r, d2) - (s * d0) / 3) / (d1 + (L2 - 1) * d2)
        # Verify Theorem 1 Delta_min >= s*d0/3 at BOTH endpoints tau_lo and tau_hi!
        for tau_ep in (tau_lo, tau_hi):
            th1 = Fraction(r, d2) - d1 * tau_ep
            th2 = d2 * tau_ep
            dm = delta_min_exact([th1, th2], [L1, L2])
            assert dm >= (s * d0) / 3, f"Delta_min bound failed on {name}"
        J = (Fraction(p, d2) - tau_hi + (2 * s * d0) / M, Fraction(p, d2) - tau_lo - (2 * s * d0) / M)
        assert J[1] > J[0]
        assert is_window_disjoint_exact(V_slow, J, d0), f"Disjointness failed on {name}"
        lbs, mm, _ = eval_window_exact(stripped_q_map(V_fast), J, d0, s, orders=(0, 6))
        assert mm <= 6, f"Expected maxM <= 6 on {name}, got {mm}"
        assert lbs[6] == lbs[0], f"Exactness mismatch on {name}"
        assert lbs[6] > 0, f"Expected D6_loc > 0 on {name}, got {float(lbs[6])}"
        g_win = exact_lonely_measure_window(V, J, d0)
        assert lbs[6] <= g_win
        print(
            f"  {name:42s}: p/d2={p:3d}/{d2:3d}, maxM={mm}<=6 | "
            f"D6==exact={float(lbs[6]):+.7f} <= g_win={float(g_win):.7f}"
        )
    print("  PASS\n")


def check_4_3d_gap_latent_t3_exact() -> None:
    print("[Check 4] Theorem 1: 3D-GAP (Latent T^3) Exact Unwrapping on 1 + {20000 + 3a + 19b + 89c : 3x3x4} (n=37)")
    V_slow = [1]
    M = 20000
    d1, d2, d3 = 3, 19, 89
    L1, L2, L3 = 3, 3, 4
    V_fast = sorted({M + d1 * a + d2 * b + d3 * c for a in range(L1) for b in range(L2) for c in range(L3)})
    V = sorted(set(V_slow + V_fast))
    n = len(V)
    assert n == 37
    d0 = Fraction(1, n + 1)
    s = Fraction(5, 4)
    p = 9
    # Verify exact signed residues mod 89: 9*3 = 27 (sign +1), 9*19 = 171 = 2*89 - 7 (sign -1 -> rr2 = 7)!
    assert (p * d1) % d3 == 27
    assert (-p * d2) % d3 == 7
    # At t = p/d3 - tau:
    #   sigma_1 = +1 => theta_1(tau) = 27/89 - 3*tau
    #   sigma_2 = -1 => theta_2(tau) = 7/89 + 19*tau  (wait: (-1)*(19*(p/89 - tau)) = -19p/89 + 19*tau = 7/89 + 19*tau!)
    #   sigma_3 = -1 => theta_3(tau) = 89*tau
    tau_lo = (s * d0) / (3 * d3)
    tau_hi = (Fraction(7, 89) - (s * d0) / 3) / (19 + (L3 - 1) * d3)
    # Verify exact 3D carry-gap condition Delta_min(t) >= s*d0/3 at BOTH endpoints!
    for tau_ep in (tau_lo, tau_hi):
        th1 = Fraction(27, 89) - d1 * tau_ep
        th2 = Fraction(7, 89) + d2 * tau_ep
        th3 = d3 * tau_ep
        dm = delta_min_exact([th1, th2, th3], [L1, L2, L3])
        assert dm >= (s * d0) / 3, f"3D Delta_min failed at tau={float(tau_ep)}: {float(dm)}"
    J = (Fraction(p, d3) - tau_hi + (2 * s * d0) / M, Fraction(p, d3) - tau_lo - (2 * s * d0) / M)
    assert J[1] > J[0] and is_window_disjoint_exact(V_slow, J, d0)
    lbs, mm, _ = eval_window_exact(stripped_q_map(V_fast), J, d0, s, orders=(0, 4, 6))
    assert mm <= 4, f"Expected maxM <= 4 on 3D-GAP, got {mm}"
    assert lbs[4] == lbs[6] == lbs[0] > 0
    g_win = exact_lonely_measure_window(V, J, d0)
    assert lbs[4] <= g_win
    print(
        f"  3D-GAP (n=37, 3x3x4): p/d3=9/89, Delta_min >= s*d0/3 verified | "
        f"maxM={mm}<=4, D4==D6==exact={float(lbs[4]):+.7f} <= g_win={float(g_win):.7f}"
    )
    print("  PASS\n")


def check_5_disjointness_criterion() -> None:
    print("[Check 5] Exact verification of Theorem 2 slow-set disjointness criteria (exact phase-distance & uniform S < d2 <= n)")
    s = Fraction(5, 4)
    cases = [
        ("H1 (S=1, d2=71, n=43)", 1, 17, 71, 7, 6, 43),
        ("H2 (S=3, d2=83, n=67)", 3, 19, 83, 8, 8, 67),
        ("H3 (S=1, d2=101, n=101)", 1, 23, 101, 10, 10, 101),
        ("H4 (S=4, d2=107, n=104)", 4, 11, 107, 10, 10, 104),
        ("G2 (S=3, d2=29, n=33)", 3, 7, 29, 5, 6, 33),
        ("G4 (S=4, d2=53, n=40)", 4, 13, 53, 6, 6, 40),
        ("G6 (S=5, d2=37, n=40)", 5, 5, 37, 5, 7, 40),
        ("U1 (S=3, d2=23, n=38)", 3, 5, 23, 5, 7, 38),
    ]
    for name, S, d1, d2, L1, L2, n in cases:
        d0 = Fraction(1, n + 1)
        r = d2 // L1
        p = (r * pow(d1, -1, d2)) % d2
        assert S < d2 and math.gcd(p, d2) == 1
        tau_hi = (Fraction(r, d2) - (s * d0) / 3) / (d1 + (L2 - 1) * d2)
        # Exact phase-distance safe radius from p/d2 to union_{v=1}^S B(v; d0):
        exact_rad = min(
            (min(Fraction((v * p) % d2, d2), Fraction((-v * p) % d2, d2)) - d0) / v
            for v in range(1, S + 1)
        )
        assert tau_hi <= exact_rad, f"Exact safe radius failed on {name}: {float(tau_hi)} > {float(exact_rad)}"
        unif_str = "n/a"
        if n + 1 - d2 >= 2 * S:
            unif_rad = (Fraction(1, d2) - d0) / S
            assert tau_hi <= unif_rad <= exact_rad, f"Uniform bound failed on {name}: {float(tau_hi)} vs {float(unif_rad)}"
            unif_str = f"{float(unif_rad):.6f}"
        print(f"  {name:26s}: tau_hi={float(tau_hi):.6f} <= exact_rad={float(exact_rad):.6f} (unif={unif_str})")
    print("  PASS\n")


def check_6_honest_small_m_boundary_and_recovery() -> None:
    print("[Check 6] Honest small-M wing boundary of narrow Bezout band on G1 (M=1000) & immediate recoveries")
    V_slow = [1]
    d1, d2, L1, L2 = 7, 29, 5, 6
    s = Fraction(5, 4)
    # 6a. M = 1000: narrow Bezout band keeps maxM = 5 <= 6 and D6 == exact, but wing penalty dominates!
    M1 = 1000
    V_fast1 = sorted({M1 + d1 * a + d2 * b for a in range(L1) for b in range(L2)})
    n = 1 + len(V_fast1)
    d0 = Fraction(1, n + 1)
    r = d2 // L1
    p = (r * pow(d1, -1, d2)) % d2
    tau_lo = (s * d0) / (3 * d2)
    tau_hi = (Fraction(r, d2) - (s * d0) / 3) / (d1 + (L2 - 1) * d2)
    J_bez = (Fraction(p, d2) - tau_hi + (2 * s * d0) / M1, Fraction(p, d2) - tau_lo - (2 * s * d0) / M1)
    lbs_bez, mm_bez, ws_bez = eval_window_exact(stripped_q_map(V_fast1), J_bez, d0, s, orders=(0, 6))
    assert mm_bez <= 6 and lbs_bez[6] == lbs_bez[0] < 0
    # Immediate recovery 1: Wide L_1-class band at same M = 1000!
    J_wide = (
        Fraction(p, d2) + (2 * s * d0) / d2 + (2 * s * d0) / M1,
        Fraction(p, d2) + (Fraction(1) - 2 * s * d0) / ((L2 - 1) * d2) - (2 * s * d0) / M1,
    )
    lbs_wide, mm_wide, _ = eval_window_exact(stripped_q_map(V_fast1), J_wide, d0, s, orders=(0, 6))
    assert mm_wide <= 5 and lbs_wide[6] == lbs_wide[0] > 0
    # Immediate recovery 2: Narrow Bezout band itself turns positive once M = 5000!
    M2 = 5000
    V_fast2 = sorted({M2 + d1 * a + d2 * b for a in range(L1) for b in range(L2)})
    J_bez2 = (Fraction(p, d2) - tau_hi + (2 * s * d0) / M2, Fraction(p, d2) - tau_lo - (2 * s * d0) / M2)
    lbs_bez2, mm_bez2, ws_bez2 = eval_window_exact(stripped_q_map(V_fast2), J_bez2, d0, s, orders=(0, 6))
    assert mm_bez2 <= 6 and lbs_bez2[6] == lbs_bez2[0] > 0
    print(
        f"  G1 (M=1000) narrow Bezout: maxM={mm_bez}<=6, D6==exact={float(lbs_bez[6]):+.6f} (wing W_s={float(ws_bez):.6f})"
    )
    print(
        f"  G1 (M=1000) wide L_1-band: maxM={mm_wide}<=5, D6==exact={float(lbs_wide[6]):+.6f} > 0 (recovered at M=1000!)"
    )
    print(
        f"  G1 (M=5000) narrow Bezout: maxM={mm_bez2}<=6, D6==exact={float(lbs_bez2[6]):+.6f} > 0 (wing W_s={float(ws_bez2):.6f})"
    )
    print("  PASS\n")


def main() -> None:
    t0 = time.time()
    check_1_origin_window_failure_on_2d_gaps()
    check_2_wide_l1_class_farey_bands()
    check_3_bezout_huge_2d_gaps_to_n104()
    check_4_3d_gap_latent_t3_exact()
    check_5_disjointness_criterion()
    check_6_honest_small_m_boundary_and_recovery()
    print(f"ALL 6 PURE-FRACTION CHECKS PASSED in {time.time() - t0:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
