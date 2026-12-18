#!/usr/bin/env python3
"""Exact pure-integer / pure-Fraction verification for:
1. Theorem 1A: The Universal Skip-3 Tuned-Root Bonferroni Family P_{2d+1}^{skip} (K_crit = 3d + 1, exact factorial quotient identity)
2. Theorem 1B: Uniform O(1/d) Analytic Interior Defect Caps (max R < 1/(6d), R(3d-2) < 2/(27d), sum R < 55/(162d) < 1/(2d))
3. Theorem 2: Exact Closure of PR #83's Sub-sqrt(2n) Gap Across All n = 10..1000
4. Theorem 3A: 12-Barrier n=200 4-Prime Sub-sqrt(2n) Medium-Bohr Swarm Boss (P_7 crashes -76..-120 -> P_15^{skip} > 0 with ZERO Bohr lifting!)
5. Theorem 3B: True Continuous-Integral Positive-Measure Proof on Hybrid 12-Barrier Swarm + Giant Bohr Boss with ONLY 1 Lift
6. Honest Boundary: Super-Exponential Exterior Growth R_{2d+1}^{skip}(n) vs Matching Zero-Order Budget

Zero floating-point trust in all proof calculations and assertions.
Run with: python3 -W error <this_file>
"""

from fractions import Fraction
import math
import time


# ---------------------------------------------------------------------------
# Exact integer & rational utilities
# ---------------------------------------------------------------------------

def torus_dist_exact(x: Fraction) -> Fraction:
    rem = x - math.floor(x)
    return rem if rem <= Fraction(1, 2) else Fraction(1) - rem


def is_lonely_exact(V, n: int, t: Fraction) -> bool:
    delta = Fraction(1, n + 1)
    for v in V:
        if torus_dist_exact(v * t) < delta:
            return False
    return True


def is_prime_int(m: int) -> bool:
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


# ---------------------------------------------------------------------------
# Skip-3 Tuned-Root Bonferroni Family P_{2d+1}^{skip}
# ---------------------------------------------------------------------------

def skip3_roots(d: int):
    """Exact 2d+1 roots of P_{2d+1}^{skip}(m) for d >= 2:
       {1, 3, 4, 5, 6} U union_{j=1}^{d-2} {3j + 5, 3j + 6}.
    Explodes strictly at K_crit = 3d + 1.
    """
    assert d >= 2
    roots = [1, 3, 4, 5, 6]
    for j in range(1, d - 1):
        roots.extend([3 * j + 5, 3 * j + 6])
    assert len(roots) == 2 * d + 1
    assert roots[-1] == 3 * d
    return roots


def skip3_missing_interior(d: int):
    """Non-root interior integers M_d = {1..3d} minus R_d = {2, 7, 10, ..., 3d - 2}."""
    rset = set(skip3_roots(d))
    return [m for m in range(1, 3 * d + 1) if m not in rset]


def eval_P_exact(roots, m: int) -> Fraction:
    val = Fraction(1)
    for r in roots:
        val *= Fraction(r - m, r)
    return val


def eval_R_exact(roots, m: int) -> Fraction:
    """Nonnegative defect R(m) = 1_{m=0} - P(m)."""
    return (Fraction(1) if m == 0 else Fraction(0)) - eval_P_exact(roots, m)


def build_scaled_P_int_table(roots, n: int):
    """Returns (DEN, [int(DEN * P(m)) for m in 0..n]) where DEN = prod(roots)."""
    DEN = 1
    for r in roots:
        DEN *= r
    tbl = []
    for m in range(n + 1):
        num = 1
        for r in roots:
            num *= (r - m)
        tbl.append(num)
    assert tbl[0] == DEN
    return DEN, tbl


# ---------------------------------------------------------------------------
# Pure-Integer Adaptive Dyadic Continuous Quadrature (generalized to any P_{2d+1})
# ---------------------------------------------------------------------------

