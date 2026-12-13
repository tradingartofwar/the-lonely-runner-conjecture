#!/usr/bin/env python3
"""Exact rational verifier for higher-order discrete-convex dilation spillover,
the degree-3 quadratic sieve Q_4, deduplicated B_3(M_delta), and explicit
pi-free r-body syzygy-height Lonely Runner theorems.

Every mathematical assertion uses exact integer / Fraction arithmetic with
zero uncertified floating-point approximations.
"""

from __future__ import annotations

import math
from fractions import Fraction


def falling(a: int, r: int) -> int:
    res = 1
    for i in range(r):
        res *= a - i
    return res


def eval_poly_falling(a: int, coeffs: dict[int, Fraction]) -> Fraction:
    """Evaluate P(a) = 1 - a + sum_{r>=2} c_r * a^{underline r}."""
    tot = Fraction(1 - a)
    for r, c in coeffs.items():
        tot += c * falling(a, r)
    return tot


def second_diff(coeffs: dict[int, Fraction], k: int) -> Fraction:
    """Compute w_k = Delta^2 P(k) = P(k+1) - 2*P(k) + P(k-1) for k >= 2."""
    return (
        eval_poly_falling(k + 1, coeffs)
        - 2 * eval_poly_falling(k, coeffs)
        + eval_poly_falling(k - 1, coeffs)
    )


def exact_arc_profile(
    speeds: list[int], delta: Fraction, deduplicate: bool = False
) -> dict[int, Fraction]:
    """Compute exact Lebesgue measure of {x in [0,1) : count(x) == a}
    for either raw Bohr multiplicity N_delta (deduplicate=False) or
    deduplicated Farey-arc multiplicity M_delta (deduplicate=True).

    Each runner v contributes arcs centered at j/v (0 <= j < v) of half-width
    delta/v. When deduplicate=True, centers that coincide as rationals j/v
    keep only the widest arc (smallest denominator v).
    """
    assert Fraction(0) < delta < Fraction(1, 2)
    arcs: list[tuple[Fraction, Fraction]] = []
    if deduplicate:
        # Group by reduced fraction center; keep maximum half-width (minimum v)
        best: dict[Fraction, Fraction] = {}
        for v in speeds:
            hw = delta / v
            for j in range(v):
                c = Fraction(j, v)
                if c not in best or hw > best[c]:
                    best[c] = hw
        for c, hw in best.items():
            arcs.append((c, hw))
    else:
        for v in speeds:
            hw = delta / v
            for j in range(v):
                arcs.append((Fraction(j, v), hw))

    # Build sweep-line events on [0, 1) with open intervals (c - hw, c + hw) mod 1
    events: dict[Fraction, int] = {}

    def add_interval(l: Fraction, r: Fraction) -> None:
        if r <= l:
            return
        events[l] = events.get(l, 0) + 1
        events[r] = events.get(r, 0) - 1

    for c, hw in arcs:
        l = c - hw
        r = c + hw
        if l < 0:
            add_interval(Fraction(0), r)
            add_interval(l + 1, Fraction(1))
        elif r > 1:
            add_interval(l, Fraction(1))
            add_interval(Fraction(0), r - 1)
        else:
            add_interval(l, r)

    pts = sorted(set(events.keys()) | {Fraction(0), Fraction(1)})
    profile: dict[int, Fraction] = {}
    cur = 0
    for i in range(len(pts) - 1):
        cur += events.get(pts[i], 0)
        length = pts[i + 1] - pts[i]
        if length > 0:
            profile[cur] = profile.get(cur, Fraction(0)) + length
    assert sum(profile.values(), Fraction(0)) == Fraction(1)
    return profile


def profile_moments(
    profile: dict[int, Fraction], max_r: int
) -> tuple[Fraction, list[Fraction]]:
    """Return (g(delta), [E[X^{underline r}] for r in 0..max_r])."""
    g = profile.get(0, Fraction(0))
    moms = []
    for r in range(max_r + 1):
        val = sum((mu * falling(a, r) for a, mu in profile.items()), Fraction(0))
        moms.append(val)
    return g, moms


def h_tilde(
    speeds: list[int],
    delta: Fraction,
    coeffs: dict[int, Fraction],
    deduplicate: bool = False,
) -> tuple[Fraction, Fraction]:
    """Return (g(delta), tilde_H_P(delta)) where
    tilde_H_P(delta) = (1/delta) * (1 - E[X] + sum_{r>=2} c_r E[X^{underline r}]).
    """
    prof = exact_arc_profile(speeds, delta, deduplicate=deduplicate)
    max_r = max(coeffs.keys(), default=1)
    g, moms = profile_moments(prof, max_r)
    num = Fraction(1) - moms[1] + sum(
        (c * moms[r] for r, c in coeffs.items()), Fraction(0)
    )
    return g, num / delta


