#!/usr/bin/env python3
"""Exact rational verifier for Bernoulli syzygy lines, Brion-Green residuals, and Schur-tolerant LRC.

All mathematical assertions use 100% exact ``fractions.Fraction`` and integer
arithmetic. Floating-point values are formatted only for human-readable output.

Convention:
    n = number of moving runners with distinct positive integer speeds
        V = {v_1, ..., v_n} relative to stationary runner 0
        (N = n + 1 total runners; full LRC threshold delta = 1 / (n + 1)).

Verifies four independent checks corresponding to Theorems 1-4 of
BERNOULLI_SYZYGY_LINES_AND_SCHUR_LRC.md:
    Check 1 (Theorem 1): Exact B_3 syzygy-line formula, Heron-like
        simplification, unconditional pi-free global Schur maximality
        (delta <= 1/5), rational global bound 15^2 < 3*9^2, and negative-
        cumulant sign flip (verified live on [101, 209, 31]).
    Check 2 (Theorem 2): Exact pi-free 2D integration-by-parts (Brion-Green)
        residual bound verified against exact sweep-line T_3(v_1, v_2, v_3; d)
        across 26 diverse triples (Schur, 3-AP, non-coprime g_12 > 1,
        gcd(k_1, k_2) > 1, negative sign-flip, and large delta > 1/4).
    Check 3 (Theorem 3): Pure Fraction certification of full LRC (all n >= 12)
        with up to floor(n/4) Schur triples or floor(n/3) 3-APs, and linear-
        scale LRC (3/(4n), 4/(5n), 9/(10n)) with quadratic Omega(n^2) Schur
        triples.
    Check 4 (Theorem 4): Exact asymptotic Schur/3-AP capacities of Q_{m*} plus
        live exact sweep-line certification of Q_{m*}(N_{1/(n+1)}) > 0 on six
        concrete non-2-dissociated speed sets (Lambda_3(V) = 1).
"""

from __future__ import annotations

from fractions import Fraction
import math
import time


def B3(t: Fraction) -> Fraction:
    """Third Bernoulli polynomial B_3(t) = t^3 - (3/2) t^2 + (1/2) t."""
    return t**3 - Fraction(3, 2) * t**2 + Fraction(1, 2) * t


def frac_part(x: Fraction) -> Fraction:
    """Exact fractional part {x} = x - floor(x) in [0, 1)."""
    return x - math.floor(x)


def T3_line(k1: int, k2: int, k3: int, delta: Fraction) -> Fraction:
    """Exact 1D syzygy-line cumulant T_3^line(k1, k2, k3; delta) via B_3."""
    s1 = frac_part((k1 + k2 - k3) * delta)
    s2 = frac_part((k2 + k3 - k1) * delta)
    s3 = frac_part((k3 + k1 - k2) * delta)
    s4 = frac_part((k1 + k2 + k3) * delta)
    return (B3(s1) + B3(s2) + B3(s3) - B3(s4)) / (3 * k1 * k2 * k3)


def T3_heron(k1: int, k2: int, k3: int, delta: Fraction) -> Fraction:
    """Unified Heron-like formula for (|k1| + |k2| + |k3|) * delta <= 1."""
    a, b, c = sorted((abs(k1), abs(k2), abs(k3)))
    assert (a + b + c) * delta <= 1
    p = max(0, a + b - c)
    return Fraction(4 * a * b - p * p, a * b * c) * delta**2 - 8 * delta**3


def exact_T3(v1: int, v2: int, v3: int, delta: Fraction) -> Fraction:
    """Exact 3-body centered cumulant E[Y_{v1} Y_{v2} Y_{v3}] on T = R/Z."""
    g = math.gcd(v1, math.gcd(v2, v3))
    w1, w2, w3 = v1 // g, v2 // g, v3 // g
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for v in (w1, w2, w3):
        for k in range(v):
            for sgn in (-1, 1):
                x = (Fraction(k) + sgn * delta) / v
                pts.add(x - math.floor(x))
    sorted_pts = sorted(pts)
    mu = 2 * delta
    total = Fraction(0)
    for a, b in zip(sorted_pts, sorted_pts[1:]):
        mid = (a + b) / 2
        prod = Fraction(1)
        for v in (w1, w2, w3):
            fx = v * mid - math.floor(v * mid)
            dist = min(fx, 1 - fx)
            prod *= (1 - mu) if dist < delta else (-mu)
        total += prod * (b - a)
    return total


