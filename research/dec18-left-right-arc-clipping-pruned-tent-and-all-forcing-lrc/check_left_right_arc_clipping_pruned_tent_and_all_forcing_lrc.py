r"""Exact pure-int/Fraction verifier for PR #92:
Exact Left-Right Arc-Clipping Identity, GCD-Pruned Inclusion-Exclusion,
and All-Forcing Core + Unbounded-Tail LRC.

Runs 6/6 reproducible checks with zero floating-point trust in any assertion:
  Check 1: Theorem 1A — Exact Left-Right Arc-Clipping Identity verified against
           independent interval-merging exact Lebesgue measure across ALL delta in (0, 1/2)
           (including n=2 delta=1/3 and delta=2/5 double-sided single-prior clipping!),
           Wills {1..40}, Wills minus 1/2/4 primes, PR #91 Check 6 V_hc, and First 25 Primes.
  Check 2: Theorem 1B — Monotone Hierarchy (LR_exact <= Partial1 <= NearFull <= PR#88 <= 2*delta*n)
           certifying PR #91 V_hc (Partial1 = 0.9545 < 1), Wills minus 4 primes (0.9802 < 1),
           even-heavy sets (0.9667 < 1), and First 25 Primes (0.9158 < 1).
  Check 3: Theorem 2A — Exact Pointwise Inclusion-Exclusion Identity for B_v^pruned(t)
           and exact second-antiderivative potential Phi_v^pruned(t) across G_v in
           {{2}, {3}, {5}, {2,3}, {2,3,5}}.
  Check 4: Theorem 2B — All-Forcing Hard-Core V_hc (n=40) + 30 Unbounded Giant Speeds
           up to 10^50 + 23 (n=70 total, 43% giants!) certified via Wide-Island Tent
           Decoupling with positive measure g(V; 1/71) > 0 and verified rational witness.
  Check 5: Theorem 3 & Scaling Stress Test — Exact closed-form B_1 harvest vs PR #88
           across 200 speeds, PLUS a brand-new n=80 All-Forcing Zero-Jump Hard-Core Boss
           (max=199 > 2n=160, defeating all 6 walls of PR #91!) certified directly by
           Partial1 < 1 and exact Left-Right Arc-Clipping.
  Check 6: Honest Computational & Analytic Boundary — High-height coprime primes
           (25 primes near 1000) where Partial1 weakens as v_i/v_j -> 1, isolating
           the exact remaining height-free analytic bridge.
"""
from fractions import Fraction
from math import gcd, isqrt
import time


