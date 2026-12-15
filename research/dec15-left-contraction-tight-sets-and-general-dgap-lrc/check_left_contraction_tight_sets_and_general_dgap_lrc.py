#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #53:
Exact Infinitesimal Left-Contraction L_{2d+2}^-(V; delta_0) Breaking Tight
Zero-Measure Sets (All-n Wills & Non-Wills Tight Sets), General D-Dimensional
Latent-Torus Carry-Clearance Band & Cubic B-Spline Dual Non-Resonance Existence
(All D >= 2, Verified on 3D-GAP and 4D-GAP up to n = 82), Unified Full-LRC
Selector S_6^{GAP,-}(V), and Adversarial Non-GAP / Honest Boundary Audit.

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import itertools
import math
import random
import time
from fractions import Fraction


# ---------------------------------------------------------------------------
# Pure-Fraction Concentric Stripping & Polynomial Contraction Weights
# ---------------------------------------------------------------------------

def stripped_q_map(V: list[int]) -> dict[int, set[int]]:
    """Concentric Type-I stripping: each reduced denominator q survives on v_min(q)."""
    best_v: dict[int, int] = {}
    for v in sorted(V):
        d = 1
        while d * d <= v:
            if v % d == 0:
                if d not in best_v:
                    best_v[d] = v
                q2 = v // d
                if q2 not in best_v:
                    best_v[q2] = v
            d += 1
    v_qs: dict[int, set[int]] = {}
    for q, v in best_v.items():
        v_qs.setdefault(v, set()).add(q)
    return v_qs


def psi_int(m: int, order: int) -> int:
    """Alternating binomial excess weight psi_{order}(m) = sum_{k=2}^{order} (-1)^k C(m, k)."""
    if m <= 1:
        return 0
    if order == 0:
        return m - 1
    c2 = m * (m - 1) // 2
    if order == 2:
        return c2
    c3 = c2 * (m - 2) // 3
    c4 = c3 * (m - 3) // 4
    if order == 4:
        return c2 - c3 + c4
    c5 = c4 * (m - 4) // 5
    c6 = c5 * (m - 5) // 6
    if order == 6:
        return c2 - c3 + c4 - c5 + c6
    raise ValueError(f"Unsupported order {order}")


def dpsi_int(k: int, order: int) -> int:
    """First forward difference Delta psi_{order}(k) = psi_{order}(k + 1) - psi_{order}(k)."""
    return psi_int(k + 1, order) - psi_int(k, order)


# ---------------------------------------------------------------------------
# Theorem 1: Exact Infinitesimal Left-Contraction L_{2d+2}^-(V; d0) on T
# ---------------------------------------------------------------------------

