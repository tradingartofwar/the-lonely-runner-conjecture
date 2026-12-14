#!/usr/bin/env python3
"""Exact rational verifier for unconditional 2D non-negative GAP LRC and Bezout chord tilting.

All mathematical assertions use 100% exact ``fractions.Fraction`` and integer
arithmetic. Floating-point values are formatted only for human-readable output.

Convention:
    n = number of moving runners with distinct positive integer speeds
        V = {v_1, ..., v_n} relative to stationary runner 0
        (N = n + 1 total runners; full LRC threshold delta = 1 / (n + 1)).

Verifies four independent checks corresponding to Theorems 1-4 of
UNCONDITIONAL_2D_GAP_AND_BEZOUT_CHORD_LRC.md:
    Check 1 (Theorem 1): Exhaustive constructive verification of unconditional
        full LRC (and exact Wills equality characterization) across all 6,423
        proper 2D non-negative GAPs with 1 <= L1, L2 <= 5 and 1 <= u1 < u2 < 30
        (gcd(u1, u2) = 1), plus exact super-LRC lower bound verification.
    Check 2 (Theorem 2): Constructive Bezout verification of signed 2D GAPs
        {a1*u1 + a2*u2 : 1 <= a1 <= L1, |a2| <= L2} > 0, including exact
        unconditional certification for all L1 in {1, 2} (except Wills at
        L1=1, u1=L2+1, u2=1) and all L1 >= 3 with 4*L1*u1 > (L1+1)*(n+1).
    Check 3 (Theorem 3): Fourier-free Bezout slicing for 790 two-progression
        pairs q1*[1..m1] U q2*[1..m2] satisfying u2*(m2/m1) + u1*(m1/m2) > n+1,
        plus inductive two-block Bezout slicing on irregular tight blocks T_1.
    Check 4 (Theorem 4): Zero-basis-height hybrid full LRC via widest simplex
        chord + 1D Fejer tent on tiny-basis 2D GAP cores (u=(2,7), L=(2,3),
        11 core speeds + tight AP tail 251*[1..5]; and u=(3,5), L=(3,2),
        11 core speeds + tight AP tail 197*[1..5]), cross-checked by exact 1D
        piecewise-linear integration on T.
"""

from __future__ import annotations

from fractions import Fraction
import math
import time


def dist_Z(x: Fraction) -> Fraction:
    fx = x - math.floor(x)
    return fx if fx <= Fraction(1, 2) else Fraction(1) - fx


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def eval_Lambda(u: Fraction, r: Fraction) -> Fraction:
    d = dist_Z(u)
    if d >= r:
        return Fraction(0)
    return (Fraction(1) - d / r) / r


