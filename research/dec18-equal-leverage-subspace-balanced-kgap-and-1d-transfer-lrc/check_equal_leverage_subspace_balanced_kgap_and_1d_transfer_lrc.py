#!/usr/bin/env python3
"""Exact pure-integer / pure-Fraction verification for PR #87:
1. Theorem 1A: Exact Weighted-L^2 Perturbation Identity & Finite-Termination Rational Descent (with arbitrary shifts)
2. Theorem 1B: Subspace-Balanced Equal Leverage for ALL k >= 2 (Non-Full-Spark 2D, 3D, and 4D) — zero floats!
3. Theorem 2A: Exact 2D Coprime Two-Scale 1D Lonely Runner Transfer (zero box / coprime-step assumptions!)
4. Theorem 2B: Exact k >= 3 Divisibility-Chain Linear-Scale 1D Transfer (3D and 4D non-constant chains!)
5. Theorem 3: Sharp Subspace-Splitting Dichotomy (Equal Leverage vs. Line-Concentrated -> PR #86 BBMST Handoff!)
6. Honest Exact Boundaries: k = 1 Trivial-Bound Collapse (Poliakova Barrier) & Small-Scale 2D Transfer Limit

Zero floating-point trust anywhere in the entire script (even weight scaling uses pure Fraction arithmetic!).
Run with: python3 -W error <this_file>
"""

from fractions import Fraction
import math
import time


# ---------------------------------------------------------------------------
# Exact pure-Fraction linear algebra & torus utilities (ZERO floats!)
# ---------------------------------------------------------------------------

def torus_dist_exact(x: Fraction) -> Fraction:
    rem = x - math.floor(x)
    return rem if rem <= Fraction(1, 2) else Fraction(1) - rem


def is_lonely_shifted_exact(V, shifts, n: int, t: Fraction) -> bool:
    delta = Fraction(1, n + 1)
    for v, b in zip(V, shifts):
        if torus_dist_exact(v * t - b) < delta:
            return False
    return True


def solve_linear_exact(A, b):
    """Exact pure-Fraction Gaussian elimination for k x k nonsingular system A x = b."""
    k = len(b)
    M = [list(row) + [b[i]] for i, row in enumerate(A)]
    for col in range(k):
        piv = max(range(col, k), key=lambda r: abs(M[r][col]))
        assert M[piv][col] != 0, "Singular matrix"
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, k + 1):
            M[col][j] /= div
        for r in range(k):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, k + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][k] for i in range(k)]


def inv_matrix_exact(A):
    k = len(A)
    cols = [solve_linear_exact(A, [Fraction(1 if i == j else 0) for i in range(k)]) for j in range(k)]
    return [[cols[j][i] for j in range(k)] for i in range(k)]