SCALE_W = 10**18


def factor_cell_bounds_int(k: int, D: int, q: int, a_sh: int = 0, q_sh: int = 1):
    M = D * q_sh
    u_lo = q * k * q_sh - a_sh * D
    u_hi = u_lo + q * q_sh
    m_lo = u_lo // M
    cross_zero = (u_lo % M == 0) or ((m_lo + 1) * M <= u_hi)

    lo2 = 2 * u_lo
    hi2 = 2 * u_hi
    q2 = lo2 // M
    if q2 % 2 == 0:
        cand_odd = (q2 + 1) * M
    else:
        cand_odd = q2 * M if lo2 == q2 * M else (q2 + 2) * M
    cross_half = (cand_odd <= hi2)

    M4 = M ** 4
    r0 = u_lo - m_lo * M
    r1 = u_hi % M
    num0 = 16 * (r0 * (M - r0)) ** 2
    num1 = 16 * (r1 * (M - r1)) ** 2

    lo_i = 0 if cross_zero else (SCALE_W * (num0 if num0 <= num1 else num1)) // M4
    hi_i = SCALE_W if cross_half else (SCALE_W * (num0 if num0 >= num1 else num1) + M4 - 1) // M4
    return lo_i, hi_i


def cell_m_bounds_exact(Vlist, n: int, k: int, D: int):
    P = (n + 1) * D
    m_min = 0
    m_max = 0
    for v in Vlist:
        A = v * k * (n + 1)
        B = A + v * (n + 1)
        if (A - D) // P < (B + D - 1) // P:
            m_max += 1
            if B - A < 2 * D:
                m_cand = (A + D) // P
                if m_cand * P - D < A and B < m_cand * P + D:
                    m_min += 1
    return m_min, m_max