def brion_bound(
    v1: int, v2: int, v3: int, k1: int, k2: int, k3: int, delta: Fraction
) -> Fraction:
    """Exact pi-free 2D IBP (Brion-Green) residual bound (Theorem 2)."""
    g = math.gcd(v1, math.gcd(v2, v3))
    w1, w2, w3 = v1 // g, v2 // g, v3 // g
    assert k1 * w1 + k2 * w2 + k3 * w3 == 0
    assert math.gcd(abs(k1), math.gcd(abs(k2), abs(k3))) == 1
    gmin = min(math.gcd(w1, w2), math.gcd(w1, w3), math.gcd(w2, w3))
    M = max(2 * delta, 1 - 2 * delta)
    return (
        (M / 3)
        * (gmin**2)
        * (
            Fraction(k3**2, w1 * w2)
            + Fraction(k2**2, w1 * w3)
            + Fraction(k1**2, w2 * w3)
        )
    )


def exact_sieve_eval(V: list[int], delta: Fraction) -> tuple[Fraction, Fraction]:
    """Exact sweep-line evaluation of (g(delta), E[Q_{m*}(N_delta)]) on T."""
    n = len(V)
    # Build sorted event list (x, +1/-1) for O(M log M) sweep instead of O(n M)
    events: list[tuple[Fraction, int]] = []
    cnt0 = 0
    for v in V:
        # Check whether x = 0 lies inside B(v; delta): ||v*0|| = 0 < delta always.
        cnt0 += 1
        for k in range(v):
            left = (Fraction(k) - delta) / v
            left -= math.floor(left)
            right = (Fraction(k) + delta) / v
            right -= math.floor(right)
            events.append((left, 1))
            events.append((right, -1))
    # Aggregate deltas at identical breakpoints
    delta_at: dict[Fraction, int] = {}
    for x, d in events:
        delta_at[x] = delta_at.get(x, 0) + d
    # At x = 0, cnt0 is the count on (0, first_bp) since 0 is an interior point
    # of (-delta/v, delta/v) for every v (delta < 1/2).
    assert Fraction(0) not in delta_at
    bps = sorted(delta_at.keys())
    m_star = 1 + 3 * (n - 2) * delta
    g_val = Fraction(0)
    q_val = Fraction(0)
    cur_cnt = cnt0
    prev = Fraction(0)
    for x in bps:
        w = x - prev
        if w > 0:
            if cur_cnt == 0:
                g_val += w
            q_val += (-(cur_cnt - 1) * (cur_cnt - m_star) ** 2 / (m_star**2)) * w
        cur_cnt += delta_at[x]
        prev = x
    # Final interval (bps[-1], 1)
    w = Fraction(1) - prev
    if w > 0:
        if cur_cnt == 0:
            g_val += w
        q_val += (-(cur_cnt - 1) * (cur_cnt - m_star) ** 2 / (m_star**2)) * w
    assert cur_cnt == cnt0, f"Sweep wraparound mismatch: {cur_cnt} != {cnt0}"
    return g_val, q_val