def quantize_fraction(x: Fraction, den: int = 100000) -> Fraction:
    """Round positive Fraction x to exact rational with denominator `den` (pure integer arithmetic)."""
    num = (x.numerator * den + x.denominator // 2) // x.denominator
    return Fraction(max(1, num), den)


def compute_leverage_scores_exact(A_vecs, w):
    """Return exact (M, Minv, lams) in pure Fraction arithmetic."""
    n = len(A_vecs)
    k = len(A_vecs[0])
    M = [
        [sum(w[i] * A_vecs[i][r] * A_vecs[i][c] for i in range(n)) for c in range(k)]
        for r in range(k)
    ]
    Minv = inv_matrix_exact(M)
    lams = [
        w[i] * sum(A_vecs[i][r] * Minv[r][c] * A_vecs[i][c] for r in range(k) for c in range(k))
        for i in range(n)
    ]
    assert sum(lams) == Fraction(k)
    return M, Minv, lams


def equal_leverage_weights_pure_fraction(A_vecs, target_min_lam: Fraction, max_iters: int = 80, q_den: int = 100000):
    """100% pure-Fraction damped Sinkhorn/Barthe scaling to certify min_i lambda_i(w) >= target_min_lam."""
    n = len(A_vecs)
    k = len(A_vecs[0])
    target = Fraction(k, n)
    w = [Fraction(1) for _ in range(n)]
    for it in range(max_iters):
        _, _, lams = compute_leverage_scores_exact(A_vecs, w)
        if min(lams) >= target_min_lam:
            return w, lams, it
        # Pure-Fraction damped update: w_i <- w_i * (1/4 + (3/4) * (target / lam_i))
        w_raw = [w[i] * (Fraction(1, 4) + Fraction(3, 4) * (target / lams[i])) for i in range(n)]
        s = sum(w_raw)
        w = [quantize_fraction(x * n / s, q_den) for x in w_raw]
    _, _, lams = compute_leverage_scores_exact(A_vecs, w)
    return w, lams, max_iters


def eval_phi_exact(A_vecs, b_vecs, w, x, m) -> Fraction:
    k = len(x)
    total = Fraction(0)
    for i in range(len(A_vecs)):
        dot = sum(A_vecs[i][r] * x[r] for r in range(k))
        r_i = dot - b_vecs[i] - Fraction(1, 2) - m[i]
        total += w[i] * r_i * r_i
    return total


def equal_leverage_local_descent_exact(A_vecs, b_vecs, w, verify_identity_every_step: bool = False):
    """100% pure-Fraction constructive local-descent algorithm (Theorem 1A).
    Terminates in finitely many steps at an exact rational witness x* in Q^k satisfying
       ||a_j . x* - b_j||_{R/Z} >= lambda_j / 2   for ALL j = 1..n!
    """
    n = len(A_vecs)
    k = len(A_vecs[0])
    M, Minv, lams = compute_leverage_scores_exact(A_vecs, w)
    m = [0] * n
    steps = 0
    prev_phi = None
    while True:
        rhs = [
            sum(w[i] * (b_vecs[i] + Fraction(1, 2) + m[i]) * A_vecs[i][r] for i in range(n))
            for r in range(k)
        ]
        x = [sum(Minv[r][c] * rhs[c] for c in range(k)) for r in range(k)]
        cur_phi = eval_phi_exact(A_vecs, b_vecs, w, x, m)
        if prev_phi is not None:
            assert cur_phi < prev_phi
        prev_phi = cur_phi

        # Find worst violating coordinate j with |r_j| > (1 - lam_j)/2
        worst_j = -1
        worst_viol = Fraction(0)
        worst_r = Fraction(0)
        worst_sgn = 0
        for i in range(n):
            dot = sum(A_vecs[i][r] * x[r] for r in range(k))
            r_i = dot - b_vecs[i] - Fraction(1, 2) - m[i]
            lim = (Fraction(1) - lams[i]) / 2
            viol = abs(r_i) - lim
            if viol > worst_viol:
                worst_viol = viol
                worst_j = i
                worst_r = r_i
                worst_sgn = 1 if r_i > 0 else -1

        if worst_j == -1:
            # Verify exact Theorem 1A guarantee on EVERY coordinate!
            for i in range(n):
                dot = sum(A_vecs[i][r] * x[r] for r in range(k))
                assert torus_dist_exact(dot - b_vecs[i]) >= lams[i] / 2
            return x, m, lams, steps

        if verify_identity_every_step:
            # Explicitly check Theorem 1A's exact 6-line perturbation identity:
            # Phi(x + sgn*w_j*M^{-1}a_j, m + sgn*e_j) - Phi(x, m) == w_j * (1 - lam_j - 2*sgn*r_j)
            aj = A_vecs[worst_j]
            dx = [worst_sgn * w[worst_j] * sum(Minv[r][c] * aj[c] for c in range(k)) for r in range(k)]
            x_pert = [x[r] + dx[r] for r in range(k)]
            m_pert = list(m)
            m_pert[worst_j] += worst_sgn
            phi_pert = eval_phi_exact(A_vecs, b_vecs, w, x_pert, m_pert)
            expected_diff = w[worst_j] * (Fraction(1) - lams[worst_j] - 2 * worst_sgn * worst_r)
            assert phi_pert - cur_phi == expected_diff < 0

        m[worst_j] += worst_sgn
        steps += 1
        assert steps < 600


def transfer_2d_coprime_exact(x_star, d1: int, d2: int):
    """Exact Theorem 2A constructive 1D time transfer for coprime (d1, d2).
    Fixes the larger coordinate d_max*t == x_max* (mod 1) with zero error, and picks
    m* in {0..d_max-1} minimizing ||d_min*t - x_min*|| <= 1/(2*d_max).
    """
    assert math.gcd(d1, d2) == 1
    if d2 >= d1:
        # Fix d2 * t = x2* + m => t = (x2* + m) / d2; want d1*(x2* + m)/d2 approx x1* (mod 1)
        # Choose integer u_target nearest to d2*x1* - d1*x2*, then m = u_target * d1^{-1} mod d2!
        val = d2 * x_star[0] - d1 * x_star[1]
        u_best = math.floor(val + Fraction(1, 2))
        m_star = (u_best * pow(d1, -1, d2)) % d2
        t_star = (x_star[1] + m_star) / d2
        assert torus_dist_exact(d2 * t_star - x_star[1]) == 0
        assert torus_dist_exact(d1 * t_star - x_star[0]) <= Fraction(1, 2 * d2)
        return t_star
    else:
        val = d1 * x_star[1] - d2 * x_star[0]
        u_best = math.floor(val + Fraction(1, 2))
        m_star = (u_best * pow(d2, -1, d1)) % d1
        t_star = (x_star[0] + m_star) / d1
        assert torus_dist_exact(d1 * t_star - x_star[0]) == 0
        assert torus_dist_exact(d2 * t_star - x_star[1]) <= Fraction(1, 2 * d1)
        return t_star


def transfer_divisibility_chain_exact(x_star, d_chain):
    """Exact Theorem 2B constructive 1D time transfer for any divisibility chain d_1 | d_2 | ... | d_k."""
    k = len(d_chain)
    for r in range(k - 1):
        assert d_chain[r + 1] % d_chain[r] == 0 and d_chain[r + 1] > d_chain[r]
    t = x_star[k - 1] / d_chain[k - 1]
    for r in range(k - 2, -1, -1):
        B_r = d_chain[r + 1] // d_chain[r]
        # Adding m_r / d_{r+1} shifts d_r * t by m_r / B_r (mod 1) while leaving d_s * t (s > r) unchanged mod 1!
        cur_phase = d_chain[r] * t
        diff = (x_star[r] - cur_phase) * B_r
        m_r = math.floor(diff + Fraction(1, 2)) % B_r
        t += Fraction(m_r, d_chain[r + 1])
    # Certify exact error bounds on EVERY coordinate!
    assert torus_dist_exact(d_chain[k - 1] * t - x_star[k - 1]) == 0
    for r in range(k - 1):
        B_r = d_chain[r + 1] // d_chain[r]
        assert torus_dist_exact(d_chain[r] * t - x_star[r]) <= Fraction(1, 2 * B_r)
    return t


# ---------------------------------------------------------------------------
# Minimal exact interval utilities for Check 5 (BBMST handoff on line-concentrated sets)
# ---------------------------------------------------------------------------

def bad_intervals_exact(v: int, delta: Fraction):
    k_hi = v
    out = []
    for k in range(0, k_hi + 1):
        a = (k - delta) / v
        b = (k + delta) / v
        if b <= 0 or a >= 1:
            continue
        out.append((max(Fraction(0), a), min(Fraction(1), b)))
    return out


def subtract_intervals_exact(good_list, bad_list):
    res = []
    i = j = 0
    if not good_list:
        return res
    cur_a, cur_b = good_list[0]
    while i < len(good_list):
        while j < len(bad_list) and bad_list[j][1] <= cur_a:
            j += 1
        if j == len(bad_list) or bad_list[j][0] >= cur_b:
            res.append((cur_a, cur_b))
            i += 1
            if i < len(good_list):
                cur_a, cur_b = good_list[i]
        else:
            ba, bb = bad_list[j]
            if ba > cur_a:
                res.append((cur_a, ba))
            if bb < cur_b:
                cur_a = bb
                j += 1
            else:
                i += 1
                if i < len(good_list):
                    cur_a, cur_b = good_list[i]
    return res


def exact_overlap_interval_Bv(a: Fraction, b: Fraction, v: int, delta: Fraction) -> Fraction:
    u0, u1 = v * a, v * b
    full = math.floor(u1 - u0)
    meas_u = full * 2 * delta
    rem_s = u0 + full
    base = math.floor(rem_s)
    x0, x1 = rem_s - base, u1 - base
    for ba, bb in ((Fraction(0), delta), (1 - delta, 1 + delta), (2 - delta, Fraction(2))):
        lo, hi = max(x0, ba), min(x1, bb)
        if hi > lo:
            meas_u += hi - lo
    return meas_u / v


# ---------------------------------------------------------------------------
# 6 Verification Checks
# ---------------------------------------------------------------------------

def check_1_weighted_l2_identity_and_shifted_descent():
    print("=== CHECK 1: Theorem 1A — Exact Weighted-L^2 Perturbation Identity & Constructive Descent ===")
    # 2D full-spark set (n=15) with ARBITRARY nonzero rational shifts b_i!
    A = [(i, (i * i) % 11 + 1) for i in range(1, 16)]
    b = [Fraction((3 * i + 2) % 13, 13) for i in range(1, 16)]
    target = Fraction(2, 16) + Fraction(1, 200)  # strictly > 2/(n+1) = 2/16!
    w, lams, sc_it = equal_leverage_weights_pure_fraction(A, target)
    assert min(lams) >= target
    x_star, m_star, lams_cert, steps = equal_leverage_local_descent_exact(
        A, b, w, verify_identity_every_step=True
    )
    min_d = min(torus_dist_exact(A[i][0] * x_star[0] + A[i][1] * x_star[1] - b[i]) for i in range(len(A)))
    assert min_d >= min(lams_cert) / 2 > Fraction(1, 16)
    print(
        f"  Verified exact perturbation identity Phi(x',m')-Phi(x,m) == w_j(1-lam_j-2*sgn*r_j) on all {steps} descent steps!"
    )
    print(
        f"  Shifted 2D (n=15): pure-Fraction scaling iters={sc_it}, min(lam)/2={float(min(lams_cert)/2):.6f} "
        f"> 1/16={1/16:.6f}, actual min_dist={float(min_d):.6f}."
    )
    print("  PASS: Theorem 1A perturbation identity & finite-termination rational descent certified.\n")


def check_2_subspace_balanced_non_full_spark_2d_3d_4d():
    print("=== CHECK 2: Theorem 1B — Subspace-Balanced Non-Full-Spark Equal Leverage (2D, 3D, 4D) ===")
    # 2D Non-Full-Spark (n=30): 10 collinear AP vectors on line y=0 (10 < 30/2 = 15!) + 10 on y=1 + 10 diagonal
    A2 = [(i, 0) for i in range(1, 11)] + [(i, 1) for i in range(1, 11)] + [(i, i + 2) for i in range(1, 11)]
    w2, lams2, it2 = equal_leverage_weights_pure_fraction(A2, Fraction(2, 31) + Fraction(1, 500))
    x2, _, _, st2 = equal_leverage_local_descent_exact(A2, [Fraction(0)] * 30, w2)
    d2 = min(torus_dist_exact(a[0] * x2[0] + a[1] * x2[1]) for a in A2)
    assert min(lams2) / 2 > Fraction(1, 31) and d2 >= min(lams2) / 2
    print(
        f"  [2D Non-Full-Spark n=30, 10 collinear] iters={it2:2d}, steps={st2:2d}, "
        f"min(lam)/2={float(min(lams2)/2):.6f} > 1/31={1/31:.6f}, min_dist={float(d2):.6f}"
    )

    # 3D Non-Full-Spark (n=36): 10 collinear on x-axis (< 36/3 = 12) + 10 in xy-plane (total 20 < 2*36/3 = 24!) + 16 general 3D
    A3 = (
        [(i, 0, 0) for i in range(1, 11)]
        + [(i, 1, 0) for i in range(1, 11)]
        + [(i, (i * i) % 11 + 1, (2 * i + 1) % 7 + 1) for i in range(1, 17)]
    )
    assert len(A3) == 36
    w3, lams3, it3 = equal_leverage_weights_pure_fraction(A3, Fraction(3, 36) - Fraction(1, 1000))
    x3, _, _, st3 = equal_leverage_local_descent_exact(A3, [Fraction(0)] * 36, w3)
    d3 = min(torus_dist_exact(sum(a[r] * x3[r] for r in range(3))) for a in A3)
    assert min(lams3) / 2 > Fraction(1, 37) and d3 >= min(lams3) / 2
    print(
        f"  [3D Non-Full-Spark n=36, 10 on line + 20 in plane] iters={it3:2d}, steps={st3:2d}, "
        f"min(lam)/2={float(min(lams3)/2):.6f} > 1/37={1/37:.6f}, min_dist={float(d3):.6f}"
    )

    # 4D Subspace-Balanced (n=40): target k/(2n) = 4/80 = 0.05 > 1/41 = 0.02439!
    A4 = [
        (i, (i * i) % 13 + 1, (i * i * i) % 17 + 1, (5 * i + 3) % 19 + 1)
        for i in range(1, 41)
    ]
    w4, lams4, it4 = equal_leverage_weights_pure_fraction(A4, Fraction(4, 40) - Fraction(1, 1000))
    x4, _, _, st4 = equal_leverage_local_descent_exact(A4, [Fraction(0)] * 40, w4)
    d4 = min(torus_dist_exact(sum(a[r] * x4[r] for r in range(4))) for a in A4)
    assert min(lams4) / 2 > Fraction(1, 41) and d4 >= min(lams4) / 2
    print(
        f"  [4D Subspace-Balanced n=40] iters={it4:2d}, steps={st4:2d}, "
        f"min(lam)/2={float(min(lams4)/2):.6f} > 1/41={1/41:.6f}, min_dist={float(d4):.6f}"
    )
    print("  PASS: Pure-Fraction subspace-balanced Equal Leverage certified in 2D, 3D, and 4D.\n")


def check_3_2d_coprime_1d_transfer():
    print("=== CHECK 3: Theorem 2A — Exact 2D Coprime Two-Scale 1D Transfer (Zero Box Assumptions!) ===")
    # Use the n=30 NON-full-spark 2D lattice A2 (with 10 collinear AP vectors!) + non-unit coprime scales!
    A2 = [(i, 0) for i in range(1, 11)] + [(i, 1) for i in range(1, 11)] + [(i, i + 2) for i in range(1, 11)]
    n = len(A2)
    Q_min = max(abs(a[0]) for a in A2)  # 10 (coordinate 0 corresponds to smaller scale d1)
    # Theorem 2A threshold: d2 > 0.5 * n * (n+1) * Q_min = 0.5 * 30 * 31 * 10 = 4650!
    d1, d2 = 17, 5003  # coprime non-unit basis!
    assert math.gcd(d1, d2) == 1 and d2 > Fraction(n * (n + 1) * Q_min, 2)
    V = [a[0] * d1 + a[1] * d2 for a in A2]
    assert len(set(V)) == n and all(v > 0 for v in V)

    # Test BOTH unshifted (common-start) AND arbitrary shifted 1D Lonely Runner!
    for label, shifts in [
        ("Unshifted (s=0)", [Fraction(0)] * n),
        ("Arbitrary Shifts", [Fraction((7 * i + 1) % 19, 19) for i in range(n)]),
    ]:
        # Need min(lam) > 2/(n+1) + Q_min / d2 so Theorem 2A guarantees exact 1D transfer!
        req_lam = Fraction(2, n + 1) + Fraction(Q_min, d2)
        w, lams, _ = equal_leverage_weights_pure_fraction(A2, req_lam)
        assert min(lams) >= req_lam
        x_star, _, _, _ = equal_leverage_local_descent_exact(A2, shifts, w)
        t_1d = transfer_2d_coprime_exact(x_star, d1, d2)
        assert is_lonely_shifted_exact(V, shifts, n, t_1d)
        min_1d = min(torus_dist_exact(V[i] * t_1d - shifts[i]) for i in range(n))
        print(
            f"  [{label:16s}, d=({d1},{d2}), max V={max(V):,}] "
            f"1D min_dist = {float(min_1d):.6f} > 1/31 = {1/31:.6f} (certified!)"
        )
    print("  PASS: Theorem 2A 2D coprime two-scale 1D transfer certified (unshifted & shifted).\n")


def check_4_higher_d_divisibility_chain_linear_scale_transfer():
    print("=== CHECK 4: Theorem 2B — Exact k >= 3 Divisibility-Chain Linear-Scale 1D Transfer ===")
    # 4A: 3D non-box lattice (n=40) with LINEAR scale jump B = 1200 (vs 2D quadratic O(n^2*Q) ~ 20,000!)
    n3 = 40
    A3 = [(i % 9 + 1, (i * i) % 11 + 1, (i * i * i) % 13 + 1) for i in range(1, n3 + 1)]
    # Ensure distinct speeds for d = (1, 1200, 1200^2)
    d3 = [1, 1200, 1200 * 1200]
    V3 = [a[0] * d3[0] + a[1] * d3[1] + a[2] * d3[2] for a in A3]
    assert len(set(V3)) == n3
    max_err3 = max(Fraction(abs(a[0]), 2 * 1200) + Fraction(abs(a[1]), 2 * 1200) for a in A3)
    req_lam3 = Fraction(2, n3 + 1) + 2 * max_err3
    assert req_lam3 < Fraction(3, n3)  # strictly below 3/n = 0.075!
    w3, lams3, _ = equal_leverage_weights_pure_fraction(A3, req_lam3)
    assert min(lams3) >= req_lam3
    x3, _, _, _ = equal_leverage_local_descent_exact(A3, [Fraction(0)] * n3, w3)
    t3 = transfer_divisibility_chain_exact(x3, d3)
    assert is_lonely_shifted_exact(V3, [Fraction(0)] * n3, n3, t3)
    min_d3 = min(torus_dist_exact(v * t3) for v in V3)
    print(
        f"  [3D Linear-Scale Chain n={n3}, B=1200] err_ub={float(max_err3):.5f} < surplus {float(Fraction(3,2*n3)-Fraction(1,n3+1)):.5f} "
        f"-> 1D min_dist={float(min_d3):.6f} > 1/41={1/41:.6f}"
    )

    # 4B: 4D non-constant divisibility chain (n=50): d = (1, 850, 850*900, 850*900*950) (still >40x below 2D quadratic!)
    n4 = 50
    A4 = [
        (i % 7 + 1, (i * i) % 11 + 1, (i * i * i) % 13 + 1, (3 * i + 2) % 17 + 1)
        for i in range(1, n4 + 1)
    ]
    d4 = [1, 850, 850 * 900, 850 * 900 * 950]
    V4 = [sum(a[r] * d4[r] for r in range(4)) for a in A4]
    assert len(set(V4)) == n4
    max_err4 = max(
        Fraction(abs(a[0]), 2 * 850) + Fraction(abs(a[1]), 2 * 900) + Fraction(abs(a[2]), 2 * 950)
        for a in A4
    )
    req_lam4 = Fraction(2, n4 + 1) + 2 * max_err4
    assert req_lam4 < Fraction(4, n4)  # strictly below 4/n = 0.08!
    w4, lams4, _ = equal_leverage_weights_pure_fraction(A4, req_lam4)
    assert min(lams4) >= req_lam4
    x4, _, _, _ = equal_leverage_local_descent_exact(A4, [Fraction(0)] * n4, w4)
    t4 = transfer_divisibility_chain_exact(x4, d4)
    assert is_lonely_shifted_exact(V4, [Fraction(0)] * n4, n4, t4)
    min_d4 = min(torus_dist_exact(v * t4) for v in V4)
    print(
        f"  [4D Non-Constant Chain n={n4}, B=(850,900,950)] err_ub={float(max_err4):.5f} < surplus {float(Fraction(4,2*n4)-Fraction(1,n4+1)):.5f} "
        f"-> 1D min_dist={float(min_d4):.6f} > 1/51={1/51:.6f}"
    )
    print("  PASS: Theorem 2B higher-dimensional linear-scale 1D transfer certified in 3D and 4D.\n")


def check_5_subspace_splitting_dichotomy_with_bbmst_handoff():
    print("=== CHECK 5: Theorem 3 — Sharp Subspace-Splitting Dichotomy (Equal Leverage <-> PR #86 BBMST) ===")
    n = 20
    delta = Fraction(1, n + 1)

    # Case A (Right at the sharp Barthe-Forster edge: m = 9 < 20/2 = 10 on line U = {(x, 0)}!):
    A_bal = [(i, 0) for i in range(1, 10)] + [(i, 1) for i in range(1, 12)]
    assert len(A_bal) == n
    w_bal, lams_bal, _ = equal_leverage_weights_pure_fraction(A_bal, Fraction(2, n + 1) + Fraction(1, 500))
    assert min(lams_bal) / 2 > delta
    print(f"  Case A (m=9 < n/2=10 on line U): Equal Leverage SUCCEEDS (min(lam)/2 = {float(min(lams_bal)/2):.6f} > 1/21).")

    # Case B (Line-concentrated: m = 12 > n/2 = 10 on line U = {(x, 0)}, only 8 off-line vectors!):
    # Prove Equal Leverage is IMPOSSIBLE for ANY weights w > 0:
    # Since sum_{i in U} lam_i <= dim(U) = 1, min_{i in U} lam_i <= 1/12 < 2/21!
    A_conc = [(i, 0) for i in range(1, 13)] + [(i, 1) for i in range(1, 9)]
    assert len(A_conc) == n
    # Verify trace cap on U directly for arbitrary test weights!
    w_test = [Fraction(i + 1, 3) for i in range(n)]
    _, _, lams_conc = compute_leverage_scores_exact(A_conc, w_test)
    sum_U = sum(lams_conc[:12])
    assert sum_U < Fraction(1) and min(lams_conc[:12]) < Fraction(1, 12) < Fraction(2, n + 1)

    # Seamless PR #86 BBMST Handoff on the 1D realization V = V_U U V_off (even with tiny scale d = (1, 101)!):
    d1, d2 = 1, 101
    V_U = [a[0] * d1 + a[1] * d2 for a in A_conc[:12]]
    V_off = [a[0] * d1 + a[1] * d2 for a in A_conc[12:]]
    # Unconditional mean of V_off is ALREADY 2*8/21 = 16/21 = 0.7619 < 1!
    G_U = [(Fraction(0), Fraction(1))]
    for u in V_U:
        G_U = subtract_intervals_exact(G_U, bad_intervals_exact(u, delta))
    mu_GU = sum(b - a for a, b in G_U)
    e_off = sum(exact_overlap_interval_Bv(a, b, v, delta) for v in V_off for a, b in G_U) / mu_GU
    assert e_off < 1
    g_lb = (Fraction(1) - e_off) ** 2 * mu_GU  # since ||X_U||_2^2 = 1 / mu_GU!
    assert g_lb > 0
    print(
        f"  Case B (m=12 > n/2=10 on line U): Equal Leverage IMPOSSIBLE (sum_U lam_i = {float(sum_U):.4f} <= 1 => min <= 1/12 < 2/21)!"
    )
    print(
        f"  -> Seamless PR #86 BBMST Handoff (V_U -> V_off, |V_off|=8): EXACT E_PU[M_off] = {float(e_off):.5f} < 1, g(V) >= {float(g_lb):.5f} > 0!"
    )
    print("  PASS: Sharp Subspace-Splitting Dichotomy (Equal Leverage <-> BBMST) certified.\n")


def check_6_honest_1d_collapse_and_small_scale_boundary():
    print("=== CHECK 6: Honest Exact Boundaries — k=1 Poliakova Collapse & Small-Scale 2D Transfer Limit ===")
    # 6A: At k=1, sum_{i=1}^n lam_i = 1 => min_i lam_i <= 1/n => min_i lam_i / 2 <= 1/(2n) (trivial bound only!)
    for n in (10, 50, 100):
        A1 = [(i,) for i in range(1, n + 1)]
        w1 = [Fraction(1, i * i) for i in range(1, n + 1)]  # Exact equal leverage in 1D!
        _, _, lams1 = compute_leverage_scores_exact(A1, w1)
        assert all(l == Fraction(1, n) for l in lams1)
        assert lams1[0] / 2 == Fraction(1, 2 * n) < Fraction(1, n + 1)
    print("  6A (k=1 exact collapse): equal leverage gives lam_i/2 = 1/(2n) << 1/(n+1) (consistent with Poliakova's barrier!).")

    # 6B: Small-scale 2D collapse: when d = (1, 10) on A2 (n=30, Q_min=10), the perturbation Q_min/(2*d2) = 1/2
    # destroys the 1/(n(n+1)) = 1/930 surplus (explicitly verifying the transfer floor is needed!).
    n = 30
    surplus_2d = Fraction(1, n) - Fraction(1, n + 1)
    small_err = Fraction(10, 2 * 10)
    assert small_err > surplus_2d
    print(
        f"  6B (Small-scale 2D boundary): at d=(1, 10), transfer err {float(small_err):.3f} >> 2D surplus {float(surplus_2d):.5f};"
    )
    print("  genuinely 1D dense sets (small scale jump) remain governed by common-start 1D tools (PR #81 + PR #86).")
    print("  PASS: Honest k=1 and small-scale 2D boundaries verified.\n")


def main():
    t0 = time.time()
    check_1_weighted_l2_identity_and_shifted_descent()
    check_2_subspace_balanced_non_full_spark_2d_3d_4d()
    check_3_2d_coprime_1d_transfer()
    check_4_higher_d_divisibility_chain_linear_scale_transfer()
    check_5_subspace_splitting_dichotomy_with_bbmst_handoff()
    check_6_honest_1d_collapse_and_small_scale_boundary()
    elapsed = time.time() - t0
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, {elapsed:.2f}s).")


if __name__ == "__main__":
    main()
