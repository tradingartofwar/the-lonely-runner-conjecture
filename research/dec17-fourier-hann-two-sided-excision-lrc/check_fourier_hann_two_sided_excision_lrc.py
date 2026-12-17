#!/usr/bin/env python3
"""
Exact pure-Fraction / pure-integer verification suite for PR #76:
Exact Hann Periodization Theorem, Fourier-Hann (w_1 = 2*sin^2(pi*x)) &
Squared-Hann (w_2 = (8/3)*sin^4(pi*x)) Arbitrary-Interval Laws,
Record Structure-Free Scale-Split Constants, and Two-Sided Modular Anchoring
Breaking the 2x Scale-Gap Barrier.

ZERO float usage in any mathematical calculation or certification predicate:
pi and all trig evaluations use self-certified pure-Fraction Machin /
alternating Taylor interval arithmetic (floats are used solely for display).
Run with:
    python3 -W error research/dec17-fourier-hann-two-sided-excision-lrc/check_fourier_hann_two_sided_excision_lrc.py
"""

from fractions import Fraction
import time
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Self-certified pure-Fraction interval arithmetic for pi, sin, cos
# ---------------------------------------------------------------------------

def atan_inv_bounds(k: int, terms: int = 12) -> Tuple[Fraction, Fraction]:
    """
    Exact alternating-series interval [lo, hi] containing arctan(1/k) for integer k >= 2.
    For alternating decreasing terms, even partial sum < true < odd partial sum.
    """
    assert k >= 2 and terms >= 2
    s = Fraction(0)
    k2 = k * k
    denom_pow = k
    lo = Fraction(0)
    hi = Fraction(1)
    for j in range(terms):
        term = Fraction(1, (2 * j + 1) * denom_pow)
        if j % 2 == 0:
            s += term
            hi = s
        else:
            s -= term
            lo = s
        denom_pow *= k2
    assert lo < hi
    return lo, hi


def certify_pi_bounds() -> Tuple[Fraction, Fraction]:
    """
    Self-certified pure-Fraction bounds [pi_lo, pi_hi] via Machin's identity:
        pi = 16 * arctan(1/5) - 4 * arctan(1/239).
    """
    a5_lo, a5_hi = atan_inv_bounds(5, terms=14)
    a239_lo, a239_hi = atan_inv_bounds(239, terms=6)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    # Sanity verify against known decimal digits
    assert Fraction(31415926535, 10**10) < pi_lo < pi_hi < Fraction(31415926536, 10**10)
    return pi_lo, pi_hi


PI_LO, PI_HI = certify_pi_bounds()


def sin_interval_0_to_pi_half(x_lo: Fraction, x_hi: Fraction, terms: int = 8) -> Tuple[Fraction, Fraction]:
    """
    Certified pure-Fraction interval [lo, hi] containing sin(x) for all x in [x_lo, x_hi]
    subset [0, pi/2] (where sin is strictly increasing, and alternating Taylor terms
    strictly decrease in magnitude since x <= pi/2 < 2).
    """
    assert Fraction(0) <= x_lo <= x_hi <= PI_HI / 2

    def eval_sin_bounds(x: Fraction) -> Tuple[Fraction, Fraction]:
        if x == 0:
            return Fraction(0), Fraction(0)
        s = Fraction(0)
        fact = 1
        x_pow = x
        x2 = x * x
        lo = Fraction(0)
        hi = Fraction(1)
        for j in range(terms):
            if j > 0:
                fact *= (2 * j) * (2 * j + 1)
                x_pow *= x2
            term = x_pow / fact
            if j % 2 == 0:
                s += term
                hi = s
            else:
                s -= term
                lo = s
        assert lo <= hi
        return lo, hi

    lo, _ = eval_sin_bounds(x_lo)
    _, hi = eval_sin_bounds(x_hi)
    return lo, hi