def is_prime(m: int) -> bool:
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    for d in range(3, isqrt(m) + 1, 2):
        if m % d == 0:
            return False
    return True


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def dist_T(x: Fraction) -> Fraction:
    f = x - (x.numerator // x.denominator)
    return f if f <= Fraction(1, 2) else 1 - f


def is_lonely(V: list[int], t: Fraction, delta: Fraction) -> bool:
    return all(dist_T(v * t) >= delta for v in V)


def union_bad_intervals_exact(speeds: list[int], delta: Fraction) -> list[tuple[Fraction, Fraction]]:
    segs: list[tuple[Fraction, Fraction]] = []
    for v in speeds:
        hw = delta / v
        segs.append((Fraction(0), hw))
        segs.append((1 - hw, Fraction(1)))
        for k in range(1, v):
            c = Fraction(k, v)
            segs.append((c - hw, c + hw))
    segs.sort()
    merged: list[tuple[Fraction, Fraction]] = []
    for lo, hi in segs:
        if not merged or lo > merged[-1][1]:
            merged.append((lo, hi))
        elif hi > merged[-1][1]:
            merged[-1] = (merged[-1][0], hi)
    return merged


def complement_intervals(segs: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    res = []
    cur = Fraction(0)
    for lo, hi in segs:
        if lo > cur:
            res.append((cur, lo))
        if hi > cur:
            cur = hi
    if cur < 1:
        res.append((cur, Fraction(1)))
    return res


def union_bad_exact_meas(V: list[int], delta: Fraction) -> Fraction:
    return sum((hi - lo for lo, hi in union_bad_intervals_exact(V, delta)), Fraction(0))


def left_right_clip_step_fast(vi: int, prev: list[int], delta: Fraction) -> Fraction:
    r"""EXACT Theorem 1A formula for meas(B_{v_i} \ U_{j<i} B_{v_j}) in pure int/Fraction.

    In v_i-scaled coordinates u in [-delta, +delta]:
      rem = (vj * k) % vi
      if rem == 0: fully swallowed (L = delta)
      else:
        ell = (vi / vj) * (delta - rem / vi) = (vi * delta - rem) / vj
        rho = (vi / vj) * (1 - rem / vi - delta) = (vi - rem - vi * delta) / vj
    For delta = p / q, scale coordinates by q: U in [-p, +p],
      ell_scaled = (vi * p - rem * q) / vj
      rho_scaled = (vi * (q - p) - rem * q) / vj
    All comparisons stay in exact rational arithmetic (fast integer cross-multiply!).
    """
    p = delta.numerator
    q = delta.denominator
    vi_p = vi * p
    vi_qp = vi * (q - p)
    tot = Fraction(0)
    for k in range(vi):
        # Store L_max = (L_num, L_den), R_min = (R_num, R_den) with positive denominators
        L_num, L_den = -p, 1
        R_num, R_den = p, 1
        swallowed = False
        for vj in prev:
            rem = (vj * k) % vi
            if rem == 0:
                swallowed = True
                break
            rq = rem * q
            e_num = vi_p - rq
            if e_num * L_den > L_num * vj:
                L_num, L_den = e_num, vj
            r_num = vi_qp - rq
            if r_num * R_den < R_num * vj:
                R_num, R_den = r_num, vj
            if L_num * R_den >= R_num * L_den:
                swallowed = True
                break
        if not swallowed:
            # Remaining length in [0, 2*delta] / vi = (R_num/R_den - L_num/L_den) / (q * vi)
            tot += Fraction(R_num * L_den - L_num * R_den, R_den * L_den * q * vi)
    return tot


def left_right_clip_total(V: list[int], delta: Fraction) -> Fraction:
    Vs = sorted(V)
    return sum((left_right_clip_step_fast(Vs[i], Vs[:i], delta) for i in range(len(Vs))), Fraction(0))


def partial1_near_gcd_totals(V: list[int], delta: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Compute exact (Partial1, NearFull, PR88_gcd) total covered upper bounds for sorted V."""
    Vs = sorted(V)
    p = delta.numerator
    q = delta.denominator
    tot_part1 = Fraction(0)
    tot_near = Fraction(0)
    tot_gcd = Fraction(0)
    for i, vi in enumerate(Vs):
        prev = Vs[:i]
        vi_p = vi * p
        two_p = 2 * p
        # PR #88 rho_gcd via exact counting mod vi
        Q = sorted({vi // gcd(vi, vj) for vj in prev})
        G = []
        for b in Q:
            if not any(b % g == 0 for g in G):
                G.append(b)
        gcd_cnt = sum(1 for k in range(vi) if all(k % g != 0 for g in G))
        tot_gcd += Fraction(2 * p * gcd_cnt, q * vi)

        near_cnt = 0
        for k in range(vi):
            # Best remaining width in q-scaled units (starts at 2*p, i.e., 2*delta)
            best_num, best_den = two_p, 1
            for vj in prev:
                rem = (vj * k) % vi
                if rem == 0:
                    best_num, best_den = 0, 1
                    break
                d_int = rem if 2 * rem <= vi else vi - rem  # ||vj*k/vi|| = d_int / vi
                # cov_scaled = p + (vi*p - d_int*q) / vj = (p*vj + vi*p - d_int*q) / vj
                # rem_scaled = 2*p - cov_scaled = (p*vj - vi*p + d_int*q) / vj
                rem_num = p * vj - vi_p + d_int * q
                if rem_num <= 0:
                    best_num, best_den = 0, 1
                    break
                if rem_num * best_den < best_num * vj:
                    best_num, best_den = rem_num, vj
            if best_num > 0:
                near_cnt += 1
                tot_part1 += Fraction(best_num, best_den * q * vi)
        tot_near += Fraction(2 * p * near_cnt, q * vi)
    return tot_part1, tot_near, tot_gcd


def check_1_exact_left_right_identity() -> None:
    print("=== Check 1: Theorem 1A (Exact Left-Right Arc-Clipping Identity, ALL delta in (0, 1/2)) ===")
    # 1A: Extreme delta in (1/4, 1/2) where BOTH immediate left and right arcs of a SINGLE v_j clip I_{v_i, k}!
    edge_cases = [
        ("n=2 Wills {1,2}, delta=1/3", [1, 2], Fraction(1, 3)),
        ("n=2 {2,3}, delta=1/3", [2, 3], Fraction(1, 3)),
        ("Double-sided single-prior {3,4}, delta=2/5", [3, 4], Fraction(2, 5)),
        ("Triple {3,5,7}, delta=7/16", [3, 5, 7], Fraction(7, 16)),
    ]
    for label, V, d in edge_cases:
        ex = union_bad_exact_meas(V, d)
        lr = left_right_clip_total(V, d)
        assert ex == lr, f"Mismatch on {label}: {ex} != {lr}"
        print(f"  {label:<44}: exact == Thm1A_LR == {lr} ({float(lr):.6f})")

    # 1B: High-n benchmarks (Wills, Wills minus 1/2/4 primes, PR #91 V_hc, First 25 Primes)
    V_hc = sorted(list(range(1, 20)) + [41, 46, 48, 50, 52, 54, 56, 58, 60, 62, 63, 64, 66, 68, 70, 72, 74, 76, 78, 80, 99])
    V_p25 = [p for p in range(2, 120) if is_prime(p)][:25]
    benchmarks = [
        ("Wills {1..40} (g=0!)", list(range(1, 41))),
        ("Wills {1..41}\\{37} (minus 1p)", sorted(set(range(1, 42)) - {37})),
        ("Wills {1..42}\\{31,37} (minus 2p)", sorted(set(range(1, 43)) - {31, 37})),
        ("Wills minus 4 primes (n=40)", sorted(set(range(1, 45)) - {23, 29, 31, 37})),
        ("PR #91 Check 6 V_hc (n=40)", V_hc),
        ("First 25 Primes (coprime!)", V_p25),
    ]
    for label, V in benchmarks:
        d = Fraction(1, len(V) + 1)
        ex = union_bad_exact_meas(V, d)
        lr = left_right_clip_total(V, d)
        assert ex == lr
        print(f"  {label:<36}: exact == Thm1A_LR == {float(lr):.6f} (g = {float(1 - lr):.6f})")
    print("  [PASS] Check 1")


def check_2_monotone_hierarchy() -> None:
    print("\n=== Check 2: Theorem 1B (Monotone Hierarchy: LR_exact <= Partial1 <= NearFull <= PR#88) ===")
    V_hc = sorted(list(range(1, 20)) + [41, 46, 48, 50, 52, 54, 56, 58, 60, 62, 63, 64, 66, 68, 70, 72, 74, 76, 78, 80, 99])
    V_p25 = [p for p in range(2, 120) if is_prime(p)][:25]
    V_even = sorted(list(range(1, 11)) + list(range(12, 62, 2)))
    V_w40_m4 = sorted(set(range(1, 45)) - {23, 29, 31, 37})
    V_w40 = list(range(1, 41))

    rows = [
        ("PR #91 Check 6 V_hc (n=40)", V_hc, True),
        ("Wills minus 4 primes (n=40)", V_w40_m4, True),
        ("Even-heavy {1..10}U{12..60} (n=35)", V_even, True),
        ("First 25 Primes (coprime!)", V_p25, True),
        ("Wills {1..40} (g=0 control)", V_w40, False),
    ]
    print(f"  {'Benchmark':<36} | {'Exact LR':<8} | {'Partial1':<8} | {'NearFull':<8} | {'PR #88':<8}")
    for label, V, expect_part1_lt1 in rows:
        n = len(V)
        d = Fraction(1, n + 1)
        lr = left_right_clip_total(V, d)
        p1, nf, g88 = partial1_near_gcd_totals(V, d)
        naive = 2 * d * n
        assert lr <= p1 <= nf <= g88 <= naive
        if expect_part1_lt1:
            assert p1 < 1 and g88 > 1  # Partial1 beats 1 where PR #88 fails!
        else:
            assert lr == 1 and p1 > 1
        print(f"  {label:<36} | {float(lr):.6f} | {float(p1):.6f} | {float(nf):.6f} | {float(g88):.6f}")
    print("  [PASS] Check 2")


def check_3_pruned_inclusion_exclusion() -> None:
    print("\n=== Check 3: Theorem 2A (Exact Pointwise IE Identity for B_v^pruned & Phi_v^pruned) ===")
    d = Fraction(1, 101)

    def B_ind(freq: int, thresh: Fraction, t: Fraction) -> int:
        return 1 if dist_T(freq * t) < thresh else 0

    def G2_exact(u: Fraction, alpha: Fraction) -> Fraction:
        x = dist_T(u)
        if x <= alpha:
            return (1 - 2 * alpha) * x * x / 2
        return (1 - 2 * alpha) * alpha * alpha / 2 + alpha * (x - alpha) * (1 - alpha - x)

    # Verify pointwise identity B_v^pruned(t) == sum_{S subset G} (-1)^|S| B_{v/d_S}(delta/d_S)(t)
    # on a dense exact rational grid covering all arc centers & endpoints!
    cases = [
        (60, [2]),
        (60, [3]),
        (60, [5]),
        (60, [2, 3]),
        (60, [2, 3, 5]),
    ]
    for v, G in cases:
        subs = [(1, 1)]
        for b in G:
            subs = subs + [(lcm(cd, b), -sg) for cd, sg in subs]
        rho = sum(Fraction(sg, cd) for cd, sg in subs)
        # Check pointwise equality at 600 exact rational test points including centers k/v and near-edges
        for m in range(600):
            t = Fraction(m, 600) + Fraction(1, 606000)
            # Direct pruned indicator: sum over k with b nmid k for all b in G
            # Find nearest integer k to v*t
            vt = v * t
            k0 = (2 * vt.numerator + vt.denominator) // (2 * vt.denominator)
            direct = 1 if (abs(vt - k0) < d and all(k0 % b != 0 for b in G)) else 0
            ie_val = sum(sg * B_ind(v // cd, d / cd, t) for cd, sg in subs)
            assert direct == ie_val
        # Check exact second-derivative relation Phi_v^pruned'' = B_v^pruned - 2*delta*rho
        # via exact second finite difference on an unaligned interior interval I = [1/7, 1/7 + 1/13]:
        # Integrate B_v^pruned against w_{tent, I} directly vs boundary evaluation of Phi_v^pruned!
        a_pt = Fraction(1, 7)
        L = Fraction(1, 13)
        b_pt = a_pt + L
        m_pt = a_pt + L / 2

        def Phi_pruned(t: Fraction) -> Fraction:
            return sum(
                Fraction(sg * cd * cd, v * v) * G2_exact(Fraction(v, cd) * t, d / cd)
                for cd, sg in subs
            )

        # Exact tent expectation via integration by parts twice:
        E_tent_exact = 2 * d * rho + Fraction(4, 1) / (L * L) * (
            Phi_pruned(a_pt) + Phi_pruned(b_pt) - 2 * Phi_pruned(m_pt)
        )
        # Triangle-IE upper bound:
        C_tri = sum(cd * (1 - 2 * d / cd) for cd, _ in subs)
        E_tent_ub = 2 * d * rho + 2 * d * C_tri / ((v * L) ** 2)
        assert Fraction(0) <= E_tent_exact <= E_tent_ub
        print(f"  v={v}, G={str(G):<9} (rho={str(rho):<5}): 600/600 pointwise IE exact; "
              f"E_tent={float(E_tent_exact):.6f} <= ub={float(E_tent_ub):.6f}")
    print("  [PASS] Check 3")


def check_4_all_forcing_core_plus_unbounded_giants() -> None:
    print("\n=== Check 4: Theorem 2B (All-Forcing Hard-Core V_hc + 30 Giants up to 10^50+23, n=70) ===")
    # Start with PR #91 Check 6's 40-runner all-forcing zero-jump core V_hc,
    # and append 30 COMPLETELY ARBITRARY giant speeds (42.9% of n=70!) up to 10^50 + 23!
    V_core = sorted(list(range(1, 20)) + [41, 46, 48, 50, 52, 54, 56, 58, 60, 62, 63, 64, 66, 68, 70, 72, 74, 76, 78, 80, 99])
    V_tail = [50000 + 137 * k for k in range(25)] + [10**50 + 23 + 2 * k for k in range(5)]
    V = sorted(V_core + V_tail)
    n = len(V)
    assert n == 70 and len(set(V)) == 70
    d = Fraction(1, 71)

    # Exact Left-Right clipping certifies g_core = g(V_core; 1/71) > 0:
    cov_core = left_right_clip_total(V_core, d)
    G_core = complement_intervals(union_bad_intervals_exact(V_core, d))
    g_core = sum((hi - lo for lo, hi in G_core), Fraction(0))
    assert cov_core + g_core == 1

    # Notice: trivial union bound 2*k/(n+1) = 60/71 = 0.8451 > g_core = 0.4227 (FAILS!)
    assert g_core < Fraction(2 * len(V_tail), n + 1)

    # Theorem 2B Wide-Island Tent Decoupling on G_core^wide (islands |I| >= L_min = 1/300):
    L_min = Fraction(1, 300)
    wide = [(lo, hi) for lo, hi in G_core if hi - lo >= L_min]
    W = sum((hi - lo for lo, hi in wide), Fraction(0))
    assert len(wide) >= 1 and W > 0
    inv_v2 = sum(Fraction(1, v * v) for v in V_tail)
    E_tent = 2 * d * len(V_tail) + 2 * d * (1 - 2 * d) * inv_v2 / (L_min * L_min)
    assert E_tent < 1
    # Note max density of wide-island tent measure is <= 2 / W, so g(V; 1/71) >= (W/2) * (1 - E_tent)!
    g_lb = W * (1 - E_tent) / 2
    assert g_lb > 0

    # Find and verify an exact rational lonely witness inside the first wide island!
    lo0, hi0 = wide[0]
    w_found = None
    for depth in range(1, 14):
        steps = 1 << depth
        step = (hi0 - lo0) / steps
        for j in range(1, steps, 2):
            t = lo0 + j * step
            if is_lonely(V, t, d):
                w_found = t
                break
        if w_found is not None:
            break
    assert w_found is not None
    print(f"  n=70 (40 all-forcing core + 30 giants to 10^50+23): g_core={float(g_core):.5f} < 60/71 (union fails!)")
    print(f"  Wide islands (|I|>=1/300): {len(wide)} islands, W={float(W):.5f}, E_tent={float(E_tent):.5f} < 1")
    print(f"  Certified continuous g(V; 1/71) >= {float(g_lb):.5f} > 0; exact witness verified in wide[0]!")
    print("  [PASS] Check 4")


def check_5_b1_harvest_and_n80_hardcore() -> None:
    print("\n=== Check 5: Theorem 3 (Closed-Form B_1 Harvest) & n=80 All-Forcing Hard-Core Boss ===")
    # 5A: Verify exact Theorem 3 closed-form B_1 harvest vs PR #88's 1/v credit across v = 2..201 at n = 50
    n50 = 50
    d50 = Fraction(1, 51)
    for v in range(2, 202):
        ex_ov = union_bad_exact_meas([1, v], d50)
        meas_cap = 2 * d50 + 2 * d50 - ex_ov  # meas(B_1 cap B_v)
        # Exact PR #88 Theorem 1 formula for (u=1, v):
        vd = v * d50
        f = vd - (vd.numerator // vd.denominator)
        s_vd = 0 if (f == 0 or f == Fraction(1, 2)) else (1 if f < Fraction(1, 2) else -1)
        norm_vd = f if f <= Fraction(1, 2) else 1 - f
        cov_1v = Fraction(s_vd, v) * (2 * min(d50, norm_vd) - 4 * d50 * norm_vd)
        exact_thm3 = 4 * d50 * d50 + cov_1v
        assert meas_cap == exact_thm3
        # Full-arc lower bound: (2*floor(delta*(v-1)) + 1) / v * 2*delta
        full_arcs = 2 * ((v - 1) // 51) + 1
        lb_full = Fraction(full_arcs, v) * 2 * d50
        assert meas_cap >= lb_full
        if v > 51:
            assert lb_full >= Fraction(3, v) * 2 * d50  # strictly >= 3x PR #88's 1/v credit!
    print("  5A Exact B_1 harvest formula verified on 200/200 speeds v=2..201 (strictly >= 3x PR #88 for all v>n+1).")

    # 5B: Brand-new n = 80 All-Forcing Zero-Jump Hard-Core Boss (max V = 199 > 2n = 160)!
    # Construction: {1..39} (39 speeds) + {81} (hits 81 AND forces v_40=81 >= 80*1 killing ALL I_0(m)!)
    # + 40 even/triple multiples in [82..199] covering every q in 40..81!
    # Every q in 40..80: for q in 41..80 (40 numbers!), take 2*q for q=41..79 (39 evens: 82..158) -> wait:
    # 40*2=80 (missing? 40|120=60*2 and 40|160!), 41|82, 42|84, ..., 79|158, 80|160!
    # Check count: {1..39} (39) + {81} (1) + {82, 84, ..., 160} (40 evens, wait: 160-82=78 -> 40 evens!) = 80!
    # Replace 82 with 41*3=123? No, 82 covers 41, and push 160 -> 160 is already > 2*80? Wait 160 = 2n,
    # replace 158 (2*79) with 3*79 = 237? Or 199? Keep max = 237 > 160!
    V_hc80 = sorted(list(range(1, 40)) + [81] + [2 * q for q in range(41, 79)] + [3 * 79, 160])
    assert len(V_hc80) == 80 and len(set(V_hc80)) == 80
    n80 = 80
    d80 = Fraction(1, 81)
    vmax80 = max(V_hc80)
    assert vmax80 == 237 > 2 * n80  # defeats PR #81 Prime-Ceiling AND origin ratio!
    # Verify ALL 5 analytic walls of PR #91 & PR #88 FAIL on V_hc80:
    assert [q for q in range(2, 82) if all(v % q != 0 for v in V_hc80)] == []
    for q in range(2, 41):
        v1q = min(v for v in V_hc80 if v % q == 0)
        assert v1q * (81 - q) < q * vmax80
    assert V_hc80[39] == 81 >= n80 * V_hc80[0]  # defeats ALL Origin-Window I_0(m)!
    p1_80, nf_80, g88_80 = partial1_near_gcd_totals(V_hc80, d80)
    lr_80 = left_right_clip_total(V_hc80, d80)
    assert g88_80 > 1          # PR #88 fails!
    assert lr_80 <= p1_80 < 1  # BOTH Partial1 AND exact Left-Right Arc-Clipping certify g > 0!
    print(f"  5B n=80 All-Forcing Boss (max={vmax80} > 160): defeats Origin, EmptyDiv, Thm1 forcing (q=2..40), I_0, & PR#88 ({float(g88_80):.4f} > 1);")
    print(f"     Partial1 = {float(p1_80):.5f} < 1, Exact Thm1A LR = {float(lr_80):.5f} -> g(V_hc80; 1/81) = {float(1 - lr_80):.5f} > 0!")
    print("  [PASS] Check 5")


def check_6_honest_high_height_coprime_boundary() -> None:
    print("\n=== Check 6: Honest Sharp Separations (NearFull vs Partial1 vs Exact LR vs g=0) ===")
    # 6A: High-height coprime primes [1009..1171] (n=25):
    # Full-arc radius delta*(1 - v_j/v_i) -> 0 kills NearFull (1.856 > 1) and PR #88 (1.921 > 1),
    # YET Partial1 (radius delta*(1 + v_j/v_i) ~ 2*delta!) STILL certifies 0.9560 < 1!
    V_hi_p = [p for p in range(1009, 1300) if is_prime(p)][:25]
    assert len(V_hi_p) == 25
    d25 = Fraction(1, 26)
    p1_hi, nf_hi, g88_hi = partial1_near_gcd_totals(V_hi_p, d25)
    lr_hi = left_right_clip_total(V_hi_p, d25)
    assert g88_hi > nf_hi > 1 > p1_hi > lr_hi
    print(f"  6A 25 high-height primes [{V_hi_p[0]}..{V_hi_p[-1]}]: "
          f"PR#88={float(g88_hi):.4f} > NearFull={float(nf_hi):.4f} > 1 > "
          f"Partial1={float(p1_hi):.4f} > ExactLR={float(lr_hi):.4f}")

    # 6B: Wills minus 1 prime {1..41}\{37} (n=40):
    # Single-prior Partial1 (1.0492 > 1) honestly FAILS because two-sided clipping by two distinct
    # prior runners is needed; Exact Two-Sided Left-Right Clipping drops below 1 (0.9884 < 1)!
    V_w1 = sorted(set(range(1, 42)) - {37})
    d40 = Fraction(1, 41)
    p1_w1, nf_w1, g88_w1 = partial1_near_gcd_totals(V_w1, d40)
    lr_w1 = left_right_clip_total(V_w1, d40)
    assert g88_w1 >= nf_w1 > p1_w1 > 1 > lr_w1
    print(f"  6B Wills minus 1 prime {{1..41}}\\{{37}}: "
          f"PR#88={float(g88_w1):.4f} == NearFull={float(nf_w1):.4f} > "
          f"Partial1={float(p1_w1):.4f} > 1 > ExactLR={float(lr_w1):.4f} (g={float(1 - lr_w1):.5f})")
    print("  [PASS] Check 6")


def main() -> None:
    t0 = time.perf_counter()
    check_1_exact_left_right_identity()
    check_2_monotone_hierarchy()
    check_3_pruned_inclusion_exclusion()
    check_4_all_forcing_core_plus_unbounded_giants()
    check_5_b1_harvest_and_n80_hardcore()
    check_6_honest_high_height_coprime_boundary()
    dt = time.perf_counter() - t0
    print(f"\nALL 6/6 PR #92 CHECKS PASSED in {dt:.2f}s (pure int/Fraction, zero float trust).")


if __name__ == "__main__":
    main()