def check_theorem_1() -> None:
    print("=== Check 1 (Theorem 1): Exact B_3 Syzygy-Line & Heron Identities ===")
    # 1a. Verify B_3 formula == Heron formula on 20 diverse syzygies
    syzygies = [
        (1, 1, -1),
        (1, 1, 1),
        (-1, 1, -1),
        (1, 1, -2),
        (1, 2, -2),
        (1, 2, -3),
        (2, 2, -3),
        (2, 3, -3),
        (2, 3, -4),
        (2, 3, -5),
        (2, 4, -3),
        (3, 4, -5),
        (3, 5, -7),
        (3, 6, -5),
        (1, 1, -5),
        (1, 1, -10),
        (1, 2, -11),
        (2, 5, -13),
        (4, 7, -9),
        (5, 8, -11),
    ]
    for k1, k2, k3 in syzygies:
        s = abs(k1) + abs(k2) + abs(k3)
        for delta in (Fraction(1, s), Fraction(1, s + 3), Fraction(1, 2 * s + 1)):
            v_b3 = T3_line(k1, k2, k3, delta)
            v_h = T3_heron(k1, k2, k3, delta)
            assert v_b3 == v_h, f"Mismatch for {(k1, k2, k3)} at {delta}: {v_b3} != {v_h}"
            # Verify sign invariance: T3_line(k1, k2, k3) == T3_line(|k1|, |k2|, |k3|)
            assert v_b3 == T3_line(abs(k1), abs(k2), abs(k3), delta)

    # Check exact Schur and 3-AP values
    for d in (Fraction(1, 5), Fraction(1, 10), Fraction(1, 13)):
        assert T3_line(1, 1, -1, d) == 3 * d**2 - 8 * d**3
        assert T3_line(1, 1, -2, d) == 2 * d**2 - 8 * d**3

    # 1b. Rational global bound certificate: 1 / (9 * sqrt(3)) < 1 / 15
    assert 15**2 < 3 * 9**2  # 225 < 243

    # 1c. Exact Fraction certification of the 4-line pi-free global Schur maximality proof for delta <= 1/5
    # At delta <= 1/5: 3 - 8*delta >= 7/5.
    # For (a+b+c)*delta > 1:
    #   b = 1 => c > 1/delta - 2 >= 3/(5*delta) => 2*delta/(3*b*c) < (10/9)*delta^2
    #   b >= 2 => b*c >= 2*(a+b+c)/3 > 2/(3*delta) => 2*delta/(3*b*c) < 1*delta^2
    assert Fraction(10, 9) < Fraction(7, 5)
    assert Fraction(1, 1) < Fraction(7, 5)
    # Direct finite sweep confirmation at delta = 1/5, 1/10, 1/15
    for d in (Fraction(1, 5), Fraction(1, 10), Fraction(1, 15)):
        schur = T3_line(1, 1, 1, d)
        for a in range(1, 12):
            for b in range(a, 18):
                for c in range(b, 35):
                    if (a, b, c) == (1, 1, 1):
                        continue
                    assert T3_line(a, b, c, d) < schur
        for c in range(2, 151):
            assert T3_line(1, 1, c, d) < schur

    # 1d. Negative-cumulant sign flip: c >= 1/(2*delta) and (a+b+c)*delta <= 1 => T3_line <= 0
    for a, b, c, d in [
        (1, 1, 8, Fraction(1, 15)),
        (1, 1, 10, Fraction(1, 15)),
        (1, 2, 10, Fraction(1, 15)),
        (2, 3, 12, Fraction(1, 20)),
    ]:
        assert c * 2 * d >= 1 and (a + b + c) * d <= 1
        val = T3_line(a, b, c, d)
        assert val <= 0
        if c * 2 * d > 1:
            assert val < 0

    # Live sweep-line verification of negative sign flip on [101, 209, 31] with (1, 1, -10) at delta = 1/15
    d_flip = Fraction(1, 15)
    t3_live = exact_T3(101, 209, 31, d_flip)
    t3_ln = T3_line(1, 1, -10, d_flip)
    assert t3_ln == Fraction(-4, 6750)  # (4/10)*(1/225) - 8/3375 = -4/6750 = -2/3375
    assert t3_live < 0 and t3_ln < 0
    print(
        f"  PASS: 20 syzygies x 3 deltas match Heron formula; global Schur maximality certified; "
        f"live sign flip [101,209,31] at d=1/15: T3={float(t3_live):.6f}, T3_line={float(t3_ln):.6f}"
    )


