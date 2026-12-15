#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #51:
Farey-Modular Diophantine Multiplicity Theorem, Doubled-Diameter q = 2
Exact Degree-6 Contraction at Anchor 1/2, and General Multi-Scale
Safe-Window Selector at Full LRC delta_0 = 1/(n+1).

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import math
import random
import time
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact Pure-Fraction Stripping, Safe Windows, and Local/Global D_{2d+2}
# ---------------------------------------------------------------------------

def stripped_q_map(V: list[int]) -> dict[int, set[int]]:
    """Concentric Type-I stripping: a reduced center a/q survives at v_min(q) = min{v in V : q | v}.
    Returns {v: set of reduced denominators q surviving on runner v}.
    """
    best_v_for_q: dict[int, int] = {}
    for v in sorted(V):
        d = 1
        while d * d <= v:
            if v % d == 0:
                if d not in best_v_for_q:
                    best_v_for_q[d] = v
                q2 = v // d
                if q2 not in best_v_for_q:
                    best_v_for_q[q2] = v
            d += 1
    v_qs: dict[int, set[int]] = {}
    for q, v in best_v_for_q.items():
        v_qs.setdefault(v, set()).add(q)
    return v_qs


def psi_int(m: int, order: int) -> int:
    """Exact integer value of alternating-binomial psi_{order}(m) for order in {4, 6} or exact (m-1)_+ (order=0)."""
    if m <= 1:
        return 0
    if order == 0:
        return m - 1
    c2 = m * (m - 1) // 2
    c3 = c2 * (m - 2) // 3
    c4 = c3 * (m - 3) // 4
    if order == 4:
        return c2 - c3 + c4
    c5 = c4 * (m - 4) // 5
    c6 = c5 * (m - 5) // 6
    if order == 6:
        return c2 - c3 + c4 - c5 + c6
    raise ValueError(f"Unsupported order {order}")


def safe_windows_exact(V_slow: list[int], d0: Fraction) -> list[tuple[Fraction, Fraction]]:
    """Exact pure-Fraction complement of union_{v in V_slow} B(v; d0) inside (0, 1/2]."""
    half = Fraction(1, 2)
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V_slow:
        r = d0 / v
        a_max = math.floor(half * v + d0) + 1
        for a in range(a_max + 1):
            c = Fraction(a, v)
            lo = c - r
            hi = c + r
            if lo < 0:
                lo = Fraction(0)
            if hi > half:
                hi = half
            if hi > lo:
                segs.append((lo, hi))
    if not segs:
        return [(Fraction(0), half)]
    segs.sort()
    merged: list[tuple[Fraction, Fraction]] = []
    cl, cr = segs[0]
    for l, r in segs[1:]:
        if l <= cr:
            if r > cr:
                cr = r
        else:
            merged.append((cl, cr))
            cl, cr = l, r
    merged.append((cl, cr))
    wins: list[tuple[Fraction, Fraction]] = []
    prev = Fraction(0)
    for l, r in merged:
        if l > prev:
            wins.append((prev, l))
        if r > prev:
            prev = r
    if half > prev:
        wins.append((prev, half))
    return wins


def is_window_disjoint_exact(V_slow: list[int], J: tuple[Fraction, Fraction], d0: Fraction) -> bool:
    """Exact pure-Fraction check that open window J = (L, R) is disjoint from union_{v in V_slow} B(v; d0)."""
    L, R = J
    for v in V_slow:
        r = d0 / v
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            c = Fraction(a, v)
            if c + r > L and c - r < R:
                return False
    return True


