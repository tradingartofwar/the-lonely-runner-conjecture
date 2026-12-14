#!/usr/bin/env python3
"""Exact rational verifier for universal H_{2k+1}(Pois), multi-chamber product tilting, and degree-7 sieves.

All mathematical assertions use 100% exact ``fractions.Fraction`` and integer
arithmetic. Floating-point values are formatted only for human-readable output.

Convention:
    n = number of moving runners with distinct positive integer speeds
        V = {v_1, ..., v_n} relative to stationary runner 0
        (N = n + 1 total runners; full LRC threshold delta = 1 / (n + 1)).

Verifies four independent checks corresponding to Theorems 1-4 of
MULTI_CHAMBER_BOHR_AND_DEGREE7_SIEVES.md:
    Check 1 (Theorem 1): Universal closed-form Hankel-Stieltjes Poisson law
        H_{2k+1}(Pois(lam)) = (k + 1 - lam) / D_k(lam) with
        D_k(lam) = sum_{j=0}^k ((k + 1 - j)/j!) * lam^j and exact optimal
        polynomial r_k^*(a; lam) = (1/D_k) * sum_{m=0}^k (-1)^m C(a, m) D_{k-m},
        verified for all k = 1..5 across lam in {1/2, 1, 3/2, 2, 3, 4}, plus
        exact R_7 invariants (pure = 3/23, a_{M4} = 0 at lam = 2).
    Check 2 (Theorem 2): Multi-chamber K-progression (K - 1)-cancellation
        identity, elementary rational proof (1 + 1/(2m))^m < 7/4 < 2, K = 2
        rational threshold (6/5)^2 * 3 > 4, and inductive multi-block
        half-width r_j = (n - m_j) / ((m_j + 1)(n + 1) max(A_j)).
    Check 3 (Theorem 3): Three live exact 2-chamber piecewise-quadratic
        Simpson certifications (M1: two full Wills progressions 11*[1..6] U
        17*[1..6] where ALL of Q_{m*}, R_5, Z_5^+ fail; M2: two progressions
        11*[1..5] U 17*[1..5] + 5-prime tail with opposite-sign chamber
        (1/8, -1/8) achieving exact tilted-Markov = tilted-lonely = +0.5017;
        M3: inductive Rosenfeld multi-block 5*[1,3,4,7] U 47*[1,3,4,7]).
    Check 4 (Theorem 4): Breaking Almost-Wills [1..9, 11] (20 Schurs, 46
        additive quadruples, g = 0.01233) via exact H_7 (+0.00590) and
        degree-7 integer-root witnesses W_{7,(2,6,10)} (+0.00236) and
        W_{7,(3,6,10)} (+0.00025), with W_{7,(3,6,10)} simultaneously
        certifying all 5 hard benchmarks ([1..9,11], [1..5,7], Primes n=10,
        Primes n=12, and Dense 12 in [1..35]).
"""

from __future__ import annotations

from fractions import Fraction
import math
import time


def stirling2(m: int, r: int) -> int:
    if m == 0 and r == 0:
        return 1
    if m == 0 or r == 0 or r > m:
        return 0
    return r * stirling2(m - 1, r) + stirling2(m - 1, r - 1)


def pois_moment(m: int, lam: Fraction) -> Fraction:
    return sum((stirling2(m, r) * (lam**r) for r in range(m + 1)), Fraction(0))


def s_j(j: int, lam: Fraction) -> Fraction:
    return pois_moment(j + 1, lam) - pois_moment(j, lam)


def D_k(k: int, lam: Fraction) -> Fraction:
    return sum((Fraction(k + 1 - j, math.factorial(j)) * (lam**j) for j in range(k + 1)), Fraction(0))