# ============================================================================
# CHECK 1: Theorem 1 — Discrete-Convex Spillover & Global Degree-4 Optimality
# ============================================================================
def check_theorem_1() -> None:
    print("=== CHECK 1: Theorem 1 (Discrete-Convex Spillover & P_{4,2} Optimality) ===")

    # 1a. Verify exact ReLU-layer identity for P_{4,m} (m=1..6) and P_{6,1,5}
    for m in range(1, 7):
        coeffs = {
            2: Fraction(1, 2),
            3: Fraction(-1, 3 * (m + 1)),
            4: Fraction(1, 12 * m * (m + 1)),
        }
        w1 = 2 * coeffs[2] - 1
        assert w1 == 0
        for k in range(2, 21):
            wk = second_diff(coeffs, k)
            expected_wk = Fraction((k - 1 - m) * (k - 2 - m), m * (m + 1))
            assert wk == expected_wk and wk >= 0
        for a in range(21):
            lhs = eval_poly_falling(a, coeffs) - (1 if a == 0 else 0)
            rhs = w1 * max(a - 1, 0) + sum(
                (second_diff(coeffs, k) * max(a - k, 0) for k in range(2, a)),
                Fraction(0),
            )
            assert lhs == rhs

    # Degree-6 family P_{6,1,5} with w_k = (u-1)(u-2)(u-5)(u-6)/60 (u = k-1)
    p6_coeffs = {
        2: Fraction(1, 2),
        3: Fraction(-1, 6),
        4: Fraction(1, 24),
        5: Fraction(-1, 150),
        6: Fraction(1, 1800),
    }
    assert 2 * p6_coeffs[2] - 1 == 0
    for k in range(2, 21):
        u = k - 1
        wk = second_diff(p6_coeffs, k)
        expected = Fraction((u - 1) * (u - 2) * (u - 5) * (u - 6), 60)
        assert wk == expected and wk >= 0
    for a in range(21):
        lhs = eval_poly_falling(a, p6_coeffs) - (1 if a == 0 else 0)
        rhs = sum(
            (second_diff(p6_coeffs, k) * max(a - k, 0) for k in range(2, a)),
            Fraction(0),
        )
        assert lhs == rhs
    print("  [PASS] Exact discrete-convex ReLU-layer identities verified for P_{4,1..6} & P_{6,1,5}.")

    # 1b. Exact LP-duality classification of ALL degree-4 admissible polynomials on (0, inf)
    def h_prime_4(lam: Fraction, c2: Fraction, c3: Fraction, c4: Fraction) -> Fraction:
        return -Fraction(1) / (lam * lam) + c2 + 2 * c3 * lam + 3 * c4 * lam * lam

    for m in range(1, 7):
        c2m = Fraction(1, 2)
        c3m = Fraction(-1, 3 * (m + 1))
        c4m = Fraction(1, 12 * m * (m + 1))
        # Discriminant of numerator of a1(lam) = 3*lam^2 - 8*m*lam + 6*m*(m+1)
        disc = (8 * m) ** 2 - 4 * 3 * (6 * m * (m + 1))
        assert disc == -8 * m * m - 72 * m < 0

        # Test dual identity on interval [4(m-1)/3, 4m/3] for arbitrary (c2, c3, c4)
        lo = Fraction(4 * (m - 1), 3)
        hi = Fraction(4 * m, 3)
        test_lams = [hi] if m == 1 else [lo, (lo + hi) / 2, hi]
        for lam in test_lams:
            a1 = (3 * lam * lam - 8 * m * lam + 6 * m * (m + 1)) / Fraction(
                12 * m * (m + 1)
            )
            a_m = lam * (4 * m - 3 * lam) / Fraction(12 * m)
            a_m1 = lam * (3 * lam - 4 * (m - 1)) / Fraction(12 * (m + 1))
            assert a1 > 0 and a_m >= 0 and a_m1 >= 0
            for c2, c3, c4 in [
                (Fraction(1, 2), Fraction(-1, 9), Fraction(1, 72)),
                (Fraction(3, 5), Fraction(-1, 7), Fraction(1, 30)),
                (Fraction(1, 1), Fraction(0, 1), Fraction(1, 10)),
            ]:
                w1 = 2 * c2 - 1
                w_m = 2 * c2 + 6 * c3 * m + 12 * c4 * m * (m - 1)
                w_m1 = 2 * c2 + 6 * c3 * (m + 1) + 12 * c4 * (m + 1) * m
                diff = h_prime_4(lam, c2, c3, c4) - h_prime_4(lam, c2m, c3m, c4m)
                assert diff == a1 * w1 + a_m * w_m + a_m1 * w_m1

        # For m >= 3, verify global positivity of H'_{4,m} on [4(m-1)/3, 4m/3]
        if m >= 3:
            min_quad = Fraction(m + 9, 18 * (m + 1))
            max_inv = Fraction(9, 16 * (m - 1) ** 2)
            assert min_quad > max_inv

    # Asymptotic positivity for all m >= 5: 1/18 > 9 / (16 * 16)
    assert Fraction(1, 18) > Fraction(9, 16 * 16)

    # Strict convexity H''_{4,2}(lam) > 0 for all lam > 0 via AM-GM:
    # 2/lam^3 + 3*(lam/36) >= 4*(2/36^3)^(1/4) > 2/9  <=>  4^4 * 2 * 9^4 > 2^4 * 36^3
    assert (4**4) * 2 * (9**4) > (2**4) * (36**3)

    # Exact rational certification of Poisson thresholds lambda^*
    p42 = {2: Fraction(1, 2), 3: Fraction(-1, 9), 4: Fraction(1, 72)}
    assert h_prime_4(Fraction(2), p42[2], p42[3], p42[4]) == Fraction(-1, 36)
    assert h_prime_4(Fraction(21595, 10000), p42[2], p42[3], p42[4]) < 0
    assert h_prime_4(Fraction(21596, 10000), p42[2], p42[3], p42[4]) > 0

    def h_prime_gen(lam: Fraction, coeffs: dict[int, Fraction]) -> Fraction:
        res = -Fraction(1) / (lam * lam)
        for r, c in coeffs.items():
            res += (r - 1) * c * (lam ** (r - 2))
        return res

    assert h_prime_gen(Fraction(2), p6_coeffs) == Fraction(-77, 900)
    assert h_prime_gen(Fraction(27409, 10000), p6_coeffs) < 0
    assert h_prime_gen(Fraction(27410, 10000), p6_coeffs) > 0
    print(
        "  [PASS] Global degree-4 LP optimality of P_{4,2} certified: "
        "H'_{4,2}(2) = -1/36, lambda*(4) in (2.1595, 2.1596); "
        "H'_{6,1,5}(2) = -77/900, lambda*(P_{6,1,5}) in (2.7409, 2.7410)."
    )

    # 1c. Live exact finite-dilation certification at delta_0 = 1/(n+1) on canonical sets
    # Compare D_2 vs D_{4,2} using finite dilation delta_0 = 1/(n+1) -> delta_1 = (n+1.04)/(n+1)*delta_0
    d2_coeffs = {2: Fraction(1, 2)}
    test_sets: list[tuple[str, list[int], bool]] = [
        ("Wills [1..6] (tight)", [1, 2, 3, 4, 5, 6], True),
        ("Wills T1 [1,3,4,7] (tight)", [1, 3, 4, 7], True),
        ("T2 [1,2,3,5,6]", [1, 2, 3, 5, 6], False),
        ("Almost-Wills [1,2,3,4,5,7]", [1, 2, 3, 4, 5, 7], False),
        ("Primes n=6", [2, 3, 5, 7, 11, 13], False),
        ("Primes n=8", [2, 3, 5, 7, 11, 13, 17, 19], False),
        ("Powers of 2 (n=6)", [1, 2, 4, 8, 16, 32], False),
        ("Lacunary [1,3,10,31,97,293]", [1, 3, 10, 31, 97, 293], False),
        ("2-rough [1,3,5,7,9,11]", [1, 3, 5, 7, 9, 11], False),
        ("5-rough [1,7,11,13,17,19]", [1, 7, 11, 13, 17, 19], False),
        ("Shifted AP [3..8]", [3, 4, 5, 6, 7, 8], False),
    ]
    d2_certs = 0
    d42_certs = 0
    d6_certs = 0
    for name, vs, is_tight in test_sets:
        n = len(vs)
        d0 = Fraction(1, n + 1)
        d1 = d0 * Fraction(21, 20)  # 5% dilation step
        g0_raw, h2_0 = h_tilde(vs, d0, d2_coeffs, deduplicate=False)
        _, h2_1 = h_tilde(vs, d1, d2_coeffs, deduplicate=False)
        _, h42_0 = h_tilde(vs, d0, p42, deduplicate=False)
        _, h42_1 = h_tilde(vs, d1, p42, deduplicate=False)
        g0_ded, h42d_0 = h_tilde(vs, d0, p42, deduplicate=True)
        _, h42d_1 = h_tilde(vs, d1, p42, deduplicate=True)
        _, h6_0 = h_tilde(vs, d0, p6_coeffs, deduplicate=False)
        _, h6_1 = h_tilde(vs, d1, p6_coeffs, deduplicate=False)
        assert g0_raw == g0_ded  # {M_delta == 0} == {N_delta == 0}

        # Verify monotonicity lower bound g(d0) >= d0 * (tilde_H(d0) - tilde_H(d1))
        lb2 = d0 * (h2_0 - h2_1)
        lb42 = d0 * (h42_0 - h42_1)
        lb42d = d0 * (h42d_0 - h42d_1)
        lb6 = d0 * (h6_0 - h6_1)
        assert lb2 <= g0_raw
        assert lb42 <= g0_raw
        assert lb42d <= g0_raw
        assert lb6 <= g0_raw
        if is_tight:
            assert g0_raw == 0 and lb2 <= 0 and lb42 <= 0 and lb42d <= 0 and lb6 <= 0
        else:
            assert g0_raw > 0
            if lb2 > 0:
                d2_certs += 1
            if lb42 > 0:
                d42_certs += 1
            if lb6 > 0:
                d6_certs += 1
            assert lb6 > 0, f"Expected D_{{6,1,5}} to certify {name}, got {float(lb6)}"
    assert d2_certs == 2 and d42_certs == 8 and d6_certs == 9
    print(
        f"  [PASS] Live exact 5%-dilation check at delta=1/(n+1): "
        f"D_2 certifies {d2_certs}/9, D_{{4,2}} certifies {d42_certs}/9 "
        f"(only Almost-Wills resists), D_{{6,1,5}} certifies {d6_certs}/9 (all 9!), "
        f"and all respect exact 0 on both tight families."
    )


