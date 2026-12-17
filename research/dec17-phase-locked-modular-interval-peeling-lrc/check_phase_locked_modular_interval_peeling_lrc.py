"""Exact pure-integer / Fraction verification for Phase-Locked Period-Remainder Bounds,
Universal Prime-(n+1) Single-Multiple & Missing-Block Peeling, Sub-Critical Modular-Interval
Peeling (Arbitrary Speed Sets V, q in {2..n}, Parity Split q=2), and Modular-Scale Inverse Bounds.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every O(1) exact cumulative bad-measure integral, phase-locked bound, clearance radius
eps_q^{+/-}(a), lonely-measure lower bound, inverse harmonic-sum barrier, and constructive
rational lonely-time witness is verified strictly in exact Python ``int`` and ``Fraction``.
"""

from __future__ import annotations

import random
import time
from fractions import Fraction
from math import gcd


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def frac_part(x: Fraction) -> Fraction:
    return x - (x.numerator // x.denominator)


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def exact_F_delta(x: Fraction, delta: Fraction) -> Fraction:
    """Exact cumulative bad measure meas({u in [0, x] : ||u|| < delta}) for x >= 0, 0 < delta < 1/2."""
    assert x >= 0 and Fraction(0) < delta < Fraction(1, 2)
    m = x.numerator // x.denominator
    f = x - m
    if f <= delta:
        rem = f
    elif f <= Fraction(1) - delta:
        rem = delta
    else:
        rem = delta + (f - (Fraction(1) - delta))
    return 2 * delta * m + rem


def exact_bad_measure_in_interval(r: int, lo: Fraction, hi: Fraction, delta: Fraction) -> Fraction:
    """Exact O(1) pure-Fraction measure of {t in [lo, hi] : ||r*t|| < delta}."""
    assert r >= 1 and lo <= hi
    return (exact_F_delta(r * hi, delta) - exact_F_delta(r * lo, delta)) / r


def exact_clearance_radii(V_non: list[int], q: int, a: int, n: int) -> tuple[Fraction, Fraction]:
    """Exact maximal right & left clearance radii eps_q^+(a), eps_q^-(a) around t = a/q for V_non."""
    d0 = Fraction(1, n + 1)
    eps_plus = Fraction(1)
    eps_minus = Fraction(1)
    for v in V_non:
        assert v % q != 0
        fp = frac_part(Fraction(a * v, q))
        ep = (Fraction(1) - d0 - fp) / v
        em = (fp - d0) / v
        if ep < eps_plus:
            eps_plus = ep
        if em < eps_minus:
            eps_minus = em
    return eps_minus, eps_plus


def find_witness_in_interval(V: list[int], I_lo: Fraction, I_hi: Fraction, d0: Fraction) -> Fraction:
    """Constructive pure-Fraction rational lonely-time witness inside [I_lo, I_hi]."""
    for steps in [12, 60, 240, 1200]:
        for j in range(steps + 1):
            t = I_lo + (I_hi - I_lo) * Fraction(j, steps)
            if all(exact_frac_dist(v * t) >= d0 for v in V):
                return t
    raise AssertionError("No rational witness found inside [I_lo, I_hi]!")


# =============================================================================
# CHECK 1: Theorem 1 — Sharp Phase-Locked Period-Remainder Lemma (2x Sharper!)
# =============================================================================
def check_1_phase_locked_lemma() -> None:
    print("=== Check 1: Theorem 1 (Sharp Phase-Locked Period-Remainder Lemma: 2x Sharper When r*t_0 in Z) ===")
    tested = 0
    for n in [4, 10, 25, 60]:
        delta = Fraction(1, n + 1)
        for q in [2, 3, 5, n + 1]:
            for mult in [1, 2, 7, 10**20]:
                r = mult * q
                t0 = Fraction(1, q)
                assert (r * t0).denominator == 1  # phase-locked: r * t0 in Z!
                for eps in [
                    Fraction(delta, 2 * r),
                    Fraction(delta, r),
                    Fraction(1, 2 * r),
                    Fraction(1 + delta, r),
                    Fraction(3, r) + Fraction(delta, r),
                    Fraction(1, 3 * n),
                ]:
                    exact_m = exact_bad_measure_in_interval(r, t0, t0 + eps, delta)
                    bound_pl = 2 * delta * eps + (delta * (Fraction(1) - 2 * delta)) / r
                    assert exact_m <= bound_pl, f"Phase-locked bound violated: {exact_m} > {bound_pl}"
                    tested += 1
    # Exact zero-slack sharpness check at r * eps = m + delta
    delta_s = Fraction(1, 13)
    r_s = 11
    t0_s = Fraction(1, 11)
    eps_s = (Fraction(2) + delta_s) / r_s
    ex_s = exact_bad_measure_in_interval(r_s, t0_s, t0_s + eps_s, delta_s)
    bd_s = 2 * delta_s * eps_s + (delta_s * (Fraction(1) - 2 * delta_s)) / r_s
    assert ex_s == bd_s
    print(f"  [PASS] Phase-locked bound verified across {tested} intervals (r up to 10^22); zero-slack equality at {ex_s}")


# =============================================================================
# CHECK 2: Theorem 2 — Universal Prime-(n+1) Single-Multiple & Missing-Block Peeling (Arbitrary V!)
# =============================================================================
def check_2_universal_prime_n1_peeling() -> None:
    print("=== Check 2: Theorem 2 (Universal Prime-(n+1) Single-Multiple & Missing-Block Peeling for Arbitrary V) ===")
    rng = random.Random(2027)
    # 2A. Single-multiple theorem across 200 completely arbitrary chaotic V (prime p = n+1 up to 101, r0 up to 10^40)
    checked = 0
    for n in [4, 6, 10, 12, 16, 18, 22, 28, 40, 100]:
        p = n + 1
        d0 = Fraction(1, p)
        for _ in range(5):
            V_non: list[int] = []
            used: set[int] = set()
            while len(V_non) < n - 1:
                x = rng.randint(1, 5000)
                if x % p != 0 and x not in used:
                    used.add(x)
                    V_non.append(x)
            M_non = max(V_non)
            m_min = (M_non + p - 1) // p
            hit = {v % p for v in V_non}
            d_star = next(d for d in range(1, p) if d not in hit)
            a = (-pow(d_star, -1, p)) % p
            eps_max = Fraction(1, p * M_non)
            for m in [m_min, m_min + 1, 10**6, 10**40]:
                r0 = m * p
                V = V_non + [r0]
                sweep = r0 * eps_max
                if sweep <= Fraction(n, p):
                    t_star = Fraction(a, p) + eps_max
                else:
                    t_star = Fraction(a, p) + Fraction(1, 2 * r0)
                assert min_dist_exact(V, t_star) >= d0
                checked += 1
    print(f"  [PASS] 2A Universal Prime-(n+1) Single-Multiple Theorem: {checked}/200 arbitrary chaotic V certified (r0 up to 10^40)!")

    # 2B. General multi-multiple (c_V(n+1) = s >= 2) missing-block peeling with 2x-sharper phase-locked bound!
    # Take arbitrary non-Wills V_non avoiding a congruence L-block mod (n+1), plus s arbitrary huge multiples R_0!
    n = 40  # p = 41 prime
    p = 41
    d0 = Fraction(1, p)
    L = 10
    # Arbitrary chaotic V_non with residues in {1..30} mod 41 (missing {-1..-10} = {31..40}, so a=1 gives L=10!)
    V_non = [41 * rng.randint(0, 10) + rng.randint(1, 30) for _ in range(28)]
    V_non = sorted(set(V_non))
    # Top up to exactly 28 distinct elements
    cand = 1
    while len(V_non) < 28:
        if 1 <= (cand % p) <= 30 and cand not in V_non:
            V_non.append(cand)
        cand += 1
    M_non = max(V_non)
    # Add s = 12 arbitrary huge multiples of 41 (> 2 * M_non, up to 10^40 * 41)
    R_0 = [p * (2 * M_non + 7 * i) for i in range(11)] + [p * 10**40]
    V_multi = V_non + R_0
    assert len(V_multi) == n and len(set(V_multi)) == n
    eps_lo, eps_hi = exact_clearance_radii(V_non, p, 1, n)
    assert eps_hi >= Fraction(L, p * M_non)
    I_lo, I_hi = Fraction(1, p), Fraction(1, p) + eps_hi
    harm = sum((Fraction(1, r) for r in R_0), Fraction(0))
    # Phase-locked bound (Theorem 2B, 2x sharper than general Lemma 3A!)
    bad_ub = Fraction(2 * len(R_0), p) + (Fraction(n - 1, p * p) / eps_hi) * harm
    ex_ub = sum((exact_bad_measure_in_interval(r, I_lo, I_hi, d0) for r in R_0), Fraction(0)) / eps_hi
    assert ex_ub <= bad_ub < Fraction(1)
    t_star = find_witness_in_interval(V_multi, I_lo, I_hi, d0)
    assert min_dist_exact(V_multi, t_star) >= d0
    print(
        f"  [PASS] 2B Multi-multiple missing-block (n=40, s=12 mults of 41, L=10, M_non={M_non}): "
        f"phase-locked bad_ub={float(bad_ub):.4f} < 1 (exact={float(ex_ub):.4f}), witness {t_star}"
    )


# =============================================================================
# CHECK 3 & 4: Theorem 3 — Universal Sub-Critical Modular-Interval Peeling (q in {2..n}) + Witnesses
# =============================================================================
def check_3_and_4_subcritical_modular_peeling() -> None:
    print("=== Check 3 & 4: Theorem 3 (Universal Sub-Critical Modular-Interval Peeling q=2,3,5,7,11 + Witnesses) ===")
    rng = random.Random(7200)
    # 7 completely non-Wills, arbitrary two-scale modular-split speed sets (including chaotic/random V_non and r up to 10^50!)
    cases: list[tuple[str, int, list[int]]] = [
        (
            "q=2 Parity split (n=40, 25 odd + 15 huge even)",
            2,
            [2 * i + 1 for i in range(25)] + [400 + 2 * i for i in range(14)] + [2 * 10**50],
        ),
        (
            "q=2 Chaotic Parity split (n=100, 60 odd + 40 huge even)",
            2,
            sorted(rng.sample(range(1, 240, 2), 60)) + [2000 + 2 * i for i in range(39)] + [2 * 10**50],
        ),
        (
            "q=3 Mod-3 split (n=60, 40 non-3 + 20 huge mult-3)",
            3,
            [x for x in range(1, 70) if x % 3 != 0][:40] + [3 * (300 + i) for i in range(19)] + [3 * 10**50],
        ),
        (
            "q=5 Mod-5 split (n=50, 35 non-5 + 15 huge mult-5)",
            5,
            [x for x in range(1, 50) if x % 5 != 0][:35] + [5 * (200 + i) for i in range(14)] + [5 * 10**50],
        ),
        (
            "q=7 Mod-7 split (n=70, 50 non-7 + 20 huge mult-7)",
            7,
            [x for x in range(1, 65) if x % 7 != 0][:50] + [7 * (300 + i) for i in range(19)] + [7 * 10**50],
        ),
        (
            "q=11 Mod-11 split (n=80, 55 non-11 + 25 huge mult-11)",
            11,
            [x for x in range(1, 70) if x % 11 != 0][:55] + [11 * (400 + i) for i in range(24)] + [11 * 10**50],
        ),
        (
            "q=2 Asymmetric 45% even (n=100, 55 odd + 45 ultra-fast even)",
            2,
            [2 * i + 1 for i in range(55)] + [12000 + 2 * i for i in range(44)] + [2 * 10**50],
        ),
    ]
    for label, q, V in cases:
        n = len(V)
        assert len(set(V)) == n
        d0 = Fraction(1, n + 1)
        R_q = [v for v in V if v % q == 0]
        V_non = [v for v in V if v % q != 0]
        M_q = max(V_non)
        # Theorem 3A symmetric interval around 1/q
        eps_q = Fraction(n + 1 - q, q * (n + 1) * M_q)
        I_lo, I_hi = Fraction(1, q) - eps_q, Fraction(1, q) + eps_q
        I_len = 2 * eps_q
        # Certify every v in V_non stays 100% lonely across [I_lo, I_hi] (no integer crossing!)
        for v in V_non:
            assert exact_frac_dist(v * I_lo) >= d0 and exact_frac_dist(v * I_hi) >= d0
            assert (v * I_lo).numerator // (v * I_lo).denominator == (v * I_hi).numerator // (v * I_hi).denominator
        harm = sum((Fraction(1, r) for r in R_q), Fraction(0))
        bad_ub = Fraction(2 * len(R_q), n + 1) + Fraction(q * (n - 1) * M_q, (n + 1 - q) * (n + 1)) * harm
        ex_ub = sum((exact_bad_measure_in_interval(r, I_lo, I_hi, d0) for r in R_q), Fraction(0)) / I_len
        assert ex_ub <= bad_ub < Fraction(1), f"Failed {label}: {float(bad_ub)}"
        lonely_lb = (Fraction(1) - ex_ub) * I_len
        assert lonely_lb > Fraction(0)

        # Also verify Theorem 3B residue-optimized exact clearance radius >= eps_q!
        em_opt, ep_opt = exact_clearance_radii(V_non, q, 1, n)
        assert em_opt >= eps_q and ep_opt >= eps_q

        # Independent constructive pure-Fraction witness inside [I_lo, I_hi]!
        t_star = find_witness_in_interval(V, I_lo, I_hi, d0)
        md = min_dist_exact(V, t_star)
        assert I_lo <= t_star <= I_hi and md >= d0
        print(
            f"  [PASS] {label:58s} | ub={float(bad_ub):.4f} (ex={float(ex_ub):.4f}) | "
            f"g>={float(lonely_lb):.2e} | w={t_star} (min={md})"
        )


# =============================================================================
# CHECK 5: Theorem 3B Optimization Boost & Theorem 4 Inverse Modular-Scale Obstruction
# =============================================================================
def check_5_residue_optimization_and_inverse_bounds() -> None:
    print("=== Check 5: Theorem 3B Residue-Optimized Clearance Boost & Theorem 4 Inverse Modular-Scale Barriers ===")
    # 5A. Show Theorem 3B (optimizing a in (Z/qZ)^* + exact eps_q^{+/-}(a)) certifies a tighter set where uniform 3A > 1!
    # At q = 5, n = 30: V_non has 20 speeds with small max on residue 1,4 mod 5 and large max on residue 2,3 mod 5!
    # At a = 1, residue 2,3 sit at 2/5, 3/5 (far from 0,1!), so large speeds on 2,3 do NOT shrink eps_5(1)!
    V_non_opt = [5 * i + 1 for i in range(5)] + [5 * i + 4 for i in range(5)] + [5 * (10 + i) + 2 for i in range(5)] + [5 * (10 + i) + 3 for i in range(5)]
    R_5_opt = [5 * (60 + i) for i in range(9)] + [5 * 10**30]
    V_opt = V_non_opt + R_5_opt
    n = len(V_opt)
    assert n == 30
    d0 = Fraction(1, 31)
    M_q = max(V_non_opt)
    harm = sum((Fraction(1, r) for r in R_5_opt), Fraction(0))
    # Uniform Theorem 3A bound uses M_q = 73 -> exceeds 1!
    ub_3a = Fraction(2 * len(R_5_opt), 31) + Fraction(5 * 29 * M_q, 26 * 31) * harm
    assert ub_3a > Fraction(1)
    # Residue-optimized Theorem 3B bound at a = 1 uses exact eps_5^{+/-}(1) -> strictly < 1!
    em, ep = exact_clearance_radii(V_non_opt, 5, 1, n)
    I_lo, I_hi = Fraction(1, 5) - em, Fraction(1, 5) + ep
    I_len = em + ep
    ub_3b = Fraction(2 * len(R_5_opt), 31) + (Fraction(2 * 29, 31 * 31) / I_len) * harm
    assert ub_3b < Fraction(1)
    t_star = find_witness_in_interval(V_opt, I_lo, I_hi, d0)
    assert min_dist_exact(V_opt, t_star) >= d0
    print(
        f"  [PASS] 5A Residue-optimized Thm 3B boost (q=5, n=30): uniform Thm 3A={float(ub_3a):.4f} > 1 "
        f"-> Thm 3B={float(ub_3b):.4f} < 1 (witness {t_star})"
    )

    # 5B. Verify Theorem 4 Inverse Modular-Scale Floor on Tight Wills {1..20} across ALL q in {2..20}
    V_w20 = list(range(1, 21))
    n_w = 20
    checked_q = 0
    for q in range(2, n_w + 1):
        R_q = [v for v in V_w20 if v % q == 0]
        V_non = [v for v in V_w20 if v % q != 0]
        c_q = len(R_q)
        assert c_q >= 1
        if 2 * c_q < n_w + 1:
            M_q = max(V_non)
            harm_actual = sum((Fraction(1, r) for r in R_q), Fraction(0))
            floor_req = Fraction((n_w + 1 - q) * (n_w + 1 - 2 * c_q), q * (n_w - 1) * M_q)
            assert harm_actual >= floor_req
            checked_q += 1
    print(f"  [PASS] 5B Theorem 4 Inverse harmonic-sum floor verified on Tight Wills {{1..20}} across all {checked_q} moduli q=2..20!")


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries() -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    # 6A. Excess-divisibility boundary (c_V(q) >= (n+1)/2): Theorem 3A needs c_V(q) < (n+1)/2,
    # while PR #70's Golden-Window nu_{dp}^* handles the exact dual regime c_V(q) > (n+1)/2!
    n = 40
    V_even_heavy = [41] + [2 * i for i in range(1, 23)] + [2 * i + 1 for i in range(1, 18)]
    c2 = sum(1 for v in V_even_heavy if v % 2 == 0)
    assert 2 * c2 >= n + 1  # Theorem 3A at q=2 cannot apply (2*c2/(n+1) > 1), whereas PR #70 q=76 wins at degree 1!
    print(f"  [PASS] 6A Excess-divisibility dual boundary (55% even, n=40): 2*c_2/(n+1)={2*c2}/{n+1} > 1 (handed to PR #70 nu_{{dp}}^*!)")

    # 6B. No-scale-gap boundary: on Tight Wills {1..20}, odd & even speeds are interleaved (M_2 = 19, min R_2 = 2),
    # so Theorem 3A's q=2 bound exceeds 1 (g=0 cannot be certified by a positive-measure interval bound!).
    V_w20 = list(range(1, 21))
    R_2 = [v for v in V_w20 if v % 2 == 0]
    M_2 = max(v for v in V_w20 if v % 2 != 0)
    ub_w20 = Fraction(2 * len(R_2), 21) + Fraction(2 * M_2, 21) * sum(Fraction(1, r) for r in R_2)
    assert ub_w20 > Fraction(2)
    print(f"  [PASS] 6B Interleaved-scale boundary (Tight Wills n=20, q=2): Thm 3A bad_ub={float(ub_w20):.4f} > 1 (handed to PR #70 nu_{{n+1}}^*!)")

    # 6C. Composite (n+1) boundary for Theorem 2A: when n+1 = 6 (composite), V_non can hit ALL coprime residues {1, 5} mod 6!
    V_comp = [1, 2, 3, 4, 5, 6]  # n=6? No, n=5, p=6: V_non = {1, 2, 3, 5}, r0 = 6!
    V_non_c = [1, 2, 3, 5]
    cop_hit = {v % 6 for v in V_non_c if gcd(v, 6) == 1}
    assert cop_hit == {1, 5}  # All phi(6) = 2 coprime residues hit despite only 4 elements!
    print("  [PASS] 6C Composite (n+1)=6 boundary: 4-element V_non={1,2,3,5} covers all phi(6)=2 coprime residues {1,5} mod 6")


def main() -> None:
    t0 = time.perf_counter()
    check_1_phase_locked_lemma()
    check_2_universal_prime_n1_peeling()
    check_3_and_4_subcritical_modular_peeling()
    check_5_residue_optimization_and_inverse_bounds()
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