def solve_nxn(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    n = len(b)
    M = [row[:] + [bi] for row, bi in zip(A, b)]
    for col in range(n):
        piv = col
        while M[piv][col] == 0:
            piv += 1
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return [M[r][n] for r in range(n)]


def dist_Z(x: Fraction) -> Fraction:
    fx = x - math.floor(x)
    return fx if fx <= Fraction(1, 2) else Fraction(1) - fx


def eval_Lambda(u: Fraction, r: Fraction) -> Fraction:
    d = dist_Z(u)
    if d >= r:
        return Fraction(0)
    return (Fraction(1) - d / r) / r


def exact_tilted_2d(
    a1: int,
    a2: int,
    t1: Fraction,
    t2: Fraction,
    r1: Fraction,
    r2: Fraction,
    V_tail: list[int],
    delta: Fraction,
) -> tuple[Fraction, list[Fraction], Fraction]:
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for a, t, r in ((a1, t1, r1), (a2, t2, r2)):
        for k in range(a):
            for off in (-r, Fraction(0), r):
                x = (Fraction(k) + t + off) / a
                pts.add(x - math.floor(x))
    for v in V_tail:
        for k in range(v):
            for off in (-delta, delta):
                x = (Fraction(k) + off) / v
                pts.add(x - math.floor(x))
    bps = sorted(pts)
    wm = Fraction(0)
    te = [Fraction(0) for _ in V_tail]
    lm = Fraction(0)
    for x0, x1 in zip(bps, bps[1:]):
        xm = (x0 + x1) / 2
        w0 = eval_Lambda(a1 * x0 - t1, r1) * eval_Lambda(a2 * x0 - t2, r2)
        wm_v = eval_Lambda(a1 * xm - t1, r1) * eval_Lambda(a2 * xm - t2, r2)
        w1 = eval_Lambda(a1 * x1 - t1, r1) * eval_Lambda(a2 * x1 - t2, r2)
        seg = (x1 - x0) * (w0 + 4 * wm_v + w1) / 6
        if seg == 0:
            continue
        wm += seg
        cnt = 0
        for idx, v in enumerate(V_tail):
            if dist_Z(v * xm) < delta:
                te[idx] += seg
                cnt += 1
        if cnt == 0:
            lm += seg
    return wm, te, lm


def exact_histogram(V: list[int], delta: Fraction) -> dict[int, Fraction]:
    nv = len(V)
    events: list[tuple[Fraction, int]] = []
    for v in V:
        for k in range(v):
            left = (Fraction(k) - delta) / v
            left -= math.floor(left)
            right = (Fraction(k) + delta) / v
            right -= math.floor(right)
            events.append((left, 1))
            events.append((right, -1))
    da: dict[Fraction, int] = {}
    for x, ch in events:
        da[x] = da.get(x, 0) + ch
    assert Fraction(0) not in da
    bps = sorted(da.keys())
    cur = nv
    prev = Fraction(0)
    hist: dict[int, Fraction] = {}
    for x in bps + [Fraction(1)]:
        w = x - prev
        if w > 0:
            hist[cur] = hist.get(cur, Fraction(0)) + w
        if x in da:
            cur += da[x]
        prev = x
    assert cur == nv
    assert sum(hist.values(), Fraction(0)) == Fraction(1)
    return hist


def u_from_roots3(r1: int, r2: int, r3: int) -> list[Fraction]:
    f1, f2, f3 = Fraction(r1), Fraction(r2), Fraction(r3)
    return [1 / f1 + 1 / f2 + 1 / f3, -(1 / (f1 * f2) + 1 / (f1 * f3) + 1 / (f2 * f3)), 1 / (f1 * f2 * f3)]


def check_theorem_1() -> None:
    print("=== Check 1 (Theorem 1): Universal Closed-Form H_{2k+1}(Pois(lam)) Law (all k >= 1) ===")
    for k in range(1, 6):
        for lam in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4)):
            H = [[s_j(i + j, lam) for j in range(1, k + 1)] for i in range(1, k + 1)]
            b = [s_j(i, lam) for i in range(1, k + 1)]
            u = solve_nxn(H, b)
            h_exact = 1 - lam + sum((u[i] * b[i] for i in range(k)), Fraction(0))
            dk = D_k(k, lam)
            assert h_exact == (k + 1 - lam) / dk
            # Verify exact closed-form optimal polynomial r_k^*(a; lam) at a = 0..k+2
            for a in range(k + 3):
                r_sol = 1 - sum((u[i] * (a ** (i + 1)) for i in range(k)), Fraction(0))
                r_formula = sum(
                    (Fraction((-1) ** m * math.comb(a, m)) * D_k(k - m, lam) for m in range(k + 1)),
                    Fraction(0),
                ) / dk
                assert r_sol == r_formula
                # For a >= 2, also verify shifted Charlier identity q_k(a) = sum_{j=0}^k (lam^j/j!)(-1)^(k-j) C(a-2, k-j)
                if a >= 2:
                    q_charlier = sum(
                        (
                            (lam**j / math.factorial(j)) * ((-1) ** (k - j)) * math.comb(a - 2, k - j)
                            for j in range(k + 1)
                        ),
                        Fraction(0),
                    )
                    assert r_formula * dk == q_charlier

    # Exact R_7 (k=3, lam=2) invariants: pure = 3/23, a_{M4} = 0!
    H3 = [[s_j(i + j, Fraction(2)) for j in range(1, 4)] for i in range(1, 4)]
    b3 = [s_j(i, Fraction(2)) for i in range(1, 4)]
    uR7 = solve_nxn(H3, b3)
    assert uR7 == [Fraction(17, 23), Fraction(-15, 92), Fraction(1, 92)]
    vals = [-(a - 1) * (1 - uR7[0] * a - uR7[1] * a**2 - uR7[2] * a**3) ** 2 for a in range(8)]
    c = []
    cur = vals[:]
    for m in range(8):
        c.append(cur[0] / math.factorial(m))
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    pure_7 = sum((c[m] * (2**m) for m in range(8)), Fraction(0))
    a_m4_7 = sum((math.comb(m, 4) * (2 ** (m - 4)) * c[m] for m in range(4, 8)), Fraction(0))
    assert pure_7 == Fraction(3, 23)
    assert a_m4_7 == Fraction(0)
    print(
        f"  PASS: Universal law H_{{2k+1}}(Pois(lam)) = (k+1-lam)/D_k(lam) and shifted Charlier r_k^* "
        f"verified for all k=1..5 x 6 lambdas; R_7 has pure=3/23 ({float(pure_7):.6f}) and exact a_M4=0."
    )