def eval_window_exact(
    v_qs: dict[int, set[int]],
    J: tuple[Fraction, Fraction],
    d0: Fraction,
    s: Fraction,
    orders: tuple[int, ...] = (6,),
) -> tuple[dict[int, Fraction], int, Fraction]:
    """Exact pure-Fraction evaluation of PR #49 Theorem 1 bound
        D_{order}^{loc}(A_J; K_s; d0; s) / s - W_s(J)
    for each order in `orders` (order=0 computes exact difference bound (s*g_touch(d0)-g_touch(s*d0))/s - W_s).
    Returns ({order: lb}, max_mult_at_s_d0, W_s).
    """
    L, R = J
    iv: list[tuple[Fraction, Fraction, Fraction]] = []
    K_L, K_R = L, R
    for v, qs in v_qs.items():
        r0 = d0 / v
        rs = s * r0
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            if (v // math.gcd(a, v)) not in qs:
                continue
            c = Fraction(a, v)
            if c + r0 > L and c - r0 < R:
                iv.append((c, r0, rs))
                if c - rs < K_L:
                    K_L = c - rs
                if c + rs > K_R:
                    K_R = c + rs
    W_s = (L - K_L) + (K_R - R)
    K_len = K_R - K_L
    if not iv:
        return {o: R - L for o in orders}, 0, Fraction(0)

    def sweep(use_s: bool) -> tuple[dict[int, Fraction], int]:
        ev: list[tuple[Fraction, int]] = []
        for c, r0, rs in iv:
            rad = rs if use_s else r0
            ev.append((c - rad, 1))
            ev.append((c + rad, -1))
        ev.sort()
        cur = 0
        max_m = 0
        tots = {o: Fraction(0) for o in orders}
        for i in range(len(ev) - 1):
            cur += ev[i][1]
            if cur > max_m:
                max_m = cur
            dx = ev[i + 1][0] - ev[i][0]
            if dx > 0 and cur >= 2:
                for o in orders:
                    tots[o] += dx * psi_int(cur, o)
        return tots, max_m

    p0, _ = sweep(False)
    ps, max_m_s = sweep(True)
    lbs: dict[int, Fraction] = {}
    for o in orders:
        D_loc = (s - 1) * K_len - (ps[o] - s * p0[o])
        lbs[o] = D_loc / s - W_s
    return lbs, max_m_s, W_s


def eval_periodic_global_exact(
    V: list[int],
    d0: Fraction,
    s: Fraction,
    orders: tuple[int, ...] = (6,),
) -> tuple[dict[int, Fraction], int]:
    """Exact pure-Fraction periodic global stripped D_{order}(V; d0; s) / s on T = [0, 1) (zero wing penalty)."""
    v_qs = stripped_q_map(V)
    iv: list[tuple[Fraction, Fraction, Fraction]] = []
    for v, qs in v_qs.items():
        r0 = d0 / v
        rs = s * r0
        for a in range(v):
            if (v // math.gcd(a, v)) in qs:
                iv.append((Fraction(a, v), r0, rs))

    def sweep(use_s: bool) -> tuple[dict[int, Fraction], int]:
        ev: list[tuple[Fraction, int]] = []
        zero = Fraction(0)
        one = Fraction(1)
        for c, r0, rs in iv:
            rad = rs if use_s else r0
            lo = c - rad
            hi = c + rad
            if lo < zero:
                ev.append((zero, 1))
                ev.append((hi, -1))
                ev.append((lo + one, 1))
                ev.append((one, -1))
            elif hi > one:
                ev.append((lo, 1))
                ev.append((one, -1))
                ev.append((zero, 1))
                ev.append((hi - one, -1))
            else:
                ev.append((lo, 1))
                ev.append((hi, -1))
        ev.sort()
        cur = 0
        max_m = 0
        tots = {o: Fraction(0) for o in orders}
        for i in range(len(ev) - 1):
            cur += ev[i][1]
            if cur > max_m:
                max_m = cur
            dx = ev[i + 1][0] - ev[i][0]
            if dx > 0 and cur >= 2:
                for o in orders:
                    tots[o] += dx * psi_int(cur, o)
        return tots, max_m

    p0, _ = sweep(False)
    ps, max_m_s = sweep(True)
    lbs = {o: ((s - 1) - (ps[o] - s * p0[o])) / s for o in orders}
    return lbs, max_m_s


def exact_lonely_measure_window(V: list[int], J: tuple[Fraction, Fraction], d0: Fraction) -> Fraction:
    """Independent exact pure-Fraction Lebesgue measure g_V(d0; J) via direct interval union."""
    L, R = J
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = d0 / v
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            c = Fraction(a, v)
            lo = c - r if c - r > L else L
            hi = c + r if c + r < R else R
            if hi > lo:
                segs.append((lo, hi))
    if not segs:
        return R - L
    segs.sort()
    cov = Fraction(0)
    cl, cr = segs[0]
    for l, r in segs[1:]:
        if l <= cr:
            if r > cr:
                cr = r
        else:
            cov += cr - cl
            cl, cr = l, r
    cov += cr - cl
    return (R - L) - cov


def select_full_lrc_certificate_exact(V: list[int], max_slow: int = 8) -> tuple[str, int, tuple[Fraction, Fraction], Fraction, Fraction, int]:
    """General Multi-Scale Safe-Window Selector S_6(V) in exact pure Fraction at full LRC d0 = 1/(n+1).
    Returns (stage, m_slow, J, s, lb, max_m_s) for the winning certificate.
    """
    Vs = sorted(V)
    n = len(Vs)
    d0 = Fraction(1, n + 1)
    best: tuple[str, int, tuple[Fraction, Fraction], Fraction, Fraction, int] | None = None

    # Stage 0: Periodic global stripped D_6 (skip if sum(Vs) huge to keep Stage 0 fast, else run exact!)
    if sum(Vs) <= 6000:
        for s in (Fraction(5, 4), Fraction(3, 2), Fraction(2)):
            lbs, mm = eval_periodic_global_exact(Vs, d0, s, orders=(6,))
            lb = lbs[6]
            if best is None or lb > best[4]:
                best = ("GLOBAL", 0, (Fraction(0), Fraction(1)), s, lb, mm)
            if lb > 0:
                return best

    # Stage 1: Multi-scale prefix peeling m = 0..min(n-2, max_slow)
    for m in range(0, min(n - 1, max_slow + 1)):
        V_slow = Vs[:m]
        V_fast = Vs[m:]
        wins = sorted(safe_windows_exact(V_slow, d0), key=lambda w: w[1] - w[0], reverse=True)[:6]
        v_qs = stripped_q_map(V_fast)
        M_fast = V_fast[0]

        # Dominant AP step d = gcd of consecutive differences of V_fast
        g_step = 0
        for i in range(len(V_fast) - 1):
            g_step = math.gcd(g_step, V_fast[i + 1] - V_fast[i])

        for J in wins:
            L, R = J
            sub_Js: list[tuple[Fraction, Fraction]] = []
            # Origin insets (when J touches near 0)
            if L < Fraction(5, 2) * d0 and R > Fraction(7, 2) * d0:
                j1 = (max(L, 2 * d0), min(R, 5 * d0))
                j2 = (max(L, Fraction(5, 2) * d0), min(R, 4 * d0))
                if j1[1] > j1[0]:
                    sub_Js.append(j1)
                if j2[1] > j2[0]:
                    sub_Js.append(j2)
            # Farey-modular AP insets p/d + (2s/(d(n+1)) + 2sd0/M, 4/(d(n+1)) - 2sd0/M)
            if g_step >= 2:
                for p in range(0, g_step // 2 + 1):
                    for s_try in (Fraction(5, 4), Fraction(3, 2)):
                        lo = Fraction(p, g_step) + (2 * s_try * d0) / g_step + (2 * s_try * d0) / M_fast
                        hi = Fraction(p, g_step) + (4 * d0) / g_step - (2 * s_try * d0) / M_fast
                        if hi > lo and lo >= L and hi <= R:
                            sub_Js.append((lo, hi))
            # Doubled-diameter q=2 midpoint inset near 1/2
            if R >= Fraction(1, 2) - 2 * d0:
                for s_try in (Fraction(5, 4),):
                    # By symmetry around 1/2, (1/2 - 3d0/2, 1/2 - s*d0) lies in (0, 1/2]!
                    lo = Fraction(1, 2) - Fraction(3, 2) * d0 + (2 * s_try * d0) / M_fast
                    hi = Fraction(1, 2) - s_try * d0 - (2 * s_try * d0) / M_fast
                    if hi > lo and lo >= L and hi <= R:
                        sub_Js.append((lo, hi))
            # Full safe window J itself
            sub_Js.append(J)

            for Js in sub_Js:
                if Js[1] - Js[0] <= 2 * d0 / M_fast:
                    continue
                for s in (Fraction(5, 4), Fraction(3, 2), Fraction(2)):
                    lbs, mm, _ = eval_window_exact(v_qs, Js, d0, s, orders=(6,))
                    lb = lbs[6]
                    if best is None or lb > best[4]:
                        best = ("WIN", m, Js, s, lb, mm)
                    if lb > 0:
                        return best
    assert best is not None
    return best


# ---------------------------------------------------------------------------
# Six Exact Pure-Fraction Checks
# ---------------------------------------------------------------------------

def check_1_farey_modular_theorem() -> None:
    print("[Check 1] Theorem 1: Farey-Modular Diophantine Multiplicity Ceiling & Exact D4_loc == D6_loc")
    cases = [
        ("1+{1000+29k, k=0..28} (n=30, d=29)", [1], [1000 + 29 * k for k in range(29)], 29, 2),
        ("1+{1000+7k, k=0..38} (n=40, d=7)", [1], [1000 + 7 * k for k in range(39)], 7, 1),
        ("{1..4}+{200+19k, k=0..35} (n=40, d=19)", [1, 2, 3, 4], [200 + 19 * k for k in range(36)], 19, 1),
        ("{1..5}+{500+11k, k=0..34} (n=40, d=11)", [1, 2, 3, 4, 5], [500 + 11 * k for k in range(35)], 11, 1),
    ]
    s = Fraction(5, 4)
    for name, V_slow, V_fast, d, p in cases:
        V = sorted(V_slow + V_fast)
        n = len(V)
        d0 = Fraction(1, n + 1)
        M = min(V_fast)
        # Verify exact nonemptiness condition M > 2*s*d / (2 - s)
        assert M > (2 * s * d) / (2 - s)
        J = (
            Fraction(p, d) + (2 * s * d0) / d + (2 * s * d0) / M,
            Fraction(p, d) + (4 * d0) / d - (2 * s * d0) / M,
        )
        assert J[1] > J[0]
        assert is_window_disjoint_exact(V_slow, J, d0), f"Expected disjoint on {name}"
        # Check Theorem 1B criterion S < d <= n + 1 - 4*S where applicable
        S = max(V_slow)
        crit = (S < d <= n + 1 - 4 * S)
        v_qs = stripped_q_map(V_fast)
        lbs, max_m, ws = eval_window_exact(v_qs, J, d0, s, orders=(0, 4, 6))
        assert max_m <= 4, f"Expected max_m <= 4 on {name}, got {max_m}"
        assert lbs[4] == lbs[6] == lbs[0], f"Exactness mismatch on {name}"
        assert lbs[4] > 0, f"Expected positive D4_loc on {name}, got {float(lbs[4])}"
        # Independent exact window sweep countercheck!
        g_win = exact_lonely_measure_window(V, J, d0)
        assert lbs[4] <= g_win, f"Soundness violated on {name}: {lbs[4]} > {g_win}"
        print(
            f"  {name:38s}: p/d={p}/{d}, crit={str(crit):5s}, maxM={max_m}<=4 | "
            f"D4==D6==exact={float(lbs[4]):+.6f} <= g_win={float(g_win):.6f}"
        )
    print("  PASS\n")


def check_2_doubled_diameter_q2_theorem() -> None:
    print("[Check 2] Theorem 2: Doubled-Diameter q = 2 Exact Degree-6 Contraction at Anchor 1/2 (D <= 2(n-2), S <= (n-1)/3)")
    cases = [
        ("{1..6} + spread [1001..1036] (n=20, D=35)", list(range(1, 7)), [1001, 1002, 1005, 1008, 1011, 1014, 1017, 1020, 1023, 1026, 1029, 1032, 1035, 1036]),
        ("{1..9} + spread [1001..1056] (n=30, D=55)", list(range(1, 10)), sorted([1001 + 3 * k for k in range(19)] + [1002, 1056])),
        ("{1..6} + 2-APs {1001+2k}U{1002+2k} (n=20, D=36)", list(range(1, 7)), sorted([1001 + 2 * k for k in range(7)] + [1002 + 2 * k for k in range(7)])),
        ("{1..8} + spread [1000..1048] (n=26, D=48)", list(range(1, 9)), [1000 + 3 * k for k in range(17)] + [1048]),
    ]
    s = Fraction(5, 4)
    for name, V_slow, V_fast in cases:
        V = sorted(V_slow + V_fast)
        n = len(V)
        d0 = Fraction(1, n + 1)
        D = max(V_fast) - min(V_fast)
        S = max(V_slow)
        M = min(V_fast)
        assert D <= 2 * (n - 2), f"D={D} > 2(n-2)"
        assert 3 * S <= n - 1, f"3*S={3*S} > n-1"
        assert M > (8 * s) / (3 - 2 * s)
        J = (Fraction(1, 2) + s * d0 + (2 * s * d0) / M, Fraction(1, 2) + Fraction(3, 2) * d0 - (2 * s * d0) / M)
        assert J[1] > J[0]
        assert is_window_disjoint_exact(V_slow, J, d0), f"Disjointness failed on {name}"
        v_qs = stripped_q_map(V_fast)
        lbs, max_m, _ = eval_window_exact(v_qs, J, d0, s, orders=(0, 6))
        assert max_m <= 6, f"Expected max_m <= 6 on {name}, got {max_m}"
        assert lbs[6] == lbs[0], f"Expected exact D6_loc == exact_diff_lb on {name}"
        assert lbs[6] > 0
        g_win = exact_lonely_measure_window(V, J, d0)
        assert lbs[6] <= g_win
        print(
            f"  {name:48s}: S={S}<={(n-1)//3}, maxM={max_m}<=6 | "
            f"D6==exact={float(lbs[6]):+.6f} <= g_win={float(g_win):.6f}"
        )
    print("  PASS\n")


def check_3_stage0_periodic_global_zero_wing() -> None:
    print("[Check 3] Stage 0 Periodic Global Stripped D_6 (Zero Wing Penalty) on Tight / Scaled-Wills / Smooth Families")
    cases = [
        ("Near-Wills {1..19}U{21} (n=20)", list(range(1, 20)) + [21]),
        ("Shifted Wills {2..21} (n=20)", list(range(2, 22))),
        ("Shifted Wills {3..22} (n=20)", list(range(3, 23))),
        ("Scaled Wills {1..4}+10*{1..16} (n=20)", [1, 2, 3, 4] + [10 * k for k in range(1, 17)]),
        ("Scaled Wills 1+20*{1..19} (n=20)", [1] + [20 * k for k in range(1, 20)]),
        ("Scaled Wills 1+5*{1..19} (n=20)", [1] + [5 * k for k in range(1, 20)]),
        ("3-smooth (n=20)", sorted([2 ** a * 3 ** b for a in range(8) for b in range(6)])[:20]),
    ]
    s = Fraction(5, 4)
    for name, V in cases:
        d0 = Fraction(1, len(V) + 1)
        lbs, max_m = eval_periodic_global_exact(V, d0, s, orders=(6,))
        g_full = exact_lonely_measure_window(V, (Fraction(0), Fraction(1)), d0)
        assert lbs[6] > 0, f"Expected Stage 0 > 0 on {name}"
        assert lbs[6] <= g_full
        print(f"  {name:38s}: maxM={max_m}, D6_global={float(lbs[6]):+.6f} <= exact g_V={float(g_full):.6f}")
    print("  PASS\n")


def check_4_general_selector_evil_nightmares() -> None:
    print("[Check 4] General Multi-Scale Selector S_6(V) Across Multi-Cluster / AP / Divisor / Box Nightmares (up to n=40)")
    A12 = [9, 48, 180, 256, 960, 5120]
    cases = [
        ("Div(60)+{1001..1012} (n=24)", [d for d in range(1, 61) if 60 % d == 0] + list(range(1001, 1013))),
        ("2-APs {1..4}U(100+2k)U(500+3k) (n=20)", [1, 2, 3, 4] + [100 + 2 * k for k in range(8)] + [500 + 3 * k for k in range(8)]),
        ("Twin-AP 1+(1000+13k)U(1001+17k) (n=30)", [1] + [1000 + 13 * k for k in range(15)] + [1001 + 17 * k for k in range(14)]),
        ("Two fasts 1+{1000..1014}U{2000..2013}", [1] + list(range(1000, 1015)) + list(range(2000, 2014))),
        ("{1..10}+{501..530} (n=40)", list(range(1, 11)) + list(range(501, 531))),
        ("{1..12}+{100..111}+{1000..1011} (n=36)", list(range(1, 13)) + list(range(100, 112)) + list(range(1000, 1012))),
        ("PR46 V_ce12 (17-adic box, n=12)", sorted(A12 + [17 * a for a in A12])),
        ("PR47 V_raw_ce12 (n=12)", [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]),
    ]
    for name, V in cases:
        stage, m, J, s, lb, mm = select_full_lrc_certificate_exact(V)
        assert lb > 0, f"Selector failed on {name}: {float(lb)}"
        if stage == "WIN":
            assert is_window_disjoint_exact(sorted(V)[:m], J, Fraction(1, len(V) + 1))
        print(
            f"  {name:40s}: {stage:6s}(m={m}, s={s}, maxM={mm:2d}) -> exact lb={float(lb):+.6f} > 0"
        )
    print("  PASS\n")


def check_5_exact_random_multiscale_batch() -> None:
    print("[Check 5] 30/30 Pure-Fraction Full-LRC Certifications on Reproducible Random & Multi-Scale Batch")
    rng = random.Random(20261215)
    passed = 0
    total = 0
    stage_counts = {"GLOBAL": 0, "WIN": 0}
    for n in (10, 14, 18):
        for trial in range(10):
            mode = trial % 5
            if mode == 0:
                V = sorted(rng.sample(range(1, 5 * n), n))
            elif mode == 1:
                V = sorted(rng.sample(range(1, 30 * n), n))
            elif mode == 2:
                k = rng.randint(1, 4)
                M = rng.randint(2 * n, 12 * n)
                d = rng.choice([1, 2, 3, 5, 7])
                V = sorted(set(rng.sample(range(1, 3 * k + 2), k) + [M + d * j for j in range(n - k)]))
                while len(V) < n:
                    V.append(V[-1] + 1)
                V = sorted(V[:n])
            elif mode == 3:
                m1 = n // 2
                A = sorted(rng.sample(range(1, 4 * m1), m1))
                q = rng.choice([3, 5, 7, 11, 13, 17, 19])
                V = sorted(set(A + [q * a for a in A]))
                while len(V) < n:
                    V.append(V[-1] + 1)
                V = sorted(V[:n])
            else:
                V = sorted(set(
                    rng.sample(range(1, 10), 3)
                    + rng.sample(range(15, 55), 3)
                    + rng.sample(range(80, 260), n - 6)
                ))
                V = sorted(V[:n])
            # Skip exact Wills {1..n} if randomly sampled
            if V == list(range(1, n + 1)):
                continue
            stage, m, J, s, lb, mm = select_full_lrc_certificate_exact(V)
            assert lb > 0, f"Batch failure on n={n}, trial={trial}, V={V}: lb={float(lb)}"
            if stage == "WIN":
                assert is_window_disjoint_exact(V[:m], J, Fraction(1, n + 1))
            stage_counts[stage] += 1
            passed += 1
            total += 1
    assert passed == total == 30
    print(f"  Exact pure-Fraction full-LRC batch: {passed}/{total} PASSED (GLOBAL={stage_counts['GLOBAL']}, WIN={stage_counts['WIN']})")
    print("  PASS\n")


def check_6_honest_boundaries_and_recoveries() -> None:
    print("[Check 6] Honest Boundaries (Small-M Farey, Climber Wall, Zero-Measure Wills) & Exact Selector Recoveries")
    # 6a. Small-M Farey boundary: V_sm = 1 + {20 + 29k, k=0..28} (n=30, M=20 < (10/3)*29 = 96.67)
    V_sm = [1] + [20 + 29 * k for k in range(29)]
    n_sm = len(V_sm)
    d0_sm = Fraction(1, n_sm + 1)
    s = Fraction(5, 4)
    # Inset Farey band J_{5/4,4}^o(p/29) is provably EMPTY since M = 20 <= 2*s*29/(2-s) = 290/3
    assert Fraction(20) < (2 * s * 29) / (2 - s)
    # Origin window (2*d0, 5*d0) also fails sharply:
    lbs_fail, mm_fail, _ = eval_window_exact(stripped_q_map(V_sm), (2 * d0_sm, 5 * d0_sm), d0_sm, s, orders=(6,))
    assert lbs_fail[6] < 0
    # Immediate recovery by Stage 1 prefix peeling (m=2):
    stage, m, J, s_win, lb_rec, mm_rec = select_full_lrc_certificate_exact(V_sm)
    assert stage == "WIN" and lb_rec > 0 and is_window_disjoint_exact(V_sm[:m], J, d0_sm)
    g_sm_win = exact_lonely_measure_window(V_sm, J, d0_sm)
    assert lb_rec <= g_sm_win
    print(
        f"  6a. Small-M AP 1+{{20+29k}} (M=20 < 290/3): origin (2d0,5d0)={float(lbs_fail[6]):+.5f} (M={mm_fail}) "
        f"-> recovered WIN(m={m}, s={s_win}, M={mm_rec})={float(lb_rec):+.6f} <= g_win={float(g_sm_win):.6f}"
    )

    # 6b. Adversarial climber wall V_climb16 (n=16): breaks global(5/4) and (2/17, 5/17), recovered on (5/34, 4/17)!
    V_c16 = [8, 13, 17, 33, 73, 75, 149, 151, 152, 159, 168, 185, 192, 193, 218, 234]
    d0_16 = Fraction(1, 17)
    g_fail, _ = eval_periodic_global_exact(V_c16, d0_16, s, orders=(6,))
    w_fail, _, _ = eval_window_exact(stripped_q_map(V_c16), (2 * d0_16, 5 * d0_16), d0_16, s, orders=(6,))
    assert g_fail[6] < 0 and w_fail[6] < 0
    J_rec = (Fraction(5, 34), Fraction(4, 17))
    w_rec, mm_c16, _ = eval_window_exact(stripped_q_map(V_c16), J_rec, d0_16, s, orders=(6,))
    assert w_rec[6] > 0
    g_c16_win = exact_lonely_measure_window(V_c16, J_rec, d0_16)
    assert w_rec[6] <= g_c16_win
    print(
        f"  6b. Climber n=16: global(5/4)={float(g_fail[6]):+.5f}, (2/17,5/17)={float(w_fail[6]):+.5f} "
        f"-> recovered on (5/34,4/17): D6_loc={float(w_rec[6]):+.6f} (M={mm_c16}) <= g_win={float(g_c16_win):.6f}"
    )

    # 6c. Zero-measure tight barrier: Wills {1..8} has exact g_V(1/9) == 0
    V_w8 = list(range(1, 9))
    g_w8 = exact_lonely_measure_window(V_w8, (Fraction(0), Fraction(1)), Fraction(1, 9))
    assert g_w8 == 0
    g_w8_d6, _ = eval_periodic_global_exact(V_w8, Fraction(1, 9), s, orders=(6,))
    assert g_w8_d6[6] <= 0
    print(f"  6c. Tight Wills {{1..8}}: exact g_V(1/9) == 0, global D6 == {float(g_w8_d6[6]):+.6f} <= 0 (honest zero-measure barrier)")
    print("  PASS\n")


def main() -> None:
    t0 = time.time()
    check_1_farey_modular_theorem()
    check_2_doubled_diameter_q2_theorem()
    check_3_stage0_periodic_global_zero_wing()
    check_4_general_selector_evil_nightmares()
    check_5_exact_random_multiscale_batch()
    check_6_honest_boundaries_and_recoveries()
    print(f"ALL 6 PURE-FRACTION CHECKS PASSED in {time.time() - t0:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