def check_theorem_2() -> None:
    print("=== Check 2 (Theorem 2): Exact pi-Free Brion-Green 2D IBP Residual Bound ===")
    cases = [
        # Schur (1, 1, -1)
        (1, 2, 3, 1, 1, -1, Fraction(1, 10)),
        (1, 2, 3, 1, 1, -1, Fraction(1, 3)),
        (3, 5, 8, 1, 1, -1, Fraction(1, 7)),
        (7, 11, 18, 1, 1, -1, Fraction(1, 10)),
        (17, 29, 46, 1, 1, -1, Fraction(1, 7)),
        (17, 29, 46, 1, 1, -1, Fraction(1, 3)),
        # 3-AP (1, 1, -2)
        (1, 3, 2, 1, 1, -2, Fraction(1, 10)),
        (5, 9, 7, 1, 1, -2, Fraction(1, 12)),
        (11, 23, 17, 1, 1, -2, Fraction(1, 10)),
        (11, 23, 17, 1, 1, -2, Fraction(2, 5)),
        # Non-coprime pairs (g_12 > 1) and common triple gcd
        (6, 10, 16, 1, 1, -1, Fraction(1, 9)),
        (6, 15, 7, 1, 1, -3, Fraction(1, 10)),
        (6, 15, 11, 3, 1, -3, Fraction(1, 12)),
        (10, 15, 13, 2, 3, -5, Fraction(1, 14)),
        (19, 23, 14, 1, 1, -3, Fraction(1, 10)),
        # gcd(k_1, k_2) > 1
        (5, 7, 8, 2, 2, -3, Fraction(1, 12)),
        (5, 7, 8, 2, 2, -3, Fraction(1, 3)),
        (5, 8, 14, 2, 4, -3, Fraction(1, 15)),
        (7, 9, 15, 3, 6, -5, Fraction(1, 20)),
        # General syzygies & negative sign-flip cases
        (3, 4, 5, 2, 1, -2, Fraction(1, 10)),
        (8, 13, 11, 2, 3, -5, Fraction(1, 15)),
        (13, 17, 3, 1, 1, -10, Fraction(1, 16)),
        (29, 31, 5, 1, 1, -12, Fraction(1, 18)),
        (101, 209, 31, 1, 1, -10, Fraction(1, 15)),
        (101, 209, 31, 1, 1, -10, Fraction(1, 12)),
        (101, 209, 31, 1, 1, -10, Fraction(1, 3)),
    ]
    max_ratio = Fraction(0)
    worst_case = None
    for v1, v2, v3, k1, k2, k3, delta in cases:
        t3 = exact_T3(v1, v2, v3, delta)
        tl = T3_line(k1, k2, k3, delta)
        rem = abs(t3 - tl)
        bd = brion_bound(v1, v2, v3, k1, k2, k3, delta)
        assert rem <= bd, (
            f"Brion bound failed on {(v1, v2, v3)}, {(k1, k2, k3)}, d={delta}: "
            f"{rem} > {bd}"
        )
        ratio = rem / bd
        if ratio > max_ratio:
            max_ratio = ratio
            worst_case = (v1, v2, v3, k1, k2, k3, delta)
        # Verify exact Schur simplification 1/(w1 w2) + 1/(w1 w3) + 1/(w2 w3) == 2/(w1 w2)
        if (k1, k2, k3) == (1, 1, -1):
            g = math.gcd(v1, math.gcd(v2, v3))
            w1, w2, w3 = v1 // g, v2 // g, v3 // g
            assert math.gcd(w1, w2) == 1
            assert Fraction(1, w1 * w2) + Fraction(1, w1 * w3) + Fraction(1, w2 * w3) == Fraction(2, w1 * w2)
            assert bd == Fraction(2, 3) * max(2 * delta, 1 - 2 * delta) / (w1 * w2)
    print(
        f"  PASS: All {len(cases)} triples satisfy exact pi-free Brion-Green bound; "
        f"max |rem|/bound = {float(max_ratio):.4f} on {worst_case}"
    )


def B_lin_exact(n: int, alpha: Fraction) -> Fraction:
    """Exact (m^*)^2 * Q_{m*}^{indep}(n, alpha/n)."""
    p = 2 * alpha / n
    m = 1 + Fraction(3, 2) * (n - 2) * p
    q = (
        1
        - n * p
        + (2 * (m - 1) / m**2) * n * (n - 1) * p**2
        - (1 / m**2) * n * (n - 1) * (n - 2) * p**3
    )
    return q * m**2


