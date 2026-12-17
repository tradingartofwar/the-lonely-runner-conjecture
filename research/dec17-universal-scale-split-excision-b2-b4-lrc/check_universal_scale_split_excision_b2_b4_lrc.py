#!/usr/bin/env python3
"""
Exact pure-Fraction / pure-integer verification suite for PR #75:
Universal Arbitrary-Interval Gauss-Tent (B_2) & Cubic B-Spline (B_4) Laws
(Zero Phase-Lock, Zero Slack), Scale-Split & Modular Slow-Multiple Excision,
and Structure-Free All-n Constant-Factor Gap Full LRC.

ZERO float usage in any mathematical calculation or certification predicate
(floats are used solely for human-readable diagnostic display formatting).
Run with:
    python3 -W error research/dec17-universal-scale-split-excision-b2-b4-lrc/check_universal_scale_split_excision_b2_b4_lrc.py
"""

from fractions import Fraction
import time
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Core exact rational LRC primitives
# ---------------------------------------------------------------------------

def dist_to_int(x: Fraction) -> Fraction:
    """Exact distance ||x|| = min_{m in Z} |x - m| in [0, 1/2]."""
    frac = x - (x.numerator // x.denominator)
    return frac if frac <= Fraction(1, 2) else Fraction(1) - frac


def min_gap_exact(V: Sequence[int], t: Fraction) -> Fraction:
    """Exact minimum torus distance min_{v in V} ||v * t||."""
    return min(dist_to_int(t * v) for v in V)


def verify_lonely_witness(V: Sequence[int], t: Fraction, delta: Fraction) -> bool:
    """Independent exact rational check that ||v * t|| >= delta for all v in V."""
    return all(dist_to_int(t * v) >= delta for v in V)


# ---------------------------------------------------------------------------
# Exact periodic potentials Phi_2 and Phi_4 & Universal Arbitrary-Interval Laws
# ---------------------------------------------------------------------------

def phi2_exact(s: Fraction, delta: Fraction) -> Fraction:
    """1-periodic even second antiderivative Phi_2(s), Phi_2'' = 1_{||s||<delta} - 2*delta."""
    x = s - (s.numerator // s.denominator)
    if x <= delta:
        return (Fraction(1) - 2 * delta) * x * x / 2
    if x <= Fraction(1) - delta:
        return delta * x * (Fraction(1) - x) - delta * delta / 2
    y = Fraction(1) - x
    return (Fraction(1) - 2 * delta) * y * y / 2


def phi4_exact(s: Fraction, delta: Fraction) -> Fraction:
    """
    1-periodic even fourth antiderivative Phi_4(s) of 1_{||s||<delta} - 2*delta,
    normalized by Phi_4(0) = 0 (so Phi_4 achieves its max 0 at s = 0 and its
    min -Omega_4(delta) at s = 1/2).
    """
    x = s - (s.numerator // s.denominator)
    if x > Fraction(1, 2):
        x = Fraction(1) - x
    c2 = delta * (Fraction(1) - delta) * (Fraction(1) - 2 * delta) / 6
    if x <= delta:
        return (Fraction(1) - 2 * delta) * (x ** 4) / 24 - c2 * (x ** 2) / 2
    K = delta * delta / 2 + c2
    p3_d = (Fraction(1) - 2 * delta) * (delta ** 3) / 6 - c2 * delta
    i1 = (Fraction(1) - 2 * delta) * (delta ** 4) / 24 - c2 * (delta ** 2) / 2
    A = p3_d - delta * (delta ** 2) / 2 + delta * (delta ** 3) / 3 + K * delta
    B = -K
    C = delta / 2
    D = -delta / 3

    def ad(z: Fraction) -> Fraction:
        return A * z + B * (z ** 2) / 2 + C * (z ** 3) / 3 + D * (z ** 4) / 4

    return i1 + ad(x) - ad(delta)


def omega4_exact(delta: Fraction) -> Fraction:
    """Exact oscillation Omega_4(delta) = Phi_4(0) - Phi_4(1/2) = delta*(1-2*delta)*(1+2*delta-4*delta^2)/192."""
    return delta * (Fraction(1) - 2 * delta) * (Fraction(1) + 2 * delta - 4 * delta * delta) / 192


def b2_unphased_ibp(phi: Fraction, u: Fraction, delta: Fraction) -> Fraction:
    """Theorem 1A exact 3-point potential identity for Gauss-Tent (B_2) on arbitrary [t1, t1+L]."""
    assert u > 0
    diff2 = phi2_exact(phi, delta) - 2 * phi2_exact(phi + u / 2, delta) + phi2_exact(phi + u, delta)
    return 2 * delta + Fraction(4) * diff2 / (u * u)


def b4_unphased_ibp(phi: Fraction, u: Fraction, delta: Fraction) -> Fraction:
    """Theorem 1B exact 5-point potential identity for Cubic B-Spline (B_4) on arbitrary [t1, t1+L]."""
    assert u > 0
    diff4 = (
        phi4_exact(phi, delta)
        - 4 * phi4_exact(phi + u / 4, delta)
        + 6 * phi4_exact(phi + u / 2, delta)
        - 4 * phi4_exact(phi + 3 * u / 4, delta)
        + phi4_exact(phi + u, delta)
    )
    return 2 * delta + Fraction(256) * diff4 / (u ** 4)


def b1_unphased_ub(u: Fraction, delta: Fraction) -> Fraction:
    """Flat uniform (B_1) arbitrary-interval upper bound: 2*delta + 2*delta*(1-2*delta)/u."""
    assert u > 0
    return 2 * delta + 2 * delta * (Fraction(1) - 2 * delta) / u


def b2_unphased_ub(u: Fraction, delta: Fraction) -> Fraction:
    """Theorem 1A Gauss-Tent (B_2) zero-slack arbitrary-interval upper bound: 2*delta + 2*delta*(1-2*delta)/u^2."""
    assert u > 0
    return 2 * delta + 2 * delta * (Fraction(1) - 2 * delta) / (u * u)


def b4_unphased_ub(u: Fraction, delta: Fraction) -> Fraction:
    """Theorem 1B Cubic B-Spline (B_4) zero-slack arbitrary-interval upper bound."""
    assert u > 0
    return 2 * delta + Fraction(2048) * omega4_exact(delta) / (u ** 4)


# ---------------------------------------------------------------------------
# Independent direct unphased CDF integration for counterchecking Theorem 1
# ---------------------------------------------------------------------------

def cdf_b2(x: Fraction) -> Fraction:
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    if x <= Fraction(1, 2):
        return 2 * x * x
    y = Fraction(1) - x
    return Fraction(1) - 2 * y * y


def cdf_b4(x: Fraction) -> Fraction:
    if x <= 0:
        return Fraction(0)
    if x >= 1:
        return Fraction(1)
    if x > Fraction(1, 2):
        return Fraction(1) - cdf_b4(Fraction(1) - x)
    if x <= Fraction(1, 4):
        return Fraction(32, 3) * (x ** 4)
    s = 4 * x - 1
    return Fraction(1, 24) + s / 6 + (s ** 2) / 4 + (s ** 3) / 6 - (s ** 4) / 8


def exact_unphased_bad_mass(
    phi: Fraction,
    u: Fraction,
    delta: Fraction,
    cdf: Callable[[Fraction], Fraction],
) -> Fraction:
    """Direct exact pure-Fraction integral int_0^1 w(x) 1_{||phi + u*x|| < delta} dx."""
    assert u > 0
    lo_m = ((phi - delta).numerator // (phi - delta).denominator) - 1
    hi_m = ((phi + u + delta).numerator // (phi + u + delta).denominator) + 1
    total = Fraction(0)
    for m in range(lo_m, hi_m + 1):
        a = (Fraction(m) - delta - phi) / u
        b = (Fraction(m) + delta - phi) / u
        if a < 0:
            a = Fraction(0)
        if b > 1:
            b = Fraction(1)
        if b > a:
            total += cdf(b) - cdf(a)
    return total


# ---------------------------------------------------------------------------
# Safe clearance, modular excision, and deterministic witness finder
# ---------------------------------------------------------------------------

def safe_right_clearance(S_q: Sequence[int], a: int, q: int, delta: Fraction) -> Fraction:
    """Exact largest eps >= 0 such that (a/q, a/q + eps) is safe for all v in S_q."""
    eps = None
    for v in S_q:
        rv = (v * a) % q
        if rv == 0:
            raise ValueError(f"v={v} divisible by q={q}")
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


def verify_interval_safe_for_subset(
    V_sub: Sequence[int],
    t_lo: Fraction,
    t_hi: Fraction,
    delta: Fraction,
) -> bool:
    """
    Exact analytic verification that EVERY t in [t_lo, t_hi] satisfies ||v*t|| >= delta
    for every v in V_sub: checks that no integer m lies strictly inside
    (v*t_lo - delta, v*t_hi + delta).
    """
    assert t_hi > t_lo
    for v in V_sub:
        a = v * t_lo - delta
        b = v * t_hi + delta
        # Smallest integer strictly greater than a:
        m = (a.numerator // a.denominator) + 1
        if Fraction(m) < b:
            return False
    return True


def find_lonely_witness_in_arbitrary_interval(
    V: Sequence[int],
    V_active: Sequence[int],
    t_lo: Fraction,
    t_hi: Fraction,
    delta: Fraction,
) -> Optional[Fraction]:
    """
    Exact deterministic constructive witness finder inside an arbitrary interval
    J = [t_lo, t_hi] assumed safe for V \\ V_active.
    Computes the exact union of bad open intervals of V_active inside J and returns
    the midpoint of the widest surviving lonely gap (or None if completely covered).
    """
    assert t_hi > t_lo
    bad: List[Tuple[Fraction, Fraction]] = []
    for v in V_active:
        a_m = v * t_lo - delta
        b_m = v * t_hi + delta
        m_min = (a_m.numerator // a_m.denominator)
        m_max = (b_m.numerator // b_m.denominator) + 1
        for m in range(m_min, m_max + 1):
            lo = (Fraction(m) - delta) / v
            hi = (Fraction(m) + delta) / v
            if lo < t_lo:
                lo = t_lo
            if hi > t_hi:
                hi = t_hi
            if hi > lo:
                bad.append((lo, hi))

    bad.sort()
    merged: List[Tuple[Fraction, Fraction]] = []
    for lo, hi in bad:
        if not merged or lo > merged[-1][1]:
            merged.append((lo, hi))
        elif hi > merged[-1][1]:
            merged[-1] = (merged[-1][0], hi)

    best_gap: Optional[Tuple[Fraction, Fraction]] = None
    best_w = Fraction(-1)
    cur = t_lo
    for lo, hi in merged:
        if lo > cur:
            w = lo - cur
            if w > best_w:
                best_w = w
                best_gap = (cur, lo)
        if hi > cur:
            cur = hi
    if t_hi > cur:
        w = t_hi - cur
        if w > best_w:
            best_w = w
            best_gap = (cur, t_hi)

    if best_gap is None:
        return None
    t_star = (best_gap[0] + best_gap[1]) / 2
    assert verify_lonely_witness(V, t_star, delta), "Witness failed independent LRC check!"
    return t_star


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Universal Arbitrary-Interval B_2 & B_4 Laws
# ---------------------------------------------------------------------------

def run_check_1() -> None:
    print("=" * 78)
    print("CHECK 1: Theorem 1 — Universal Arbitrary-Interval B_2 & B_4 Laws (Zero Slack)")
    print("=" * 78)

    deltas = [Fraction(1, 3), Fraction(1, 5), Fraction(1, 11), Fraction(1, 21), Fraction(1, 101), Fraction(2, 5)]
    phis = [Fraction(0), Fraction(1, 7), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(5, 6)]
    us = [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(3), Fraction(6)]

    b2_checks = 0
    b4_checks = 0
    b2_zero_slack = 0
    b4_zero_slack = 0

    for d in deltas:
        # 1A. Verify exact closed-form Omega_4(delta) = Phi_4(0) - Phi_4(1/2)
        assert phi4_exact(Fraction(0), d) == Fraction(0)
        assert -phi4_exact(Fraction(1, 2), d) == omega4_exact(d)
        assert Fraction(2048) * omega4_exact(d) == Fraction(32, 3) * d * (1 - 2 * d) * (1 + 2 * d - 4 * d * d)

        # 1B. Cross-check 3-point B_2 & 5-point B_4 identities against direct CDF integration
        for phi in phis:
            for u in us:
                v2_ibp = b2_unphased_ibp(phi, u, d)
                v2_cdf = exact_unphased_bad_mass(phi, u, d, cdf_b2)
                assert v2_ibp == v2_cdf
                assert v2_ibp <= b2_unphased_ub(u, d)
                b2_checks += 1

                v4_ibp = b4_unphased_ibp(phi, u, d)
                v4_cdf = exact_unphased_bad_mass(phi, u, d, cdf_b4)
                assert v4_ibp == v4_cdf
                assert v4_ibp <= b4_unphased_ub(u, d)
                b4_checks += 1

        # 1C. Zero-slack hits: B_2 at phi=1/2, u in {1, 3, 5, 7}; B_4 at phi=0, u in {2, 6, 10}
        for u in [Fraction(1), Fraction(3), Fraction(5), Fraction(7)]:
            assert b2_unphased_ibp(Fraction(1, 2), u, d) == b2_unphased_ub(u, d)
            b2_zero_slack += 1
        for u in [Fraction(2), Fraction(6), Fraction(10)]:
            assert b4_unphased_ibp(Fraction(0), u, d) == b4_unphased_ub(u, d)
            b4_zero_slack += 1

    # 1D. Verify exact rational telescoping bounds for sum j^{-2} and sum j^{-4}
    tele_checks = 0
    for m1 in [1, 2, 5, 20, 100]:
        for k in [1, 5, 25, 100]:
            s2 = sum(Fraction(1, j * j) for j in range(m1, m1 + k))
            t2 = Fraction(1, Fraction(m1) - Fraction(1, 2)) - Fraction(1, Fraction(m1 + k) - Fraction(1, 2))
            assert s2 < t2 < Fraction(1, Fraction(m1) - Fraction(1, 2))

            s4 = sum(Fraction(1, j ** 4) for j in range(m1, m1 + k))
            t4 = (Fraction(1, (Fraction(m1) - Fraction(1, 2)) ** 3)
                  - Fraction(1, (Fraction(m1 + k) - Fraction(1, 2)) ** 3)) / 3
            assert s4 < t4 < Fraction(1, 3 * (Fraction(m1) - Fraction(1, 2)) ** 3)
            tele_checks += 1

    print(f"  [PASS] Unphased B_2 3-point == CDF checks : {b2_checks} | Zero-slack hits : {b2_zero_slack}")
    print(f"  [PASS] Unphased B_4 5-point == CDF checks : {b4_checks} | Zero-slack hits : {b4_zero_slack}")
    print(f"  [PASS] Exact Omega_4(d) = d(1-2d)(1+2d-4d^2)/192 & telescoping j^-2, j^-4 ({tele_checks} pairs) verified")


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 — Core-Safe J_1 & Modular Slow-Multiple Excision J_q
# ---------------------------------------------------------------------------

def run_check_2() -> List[Dict]:
    print("=" * 78)
    print("CHECK 2: Theorem 2 — Modular Slow-Multiple Excision (Breaking PR #74 Walls)")
    print("=" * 78)

    witness_benches: List[Dict] = []

    # 2.0 Verify J_1(M) is 100% safe for ALL v in {1, ..., M}
    for n, M in [(20, 15), (50, 40), (100, 80), (100, 99)]:
        d = Fraction(1, n + 1)
        t_lo = d
        t_hi = (Fraction(1) - d) / M
        assert t_hi > t_lo
        assert verify_interval_safe_for_subset(list(range(1, M + 1)), t_lo, t_hi, d)
    print("  [PASS] Universal Core-Safe J_1(M) verified 100% safe for all {1..M} up to M=n-1 (n=20,50,100)")

    # 2A. Breaking PR #74's u = 1.2*delta Slow-Multiple Wall!
    # n = 100 (delta = 1/101), q = 2, t0 = 1/2.
    # 30 odd speeds {1, 3, ..., 59} => M_odd = 59 => eps_slow = 99 / (101 * 118) ~ 0.008307.
    # Notice r_0 = 2 gives u_0 = 2 * eps_slow = 198 / 11918 ~ 0.01661 = 1.678 * delta (< 2*delta!).
    # Better yet: take M_odd = 81 (41 odd speeds {1, 3, ..., 81}) => eps_slow = 99 / (101 * 162) ~ 0.006051.
    # Then r_0 = 2 gives u_0 = 2 * eps_slow = 1.222 * delta!
    # In PR #74 (unexcised [1/2, 1/2 + eps_slow]), r_0 = 2 ALONE has E_tent[B_2] = 0.934 (> 0.93!),
    # and with 29 slow even speeds {2, 4, ..., 58} + 30 fast even speeds {2000, 2002, ..., 2058},
    # PR #74 unexcised Tent FAILS completely (> 3.0)!
    # Excising [1/2, 1/2 + delta/2) leaves L = eps_slow - delta/2 = (99 - 81)/(101*162) = 18/16362 = 1/909!
    # ALL 29 slow even speeds {2..58} satisfy 58 * eps_slow = 0.351 < 1 - delta => B_r == 0 IDENTICALLY on J!
    # For the 30 fast speeds r >= 2000: u = r * L >= 2000/909 = 2.200 => B_2 UB = 30*(2*d + 2*d*(1-2d)/2.2^2) ~ 0.71 < 1!
    n = 100
    d = Fraction(1, 101)
    V2a_odd = [2 * k + 1 for k in range(41)]          # 41 odd speeds, M_odd = 81
    V2a_slow_even = [2 * m for m in range(1, 30)]     # 29 slow even speeds {2..58}, includes r_0 = 2!
    V2a_fast_even = [2 * m for m in range(1000, 1030)]  # 30 fast even speeds {2000..2058}
    V2a = sorted(V2a_odd + V2a_slow_even + V2a_fast_even)
    assert len(V2a) == 100 and len(set(V2a)) == 100

    eps_2a = safe_right_clearance(V2a_odd, 1, 2, d)
    u0_2a = eps_2a * 2
    assert d < u0_2a < Fraction(5, 4) * d  # 1.222 * delta!
    # Confirm PR #74 unexcised Tent fails on r_0=2 alone + slow multiples
    pr74_unexcised_2a = sum(exact_unphased_bad_mass(Fraction(0), eps_2a * r, d, cdf_b2) for r in V2a_slow_even + V2a_fast_even)
    assert pr74_unexcised_2a > Fraction(2, 1)

    # Excised J = [1/2 + delta/2, 1/2 + eps_2a]
    t_lo_2a = Fraction(1, 2) + d / 2
    t_hi_2a = Fraction(1, 2) + eps_2a
    L_2a = t_hi_2a - t_lo_2a
    assert L_2a > 0
    assert verify_interval_safe_for_subset(V2a_odd + V2a_slow_even, t_lo_2a, t_hi_2a, d)
    b2_ub_2a = sum(b2_unphased_ub(L_2a * v, d) for v in V2a_fast_even)
    b4_ub_2a = sum(b4_unphased_ub(L_2a * v, d) for v in V2a_fast_even)
    assert b2_ub_2a < Fraction(1) and b4_ub_2a < Fraction(1)
    print(
        f"  [PASS] 2A Slow-Multiple u=1.22*delta (r_0=2): PR #74 Unexcised={float(pr74_unexcised_2a):.3f} (>2) -> "
        f"Excised B_2={float(b2_ub_2a):.4f}, B_4={float(b4_ub_2a):.4f} (<1)"
    )
    witness_benches.append({"name": "2A-SlowMult-u1.22d", "V": V2a, "V_active": V2a_fast_even, "t_lo": t_lo_2a, "t_hi": t_hi_2a, "delta": d})

    # 2B. Breaking the 50% Total-Multiple Barrier: 72% EVEN SPEEDS (72 even + 28 odd)!
    # 28 odd speeds {1, 3, ..., 55} (M_odd = 55) => eps_slow = 99 / (101 * 110) = 9 / 1010 ~ 0.008911.
    # 36 slow even speeds {2, 4, ..., 72} (max*eps = 72*9/1010 = 0.6416 < 1 - delta) => ALL 36 ANNIHILATED on J!
    # 36 fast even speeds {1500, 1502, ..., 1570} (36*2*delta = 72/101 = 0.7129).
    # L = 9/1010 - 1/202 = 4/1010 = 2/505 ~ 0.003960.
    # For r >= 1500, u = r*L >= 5.94 => B_2 UB ~ 0.733 < 1, B_4 UB ~ 0.716 < 1!
    V2b_odd = [2 * k + 1 for k in range(28)]            # 28 odd speeds, M_odd = 55
    V2b_slow_even = [2 * m for m in range(1, 37)]       # 36 slow even speeds {2..72}
    V2b_fast_even = [2 * m for m in range(750, 786)]    # 36 fast even speeds {1500..1570}
    V2b = sorted(V2b_odd + V2b_slow_even + V2b_fast_even)
    assert len(V2b) == 100 and len(set(V2b)) == 100
    assert len(V2b_slow_even) + len(V2b_fast_even) == 72  # 72% even!
    # Unexcised 2*delta*|R_2| = 144/101 = 1.4257 > 1 (impossible for ANY unexcised PR #72/#74 bound!)
    assert 2 * d * 72 > Fraction(1)

    eps_2b = safe_right_clearance(V2b_odd, 1, 2, d)
    t_lo_2b = Fraction(1, 2) + d / 2
    t_hi_2b = Fraction(1, 2) + eps_2b
    L_2b = t_hi_2b - t_lo_2b
    assert verify_interval_safe_for_subset(V2b_odd + V2b_slow_even, t_lo_2b, t_hi_2b, d)
    b2_ub_2b = sum(b2_unphased_ub(L_2b * v, d) for v in V2b_fast_even)
    b4_ub_2b = sum(b4_unphased_ub(L_2b * v, d) for v in V2b_fast_even)
    assert b2_ub_2b < Fraction(1) and b4_ub_2b < Fraction(1)
    print(
        f"  [PASS] 2B 72%-Even Barrier Broken (2*d*|R_2|=1.426>1): "
        f"Excised B_2={float(b2_ub_2b):.4f}, B_4={float(b4_ub_2b):.4f} (<1)"
    )
    witness_benches.append({"name": "2B-72pctEven-Excised", "V": V2b, "V_active": V2b_fast_even, "t_lo": t_lo_2b, "t_hi": t_hi_2b, "delta": d})

    # 2C. Breaking the Single-Giant-Speed Trap!
    # Start with 2B, replace 10 fast even speeds by 10 giant ODD speeds including 10^7 + 1, 10^9 + 1!
    # If you put those giant odd speeds into S_2 (PR #72/#74), eps collapses to ~ 5e-10 and r_0=2 fails!
    # With Scale-Split Modular Excision, we keep ONLY slow odd speeds in S_2^{slow},
    # and move ALL giant odd + fast even speeds (36 total, arbitrary parity!) into V_fast!
    V2c_odd_slow = [2 * k + 1 for k in range(28)]       # 28 slow odd speeds {1..55}
    V2c_even_slow = [2 * m for m in range(1, 37)]       # 36 slow even speeds {2..72}
    V2c_fast_mixed = (
        [2 * m for m in range(750, 776)]                # 26 fast even
        + [1501, 1503, 1505, 1507, 1509, 100001, 1000001, 10000001, 100000001, 1000000001]  # 10 giant ODD!
    )
    V2c = sorted(V2c_odd_slow + V2c_even_slow + V2c_fast_mixed)
    assert len(V2c) == 100 and len(set(V2c)) == 100

    # Verify PR #72/#74 unsplit clearance collapses so r_0=2 has u << delta
    S2_all_2c = [v for v in V2c if v % 2 == 1]
    eps_unsplit_2c = safe_right_clearance(S2_all_2c, 1, 2, d)
    assert eps_unsplit_2c * 2 < d / 1000000  # totally crushed!

    # Scale-Split Excision on J_2 using ONLY V2c_odd_slow:
    assert verify_interval_safe_for_subset(V2c_odd_slow + V2c_even_slow, t_lo_2b, t_hi_2b, d)
    b2_ub_2c = sum(b2_unphased_ub(L_2b * v, d) for v in V2c_fast_mixed)
    b4_ub_2c = sum(b4_unphased_ub(L_2b * v, d) for v in V2c_fast_mixed)
    assert b2_ub_2c < Fraction(1) and b4_ub_2c < Fraction(1)
    print(
        f"  [PASS] 2C Giant-Odd Trap (v=10^9+1, unsplit u_0<1e-6*d): "
        f"Scale-Split Excised B_2={float(b2_ub_2c):.4f}, B_4={float(b4_ub_2c):.4f} (<1)"
    )
    witness_benches.append({"name": "2C-GiantOddTrap-1e9", "V": V2c, "V_active": V2c_fast_mixed, "t_lo": t_lo_2b, "t_hi": t_hi_2b, "delta": d})

    # 2D. Modular Excision at q = 3 beating J_1 when M > n and 1 in V!
    # n = 100, 1 in V => J_1(M) is EMPTY for M >= 100!
    # Take S_3^{slow} = 40 non-multiples of 3 up to M = 119 (119 == 2 mod 3),
    # and R_3^{slow} = {6, 9, 12, ..., 90} (29 multiples of 3, NOTE 3 not in V so r_0 = 6!).
    # Wait: at q = 3, a = 1, worst slack is (1/3 - 1/101)/119 = 98 / (303 * 119) = 14 / 5151 ~ 0.002718.
    # For r_0 = 6: delta / 6 = 1/606 ~ 0.001650 < 0.002718 = eps_slow!
    # So L_3 = 14/5151 - 1/606 = (28 - 17)/10302 = 11/10302 ~ 0.001068 > 0!
    # And 90 * eps_slow = 0.2446 < 1 - delta => ALL 29 slow multiples of 3 are ANNIHILATED!
    # Add 31 completely arbitrary fast speeds >= 4500 (mixed residues mod 3!).
    V2d_S3 = [v for v in range(1, 120) if v % 3 != 0][:39] + [119]
    assert 1 in V2d_S3 and max(V2d_S3) == 119 > 100
    V2d_R3 = [3 * m for m in range(2, 31)]  # 29 multiples {6..90}, r_0 = 6
    V2d_fast = [4500 + 7 * j for j in range(31)]  # 31 arbitrary fast speeds (all residues mod 3)
    V2d = sorted(V2d_S3 + V2d_R3 + V2d_fast)
    assert len(V2d) == 100 and len(set(V2d)) == 100

    eps_2d = safe_right_clearance(V2d_S3, 1, 3, d)
    t_lo_2d = Fraction(1, 3) + d / 6
    t_hi_2d = Fraction(1, 3) + eps_2d
    L_2d = t_hi_2d - t_lo_2d
    assert L_2d > 0
    assert verify_interval_safe_for_subset(V2d_S3 + V2d_R3, t_lo_2d, t_hi_2d, d)
    b2_ub_2d = sum(b2_unphased_ub(L_2d * v, d) for v in V2d_fast)
    b4_ub_2d = sum(b4_unphased_ub(L_2d * v, d) for v in V2d_fast)
    assert b2_ub_2d < Fraction(1) and b4_ub_2d < Fraction(1)
    print(
        f"  [PASS] 2D q=3 Modular Excision with 1 in V & M=119>n (J_1 empty!): "
        f"B_2={float(b2_ub_2d):.4f}, B_4={float(b4_ub_2d):.4f} (<1)"
    )
    witness_benches.append({"name": "2D-q3-M119gtN", "V": V2d, "V_active": V2d_fast, "t_lo": t_lo_2d, "t_hi": t_hi_2d, "delta": d})

    return witness_benches


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 — Structure-Free All-n Scale-Split Full LRC (B_4 vs B_2 vs B_1)
# ---------------------------------------------------------------------------

def run_check_3() -> List[Dict]:
    print("=" * 78)
    print("CHECK 3: Theorem 3 — Structure-Free All-n Scale-Split Full LRC (B_4 vs B_2 vs B_1)")
    print("=" * 78)

    witness_benches: List[Dict] = []

    # 3A. Exact worst-case all-n constant-factor gap separation (alpha = 0.50, M = n/2)
    # Analytic thresholds at alpha=0.50:
    #   beta=0.45: B_1 needs 18.0, B_2 needs 6.00, B_4 needs 5.27 => C=5.4 separates B_4 < 1 < B_2 < B_1!
    #   beta=0.49: B_1 needs 98.0, B_2 needs 14.0, B_4 needs 8.05 => C=8.2 separates B_4 < 1 < B_2 < B_1!
    configs = [
        (200, 100, 90, Fraction(54, 10)),   # beta = 0.45, C = 5.4
        (500, 250, 225, Fraction(54, 10)),  # beta = 0.45, C = 5.4
        (1000, 500, 450, Fraction(54, 10)), # beta = 0.45, C = 5.4
        (200, 100, 98, Fraction(82, 10)),   # beta = 0.49, C = 8.2
        (1000, 500, 490, Fraction(82, 10)), # beta = 0.49, C = 8.2
    ]
    for n, M, k, C in configs:
        d = Fraction(1, n + 1)
        L1 = (Fraction(1) - d) / M - d
        u_min = C * M * L1
        ub_b1 = k * b1_unphased_ub(u_min, d)
        ub_b2 = k * b2_unphased_ub(u_min, d)
        ub_b4 = k * b4_unphased_ub(u_min, d)
        assert ub_b1 > Fraction(1), f"Expected B_1 > 1 at n={n}, k={k}, C={C}"
        assert ub_b2 > Fraction(1), f"Expected B_2 > 1 at n={n}, k={k}, C={C}"
        assert ub_b4 < Fraction(1), f"Expected B_4 < 1 at n={n}, k={k}, C={C}"
        print(
            f"  [PASS] n={n:4d} M={M:3d} k={k:3d} ({100*k/n:.0f}%) C={float(C):.1f}: "
            f"Flat={float(ub_b1):.3f} (>1) | B_2={float(ub_b2):.4f} (>1) -> B_4={float(ub_b4):.4f} (<1!)"
        )

    # 3B. Concrete chaotic/adversarial n=100 benchmarks on J_1(M)
    n = 100
    d = Fraction(1, 101)

    # 3B-i: Wills core {1..55} + 45 chaotic/prime/huge fast speeds >= 300 (C = 5.45)
    V3a_core = list(range(1, 56))
    V3a_fast = [300 + j for j in range(40)] + [10007, 999983, 10**9 + 7, 10**18 + 3, 10**30 + 11]
    V3a = sorted(V3a_core + V3a_fast)
    assert len(V3a) == 100 and len(set(V3a)) == 100
    t_lo_3a, t_hi_3a = d, (Fraction(1) - d) / 55
    L_3a = t_hi_3a - t_lo_3a
    assert verify_interval_safe_for_subset(V3a_core, t_lo_3a, t_hi_3a, d)
    ub1_3a = sum(b1_unphased_ub(L_3a * v, d) for v in V3a_fast)
    ub2_3a = sum(b2_unphased_ub(L_3a * v, d) for v in V3a_fast)
    ub4_3a = sum(b4_unphased_ub(L_3a * v, d) for v in V3a_fast)
    assert ub1_3a > Fraction(1) and ub2_3a > Fraction(1) and ub4_3a < Fraction(1)
    print(
        f"  [PASS] 3B-i WillsCore{{1..55}} + 45 Chaotic/10^30 Fast (>=300): "
        f"Flat={float(ub1_3a):.3f} | B_2={float(ub2_3a):.4f} (>1) -> B_4={float(ub4_3a):.4f} (<1)"
    )
    witness_benches.append({"name": "3Bi-Wills55-Chaotic1e30", "V": V3a, "V_active": V3a_fast, "t_lo": t_lo_3a, "t_hi": t_hi_3a, "delta": d})

    # 3B-ii: Shifted arbitrary core with v_min = 17, M = 827 (0.486*n*v_min)
    #        + 45 consecutive fast speeds starting at 4250 (C = 5.14)
    V3b_core = [17 + 15 * j for j in range(55)]  # 55 speeds in [17, 827]
    V3b_fast = [4250 + j for j in range(45)]     # 45 consecutive fast speeds!
    V3b = sorted(V3b_core + V3b_fast)
    assert len(V3b) == 100 and len(set(V3b)) == 100
    t_lo_3b, t_hi_3b = d / 17, (Fraction(1) - d) / 827
    L_3b = t_hi_3b - t_lo_3b
    assert verify_interval_safe_for_subset(V3b_core, t_lo_3b, t_hi_3b, d)
    ub1_3b = sum(b1_unphased_ub(L_3b * v, d) for v in V3b_fast)
    ub2_3b = sum(b2_unphased_ub(L_3b * v, d) for v in V3b_fast)
    ub4_3b = sum(b4_unphased_ub(L_3b * v, d) for v in V3b_fast)
    assert ub1_3b > Fraction(1) and ub2_3b > Fraction(1) and ub4_3b < Fraction(1)
    print(
        f"  [PASS] 3B-ii ShiftedCore(v_min=17, M=827) + 45 Fast (>=4250): "
        f"Flat={float(ub1_3b):.3f} | B_2={float(ub2_3b):.4f} (>1) -> B_4={float(ub4_3b):.4f} (<1)"
    )
    witness_benches.append({"name": "3Bii-ShiftedCore17", "V": V3b, "V_active": V3b_fast, "t_lo": t_lo_3b, "t_hi": t_hi_3b, "delta": d})

    return witness_benches


# ---------------------------------------------------------------------------
# Check 4: Exact k-Independent Telescoping B_4 vs B_2 Tail Certification
# ---------------------------------------------------------------------------

def run_check_4() -> None:
    print("=" * 78)
    print("CHECK 4: Exact k-Independent Telescoping B_4 vs B_2 Tail Bounds (n=200..1000)")
    print("=" * 78)

    # On J_1(M) with M = n/2 and k = 0.49*n distinct integers >= M1 = 5.5*n:
    # Exact k-independent telescoping bound sum_{j>=M1} j^{-4} < 1 / (3 * (M1 - 1/2)^3)
    # holds for ALL k <= 0.49*n, beating BOTH Flat B_1 AND finite TeleB_2!
    for n in [200, 500, 1000]:
        d = Fraction(1, n + 1)
        M = n // 2
        k = (49 * n) // 100
        L1 = (Fraction(1) - d) / M - d
        M1 = (56 * n) // 10
        tele_b2_finite = (
            2 * d * k
            + (2 * d * (1 - 2 * d) / (L1 * L1))
            * (Fraction(1, Fraction(M1) - Fraction(1, 2)) - Fraction(1, Fraction(M1 + k) - Fraction(1, 2)))
        )
        tele_b4_k_indep = (
            2 * d * k
            + (Fraction(2048) * omega4_exact(d) / (L1 ** 4))
            * Fraction(1, 3 * (Fraction(M1) - Fraction(1, 2)) ** 3)
        )
        flat_exact = (
            2 * d * k
            + (2 * d * (1 - 2 * d) / L1)
            * sum(Fraction(1, j) for j in range(M1, M1 + k))
        )
        assert flat_exact > Fraction(1)
        assert tele_b2_finite > Fraction(1)
        assert tele_b4_k_indep < Fraction(1)
        print(
            f"  [PASS] n={n:4d} M={M:3d} k={k:3d} (49%) M1={M1:4d} (C=11.2): "
            f"Flat={float(flat_exact):.3f} | TeleB2={float(tele_b2_finite):.4f} (>1) -> "
            f"TeleB4(k-indep)={float(tele_b4_k_indep):.4f} (<1!)"
        )


# ---------------------------------------------------------------------------
# Check 5: Independent Constructive Pure-Fraction Lonely Witnesses
# ---------------------------------------------------------------------------

def run_check_5(benches: List[Dict]) -> None:
    print("=" * 78)
    print("CHECK 5: Independent Constructive Pure-Fraction Lonely-Time Witnesses")
    print("=" * 78)

    for b in benches:
        V = b["V"]
        t_lo, t_hi, d = b["t_lo"], b["t_hi"], b["delta"]
        # For 3B-i with a 10^30 speed, checking all 10^27 periods of 10^30+11 in a naive loop
        # would be huge! So for ultra-huge speeds (> 10^6), we shrink J to a sub-interval
        # where the smaller active speeds are lonely and then find a lonely point for the
        # remaining huge speeds directly inside that surviving gap!
        small_active = [v for v in b["V_active"] if v <= 10**6]
        huge_active = [v for v in b["V_active"] if v > 10**6]

        if not huge_active:
            t_star = find_lonely_witness_in_arbitrary_interval(V, small_active, t_lo, t_hi, d)
        else:
            # First find a widest surviving gap J_sub inside [t_lo, t_hi] avoiding small_active
            bad: List[Tuple[Fraction, Fraction]] = []
            for v in small_active:
                a_m = v * t_lo - d
                b_m = v * t_hi + d
                for m in range((a_m.numerator // a_m.denominator), (b_m.numerator // b_m.denominator) + 2):
                    lo = max(t_lo, (Fraction(m) - d) / v)
                    hi = min(t_hi, (Fraction(m) + d) / v)
                    if hi > lo:
                        bad.append((lo, hi))
            bad.sort()
            merged: List[Tuple[Fraction, Fraction]] = []
            for lo, hi in bad:
                if not merged or lo > merged[-1][1]:
                    merged.append((lo, hi))
                elif hi > merged[-1][1]:
                    merged[-1] = (merged[-1][0], hi)
            gaps: List[Tuple[Fraction, Fraction]] = []
            cur = t_lo
            for lo, hi in merged:
                if lo > cur:
                    gaps.append((cur, lo))
                if hi > cur:
                    cur = hi
            if t_hi > cur:
                gaps.append((cur, t_hi))
            assert gaps, f"No surviving gap for small_active in {b['name']}"
            # Pick widest surviving gap and iteratively zoom into a clean sub-interval for each huge speed!
            gaps.sort(key=lambda g: g[1] - g[0], reverse=True)
            g_lo, g_hi = gaps[0]
            for vh in sorted(huge_active):
                # Inside [g_lo, g_hi], find a full safe sub-interval [(m + d)/vh, (m + 1 - d)/vh]
                # (since vh*(g_hi - g_lo) >> 1, an integer m always exists!)
                m0 = ((vh * g_lo).numerator // (vh * g_lo).denominator) + 1
                sub_lo = (Fraction(m0) + d) / vh
                sub_hi = (Fraction(m0 + 1) - d) / vh
                if sub_lo < g_lo:
                    sub_lo = g_lo
                if sub_hi > g_hi:
                    sub_hi = g_hi
                assert sub_hi > sub_lo, f"Failed zoom for huge speed {vh} in {b['name']}"
                g_lo, g_hi = sub_lo, sub_hi
            t_star = (g_lo + g_hi) / 2
            assert verify_lonely_witness(V, t_star, d), f"Zoom witness failed for {b['name']}"

        assert t_star is not None
        assert t_lo <= t_star <= t_hi
        gap = min_gap_exact(V, t_star)
        assert gap >= d
        print(
            f"  [PASS] {b['name']:24s} | witness den_digits={len(str(t_star.denominator)):<3d} | "
            f"min||v*t*||={float(gap):.6f} >= {float(d):.6f} (1/{len(V)+1})"
        )


# ---------------------------------------------------------------------------
# Check 6: Honest Boundaries
# ---------------------------------------------------------------------------

def run_check_6() -> None:
    print("=" * 78)
    print("CHECK 6: Honest Boundaries (Tight Wills, Unexcisable r_0, Lacunary Powers of 2)")
    print("=" * 78)

    # 6A. Tight Wills V = {1..20}: J_1(20) has width 0, and q=2 J_2 has r_0*eps = delta => L_2 = 0!
    V_w = list(range(1, 21))
    d_w = Fraction(1, 21)
    L1_w = (Fraction(1) - d_w) / 20 - d_w
    assert L1_w == Fraction(0)
    eps2_w = safe_right_clearance([v for v in V_w if v % 2 == 1], 1, 2, d_w)
    L2_w = eps2_w - d_w / 2
    assert L2_w == Fraction(0)
    assert verify_lonely_witness(V_w, Fraction(1, 21), d_w)  # PR #70 nu_{21}^* handles it!
    print("  [PASS] 6A Tight Wills {1..20}: L_1 == 0 and L_2 == 0 identically (requires PR #70 discrete nu_{21}^*)")

    # 6B. Unexcisable r_0 = 2 at q = 2 (M_odd_slow = 105 > n-1 = 99 => L_2 < 0),
    #     recovered by switching modulus to q = 3 (where 3 does not divide 2!)
    d = Fraction(1, 101)
    # 50 odd speeds {1, 3, ..., 97, 105} + r_0 = 2 + 19 even multiples of 3 {6, 12, ..., 114} + 30 fast
    V6b_odd = [2 * k + 1 for k in range(49)] + [105]  # 50 speeds, M_odd = 105 > 99!
    V6b_r3_even = [6 * m for m in range(1, 20)]       # 19 even multiples of 3 {6..114}, disjoint from V6b_odd
    V6b_fast = [35000 + 11 * j for j in range(30)]    # 30 fast speeds
    V6b = sorted(V6b_odd + [2] + V6b_r3_even + V6b_fast)
    assert len(V6b) == 100 and len(set(V6b)) == 100

    # At q = 2, r_0 = 2 has L_2 < 0 (unexcisable!)
    eps2_6b = safe_right_clearance(V6b_odd, 1, 2, d)
    L2_6b = eps2_6b - d / 2
    assert L2_6b < Fraction(0)

    # Switch to q = 3: 2 is NOT divisible by 3!
    S3_slow_6b = [v for v in (V6b_odd + [2]) if v % 3 != 0]
    R3_slow_6b = sorted([v for v in (V6b_odd + V6b_r3_even) if v % 3 == 0])
    eps3_6b = safe_right_clearance(S3_slow_6b, 1, 3, d)
    L3_6b = eps3_6b - d / 3
    assert L3_6b > Fraction(0), f"Expected L3 > 0, got {L3_6b}"
    t_lo_6b = Fraction(1, 3) + d / 3
    t_hi_6b = Fraction(1, 3) + eps3_6b
    assert verify_interval_safe_for_subset(S3_slow_6b + R3_slow_6b, t_lo_6b, t_hi_6b, d)
    b4_6b = sum(b4_unphased_ub(L3_6b * v, d) for v in V6b_fast)
    assert b4_6b < Fraction(1)
    print(
        f"  [PASS] 6B Unexcisable q=2 (L_2={float(L2_6b):.6f}<0) -> Modulus switch q=3 "
        f"(L_3={float(L3_6b):.6f}>0, B_4={float(b4_6b):.4f}<1)"
    )

    # 6C. Lacunary powers of 2: V = {1, 2, 4, ..., 2^99} (n = 100):
    #     |V_{<= 99}| = 7, leaving k = 93 fast speeds => 2*delta*k = 186/101 > 1!
    #     Scale-Split Excision cannot close lacunary sets (already closed by PR #40/#64 dispersion/dyadic sieves).
    V_pow2 = [1 << j for j in range(100)]
    slow_cnt = sum(1 for v in V_pow2 if v <= 99)
    fast_cnt = 100 - slow_cnt
    assert slow_cnt == 7 and 2 * d * fast_cnt == Fraction(186, 101) > Fraction(1)
    print(
        f"  [PASS] 6C Lacunary {{2^0..2^99}}: |V_<=99|={slow_cnt}, k={fast_cnt} => "
        f"2*d*k={float(2*d*fast_cnt):.4f}>1 (outside dense-core regime; covered by PR #40/#64)"
    )


def main() -> None:
    t0 = time.monotonic()
    run_check_1()
    benches_2 = run_check_2()
    benches_3 = run_check_3()
    run_check_4()
    run_check_5(benches_2 + benches_3)
    run_check_6()
    elapsed = time.monotonic() - t0
    print("=" * 78)
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, zero floats in math) in {elapsed:.2f}s")
    print("=" * 78)


if __name__ == "__main__":
    main()