def left_contraction_exact(
    V: list[int],
    d0: Fraction,
    orders: tuple[int, ...] = (0, 2, 4, 6),
) -> tuple[dict[int, Fraction], int, Fraction]:
    """Compute exact pure-Fraction L_{order}^-(V; d0) = 1 + P_{order}(d0) - d0 * P'_{order}(d0^-)
    on the periodic circle T = [0, 1) using concentric Type-I stripped intervals.
    Returns (L_minus_dict, max_multiplicity_at_d0, exact_g_V_at_d0).
    """
    v_qs = stripped_q_map(V)
    R_at: dict[Fraction, list[Fraction]] = {}
    L_at: dict[Fraction, list[Fraction]] = {}
    m_zero = 0

    for v, qs in v_qs.items():
        r = d0 / v
        w = Fraction(1, v)
        for a in range(v):
            if (v // math.gcd(a, v)) not in qs:
                continue
            c = Fraction(a, v)
            lo = c - r
            hi = c + r
            if lo < 0:
                m_zero += 1
                L_at.setdefault(lo + 1, []).append(w)
                R_at.setdefault(hi, []).append(w)
            elif hi > 1:
                m_zero += 1
                L_at.setdefault(lo, []).append(w)
                R_at.setdefault(hi - 1, []).append(w)
            else:
                L_at.setdefault(lo, []).append(w)
                R_at.setdefault(hi, []).append(w)

    if Fraction(1) in R_at:
        R_at.setdefault(Fraction(0), []).extend(R_at.pop(Fraction(1)))
    if Fraction(1) in L_at:
        L_at.setdefault(Fraction(0), []).extend(L_at.pop(Fraction(1)))

    pts = sorted(set(L_at.keys()) | set(R_at.keys()))
    if not pts:
        return {o: Fraction(1) for o in orders}, 0, Fraction(1)

    P_val = {o: Fraction(0) for o in orders}
    dP_val = {o: Fraction(0) for o in orders}
    g_d0 = Fraction(0)
    max_m = 0
    cur = 0

    for idx, x in enumerate(pts):
        nxt = pts[idx + 1] if idx + 1 < len(pts) else Fraction(1)
        if idx == 0 and x > 0:
            if m_zero == 0:
                g_d0 += x
            if m_zero > max_m:
                max_m = m_zero
            for o in orders:
                P_val[o] += x * psi_int(m_zero, o)
            m_left = m_zero
        elif idx == 0 and x == 0:
            m_left = m_zero + len(R_at.get(Fraction(0), []))
        else:
            m_left = cur

        r_list = sorted(R_at.get(x, []))
        l_list = sorted(L_at.get(x, []))
        m_int = m_left - len(r_list)
        assert m_int >= 0

        for j, w in enumerate(r_list):
            for o in orders:
                dP_val[o] += w * dpsi_int(m_int + j, o)
        for j, w in enumerate(l_list):
            for o in orders:
                dP_val[o] += w * dpsi_int(m_int + j, o)

        cur = m_int + len(l_list)
        dx = nxt - x
        if dx > 0:
            if cur == 0:
                g_d0 += dx
            if cur > max_m:
                max_m = cur
            for o in orders:
                P_val[o] += dx * psi_int(cur, o)

    assert cur == m_zero + len(R_at.get(Fraction(0), []))
    L_minus = {o: Fraction(1) + P_val[o] - d0 * dP_val[o] for o in orders}
    return L_minus, max_m, g_d0


def P_exact_circle(
    V: list[int],
    delta: Fraction,
    orders: tuple[int, ...] = (0, 2, 4, 6),
) -> dict[int, Fraction]:
    """Independent exact circle sweep for P_{order}(delta) = int_T psi_{order}(M_delta(t)) dt."""
    v_qs = stripped_q_map(V)
    ev: list[tuple[Fraction, int]] = []
    m0 = 0
    for v, qs in v_qs.items():
        r = delta / v
        for a in range(v):
            if (v // math.gcd(a, v)) not in qs:
                continue
            c = Fraction(a, v)
            lo = c - r
            hi = c + r
            if lo < 0:
                m0 += 1
                ev.append((lo + 1, 1))
                ev.append((hi, -1))
            elif hi > 1:
                m0 += 1
                ev.append((lo, 1))
                ev.append((hi - 1, -1))
            else:
                ev.append((lo, 1))
                ev.append((hi, -1))
    ev.sort()
    cur = m0
    prev = Fraction(0)
    P_val = {o: Fraction(0) for o in orders}
    i = 0
    while i < len(ev):
        x = ev[i][0]
        if x > prev:
            dx = x - prev
            for o in orders:
                P_val[o] += dx * psi_int(cur, o)
            prev = x
        while i < len(ev) and ev[i][0] == x:
            cur += ev[i][1]
            i += 1
    if Fraction(1) > prev:
        dx = Fraction(1) - prev
        for o in orders:
            P_val[o] += dx * psi_int(cur, o)
    return P_val


# ---------------------------------------------------------------------------
# Window-Peeled Exact D_{2d+2}^{loc}, Disjointness, and Exact Window Sweep
# ---------------------------------------------------------------------------

def is_window_disjoint_exact(
    V_slow: list[int],
    J: tuple[Fraction, Fraction],
    d0: Fraction,
) -> bool:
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
    orders: tuple[int, ...] = (0, 6),
) -> tuple[dict[int, Fraction], int, Fraction]:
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
    lbs = {o: ((s - 1) * K_len - (ps[o] - s * p0[o])) / s - W_s for o in orders}
    return lbs, max_m_s, W_s


def exact_lonely_measure_window(
    V: list[int],
    J: tuple[Fraction, Fraction],
    d0: Fraction,
) -> Fraction:
    L, R = J
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = d0 / v
        a_lo = math.floor(v * L - d0)
        a_hi = math.ceil(v * R + d0)
        for a in range(a_lo, a_hi + 1):
            lo = Fraction(a, v) - r
            hi = Fraction(a, v) + r
            if lo < L:
                lo = L
            if hi > R:
                hi = R
            if hi > lo:
                segs.append((lo, hi))
    segs.sort()
    cov = Fraction(0)
    if segs:
        cl, cr = segs[0]
        for lo, hi in segs[1:]:
            if lo <= cr:
                if hi > cr:
                    cr = hi
            else:
                cov += cr - cl
                cl, cr = lo, hi
        cov += cr - cl
    return (R - L) - cov


def safe_windows_exact(V_slow: list[int], d0: Fraction) -> list[tuple[Fraction, Fraction]]:
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V_slow:
        r = d0 / v
        for a in range(v + 1):
            lo = max(Fraction(0), Fraction(a, v) - r)
            hi = min(Fraction(1), Fraction(a, v) + r)
            if hi > lo:
                segs.append((lo, hi))
    segs.sort()
    merged: list[list[Fraction]] = []
    for lo, hi in segs:
        if not merged or lo > merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    gaps: list[tuple[Fraction, Fraction]] = []
    prev = Fraction(0)
    for lo, hi in merged:
        if lo > prev:
            gaps.append((prev, lo))
        prev = hi
    if prev < 1:
        gaps.append((prev, Fraction(1)))
    return gaps


# ---------------------------------------------------------------------------
# Theorem 2: General D-GAP Carry-Clearance Band & Delta_min Verification
# ---------------------------------------------------------------------------

def delta_min_dgap_exact(
    t: Fraction,
    ds: list[int],
    Ls: list[int],
    sigmas: list[int],
) -> Fraction:
    """Exact nested cyclic carry spacing Delta_min(t) for ordered coordinates (ds, Ls, sigmas)."""
    D = len(ds)
    thetas = [(sigmas[k] * ds[k] * t) % 1 for k in range(D)]
    cands = [thetas[-1]]
    for k in range(1, D):
        cands.append(thetas[k - 1] - sum((Ls[j] - 1) * thetas[j] for j in range(k, D)))
    cands.append(Fraction(1) - sum((Ls[j] - 1) * thetas[j] for j in range(D)))
    return min(cands)


def dgap_carry_clearance_band(
    M: int,
    ds_ord: list[int],
    Ls_ord: list[int],
    p: int,
    sigmas_prefix: list[int],
    d0: Fraction,
    s: Fraction,
) -> tuple[Fraction, Fraction, Fraction, Fraction, list[int]] | None:
    """Theorem 2A exact linear carry-clearance band around p / d_D forcing Delta_min >= s*d0/3."""
    D = len(ds_ord)
    dD = ds_ord[-1]
    Delta0 = s * d0 / 3
    tau_lo = Delta0 / dD
    rs = [(sigmas_prefix[k] * p * ds_ord[k]) % dD for k in range(D - 1)]
    if any(r == 0 for r in rs):
        return None

    tau_hi_list: list[Fraction] = []
    for k in range(D - 1):
        const = Fraction(
            rs[k] - sum((Ls_ord[j] - 1) * rs[j] for j in range(k + 1, D - 1)),
            dD,
        )
        if const <= Delta0:
            return None
        slope = (
            sigmas_prefix[k] * ds_ord[k]
            - sum((Ls_ord[j] - 1) * sigmas_prefix[j] * ds_ord[j] for j in range(k + 1, D - 1))
            + (Ls_ord[D - 1] - 1) * dD
        )
        if slope > 0:
            tau_hi_list.append((const - Delta0) / slope)

    w_const = Fraction(dD - sum((Ls_ord[j] - 1) * rs[j] for j in range(D - 1)), dD)
    if w_const <= Delta0:
        return None
    w_slope = -sum((Ls_ord[j] - 1) * sigmas_prefix[j] * ds_ord[j] for j in range(D - 1)) + (Ls_ord[D - 1] - 1) * dD
    if w_slope > 0:
        tau_hi_list.append((w_const - Delta0) / w_slope)

    for k in range(D - 1):
        if sigmas_prefix[k] > 0:
            tau_hi_list.append(Fraction(rs[k], dD * ds_ord[k]))

    tau_hi = min(tau_hi_list)
    if tau_hi <= tau_lo:
        return None
    L = Fraction(p, dD) - tau_hi + 2 * s * d0 / M
    R = Fraction(p, dD) - tau_lo - 2 * s * d0 / M
    if L >= R:
        return None
    return (L, R, tau_lo, tau_hi, rs)


# ---------------------------------------------------------------------------
# Theorem 3: Unified Full-LRC Selector S_6^{GAP,-}(V)
# ---------------------------------------------------------------------------

def selector_S6_gap_minus(
    V: list[int],
    dgap_hint: tuple[list[int], int, list[int], list[int], int, list[int], list[int]] | None = None,
) -> tuple[bool, str, Fraction, int, tuple[Fraction, Fraction] | None]:
    """Unified full-LRC selector S_6^{GAP,-}(V) at delta_0 = 1/(n+1).
    Stage 0A: Global infinitesimal left-contraction L_6^-(V; d0) (handles tight sets too).
    Stage 1:  Multi-scale safe-window peeling + micro-windows (width 3/M_min) + midpoint insets.
    Stage 2:  D-GAP carry-clearance latent-torus unwrapping (when provided or detected).
    """
    V = sorted(set(V))
    n = len(V)
    d0 = Fraction(1, n + 1)

    # Stage 0A: Global infinitesimal left-contraction (when sum(V) <= 2500)
    if sum(V) <= 2500:
        L_m, max_m, _ = left_contraction_exact(V, d0, orders=(6,))
        if L_m[6] > 0:
            return True, f"Stage0A-L6-", L_m[6], max_m, None

    # Stage 1: Multi-scale safe-window peeling + micro-windows
    # Prioritize natural scale-gap splits V[m] >= 2 * V[m-1], then small prefixes m = 1..7.
    best_lb = Fraction(-10**6)
    best_tag = "none"
    best_mx = 999
    gap_splits = [m for m in range(1, n) if V[m] >= 2 * V[m - 1] and sum(V[:m]) <= 600]
    gap_splits.sort(key=lambda m: V[m] / V[m - 1], reverse=True)
    m_order: list[int] = []
    for m in gap_splits + list(range(1, min(n, 8))):
        if m not in m_order and sum(V[:m]) <= 600:
            m_order.append(m)

    for m in m_order:
        V_slow = V[:m]
        V_fast = V[m:]
        if not V_fast:
            continue
        gaps = safe_windows_exact(V_slow, d0)
        if not gaps:
            continue
        gaps.sort(key=lambda g: g[1] - g[0], reverse=True)
        v_qs = stripped_q_map(V_fast)
        M_min = V_fast[0]
        M_max = V_fast[-1]

        for J in gaps[:3]:
            L, R = J
            cands: list[tuple[Fraction, Fraction]] = []
            # If window spans too many fast periods, test compact micro-windows first
            if (R - L) * M_max > 40:
                mid = (L + R) / 2
                w_med = min((R - L) / 2, Fraction(20, M_min))
                w_mic = min((R - L) / 2, Fraction(3, M_min))
                if w_med > 0:
                    cands.append((mid - w_med / 2, mid + w_med / 2))
                if w_mic > 0:
                    cands.append((mid - w_mic / 2, mid + w_mic / 2))
                    if L + Fraction(1, M_min) + w_mic < R:
                        cands.append((L + Fraction(1, M_min), L + Fraction(1, M_min) + w_mic))
            else:
                cands.append((L, R))
                if R - L > 4 * d0 / M_min:
                    cands.append((L + 2 * d0 / M_min, R - 2 * d0 / M_min))
            if L < Fraction(1, 2) < R and Fraction(1, 2) + Fraction(5, 2) * d0 < R:
                sub_hi = min(R, Fraction(1, 2) + Fraction(5, 2) * d0 + Fraction(20, M_min))
                if sub_hi > Fraction(1, 2) + Fraction(5, 2) * d0:
                    cands.append((Fraction(1, 2) + Fraction(5, 2) * d0, sub_hi))

            for sub in cands:
                if sub[1] <= sub[0]:
                    continue
                assert is_window_disjoint_exact(V_slow, sub, d0)
                for s in (Fraction(6, 5), Fraction(4, 3)):
                    lbs, mx, _ = eval_window_exact(v_qs, sub, d0, s, orders=(6,))
                    if lbs[6] > 0:
                        return True, f"Stage1-m{m}-s{s}", lbs[6], mx, sub
                    if lbs[6] > best_lb:
                        best_lb, best_tag, best_mx = lbs[6], f"Stage1-m{m}", mx

    # Stage 2: Explicit D-GAP Latent-Torus Carry-Clearance Unwrapping
    if dgap_hint is not None:
        V_slow, M, ds_ord, Ls_ord, p, sigs_pref, V_fast = dgap_hint
        s = Fraction(6, 5)
        band = dgap_carry_clearance_band(M, ds_ord, Ls_ord, p, sigs_pref, d0, s)
        if band is not None:
            L, R, _, _, _ = band
            if is_window_disjoint_exact(V_slow, (L, R), d0):
                v_qs = stripped_q_map(V_fast)
                lbs, mx, _ = eval_window_exact(v_qs, (L, R), d0, s, orders=(6,))
                if lbs[6] > 0:
                    return True, f"Stage2-DGAP-D{len(ds_ord)}", lbs[6], mx, (L, R)

    return False, best_tag, best_lb, best_mx, None


# ---------------------------------------------------------------------------
# Six Pure-Fraction Verification Checks
# ---------------------------------------------------------------------------

def main() -> None:
    t_start = time.perf_counter()

    # =======================================================================
    # CHECK 1: Theorem 1 Exactness vs Independent Finite-Difference & Soundness
    # =======================================================================
    print("=== Check 1: Theorem 1 Exactness vs Finite-Difference & Arbitrary-M Soundness ===")
    chk1_sets = [
        ("Wills {1..8}", list(range(1, 9))),
        ("Tight {1,3,4,5,9}", [1, 3, 4, 5, 9]),
        ("Shifted {10..19}", list(range(10, 20))),
        ("Multi {1..3}+{25..34}", [1, 2, 3] + list(range(25, 35))),
        ("HighM {40..49}", list(range(40, 50))),
        ("Primes 10", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
    ]
    eps_fd = Fraction(1, 10**9)
    for name, V in chk1_sets:
        n = len(V)
        d0 = Fraction(1, n + 1)
        L_m, max_m, g0 = left_contraction_exact(V, d0, orders=(0, 2, 4, 6))
        s_fd = d0 / (d0 - eps_fd)
        P0 = P_exact_circle(V, d0 - eps_fd, orders=(0, 2, 4, 6))
        P1 = P_exact_circle(V, d0, orders=(0, 2, 4, 6))
        fd = {o: Fraction(1) - (P1[o] - s_fd * P0[o]) / (s_fd - 1) for o in (0, 2, 4, 6)}
        for o in (0, 2, 4, 6):
            assert L_m[o] == fd[o], f"FD mismatch on {name} order {o}"
            assert L_m[o] <= L_m[0], f"Soundness violation on {name} order {o}"
        print(
            f"  {name:24s} maxM={max_m:2d} g(d0)={float(g0):.5f} "
            f"L0={float(L_m[0]):+.5f} L2={float(L_m[2]):+.5f} "
            f"L4={float(L_m[4]):+.5f} L6={float(L_m[6]):+.5f} [EXACT==FD]"
        )
    print("  [PASS] Check 1: 6/6 sets bit-exact vs finite difference, all orders sound.\n")

    # =======================================================================
    # CHECK 2: Corollary 1.1 All-n Tight Wills Closed Form + Non-Wills Tight Sets
    # =======================================================================
    print("=== Check 2: Corollary 1.1 Tight Wills Closed Form & Non-Wills Tight/Hard Sets ===")
    for n in [2, 3, 4, 5, 6, 8, 10, 12, 16, 20]:
        V = list(range(1, n + 1))
        d0 = Fraction(1, n + 1)
        L_m, max_m, g0 = left_contraction_exact(V, d0, orders=(0, 2, 6))
        farey_sum = Fraction(0)
        for a in range(1, n + 1):
            if math.gcd(a, n + 1) == 1:
                q_L = pow(a, -1, n + 1)
                q_R = (n + 1) - q_L
                farey_sum += Fraction(1, q_L * q_R)
        assert g0 == 0
        assert max_m <= 2
        assert L_m[2] == L_m[6] == L_m[0] == farey_sum
        assert L_m[2] > 0
        print(f"  Wills n={n:2d}: g(d0)=0 maxM={max_m} L_2^- == FareySum = {L_m[2]} ({float(L_m[2]):+.6f})")

    extra_chk2 = [
        ("Tight {1,3,4,5,9}", [1, 3, 4, 5, 9], True),
        ("Near-Wills {1..19}U{21}", list(range(1, 20)) + [21], False),
        ("Climber n=16 (PR #51)", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20], False),
        ("Div(360)", [d for d in range(1, 361) if 360 % d == 0], False),
    ]
    for name, V, is_tight in extra_chk2:
        n = len(V)
        d0 = Fraction(1, n + 1)
        L_m, max_m, g0 = left_contraction_exact(V, d0, orders=(0, 2, 4, 6))
        if is_tight:
            assert g0 == 0
        assert L_m[6] == L_m[0] and L_m[6] > 0
        print(
            f"  {name:24s} n={n:2d} g(d0)={float(g0):.6f} maxM={max_m} "
            f"L2={float(L_m[2]):+.6f} L6==L0={float(L_m[6]):+.6f}"
        )
    print("  [PASS] Check 2: All tight Wills (n=2..20) & non-Wills tight/hard sets certified.\n")

    # =======================================================================
    # CHECK 3: Theorem 2A + 2B (Cubic B-Spline Constants, Geometric-Step Corollary,
    #          Exact 3D-GAP n=82 and 4D-GAPs n=55, n=82 at Full LRC!)
    # =======================================================================
    print("=== Check 3: Theorem 2 (Cubic B-Spline Rational Bound, 3D-GAP & 4D-GAPs up to n=82) ===")
    # Pure-rational proof of pi^4 > 96 => 8/pi^4 < 1/12 using Archimedes pi > 314/100 = 157/50
    pi_lb = Fraction(157, 50)
    assert pi_lb ** 4 > 96
    assert Fraction(8, 1) / (pi_lb ** 4) < Fraction(1, 12)
    print(f"  Pure-rational spline constant: (157/50)^4 = {float(pi_lb**4):.4f} > 96 => 8/pi^4 < 1/12 [OK]")

    # Verify Corollary 2.1 explicit non-resonant 3D-GAP parameters (L1=2, L2=2)
    Q1_star = 2 * (3 * 2)
    Q2_star = Q1_star * (3 * 2)
    eps1 = Fraction(1, 2 * Q1_star)
    eps2 = Fraction(1, 2 * Q2_star)
    M1, M2 = 242, 1452
    lhs_spline = Fraction(1, 12) / (eps1 ** 3 * M1 ** 3) + Fraction(1, 12) / (eps2 ** 3 * M2 ** 3)
    rhs_spline = (Fraction(3, 4) * eps1) * (Fraction(3, 4) * eps2)
    assert lhs_spline <= rhs_spline
    # Geometric steps d1=1, d2=243 (> M1*d1), d3=353083 (> M1*d1 + M2*d2 = 353078)
    d1_g, d2_g, d3_g = 1, M1 + 1, M1 + M2 * (M1 + 1) + 5
    assert d2_g > M1 * d1_g and d3_g > M1 * d1_g + M2 * d2_g
    # Verify exact carry clearance for geometric-step 3D-GAP by finding p in (2/Q_k*, 3/Q_k*) directly!
    # Since d1=1, p/d3 in (2/12, 3/12) => p in (d3/6, d3/4)
    p_found = None
    for p in range(d3_g // 6 + 1, d3_g // 4):
        r1 = Fraction((p * d1_g) % d3_g, d3_g)
        r2 = Fraction((p * d2_g) % d3_g, d3_g)
        if Fraction(2, Q1_star) < r1 < Fraction(3, Q1_star) and Fraction(2, Q2_star) < r2 < Fraction(3, Q2_star):
            p_found = p
            assert r1 - r2 > Fraction(4, 5 * Q1_star)
            assert r2 > Fraction(4, 5 * Q2_star)
            assert Fraction(1) - r1 - r2 > Fraction(2, 5)
            break
    assert p_found is not None
    print(
        f"  Corollary 2.1 (D=3, L1=L2=2): spline {float(lhs_spline):.7f} <= {float(rhs_spline):.7f}, "
        f"geom d=({d1_g},{d2_g},{d3_g}) -> anchor p={p_found} verified inside box! [OK]"
    )

    # Exact bit-exact full-LRC D6_loc verification on 3D-GAP (n=82) and TWO 4D-GAPs (n=55, n=82)!
    dgap_cases = [
        ("3D-GAP 5x4x4 (n=82)", [1, 2], 100000, [11, 47, 211], [5, 4, 4], 157, [1, -1]),
        ("4D-GAP 2x3x3x3 (n=55)", [1], 2000000, [131, 29, 7, 509], [3, 3, 2, 3], 438, [-1, -1, 1]),
        ("4D-GAP 3x3x3x3 (n=82)", [1], 2000000, [31, 7, 137, 1009], [3, 3, 3, 3], 729, [1, 1, -1]),
    ]
    s_dg = Fraction(6, 5)
    for name, V_slow, M, ds_ord, Ls_ord, p, sigs_pref in dgap_cases:
        D = len(ds_ord)
        V_fast = [
            M + sum(ds_ord[k] * tup[k] for k in range(D))
            for tup in itertools.product(*(range(Lk) for Lk in Ls_ord))
        ]
        assert len(set(V_fast)) == math.prod(Ls_ord)
        V = sorted(set(V_slow + V_fast))
        n = len(V)
        d0 = Fraction(1, n + 1)
        band = dgap_carry_clearance_band(M, ds_ord, Ls_ord, p, sigs_pref, d0, s_dg)
        assert band is not None
        L, R, tau_lo, tau_hi, rs = band
        # Verify Delta_min >= s*d0/3 at both band endpoints!
        sigs_full = sigs_pref + [-1]
        dm_L = delta_min_dgap_exact(Fraction(p, ds_ord[-1]) - tau_hi, ds_ord, Ls_ord, sigs_full)
        dm_R = delta_min_dgap_exact(Fraction(p, ds_ord[-1]) - tau_lo, ds_ord, Ls_ord, sigs_full)
        assert dm_L >= s_dg * d0 / 3 and dm_R >= s_dg * d0 / 3
        assert is_window_disjoint_exact(V_slow, (L, R), d0)

        v_qs = stripped_q_map(V_fast)
        lbs, max_m, _ = eval_window_exact(v_qs, (L, R), d0, s_dg, orders=(0, 6))
        g_win = exact_lonely_measure_window(V, (L, R), d0)
        assert max_m <= 6
        assert lbs[6] == lbs[0]
        assert Fraction(0) < lbs[6] <= g_win
        print(
            f"  {name:24s} p/dD={p}/{ds_ord[-1]} maxM={max_m}<=6 "
            f"D6==exact={float(lbs[6]):+.8f} <= g_win={float(g_win):.8f} [BIT-EXACT]"
        )
    print("  [PASS] Check 3: Cubic B-spline bound, Corollary 2.1, 3D-GAP (n=82), and 4D-GAPs (n=55, 82) certified.\n")

    # =======================================================================
    # CHECK 4: Unified Selector S_6^{GAP,-} on 12 Canonical Hard Benchmarks
    # =======================================================================
    print("=== Check 4: Unified Selector S_6^{GAP,-} on 12 Canonical Hard Benchmarks ===")
    bench12 = [
        ("Wills n=8 (tight)", list(range(1, 9))),
        ("Wills n=15 (tight)", list(range(1, 16))),
        ("Wills n=25 (tight)", list(range(1, 26))),
        ("Tight {1,3,4,5,9}", [1, 3, 4, 5, 9]),
        ("Near-Wills {1..19}U{21}", list(range(1, 20)) + [21]),
        ("Climber n=16", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20]),
        ("Div(360)", [d for d in range(1, 361) if 360 % d == 0]),
        ("NestedWills {1..10}U101*{1..10}", list(range(1, 11)) + [101 * k for k in range(1, 11)]),
        ("3-Scale Wills n=15", [1, 2, 3, 4, 5] + [101 * k for k in range(1, 6)] + [10007 * k for k in range(1, 6)]),
        ("Tight+Block {1..15}U{5001..5015}", list(range(1, 16)) + list(range(5001, 5016))),
        ("Small-M AP 1+{20+29k,19}", [1] + [20 + 29 * k for k in range(19)]),
        ("Shifted {100..119}", list(range(100, 120))),
    ]
    for name, V in bench12:
        ok, tag, val, mx, win = selector_S6_gap_minus(V)
        assert ok and val > 0, f"Selector failed on {name}"
        if win is not None:
            g_w = exact_lonely_measure_window(V, win, Fraction(1, len(V) + 1))
            assert val <= g_w
        print(f"  {name:34s} n={len(V):2d} -> PASS [{tag:16s} val={float(val):+.6f}, maxM={mx}]")
    print("  [PASS] Check 4: 12/12 canonical hard benchmarks certified strictly at full LRC.\n")

    # =======================================================================
    # CHECK 5: Adversarial Non-GAP & Reproducible 55-Case Stress Suite
    # =======================================================================
    print("=== Check 5: Adversarial Non-GAP Suite (6 Extreme Sets) & 55-Case Random/Multi-Cluster Batch ===")
    rng_adv = random.Random(777)
    primes_10k: list[int] = []
    x_p = 10001
    while len(primes_10k) < 40:
        if all(x_p % d != 0 for d in range(2, int(x_p**0.5) + 1)):
            primes_10k.append(x_p)
        x_p += 2

    non_gap_adv = [
        ("Rand40 [10k,20k]", [1, 2, 3, 4] + sorted(rng_adv.sample(range(10000, 20000), 40))),
        ("Rand50 [10k,100k]", [1, 2, 3, 4] + sorted(rng_adv.sample(range(10000, 100000), 50))),
        ("Quadratic 10k+a^2 (n=43)", [1, 2, 3] + [10000 + a * a for a in range(1, 41)]),
        ("Cubic 10k+a^3 (n=33)", [1, 2, 3] + [10000 + a**3 for a in range(1, 31)]),
        ("Primes >= 10000 (n=43)", [1, 2, 3] + primes_10k),
        (
            "Twin-2D-GAP conflict (n=43)",
            [1, 2, 3]
            + [10000 + 7 * a + 31 * b for a in range(5) for b in range(4)]
            + [15000 + 11 * a + 43 * b for a in range(5) for b in range(4)],
        ),
    ]
    for name, V in non_gap_adv:
        ok, tag, val, mx, win = selector_S6_gap_minus(V)
        assert ok and val > 0 and win is not None
        g_w = exact_lonely_measure_window(V, win, Fraction(1, len(V) + 1))
        assert val <= g_w
        print(
            f"  {name:28s} n={len(V):2d} -> PASS [{tag:16s} lb={float(val):+.7f} <= g_win={float(g_w):.7f}, maxM={mx}]"
        )

    rng_batch = random.Random(2026)
    batch: list[tuple[str, list[int]]] = []
    for t in range(15):
        n = rng_batch.choice([10, 14, 18])
        batch.append((f"rand_dense_{t}", sorted(rng_batch.sample(range(1, 3 * n), n))))
    for t in range(15):
        n = rng_batch.choice([12, 16, 20])
        M = rng_batch.choice([50, 150, 400])
        batch.append((f"shifted_rand_{t}", sorted(rng_batch.sample(range(M, M + 4 * n), n))))
    for t in range(15):
        n = rng_batch.choice([12, 16, 20])
        k = rng_batch.choice([2, 3, 4])
        batch.append(
            (f"two_clust_{t}", list(range(1, k + 1)) + sorted(rng_batch.sample(range(500, 500 + 8 * n), n - k)))
        )
    for t in range(10):
        batch.append(
            (
                f"three_clust_{t}",
                [1, 2]
                + sorted(rng_batch.sample(range(30, 60), 5))
                + sorted(rng_batch.sample(range(800, 1200), 10)),
            )
        )
    batch_pass = 0
    for name, V in batch:
        ok, _, val, _, _ = selector_S6_gap_minus(V)
        assert ok and val > 0, f"Batch failure on {name}"
        batch_pass += 1
    print(f"  Reproducible 55-case batch: {batch_pass}/55 PASSED strictly at full LRC!")
    print("  [PASS] Check 5: 6/6 extreme non-GAP adversaries + 55/55 batch certified.\n")

    # =======================================================================
    # CHECK 6: Honest Boundaries & Immediate Recoveries
    # =======================================================================
    print("=== Check 6: Honest Boundaries & Immediate Recoveries ===")
    # Boundary 1: Stage 0A (global L_6^-) fails sharply on Shifted {100..119} (maxM = 20 at t=0),
    # recovered immediately by Stage 1 window peeling!
    V_shift = list(range(100, 120))
    d0_sh = Fraction(1, 21)
    L_sh, mx_sh, _ = left_contraction_exact(V_shift, d0_sh, orders=(0, 6))
    assert mx_sh > 6
    assert L_sh[6] < 0 and L_sh[0] > 0
    ok_sh, tag_sh, val_sh, mx_sh1, win_sh = selector_S6_gap_minus(V_shift)
    assert ok_sh and val_sh > 0 and win_sh is not None
    print(
        f"  Boundary 1 (Shifted {{100..119}}): Stage0A L_6^- = {float(L_sh[6]):+.4f} (maxM={mx_sh}) "
        f"-> recovered by {tag_sh} = {float(val_sh):+.6f} (maxM={mx_sh1})!"
    )

    # Boundary 2: Low-d3 3D-GAP 4x4x4 (ds=[7,29,131], n=65) fails fixed-anchor p/131 carry-clearance,
    # recovered immediately by Stage 1 micro-window (and by larger d3=211 in Check 3)!
    V_3d_low = [1] + [50000 + 7 * a + 29 * b + 131 * c for a in range(4) for b in range(4) for c in range(4)]
    d0_3d = Fraction(1, len(V_3d_low) + 1)
    found_any_low = False
    for perm in itertools.permutations(range(2)):
        p_ds = [([7, 29])[i] for i in perm] + [131]
        for p in range(1, 131):
            for sigs in itertools.product((1, -1), repeat=2):
                b = dgap_carry_clearance_band(50000, p_ds, [4, 4, 4], p, list(sigs), d0_3d, Fraction(6, 5))
                if b is not None and is_window_disjoint_exact([1], (b[0], b[1]), d0_3d):
                    found_any_low = True
                    break
    assert not found_any_low
    ok_3d, tag_3d, val_3d, mx_3d, win_3d = selector_S6_gap_minus(V_3d_low)
    assert ok_3d and val_3d > 0 and win_3d is not None
    g_3d = exact_lonely_measure_window(V_3d_low, win_3d, d0_3d)
    assert val_3d <= g_3d
    print(
        f"  Boundary 2 (3D-GAP 4x4x4 d3=131): fixed p/131 anchor = None "
        f"-> recovered by {tag_3d} = {float(val_3d):+.7f} <= g_win={float(g_3d):.7f} (maxM={mx_3d})!"
    )
    print("  [PASS] Check 6: Both honest boundaries & recoveries verified.\n")

    elapsed = time.perf_counter() - t_start
    print(f"ALL 6 PURE-FRACTION CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