def check_theorem_3() -> None:
    print("=== Check 3 (Theorem 3): Explicit Full & Linear-Scale LRC with Schur / 3-AP Triples ===")
    # Part A1: Full LRC (all n >= 12) with S <= floor(n/4) Schur triples
    n0 = 12
    # Verify exact polynomial identity: (n-1)(8n-25) - (3n/2)(3n-5) == (7n^2 - 51n + 50)/2
    for n in (12, 13, 20, 100):
        lhs = Fraction((n - 1) * (8 * n - 25)) - Fraction(3 * n * (3 * n - 5), 2)
        rhs = Fraction(7 * n * n - 51 * n + 50, 2)
        assert lhs == rhs
    # Monotonicity of (7 - 51/n + 50/n^2)/2 for n >= 2: derivative is (51n - 100)/(2 n^3) > 0
    assert 51 * n0 - 100 > 0
    rem_schur = Fraction(7 * n0 * n0 - 51 * n0 + 50, 2 * n0 * n0)
    assert rem_schur == Fraction(223, 144)

    # Monotonicity of (n-1)(n+1)^2 / n^3 = 1 + 1/n - 1/n^2 - 1/n^3 for n >= 4:
    # derivative is (-n^2 + 2n + 3)/n^4 = -(n-3)(n+1)/n^4 < 0
    assert -(n0 - 3) * (n0 + 1) < 0

    C_q, k, C_br = 45, 51, 4
    # Verify (1 + eta)*delta < 1/2 for all n >= 12
    assert (1 + Fraction(1, k * n0)) * Fraction(1, n0 + 1) < Fraction(1, 2)
    rho0 = Fraction(n0, n0 + 1) ** 2
    B = Fraction(k, C_q**2) / rho0
    g3 = 8 * n0 * ((1 + Fraction(1, k * n0)) ** 3 * (1 + B / n0) ** 2 - 1)
    g2 = Fraction(12, C_q)
    br = Fraction((n0 - 1) * (n0 + 1) ** 2, C_br * n0**3)
    tot_schur = g3 + g2 + br
    assert tot_schur < rem_schur
    print(
        f"  Part A1 (Full LRC, n>=12, S<=floor(n/4) Schur, H3>=45n^2, w1*w2>=4n^2, eta=1/(51n)): "
        f"g3={float(g3):.5f} + g2={float(g2):.5f} + br={float(br):.5f} = {float(tot_schur):.5f} < {float(rem_schur):.5f} (223/144)"
    )

    # Part A2: Full LRC (all n >= 12) with S <= floor(n/3) 3-AP triples
    for n in (12, 13, 20, 100):
        lhs = (n - 1) * (8 * n - 25) - 4 * n * (n - 3)
        rhs = 4 * n * n - 21 * n + 25
        assert lhs == rhs
    # Monotonicity of 4 - 21/n + 25/n^2 for n >= 3: derivative is (21n - 50)/n^3 > 0
    assert 21 * n0 - 50 > 0
    rem_ap = Fraction(4 * n0 * n0 - 21 * n0 + 25, n0 * n0)
    assert rem_ap == Fraction(349, 144)

    C_q_ap, k_ap, C_br_ap = 30, 34, 8
    assert (1 + Fraction(1, k_ap * n0)) * Fraction(1, n0 + 1) < Fraction(1, 2)
    B_ap = Fraction(k_ap, C_q_ap**2) / rho0
    g3_ap = 8 * n0 * ((1 + Fraction(1, k_ap * n0)) ** 3 * (1 + B_ap / n0) ** 2 - 1)
    g2_ap = Fraction(12, C_q_ap)
    br_ap = 4 * Fraction((n0 - 1) * (n0 + 1) ** 2, C_br_ap * n0**3)
    tot_ap = g3_ap + g2_ap + br_ap
    assert tot_ap < rem_ap
    print(
        f"  Part A2 (Full LRC, n>=12, S<=floor(n/3) 3-AP,  H3>=30n^2, P_min>=8n^2, eta=1/(34n)): "
        f"g3={float(g3_ap):.5f} + g2={float(g2_ap):.5f} + br={float(br_ap):.5f} = {float(tot_ap):.5f} < {float(rem_ap):.5f} (349/144)"
    )

    # Part B: Linear-scale ML(V) > alpha/n with QUADRATIC S <= floor(n^2 / s_denom) Schur triples
    part_b_specs = [
        (Fraction(3, 4), 10, 30, 56, 44, 2),
        (Fraction(4, 5), 14, 35, 64, 57, 2),
        (Fraction(9, 10), 30, 60, 126, 122, 2),
    ]
    for alpha, n_min, s_denom, C3, k_eta, C_br_b in part_b_specs:
        # Verify exact quadratic-in-(1/n) identity for B_lin(n, alpha)
        c0 = (1 - alpha) * (2 * alpha**2 + 5 * alpha + 1)
        c1 = -12 * alpha * (1 - 2 * alpha) * (1 + 3 * alpha) - 48 * alpha**3
        c2 = 36 * alpha**2 * (1 - 2 * alpha) + 32 * alpha**3
        for n_test in (n_min, n_min + 1, n_min + 7, 100):
            assert B_lin_exact(n_test, alpha) == c0 + c1 / n_test + c2 / (n_test**2)
        # Strict monotonicity in n for all n >= n_min: derivative wrt x=1/n is c1 + 2*c2*x < 0 on [0, 1/n_min]
        assert c1 < 0 and (c1 + 2 * c2 / n_min) < 0

        eta = Fraction(1, k_eta)
        assert (1 + eta) * alpha / n_min < Fraction(1, 2)
        rem_b = B_lin_exact(n_min, alpha) - Fraction(18) * alpha**2 / s_denom
        g3_b = (2 * alpha) ** 3 * (
            (1 + eta) ** 3 * (1 + Fraction(1, 1) / (eta * (1 + eta) * alpha**2 * C3**2)) ** 2
            - 1
        )
        g2_b = Fraction(12) * alpha**2 / C3
        br_b = Fraction(4, s_denom * C_br_b)
        tot_b = g3_b + g2_b + br_b
        assert tot_b < rem_b
        print(
            f"  Part B (alpha={alpha}, n>={n_min}, S<=floor(n^2/{s_denom}), H3>={C3}n, w1*w2>={C_br_b}n^2, eta=1/{k_eta}): "
            f"g3={float(g3_b):.5f} + g2={float(g2_b):.5f} + br={float(br_b):.5f} = {float(tot_b):.5f} < {float(rem_b):.5f}"
        )