def check_theorem_2() -> None:
    print("=== Check 2 (Theorem 2): Multi-Chamber (K-1)-Cancellation & Inductive Multi-Block Bounds ===")
    # Elementary binomial certificate: (1 + 1/(2m))^m < 7/4 < 2 for all m >= 1
    for m in range(1, 30):
        assert (1 + Fraction(1, 2 * m)) ** m < Fraction(7, 4)
    # K = 2 rational threshold: (6/5)^2 * 3 = 108/25 > 4 => 1 / (3 * r_1^2 * u_2^2) < 1 whenever u_2 >= (6/5)*(n+1)
    assert Fraction(6, 5) ** 2 * 3 == Fraction(108, 25) > 4
    # Verify exact (K-1) cancellation for K = 2..10 equal progressions m = n/K
    for K in range(2, 11):
        m = 5
        n = K * m
        r = Fraction(n - m, 2 * m * (n + 1))
        assert r == Fraction(K - 1, 2 * (n + 1))
        # With R = C*(n+1), h = R/(K-1) => r*h = C/2 independent of K!
        C = Fraction(10)
        h = C * (n + 1) / (K - 1)
        assert r * h == C / 2
    # Verify inductive multi-block half-width soundness on tight T_1 = [1, 3, 4, 7] (m_j=4, ML=1/5 at 1/5) at n = 8
    A1 = [1, 3, 4, 7]
    r_ind = Fraction(8 - 4, (4 + 1) * (8 + 1) * max(A1))
    assert r_ind == Fraction(4, 315)
    for a in A1:
        assert dist_Z(a * Fraction(1, 5)) - a * r_ind >= Fraction(1, 9)
    print(
        "  PASS: Verified (1 + 1/(2m))^m < 7/4 < 2 (m=1..29), K=2 threshold (6/5)^2*3 = 108/25 > 4, "
        "exact (K-1)-cancellation (K=2..10), and inductive multi-block chamber soundness."
    )


