#!/usr/bin/env python3
"""Exact-arithmetic verifier for Farey-Moat Isolation & Bridge-Capacity Theory.

All checks use 100% exact Python integers and `fractions.Fraction` (standard
library only, zero uncertified floats for any inequality or decision),
cross-checked against `lonely_runner.checker.feasible_intervals`.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import math
from pathlib import Path
import sys
import time

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lonely_runner.checker import feasible_intervals


def phi(n: int) -> int:
    """Exact Euler totient function."""
    res = n
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def exact_moat_coverage_fraction(N: int, q_star: int, m: int, w: int) -> Fraction:
    """Exact rational fraction of M_+(q_star) covered by B_bar(w; 1/N).

    M_+(q_star) = disjoint union over gcd(a, q_star)=1 of
        (a/q_star + 1/(m*N*q_star), a/q_star + (N - q_star)/(N^2 * q_star)).
    """
    r_in = Fraction(1, m * N * q_star)
    r_out = Fraction(N - q_star, N * N * q_star)
    width = r_out - r_in
    assert width > 0
    total_cov = Fraction(0)
    count_a = 0
    for a in range(1, q_star + 1):
        if math.gcd(a, q_star) != 1:
            continue
        count_a += 1
        lo = Fraction(a, q_star) + r_in
        hi = Fraction(a, q_star) + r_out
        # Scale by w*N: bad set of w is union of [j*N - 1, j*N + 1]
        slo = w * N * lo
        shi = w * N * hi
        j_min = math.floor((slo - 1) / N) - 1
        j_max = math.ceil((shi + 1) / N) + 1
        cov = Fraction(0)
        for j in range(j_min, j_max + 1):
            a_int = max(slo, Fraction(j * N - 1))
            b_int = min(shi, Fraction(j * N + 1))
            if b_int > a_int:
                cov += b_int - a_int
        total_cov += cov / (w * N)
    assert count_a == phi(q_star)
    return total_cov / (count_a * width)


def universal_strict_bound(N: int, q_star: int, m: int, w: int) -> Fraction:
    """Theorem 1(c) universal strict upper bound on covered moat fraction."""
    d = math.gcd(w, q_star)
    qp = q_star // d
    denom = Fraction(m - 1, m) * N - q_star
    b_tail = Fraction(qp, phi(qp)) * Fraction(2 * (N - q_star), N - qp) / denom
    b_large = Fraction(qp, phi(qp)) * Fraction(4, N)
    return max(b_large, b_tail)


def sharpened_weak_bound(N: int, q_star: int, m: int, w: int) -> Fraction:
    """Theorem 1(c) sharpened weak upper bound (uses g(x) <= 1 for 2*q_star <= N)."""
    d = math.gcd(w, q_star)
    qp = q_star // d
    denom = Fraction(m - 1, m) * N - q_star
    b_tail = Fraction(qp, phi(qp)) * Fraction(2 * (N - q_star), N - qp) / denom
    if 2 * q_star <= N:
        b_large = Fraction(qp, phi(qp)) * Fraction(4, N + 2 * qp)
        b_small = min(Fraction(1, phi(qp)), b_tail)
        return max(b_large, b_small)
    return max(Fraction(qp, phi(qp)) * Fraction(4, N), b_tail)


def exact_boundary_hits(N: int, q_star: int, m: int, w: int) -> int:
    """Exact count of a in (Z/q_star Z)^x with w*(a/q_star + 1/(m*N*q_star)) in [-1/N, 1/N) mod 1."""
    hits = 0
    for a in range(1, q_star + 1):
        if math.gcd(a, q_star) != 1:
            continue
        t_plus = Fraction(a, q_star) + Fraction(1, m * N * q_star)
        val = (w * t_plus) % 1
        if val < Fraction(1, N) or val >= 1 - Fraction(1, N):
            hits += 1
    return hits


def is_tight_exact(V: list[int]) -> tuple[bool, tuple[tuple[Fraction, Fraction], ...]]:
    """Certify ML(V) >= 1/N and return (is_tight, feasible_intervals)."""
    N = len(V) + 1
    ivs = feasible_intervals(V, Fraction(1, N))
    assert len(ivs) > 0, f"Unexpected LRC violation on {V}"
    return all(a == b for a, b in ivs), ivs


def check_theorem_1() -> None:
    """Verify Theorem 1: F_N-freeness, Entry-Threshold Law, and Moat-Capacity Bounds."""
    # 1a. Verify F_N-freeness directly on w <= N (every admissible v <= N has 0 coverage)
    fn_checked = 0
    for N in [5, 6, 8, 10, 12, 15, 20]:
        for q_star in range(1, N):
            for m in [2, 3]:
                if (m - 1) * N <= m * q_star:
                    continue
                for v in range(1, N + 1):
                    if v % q_star == 0 and v < m * q_star:
                        continue
                    cov = exact_moat_coverage_fraction(N, q_star, m, v)
                    assert cov == 0, (
                        f"F_N-freeness violated at N={N}, q*={q_star}, m={m}, v={v}: cov={cov}"
                    )
                    fn_checked += 1

    # 1b. Verify Entry-Threshold Law + Strict Universal & Sharpened Weak Bounds on w > N
    checked = 0
    nonzero = 0
    eq_sharp = 0
    max_ratio = Fraction(0)
    worst_tuple = None
    for N in [5, 6, 7, 8, 9, 10, 12, 15, 20, 30, 42]:
        for q_star in range(1, N):
            for m in [2, 3, 4]:
                if (m - 1) * N <= m * q_star:
                    continue
                ws = set(range(N + 1, min(4 * N, N + 50)))
                for mult in [1, 2, 3, 4, N - 2, N - 1, N, N + 1]:
                    if mult * q_star > N:
                        ws.add(mult * q_star)
                    if mult * m * q_star > N:
                        ws.add(mult * m * q_star)
                for w in sorted(ws):
                    if w % q_star == 0 and w < m * q_star:
                        continue
                    cov = exact_moat_coverage_fraction(N, q_star, m, w)
                    d = math.gcd(w, q_star)
                    qp = q_star // d
                    w_thresh = Fraction(N * q_star * (N - qp), qp * (N - q_star))
                    if w <= w_thresh:
                        assert cov == 0, (
                            f"Entry-Threshold violated: N={N}, q*={q_star}, m={m}, w={w}, "
                            f"thresh={w_thresh}, cov={cov}"
                        )
                    b_s = universal_strict_bound(N, q_star, m, w)
                    b_w = sharpened_weak_bound(N, q_star, m, w)
                    if cov > 0:
                        nonzero += 1
                        assert cov < b_s, (
                            f"Strict bound violated: N={N}, q*={q_star}, m={m}, w={w}: {cov} >= {b_s}"
                        )
                        assert cov <= b_w, (
                            f"Sharpened weak bound violated: N={N}, q*={q_star}, m={m}, w={w}: {cov} > {b_w}"
                        )
                        if cov == b_w:
                            eq_sharp += 1
                        ratio = cov / b_s
                        if ratio > max_ratio:
                            max_ratio = ratio
                            worst_tuple = (N, q_star, m, w, cov, b_s)
                    checked += 1

    print(
        f"[Check 1] Theorem 1 passed: {fn_checked} internal (v <= N) exact-zero checks; "
        f"{checked} external (w > N) tuples ({nonzero} nonzero), max strict ratio = "
        f"{max_ratio} (~{float(max_ratio):.4f}) at N={worst_tuple[0]}, q*={worst_tuple[1]}, "
        f"m={worst_tuple[2]}, w={worst_tuple[3]}; {eq_sharp} exact sharp-bound equalities."
    )


def check_theorem_2() -> None:
    """Verify Theorem 2 on tight families, exhaustive small-N predictions, and sharp boundaries."""
    V_gw8 = [1, 2, 3, 4, 5, 7, 12]
    V_gw14 = [i for i in range(1, 14) if i != 12] + [24]
    V_gw32_m2 = [i for i in range(1, 32) if i != 30] + [60]
    V_gw32_m3 = [i for i in range(1, 32) if i != 30] + [90]
    V_gw74_2swap = [i for i in range(1, 74) if i not in (70, 72)] + [140, 144]

    tight_sets = [
        ("Wills T1 (N=5)", [1, 3, 4, 7]),
        ("Wills T2 (N=6)", [1, 3, 4, 5, 9]),
        ("Wills 2-swap (N=8)", [1, 4, 5, 6, 7, 11, 13]),
        ("Goddyn-Wong 1-entry (N=8, 6->12)", V_gw8),
        ("Goddyn-Wong 1-entry (N=14, 12->24)", V_gw14),
        ("Goddyn-Wong 1-entry (N=32, 30->60)", V_gw32_m2),
        ("Goddyn-Wong 1-entry (N=32, 30->90)", V_gw32_m3),
        ("Goddyn-Wong 2-entry (N=74, {70,72}->{140,144})", V_gw74_2swap),
    ]
    for name, V in tight_sets:
        N = len(V) + 1
        tight, ivs = is_tight_exact(V)
        assert tight, f"Expected tight set for {name}"
        k = sum(1 for v in V if v > N)
        for q in range(1, N):
            if q in V:
                continue
            vq = min(v for v in V if v % q == 0)
            m = vq // q
            if 2 * q < N:
                # Theorem 2(a) necessity: k > (phi(q)/q) * (N - 2*q)/4
                assert Fraction(k) > Fraction(phi(q), q) * Fraction(N - 2 * q, 4), (
                    f"Theorem 2(a) violated on {name} at q={q}"
                )
            elif 2 * q > N:
                # Theorem 2(b) necessity for k=1 (q <= N-2): m <= N/(N - q)
                if k == 1 and q <= N - 2:
                    assert Fraction(m) <= Fraction(N, N - q), (
                        f"Theorem 2(b) violated on {name} at q={q}"
                    )
        print(f"    tight check OK: {name} ({len(ivs)} isolated lonely points, k={k})")

    # Exhaustive check 2a: N=6, 1 not in V, k=1 (w <= 50)
    # Theorem 2(a) at N=6, q*=1 gives (6 - 2)/4 = 1 >= k=1 -> ML(V) > 1/6 for ALL w > 6!
    n6_count = 0
    for base in combinations([2, 3, 4, 5, 6], 4):
        for w in range(7, 51):
            V = list(base) + [w]
            tight, _ = is_tight_exact(V)
            assert not tight, f"Theorem 2(a) prediction failed at {V}"
            n6_count += 1

    # Exhaustive check 2b: N=12, 2 not in V, k=1 (w=13..80)
    # Theorem 2(a) at N=12, q*=2 gives (1/2)*(12 - 4)/4 = 1 >= k=1 -> ML(V) > 1/12!
    n12_count = 0
    for w in range(13, 81):
        V = [i for i in range(1, 12) if i != 2] + [w]
        tight, _ = is_tight_exact(V)
        assert not tight, f"Theorem 2(a) prediction failed at N=12, w={w}"
        n12_count += 1

    # Sharp boundary check 2c: N=32, r=30, m=17 (w=510) exceeds ceiling N/(N-r) = 16
    V_32_m17 = [i for i in range(1, 32) if i != 30] + [17 * 30]
    tight_17, _ = is_tight_exact(V_32_m17)
    assert not tight_17, "Expected strict ML > 1/32 for N=32, r=30, m=17"

    # Distinct-multiple forcing check 2d: N=20, r1=11, r2=13 (lcm=143), k=2
    # Theorem 2(c): k=2 <= (20/4)*(10/11)=50/11 and N-r2=7 >= 2*2*13/10=5.2 -> ML > 1/20
    # Test across w2 in 21..45:
    dm_count = 0
    for w2 in range(21, 46):
        V = [i for i in range(1, 20) if i not in (11, 13)] + [143, w2]
        tight_dm, _ = is_tight_exact(V)
        assert not tight_dm, f"Distinct-multiple forcing failed at w2={w2}"
        dm_count += 1

    print(
        f"[Check 2] Theorem 2 passed: 8 tight benchmarks certified; "
        f"{n6_count} sets at (N=6, 1 not in V, k=1), {n12_count} sets at (N=12, 2 not in V, k=1), "
        f"m=17 boundary at N=32, and {dm_count} distinct-multiple sets at N=20 ALL strictly > 1/N."
    )


def check_theorem_3() -> None:
    """Verify Theorem 3: Exact Boundary-Endpoint Bridge Capacity through q* = floor(N/2)."""
    checked = 0
    for N in [3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 30]:
        for q_star in range(1, N // 2 + 1):
            for m in [2, 3]:
                ws = list(range(1, 3 * N + 5)) + [
                    m * (N - 1) * q_star - 1,
                    m * (N - 1) * q_star,
                    m * N * q_star,
                ]
                for w in ws:
                    if w <= 0 or (w % q_star == 0 and w < m * q_star):
                        continue
                    hits = exact_boundary_hits(N, q_star, m, w)
                    d = math.gcd(w, q_star)
                    qp = q_star // d
                    w_min = m * (N * d - q_star)
                    if w <= N:
                        assert hits == 0, f"w<=N hit T_+ at N={N}, q*={q_star}, m={m}, w={w}"
                    if w < w_min:
                        assert hits == 0, (
                            f"w<w_min hit T_+ at N={N}, q*={q_star}, m={m}, w={w}, w_min={w_min}"
                        )
                    cap = phi(q_star) // phi(qp)
                    assert hits <= cap, (
                        f"Bridge capacity exceeded at N={N}, q*={q_star}, m={m}, w={w}: {hits} > {cap}"
                    )
                    checked += 1

    # Verify exact equality sum = 1 on Wills tight sets (where missing q* <= N/2)
    for name, V in [
        ("Wills T1", [1, 3, 4, 7]),
        ("Wills T2", [1, 3, 4, 5, 9]),
        ("Wills 2-swap", [1, 4, 5, 6, 7, 11, 13]),
    ]:
        N = len(V) + 1
        for q in range(1, N // 2 + 1):
            if q in V:
                continue
            vq = min(v for v in V if v % q == 0)
            m = vq // q
            cap_sum = sum(
                Fraction(1, phi(q // math.gcd(w, q)))
                for w in V
                if w > N and w >= m * (N * math.gcd(w, q) - q)
            )
            actual_hits = sum(exact_boundary_hits(N, q, m, w) for w in V if w > N)
            assert cap_sum == 1 and actual_hits == phi(q), (
                f"Expected exact boundary saturation on {name} at q={q}: "
                f"cap_sum={cap_sum}, actual_hits={actual_hits}, phi(q)={phi(q)}"
            )

    print(
        f"[Check 3] Theorem 3 passed: {checked} boundary-bridge tuples (incl. q*=floor(N/2)) "
        f"verified; exact capacity saturation (= 1) confirmed on Wills T1, T2, and 2-swap."
    )


def check_theorem_4() -> None:
    """Verify Theorem 4: Complete Half-Interval Rigidity for max(V) <= 3*N - 1."""
    print("[Check 4] Theorem 4 half-interval rigidity budgets (max(V) <= 3*N - 1):")
    for N in [10, 20, 50, 100, 200, 500, 1000]:
        half = N // 2
        # Exact pointwise min_{1 <= q <= N//2} max(phi(q), (phi(q)/q)*(N - 2*q)/4)
        # Note: for q < N/2, strictly > (phi(q)/q)*(N-2q)/4 and >= phi(q);
        # so k is forbidden if k <= floor(min B_strict) where we compute exact forbidden max k.
        min_phi_ratio = min(Fraction(phi(q), q) for q in range(1, half + 1))
        k_closed_form = math.floor(Fraction(N, 6) * min_phi_ratio)
        # Exact largest integer k guaranteed forbidden for EVERY q in 1..half:
        # For a fixed q, k is forbidden if k < phi(q) OR (2*q < N and k <= (phi(q)/q)*(N - 2*q)/4).
        # Thus largest guaranteed k for q is max(phi(q) - 1, floor((phi(q)/q)*(N - 2*q)/4) if 2*q < N else 0).
        k_exact = min(
            max(
                phi(q) - 1,
                math.floor(Fraction(phi(q), q) * Fraction(N - 2 * q, 4)) if 2 * q < N else 0,
            )
            for q in range(1, half + 1)
        )
        assert k_closed_form <= k_exact or k_closed_form == 0, (
            f"Closed-form bound exceeded exact bound at N={N}: {k_closed_form} > {k_exact}"
        )
        # Double-check algebra of closed form: for every q <= half, either k_closed_form < phi(q)
        # or (2*q < N and k_closed_form <= (phi(q)/q)*(N - 2*q)/4)
        for q in range(1, half + 1):
            cond_thm3 = k_closed_form < phi(q)
            cond_thm2 = (2 * q < N) and (
                Fraction(k_closed_form) <= Fraction(phi(q), q) * Fraction(N - 2 * q, 4)
            )
            assert cond_thm3 or cond_thm2, (
                f"Theorem 4 closed form failed at N={N}, q={q}, k={k_closed_form}"
            )
        print(
            f"    N={N:4d} (half={half:3d}): min phi(q)/q = {str(min_phi_ratio):>6s}, "
            f"closed-form k <= {k_closed_form:2d}, exact pointwise k <= {k_exact:2d} "
            f"=> {{1..{half}}} subset V"
        )

    # Verify the max(V) <= (3/2)*N - 3 prime inclusion corollary on concrete bounded-speed sets at N=10
    # At N=10, (3/2)*10 - 3 = 12: every prime p <= 5 (i.e. 2, 3, 5) MUST lie in V for ML(V) <= 1/10!
    # Check ALL 9-element subsets of {1..12} missing at least one of {2, 3, 5}:
    checked_p = 0
    for V in combinations(range(1, 13), 9):
        if 2 not in V or 3 not in V or 5 not in V:
            tight, _ = is_tight_exact(list(V))
            assert not tight, f"Bounded-speed prime corollary violated at N=10, V={V}"
            checked_p += 1
    print(
        f"    Exhaustive N=10, max(V) <= 12 (all {checked_p} subsets missing 2, 3, or 5): "
        f"ALL strictly > 1/10!"
    )


def main() -> None:
    t0 = time.perf_counter()
    check_theorem_1()
    check_theorem_2()
    check_theorem_3()
    check_theorem_4()
    elapsed = time.perf_counter() - t0
    print(f"\nALL 4 CHECK SUITES PASSED IN {elapsed:.2f}s (100% exact integer / Fraction arithmetic).")


if __name__ == "__main__":
    main()
