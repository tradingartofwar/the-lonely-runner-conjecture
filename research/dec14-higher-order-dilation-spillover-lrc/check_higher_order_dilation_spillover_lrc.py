#!/usr/bin/env python3
"""Exact rational verifier for Higher-Order Dilation Spillover (D_{2d+2} / D'_{2d+2}).

Implements 6 pure-Fraction checks (zero floating-point trust in assertions):
  1. Theorem 1: Alternating-binomial convex identity psi_{2d+2}(a) - (a-1)_+,
     Hu-Jing Lemma 4.3 monotonicity S_k(V; delta_0) >= 0, exact epsilon-invariance
     of the right-derivative formula, and exact Type-I concentric cancellation.
  2. Theorem 2: Poisson(alpha) Type-II covering ceilings alpha*(2d+2) pushing past
     Hu-Jing's sqrt(2) and past full LRC alpha = 2 (D'_6(2) = 13/45), plus the
     exact all-n finite-dissociated polynomial proving D'^{ind}_6(n) > 13/45 for all n >= 1.
  3. Theorem 3: All-n Zero-Spillover Rigidity of Wills {1..n} (S_k == 0 for k >= 2,
     D'_2 == 0) and exactness of D'_4 on ALL n-subsets of {1..n+1} (S_k == 0 for k >= 3),
     verified across all 104 Almost-Wills sets (n=2..14, all r=1..n) and n=15,20,25,30.
  4. Exhaustive C(9,6) = 84 and C(10,7) = 120 sweep comparing D'_2 vs D'_4 (202/202 exact).
  5. Universal diverse benchmark sweep via parameter-free D'_6 (9/9 non-tight > 0, 2/2 tight == 0).
  6. Direct finite-s Lebesgue measure lower bound D_{2d+2}(V; delta_0; s)/s <= g_V(delta_0)
     and honest scope boundary documentation (D'_4 failures recovered by D'_6, and a higher-multiplicity
     stress instance where fixed-degree D'_6 itself turns negative).
"""

from __future__ import annotations

import time
from fractions import Fraction
from itertools import combinations
from math import comb, factorial


# ---------------------------------------------------------------------------
# Exact rational circle-sweep engine for N_delta(t) = #{v in V : ||v*t|| < delta}
# ---------------------------------------------------------------------------


def exact_distribution_N(V: tuple[int, ...] | list[int], delta: Fraction) -> dict[int, Fraction]:
    """Return exact map {k: mu({t in [0, 1) : N_delta(t) == k})} in pure Fraction."""
    if not (0 < delta < Fraction(1, 2)):
        raise ValueError(f"delta must lie in (0, 1/2), got {delta}")

    events: list[tuple[Fraction, int]] = []
    base = 0
    for v in V:
        half = delta / v
        for a in range(v):
            center = Fraction(a, v)
            left = center - half
            right = center + half
            if left < 0:
                base += 1
                events.append((right, -1))
                events.append((1 + left, 1))
            elif right > 1:
                base += 1
                events.append((right - 1, -1))
                events.append((left, 1))
            else:
                events.append((left, 1))
                events.append((right, -1))

    events.sort(key=lambda pair: pair[0])
    meas: dict[int, Fraction] = {}
    cur = base
    prev = Fraction(0)
    idx = 0
    n_events = len(events)
    while idx < n_events:
        x = events[idx][0]
        if x > prev:
            meas[cur] = meas.get(cur, Fraction(0)) + (x - prev)
        while idx < n_events and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    if prev < 1:
        meas[cur] = meas.get(cur, Fraction(0)) + (1 - prev)

    assert sum(meas.values(), Fraction(0)) == 1
    return meas