def check_theorem_3() -> None:
    print("=== Check 3 (Theorem 3): Live Exact 2-Chamber Multi-Progression & Inductive Block Certifications ===")
    # M1: Two full Wills progressions 11*[1..6] U 17*[1..6] (n = 12, delta = 1/13)
    V_m1 = sorted([11 * k for k in range(1, 7)] + [17 * k for k in range(1, 7)])
    d1 = Fraction(1, 13)
    r1 = Fraction(12 - 6, 2 * 6 * 13)
    t1 = (d1 + (1 - d1) / 6) / 2
    wm1, _, lm1 = exact_tilted_2d(11, 17, t1, t1, r1, r1, [], d1)
    h1 = exact_histogram(V_m1, d1)
    m_star_1 = 1 + 3 * (12 - 2) * d1
    q1 = sum((-(a - 1) * (a - m_star_1) ** 2 / m_star_1**2 * w for a, w in h1.items()), Fraction(0))
    r5_1 = sum((-Fraction(1, 324) * (a - 1) * (a - 3) ** 2 * (a - 6) ** 2 * w for a, w in h1.items()), Fraction(0))
    u1p, u2p = Fraction(128, 305), Fraction(-8, 305)
    z5p_1 = sum((-(a - 1) * (1 - u1p * a - u2p * a**2) ** 2 * w for a, w in h1.items()), Fraction(0))
    assert q1 < 0 and r5_1 < 0 and z5p_1 < 0 and wm1 > 0 and wm1 == lm1
    # Verify Theorem 2A analytic threshold ALSO fires: u2 = 17 > (6/5)*13
    assert Fraction(17) > Fraction(6, 5) * 13
    print(
        f"  M1 [11*[1..6] U 17*[1..6], n=12]: Unif Q={float(q1):+.4f}, R5={float(r5_1):+.4f}, Z5+={float(z5p_1):+.4f} "
        f"| 2-Chamber Tilt = {float(wm1):+.4f} > 0 (exact = tilted lonely!)"
    )

    # M2: Two progressions 11*[1..5] U 17*[1..5] + 5-prime tail [41, 47, 53, 59, 61] (n = 15, delta = 1/16)
    V_m2_tail = [41, 47, 53, 59, 61]
    V_m2 = sorted([11 * k for k in range(1, 6)] + [17 * k for k in range(1, 6)] + V_m2_tail)
    d2 = Fraction(1, 16)
    r2 = Fraction(15 - 5, 2 * 5 * 16)
    t2 = (d2 + (1 - d2) / 5) / 2
    wm2, te2, lm2 = exact_tilted_2d(11, 17, t2, -t2, r2, r2, V_m2_tail, d2)
    mk2 = wm2 - sum(te2, Fraction(0))
    h2 = exact_histogram(V_m2, d2)
    m_star_2 = 1 + 3 * (15 - 2) * d2
    q2 = sum((-(a - 1) * (a - m_star_2) ** 2 / m_star_2**2 * w for a, w in h2.items()), Fraction(0))
    r5_2 = sum((-Fraction(1, 324) * (a - 1) * (a - 3) ** 2 * (a - 6) ** 2 * w for a, w in h2.items()), Fraction(0))
    assert q2 < 0 and r5_2 < 0 and mk2 > 0 and mk2 == lm2
    print(
        f"  M2 [11*[1..5] U 17*[1..5] + 5p, n=15]: Unif Q={float(q2):+.4f}, R5={float(r5_2):+.4f} "
        f"| 2-Chamber Tilt Markov (1/8,-1/8) = {float(mk2):+.4f} > 0 (exact = tilted lonely!)"
    )

    # M3: Inductive Rosenfeld multi-block 5*[1,3,4,7] U 47*[1,3,4,7] (n = 8, delta = 1/9)
    V_m3 = sorted([5 * a for a in (1, 3, 4, 7)] + [47 * a for a in (1, 3, 4, 7)])
    d3 = Fraction(1, 9)
    r3 = (Fraction(1, 5) - d3) / 7
    wm3, _, lm3 = exact_tilted_2d(5, 47, Fraction(1, 5), Fraction(1, 5), r3, r3, [], d3)
    h3 = exact_histogram(V_m3, d3)
    m_star_3 = 1 + 3 * (8 - 2) * d3
    q3 = sum((-(a - 1) * (a - m_star_3) ** 2 / m_star_3**2 * w for a, w in h3.items()), Fraction(0))
    assert q3 < 0 and wm3 > 0 and wm3 == lm3
    assert Fraction(1, 3) / (r3**2 * 47**2) < 1  # Theorem 2B analytic bound also fires!
    print(
        f"  M3 [5*T_1 U 47*T_1, n=8]: Unif Q={float(q3):+.4f} "
        f"| Inductive 2-Chamber Tilt = {float(wm3):+.4f} > 0 (exact = tilted lonely!)"
    )