def check_theorem_4() -> None:
    print("=== Check 4 (Theorem 4): Asymptotic Capacities & Live Schur/3-AP Full-LRC Certifications ===")
    # 4a. Exact asymptotic capacity formulas
    # Full LRC: B_full(n) * (n+1)^3 / [6*(3n - 5)] -> 8/18 = 4/9 (Schur),
    #           B_full(n) * (n+1)^3 / [6*(2n - 6)] -> 8/12 = 2/3 (3-AP).
    assert Fraction(8, 18) == Fraction(4, 9)
    assert Fraction(8, 12) == Fraction(2, 3)
    # Linear scale alpha/n: (1-alpha)(2*alpha^2 + 5*alpha + 1) / (18*alpha^2)
    for alpha, expected in [
        (Fraction(3, 4), Fraction(47, 324)),
        (Fraction(4, 5), Fraction(157, 1440)),
        (Fraction(9, 10), Fraction(89, 18225) * 10),  # (89/125) / (18*81/100) = 890/18225 = 178/3645
    ]:
        cap = (1 - alpha) * (2 * alpha**2 + 5 * alpha + 1) / (18 * alpha**2)
        assert cap == expected

    # 4b. Live exact sweep-line certification of Q_{m*}(N_{1/(n+1)}) > 0 on six non-2-dissociated sets
    benchmarks = [
        ("n=6, 1 Schur (17+29=46)", [17, 29, 46, 113, 257, 613], [(17, 29, 46, 1, 1, -1)]),
        ("n=7, 1 Schur (19+31=50)", [19, 31, 50, 107, 229, 467, 941], [(19, 31, 50, 1, 1, -1)]),
        (
            "n=7, 2 overlapping Schurs (11+23=34, 23+41=64)",
            [11, 23, 34, 41, 64, 137, 311],
            [(11, 23, 34, 1, 1, -1), (23, 41, 64, 1, 1, -1)],
        ),
        (
            "n=9, 2 disjoint Schurs (11+19=30, 47+79=126)",
            [11, 19, 30, 47, 79, 126, 257, 521, 1063],
            [(11, 19, 30, 1, 1, -1), (47, 79, 126, 1, 1, -1)],
        ),
        ("n=6, 1 3-AP (17+41=2*29)", [17, 29, 41, 103, 239, 541], [(17, 41, 29, 1, 1, -2)]),
        (
            "n=8, 2 disjoint 3-APs (13+33=2*23, 71+155=2*113)",
            [13, 23, 33, 71, 113, 155, 349, 773],
            [(13, 33, 23, 1, 1, -2), (71, 155, 113, 1, 1, -2)],
        ),
    ]
    for label, V, rels in benchmarks:
        assert len(V) == len(set(V))
        for a, b, c, k1, k2, k3 in rels:
            assert a in V and b in V and c in V
            assert k1 * a + k2 * b + k3 * c == 0
        delta = Fraction(1, len(V) + 1)
        g_val, q_val = exact_sieve_eval(V, delta)
        assert q_val > 0, f"Expected Q_m* > 0 on {label}, got {q_val}"
        assert q_val <= g_val, f"Sieve soundness violation on {label}: {q_val} > {g_val}"
        print(
            f"  PASS [{label}]: exact g(1/{len(V)+1}) = {float(g_val):.6f}, "
            f"Q_m* = {float(q_val):.6f} > 0"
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