def safe_infinitesimal_eps(V: tuple[int, ...] | list[int], delta0: Fraction) -> Fraction:
    """Return exact rational eps > 0 strictly small enough that NO two distinct
    breakpoints of N_{s*delta0} cross for s in [1, 1 + eps]."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for v in V:
        half = delta0 / v
        for a in range(v):
            center = Fraction(a, v)
            for end in (center - half, center + half):
                x = end % 1
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    min_gap = min(spts[i + 1] - spts[i] for i in range(len(spts) - 1))
    # Any two breakpoints move at combined speed <= 2 * delta0 / min(V).
    # Choosing eps = min_gap * min(V) / (8 * delta0) keeps max relative drift <= min_gap / 4.
    eps = min_gap * min(V) / (8 * delta0)
    # Also ensure (1 + eps) * delta0 < 1/2
    max_eps = (Fraction(1, 2) - delta0) / (2 * delta0)
    return min(eps, max_eps)


def psi_even(a: int, max_m: int) -> int:
    """Alternating binomial polynomial psi_{2d+2}(a) = sum_{m=2}^{max_m} (-1)^m C(a, m)."""
    assert max_m >= 2 and max_m % 2 == 0
    return sum(((-1) ** m) * comb(a, m) for m in range(2, min(max_m, a) + 1))


def exact_dilation_invariants(
    V: tuple[int, ...] | list[int],
    delta0: Fraction,
    degrees: tuple[int, ...] = (2, 4, 6),
    eps_divisor: int = 1,
) -> dict[str, object]:
    """Compute exact g_V(delta0), g_V(delta0) - delta0 * g'_V(delta0^+),
    all spillover derivatives S_k(V; delta0), and D'_{2d+2}(V; delta0)."""
    eps = safe_infinitesimal_eps(V, delta0) / eps_divisor
    delta1 = delta0 * (1 + eps)
    m0 = exact_distribution_N(V, delta0)
    m1 = exact_distribution_N(V, delta1)

    g0 = m0.get(0, Fraction(0))
    g1 = m1.get(0, Fraction(0))
    # Because g_V((1+u)*delta0) is affine linear on [0, eps],
    # ((1+eps)*g0 - g1) / eps == g0 - delta0 * g'(delta0^+) EXACTLY.
    area_plus_perim = ((1 + eps) * g0 - g1) / eps

    max_a = max(max(m0.keys()), max(m1.keys()))
    S_k: dict[int, Fraction] = {}
    for k in range(1, max_a):
        ex0 = sum((a - k) * p for a, p in m0.items() if a > k)
        ex1 = sum((a - k) * p for a, p in m1.items() if a > k)
        # Because E[(N_{(1+u)*delta0} - k)_+] is affine linear on [0, eps],
        # (ex1 - (1+eps)*ex0) / eps == d/ds|_{s=1^+} [ (1/s) E[(N_{s*delta0} - k)_+] ] EXACTLY.
        S_k[k] = (ex1 - (1 + eps) * ex0) / eps

    D_prime: dict[int, Fraction] = {}
    for deg in degrees:
        assert deg >= 2 and deg % 2 == 0
        e0 = sum(psi_even(a, deg) * p for a, p in m0.items())
        e1 = sum(psi_even(a, deg) * p for a, p in m1.items())
        # d/ds|_{s=1^+} [ E[psi_{deg}(N_{s*delta0})] / s ] = (e1 - (1+eps)*e0) / eps
        D_prime[deg] = Fraction(1) - (e1 - (1 + eps) * e0) / eps

    return {
        "g0": g0,
        "area_plus_perim": area_plus_perim,
        "S_k": S_k,
        "D_prime": D_prime,
        "m0": m0,
        "m1": m1,
        "eps": eps,
    }


def finite_s_measure_lb(
    V: tuple[int, ...] | list[int],
    delta0: Fraction,
    s: Fraction,
    deg: int,
) -> tuple[Fraction, Fraction]:
    """Return (exact g_V(delta0), direct finite-s lower bound D_{deg}(V; delta0; s) / s)."""
    assert s > 1 and s * delta0 < Fraction(1, 2)
    m0 = exact_distribution_N(V, delta0)
    m1 = exact_distribution_N(V, s * delta0)
    g0 = m0.get(0, Fraction(0))
    e0 = sum(psi_even(a, deg) * p for a, p in m0.items())
    e1 = sum(psi_even(a, deg) * p for a, p in m1.items())
    rhs = (s - 1) - (e1 - s * e0)
    return g0, rhs / s