def check_theorem_4() -> None:
    print("=== Check 4 (Theorem 4): Breaking Almost-Wills [1..9, 11] via Degree-7 Sieves ===")
    u_2610 = u_from_roots3(2, 6, 10)
    u_3610 = u_from_roots3(3, 6, 10)
    benchmarks = [
        ("Almost-Wills [1..9, 11]", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]),
        ("Almost-Wills [1..5, 7]", [1, 2, 3, 4, 5, 7]),
        ("Primes n=10 [2..29]", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
        ("Primes n=12 [2..37]", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]),
        ("Dense 12 in [1..35]", [1, 2, 5, 6, 10, 11, 14, 15, 20, 23, 28, 30]),
    ]
    for label, V in benchmarks:
        d = Fraction(1, len(V) + 1)
        hist = exact_histogram(V, d)
        g = hist.get(0, Fraction(0))

        def sh(j: int) -> Fraction:
            return sum((Fraction(a**j * (a - 1)) * w for a, w in hist.items()), Fraction(0))

        Hh = [[sh(i + j) for j in range(1, 4)] for i in range(1, 4)]
        bh = [sh(i) for i in range(1, 4)]
        uh = solve_nxn(Hh, bh)
        h7 = 1 - sum((Fraction(a) * w for a, w in hist.items()), Fraction(0)) + sum((uh[i] * bh[i] for i in range(3)), Fraction(0))

        w_2610 = sum((-(a - 1) * (1 - u_2610[0] * a - u_2610[1] * a**2 - u_2610[2] * a**3) ** 2 * w for a, w in hist.items()), Fraction(0))
        w_3610 = sum((-(a - 1) * (1 - u_3610[0] * a - u_3610[1] * a**2 - u_3610[2] * a**3) ** 2 * w for a, w in hist.items()), Fraction(0))
        assert 0 < w_3610 <= h7 <= g
        assert 0 < w_2610 <= h7 <= g
        print(
            f"  PASS [{label:24s}]: g={float(g):.5f} | H_7={float(h7):+.5f} ({100*float(h7/g):.1f}%) "
            f"| W_(2,6,10)={float(w_2610):+.5f} | W_(3,6,10)={float(w_3610):+.5f}"
        )


def main() -> None:
    t0 = time.perf_counter()
    check_theorem_1()
    check_theorem_2()
    check_theorem_3()
    check_theorem_4()
    elapsed = time.perf_counter() - t0
    print(f"\nALL 4 CHECKS PASSED (100% exact Fraction/integer arithmetic) in {elapsed:.2f}s.")


if __name__ == "__main__":
    main()