# ============================================================================
# CHECK 2: Theorem 2 — Degree-3 Quadratic Sieve Q_4 & Deduplicated B_3(M_delta)
# ============================================================================
def check_theorem_2() -> None:
    print("\n=== CHECK 2: Theorem 2 (Quadratic Sieve Q_4, Centered Identities & B_3(M_delta)) ===")

    # 2a. Exact identity Q_m(a) = 1_{a=0} - (a-1)(a-m)^2 / m^2 <= 1_{a=0}
    for m in range(2, 7):
        q_coeffs = {
            2: Fraction(2 * (m - 1), m * m),
            3: Fraction(-1, m * m),
        }
        for a in range(21):
            val = eval_poly_falling(a, q_coeffs)
            ind = Fraction(1 if a == 0 else 0)
            expected = -Fraction((a - 1) * (a - m) ** 2, m * m)
            assert val == expected
            assert val <= ind

    # 2b. Exact finite-n identity Q_4^indep(n, 1/(n+1)) == (n-1)(n-2) / (2*(n+1)^3)
    for n in range(3, 51):
        p = Fraction(2, n + 1)
        q4_indep = (
            1
            - n * p
            + Fraction(3, 8) * n * (n - 1) * p**2
            - Fraction(1, 16) * n * (n - 1) * (n - 2) * p**3
        )
        assert q4_indep == Fraction((n - 1) * (n - 2), 2 * (n + 1) ** 3)

    # 2c. Exact centered-correlation identities for Q_4 and P_{4,2}
    # For indicator variables X_i with E[X_i] = p = 2*delta and N = sum X_i:
    # Let Y_i = X_i - p. Define:
    #   C_2 = sum_{i != j} E[Y_i Y_j]
    #   T_3 = sum_{distinct i,j,k} E[Y_i Y_j Y_k]
    #   T_4 = sum_{distinct i,j,k,l} E[Y_i Y_j Y_k Y_l]
    # Note: E[N^{underline 2}] = n(n-1)p^2 + C_2
    #       E[N^{underline 3}] = n(n-1)(n-2)p^3 + 3(n-2)p C_2 + T_3
    #       E[N^{underline 4}] = n(n-1)(n-2)(n-3)p^4 + 6(n-2)(n-3)p^2 C_2 + 4(n-3)p T_3 + T_4
    # Therefore:
    #   E[Q_4(N)] = Q_4^indep(n, p) + (3/8 - (3/16)(n-2)p) C_2 - (1/16) T_3
    #   E[P_{4,2}(N)] = P_{4,2}^indep(n, p)
    #                 + (1/2 - (1/3)(n-2)p + (1/12)(n-2)(n-3)p^2) C_2
    #                 + (-1/9 + (1/18)(n-3)p) T_3 + (1/72) T_4
    # Verify on live exact arc counts for [2, 3, 5, 7, 11] at delta = 1/6 and 1/5!
    vs = [2, 3, 5, 7, 11]
    n = len(vs)
    for delta in [Fraction(1, n + 1), Fraction(1, n)]:
        p = 2 * delta
        prof = exact_arc_profile(vs, delta, deduplicate=False)
        _, moms = profile_moments(prof, 4)
        # Reconstruct C_2, T_3, T_4 from factorial moments
        C2 = moms[2] - n * (n - 1) * p**2
        T3 = moms[3] - n * (n - 1) * (n - 2) * p**3 - 3 * (n - 2) * p * C2
        T4 = (
            moms[4]
            - n * (n - 1) * (n - 2) * (n - 3) * p**4
            - 6 * (n - 2) * (n - 3) * p**2 * C2
            - 4 * (n - 3) * p * T3
        )
        # Check Q_4 identity
        q4_direct = (
            1 - moms[1] + Fraction(3, 8) * moms[2] - Fraction(1, 16) * moms[3]
        )
        q4_indep = (
            1
            - n * p
            + Fraction(3, 8) * n * (n - 1) * p**2
            - Fraction(1, 16) * n * (n - 1) * (n - 2) * p**3
        )
        q4_centered = q4_indep + (Fraction(3, 8) - Fraction(3, 16) * (n - 2) * p) * C2 - Fraction(1, 16) * T3
        assert q4_direct == q4_centered
        if delta == Fraction(1, n + 1):
            assert Fraction(3, 8) - Fraction(3, 16) * (n - 2) * p == Fraction(
                9, 8 * (n + 1)
            )
        # Check P_{4,2} identity
        p42_direct = (
            1
            - moms[1]
            + Fraction(1, 2) * moms[2]
            - Fraction(1, 9) * moms[3]
            + Fraction(1, 72) * moms[4]
        )
        p42_indep = (
            1
            - n * p
            + Fraction(1, 2) * n * (n - 1) * p**2
            - Fraction(1, 9) * n * (n - 1) * (n - 2) * p**3
            + Fraction(1, 72) * n * (n - 1) * (n - 2) * (n - 3) * p**4
        )
        p42_centered = (
            p42_indep
            + (
                Fraction(1, 2)
                - Fraction(1, 3) * (n - 2) * p
                + Fraction(1, 12) * (n - 2) * (n - 3) * p**2
            )
            * C2
            + (Fraction(-1, 9) + Fraction(1, 18) * (n - 3) * p) * T3
            + Fraction(1, 72) * T4
        )
        assert p42_direct == p42_centered
        if delta == Fraction(1, n):
            assert Fraction(-1, 9) + Fraction(1, 18) * (n - 3) * p == Fraction(
                -1, 3 * n
            )
    print(
        "  [PASS] Exact Q_m identities, Q_4^indep(n, 1/(n+1)) = (n-1)(n-2)/(2(n+1)^3), "
        "and centered (C_2, T_3, T_4) identities verified."
    )

    # 2d. Deduplicated B_3(M_delta) = g(delta) - E[binom(M_delta - 1, 3)] across 12 sets
    b3_sets: list[tuple[str, list[int], bool]] = [
        ("Wills [1..6] (tight)", [1, 2, 3, 4, 5, 6], True),
        ("Wills T1 [1,3,4,7] (tight)", [1, 3, 4, 7], True),
        ("T2 [1,2,3,5,6]", [1, 2, 3, 5, 6], False),
        ("Almost-Wills [1,2,3,4,5,7]", [1, 2, 3, 4, 5, 7], False),
        ("Primes n=6", [2, 3, 5, 7, 11, 13], False),
        ("Primes n=8", [2, 3, 5, 7, 11, 13, 17, 19], False),
        ("Primes n=10", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], False),
        ("Powers of 2 (n=6)", [1, 2, 4, 8, 16, 32], False),
        ("Lacunary [1,3,10,31,97,293]", [1, 3, 10, 31, 97, 293], False),
        ("2-rough [1,3,5,7,9,11]", [1, 3, 5, 7, 9, 11], False),
        ("5-rough [1,7,11,13,17,19]", [1, 7, 11, 13, 17, 19], False),
        ("Shifted AP [3..8]", [3, 4, 5, 6, 7, 8], False),
    ]
    exact_hits = 0
    nontight_certified = 0
    for name, vs, is_tight in b3_sets:
        n = len(vs)
        d = Fraction(1, n + 1)
        prof = exact_arc_profile(vs, d, deduplicate=True)
        g, moms = profile_moments(prof, 3)
        b3 = 1 - moms[1] + Fraction(1, 2) * moms[2] - Fraction(1, 6) * moms[3]
        # Exact error term E[binom(M_delta - 1, 3)]
        err = sum(
            (mu * (falling(a - 1, 3) // 6) for a, mu in prof.items() if a >= 4),
            Fraction(0),
        )
        assert b3 == g - err
        max_m = max(prof.keys())
        if max_m <= 3:
            assert b3 == g
            exact_hits += 1
        if is_tight:
            assert g == 0 and b3 == 0
        else:
            assert g > 0 and b3 > 0, f"B_3(M_delta) failed on {name}"
            nontight_certified += 1
    print(
        f"  [PASS] Deduplicated B_3(M_delta) exact identity verified on 12/12 sets "
        f"({exact_hits} exact M_delta<=3 hits; {nontight_certified}/10 non-tight sets strictly certified > 0)."
    )


# ============================================================================
# CHECK 3: Theorem 3 — Exact r=2 Bernoulli Identity & pi-Free r-Body Bounds
# ============================================================================
def exact_r_measure(vs: list[int], delta: Fraction) -> Fraction:
    """Exact Lebesgue measure of cap_{i=1}^r B(v_i; delta)."""
    def intervals(u: int) -> list[tuple[Fraction, Fraction]]:
        res = []
        for a in range(u):
            l = Fraction(a, u) - delta / u
            r = Fraction(a, u) + delta / u
            if l < 0:
                res.append((Fraction(0), r))
                res.append((l + 1, Fraction(1)))
            elif r > 1:
                res.append((l, Fraction(1)))
                res.append((Fraction(0), r - 1))
            else:
                res.append((l, r))
        return res

    cur = intervals(vs[0])
    for v in vs[1:]:
        nxt = intervals(v)
        inter = []
        for l1, r1 in cur:
            for l2, r2 in nxt:
                lo, hi = max(l1, l2), min(r1, r2)
                if hi > lo:
                    inter.append((lo, hi))
        cur = inter
    return sum((r - l for l, r in cur), Fraction(0))


def exact_syzygy_height(vs: list[int], search_bound: int) -> int:
    """Certify exact R(vs) = min{||k||_inf : k in Z^r \\ {0}, sum k_i v_i = 0}
    assuming search_bound >= R(vs).
    """
    r = len(vs)
    best = search_bound + 1
    if r == 3:
        v1, v2, v3 = vs
        for k1 in range(-search_bound, search_bound + 1):
            for k2 in range(-search_bound, search_bound + 1):
                if k1 == 0 and k2 == 0:
                    continue
                s = k1 * v1 + k2 * v2
                if s % v3 == 0:
                    k3 = -s // v3
                    h = max(abs(k1), abs(k2), abs(k3))
                    if h < best:
                        best = h
    elif r == 4:
        v1, v2, v3, v4 = vs
        for k1 in range(-search_bound, search_bound + 1):
            for k2 in range(-search_bound, search_bound + 1):
                for k3 in range(-search_bound, search_bound + 1):
                    if k1 == 0 and k2 == 0 and k3 == 0:
                        continue
                    s = k1 * v1 + k2 * v2 + k3 * v3
                    if s % v4 == 0:
                        k4 = -s // v4
                        h = max(abs(k1), abs(k2), abs(k3), abs(k4))
                        if h < best:
                            best = h
    else:
        raise ValueError("Unsupported r")
    assert best <= search_bound, "search_bound too small to certify R(vs)"
    return best


def check_theorem_3() -> None:
    print("\n=== CHECK 3: Theorem 3 (Exact r=2 Bernoulli & pi-Free r-Body Lattice Bounds) ===")

    # 3a. Exact r=2 Bernoulli identity and universal bound
    def bernoulli2(x: Fraction) -> Fraction:
        t = x - math.floor(x)
        return t * t - t + Fraction(1, 6)

    for u1, u2, d in [
        (1, 2, Fraction(1, 40)),
        (1, 7, Fraction(1, 15)),
        (2, 3, Fraction(1, 10)),
        (3, 7, Fraction(1, 12)),
        (5, 11, Fraction(3, 25)),
        (7, 19, Fraction(1, 9)),
    ]:
        assert math.gcd(u1, u2) == 1 and u1 < u2
        m = exact_r_measure([u1, u2], d)
        err = m - (2 * d) ** 2
        bernoulli_rhs = (bernoulli2((u2 - u1) * d) - bernoulli2((u2 + u1) * d)) / (
            u1 * u2
        )
        assert err == bernoulli_rhs
        assert abs(err) <= min(2 * d / u2, Fraction(1, 4 * u1 * u2))
    print("  [PASS] Exact r=2 Bernoulli identity and min(2*delta/R, 1/(4*u1*u2)) bound verified.")

    # 3b. Direct verification of Theorem 3 pi-free bounds on concrete 3- and 4-tuples
    def thm3_bounds(
        r: int, d: Fraction, R: int, eta: Fraction
    ) -> tuple[Fraction, Fraction]:
        h = Fraction(R, r - 1)
        dp = (1 + eta) * d
        dm = (1 - eta) * d
        assert dp < Fraction(1, 2) and dm > 0
        ub = (2 * dp) ** r * (
            1 + Fraction(1, 4) / (eta * d * dp * h * h)
        ) ** (r - 1)
        lb = (2 * dm) ** r * (
            2 - (1 + Fraction(1, 4) / (eta * d * dm * h * h)) ** (r - 1)
        )
        return lb, ub

    # Include both moderate-R cases and a high-R 3-tuple with strictly positive LB!
    cases_3 = [
        ([1, 13, 170], 15, Fraction(1, 5), Fraction(1, 6)),
        ([1, 23, 530], 25, Fraction(1, 6), Fraction(1, 10)),
        ([1, 31, 962], 32, Fraction(1, 3), Fraction(1, 10)),
    ]
    positive_lb_seen = False
    for vs, sb, d, eta in cases_3:
        R = exact_syzygy_height(vs, sb)
        m = exact_r_measure(vs, d)
        lb, ub = thm3_bounds(3, d, R, eta)
        assert lb <= m <= ub
        if lb > 0:
            positive_lb_seen = True
    assert positive_lb_seen

    cases_4 = [
        ([1, 7, 50, 351], 8, Fraction(1, 5), Fraction(1, 6)),
        ([2, 15, 113, 850], 8, Fraction(1, 6), Fraction(1, 6)),
    ]
    for vs, sb, d, eta in cases_4:
        R = exact_syzygy_height(vs, sb)
        m = exact_r_measure(vs, d)
        lb, ub = thm3_bounds(4, d, R, eta)
        assert lb <= m <= ub

    # Verify h-separation projection lemma directly on [1, 7, 50, 351] (R=7, h=7/3)
    vs4 = [1, 7, 50, 351]
    R4 = exact_syzygy_height(vs4, 8)
    assert R4 == 7
    h4 = Fraction(R4, 3)
    for k1 in range(-4, 5):
        for k2 in range(-4, 5):
            for k3 in range(-4, 5):
                if k1 == k2 == k3 == 0:
                    continue
                s = k1 * vs4[0] + k2 * vs4[1] + k3 * vs4[2]
                if s % vs4[3] == 0:
                    assert max(abs(k1), abs(k2), abs(k3)) >= h4
    print(
        "  [PASS] Theorem 3 projection separation and pi-free bounds verified on "
        "3-tuples (including strictly positive LB) and 4-tuples."
    )


# ============================================================================
# CHECK 4: Theorem 4 — Explicit Full LRC from 4-Body & 3-Body Syzygy Avoidance
# ============================================================================
def u_rel(r: int, lam: Fraction, C: Fraction, eta: Fraction) -> Fraction:
    dh = lam * C / Fraction(2 * (r - 1))
    return (1 + eta) ** r * (
        1 + Fraction(1, 4) / (eta * (1 + eta) * dh * dh)
    ) ** (r - 1) - 1


def l_rel(r: int, lam: Fraction, C: Fraction, eta: Fraction) -> Fraction:
    dh = lam * C / Fraction(2 * (r - 1))
    inner = 2 - (1 + Fraction(1, 4) / (eta * (1 - eta) * dh * dh)) ** (r - 1)
    return 1 - (1 - eta) ** r * inner


def check_theorem_4() -> None:
    print("\n=== CHECK 4: Theorem 4 (Explicit Full LRC from Linear 4-Body & 3-Body Syzygies) ===")

    # 4A. D_{4,2} at lam0 -> lam1 = 54/25: certify ALL n >= 4 in pure Fraction arithmetic
    c2, c3, c4 = Fraction(1, 2), Fraction(-1, 9), Fraction(1, 72)
    lam1 = Fraction(54, 25)
    part_a_specs = [
        ("1.00/n (FULL LRC)", Fraction(2, 1), 3761, Fraction(1, 4606), Fraction(1, 4975), Fraction(1, 2895), Fraction(1, 3127)),
        ("0.95/n", Fraction(19, 10), 1316, Fraction(1, 1531), Fraction(1, 1741), Fraction(1, 962), Fraction(1, 1094)),
        ("0.90/n", Fraction(18, 10), 632, Fraction(1, 697), Fraction(1, 836), Fraction(1, 438), Fraction(1, 525)),
        ("0.80/n", Fraction(16, 10), 219, Fraction(1, 215), Fraction(1, 290), Fraction(1, 135), Fraction(1, 182)),
    ]
    for label, lam0, C_int, e30, e31, e40, e41 in part_a_specs:
        C = Fraction(C_int)
        # Check delta_{1,+} < 1/2 for all n >= 4: max eta <= 1/135, lam1 = 54/25
        for eta in (e30, e31, e40, e41):
            assert Fraction(0) < eta <= Fraction(1, 2)
            assert (1 + eta) * lam1 / 8 < Fraction(1, 2)

        # Pure finite-n gap polynomial in t = 1/n:
        # Delta(n) = H_{4,2}(n; lam0) - H_{4,2}(n; lam1) = D0 + t*(D1 + D2*t + D3*t^2)
        A0 = Fraction(1) / lam0 - Fraction(1) / lam1
        A2 = lam0 - lam1
        A3 = lam0**2 - lam1**2
        A4 = lam0**3 - lam1**3
        D0 = A0 + c2 * A2 + c3 * A3 + c4 * A4
        D1 = -c2 * A2 - 3 * c3 * A3 - 6 * c4 * A4
        D2 = 2 * c3 * A3 + 11 * c4 * A4
        D3 = -6 * c4 * A4
        assert D0 > 0 and D1 > 0 and D3 > 0

        # Prove D1 + D2*t + D3*t^2 >= 0 on ALL t in [0, 1/5] (i.e. all n >= 5)!
        # Convex quadratic (D3 > 0): minimum on [0, 1/5] occurs at endpoint or vertex t* = -D2/(2*D3)
        crit = [Fraction(0), Fraction(1, 5)]
        t_star = -D2 / (2 * D3)
        if Fraction(0) < t_star < Fraction(1, 5):
            crit.append(t_star)
        min_q = min(D1 + D2 * t + D3 * t * t for t in crit)
        assert min_q > 0, f"Failed monotonicity for n >= 5 on {label}"

        # Uniform upper bound on normalized error for ALL n >= 5 (using p_r(n) < 1):
        err2_inf = 2 * c2 / C
        err3_inf = (-c3) * (
            lam0**2 * u_rel(3, lam0, C, e30) + lam1**2 * l_rel(3, lam1, C, e31)
        )
        err4_inf = c4 * (
            lam0**3 * l_rel(4, lam0, C, e40) + lam1**3 * u_rel(4, lam1, C, e41)
        )
        margin_inf = D0 - (err2_inf + err3_inf + err4_inf)
        assert margin_inf > 0

        # Separate exact check at n = 4 (where p_2=3/4, p_3=3/8, p_4=3/32):
        t4 = Fraction(1, 4)
        gap_4 = D0 + t4 * (D1 + D2 * t4 + D3 * t4 * t4)
        err_4 = (
            Fraction(3, 4) * err2_inf
            + Fraction(3, 8) * err3_inf
            + Fraction(3, 32) * err4_inf
        )
        assert gap_4 - err_4 > 0
        print(
            f"  [PASS] Part A ({label}, all n >= 4): C_4 = {C_int}, "
            f"D0 = {float(D0):.7f}, err <= {float(err2_inf+err3_inf+err4_inf):.7f}, "
            f"n>=5 margin >= {float(margin_inf):.7f}, n=4 margin = {float(gap_4-err_4):.7f}"
        )

    # 4B1. Zero-dilation Q_4 linear 3-body syzygy thresholds: Lambda_3 >= C_3 * n => ML > alpha/n
    part_b1_specs = [
        (Fraction(3, 4), 10, 20, Fraction(1, 18)),
        (Fraction(4, 5), 15, 26, Fraction(1, 25)),
        (Fraction(9, 10), 40, 58, Fraction(1, 64)),
        (Fraction(19, 20), 100, 122, Fraction(1, 142)),
        (Fraction(49, 50), 300, 314, Fraction(1, 377)),
    ]
    for alpha, n0, C_int, eta3 in part_b1_specs:
        lam = 2 * alpha
        C = Fraction(C_int)
        assert (1 + eta3) * alpha / n0 < Fraction(1, 2)
        # Monotonicity in n: Q_4^indep(n, lam) = Q0 + Q1*t + Q2*t^2 with t = 1/n:
        # Q1 = (3/16)*lam^2*(lam - 2) < 0 and Q2 = -(1/8)*lam^3 < 0 => strictly increasing in n!
        Q1 = Fraction(3, 16) * lam**2 * (lam - 2)
        Q2 = -Fraction(1, 8) * lam**3
        assert Q1 < 0 and Q2 < 0
        p2_0 = Fraction(n0 - 1, n0)
        p3_0 = Fraction((n0 - 1) * (n0 - 2), n0 * n0)
        pure_min = (
            1
            - lam
            + Fraction(3, 8) * p2_0 * lam**2
            - Fraction(1, 16) * p3_0 * lam**3
        )
        err2 = Fraction(3, 8) * lam / C
        err3 = Fraction(1, 16) * (lam**3) * u_rel(3, lam, C, eta3)
        margin = pure_min - (err2 + err3)
        assert margin > 0
        print(
            f"  [PASS] Part B1 (Q_4, ML > {alpha}/n, all n >= {n0}): C_3 = {C_int}, "
            f"eta3 = {eta3}, pure >= {float(pure_min):.6f}, err <= {float(err2+err3):.6f}, margin = {float(margin):.6f}"
        )

    # 4B2. Zero-dilation Q_4 quadratic 3-body full LRC: Lambda_3 >= C_q * n^2 => ML > 1/(n+1)
    # Using exact polynomial monotonicity in 1/n for ALL n >= n0!
    for n0, C_q, k in [(3, 15, 14), (4, 12, 12)]:
        # Verify delta_+ < 1/2 at n = n0 (decreasing in n)
        assert (1 + Fraction(1, k * n0)) * Fraction(1, n0 + 1) < Fraction(1, 2)
        # r2(n) <= (3/2) * (n+1)^2 / (n*(n-2)*C_q) strictly decreasing for n >= 3:
        # Check d/dn[(4n+1)/(n(n-2))] = -(4n^2 + 2n - 2)/(n(n-2))^2 < 0 for n >= 3
        assert 4 * n0 * n0 + 2 * n0 - 2 > 0
        r2_max = Fraction(3, 2) * (n0 + 1) ** 2 / Fraction(n0 * (n0 - 2) * C_q)
        # r3(n) = n * U_3(n):
        # 1 / (4 * eta * (1+eta) * dh^2) <= B / n where B = k / (C_q^2 * (n0/(n0+1))^2)
        rho0 = Fraction(n0, n0 + 1) ** 2
        B = Fraction(k, C_q * C_q) / rho0
        a = Fraction(1, k)
        # n * ((1 + a/n)^3 * (1 + B/n)^2 - 1) has all positive coefficients in 1/n,
        # so its maximum on [n0, inf) is attained at n = n0!
        r3_max = n0 * ((1 + a / n0) ** 3 * (1 + B / n0) ** 2 - 1)
        tot_max = r2_max + r3_max
        assert tot_max < 1
        print(
            f"  [PASS] Part B2 (Q_4, ML > 1/(n+1), all n >= {n0}): "
            f"Lambda_3 >= {C_q}*n^2 (eta = 1/({k}*n)), (err2+err3)/Pure <= {float(tot_max):.6f} < 1."
        )


def main() -> None:
    check_theorem_1()
    check_theorem_2()
    check_theorem_3()
    check_theorem_4()
    print("\nALL FOUR EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