# ---------------------------------------------------------------------------
# Polynomial arithmetic helpers in pure Fraction
# ---------------------------------------------------------------------------


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    length = max(len(a), len(b))
    return [
        (a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
        for i in range(length)
    ]


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_pow(p: list[Fraction], k: int) -> list[Fraction]:
    res = [Fraction(1)]
    for _ in range(k):
        res = poly_mul(res, p)
    return res


def poly_shift(p: list[Fraction], shift: int) -> list[Fraction]:
    res = [Fraction(0)]
    base = [Fraction(shift), Fraction(1)]
    for deg, coeff in enumerate(p):
        term = [coeff * x for x in poly_pow(base, deg)]
        res = poly_add(res, term)
    return res


def falling_poly(m: int) -> list[Fraction]:
    res = [Fraction(1)]
    for j in range(m):
        res = poly_mul(res, [Fraction(-j), Fraction(1)])
    return res


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Convex Identity, Hu-Jing Lemma 4.3, & Concentric Cancellation
# ---------------------------------------------------------------------------


def check_1_theorem1_identity_and_invariance() -> None:
    print("[Check 1] Theorem 1: Alternating-binomial convex identity, Hu-Jing Lemma 4.3, & invariance")
    # 1a. Pointwise convex identity for d = 0..5, a = 0..30
    for d in range(6):
        deg = 2 * d + 2
        for a in range(31):
            lhs = psi_even(a, deg) - max(a - 1, 0)
            rhs = sum(comb(k - 2, 2 * d) * max(a - k, 0) for k in range(deg, a))
            assert lhs == rhs, f"Identity failed at d={d}, a={a}: {lhs} != {rhs}"
            assert lhs >= 0
            if a <= deg:
                assert lhs == 0

    # 1b. Exact spillover identity, S_k >= 0, and exact epsilon-invariance across diverse sets
    diverse_sets = [
        ("Wills n=6", [1, 2, 3, 4, 5, 6]),
        ("Almost-Wills n=6", [1, 2, 3, 4, 5, 7]),
        ("Sporadic {1,3,4,7}", [1, 3, 4, 7]),
        ("Mersenne pow2 n=7", [1, 2, 4, 8, 16, 32, 64]),
        ("Primes n=7", [2, 3, 5, 7, 11, 13, 17]),
        ("Sidon n=7", [1, 2, 5, 11, 19, 30, 44]),
        ("2-cluster n=10", [1, 2, 3, 4, 5, 61, 62, 63, 64, 65]),
        ("3-smooth M=9", [1, 2, 3, 4, 6, 8, 9]),
    ]
    for name, V in diverse_sets:
        d0 = Fraction(1, len(V) + 1)
        res1 = exact_dilation_invariants(V, d0, degrees=(2, 4, 6, 8), eps_divisor=1)
        res2 = exact_dilation_invariants(V, d0, degrees=(2, 4, 6, 8), eps_divisor=3)
        assert res1["area_plus_perim"] == res2["area_plus_perim"], f"eps mismatch on {name}"
        assert res1["S_k"] == res2["S_k"], f"S_k eps mismatch on {name}"
        assert res1["D_prime"] == res2["D_prime"], f"D_prime eps mismatch on {name}"

        S_k: dict[int, Fraction] = res1["S_k"]  # type: ignore[assignment]
        ap: Fraction = res1["area_plus_perim"]  # type: ignore[assignment]
        D_prime: dict[int, Fraction] = res1["D_prime"]  # type: ignore[assignment]
        for k, val in S_k.items():
            assert val >= 0, f"Hu-Jing Lemma 4.3 violated on {name} at k={k}: {val}"
        for d in range(4):
            deg = 2 * d + 2
            recon = ap - sum(
                comb(k - 2, 2 * d) * val for k, val in S_k.items() if k >= deg
            )
            assert D_prime[deg] == recon, f"Reconstruction failed on {name}, deg={deg}"
            assert D_prime[deg] <= ap

    # 1c. Exact Type-I concentric cancellation: {1, 2, 4, 8, 16} at delta0 = 1/100
    # At t = 0 all 5 runners overlap (N = 5), yet all distinct rational centers are separated
    # so EVERY non-linear spillover S_k == 0 and D'_2 == D'_4 == D'_6 == 1 identically!
    V_conc = [1, 2, 4, 8, 16]
    res_conc = exact_dilation_invariants(V_conc, Fraction(1, 100), degrees=(2, 4, 6))
    assert all(val == 0 for val in res_conc["S_k"].values())  # type: ignore[union-attr]
    assert res_conc["area_plus_perim"] == Fraction(1)
    assert res_conc["D_prime"][2] == Fraction(1)  # type: ignore[index]
    assert res_conc["D_prime"][4] == Fraction(1)  # type: ignore[index]
    assert res_conc["D_prime"][6] == Fraction(1)  # type: ignore[index]
    print("  PASS: convex identity (d=0..5, a=0..30), S_k >= 0, eps-invariance (8 sets), Type-I cancellation == 1.")


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 — Type-II Poisson(alpha) Ceilings & All-n Finite Dissociated Proof
# ---------------------------------------------------------------------------


def F_poisson(alpha: Fraction, max_m: int) -> Fraction:
    """D'_{max_m} evaluated on Poisson(alpha) = 1 - sum_{m=2}^{max_m} (-1)^m (m-1)/m! * alpha^m."""
    return Fraction(1) - sum(
        Fraction(((-1) ** m) * (m - 1), factorial(m)) * (alpha**m)
        for m in range(2, max_m + 1)
    )


def d_prime_binomial(n: int, max_m: int) -> Fraction:
    """Exact D'_{max_m} on independent Binomial(n, 2s/(n+1)) at delta0 = 1/(n+1)."""
    p = Fraction(2, n + 1)
    return Fraction(1) - sum(
        ((-1) ** m) * (m - 1) * comb(n, m) * (p**m)
        for m in range(2, min(max_m, n) + 1)
    )


def check_2_theorem2_type2_ceiling_and_all_n_dissociated() -> None:
    print("[Check 2] Theorem 2: Type-II Poisson(alpha) ceilings & exact all-n dissociated proof")
    # Exact rational brackets for first positive root alpha*(2d+2) of F_{2d+2}(alpha) = 0
    brackets = [
        (2, Fraction(14142, 10000), Fraction(14143, 10000), Fraction(-1, 1)),
        (4, Fraction(18079, 10000), Fraction(18080, 10000), Fraction(-1, 3)),
        (6, Fraction(23264, 10000), Fraction(23265, 10000), Fraction(13, 45)),
        (8, Fraction(28708, 10000), Fraction(28709, 10000), Fraction(25, 63)),
        (10, Fraction(34245, 10000), Fraction(34246, 10000), Fraction(5749, 14175)),
    ]
    for deg, lo, hi, expected_at_2 in brackets:
        val_lo = F_poisson(lo, deg)
        val_hi = F_poisson(hi, deg)
        val_2 = F_poisson(Fraction(2), deg)
        assert val_lo > 0 and val_hi < 0, f"Root bracket failed for deg={deg}"
        assert val_2 == expected_at_2, f"F_{deg}(2) mismatch: {val_2} != {expected_at_2}"
        print(
            f"  D'_{deg:2d}: alpha* in ({float(lo):.4f}, {float(hi):.4f}), "
            f"F_{deg}(2) = {val_2} ({float(val_2):+.6f})"
        )

    # Exact polynomial expansion of 45*(n+1)^6 * (D'^{ind}_6(n) - 13/45) in powers of m = n - 3
    P = poly_pow([Fraction(1), Fraction(1)], 6)
    for m in range(2, 7):
        coeff = Fraction(-((-1) ** m) * (m - 1) * (2**m), factorial(m))
        term = [c * coeff for c in falling_poly(m)]
        term = poly_mul(term, poly_pow([Fraction(1), Fraction(1)], 6 - m))
        P = poly_add(P, term)

    Q = poly_add(P, [Fraction(-13, 45) * x for x in poly_pow([Fraction(1), Fraction(1)], 6)])
    Q_m3 = poly_shift(Q, 3)
    Q_m3_int = [int(c * 45) for c in Q_m3]
    for c in Q_m3:
        assert (c * 45).denominator == 1
    expected_coeffs = [38912, 52176, 29392, 8800, 1570, 150, 0]
    assert Q_m3_int == expected_coeffs, f"Polynomial coeffs mismatch: {Q_m3_int}"
    assert all(c > 0 for c in Q_m3_int[:-1])

    # Cross-check exact polynomial against direct Binomial formula for n = 1..20
    for n in range(1, 21):
        val_direct = d_prime_binomial(n, 6)
        val_poly = sum(P[k] * (n**k) for k in range(len(P))) / ((n + 1) ** 6)
        assert val_direct == val_poly
        assert val_direct > Fraction(13, 45)

    print(
        "  PASS: 45*(n+1)^6*(D'^{ind}_6(n) - 13/45) = "
        "38912 + 52176m + 29392m^2 + 8800m^3 + 1570m^4 + 150m^5 > 0 (m=n-3 >= 0; n=1,2 also > 13/45)."
    )


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 — All-n Zero-Spillover Rigidity of Wills & Almost-Wills
# ---------------------------------------------------------------------------


def check_3_theorem3_wills_and_almost_wills() -> None:
    print("[Check 3] Theorem 3: All-n Zero-Spillover Rigidity of Wills & ALL subsets of {1..n+1}")
    # 3a. Wills {1..n} for n = 2..18: S_k == 0 for all k >= 2, D'_2 == 0
    for n in range(2, 19):
        V = list(range(1, n + 1))
        res = exact_dilation_invariants(V, Fraction(1, n + 1), degrees=(2, 4))
        S_k: dict[int, Fraction] = res["S_k"]  # type: ignore[assignment]
        assert res["g0"] == 0
        assert res["area_plus_perim"] == 0
        assert all(val == 0 for k, val in S_k.items() if k >= 2), f"Wills n={n} had S_k>0: {S_k}"
        assert res["D_prime"][2] == 0  # type: ignore[index]
        assert res["D_prime"][4] == 0  # type: ignore[index]
    print("  Wills {1..n} (n=2..18): 17/17 exact S_k == 0 for all k >= 2 and D'_2 == 0.")

    # 3b. ALL 104 Almost-Wills sets {1..n+1} \ {r} for n = 2..14, r = 1..n
    total_aw = 0
    d2_cert_aw = 0
    for n in range(2, 15):
        d0 = Fraction(1, n + 1)
        for r in range(1, n + 1):
            V = [x for x in range(1, n + 2) if x != r]
            res = exact_dilation_invariants(V, d0, degrees=(2, 4))
            S_k = res["S_k"]  # type: ignore[assignment]
            ap: Fraction = res["area_plus_perim"]  # type: ignore[assignment]
            assert all(val == 0 for k, val in S_k.items() if k >= 3), (
                f"Almost-Wills n={n}, r={r} had S_k>0 for k>=3: {S_k}"
            )
            assert res["D_prime"][4] == ap  # type: ignore[index]
            assert res["D_prime"][4] > 0  # type: ignore[index]
            assert res["g0"] > 0  # type: ignore[operator]
            total_aw += 1
            if res["D_prime"][2] > 0:  # type: ignore[index]
                d2_cert_aw += 1
    assert total_aw == 104
    print(
        f"  ALL Almost-Wills (n=2..14, all r=1..n): {total_aw}/{total_aw} EXACT "
        f"(S_k == 0 for k >= 3, D'_4 == g - delta0*g' > 0; quadratic D'_2 certified {d2_cert_aw}/{total_aw})."
    )

    # 3c. Large-n Almost-Wills {1..n-1, n+1} at n = 15, 20, 25, 30
    for n in (15, 20, 25, 30):
        V = list(range(1, n)) + [n + 1]
        d0 = Fraction(1, n + 1)
        res = exact_dilation_invariants(V, d0, degrees=(2, 4))
        S_k = res["S_k"]  # type: ignore[assignment]
        ap = res["area_plus_perim"]  # type: ignore[assignment]
        assert all(val == 0 for k, val in S_k.items() if k >= 3)
        assert res["D_prime"][4] == ap  # type: ignore[index]
        assert res["D_prime"][4] > 0  # type: ignore[index]
        print(
            f"  Almost-Wills n={n:2d} ({{1..{n-1},{n+1}}}): "
            f"g0={float(res['g0']):.6f}, D'_2={float(res['D_prime'][2]):+.6f}, "  # type: ignore[index]
            f"D'_4={float(res['D_prime'][4]):+.6f} == g-delta*g' EXACT"  # type: ignore[index]
        )


# ---------------------------------------------------------------------------
# Check 4: Exhaustive C(9,6) = 84 and C(10,7) = 120 Sweep
# ---------------------------------------------------------------------------


def check_4_exhaustive_c96_c107() -> None:
    print("[Check 4] Exhaustive C(9,6) = 84 and C(10,7) = 120 comparison (D'_2 vs D'_4)")
    for M, n in ((9, 6), (10, 7)):
        d0 = Fraction(1, n + 1)
        total = 0
        non_tight = 0
        tight = 0
        d2_pos = 0
        d4_pos = 0
        d4_exact = 0
        for V in combinations(range(1, M + 1), n):
            # Reduce by gcd? Check raw sets directly as in PR #39!
            total += 1
            res = exact_dilation_invariants(V, d0, degrees=(2, 4))
            g0: Fraction = res["g0"]  # type: ignore[assignment]
            ap: Fraction = res["area_plus_perim"]  # type: ignore[assignment]
            d2: Fraction = res["D_prime"][2]  # type: ignore[index]
            d4: Fraction = res["D_prime"][4]  # type: ignore[index]
            if g0 == 0:
                tight += 1
                assert d2 == 0 and d4 == 0 and ap == 0
            else:
                non_tight += 1
                if d2 > 0:
                    d2_pos += 1
                if d4 > 0:
                    d4_pos += 1
                if d4 == ap:
                    d4_exact += 1
        assert tight == 1
        assert d4_pos == non_tight
        assert d4_exact == non_tight
        print(
            f"  C({M},{n}) = {total} ({non_tight} non-tight, {tight} tight): "
            f"D'_2 > 0 on {d2_pos}/{non_tight}; D'_4 == g-delta*g' > 0 on {d4_exact}/{non_tight} (100.0% EXACT)!"
        )


# ---------------------------------------------------------------------------
# Check 5: Universal Diverse Benchmark Sweep via Parameter-Free D'_6
# ---------------------------------------------------------------------------


def check_5_diverse_benchmarks_d6() -> None:
    print("[Check 5] Universal diverse benchmark sweep via parameter-free D'_6")
    non_tight_cases = [
        ("Almost-Wills n=30", list(range(1, 30)) + [31]),
        ("Mersenne pow2 n=7", [1, 2, 4, 8, 16, 32, 64]),
        ("Powers of 3 n=6", [1, 3, 9, 27, 81, 243]),
        ("Primes n=7", [2, 3, 5, 7, 11, 13, 17]),
        ("Sidon n=10", [1, 2, 5, 11, 19, 30, 44, 61, 81, 97]),
        ("2-cluster {1..5}U{61..65}", [1, 2, 3, 4, 5, 61, 62, 63, 64, 65]),
        ("3-smooth M=9", [1, 2, 3, 4, 6, 8, 9]),
        ("5-smooth M=15", [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15]),
        ("Fibonacci n=8", [1, 2, 3, 5, 8, 13, 21, 34]),
    ]
    tight_cases = [
        ("Wills n=7 (tight)", [1, 2, 3, 4, 5, 6, 7]),
        ("Sporadic {1,3,4,7} (tight)", [1, 3, 4, 7]),
    ]

    for name, V in non_tight_cases:
        d0 = Fraction(1, len(V) + 1)
        res = exact_dilation_invariants(V, d0, degrees=(2, 4, 6))
        d2 = res["D_prime"][2]  # type: ignore[index]
        d4 = res["D_prime"][4]  # type: ignore[index]
        d6 = res["D_prime"][6]  # type: ignore[index]
        ap = res["area_plus_perim"]  # type: ignore[assignment]
        assert res["g0"] > 0  # type: ignore[operator]
        assert d6 > 0, f"D'_6 failed on {name}: {d6}"
        assert d6 <= ap
        print(
            f"  {name:26s}: D'_2={float(d2):+.5f}  D'_4={float(d4):+.5f}  "
            f"D'_6={float(d6):+.5f}  (g-d*g'={float(ap):.5f})"
        )

    for name, V in tight_cases:
        d0 = Fraction(1, len(V) + 1)
        res = exact_dilation_invariants(V, d0, degrees=(2, 4, 6))
        assert res["g0"] == 0 and res["area_plus_perim"] == 0
        assert res["D_prime"][6] == 0  # type: ignore[index]
        print(
            f"  {name:26s}: D'_2={float(res['D_prime'][2]):+.5f}  "  # type: ignore[index]
            f"D'_4={float(res['D_prime'][4]):+.5f}  D'_6={float(res['D_prime'][6]):+.5f} (EXACT 0)"  # type: ignore[index]
        )


# ---------------------------------------------------------------------------
# Check 6: Direct Finite-s Measure Lower Bound & Honest Scope Boundary
# ---------------------------------------------------------------------------


def check_6_finite_s_measure_lb_and_boundaries() -> None:
    print("[Check 6] Direct finite-s Lebesgue measure lower bound & honest scope boundaries")
    # 6a. Exact Poisson(2) direct finite-s measure lower bound via D_6 at s = 6/5
    s_pois = Fraction(6, 5)
    def psi_pois(lam: Fraction, deg: int) -> Fraction:
        return sum(Fraction((-1) ** m, factorial(m)) * (lam**m) for m in range(2, deg + 1))

    pois_lb = ((s_pois - 1) - (psi_pois(2 * s_pois, 6) - s_pois * psi_pois(Fraction(2), 6))) / s_pois
    assert pois_lb > 0
    print(f"  Poisson(2) at s=6/5: g(delta0) >= {pois_lb} ({float(pois_lb):+.6f} > 0)")

    # 6b. Direct finite-s Lebesgue measure lower bounds on concrete runner sets
    finite_s_cases = [
        ("Almost-Wills n=10", list(range(1, 10)) + [11], Fraction(105, 100), 4),
        ("Mersenne pow2 n=7", [1, 2, 4, 8, 16, 32, 64], Fraction(105, 100), 6),
        ("Primes n=7", [2, 3, 5, 7, 11, 13, 17], Fraction(105, 100), 6),
        ("2-cluster {1..5}U{61..65}", [1, 2, 3, 4, 5, 61, 62, 63, 64, 65], Fraction(101, 100), 6),
    ]
    for name, V, s, deg in finite_s_cases:
        d0 = Fraction(1, len(V) + 1)
        g0, lb = finite_s_measure_lb(V, d0, s, deg)
        assert 0 < lb <= g0, f"Finite-s LB failed on {name}: lb={lb}, g0={g0}"
        print(
            f"  {name:26s} (D_{deg}, s={float(s):.2f}): "
            f"exact g0={float(g0):.6f} >= {float(lb):+.6f} > 0"
        )

    # 6c. Honest scope boundaries:
    #   (i) D'_4 fails negatively on Mersenne pow2 n=7 and 2-cluster {1..5}U{61..65} (both recovered by D'_6)
    res_m7 = exact_dilation_invariants([1, 2, 4, 8, 16, 32, 64], Fraction(1, 8), degrees=(4, 6))
    assert res_m7["D_prime"][4] < 0 and res_m7["D_prime"][6] > 0  # type: ignore[index]
    res_2c = exact_dilation_invariants([1, 2, 3, 4, 5, 61, 62, 63, 64, 65], Fraction(1, 11), degrees=(4, 6))
    assert res_2c["D_prime"][4] < 0 and res_2c["D_prime"][6] > 0  # type: ignore[index]

    #   (ii) Honest scope boundary of fixed-degree D'_6: under slow-fast multiscale nesting
    #        {1..6} U {101..106} (n=12), fast centers 1/101..1/106 penetrate the slow concentric
    #        stack around t=0 (since 1/101 < delta0/6 = 1/78), generating high-multiplicity
    #        non-concentric spillover S_k up to k=11. Here D'_6 < 0 and D'_8 < 0, while
    #        D'_10 > 0 restores positivity and D'_12 hits exact equality g - delta0*g'.
    V_stress = list(range(1, 7)) + list(range(101, 107))
    res_stress = exact_dilation_invariants(V_stress, Fraction(1, len(V_stress) + 1), degrees=(6, 8, 10, 12))
    d6_stress = res_stress["D_prime"][6]  # type: ignore[index]
    d8_stress = res_stress["D_prime"][8]  # type: ignore[index]
    d10_stress = res_stress["D_prime"][10]  # type: ignore[index]
    d12_stress = res_stress["D_prime"][12]  # type: ignore[index]
    ap_stress = res_stress["area_plus_perim"]  # type: ignore[assignment]
    print(
        f"  Stress boundary {{1..6}}U{{101..106}} (n=12): "
        f"D'_6={float(d6_stress):+.5f}, D'_8={float(d8_stress):+.5f}, "
        f"D'_10={float(d10_stress):+.5f}, D'_12={float(d12_stress):+.5f} == g-d*g' EXACT"
    )
    assert d6_stress < 0 and d8_stress < 0 and d10_stress > 0 and d12_stress == ap_stress


def main() -> None:
    t0 = time.monotonic()
    check_1_theorem1_identity_and_invariance()
    check_2_theorem2_type2_ceiling_and_all_n_dissociated()
    check_3_theorem3_wills_and_almost_wills()
    check_4_exhaustive_c96_c107()
    check_5_diverse_benchmarks_d6()
    check_6_finite_s_measure_lb_and_boundaries()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