def sin_pi_bounds(r: Fraction) -> Tuple[Fraction, Fraction]:
    """
    Certified pure-Fraction bounds [lo, hi] containing sin(pi * r) for any rational r.
    Uses exact periodicity/symmetry reduction to [0, 1/2].
    """
    # Reduce r mod 2 into [0, 2)
    q2 = (r / 2)
    r2 = r - 2 * (q2.numerator // q2.denominator)
    sign = 1
    if r2 >= 1:
        r2 -= 1
        sign = -1
    if r2 > Fraction(1, 2):
        r2 = Fraction(1) - r2
    if r2 == 0:
        return Fraction(0), Fraction(0)
    if r2 == Fraction(1, 2):
        return (Fraction(1), Fraction(1)) if sign == 1 else (Fraction(-1), Fraction(-1))
    lo, hi = sin_interval_0_to_pi_half(r2 * PI_LO, r2 * PI_HI, terms=9)
    return (lo, hi) if sign == 1 else (-hi, -lo)


def cos_pi_bounds(r: Fraction) -> Tuple[Fraction, Fraction]:
    """Certified pure-Fraction bounds containing cos(pi * r) = sin(pi * (1/2 - r))."""
    return sin_pi_bounds(Fraction(1, 2) - r)


# ---------------------------------------------------------------------------
# Core exact rational LRC primitives
# ---------------------------------------------------------------------------

def dist_to_int(x: Fraction) -> Fraction:
    frac = x - (x.numerator // x.denominator)
    return frac if frac <= Fraction(1, 2) else Fraction(1) - frac


def min_gap_exact(V: Sequence[int], t: Fraction) -> Fraction:
    return min(dist_to_int(t * v) for v in V)


def verify_lonely_witness(V: Sequence[int], t: Fraction, delta: Fraction) -> bool:
    return all(dist_to_int(t * v) >= delta for v in V)


def safe_clearances(S: Sequence[int], a: int, q: int, delta: Fraction) -> Tuple[Fraction, Fraction]:
    """Exact largest (eps_plus, eps_minus) such that (a/q - eps_minus, a/q + eps_plus) is safe for S."""
    ep: Optional[Fraction] = None
    em: Optional[Fraction] = None
    for v in S:
        rv = (v * a) % q
        if rv == 0:
            raise ValueError(f"v={v} divisible by q={q}")
        pos = Fraction(rv, q)
        if pos < delta or Fraction(1) - pos < delta:
            return Fraction(0), Fraction(0)
        cp = (Fraction(1) - delta - pos) / v
        cm = (pos - delta) / v
        if ep is None or cp < ep:
            ep = cp
        if em is None or cm < em:
            em = cm
    return (ep or Fraction(0)), (em or Fraction(0))


def verify_interval_safe_for_subset(
    V_sub: Sequence[int],
    t_lo: Fraction,
    t_hi: Fraction,
    delta: Fraction,
) -> bool:
    """Exact check that EVERY t in [t_lo, t_hi] satisfies ||v*t|| >= delta for all v in V_sub."""
    assert t_hi > t_lo
    for v in V_sub:
        a = v * t_lo - delta
        b = v * t_hi + delta
        m = (a.numerator // a.denominator) + 1
        if Fraction(m) < b:
            return False
    return True


# ---------------------------------------------------------------------------
# Certified pure-Fraction upper bounds: B_1, B_2, B_4, Hann (w_1), Sin^4 (w_2)
# ---------------------------------------------------------------------------

def b1_ub(u: Fraction, d: Fraction) -> Fraction:
    return min(Fraction(1), 2 * d + 2 * d * (Fraction(1) - 2 * d) / u)


def b2_ub(u: Fraction, d: Fraction) -> Fraction:
    return min(Fraction(1), 2 * d + 2 * d * (Fraction(1) - 2 * d) / (u * u))


def b4_ub(u: Fraction, d: Fraction) -> Fraction:
    coeff = Fraction(32, 3) * d * (Fraction(1) - 2 * d) * (Fraction(1) + 2 * d - 4 * d * d)
    return min(Fraction(1), 2 * d + coeff / (u ** 4))


def hann_fourier_ub(u: Fraction, d: Fraction) -> Fraction:
    """
    Theorem 1B: Pure-Fraction Fourier-Hann upper bound (valid for all u > 1, all phi):
        E_{w_1}[B_v] <= 2*d + (4*d / PI_LO) * (1/(u*(u^2 - 1)) + 1/(4*u^3)).
    """
    if u <= 1:
        return Fraction(1)
    val = 2 * d + (4 * d / PI_LO) * (Fraction(1, u * (u * u - 1)) + Fraction(1, 4 * (u ** 3)))
    return min(Fraction(1), val)


def sin4_fourier_ub(u: Fraction, d: Fraction) -> Fraction:
    """
    Theorem 1C: Pure-Fraction Squared-Hann (w_2 = (8/3)*sin^4(pi*x)) Fourier upper bound
    (valid for all u > 2, all phi):
        E_{w_2}[B_v] <= 2*d + (16*d / PI_LO) * (
            1/(u*(u^2-1)*(u^2-4)) + 1/(2*u*(4*u^2-1)*(4*u^2-4)) + 1/(96*u^5)
        ).
    """
    if u <= 2:
        return Fraction(1)
    t1 = Fraction(1, u * (u * u - 1) * (u * u - 4))
    t2 = Fraction(1, 2 * u * (4 * u * u - 1) * (4 * u * u - 4))
    t3 = Fraction(1, 96 * (u ** 5))
    val = 2 * d + (16 * d / PI_LO) * (t1 + t2 + t3)
    return min(Fraction(1), val)


def hann_periodization_ub(u: Fraction, d: Fraction) -> Fraction:
    """
    Theorem 1A: Exact certified pure-Fraction upper bound on the Hann Periodization Theorem:
        E_{w_1}[B_v] <= (2*d / u) * (m + sin(m*pi/u) / sin(pi/u)),  m = floor(u).
    Exact rational 4*d/u on [1, 2], exact 2*d at every integer u >= 2, and certified
    interval upper bound using sin_pi_bounds everywhere else.
    """
    if u < 1:
        return Fraction(1)
    m = u.numerator // u.denominator
    if u.denominator == 1:
        return min(Fraction(1), 2 * d if m >= 2 else 4 * d)
    if m == 1:
        return min(Fraction(1), 4 * d / u)
    _, num_hi = sin_pi_bounds(Fraction(m) / u)
    den_lo, _ = sin_pi_bounds(Fraction(1) / u)
    assert den_lo > 0
    val = (2 * d / u) * (Fraction(m) + num_hi / den_lo)
    return min(Fraction(1), val)


def hann_monotone_envelope_ub(u_min: Fraction, d: Fraction) -> Fraction:
    """
    Theorem 1D: Certified pure-Fraction MONOTONE upper bound holding simultaneously for
    EVERY u >= u_min (all the way to infinity!):
      - For u in [1, 2]: H(u) = 4/u
      - For u in [2, 3]: H(u) <= 2 + (PI_HI - 2)^2 / (4 * PI_LO) < 2.1038
      - For u >= 3:      H(u) <= 2 + (4 / PI_LO) * (1/(u_floor*(u_floor^2-1)) + 1/(4*u_floor^3))
    """
    if u_min < 1:
        return Fraction(1)
    band23 = Fraction(2) + ((PI_HI - 2) ** 2) / (4 * PI_LO)
    # Tail from u >= 3 via hann_fourier_ub(3, d) / d:
    tail3 = Fraction(2) + (Fraction(4) / PI_LO) * (Fraction(1, 24) + Fraction(1, 108))
    if u_min >= 3:
        return hann_fourier_ub(u_min, d)
    if u_min >= 2:
        return min(Fraction(1), max(band23, tail3) * d)
    # u_min in [1, 2)
    return min(Fraction(1), max(Fraction(4) / u_min, band23, tail3) * d)


def exact_cosine_window_interval(
    phi: Fraction,
    u: Fraction,
    d: Fraction,
    c: Fraction,
) -> Tuple[Fraction, Fraction]:
    """
    Independent certified pure-Fraction interval [lo, hi] for the EXACT integral
        int_0^1 (1 - c*cos(2*pi*x) + (c-1)*cos(4*pi*x)) * 1_{||phi + u*x|| < d} dx
    using exact CDF F_c(x) = x - c*sin(2*pi*x)/(2*pi) + (c-1)*sin(4*pi*x)/(4*pi).
    """
    def F_bounds(x: Fraction) -> Tuple[Fraction, Fraction]:
        if x <= 0:
            return Fraction(0), Fraction(0)
        if x >= 1:
            return Fraction(1), Fraction(1)
        s2_lo, s2_hi = sin_pi_bounds(2 * x)
        # -c * s2 / (2*pi) with c >= 0
        # Handle sign of s2 carefully for pi_lo vs pi_hi
        def div_pi_bounds(v_lo: Fraction, v_hi: Fraction, mult: Fraction) -> Tuple[Fraction, Fraction]:
            # Bounds on v / (mult * pi) for mult > 0
            cands = [v_lo / (mult * PI_LO), v_lo / (mult * PI_HI), v_hi / (mult * PI_LO), v_hi / (mult * PI_HI)]
            return min(cands), max(cands)

        t1_lo, t1_hi = div_pi_bounds(-c * s2_hi, -c * s2_lo, Fraction(2))
        if c == 1:
            return x + t1_lo, x + t1_hi
        s4_lo, s4_hi = sin_pi_bounds(4 * x)
        cm1 = c - 1
        assert cm1 >= 0
        t2_lo, t2_hi = div_pi_bounds(cm1 * s4_lo, cm1 * s4_hi, Fraction(4))
        return x + t1_lo + t2_lo, x + t1_hi + t2_hi

    lo_m = ((phi - d).numerator // (phi - d).denominator) - 1
    hi_m = ((phi + u + d).numerator // (phi + u + d).denominator) + 1
    tot_lo = Fraction(0)
    tot_hi = Fraction(0)
    for m in range(lo_m, hi_m + 1):
        a = max(Fraction(0), (Fraction(m) - d - phi) / u)
        b = min(Fraction(1), (Fraction(m) + d - phi) / u)
        if b > a:
            fa_lo, fa_hi = F_bounds(a)
            fb_lo, fb_hi = F_bounds(b)
            tot_lo += fb_lo - fa_hi
            tot_hi += fb_hi - fa_lo
    return tot_lo, tot_hi


# ---------------------------------------------------------------------------
# Deterministic constructive rational witness finder
# ---------------------------------------------------------------------------

def find_lonely_witness_in_interval(
    V: Sequence[int],
    V_active: Sequence[int],
    t_lo: Fraction,
    t_hi: Fraction,
    d: Fraction,
) -> Optional[Fraction]:
    """Exact deterministic constructive witness finder inside J = [t_lo, t_hi]."""
    assert t_hi > t_lo
    small_active = [v for v in V_active if v <= 10**6]
    huge_active = [v for v in V_active if v > 10**6]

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
    if not gaps:
        return None
    gaps.sort(key=lambda g: g[1] - g[0], reverse=True)
    g_lo, g_hi = gaps[0]
    for vh in sorted(huge_active):
        m0 = ((vh * g_lo).numerator // (vh * g_lo).denominator) + 1
        sub_lo = max(g_lo, (Fraction(m0) + d) / vh)
        sub_hi = min(g_hi, (Fraction(m0 + 1) - d) / vh)
        assert sub_hi > sub_lo
        g_lo, g_hi = sub_lo, sub_hi

    t_star = (g_lo + g_hi) / 2
    assert verify_lonely_witness(V, t_star, d), "Constructed witness failed LRC check!"
    return t_star


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Exact Hann Periodization, Zero-Excess, & Fourier Bounds
# ---------------------------------------------------------------------------

def run_check_1() -> None:
    print("=" * 78)
    print("CHECK 1: Theorem 1 — Exact Hann Periodization, Zero-Excess & Sin^4 Fourier Laws")
    print("=" * 78)

    d = Fraction(1, 101)
    phis = [Fraction(0), Fraction(1, 11), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(7, 10)]

    # 1A. Exact Integer-Period Zero-Excess Theorem:
    #     Hann: E_{w_1}[B_v] == 2*d identically for every integer u in {2, 3, 4, 5} and every phi!
    #     Sin^4: E_{w_2}[B_v] == 2*d identically for every integer u in {3, 4, 5} and every phi!
    zero_excess_checks = 0
    for phi in phis:
        for u in [Fraction(2), Fraction(3), Fraction(4), Fraction(5)]:
            lo, hi = exact_cosine_window_interval(phi, u, d, Fraction(1))
            assert lo <= 2 * d <= hi and (hi - lo) < Fraction(1, 10**10)
            zero_excess_checks += 1
        for u in [Fraction(3), Fraction(4), Fraction(5)]:
            lo, hi = exact_cosine_window_interval(phi, u, d, Fraction(4, 3))
            assert lo <= 2 * d <= hi and (hi - lo) < Fraction(1, 10**10)
            zero_excess_checks += 1

    # 1B. Countercheck Hann Periodization UB, Hann Fourier UB, and Sin^4 Fourier UB
    #     against certified direct integral across non-integer u in [1.2, 5.5]
    direct_checks = 0
    for phi in phis:
        for u in [Fraction(6, 5), Fraction(3, 2), Fraction(9, 5), Fraction(11, 5), Fraction(5, 2), Fraction(7, 2), Fraction(9, 2)]:
            h_lo, h_hi = exact_cosine_window_interval(phi, u, d, Fraction(1))
            assert h_hi <= hann_periodization_ub(u, d)
            assert h_hi <= hann_fourier_ub(u, d)
            assert h_hi <= hann_monotone_envelope_ub(u, d)
            direct_checks += 1
            if u > 2:
                s_lo, s_hi = exact_cosine_window_interval(phi, u, d, Fraction(4, 3))
                assert s_hi <= sin4_fourier_ub(u, d)
                direct_checks += 1

    # 1C. Verify exact dominance factors vs B_4 and B_1 at u = 3.5 and u = 5.0
    u35 = Fraction(7, 2)
    u50 = Fraction(5)
    exc_b4_35 = b4_ub(u35, d) - 2 * d
    exc_s4_35 = sin4_fourier_ub(u35, d) - 2 * d
    exc_b4_50 = b4_ub(u50, d) - 2 * d
    exc_s4_50 = sin4_fourier_ub(u50, d) - 2 * d
    exc_b1_50 = b1_ub(u50, d) - 2 * d
    assert exc_b4_35 / exc_s4_35 > Fraction(4, 1)    # > 4.4x sharper than B_4 at u=3.5!
    assert exc_b4_50 / exc_s4_50 > Fraction(8, 1)    # > 8.1x sharper than B_4 at u=5.0!
    assert exc_b1_50 / exc_s4_50 > Fraction(180, 1)  # > 186x sharper than Flat B_1 at u=5.0!

    # 1D. Verify elementary [2, 3] concave-quadratic envelope < 2.104 * d
    env_2 = hann_monotone_envelope_ub(Fraction(2), d)
    assert env_2 < Fraction(2104, 1000) * d

    print(f"  [PASS] Machin pi certified to width {float(PI_HI - PI_LO):.2e}; Zero-excess hits : {zero_excess_checks}")
    print(f"  [PASS] Direct certified CDF vs Periodization/Fourier UB checks : {direct_checks}")
    print(
        f"  [PASS] Dominance: Sin^4 excess vs B_4 is {float(exc_b4_35/exc_s4_35):.1f}x sharper at u=3.5, "
        f"{float(exc_b4_50/exc_s4_50):.1f}x at u=5.0 ({float(exc_b1_50/exc_s4_50):.0f}x vs Flat B_1)"
    )
    print(f"  [PASS] Elementary [2,3] Hann monotone envelope <= {float(env_2/d):.5f}*d (< 2.104*d)")


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 — Record All-n Structure-Free Scale-Split Constants on J_1
# ---------------------------------------------------------------------------

def run_check_2() -> List[Dict]:
    print("=" * 78)
    print("CHECK 2: Theorem 2 — Record Structure-Free All-n Scale-Split Constants (J_1)")
    print("=" * 78)

    benches: List[Dict] = []

    # 2A. All-n worst-case separation (alpha = 0.50, M = n/2):
    #     Hann / Sin^4 beat ALL THREE PR #75 kernels (Flat B_1, Tent B_2, Cubic B_4)!
    rows = [
        ("beta=0.40 C=3.3", 200, 100, 80, Fraction(33, 10), "hann"),
        ("beta=0.40 C=3.3", 1000, 500, 400, Fraction(33, 10), "hann"),
        ("beta=0.45 C=3.7", 200, 100, 90, Fraction(37, 10), "hann"),
        ("beta=0.45 C=3.7", 1000, 500, 450, Fraction(37, 10), "hann"),
        ("beta=0.49 C=6.2", 200, 100, 98, Fraction(62, 10), "sin4"),
        ("beta=0.49 C=6.2", 1000, 500, 490, Fraction(62, 10), "sin4"),
        ("beta=0.499 C=8.9", 2000, 1000, 998, Fraction(89, 10), "sin4"),
    ]
    for label, n, M, k, C, winner in rows:
        d = Fraction(1, n + 1)
        L1 = (Fraction(1) - d) / M - d
        u_min = C * M * L1
        ub1 = k * b1_ub(u_min, d)
        ub2 = k * b2_ub(u_min, d)
        ub4 = k * b4_ub(u_min, d)
        ub_new = k * (hann_monotone_envelope_ub(u_min, d) if winner == "hann" else sin4_fourier_ub(u_min, d))
        assert ub1 > Fraction(1) and ub2 > Fraction(1) and ub4 > Fraction(1)
        assert ub_new < Fraction(1)
        print(
            f"  [PASS] n={n:4d} {label:16s}: Flat={float(ub1):.3f} B_2={float(ub2):.4f} "
            f"B_4={float(ub4):.4f} (all>1) -> {winner.upper()}={float(ub_new):.4f} (<1!)"
        )

    # 2B. Concrete sub-4x gap benchmark at n=100: WillsCore{1..55} + 45 fast >= 200 (gap 3.64x!)
    #     PR #75 B_2 (1.16) and B_4 (1.36) BOTH FAIL; Exact Hann Periodization CERTIFIES (<1)!
    n = 100
    d = Fraction(1, 101)
    V2b_core = list(range(1, 56))
    V2b_fast = [200 + j for j in range(40)] + [1009, 10007, 10**6 + 3, 10**12 + 39, 10**24 + 7]
    V2b = sorted(V2b_core + V2b_fast)
    assert len(V2b) == 100 and len(set(V2b)) == 100
    t_lo, t_hi = d, (Fraction(1) - d) / 55
    L1 = t_hi - t_lo
    assert verify_interval_safe_for_subset(V2b_core, t_lo, t_hi, d)
    ub2 = sum(b2_ub(L1 * v, d) for v in V2b_fast)
    ub4 = sum(b4_ub(L1 * v, d) for v in V2b_fast)
    ub_h = sum(hann_periodization_ub(L1 * v, d) for v in V2b_fast)
    assert ub2 > Fraction(1) and ub4 > Fraction(1) and ub_h < Fraction(1)
    print(
        f"  [PASS] Concrete Sub-4x Gap (Wills{{1..55}} + 45 fast >=200, gap 3.64x): "
        f"B_2={float(ub2):.4f} B_4={float(ub4):.4f} (>1) -> ExactHann={float(ub_h):.4f} (<1)"
    )
    benches.append({"name": "2B-Sub4xGap-3.64x", "V": V2b, "V_active": V2b_fast, "t_lo": t_lo, "t_hi": t_hi, "delta": d})
    return benches


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 — Two-Sided Modular Anchoring Breaking the 2x Scale-Gap Barrier!
# ---------------------------------------------------------------------------

def run_check_3() -> List[Dict]:
    print("=" * 78)
    print("CHECK 3: Theorem 3 — Two-Sided Modular Anchoring Breaking the 2x Gap Barrier")
    print("=" * 78)

    benches: List[Dict] = []

    # 3A. All-n Two-Sided J_2^pm (odd core up to ANY height M, even M >> n!)
    #     L_2^pm = (1 - 2*d) / M (2x wider than J_1 at alpha=0.50!)
    #     Breaks the 2x scale-gap barrier at BOTH beta=0.40 (C=1.66) AND beta=0.45 (C=1.86)!
    ts_rows = [
        ("beta=0.40 C=1.66 (<2x!)", 200, 80, Fraction(166, 100), "hann"),
        ("beta=0.45 C=1.86 (<2x!)", 200, 90, Fraction(186, 100), "hann"),
        ("beta=0.45 C=1.86 (<2x!)", 1000, 450, Fraction(186, 100), "hann"),
        ("beta=0.49 C=3.15", 1000, 490, Fraction(315, 100), "sin4"),
    ]
    for label, n, k, C, winner in ts_rows:
        d = Fraction(1, n + 1)
        # u_min = C * (1 - 2*d) independent of M (holds even for M = 10^9!)
        u_min = C * (Fraction(1) - 2 * d)
        ub1 = k * b1_ub(u_min, d)
        ub2 = k * b2_ub(u_min, d)
        ub4 = k * b4_ub(u_min, d)
        ub_new = k * (hann_monotone_envelope_ub(u_min, d) if winner == "hann" else sin4_fourier_ub(u_min, d))
        assert ub1 > Fraction(1) and ub2 > Fraction(1) and ub4 > Fraction(1)
        assert ub_new < Fraction(1)
        print(
            f"  [PASS] Two-Sided J_2^pm n={n:4d} {label:24s}: "
            f"B_2={float(ub2):.4f} B_4={float(ub4):.4f} (>1) -> {winner.upper()}={float(ub_new):.4f} (<1!)"
        )

    # 3B. Concrete High-Height Sub-2x Gap Benchmark (n=100, M_core = 1001 >> n, gap = 1.88x < 2!):
    #     55 odd speeds up to 1001 + 45 MIXED-PARITY arbitrary fast speeds >= 1880 (gap 1.88x!)
    n = 100
    d = Fraction(1, 101)
    V3b_core = [2 * j + 1 for j in range(54)] + [1001]  # 55 odd speeds, M_core = 1001 (10*n!)
    V3b_fast = [1880 + j for j in range(45)]            # 45 consecutive MIXED-PARITY speeds!
    V3b = sorted(V3b_core + V3b_fast)
    assert len(V3b) == 100 and len(set(V3b)) == 100

    ep, em = safe_clearances(V3b_core, 1, 2, d)
    t_lo, t_hi = Fraction(1, 2) - em, Fraction(1, 2) + ep
    L_ts = t_hi - t_lo
    assert L_ts == (Fraction(1) - 2 * d) / 1001
    assert verify_interval_safe_for_subset(V3b_core, t_lo, t_hi, d)

    ub2 = sum(b2_ub(L_ts * v, d) for v in V3b_fast)
    ub4 = sum(b4_ub(L_ts * v, d) for v in V3b_fast)
    ub_h = sum(hann_periodization_ub(L_ts * v, d) for v in V3b_fast)
    assert ub2 > Fraction(1) and ub4 > Fraction(1) and ub_h < Fraction(1)
    print(
        f"  [PASS] 3B High-Height Sub-2x Gap (M=1001=10n, 45 mixed >=1880, gap 1.88x<2!): "
        f"B_2={float(ub2):.4f} B_4={float(ub4):.4f} (>1) -> ExactHann={float(ub_h):.4f} (<1)"
    )
    benches.append({"name": "3B-TwoSided-q2-Gap1.88x", "V": V3b, "V_active": V3b_fast, "t_lo": t_lo, "t_hi": t_hi, "delta": d})

    # 3C. Concrete Two-Sided q=3 Benchmark with BOTH 1 and 2 in V (J_1 empty, M=119>n, gap 2.95x!):
    #     60 non-multiples of 3 up to M=119 (includes 1, 2, 4, 5, ..., 119!)
    #     + 40 arbitrary mixed-residue fast speeds >= 350 (includes multiples of 3!)
    V3c_core = [v for v in range(1, 120) if v % 3 != 0][:59] + [119]
    assert 1 in V3c_core and 2 in V3c_core and len(V3c_core) == 60
    # At q=3, a=1: v == 1 mod 3 has em=(1/3-d)/v, ep=(2/3-d)/v; v == 2 mod 3 has em=(2/3-d)/v, ep=(1/3-d)/v.
    # Here 119 == 2 mod 3 => ep=(1/3-d)/119; max 1 mod 3 is 88 => em=(1/3-d)/88!
    # So L_3^pm = (1/3-d)*(1/119 + 1/88) ~ 0.00639 => at v >= 350, u >= 2.24!
    V3c_fast = [350 + j for j in range(40)]
    V3c = sorted(V3c_core + V3c_fast)
    assert len(V3c) == 100 and len(set(V3c)) == 100
    ep3, em3 = safe_clearances(V3c_core, 1, 3, d)
    t_lo3, t_hi3 = Fraction(1, 3) - em3, Fraction(1, 3) + ep3
    L3 = t_hi3 - t_lo3
    assert verify_interval_safe_for_subset(V3c_core, t_lo3, t_hi3, d)
    ub2_3 = sum(b2_ub(L3 * v, d) for v in V3c_fast)
    ub4_3 = sum(b4_ub(L3 * v, d) for v in V3c_fast)
    ubh_3 = sum(hann_periodization_ub(L3 * v, d) for v in V3c_fast)
    assert ubh_3 < ub2_3 and ubh_3 < ub4_3 and ubh_3 < Fraction(1)
    print(
        f"  [PASS] 3C Two-Sided q=3 (1,2 in V, M=119>n, 40 fast >=350, gap 2.94x): "
        f"B_2={float(ub2_3):.4f} B_4={float(ub4_3):.4f} -> ExactHann={float(ubh_3):.4f} (<1)"
    )
    benches.append({"name": "3C-TwoSided-q3-Gap2.94x", "V": V3c, "V_active": V3c_fast, "t_lo": t_lo3, "t_hi": t_hi3, "delta": d})

    return benches


# ---------------------------------------------------------------------------
# Check 4: Multi-Modulus Blind Selector on All-Divisors-Hit & Dense Adversarial Sets
# ---------------------------------------------------------------------------

def run_check_4() -> List[Dict]:
    print("=" * 78)
    print("CHECK 4: Multi-Modulus Blind Selector on Zero-4x-Gap & All-Divisors-Hit Traps")
    print("=" * 78)

    benches: List[Dict] = []
    n = 100
    d = Fraction(1, 101)

    # 4A. Three-block dense set [1..40] U [101..130] U [250..279] (NO 4x gap anywhere, 60% > n!):
    #     Blind scan over q in [2..n] immediately spots R_47 = empty => exact discrete witness t = 1/47!
    V4a = list(range(1, 41)) + list(range(101, 131)) + list(range(250, 280))
    q_hit = next(q for q in range(2, n + 1) if all(v % q != 0 for v in V4a))
    assert q_hit == 47
    assert verify_lonely_witness(V4a, Fraction(1, q_hit), d)
    print(f"  [PASS] 4A 3-Block No-4x-Gap Trap: blind q-scan finds R_{q_hit}=empty -> EXACT witness t=1/{q_hit}!")

    # 4B. TRUE All-Divisors-Hit Sub-4x-Gap Trap:
    #     EVERY integer q in {2..100} divides >= 1 element of V (so ALL 99 discrete 1/q fail!),
    #     1 and 2 in V, height = 396 > 2n, and gap ratio is ONLY 3.64x (breaks PR #75 B_2 & B_4!):
    #     Build {1..55} + {4*q for q in 56..100? 4*56=224 -> gap 4.07x; use {200..220} + 3*q >= 201!}
    V4b_set = set(range(1, 56))
    for q in range(56, 101):
        if not any(v % q == 0 for v in V4b_set):
            # Pick smallest multiple of q that is >= 200 (gap >= 200/55 = 3.64x!)
            m = (200 + q - 1) // q
            V4b_set.add(m * q)
    x = 200
    while len(V4b_set) < 100:
        V4b_set.add(x)
        x += 1
    V4b = sorted(V4b_set)
    assert len(V4b) == 100
    for q in range(2, 101):
        assert any(v % q == 0 for v in V4b), f"Missing mult of {q}"
    assert V4b[55] == 200  # gap ratio = 200/55 = 3.636x (< 4x!)

    t_lo, t_hi = d, (Fraction(1) - d) / 55
    L1 = t_hi - t_lo
    V4b_fast = [v for v in V4b if v > 55]
    ub2 = sum(b2_ub(L1 * v, d) for v in V4b_fast)
    ub4 = sum(b4_ub(L1 * v, d) for v in V4b_fast)
    ub_h = sum(hann_periodization_ub(L1 * v, d) for v in V4b_fast)
    assert ub2 > Fraction(1) and ub4 > Fraction(1) and ub_h < Fraction(1)
    print(
        f"  [PASS] 4B All-99-Divisors-Hit Trap (max={max(V4b)}, gap=3.64x<4x): "
        f"B_2={float(ub2):.4f} B_4={float(ub4):.4f} (>1) -> ExactHann={float(ub_h):.4f} (<1!)"
    )
    benches.append({"name": "4B-All99DivsHit-3.64x", "V": V4b, "V_active": V4b_fast, "t_lo": t_lo, "t_hi": t_hi, "delta": d})

    return benches


# ---------------------------------------------------------------------------
# Check 5: Independent Constructive Pure-Fraction Lonely Witnesses
# ---------------------------------------------------------------------------

def run_check_5(benches: List[Dict]) -> None:
    print("=" * 78)
    print("CHECK 5: Independent Constructive Pure-Fraction Lonely-Time Witnesses")
    print("=" * 78)

    for b in benches:
        t_star = find_lonely_witness_in_interval(b["V"], b["V_active"], b["t_lo"], b["t_hi"], b["delta"])
        assert t_star is not None
        assert b["t_lo"] <= t_star <= b["t_hi"]
        gap = min_gap_exact(b["V"], t_star)
        assert gap >= b["delta"]
        print(
            f"  [PASS] {b['name']:24s} | witness den_digits={len(str(t_star.denominator)):<3d} | "
            f"min||v*t*||={float(gap):.6f} >= {float(b['delta']):.6f} (1/{len(b['V'])+1})"
        )


# ---------------------------------------------------------------------------
# Check 6: Honest Boundaries
# ---------------------------------------------------------------------------

def run_check_6() -> None:
    print("=" * 78)
    print("CHECK 6: Honest Boundaries (Hann Non-Monotonicity, 3.05x Dense All-Div Trap, u<1)")
    print("=" * 78)

    d = Fraction(1, 101)

    # 6A. Hann Periodization non-monotonicity: at u = 2, H(2) == 2*d exactly,
    #     while at u = 2.4 = 12/5, H(12/5) > 2.097*d (exceeding beta=0.49 budget 2.041*d)!
    h2 = hann_periodization_ub(Fraction(2), d)
    h24 = hann_periodization_ub(Fraction(12, 5), d)
    assert h2 == 2 * d
    assert h24 > Fraction(2097, 1000) * d
    print(
        f"  [PASS] 6A Hann non-monotonicity: H(2)={float(h2/d):.4f}*d == 2*d, "
        f"bump H(2.4)={float(h24/d):.4f}*d (> 2.041*d budget at beta=0.49; needs u>=3)"
    )

    # 6B. Sub-3.2x All-Divisors-Hit Trap (gap = 3.05x, ALL 99 divisors q in 2..100 hit):
    #     Even Exact Hann Periodization on J_1(55) gives 1.062 > 1 (misses by 6%!),
    #     documenting the exact remaining quantitative gap between 3.05x and 3.64x!
    V6b_set = set(range(1, 56))
    for q in range(56, 101):
        if not any(v % q == 0 for v in V6b_set):
            V6b_set.add(3 * q)
    x = 169
    while len(V6b_set) < 100:
        V6b_set.add(x)
        x += 1
    V6b = sorted(V6b_set)
    L1 = (Fraction(1) - d) / 55 - d
    V6b_fast = [v for v in V6b if v > 55]
    ub_h_6b = sum(hann_periodization_ub(L1 * v, d) for v in V6b_fast)
    assert ub_h_6b > Fraction(1)
    # Yet constructive check inside J_1(55) confirms a lonely time DOES exist there!
    t_6b = find_lonely_witness_in_interval(V6b, V6b_fast, d, (Fraction(1) - d) / 55, d)
    assert t_6b is not None
    print(
        f"  [PASS] 6B Sub-3.2x All-99-Divisors-Hit Trap (gap=3.05x): ExactHann={float(ub_h_6b):.4f} (>1, misses by 6%), "
        f"yet constructive lonely witness exists inside J_1(55) (min||v*t*||={float(min_gap_exact(V6b, t_6b)):.5f})"
    )

    # 6C. Sub-unit u < 1: Hann Fourier UB is vacuous (= 1) for u <= 1 (pole at xi = 1),
    #     and for u = 0.5, actual worst-case Hann mass exceeds 4*d (approaches 2*w(1/2)*d/u = 8*d!).
    lo_05, hi_05 = exact_cosine_window_interval(Fraction(1, 4), Fraction(1, 2), d, Fraction(1))
    # At phi=1/4, u=1/2: phi + u*x = 1/4 + x/2 spans [1/4, 3/4] (no integer! wait use phi = 3/4 so 3/4 + x/2 hits 1 at x=1/2!)
    lo_hit, hi_hit = exact_cosine_window_interval(Fraction(3, 4), Fraction(1, 2), d, Fraction(1))
    assert lo_hit > 7 * d  # ~ 8*d!
    print(
        f"  [PASS] 6C Sub-unit u=0.5 worst-case Hann mass = {float(lo_hit/d):.2f}*d (~8*d); "
        f"Fourier bounds require u > 1 (Hann) and u > 2 (Sin^4)"
    )


def main() -> None:
    t0 = time.monotonic()
    run_check_1()
    b2 = run_check_2()
    b3 = run_check_3()
    b4 = run_check_4()
    run_check_5(b2 + b3 + b4)
    run_check_6()
    elapsed = time.monotonic() - t0
    print("=" * 78)
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, zero floats in math) in {elapsed:.2f}s")
    print("=" * 78)


if __name__ == "__main__":
    main()
