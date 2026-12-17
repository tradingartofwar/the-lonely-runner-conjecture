#!/usr/bin/env python3
"""
Exact pure-Fraction / pure-integer verification suite for PR #74:
Phase-Locked Gauss-Tent (B_2) Peeling, Convergent delta^2 * sum(r^{-2})
Modular-Interval Bounds, Higher-Order Beta(3,3) & Cubic B-Spline (B_4)
Sub-Period Hierarchy with Peak-Density Dichotomy, and Zero-Scale-Gap
Interleaved LRC Certifications.

ZERO float usage in any mathematical calculation or certification predicate
(floats are used solely for human-readable diagnostic display formatting).
Run with:
    python3 -W error research/dec17-phase-locked-gauss-tent-peeling-lrc/check_phase_locked_gauss_tent_peeling_lrc.py
"""

from fractions import Fraction
import math
import time
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Core exact rational LRC primitives
# ---------------------------------------------------------------------------

def dist_to_int(x: Fraction) -> Fraction:
    """Exact distance ||x|| = min_{m in Z} |x - m| in [0, 1/2]."""
    frac = x - (x.numerator // x.denominator)
    if frac <= Fraction(1, 2):
        return frac
    return Fraction(1) - frac


def min_gap_exact(V: Sequence[int], t: Fraction) -> Fraction:
    """Exact minimum torus distance min_{v in V} ||v * t||."""
    return min(dist_to_int(t * v) for v in V)


def verify_lonely_witness(V: Sequence[int], t: Fraction, delta: Fraction) -> bool:
    """Independent exact rational check that ||v * t|| >= delta for all v in V."""
    return all(dist_to_int(t * v) >= delta for v in V)


# ---------------------------------------------------------------------------
# Exact periodic potential Phi_2 and Gauss-Tent (B_2) formulas
# ---------------------------------------------------------------------------

def phi2_exact(s: Fraction, delta: Fraction) -> Fraction:
    """
    Exact 1-periodic even second antiderivative Phi_2(s) satisfying
    Phi_2''(s) = 1_{||s|| < delta} - 2*delta, Phi_2(0) = Phi_2'(0) = 0.
    Valid for all rational s and 0 < delta < 1/2.
    """
    x = s - (s.numerator // s.denominator)  # fractional part in [0, 1)
    if x <= delta:
        return (Fraction(1) - 2 * delta) * x * x / 2
    if x <= Fraction(1) - delta:
        return delta * x * (Fraction(1) - x) - delta * delta / 2
    y = Fraction(1) - x
    return (Fraction(1) - 2 * delta) * y * y / 2


def tent_ibp_expectation(u: Fraction, delta: Fraction) -> Fraction:
    """
    Theorem 1 exact integration-by-parts formula:
        E_{w_tent}[B_r(delta)] = 2*delta + (4 / u^2) * (Phi_2(u) - 2*Phi_2(u/2)).
    """
    assert u > 0 and Fraction(0) < delta < Fraction(1, 2)
    return 2 * delta + Fraction(4) * (phi2_exact(u, delta) - 2 * phi2_exact(u / 2, delta)) / (u * u)


def tent_global_upper_bound(u: Fraction, delta: Fraction) -> Fraction:
    """
    Theorem 1 global all-u upper bound:
        E_{w_tent}[B_r(delta)] <= 2*delta + 2*delta^2*(1 - 2*delta) / ((1 + 2*delta) * u^2).
    """
    assert u > 0 and Fraction(0) < delta < Fraction(1, 2)
    return 2 * delta + (2 * delta * delta * (Fraction(1) - 2 * delta)) / ((Fraction(1) + 2 * delta) * u * u)


def flat_phase_locked_upper_bound(u: Fraction, delta: Fraction) -> Fraction:
    """
    PR #72 flat uniform phase-locked upper bound:
        E_{unif}[B_r(delta)] <= 2*delta + delta*(1 - 2*delta) / u.
    """
    assert u > 0 and Fraction(0) < delta < Fraction(1, 2)
    return 2 * delta + delta * (Fraction(1) - 2 * delta) / u


# ---------------------------------------------------------------------------
# Exact polynomial / piecewise-polynomial kernel CDFs on [0, 1]
# ---------------------------------------------------------------------------

def cdf_flat(x: Fraction) -> Fraction:
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    return x


def cdf_tent(x: Fraction) -> Fraction:
    """Exact CDF of symmetric tent B_2 on [0, 1]."""
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    if x <= Fraction(1, 2):
        return 2 * x * x
    y = Fraction(1) - x
    return Fraction(1) - 2 * y * y


def cdf_beta33(x: Fraction) -> Fraction:
    """Exact CDF of Beta(3, 3): w(x) = 30 x^2 (1-x)^2, F(x) = 10x^3 - 15x^4 + 6x^5."""
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    x2 = x * x
    x3 = x2 * x
    return x3 * (10 - 15 * x + 6 * x2)


def cdf_bspline4(x: Fraction) -> Fraction:
    """
    Exact CDF of Cubic B-Spline B_4 on [0, 1] (C^2 everywhere, peak w(1/2) = 8/3).
    """
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    if x > Fraction(1, 2):
        return Fraction(1) - cdf_bspline4(Fraction(1) - x)
    if x <= Fraction(1, 4):
        return Fraction(32, 3) * (x ** 4)
    s = 4 * x - 1
    s2 = s * s
    s3 = s2 * s
    s4 = s2 * s2
    return Fraction(1, 24) + s / 6 + s2 / 4 + s3 / 6 - s4 / 8


def exact_kernel_bad_mass(
    u: Fraction,
    delta: Fraction,
    cdf: Callable[[Fraction], Fraction],
) -> Fraction:
    """
    Exact pure-Fraction integral int_0^1 w(x) 1_{||u*x|| < delta} dx
    by summing F(min(1, (m+delta)/u)) - F(max(0, (m-delta)/u)) over all integers
    m >= 0 intersecting [0, u].
    """
    assert u > 0 and Fraction(0) < delta < Fraction(1, 2)
    # Maximum integer m with (m - delta)/u < 1  <=>  m < u + delta
    ub = u + delta
    m_max = ub.numerator // ub.denominator
    if ub.numerator % ub.denominator == 0:
        m_max -= 1
    total = Fraction(0)
    for m in range(0, m_max + 1):
        lo = (Fraction(m) - delta) / u
        hi = (Fraction(m) + delta) / u
        if lo < 0:
            lo = Fraction(0)
        if hi > 1:
            hi = Fraction(1)
        if hi > lo:
            total += cdf(hi) - cdf(lo)
    return total


# ---------------------------------------------------------------------------
# Phase-locked safe clearance radius and exact witness finder
# ---------------------------------------------------------------------------

def safe_right_clearance(S_q: Sequence[int], a: int, q: int, delta: Fraction) -> Fraction:
    """
    Exact largest eps >= 0 such that for every v in S_q (non-multiples of q),
    t in (a/q, a/q + eps) satisfies ||v * t|| >= delta.
    At t = a/q + s (s > 0), v*t = (v*a)/q + v*s.
    Let r_v = (v*a) mod q in {1, ..., q-1}.
    The fractional part starts at r_v / q and moves UP at speed v.
    Safe on (0, eps) iff:
      - r_v / q >= delta (else starts inside [0, delta), cannot be safe on right)
      - r_v / q + v*s <= 1 - delta  =>  s <= (1 - delta - r_v / q) / v.
    """
    eps = None
    for v in S_q:
        rv = (v * a) % q
        if rv == 0:
            raise ValueError(f"v={v} is divisible by q={q}; expected S_q")
        pos = Fraction(rv, q)
        if pos < delta:
            return Fraction(0)
        slack = Fraction(1) - delta - pos
        if slack <= 0:
            return Fraction(0)
        cand = slack / v
        if eps is None or cand < eps:
            eps = cand
    return Fraction(0) if eps is None else eps


def safe_left_clearance(S_q: Sequence[int], a: int, q: int, delta: Fraction) -> Fraction:
    """
    Exact largest eps >= 0 such that for every v in S_q,
    t in (a/q - eps, a/q) satisfies ||v * t|| >= delta.
    By symmetry t -> 1 - t, this equals safe_right_clearance(S_q, q - a, q, delta).
    """
    return safe_right_clearance(S_q, q - a, q, delta)


def find_lonely_witness_in_interval(
    V: Sequence[int],
    R_q: Sequence[int],
    t0: Fraction,
    eps: Fraction,
    delta: Fraction,
    direction: int = 1,
) -> Optional[Fraction]:
    """
    Exact deterministic constructive witness finder inside the safe open interval
    I = (t0, t0 + eps) (direction=+1) or (t0 - eps, t0) (direction=-1).
    Computes the exact union of bad open intervals of R_q inside (0, eps) and
    returns the midpoint of the widest surviving lonely gap.
    """
    assert direction in (1, -1)
    bad_intervals: List[Tuple[Fraction, Fraction]] = []
    for r in R_q:
        # Since r*t0 in Z, ||r*(t0 +/- s)|| < delta iff ||r*s|| < delta.
        u = eps * r
        ub = u + delta
        m_max = ub.numerator // ub.denominator
        if ub.numerator % ub.denominator == 0:
            m_max -= 1
        for m in range(0, m_max + 1):
            lo = (Fraction(m) - delta) / r
            hi = (Fraction(m) + delta) / r
            if lo < 0:
                lo = Fraction(0)
            if hi > eps:
                hi = eps
            if hi > lo:
                bad_intervals.append((lo, hi))

    bad_intervals.sort()
    merged: List[Tuple[Fraction, Fraction]] = []
    for lo, hi in bad_intervals:
        if not merged or lo > merged[-1][1]:
            merged.append((lo, hi))
        elif hi > merged[-1][1]:
            merged[-1] = (merged[-1][0], hi)

    # Extract complement gaps inside [0, eps]
    best_gap: Optional[Tuple[Fraction, Fraction]] = None
    best_width = Fraction(-1)
    cur = Fraction(0)
    for lo, hi in merged:
        if lo > cur:
            w = lo - cur
            if w > best_width:
                best_width = w
                best_gap = (cur, lo)
        if hi > cur:
            cur = hi
    if eps > cur:
        w = eps - cur
        if w > best_width:
            best_width = w
            best_gap = (cur, eps)

    if best_gap is None:
        return None
    s_mid = (best_gap[0] + best_gap[1]) / 2
    t_star = t0 + direction * s_mid
    assert verify_lonely_witness(V, t_star, delta), "Constructed witness failed independent check!"
    return t_star


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 exact Gauss-Tent identity, zero-slack sup, sub-period law
# ---------------------------------------------------------------------------

def run_check_1() -> None:
    print("=" * 78)
    print("CHECK 1: Theorem 1 — Exact Gauss-Tent (B_2) Identity, Zero-Slack Sup & Sub-Period")
    print("=" * 78)

    deltas = [
        Fraction(1, 3),
        Fraction(1, 4),
        Fraction(1, 7),
        Fraction(1, 11),
        Fraction(1, 21),
        Fraction(1, 101),
        Fraction(2, 5),  # > 1/3 edge case inside (0, 1/2)!
    ]

    exact_matches = 0
    zero_slack_hits = 0
    subperiod_matches = 0

    for delta in deltas:
        # 1A. Verify exact zero-slack attainment at u_* = 2m +/- 2*delta/(1+2*delta)
        u0 = (2 * delta) / (Fraction(1) + 2 * delta)
        u_candidates = [
            u0,
            Fraction(2) - u0,
            Fraction(2) + u0,
            Fraction(4) - u0,
            Fraction(4) + u0,
        ]
        for u in u_candidates:
            val_ibp = tent_ibp_expectation(u, delta)
            val_cdf = exact_kernel_bad_mass(u, delta, cdf_tent)
            val_ub = tent_global_upper_bound(u, delta)
            assert val_ibp == val_cdf, f"IBP != CDF at delta={delta}, u={u}"
            assert val_ibp == val_ub, f"Expected exact zero-slack hit at delta={delta}, u={u}"
            zero_slack_hits += 1
            exact_matches += 1

        # 1B. Verify IBP == CDF and IBP <= global upper bound across dense rational grid
        # including all critical points: delta/2, delta, 2*delta, 1-delta, 1, 2, 3, ...
        grid: List[Fraction] = [
            delta / 2,
            delta,
            (3 * delta) / 2,
            2 * delta,
            Fraction(1) - delta,
            Fraction(1) - delta / 2,
            Fraction(1),
            Fraction(1) + delta,
            Fraction(2) - delta,
            Fraction(2),
            Fraction(2) + delta,
            Fraction(3),
            Fraction(7, 2),
        ]
        for num in range(1, 61):
            grid.append(Fraction(num, 10))
        for u in grid:
            if u <= 0:
                continue
            val_ibp = tent_ibp_expectation(u, delta)
            val_cdf = exact_kernel_bad_mass(u, delta, cdf_tent)
            val_ub = tent_global_upper_bound(u, delta)
            assert val_ibp == val_cdf, f"IBP != CDF at delta={delta}, u={u}"
            assert val_ibp <= val_ub, f"Upper bound violated at delta={delta}, u={u}"
            exact_matches += 1

            # 1C. Sub-period exact formulas on (0, 1 - delta]
            if u <= delta:
                assert val_ibp == Fraction(1)
                subperiod_matches += 1
            elif u <= 2 * delta and 2 * delta <= Fraction(1) - delta:
                expected = Fraction(1) - 2 * (Fraction(1) - delta / u) ** 2
                assert val_ibp == expected
                subperiod_matches += 1
            elif 2 * delta <= u <= Fraction(1) - delta:
                expected = 2 * delta * delta / (u * u)
                assert val_ibp == expected
                subperiod_matches += 1

        # 1D. Verify exact u = 2 identity E_{w_tent}[B_r] = 2*delta
        assert tent_ibp_expectation(Fraction(2), delta) == 2 * delta

    print(f"  [PASS] Exact IBP == direct CDF identities verified : {exact_matches}")
    print(f"  [PASS] Exact zero-slack supremum hits verified     : {zero_slack_hits}")
    print(f"  [PASS] Exact sub-period closed-form hits verified  : {subperiod_matches}")
    print("  [PASS] Exact E_{w_tent}[B_r]|_{u=2} == 2*delta verified for all 7 deltas (incl. delta=2/5 > 1/3)")


# ---------------------------------------------------------------------------
# Check 2: Convergent delta^2 * sum(r^{-2}) Peeling on Zero-Scale-Gap Benchmarks
# ---------------------------------------------------------------------------

def build_interleaved_benchmarks() -> List[Dict]:
    """
    Construct explicit zero-scale-gap / negative-scale-gap interleaved benchmarks
    for n = 100 (delta = 1/101), across q in {2, 3, 5}, plus a prime-(n+1)
    missing-block benchmark, where PR #72's flat bound fails (> 1.5) while
    PR #74's Gauss-Tent bound certifies strictly < 1.
    """
    benches: List[Dict] = []

    # Benchmark 2A: q = 2, n = 100, NEGATIVE scale gap (all even speeds < max(odd)!)
    # 65 odd speeds {1, 3, ..., 129} (M_odd = 129) + 35 even speeds {30, 32, ..., 98} (m = 15..49)
    V_2a_odd = [2 * k + 1 for k in range(65)]
    V_2a_even = [2 * m for m in range(15, 50)]
    benches.append({
        "name": "Interleaved-n100-q2-NegGap",
        "V": sorted(V_2a_odd + V_2a_even),
        "q": 2,
        "a": 1,
        "dir": 1,
    })

    # Benchmark 2B: q = 2, n = 100, HIGH-HEIGHT zero-scale-gap interleaved
    # 65 odd speeds up to M_odd = 9999 (sparse + dense near top) + 35 even multiples
    # starting at 2*m1 = 15000? Even better: interleaved BELOW 9999!
    # Wait: delta * M_odd = 9999/101 ~ 99.0. For Tent error < 0.30, need sum m^{-2} < 0.30 / (2*99^2) ~ 1.5e-5
    # => m1 ~ 40000 (still high-height, while flat bound uses 99 * sum m^{-1} ~ 99 * 35/40000... wait that's small!)
    # To make flat FAIL (> 1.5) while Tent PASSES (< 1.0) at high height:
    # We need u_r = r*eps in [1, 10] where flat error ~ delta/u and Tent error ~ 2*delta^2/u^2!
    # Wait: at q = 2, u_r = r*eps = m * (1-2*delta)/M_odd.
    # If M_odd = 10001 and m = 1500..1534 (35 even speeds in [3000, 3068] << 10001!):
    # Wait: then u_r = 1500/10001 ~ 0.15 (sub-period!).
    # Wait: at u_r ~ 0.15, flat error = delta/u ~ 0.066 * 35 = 2.31 > 1,
    # while Tent exact = 2*delta^2/u^2 ~ 0.0087 * 35 = 0.304, AND Tent global UB = 2*delta + 0.0087 = 0.0285 * 35 = 0.99!
    # Check m = 1800..1834 (35 even speeds in [3600, 3668] << 10001 = M_odd!):
    # Let's include BOTH high-height negative-scale-gap q = 2 (M_odd = 10001, even in [3600, 3668])
    # AND high-height interleaved q = 3 and q = 5!
    V_2b_odd = [2 * k + 1 for k in range(64)] + [10001]
    V_2b_even = [2 * m for m in range(1800, 1835)]
    benches.append({
        "name": "HighHeight-n100-q2-Interleaved",
        "V": sorted(V_2b_odd + V_2b_even),
        "q": 2,
        "a": 1,
        "dir": 1,
    })

    # Benchmark 2C: q = 3, n = 100, high-height zero-scale-gap interleaved
    # At q = 3, a = 1, right clearance eps = min_{v in S_3} (1 - delta - (v mod 3)/3)/v.
    # Max S_3 element with v == 2 (mod 3) has slack 1/3 - delta ~ 0.3234.
    # Take S_3 = 68 non-multiples of 3 up to M = 10001 (10001 == 2 mod 3),
    # so eps = (1/3 - 1/101)/10001 ~ 3.234e-5.
    # For r = 3*m, u_r = 3*m*eps ~ 0.970 * m / 10001.
    # Take 32 multiples of 3 with m = 2100..2131 (r in [6300, 6393] < 10001!):
    # Then u_r ~ 0.204, flat bound ~ 32*(0.0198 + 0.048) ~ 2.17 > 1,
    # Tent global UB ~ 32*(0.0198 + 0.0046) ~ 0.78 < 1!
    V_3_S = [v for v in range(1, 200) if v % 3 != 0][:67] + [10001]
    V_3_R = [3 * m for m in range(2100, 2132)]
    benches.append({
        "name": "HighHeight-n100-q3-Interleaved",
        "V": sorted(V_3_S + V_3_R),
        "q": 3,
        "a": 1,
        "dir": 1,
    })

    # Benchmark 2D: q = 5, n = 100, high-height zero-scale-gap interleaved
    # At q = 5, a = 1, worst residue v == 4 (mod 5) has slack 1/5 - delta ~ 0.1901.
    # Take 68 non-multiples of 5 up to 9999 (9999 == 4 mod 5),
    # so eps = (1/5 - 1/101)/9999 ~ 1.901e-5.
    # For r = 5*m, u_r = 5*m*eps ~ 0.9506 * m / 9999.
    # Take 32 multiples of 5 with m = 1800..1831 (r in [9000, 9155] < 9999!):
    # u_r ~ 0.171..0.174 => flat ~ 32*(0.0198 + 0.056) ~ 2.42 > 1,
    # Tent global UB ~ 32*(0.0198 + 0.0065) ~ 0.84 < 1!
    V_5_S = [v for v in range(1, 200) if v % 5 != 0][:67] + [9999]
    V_5_R = [5 * m for m in range(1800, 1832)]
    benches.append({
        "name": "HighHeight-n100-q5-Interleaved",
        "V": sorted(V_5_S + V_5_R),
        "q": 5,
        "a": 1,
        "dir": 1,
    })

    # Benchmark 2E: q = 2, n = 100, MULTI-PERIOD interleaved (u_r > 1, testing global bound!)
    # Take 60 odd speeds up to M_odd = 2001, and 40 even speeds with m = 1400..1439 (r in [2800, 2878]):
    # Wait: at u_r ~ 0.69, still < 1. For u_r in [1.1, 2.5], take M_odd = 2001 and m = 2200..2239?
    # Wait: if u_r > 1, flat error per runner is delta/u < delta, so 40*delta ~ 0.40, flat = 40*2*delta + 0.40 = 1.19 > 1!
    # Let's test 44 even speeds (2*delta*44 = 88/101 = 0.8713!) with m = 1000..1043 (r in [2000, 2086]) and M_odd = 1001:
    # u_r = m * 0.9802 / 1001 ~ 0.98 .. 1.02 (straddling u = 1!),
    # Flat = 0.8713 + 44 * 0.0097 / 1.0 ~ 1.30 > 1,
    # Tent global UB = 0.8713 + 44 * 0.00019 ~ 0.880 < 1!
    # Even better: m = 1050..1093 (u_r in [1.03, 1.07] > 1, strictly multi-period!):
    V_2e_odd = [2 * k + 1 for k in range(55)] + [1001]
    V_2e_even = [2 * m for m in range(1050, 1094)]
    benches.append({
        "name": "MultiPeriod-n100-q2-uAbove1",
        "V": sorted(V_2e_odd + V_2e_even),
        "q": 2,
        "a": 1,
        "dir": 1,
    })

    # Benchmark 2F: Prime-(n+1) missing-block peeling, n = 100 (p = n+1 = 101 is prime!)
    # At q = 101, a = 1, any non-multiple v with v == 100 (mod 101) has slack 0!
    # Wait: if v == 100 (mod 101) is MISSING (missing residue class 100 mod 101, i.e., PR #72 Thm 2!),
    # then every v in S_101 has (v mod 101) in {1..99}, so right slack is >= 1/101 / v!
    # Take 70 non-multiples avoiding 100 mod 101 with max M = 5000 (5000 mod 101 = 51; include 4948 == 100? NO, 4947 == 99 mod 101!),
    # so eps = (1/101) / 4947.
    # Take 30 multiples of 101 with m = 1000..1029 (r = 101*m in [101000, 103929]):
    # u_r = 101*m * (1/101)/4947 = m / 4947 ~ 0.202..0.208!
    # Flat bound: 30*(2/101 + (1/101)*0.98 / 0.205) ~ 0.594 + 1.42 = 2.01 > 1!
    # Tent global UB: 30*(2/101 + 2*(1/101)^2 / 0.205^2) ~ 0.594 + 0.136 = 0.730 < 1!
    V_p_S = [v for v in range(1, 200) if v % 101 not in (0, 100)][:69] + [4947]
    assert 4947 % 101 == 99
    V_p_R = [101 * m for m in range(1000, 1030)]
    benches.append({
        "name": "Prime101-MissingBlock-n100",
        "V": sorted(V_p_S + V_p_R),
        "q": 101,
        "a": 1,
        "dir": 1,
    })

    for b in benches:
        assert len(b["V"]) == 100 and len(set(b["V"])) == 100
    return benches


def run_check_2(benches: List[Dict]) -> List[Dict]:
    print("=" * 78)
    print("CHECK 2: Theorem 2 — Convergent delta^2 * sum(r^{-2}) Peeling vs PR #72 Flat")
    print("=" * 78)

    results = []
    for b in benches:
        V = b["V"]
        n = len(V)
        delta = Fraction(1, n + 1)
        q, a, direction = b["q"], b["a"], b["dir"]
        S_q = [v for v in V if v % q != 0]
        R_q = [v for v in V if v % q == 0]
        eps = safe_right_clearance(S_q, a, q, delta) if direction == 1 else safe_left_clearance(S_q, a, q, delta)
        assert eps > 0

        flat_ub = sum(flat_phase_locked_upper_bound(eps * r, delta) for r in R_q)
        tent_ub = sum(tent_global_upper_bound(eps * r, delta) for r in R_q)
        tent_exact = sum(tent_ibp_expectation(eps * r, delta) for r in R_q)

        # Verify PR #72 flat bound FAILS (> 1) while PR #74 Gauss-Tent global UB PASSES (< 1)
        assert flat_ub > Fraction(1), f"{b['name']}: expected flat_ub > 1, got {float(flat_ub)}"
        assert tent_ub < Fraction(1), f"{b['name']}: expected tent_ub < 1, got {float(tent_ub)}"
        assert tent_exact <= tent_ub

        # Verify Parity-Split closed form when q == 2
        if q == 2:
            M_odd = max(S_q)
            assert eps == (Fraction(1) - 2 * delta) / (2 * M_odd)
            parity_formula = (
                2 * delta * len(R_q)
                + (2 * delta * delta * M_odd * M_odd / (Fraction(1) - 4 * delta * delta))
                * sum(Fraction(1, (r // 2) ** 2) for r in R_q)
            )
            assert parity_formula == tent_ub, "Parity-Split closed form mismatch!"

        u_min = eps * min(R_q)
        u_max = eps * max(R_q)
        print(
            f"  [PASS] {b['name']:30s} | q={q:3d} |R|={len(R_q):2d} "
            f"u=[{float(u_min):.3f},{float(u_max):.3f}] | "
            f"Flat={float(flat_ub):.4f} (>1) -> TentUB={float(tent_ub):.4f} (<1) "
            f"[Exact={float(tent_exact):.4f}]"
        )
        results.append({**b, "eps": eps, "S_q": S_q, "R_q": R_q, "delta": delta})

    return results


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 — Higher-Order Beta(3,3) & Cubic B_4 Hierarchy +
#          Peak-Density Dichotomy (w(1/2) <= 2) + Low-u Separation Benchmark
# ---------------------------------------------------------------------------

def run_check_3() -> Dict:
    print("=" * 78)
    print("CHECK 3: Theorem 3 — Beta(3,3) & B_4 Sub-Period Hierarchy & Peak Dichotomy")
    print("=" * 78)

    delta = Fraction(1, 101)

    # 3A. Exact sub-period comparison at u = 1 (delta = 1/101)
    u1 = Fraction(1)
    m_flat_u1 = exact_kernel_bad_mass(u1, delta, cdf_flat)
    m_tent_u1 = exact_kernel_bad_mass(u1, delta, cdf_tent)
    m_beta_u1 = exact_kernel_bad_mass(u1, delta, cdf_beta33)
    m_b4_u1 = exact_kernel_bad_mass(u1, delta, cdf_bspline4)

    # Exact closed forms at u = 1 (note at u = 1, bad set is [0, delta) U (1-delta, 1],
    # so by symmetry mass = 2 * F(delta)!)
    assert m_flat_u1 == 2 * delta
    assert m_tent_u1 == 4 * delta * delta
    assert m_beta_u1 == 2 * cdf_beta33(delta)
    assert m_b4_u1 == Fraction(64, 3) * (delta ** 4)
    assert m_b4_u1 < m_beta_u1 < m_tent_u1 < m_flat_u1

    ratio_tent_beta = m_tent_u1 / m_beta_u1
    ratio_tent_b4 = m_tent_u1 / m_b4_u1
    assert ratio_tent_beta > Fraction(20, 1)    # ~20.5x smaller than Tent!
    assert ratio_tent_b4 > Fraction(1900, 1)    # ~1910x smaller than Tent!

    print(
        f"  [PASS] u=1, delta=1/101: Flat={float(m_flat_u1):.3e} | "
        f"Tent={float(m_tent_u1):.3e} | Beta(3,3)={float(m_beta_u1):.3e} "
        f"({float(ratio_tent_beta):.1f}x < Tent) | B_4={float(m_b4_u1):.3e} "
        f"({float(ratio_tent_b4):.0f}x < Tent)"
    )

    # 3B. Verify exact sub-period formulas on 4*delta <= u <= 1 - delta
    for u in [4 * delta, Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1) - delta]:
        assert exact_kernel_bad_mass(u, delta, cdf_tent) == 2 * (delta / u) ** 2
        assert exact_kernel_bad_mass(u, delta, cdf_beta33) == cdf_beta33(delta / u)
        assert exact_kernel_bad_mass(u, delta, cdf_bspline4) == Fraction(32, 3) * (delta / u) ** 4
    print("  [PASS] Exact sub-period formulas (Tent: 2(d/u)^2, Beta(3,3): F(d/u), B_4: (32/3)(d/u)^4) verified")

    # 3C. Peak-Density Dichotomy at u = 2 (exact algebraic identities!)
    u2 = Fraction(2)
    for d in [Fraction(1, 5), Fraction(1, 11), Fraction(1, 101)]:
        mt2 = exact_kernel_bad_mass(u2, d, cdf_tent)
        mb2 = exact_kernel_bad_mass(u2, d, cdf_beta33)
        m42 = exact_kernel_bad_mass(u2, d, cdf_bspline4)

        exact_mt2 = 2 * d
        exact_mb2 = Fraction(15, 8) * d + Fraction(5, 4) * (d ** 3) - Fraction(15, 8) * (d ** 4) + Fraction(3, 4) * (d ** 5)
        exact_m42 = Fraction(8, 3) * d - Fraction(16, 3) * (d ** 3) + Fraction(16, 3) * (d ** 4)

        assert mt2 == exact_mt2
        assert mb2 == exact_mb2
        assert m42 == exact_m42
        # Dichotomy: w_Beta(1/2) = 15/8 < 2 = w_Tent(1/2) < 8/3 = w_B4(1/2)
        assert mb2 < 2 * d == mt2 < m42

    print(
        f"  [PASS] u=2 Peak-Density Dichotomy (delta=1/101, 2*delta={float(2*delta):.6f}): "
        f"Beta(3,3)={float(exact_kernel_bad_mass(u2, delta, cdf_beta33)):.6f} (< 2d) | "
        f"Tent={float(exact_kernel_bad_mass(u2, delta, cdf_tent)):.6f} (== 2d) | "
        f"B_4={float(exact_kernel_bad_mass(u2, delta, cdf_bspline4)):.6f} (> 2d by +2d/3)"
    )

    # 3D. Concrete Low-u Separation Benchmark where Flat AND Tent BOTH FAIL (> 1),
    #     yet Beta(3,3) AND B_4 BOTH CERTIFY (< 1)!
    # n = 100 (delta = 1/101), q = 2, M_odd = 1201, 30 even multiples m = 68..97 (r in [136, 194])
    V_low_odd = [2 * k + 1 for k in range(69)] + [1201]
    V_low_even = [2 * m for m in range(68, 98)]
    V_low = sorted(V_low_odd + V_low_even)
    assert len(V_low) == 100 and len(set(V_low)) == 100
    eps_low = safe_right_clearance(V_low_odd, 1, 2, delta)

    e_flat = sum(exact_kernel_bad_mass(eps_low * r, delta, cdf_flat) for r in V_low_even)
    e_tent = sum(exact_kernel_bad_mass(eps_low * r, delta, cdf_tent) for r in V_low_even)
    e_beta = sum(exact_kernel_bad_mass(eps_low * r, delta, cdf_beta33) for r in V_low_even)
    e_b4 = sum(exact_kernel_bad_mass(eps_low * r, delta, cdf_bspline4) for r in V_low_even)

    assert e_flat > Fraction(4, 1)
    assert e_tent > Fraction(1, 1)
    assert e_beta < Fraction(1, 1)
    assert e_b4 < Fraction(1, 4)

    print(
        f"  [PASS] Low-u Hierarchy Separation (n=100, q=2, u in [{float(eps_low*min(V_low_even)):.3f},"
        f"{float(eps_low*max(V_low_even)):.3f}]): "
        f"Flat={float(e_flat):.4f} (>1) | Tent={float(e_tent):.4f} (>1) | "
        f"Beta(3,3)={float(e_beta):.4f} (<1) | B_4={float(e_b4):.4f} (<1)"
    )

    # 3E. Mixed-Regime Benchmark where B_4 fails due to u=2 peak overshoot while Beta(3,3) certifies!
    # Take n = 100, q = 2, M_odd = 1001 (eps = 99/(202*1001)).
    # 38 multiples right at u ~ 2 (m = 2020..2057, u in [1.978, 2.014]) +
    # 7 slow multiples at u ~ 0.068 (m = 68..74, u in [0.066, 0.072]):
    # At u ~ 2, B_4 pays ~ 38*(8/3)*delta = 1.003 > 1 alone!
    # Tent pays 38*2*delta = 0.752 + 7*0.042 = 1.046 > 1!
    # Beta(3,3) pays 38*(15/8)*delta = 0.705 + 7*0.025 = 0.880 < 1!
    V_mix_odd = [2 * k + 1 for k in range(54)] + [1001]
    V_mix_even = [2 * m for m in range(68, 75)] + [2 * m for m in range(2020, 2058)]
    V_mix = sorted(V_mix_odd + V_mix_even)
    assert len(V_mix) == 100 and len(set(V_mix)) == 100
    eps_mix = safe_right_clearance(V_mix_odd, 1, 2, delta)

    em_tent = sum(exact_kernel_bad_mass(eps_mix * r, delta, cdf_tent) for r in V_mix_even)
    em_beta = sum(exact_kernel_bad_mass(eps_mix * r, delta, cdf_beta33) for r in V_mix_even)
    em_b4 = sum(exact_kernel_bad_mass(eps_mix * r, delta, cdf_bspline4) for r in V_mix_even)

    assert em_tent > Fraction(1, 1)
    assert em_b4 > Fraction(1, 1)
    assert em_beta < Fraction(1, 1)

    print(
        f"  [PASS] Mixed-Regime Benchmark (38 runners near u=2 + 7 near u=0.07): "
        f"Tent={float(em_tent):.4f} (>1) | B_4={float(em_b4):.4f} (>1, u=2 overshoot!) | "
        f"Beta(3,3)={float(em_beta):.4f} (<1, UNIQUE winner!)"
    )

    return {
        "low_u": {"name": "LowU-n100-q2-BetaB4", "V": V_low, "S_q": V_low_odd, "R_q": V_low_even, "q": 2, "a": 1, "dir": 1, "eps": eps_low, "delta": delta},
        "mixed": {"name": "MixedRegime-n100-q2-BetaOnly", "V": V_mix, "S_q": V_mix_odd, "R_q": V_mix_even, "q": 2, "a": 1, "dir": 1, "eps": eps_mix, "delta": delta},
    }


# ---------------------------------------------------------------------------
# Check 4: Theorem 4 — Exact Telescoping Convergent Distinct-Multiple Tail Bound
# ---------------------------------------------------------------------------

def run_check_4() -> None:
    print("=" * 78)
    print("CHECK 4: Theorem 4 — Exact Telescoping Convergent Distinct-Multiple Tail Bound")
    print("=" * 78)

    # 4A. Verify exact telescoping inequality:
    #     sum_{j=m1}^{m1+s-1} 1/j^2 < 1/(m1 - 1/2) - 1/(m1 + s - 1/2) < 1/(m1 - 1/2)
    tested_pairs = 0
    for m1 in [1, 2, 5, 10, 25, 100]:
        for s in [1, 5, 20, 50, 200]:
            exact_sum = sum(Fraction(1, j * j) for j in range(m1, m1 + s))
            tele_finite = Fraction(1, Fraction(m1) - Fraction(1, 2)) - Fraction(1, Fraction(m1 + s) - Fraction(1, 2))
            tele_inf = Fraction(1, Fraction(m1) - Fraction(1, 2))
            assert exact_sum < tele_finite < tele_inf
            tested_pairs += 1

    # 4B. Verify s-independent certification on a massive-n family:
    #     For ANY n (e.g. n = 200, 500, 1000) and ANY s = floor(0.45*n) even multiples
    #     with m >= m1 (arbitrarily spaced!), if M_odd = 2*n + 1, then:
    #     2*delta*s + (2*delta^2*M_odd^2 / (1 - 4*delta^2)) / (m1 - 1/2) < 1
    #     holds with FIXED O(1) threshold m1 = 85 INDEPENDENT of n and s!
    #     (Wait: check! delta*M_odd = (2n+1)/(n+1) < 2, so 2*delta^2*M_odd^2 / (1-4*delta^2) < 8 / (1 - 4/201^2) ~ 8.001,
    #      and 1 - 2*delta*s >= 0.10, so m1 = 81 suffices FOR ALL n >= 200 and ALL s <= 0.45*n!)
    m1_uniform = 82
    for n in [200, 500, 1000]:
        delta = Fraction(1, n + 1)
        s = (45 * n) // 100
        M_odd = 2 * n + 1
        tail_cap = Fraction(1, Fraction(m1_uniform) - Fraction(1, 2))
        tent_s_indep_ub = (
            2 * delta * s
            + (2 * delta * delta * M_odd * M_odd / (Fraction(1) - 4 * delta * delta)) * tail_cap
        )
        # Meanwhile PR #72 flat bound on {m1_uniform, ..., m1_uniform + s - 1} diverges as ~ 2 * ln(1 + s/m1) > 1!
        flat_exact_ub = (
            2 * delta * s
            + delta * M_odd * sum(Fraction(1, j) for j in range(m1_uniform, m1_uniform + s))
        )
        assert tent_s_indep_ub < Fraction(1, 1)
        assert flat_exact_ub > Fraction(2, 1)
        print(
            f"  [PASS] n={n:4d}, s={s:3d} (45%), M_odd={M_odd:4d}, m1={m1_uniform} (FIXED!): "
            f"Flat={float(flat_exact_ub):.3f} (>2) -> Tent(s-indep tail)={float(tent_s_indep_ub):.4f} (<1)"
        )

    print(f"  [PASS] Exact telescoping tail bound verified across {tested_pairs} (m1, s) pairs")


# ---------------------------------------------------------------------------
# Check 5: Independent Constructive Pure-Fraction Rational Lonely Witnesses
# ---------------------------------------------------------------------------

def run_check_5(all_benches: List[Dict]) -> None:
    print("=" * 78)
    print("CHECK 5: Independent Constructive Pure-Fraction Lonely-Time Witnesses")
    print("=" * 78)

    for b in all_benches:
        V = b["V"]
        t0 = Fraction(b["a"], b["q"])
        eps = b["eps"]
        delta = b["delta"]
        t_star = find_lonely_witness_in_interval(V, b["R_q"], t0, eps, delta, direction=b["dir"])
        assert t_star is not None, f"Failed to find witness for {b['name']}"
        gap = min_gap_exact(V, t_star)
        assert gap >= delta
        assert t0 < t_star < t0 + eps if b["dir"] == 1 else t0 - eps < t_star < t0
        print(
            f"  [PASS] {b['name']:30s} | witness den={t_star.denominator:<12d} | "
            f"min||v*t*||={float(gap):.6f} >= {float(delta):.6f} (1/{len(V)+1})"
        )


# ---------------------------------------------------------------------------
# Check 6: Honest Boundaries
# ---------------------------------------------------------------------------

def run_check_6() -> None:
    print("=" * 78)
    print("CHECK 6: Honest Boundaries (Very Slow Multiples, B_4 Overshoot, Tight Wills)")
    print("=" * 78)

    delta = Fraction(1, 101)

    # 6A. Very slow multiples u <= delta: EVERY probability kernel on [0, 1] gives mass == 1!
    for u in [delta / 2, delta]:
        for name, cdf in [("Flat", cdf_flat), ("Tent", cdf_tent), ("Beta(3,3)", cdf_beta33), ("B_4", cdf_bspline4)]:
            assert exact_kernel_bad_mass(u, delta, cdf) == Fraction(1)
    # Even at u = 1.5*delta < 2*delta, all 4 kernels still exceed 0.77 (> 1/2!)
    u_slow = Fraction(3, 2) * delta
    m_t = exact_kernel_bad_mass(u_slow, delta, cdf_tent)
    m_b = exact_kernel_bad_mass(u_slow, delta, cdf_beta33)
    m_4 = exact_kernel_bad_mass(u_slow, delta, cdf_bspline4)
    assert m_t == Fraction(7, 9)  # 1 - 2*(1 - 2/3)^2 = 7/9
    assert m_b > Fraction(3, 4)
    assert m_4 > Fraction(4, 5)
    print(
        f"  [PASS] 6A Very-slow boundary: at u<=delta all 4 kernels == 1; at u=1.5*delta "
        f"Tent={float(m_t):.4f}, Beta(3,3)={float(m_b):.4f}, B_4={float(m_4):.4f} (all > 0.77)"
    )

    # 6B. Higher-order global excess is O(delta / u^k), NOT O(delta^2 / u^k):
    #     At u = 2, B_4 exceeds 2*delta by ~ (2/3)*delta;
    #     near u = 5.75 (23/4), Beta(3,3) exceeds 2*delta by > 0.7 * delta / u^3!
    u_b4_peak = Fraction(2)
    b4_excess = exact_kernel_bad_mass(u_b4_peak, delta, cdf_bspline4) - 2 * delta
    assert b4_excess > Fraction(66, 100) * delta  # ~ 2/3 * delta
    u_beta_peak = Fraction(23, 4)
    beta_excess = exact_kernel_bad_mass(u_beta_peak, delta, cdf_beta33) - 2 * delta
    scaled_beta = beta_excess * (u_beta_peak ** 3) / delta
    assert scaled_beta > Fraction(7, 10)  # ~ 0.768 * delta / u^3!
    print(
        f"  [PASS] 6B Smooth-kernel global excess: B_4(u=2) excess = +{float(b4_excess/delta):.4f}*delta; "
        f"Beta(3,3)(u=23/4) excess = +{float(scaled_beta):.4f}*delta/u^3 (not O(delta^2))"
    )

    # 6C. Tight Wills V = {1, ..., 20} (g = 0): at q = 2, a = 1, M_odd = 19,
    #     eps = (1 - 2/21)/38 = 19/(21*38) = 1/42, so r = 2 has u = 2/42 = 1/21 == delta!
    #     Thus E_w[B_2] == 1 identically for EVERY probability kernel w on [1/2, 1/2 + 1/42],
    #     confirming Tight Wills requires discrete Ramanujan-totient nu_{n+1}^* (PR #70).
    V_wills = list(range(1, 21))
    d_w = Fraction(1, 21)
    S_w = [v for v in V_wills if v % 2 == 1]
    R_w = [v for v in V_wills if v % 2 == 0]
    eps_w = safe_right_clearance(S_w, 1, 2, d_w)
    assert eps_w == Fraction(1, 42)
    assert eps_w * 2 == d_w  # u = delta exactly!
    for cdf in (cdf_flat, cdf_tent, cdf_beta33, cdf_bspline4):
        assert exact_kernel_bad_mass(eps_w * 2, d_w, cdf) == Fraction(1)
    # Yet discrete witness t = 1/21 (PR #70 nu_{21}^*) certifies Tight Wills immediately!
    assert verify_lonely_witness(V_wills, Fraction(1, 21), d_w)
    print(
        "  [PASS] 6C Tight Wills {1..20}: q=2 slow multiple r=2 has u = 2*eps = 1/21 = delta "
        "(E_w[B_2] == 1 for all kernels); discrete nu_{21}^* witness t=1/21 certified."
    )


def main() -> None:
    t_start = time.monotonic()
    run_check_1()
    benches = build_interleaved_benchmarks()
    checked_2 = run_check_2(benches)
    extra_3 = run_check_3()
    run_check_4()
    run_check_5(checked_2 + [extra_3["low_u"], extra_3["mixed"]])
    run_check_6()
    elapsed = time.monotonic() - t_start
    print("=" * 78)
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, zero floats in math) in {elapsed:.2f}s")
    print("=" * 78)


if __name__ == "__main__":
    main()