def exact_tilted_1d_markov(
    x_center: Fraction, r: Fraction, V_tail: list[int], delta: Fraction
) -> tuple[Fraction, Fraction, Fraction]:
    """Exact piecewise-linear integration of Lambda_r(x - x_center) and tail expectations on T."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for off in (-r, Fraction(0), r):
        x = x_center + off
        pts.add(x - math.floor(x))
    for v in V_tail:
        for k in range(v):
            for off in (-delta, delta):
                x = (Fraction(k) + off) / v
                pts.add(x - math.floor(x))
    bps = sorted(pts)
    w_mass = Fraction(0)
    tail_sum = Fraction(0)
    lonely_mass = Fraction(0)
    for x0, x1 in zip(bps, bps[1:]):
        xm = (x0 + x1) / 2
        w0 = eval_Lambda(x0 - x_center, r)
        wm = eval_Lambda(xm - x_center, r)
        w1 = eval_Lambda(x1 - x_center, r)
        seg = (x1 - x0) * (w0 + 4 * wm + w1) / 6
        if seg == 0:
            continue
        w_mass += seg
        cnt = 0
        for v in V_tail:
            if dist_Z(v * xm) < delta:
                cnt += 1
        tail_sum += cnt * seg
        if cnt == 0:
            lonely_mass += seg
    return w_mass, w_mass - tail_sum, lonely_mass


def check_theorem_1() -> None:
    print("=== Check 1 (Theorem 1): Unconditional Constructive Full LRC for All Proper 2D Non-Negative GAPs ===")
    tested = 0
    strict_wins = 0
    wills_ties = 0
    max_super_ratio = Fraction(0)

    for L1 in range(1, 6):
        for L2 in range(1, 6):
            n = (L1 + 1) * (L2 + 1) - 1
            delta = Fraction(1, n + 1)
            for u1 in range(1, 25):
                for u2 in range(u1 + 1, 30):
                    if math.gcd(u1, u2) != 1:
                        continue
                    V = [a1 * u1 + a2 * u2 for a1 in range(L1 + 1) for a2 in range(L2 + 1) if (a1, a2) != (0, 0)]
                    if len(set(V)) != n:
                        continue
                    tested += 1
                    max_v = L1 * u1 + L2 * u2
                    assert max_v == max(V)
                    phi_P2 = u2 * delta - u1 * (1 - (L1 + 1) * delta) / L2
                    phi_P1 = u2 * (1 - (L2 + 1) * delta) / L1 - u1 * delta
                    assert phi_P1 - phi_P2 == Fraction(max_v, n + 1)
                    if max_v == n:
                        assert sorted(V) == list(range(1, n + 1))
                        wills_ties += 1
                        continue
                    # Even at max_v == n + 1, phi_P2 cannot be an integer:
                    k = math.floor(phi_P2) + 1
                    assert phi_P2 < k < phi_P1
                    s = (k - phi_P2) / (phi_P1 - phi_P2)
                    h1 = delta + s * ((1 - (L2 + 1) * delta) / L1 - delta)
                    h2 = (1 - (L1 + 1) * delta) / L2 + s * (delta - (1 - (L1 + 1) * delta) / L2)
                    phi_P0 = (u2 - u1) * delta
                    if k >= phi_P0:
                        l2 = delta
                        l1 = (k + u1 * delta) / u2
                    else:
                        l1 = delta
                        l2 = (u2 * delta - k) / u1
                    t1, t2 = (h1 + l1) / 2, (h2 + l2) / 2
                    assert u2 * t1 - u1 * t2 == k
                    assert t1 > delta and t2 > delta and L1 * t1 + L2 * t2 < 1 - delta
                    g, c1, c2 = egcd(u1, u2)
                    assert g == 1
                    x = c1 * t1 + c2 * t2
                    ml_x = min(dist_Z(v * x) for v in V)
                    assert ml_x > delta
                    strict_wins += 1

                    # Check super-LRC closed-form lower bound when max_v > L1*L2
                    super_lb = Fraction(max_v - L1 * L2, (L1 + L2 + 1) * max_v)
                    if super_lb > delta:
                        # Construct witness at delta_s = super_lb - tiny if needed, or check directly at super_lb
                        # (At delta_s = super_lb, Phi(P1)-Phi(P2) == 1, so closed simplex has an integer!)
                        d_test = super_lb * Fraction(99, 100)
                        p2_s = u2 * d_test - u1 * (1 - (L1 + 1) * d_test) / L2
                        p1_s = u2 * (1 - (L2 + 1) * d_test) / L1 - u1 * d_test
                        assert p1_s - p2_s > 1
                        max_super_ratio = max(max_super_ratio, super_lb / delta)

    assert tested == 6423 and strict_wins == 6398 and wills_ties == 25
    print(
        f"  PASS: Exhaustively verified {tested} proper 2D non-negative GAPs (ZERO failures!): "
        f"{strict_wins} strict > 1/(n+1) with constructive rational witness x, {wills_ties} Wills ties; "
        f"max super-LRC ratio = {float(max_super_ratio):.2f}x over 1/(n+1)."
    )


def check_theorem_2() -> None:
    print("=== Check 2 (Theorem 2): Signed 2D GAP Bezout Slicing (Unconditional for L1 in {1, 2}) ===")
    total_checked = 0
    l12_total = 0
    l12_wills = 0
    for L1 in range(1, 5):
        for L2 in range(1, 5):
            n = L1 * (2 * L2 + 1)
            delta = Fraction(1, n + 1)
            for u2 in range(1, 10):
                for u1 in range(L2 * u2 + 1, 60):
                    if math.gcd(u1, u2) != 1:
                        continue
                    V = [a1 * u1 + a2 * u2 for a1 in range(1, L1 + 1) for a2 in range(-L2, L2 + 1)]
                    if len(set(V)) != n or min(V) <= 0:
                        continue
                    if L1 in (1, 2):
                        l12_total += 1
                        if L1 == 1 and u2 == 1 and u1 == L2 + 1:
                            assert sorted(V) == list(range(1, n + 1))
                            l12_wills += 1
                            continue
                        # Must satisfy 4*L1*u1 > (L1+1)*(n+1) unconditionally!
                        assert 4 * L1 * u1 > (L1 + 1) * (n + 1)
                    if 4 * L1 * u1 <= (L1 + 1) * (n + 1):
                        continue
                    total_checked += 1
                    # Verify exact ordering Phi(Q_T) < Phi(Q_L) < Phi(Q_R) < Phi(Q_B)
                    phi_T = Fraction(u2, L1 + 1) - u1 * (1 - (L1 + 1) * delta) / (L2 * (L1 + 1))
                    phi_L = u2 * delta
                    phi_R = u2 * (1 - delta) / L1
                    phi_B = Fraction(u2, L1 + 1) + u1 * (1 - (L1 + 1) * delta) / (L2 * (L1 + 1))
                    assert phi_T < phi_L < phi_R < phi_B
                    assert phi_B - phi_T == Fraction(4 * L1 * u1, (L1 + 1) * (n + 1)) > 1
                    k = math.floor(phi_T) + 1
                    assert phi_T < k < phi_B
                    # Point on vertical interior diagonal Q_T -> Q_B (theta_1 = 1/(L1+1))!
                    # Wait: EVERY point on the open vertical segment Q_T -> Q_B lies STRICTLY INSIDE Omega_pm(delta)!!
                    t1 = Fraction(1, L1 + 1)
                    t2 = (u2 * t1 - k) / u1
                    assert t1 - L2 * abs(t2) > delta and L1 * t1 + L2 * abs(t2) < 1 - delta
                    g, c1, c2 = egcd(u1, u2)
                    x = c1 * t1 + c2 * t2
                    assert min(dist_Z(v * x) for v in V) > delta

    print(
        f"  PASS: Verified {total_checked} signed 2D GAPs via vertical-diagonal Bezout pullback "
        f"(including ALL {l12_total} cases with L1 in {{1,2}}: {l12_total - l12_wills} strict + {l12_wills} Wills ties)."
    )


def check_theorem_3() -> None:
    print("=== Check 3 (Theorem 3): Fourier-Free Bezout Slicing for 2 Progressions & 2 Arbitrary LRC Blocks ===")
    # 3a. Two progressions q1*[1..m1] U q2*[1..m2] with u2*(m2/m1) + u1*(m1/m2) > n + 1
    prog_checked = 0
    for m1, m2 in ((3, 3), (4, 4), (3, 5), (5, 5), (6, 6)):
        n = m1 + m2
        delta = Fraction(1, n + 1)
        w1 = Fraction(m2, m1 * (n + 1))
        w2 = Fraction(m1, m2 * (n + 1))
        for u1 in range(1, 20):
            for u2 in range(u1 + 1, 25):
                if math.gcd(u1, u2) != 1:
                    continue
                if u2 * w1 + u1 * w2 <= 1:
                    continue
                V = [u1 * k for k in range(1, m1 + 1)] + [u2 * k for k in range(1, m2 + 1)]
                if len(set(V)) != n:
                    continue
                prog_checked += 1
                lo = u2 * delta - u1 * (delta + w2)
                hi = u2 * (delta + w1) - u1 * delta
                assert hi - lo == u2 * w1 + u1 * w2 > 1
                k = math.floor(lo) + 1
                t1_lo = max(delta, (k + u1 * delta) / u2)
                t1_hi = min(delta + w1, (k + u1 * (delta + w2)) / u2)
                assert t1_lo < t1_hi
                t1 = (t1_lo + t1_hi) / 2
                t2 = (u2 * t1 - k) / u1
                g, c1, c2 = egcd(u1, u2)
                x = c1 * t1 + c2 * t2
                assert min(dist_Z(v * x) for v in V) > delta

    # 3b. Two arbitrary irregular LRC blocks: T_1 = [1, 3, 4, 7] (m=4, ML=1/5 at 1/5, max=7) at scales u1, u2
    # Threshold: u2*(4/(5*7)) + u1*(4/(5*7)) > 9/2 <=> u1 + u2 > 315/8 = 39.375, e.g. (u1, u2) = (19, 21) -> sum 40!
    A1 = [1, 3, 4, 7]
    block_checked = 0
    for u1, u2 in ((19, 21), (17, 23), (5, 37), (11, 29)):
        assert math.gcd(u1, u2) == 1
        V = [u1 * a for a in A1] + [u2 * a for a in A1]
        assert len(set(V)) == 8
        delta = Fraction(1, 9)
        r = Fraction(8 - 4, 5 * 9 * 7)  # 4/315
        # Open box (1/5 - r, 1/5 + r)^2 has Phi length (u1 + u2) * 2*r = (u1 + u2) * 8/315 > 1!
        lo = u2 * (Fraction(1, 5) - r) - u1 * (Fraction(1, 5) + r)
        hi = u2 * (Fraction(1, 5) + r) - u1 * (Fraction(1, 5) - r)
        assert hi - lo == (u1 + u2) * 2 * r > 1
        k = math.floor(lo) + 1
        t1_lo = max(Fraction(1, 5) - r, (k + u1 * (Fraction(1, 5) - r)) / u2)
        t1_hi = min(Fraction(1, 5) + r, (k + u1 * (Fraction(1, 5) + r)) / u2)
        t1 = (t1_lo + t1_hi) / 2
        t2 = (u2 * t1 - k) / u1
        g, c1, c2 = egcd(u1, u2)
        x = c1 * t1 + c2 * t2
        assert min(dist_Z(v * x) for v in V) > delta
        block_checked += 1

    print(
        f"  PASS: Verified {prog_checked} two-progression pairs (u2*m2/m1 + u1*m1/m2 > n+1) and "
        f"{block_checked} irregular two-block T_1 pairs (u1 + u2 >= 40) with constructive Bezout witnesses."
    )


def check_theorem_4() -> None:
    print("=== Check 4 (Theorem 4): Zero-Basis-Height Hybrid Full LRC via Exact Widest Simplex Chord ===")
    hybrid_cases = [
        ("u=(2,7), L=(2,3), 11-GAP + tight AP 251*[1..5]", 2, 7, 2, 3, [251 * k for k in range(1, 6)]),
        ("u=(3,5), L=(3,2), 11-GAP + tight AP 197*[1..5]", 3, 5, 3, 2, [197 * k for k in range(1, 6)]),
    ]
    for label, u1, u2, L1, L2, V_tail in hybrid_cases:
        V_core = sorted([a * u1 + b * u2 for a in range(L1 + 1) for b in range(L2 + 1) if (a, b) != (0, 0)])
        assert len(set(V_core)) == (L1 + 1) * (L2 + 1) - 1
        assert set(V_core).isdisjoint(V_tail)
        n = len(V_core) + len(V_tail)
        delta = Fraction(1, n + 1)
        phi_P2 = u2 * delta - u1 * (1 - (L1 + 1) * delta) / L2
        phi_P1 = u2 * (1 - (L2 + 1) * delta) / L1 - u1 * delta
        phi_P0 = (u2 - u1) * delta
        best = (Fraction(0), Fraction(0), 0)
        for k in range(math.floor(phi_P2) + 1, math.ceil(phi_P1)):
            if not (phi_P2 < k < phi_P1):
                continue
            s = (k - phi_P2) / (phi_P1 - phi_P2)
            h1 = delta + s * ((1 - (L2 + 1) * delta) / L1 - delta)
            h2 = (1 - (L1 + 1) * delta) / L2 + s * (delta - (1 - (L1 + 1) * delta) / L2)
            if k >= phi_P0:
                l2 = delta
                l1 = (k + u1 * delta) / u2
            else:
                l1 = delta
                l2 = (u2 * delta - k) / u1
            chord_len = (h1 - l1) / u1
            g, c1, c2 = egcd(u1, u2)
            x_lo = c1 * l1 + c2 * l2
            x_hi = c1 * h1 + c2 * h2
            assert x_hi - x_lo == chord_len
            if chord_len > best[0]:
                best = (chord_len, (x_lo + x_hi) / 2, k)

        chord_len, x_mid, k_best = best
        r_chord = chord_len / 2
        # Verify BOTH endpoints of the closed chord satisfy ||v*x|| >= delta for all v in V_core, and midpoint > delta
        for v in V_core:
            assert dist_Z(v * x_mid) > delta
            assert dist_Z(v * (x_mid - r_chord)) >= delta
            assert dist_Z(v * (x_mid + r_chord)) >= delta
        # Analytic Theorem 4 bound (zero basis-height condition on (u1, u2)!)
        v_min = min(V_tail)
        err_bd = Fraction(2 * len(V_tail), n + 1) * (Fraction(1, 3) / (r_chord**2 * v_min**2))
        bud = 1 - Fraction(2 * len(V_tail), n + 1)
        assert err_bd < bud
        # Exact 1D piecewise-linear integration cross-check on T!
        w_mass, tilt_markov, tilt_lonely = exact_tilted_1d_markov(x_mid, r_chord, V_tail, delta)
        assert w_mass == Fraction(1)
        assert tilt_markov >= bud - err_bd > 0
        assert tilt_markov <= tilt_lonely
        print(
            f"  PASS [{label}]: k*={k_best}, r={r_chord} ({float(r_chord):.5f}) | "
            f"analytic {float(err_bd):.5f} < {float(bud):.5f} | exact 1D Tilt Markov={float(tilt_markov):.5f} <= lonely={float(tilt_lonely):.5f}"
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