def certify_continuous_P_lb(Vlist, n: int, D0: int, factors, den_P: int, p_tbl, max_depth: int = 8, refine_zero_depth: int = 4):
    """Adaptive dyadic pure-integer / pure-Fraction proof of int_0^1 W(t) P(M_V(t)) dt >= LB."""
    assert D0 % 2 == 0
    stack = [(k, D0, 0) for k in range(D0 // 2)]
    pos_lb = Fraction(0)
    neg_ub = Fraction(0)
    zero_meas = Fraction(0)
    cells = 0
    neg_tol = Fraction(1, 5000000) * den_P * SCALE_W

    while stack:
        k, D, depth = stack.pop()
        cells += 1
        m_min, m_max = cell_m_bounds_exact(Vlist, n, k, D)
        if m_max == 0:
            zero_meas += Fraction(2, D)
            w_lo = SCALE_W
            for (q, a_sh, q_sh) in factors:
                fl, _ = factor_cell_bounds_int(k, D, q, a_sh, q_sh)
                w_lo = (w_lo * fl) // SCALE_W
                if w_lo == 0:
                    break
            pos_lb += Fraction(2 * w_lo * den_P, D)
        else:
            p_min = min(p_tbl[m] for m in range(m_min, m_max + 1))
            if p_min < 0:
                w_hi = SCALE_W
                for (q, a_sh, q_sh) in factors:
                    _, fh = factor_cell_bounds_int(k, D, q, a_sh, q_sh)
                    w_hi = (w_hi * fh + SCALE_W - 1) // SCALE_W
                contrib = Fraction(2 * w_hi * (-p_min), D)
                if depth < max_depth and contrib > neg_tol:
                    stack.append((2 * k, 2 * D, depth + 1))
                    stack.append((2 * k + 1, 2 * D, depth + 1))
                elif depth < refine_zero_depth and m_min == 0 and m_max <= 4:
                    stack.append((2 * k, 2 * D, depth + 1))
                    stack.append((2 * k + 1, 2 * D, depth + 1))
                else:
                    neg_ub += contrib
            elif depth < refine_zero_depth and m_min == 0 and m_max <= 4:
                stack.append((2 * k, 2 * D, depth + 1))
                stack.append((2 * k + 1, 2 * D, depth + 1))

    return (pos_lb - neg_ub) / (den_P * SCALE_W), zero_meas, cells


def discrete_P_eval_exact(Vlist, n: int, D: int, factors, den_P: int, p_tbl):
    num = Fraction(0)
    den = Fraction(0)
    max_M = 0
    witness = None
    P = (n + 1) * D
    for k in range(D):
        w = Fraction(1)
        for (q, a_sh, q_sh) in factors:
            u = (Fraction(q * k, D) - Fraction(a_sh, q_sh)) % 1
            if u == 0:
                w = Fraction(0)
                break
            f = 4 * u * (1 - u)
            w *= f * f
        if w == 0:
            continue
        m = 0
        for v in Vlist:
            rem = (v * k * (n + 1)) % P
            if rem < D or rem > n * D:
                m += 1
        if m > max_M:
            max_M = m
        val = Fraction(p_tbl[m], den_P)
        den += w
        num += w * val
        if m == 0 and witness is None:
            witness = Fraction(k, D)
    return num / den, max_M, witness


def add_bohr_cluster(V, q: int, a: int, count: int, forbid_qs, min_v: int = 13):
    inv_p = pow(a, -1, q)
    inv_n = (-inv_p) % q
    added = 0
    m = 0
    while added < count:
        for rc in (inv_p, inv_n):
            v = q * m + rc
            if v >= min_v and v not in V and all(v % fq != 0 for fq in forbid_qs):
                V.add(v)
                added += 1
                if added == count:
                    break
        m += 1


# ---------------------------------------------------------------------------
# 6 Verification Checks
# ---------------------------------------------------------------------------

def check_1_skip3_family_sign_and_factorial_identity():
    print("=== CHECK 1: Theorem 1A — Skip-3 Family Sign, K_crit=3d+1, & Factorial Quotient Identity ===")
    prev_R = {}
    for d in (3, 4, 5, 6, 7, 8, 9, 10, 12, 15):
        roots = skip3_roots(d)
        rset = set(roots)
        M_d = skip3_missing_interior(d)
        assert M_d == [2] + [3 * j + 4 for j in range(1, d - 1)]
        K_crit = 3 * d + 1
        assert eval_P_exact(roots, 0) == 1
        for m in range(1, 101):
            p_val = eval_P_exact(roots, m)
            assert p_val <= 0, f"Positive P at d={d}, m={m}: {p_val}"
            if m in rset:
                assert p_val == 0
            elif m < K_crit:
                assert m in M_d and p_val < 0
                # Exact factorial quotient identity:
                # R(m) = 1 / (C(3d, m) * prod_{s in M_d, s != m} |s - m| / s)
                denom_prod = Fraction(math.comb(3 * d, m))
                for s in M_d:
                    if s != m:
                        denom_prod *= Fraction(abs(s - m), s)
                assert eval_R_exact(roots, m) == Fraction(1) / denom_prod
        # Verify strict monotonicity R_{2d+3}(m) < R_{2d+1}(m) for every previously seen interior m
        for m, old_r in prev_R.items():
            assert eval_R_exact(roots, m) < old_r
        for m in M_d:
            prev_R[m] = eval_R_exact(roots, m)
    print("  Verified exact sign (<=0 on m=1..100), exact factorial quotient identity, and strict monotonicity")
    print("  across d in {3..15} (degrees 7..31, K_crit = 10..46).")
    print("  PASS: Skip-3 Tuned-Root Bonferroni family identities certified.\n")


def check_2_uniform_interior_defect_caps():
    print("=== CHECK 2: Theorem 1B — Uniform O(1/d) Analytic Interior Defect Caps (ALL d = 3..25) ===")
    for d in range(3, 26):
        roots = skip3_roots(d)
        M_d = skip3_missing_interior(d)
        r2 = eval_R_exact(roots, 2)
        rlast = eval_R_exact(roots, 3 * d - 2)
        rsum = sum(eval_R_exact(roots, m) for m in M_d)

        ub_r2_tight = Fraction(3 * d - 2, 6 * d * (3 * d - 1))
        ub_rlast_tight = Fraction(2 * (d - 1) * (d - 2), 3 * d * (3 * d - 1) * (3 * d - 4))
        assert r2 < ub_r2_tight < Fraction(1, 6 * d)
        if d == 3:
            assert rlast == ub_rlast_tight == Fraction(1, 90)
        else:
            assert rlast < ub_rlast_tight < Fraction(2, 27 * d)
        assert rsum < Fraction(55, 162 * d) < Fraction(1, 2 * d)
        if d in (3, 5, 7, 10, 15, 25):
            print(
                f"  d={d:2d} (deg {2*d+1:2d}, K_crit={3*d+1:2d}): "
                f"R(2)={float(r2):.5f} < 1/{6*d}, R({3*d-2:2d})={float(rlast):.5f} < 2/{27*d}, "
                f"sum_R={float(rsum):.5f} < {float(Fraction(55, 162*d)):.5f}"
            )
    print("  PASS: Uniform O(1/d) analytic interior defect caps certified across d = 3..25.\n")


def check_3_exact_sub_sqrt_bridge_closure():
    print("=== CHECK 3: Theorem 2 — Exact Closure of PR #83's Sub-sqrt(2n) Gap (n = 10..1000) ===")
    for n in range(10, 1001):
        # Minimal skip-3 degree closing K_crit > sqrt(2n):
        d_min = math.isqrt(2 * n) // 3 + 1
        K_min = 3 * d_min + 1
        assert K_min * K_min > 2 * n
        cap_min = (n * (K_min - 2)) // (K_min * K_min - 2 * n)
        assert cap_min >= 0

        # Balanced skip-3 degree K_crit >= 2*sqrt(n) -> M_Bohr(K_crit) <= floor(sqrt(n))!
        # Need 3*d_bal + 1 >= ceil(sqrt(4*n)) -> choose smallest d_bal with (3*d_bal + 1)^2 >= 4*n
        d_bal = (math.isqrt(4 * n - 1) + 2) // 3
        K_bal = 3 * d_bal + 1
        assert K_bal * K_bal >= 4 * n
        cap_bal = (n * (K_bal - 2)) // (K_bal * K_bal - 2 * n)
        assert cap_bal <= math.isqrt(n), f"Failed cap_bal <= sqrt(n) at n={n}: {cap_bal} > {math.isqrt(n)}"

        if n in (100, 200, 500, 1000):
            print(
                f"  n={n:4d} (H < {(n+2)**2//2:,}): "
                f"d_min={d_min:2d} (deg {2*d_min+1:2d}, K={K_min:2d} > sqrt(2n), cap={cap_min:2d}) | "
                f"d_bal={d_bal:2d} (deg {2*d_bal+1:2d}, K={K_bal:2d} >= 2*sqrt(n), cap={cap_bal:2d} <= floor(sqrt(n))={math.isqrt(n)})"
            )
    print("  PASS: Sub-sqrt(2n) quadratic-height bridge closed across all n = 10..1000.\n")


def check_4_n200_4prime_medium_bohr_swarm_zero_lift():
    print("=== CHECK 4: Theorem 3A — n=200 4-Prime Sub-sqrt(2n) Medium-Bohr Swarm (ZERO Bohr Lifting!) ===")
    n = 200
    delta = Fraction(1, n + 1)
    # 4 Zone-2 primes in (201, 401] at peak angles of W_12^top (~0.051):
    # Each has M in {20, 21} (inside sub-sqrt(2n) / K_crit=22 window!) and |R_q| = 0!
    peaks = [(11, 211), (11, 223), (12, 227), (12, 229)]
    forbid = (211, 223, 227, 229)
    V = set(range(1, 13))
    for a, q in peaks:
        add_bohr_cluster(V, q, a, 20, forbid)
    cand = 13
    while len(V) < n:
        if cand not in V and all(cand % fq != 0 for fq in forbid):
            V.add(cand)
        cand += 1
    V = sorted(V)
    assert len(V) == n and max(V) < (n + 2) ** 2 // 2
    for a, q in peaks:
        assert all(v % q != 0 for v in V)
        M_pt = sum(1 for v in V if torus_dist_exact(Fraction(v * a, q)) < delta)
        assert 20 <= M_pt <= 21

    den7, tbl7 = build_scaled_P_int_table(skip3_roots(3), n)     # P_7 (K_crit = 10)
    den15, tbl15 = build_scaled_P_int_table(skip3_roots(7), n)   # P_15^{skip} (K_crit = 22 > sqrt(400)!)
    f_base = [(q, 0, 1) for q in range(7, 13)]  # ZERO Bohr lifting!

    for a, q in peaks:
        D = 12 * q
        e7, m7, _ = discrete_P_eval_exact(V, n, D, f_base, den7, tbl7)
        e15, m15, wit = discrete_P_eval_exact(V, n, D, f_base, den15, tbl15)
        assert e7 < -50, f"Expected P_7 crash at q={q}, got {float(e7)}"
        assert e15 > 0, f"Expected P_15^{{skip}} positive at q={q}, got {float(e15)}"
        assert wit is not None and is_lonely_exact(V, n, wit)
        print(
            f"  [Grid 12*{q}, hits {a}/{q}, M={m7}] "
            f"W_12^top + P_7 = {float(e7):+8.2f} -> W_12^top + P_15^{{skip}} = {float(e15):+.4f} > 0 (0 lifts! wit={wit})"
        )
    print("  PASS: All 4 sub-sqrt(2n) Bohr spikes absorbed by P_15^{skip} with ZERO Bohr lifting.\n")


def check_5_hybrid_12barrier_continuous_proof():
    print("=== CHECK 5: Theorem 3B — Hybrid 12-Barrier Swarm + Giant Bohr Boss (Continuous Proof, ONLY 1 Lift!) ===")
    n = 100
    delta = Fraction(1, n + 1)
    # 1 Giant Bohr spike at 37/103 (M >= 26 >= K_crit=16, lifted by SINGLE Z_{+-37/103})
    # + 3 Sub-sqrt(2n) Medium Bohr spikes at peak angles (~0.051, FAR from 37/103=0.359!):
    #   (5, 107) [0.0467], (6, 109) [0.0550], (6, 113) [0.0531] — each size 15 (UNLIFTED, P_11^{skip}(15) = 0!)
    forbid = (103, 107, 109, 113)
    med_peaks = [(5, 107), (6, 109), (6, 113)]
    V = set(range(1, 13))
    add_bohr_cluster(V, 103, 37, 26, forbid)
    for a, q in med_peaks:
        add_bohr_cluster(V, q, a, 13, forbid)
    cand = 13
    while len(V) < n:
        if cand not in V and all(cand % fq != 0 for fq in forbid):
            V.add(cand)
        cand += 1
    V = sorted(V)
    assert len(V) == n and max(V) < (n + 2) ** 2 // 2
    for q in forbid:
        assert all(v % q != 0 for v in V)

    M_giant = sum(1 for v in V if torus_dist_exact(Fraction(v * 37, 103)) < delta)
    assert M_giant >= 26
    med_Ms = []
    for a, q in med_peaks:
        M_m = sum(1 for v in V if torus_dist_exact(Fraction(v * a, q)) < delta)
        assert 13 <= M_m <= 15, f"Expected medium spike M in [13,15] at {a}/{q}, got {M_m}"
        med_Ms.append((a, q, M_m))

    den7, tbl7 = build_scaled_P_int_table(skip3_roots(3), n)
    den11, tbl11 = build_scaled_P_int_table(skip3_roots(5), n)
    # ONLY 1 single Bohr lift Z_{+-37/103} (the 3 medium Bohr spikes are NOT lifted!)
    f_one_lift = [(q, 0, 1) for q in range(7, 13)] + [(1, 37, 103), (1, 66, 103)]

    for a, q, M_m in med_Ms:
        D = 12 * q
        e7, _, _ = discrete_P_eval_exact(V, n, D, f_one_lift, den7, tbl7)
        e11, _, wit = discrete_P_eval_exact(V, n, D, f_one_lift, den11, tbl11)
        assert e7 < -1, f"Expected P_7 + 1-lift crash on unlifted medium spike {a}/{q}, got {float(e7)}"
        assert e11 > 0, f"Expected P_11^{{skip}} + 1-lift positive on {a}/{q}, got {float(e11)}"
        assert wit is not None and is_lonely_exact(V, n, wit)
        print(
            f"  [Grid 12*{q}, unlifted {a}/{q} M={M_m}] "
            f"P_7 + Z_103 = {float(e7):+7.3f} -> P_11^{{skip}} + Z_103 = {float(e11):+.4f} > 0"
        )

    # Now prove TRUE CONTINUOUS LEBESGUE INTEGRAL > 0 under P_11^{skip} + ONLY 1 lift Z_{+-37/103}!
    lb_cont, zm_cont, cells_cont = certify_continuous_P_lb(
        V, n, 8000, f_one_lift, den11, tbl11, max_depth=8, refine_zero_depth=4
    )
    assert lb_cont > 0, f"Expected continuous LB > 0 for P_11^{{skip}} + 1-lift, got {float(lb_cont)}"
    print(f"  Hybrid 12-Barrier Boss: max V={max(V)}, Giant 37/103 (M={M_giant}) + 3 unlifted medium spikes {med_Ms}.")
    print(f"  P_11^{{skip}} + ONLY 1 lift Z_{{+-37/103}}: TRUE CONTINUOUS INTEGRAL >= {float(lb_cont):+.4e} > 0 ({cells_cont:,} cells)!")
    print("  PASS: Hybrid 12-Barrier Boss certified continuously with ONLY 1 Bohr lift.\n")


def check_6_honest_exterior_growth_tradeoff():
    print("=== CHECK 6: Honest Exact Boundary — Super-Exponential Exterior Growth R_{2d+1}^{skip}(n) ===")
    n = 100
    prev_val = Fraction(0)
    for d in (3, 5, 7, 10):
        roots = skip3_roots(d)
        r_n = eval_R_exact(roots, n)
        r_int_sum = sum(eval_R_exact(roots, m) for m in skip3_missing_interior(d))
        assert r_n > prev_val
        prev_val = r_n
        print(
            f"  d={d:2d} (deg {2*d+1:2d}, K_crit={3*d+1:2d}): "
            f"sum_interior_R = {float(r_int_sum):.5f} (shrinks O(1/d)) | R(100) = {float(r_n):.3e} (grows super-exp!)"
        )
    print("  Clearly pins the next frontier: matching zero-order p ~ d in W against super-exp R(n) at d ~ sqrt(n).")
    print("  PASS: Exterior growth trade-off honestly quantified.\n")


def main():
    t0 = time.time()
    check_1_skip3_family_sign_and_factorial_identity()
    check_2_uniform_interior_defect_caps()
    check_3_exact_sub_sqrt_bridge_closure()
    check_4_n200_4prime_medium_bohr_swarm_zero_lift()
    check_5_hybrid_12barrier_continuous_proof()
    check_6_honest_exterior_growth_tradeoff()
    elapsed = time.time() - t0
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, {elapsed:.2f}s).")


if __name__ == "__main__":
    main()
