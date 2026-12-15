#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #48:
The 4-Line GCD-Farey Stripped-Multiplicity Theorem, Universal Exactness of
Higher-Order Stripped Dilation (D'_{2d+2}^strip), Divisor-Set Multiplicity
Collapse, and Conquest of PR #41's Slow-Fast Walls at Full LRC d0 = 1/(n+1).

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import math
import random
import time
from fractions import Fraction
from itertools import combinations


def exact_stripped_centers(V: list[int]) -> list[tuple[Fraction, int, int]]:
    """Return sorted list of surviving stripped intervals (center c = a/q, q, m_q)
    where m_q = min { v in V : q | v }.
    """
    centers: dict[tuple[int, int], int] = {}
    for v in sorted(V):
        for k in range(v):
            g = math.gcd(k, v)
            key = (k // g, v // g)
            if key not in centers:
                centers[key] = v
    return sorted((Fraction(a, q), q, m_q) for (a, q), m_q in centers.items())


def intervals_from_centers(pts: list[tuple[Fraction, int, int]], d: Fraction) -> list[tuple[Fraction, Fraction]]:
    ivs: list[tuple[Fraction, Fraction]] = []
    for c, _, m_q in pts:
        r = d / m_q
        lo, hi = c - r, c + r
        if lo < 0:
            ivs.append((Fraction(0), hi))
            ivs.append((lo + 1, Fraction(1)))
        elif hi > 1:
            ivs.append((lo, Fraction(1)))
            ivs.append((Fraction(0), hi - 1))
        else:
            ivs.append((lo, hi))
    return ivs


def raw_intervals(V: list[int], d: Fraction) -> list[tuple[Fraction, Fraction]]:
    ivs: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = d / v
        for k in range(v):
            c = Fraction(k, v)
            lo, hi = c - r, c + r
            if lo < 0:
                ivs.append((Fraction(0), hi))
                ivs.append((lo + 1, Fraction(1)))
            elif hi > 1:
                ivs.append((lo, Fraction(1)))
                ivs.append((Fraction(0), hi - 1))
            else:
                ivs.append((lo, hi))
    return ivs


def exact_histogram(ivs: list[tuple[Fraction, Fraction]]) -> dict[int, Fraction]:
    events: list[tuple[Fraction, int]] = []
    for lo, hi in ivs:
        if hi > lo:
            events.append((lo, 1))
            events.append((hi, -1))
    events.sort()
    hist: dict[int, Fraction] = {}
    cur = 0
    prev = Fraction(0)
    idx = 0
    E = len(events)
    while idx < E:
        x = events[idx][0]
        if x > prev:
            hist[cur] = hist.get(cur, Fraction(0)) + (x - prev)
            prev = x
        while idx < E and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
    if prev < 1:
        hist[cur] = hist.get(cur, Fraction(0)) + (Fraction(1) - prev)
    return hist


def psi_alt(a: int, deg: int) -> int:
    s = 0
    for m in range(2, min(deg, a) + 1):
        term = math.comb(a, m)
        s += term if (m % 2 == 0) else -term
    return s


def exact_D_primes(V: list[int], d0: Fraction, stripped: bool = True, degs: tuple[int, ...] = (2, 4, 6, 8)) -> tuple[Fraction, Fraction, dict[int, Fraction], int]:
    """Provably exact pure-Fraction right-derivative D'_{2d+2}(V; d0) using
    collision-free exact eps = 1 / (10 * max(V)^2 * den(d0)).
    """
    vmax = max(V)
    eps = Fraction(1, 10 * vmax * vmax * d0.denominator)
    d1 = d0 * (1 + eps)
    if stripped:
        pts = exact_stripped_centers(V)
        h0 = exact_histogram(intervals_from_centers(pts, d0))
        h1 = exact_histogram(intervals_from_centers(pts, d1))
    else:
        h0 = exact_histogram(raw_intervals(V, d0))
        h1 = exact_histogram(raw_intervals(V, d1))
    g0 = h0.get(0, Fraction(0))
    g1 = h1.get(0, Fraction(0))
    ap = ((1 + eps) * g0 - g1) / eps  # exact g_V(d0) - d0 * g_V'(d0^+)
    res: dict[int, Fraction] = {}
    for deg in degs:
        e0 = sum((w * psi_alt(a, deg) for a, w in h0.items() if a >= 2), Fraction(0))
        e1 = sum((w * psi_alt(a, deg) for a, w in h1.items() if a >= 2), Fraction(0))
        res[deg] = Fraction(1) - (e1 - (1 + eps) * e0) / eps
    max_mult = max(h0.keys())
    return g0, ap, res, max_mult


def check_1_gcd_farey_stripped_multiplicity_theorem() -> None:
    print("[Check 1] Theorem 1: 4-Line GCD-Farey Stripped-Multiplicity Theorem & Collision-Free eps Countercheck")
    test_sets = [
        ("Wills {1..12}", list(range(1, 13))),
        ("Almost-Wills {1..13}\\{7}", [k for k in range(1, 14) if k != 7]),
        ("Divisors of 120 (n=16)", [d for d in range(1, 121) if 120 % d == 0]),
        ("2-Layer {1..6}U17*{1..6}", list(range(1, 7)) + [17 * k for k in range(1, 7)]),
        ("Slow-Fast {1..6}U{101..106}", list(range(1, 7)) + list(range(101, 107))),
        ("First 12 primes", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]),
    ]
    total_intervals_checked = 0
    for name, V in test_sets:
        n = len(V)
        d0 = Fraction(1, n + 1)
        pts = exact_stripped_centers(V)
        # Sweep active intervals with center metadata to verify Theorem 1 on EVERY elementary sub-interval!
        events: list[tuple[Fraction, int, int]] = []
        for idx_c, (c, q, m_q) in enumerate(pts):
            r = d0 / m_q
            lo, hi = c - r, c + r
            if lo < 0:
                events.append((Fraction(0), 1, idx_c))
                events.append((hi, -1, idx_c))
                events.append((lo + 1, 1, idx_c))
                events.append((Fraction(1), -1, idx_c))
            elif hi > 1:
                events.append((lo, 1, idx_c))
                events.append((Fraction(1), -1, idx_c))
                events.append((Fraction(0), 1, idx_c))
                events.append((hi - 1, -1, idx_c))
            else:
                events.append((lo, 1, idx_c))
                events.append((hi, -1, idx_c))
        events.sort()
        active: set[int] = set()
        prev = Fraction(0)
        idx = 0
        E = len(events)
        max_M = 0
        while idx < E:
            x = events[idx][0]
            if x > prev and active:
                t_mid = (prev + x) / 2
                M_val = len(active)
                max_M = max(max_M, M_val)
                high_q = sum(1 for ic in active if pts[ic][1] >= Fraction(1) / d0)
                # Global multiplicity ceiling: M_d(t) <= 2 + #{q >= 1/d covering t}
                assert M_val <= 2 + high_q, f"Ceiling failed on {name} at t={t_mid}: M={M_val}, high_q={high_q}"
                # If M_val >= 3, order active centers around t_mid on a short arc and verify triple GCD-Farey law!
                if M_val >= 3:
                    # Signed displacement c - t_mid in (-1/2, 1/2)
                    ordered = []
                    for ic in active:
                        c, q, _ = pts[ic]
                        disp = c - t_mid
                        if disp > Fraction(1, 2):
                            disp -= 1
                        elif disp < Fraction(-1, 2):
                            disp += 1
                        ordered.append((disp, q))
                    ordered.sort()
                    q1 = ordered[0][1]
                    qk = ordered[-1][1]
                    for _, qj in ordered[1:-1]:
                        gmin = min(math.gcd(q1, qj), math.gcd(qj, qk))
                        assert Fraction(qj, gmin) >= Fraction(1) / d0
                total_intervals_checked += 1
                prev = x
            while idx < E and events[idx][0] == x:
                _, delta, ic = events[idx]
                if delta == 1:
                    active.add(ic)
                else:
                    active.discard(ic)
                idx += 1
        print(f"  {name:27s}: Theorem 1 verified on every sub-interval (max M={max_M}).")

    # Countercheck collision-free eps vs eps/2 on Slow-Fast {1..6}U{101..106}
    V_sf = list(range(1, 7)) + list(range(101, 107))
    d0 = Fraction(1, 13)
    pts_sf = exact_stripped_centers(V_sf)
    eps1 = Fraction(1, 10 * max(V_sf) ** 2 * d0.denominator)
    eps2 = eps1 / 2
    h0 = exact_histogram(intervals_from_centers(pts_sf, d0))
    h1 = exact_histogram(intervals_from_centers(pts_sf, d0 * (1 + eps1)))
    h2 = exact_histogram(intervals_from_centers(pts_sf, d0 * (1 + eps2)))
    for deg in (2, 4, 6):
        e0 = sum((w * psi_alt(a, deg) for a, w in h0.items() if a >= 2), Fraction(0))
        e1 = sum((w * psi_alt(a, deg) for a, w in h1.items() if a >= 2), Fraction(0))
        e2 = sum((w * psi_alt(a, deg) for a, w in h2.items() if a >= 2), Fraction(0))
        assert (e1 - (1 + eps1) * e0) / eps1 == (e2 - (1 + eps2) * e0) / eps2
    print(f"  PASS: Checked {total_intervals_checked} active sub-intervals & exact eps vs eps/2 invariance.")


def check_2_exactness_wills_almost_wills_and_bounded_sets() -> None:
    print("[Check 2] Theorem 2: Exactness on Wills, Disjoint-Layer Boxes, Almost-Wills, & Exhaustive C(9,6) U C(10,7)")
    # 1) Wills {1..n} (n=3..12): max M <= 2 and even D'_2^strip is 100% EXACT!
    for n in range(3, 13):
        V = list(range(1, n + 1))
        g0, ap, res, maxM = exact_D_primes(V, Fraction(1, n + 1), stripped=True, degs=(2, 4))
        assert maxM <= 2 and res[2] == ap and res[4] == ap and g0 == 0 and ap == 0
    # 2) Disjoint-layer rational boxes {1..k} U p*{1..k}: max M == 2 and D'_2^strip is 100% EXACT!
    for k, p in [(4, 11), (5, 13), (6, 17)]:
        V = list(range(1, k + 1)) + [p * j for j in range(1, k + 1)]
        g0, ap, res, maxM = exact_D_primes(V, Fraction(1, 2 * k + 1), stripped=True, degs=(2, 4))
        assert maxM <= 2 and res[2] == ap and res[2] > 0
    # 3) Almost-Wills {1..n+1}\{r}: ALL n=3..11 plus n=15, 20 => D'_4^strip 100% EXACT!
    aw_count = 0
    for n in range(3, 12):
        for r in range(1, n + 2):
            V = [x for x in range(1, n + 2) if x != r]
            g0, ap, res, maxM = exact_D_primes(V, Fraction(1, n + 1), stripped=True, degs=(4,))
            assert maxM <= 3 and res[4] == ap and res[4] >= 0
            aw_count += 1
    for n in [15, 20]:
        for r in [2, n // 2, n]:
            V = [x for x in range(1, n + 2) if x != r]
            g0, ap, res, maxM = exact_D_primes(V, Fraction(1, n + 1), stripped=True, degs=(4,))
            assert maxM <= 3 and res[4] == ap and res[4] > 0
            aw_count += 1
    # 4) Exhaustive C(9,6)=84 and C(10,7)=120 => D'_4^strip 100% EXACT on ALL 204/204!
    ex_cnt = 0
    for N_max, n in [(9, 6), (10, 7)]:
        for comb in combinations(range(1, N_max + 1), n):
            V = list(comb)
            g0, ap, res, maxM = exact_D_primes(V, Fraction(1, n + 1), stripped=True, degs=(4,))
            assert maxM <= 4 and res[4] == ap and res[4] >= 0
            ex_cnt += 1
    print(f"  PASS: Wills(3..12) & 3 Disjoint-Layer boxes (D2'_strip EXACT, maxM<=2); {aw_count} Almost-Wills & {ex_cnt}/204 C(9,6)UC(10,7) (D4'_strip 100% EXACT!).")


def check_3_divisor_set_multiplicity_collapse() -> None:
    print("[Check 3] Theorem 3a: Divisor-Set Multiplicity Collapse at Full LRC d0 = 1/(n+1)")
    for N in [60, 120, 240, 360, 720, 840, 1260]:
        V = [d for d in range(1, N + 1) if N % d == 0]
        n = len(V)
        d0 = Fraction(1, n + 1)
        g0, ap, stp, maxM = exact_D_primes(V, d0, stripped=True, degs=(2, 4, 6))
        assert maxM <= 3, f"Expected maxM <= 3 on Div({N}), got {maxM}"
        assert stp[4] == ap and stp[6] == ap and stp[4] > Fraction(1, 2)
        if N <= 360:
            assert maxM <= 2 and stp[2] == ap
        # Also verify raw failure on Div(720) & Div(1260)
        extra = ""
        if N in (720, 1260):
            _, _, raw, maxN = exact_D_primes(V, d0, stripped=False, degs=(4, 6))
            assert raw[6] < 0
            extra = f" | RAW D6'={float(raw[6]):+.4f} (FAIL!)"
        print(f"  Div({N:4d}) (n={n:2d}): maxN={n:2d} -> maxM={maxM} | STRIP D2'={float(stp[2]):+.4f}, D4'={float(stp[4]):+.4f} == AP (EXACT!){extra}")


def check_4_conquest_of_slow_fast_walls() -> None:
    print("[Check 4] Theorem 3b: Conquest of PR #41's Slow-Fast Walls at Full LRC d0 = 1/(n+1)")
    cases = [
        ("Slow-Fast {1..6}U{101..106}", list(range(1, 7)) + list(range(101, 107)), 4),
        ("Slow-Fast {1..7}U{101..107}", list(range(1, 8)) + list(range(101, 108)), 4),
        ("Slow-Fast {1..8}U{101..108}", list(range(1, 9)) + list(range(101, 109)), 6),
        ("Slow-Fast {1..6}U{201..206}", list(range(1, 7)) + list(range(201, 207)), 4),
        ("3-Cluster {1..4}U{31..34}U{211..214}", [1, 2, 3, 4, 31, 32, 33, 34, 211, 212, 213, 214], 4),
    ]
    for name, V, win_deg in cases:
        n = len(V)
        d0 = Fraction(1, n + 1)
        g0, ap, raw, maxN = exact_D_primes(V, d0, stripped=False, degs=(4, 6, 8))
        _, ap_s, stp, maxM = exact_D_primes(V, d0, stripped=True, degs=(4, 6, 8))
        assert ap == ap_s
        assert stp[win_deg] > 0 and stp[8] > 0
        if "Slow-Fast" in name:
            assert raw[4] < 0 and raw[6] < 0
        print(f"  {name:36s}: maxN={maxN:2d}->maxM={maxM:2d} | RAW D4'={float(raw[4]):+7.4f}, D6'={float(raw[6]):+8.4f} -> STRIP D4'={float(stp[4]):+.4f}, D6'={float(stp[6]):+.4f}, D8'={float(stp[8]):+.4f} (AP={float(ap):.4f})")


def check_5_primes_shifted_pr47_ce_and_random_audit() -> None:
    print("[Check 5] Theorem 3c: Primes, Shifted, PR #47 Raw CE, & 60/60 Random+SlowFast Full-LRC Audit")
    primes_20 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    sets = [
        ("First 12 primes", primes_20[:12]),
        ("First 20 primes", primes_20),
        ("Primes {101..173} (n=15)", [101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173]),
        ("Shifted {50..69} (n=20)", list(range(50, 70))),
        ("PR47 Raw CE n=12 @ full LRC", [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]),
    ]
    for name, V in sets:
        n = len(V)
        d0 = Fraction(1, n + 1)
        g0, ap, stp, maxM = exact_D_primes(V, d0, stripped=True, degs=(4, 6))
        assert stp[6] > 0 and g0 > 0
        print(f"  {name:28s} (maxM={maxM:2d}): STRIP D4'={float(stp[4]):+.4f}, D6'={float(stp[6]):+.4f} (AP={float(ap):.4f})")

    # 60/60 exact pure-Fraction random + slow-fast trials (n=6, 8, 10) at full LRC!
    rng = random.Random(20261215)
    for n in [6, 8, 10]:
        worst_d4 = Fraction(10)
        worst_d6 = Fraction(10)
        for t in range(20):
            if t % 2 == 0:
                V = sorted(rng.sample(range(1, 6 * n), n))
            else:
                k = n // 2
                M = rng.choice([25, 50, 80])
                V = sorted(set(rng.sample(range(1, 2 * k + 3), k) + rng.sample(range(M, M + 3 * k + 5), n - k)))[:n]
            g0, ap, stp, _ = exact_D_primes(V, Fraction(1, n + 1), stripped=True, degs=(4, 6))
            assert stp[4] > 0 and stp[6] > 0 and g0 > 0
            if stp[4] < worst_d4:
                worst_d4 = stp[4]
            if stp[6] < worst_d6:
                worst_d6 = stp[6]
        print(f"  Exact Random+SlowFast audit n={n:2d} (20/20 PASS): min D4'_strip={float(worst_d4):+.4f}, min D6'_strip={float(worst_d6):+.4f}")


def check_6_honest_scope_boundary() -> None:
    print("[Check 6] Theorem 4: Honest Scope Boundary on Imbalanced Fast Cluster {1..5}U{101..115} (n=20)")
    V_sf = list(range(1, 6)) + list(range(101, 116))
    # Full LRC d0 = 1/21: max M = 12, D4'_strip, D6'_strip, D8'_strip fail
    g0, ap, stp_full, maxM_full = exact_D_primes(V_sf, Fraction(1, 21), stripped=True, degs=(4, 6, 8))
    assert maxM_full == 12 and stp_full[4] < 0 and stp_full[6] < 0 and stp_full[8] < 0 and g0 > 0
    # alpha = 1.50 (d0 = 3/80): D8'_strip recovers cleanly!
    _, ap_15, stp_15, maxM_15 = exact_D_primes(V_sf, Fraction(3, 80), stripped=True, degs=(6, 8))
    assert stp_15[8] > 0
    # alpha = 1.20 (d0 = 3/100): D4'_strip, D6'_strip > 0 and D8'_strip is EXACT!
    _, ap_12, stp_12, maxM_12 = exact_D_primes(V_sf, Fraction(3, 100), stripped=True, degs=(4, 6, 8))
    assert stp_12[4] > 0 and stp_12[6] > 0 and stp_12[8] == ap_12
    print(f"  Full LRC d0=1/21 (maxM={maxM_full:2d}): D4'={float(stp_full[4]):+.4f}, D6'={float(stp_full[6]):+.4f}, D8'={float(stp_full[8]):+.4f} (FAIL, exact g0={float(g0):.4f})")
    print(f"  alpha=1.50       (maxM={maxM_15:2d}): D8'_strip={float(stp_15[8]):+.4f} > 0 (RECOVERED!)")
    print(f"  alpha=1.20       (maxM={maxM_12:2d}): D4'_strip={float(stp_12[4]):+.4f}, D6'_strip={float(stp_12[6]):+.4f}, D8'_strip={float(stp_12[8]):+.4f} == AP (EXACT!)")


def main() -> None:
    t0 = time.monotonic()
    check_1_gcd_farey_stripped_multiplicity_theorem()
    check_2_exactness_wills_almost_wills_and_bounded_sets()
    check_3_divisor_set_multiplicity_collapse()
    check_4_conquest_of_slow_fast_walls()
    check_5_primes_shifted_pr47_ce_and_random_audit()
    check_6_honest_scope_boundary()
    dt = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {dt:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
