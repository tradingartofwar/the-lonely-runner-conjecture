#!/usr/bin/env python3
"""Exact rational verifier for Wall-1 overlap anatomy (Cube-GCD <-> Type-I,
single-box small-delta obstruction, two-term Paley-Zygmund floor, linear-in-theta
dense-box escape), the zero-C_2 quadratic sieve Q_{m*}, the Hankel-Stieltjes
moment sieve hierarchy (H_3, H_5, R_5), and zero-dilation explicit 5-body full LRC.

Every mathematical assertion uses 100% exact integer / Fraction arithmetic with
zero uncertified floating-point steps.
"""

from __future__ import annotations

import math
from fractions import Fraction


def falling(a: int, r: int) -> int:
    res = 1
    for i in range(r):
        res *= a - i
    return res


def exact_arc_profile(
    speeds: list[int], delta: Fraction, deduplicate: bool = False
) -> dict[int, Fraction]:
    """Compute exact Lebesgue measure of {x in [0, 1) : count(x) == a}
    for raw Bohr multiplicity N_delta (deduplicate=False) or deduplicated
    Farey-arc multiplicity M_delta (deduplicate=True).
    """
    assert Fraction(0) < delta < Fraction(1, 2)
    arcs: list[tuple[Fraction, Fraction]] = []
    if deduplicate:
        best: dict[Fraction, Fraction] = {}
        for v in speeds:
            hw = delta / v
            for j in range(v):
                c = Fraction(j, v)
                if c not in best or hw > best[c]:
                    best[c] = hw
        arcs = list(best.items())
    else:
        for v in speeds:
            hw = delta / v
            for j in range(v):
                arcs.append((Fraction(j, v), hw))

    events: dict[Fraction, int] = {}

    def add_seg(l: Fraction, r: Fraction) -> None:
        if r <= l:
            return
        events[l] = events.get(l, 0) + 1
        events[r] = events.get(r, 0) - 1

    for c, hw in arcs:
        l, r = c - hw, c + hw
        if l < 0:
            add_seg(Fraction(0), r)
            add_seg(l + 1, Fraction(1))
        elif r > 1:
            add_seg(l, Fraction(1))
            add_seg(Fraction(0), r - 1)
        else:
            add_seg(l, r)

    pts = sorted(set(events.keys()) | {Fraction(0), Fraction(1)})
    prof: dict[int, Fraction] = {}
    cur = 0
    for i in range(len(pts) - 1):
        cur += events.get(pts[i], 0)
        length = pts[i + 1] - pts[i]
        if length > 0:
            prof[cur] = prof.get(cur, Fraction(0)) + length
    assert sum(prof.values(), Fraction(0)) == Fraction(1)
    return prof


def profile_moments(
    prof: dict[int, Fraction], max_r: int
) -> tuple[Fraction, list[Fraction]]:
    g = prof.get(0, Fraction(0))
    moms = [
        sum((mu * falling(a, r) for a, mu in prof.items()), Fraction(0))
        for r in range(max_r + 1)
    ]
    return g, moms


def euler_phi(m: int) -> int:
    res = m
    x = m
    d = 2
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            res -= res // d
        d += 1
    if x > 1:
        res -= res // x
    return res


def normalized_type1_loss(speeds: list[int]) -> tuple[Fraction, list[Fraction]]:
    """Compute exact normalized Type-I loss L(V) = sum_{v in V} S(v), where
    S(v) = (1/v) * sum_{q | v, exists u < v: q | u} phi(q).
    """
    vs = sorted(speeds)
    sv_list: list[Fraction] = []
    for idx, v in enumerate(vs):
        smaller = vs[:idx]
        # Collect all divisors q of v that divide at least one u < v
        d_sum = 0
        d = 1
        divs: list[int] = []
        while d * d <= v:
            if v % d == 0:
                divs.append(d)
                if d * d != v:
                    divs.append(v // d)
            d += 1
        for q in divs:
            if any(u % q == 0 for u in smaller):
                d_sum += euler_phi(q)
        sv_list.append(Fraction(d_sum, v))
    return sum(sv_list, Fraction(0)), sv_list


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


CANONICAL_SETS: list[tuple[str, list[int], bool]] = [
    ("Wills [1..6] (tight)", [1, 2, 3, 4, 5, 6], True),
    ("Wills T1 [1,3,4,7] (tight)", [1, 3, 4, 7], True),
    ("T2 [1,2,3,5,6]", [1, 2, 3, 5, 6], False),
    ("Almost-Wills [1..5,7]", [1, 2, 3, 4, 5, 7], False),
    ("Primes n=6", [2, 3, 5, 7, 11, 13], False),
    ("Primes n=8", [2, 3, 5, 7, 11, 13, 17, 19], False),
    ("Primes n=10", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], False),
    ("Powers of 2 (n=6)", [1, 2, 4, 8, 16, 32], False),
    ("Lacunary [1,3,10,31,97,293]", [1, 3, 10, 31, 97, 293], False),
    ("2-rough [1,3,5,7,9,11]", [1, 3, 5, 7, 9, 11], False),
    ("5-rough [1,7,11,13,17,19]", [1, 7, 11, 13, 17, 19], False),
    ("Shifted AP [3..8]", [3, 4, 5, 6, 7, 8], False),
    ("Big-gap coprime", [17, 43, 101, 257, 613, 1481], False),
]


# ============================================================================
# CHECK 1: Theorem 1 — Wall-1 Structural Anatomy
# ============================================================================
def check_theorem_1() -> None:
    print("=== CHECK 1: Theorem 1 (Wall-1 Overlap Anatomy) ===")

    # 1a. Exact Cube-GCD <= (4/3)*L(V) and Quartic-GCD <= sum S(v)^2 across sets
    extra_sets = [
        ("Box [1..20]", list(range(1, 21))),
        ("3-rough in [1..35]", [x for x in range(1, 36) if x % 2 and x % 3]),
        ("5-rough in [1..50]", [x for x in range(1, 51) if x % 2 and x % 3 and x % 5]),
        ("Divisors of 60", [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60]),
    ]
    all_sets = [(name, vs) for name, vs, _ in CANONICAL_SETS] + extra_sets
    max_cube_ratio = Fraction(0)
    for name, vs in all_sets:
        vs_s = sorted(vs)
        L_val, svs = normalized_type1_loss(vs_s)
        # Verify exact agreement of L(V) with sweep-line Type-I loss at delta = 1/(2n+1)
        d_chk = Fraction(1, 2 * len(vs_s) + 1)
        if max(vs_s) <= 60:
            pr = exact_arc_profile(vs_s, d_chk, False)
            pd = exact_arc_profile(vs_s, d_chk, True)
            _, mr = profile_moments(pr, 1)
            _, md = profile_moments(pd, 1)
            assert (mr[1] - md[1]) == 2 * d_chk * L_val

        cube_sum = Fraction(0)
        quart_sum = Fraction(0)
        for i in range(len(vs_s)):
            for j in range(i + 1, len(vs_s)):
                r = Fraction(math.gcd(vs_s[i], vs_s[j]), vs_s[j])
                cube_sum += r**3
                quart_sum += r**4
        assert cube_sum <= Fraction(4, 3) * L_val
        assert quart_sum <= sum((s * s for s in svs), Fraction(0))
        if L_val > 0 and cube_sum / L_val > max_cube_ratio:
            max_cube_ratio = cube_sum / L_val
    print(
        f"  [PASS] Exact Cube-GCD <= (4/3)*L(V) & Quartic-GCD <= sum S(v)^2 verified "
        f"on {len(all_sets)} sets (max cube/L = {float(max_cube_ratio):.5f} <= 1.33333)."
    )

    # 1b. Single-box small-delta obstruction & two-term Paley-Zygmund Type-II floor
    # Take A = 5-rough in [1..25]: [1, 7, 11, 13, 17, 19, 23] (M = 25, |A| = 7).
    # At delta = 1/(2*M) = 1/50: distinct Farey centers are disjoint => M_delta <= 1
    # everywhere, so L_tot(A; delta) == L_I(A; delta) identically!
    A_rough = [x for x in range(1, 26) if x % 2 and x % 3 and x % 5]
    M_box = 25
    d_small = Fraction(1, 2 * M_box)
    pr_s = exact_arc_profile(A_rough, d_small, False)
    pd_s = exact_arc_profile(A_rough, d_small, True)
    assert max(pd_s.keys()) <= 1
    g_s, mr_s = profile_moments(pr_s, 1)
    _, md_s = profile_moments(pd_s, 1)
    L_tot_single = mr_s[1] - (1 - g_s)
    L_I_single = mr_s[1] - md_s[1]
    assert L_tot_single == L_I_single  # Exact zero Type-II overlap at delta <= 1/(2M)!

    # Now form 5-box coprime dilate of 5-rough A0 = [7, 11, 13] (M0 = 13, |V| = 15):
    # At delta = 1/(2*15) = 1/30 < 1/(2*13) = 1/26, EVERY SINGLE BOX has delta < 1/(2*M0) => L_tot(V_j) == L_I(V_j)!
    A0 = [7, 11, 13]
    M0 = 13
    dilates = [17, 19, 23, 29, 31]
    boxes = [[q * a for a in A0] for q in dilates]
    V_multi = sorted(x for b in boxes for x in b)
    n_multi = len(V_multi)  # 15
    d_multi = Fraction(1, 2 * n_multi)  # 1/30 < 1/(2*13) = 1/26!
    assert d_multi < Fraction(1, 2 * M0)

    # Check each box individually: L_tot(V_j; d_multi) == L_I(V_j; d_multi)
    sum_single_box_tot = Fraction(0)
    for b in boxes:
        pb_r = exact_arc_profile(b, d_multi, False)
        pb_d = exact_arc_profile(b, d_multi, True)
        assert max(pb_d.keys()) <= 1  # ZERO Type-II inside every single box!
        gb, mrb = profile_moments(pb_r, 1)
        _, mdb = profile_moments(pb_d, 1)
        assert mrb[1] - (1 - gb) == mrb[1] - mdb[1]
        sum_single_box_tot += mrb[1] - (1 - gb)

    # Now evaluate global V_multi: two-term floor L_I(V) + PZ(M_delta) <= L_tot(V)!
    pv_r = exact_arc_profile(V_multi, d_multi, False)
    pv_d = exact_arc_profile(V_multi, d_multi, True)
    gv, mrv = profile_moments(pv_r, 1)
    _, mdv = profile_moments(pv_d, 3)
    L_tot_global = mrv[1] - (1 - gv)
    L_I_global = mrv[1] - mdv[1]
    pz_type2 = (mdv[2] * mdv[2]) / (2 * mdv[2] + mdv[3])
    assert L_I_global + pz_type2 <= L_tot_global
    assert L_I_global + pz_type2 > 5 * sum_single_box_tot  # 5.89x jump over single-box sum!
    print(
        f"  [PASS] Single-box obstruction verified (M_delta <= 1, L_tot == L_I inside every box); "
        f"on 5-box dilate sum L_tot(V_j) = {float(sum_single_box_tot):.5f} vs "
        f"global L_I + PZ(M) = {float(L_I_global + pz_type2):.5f} <= L_tot = {float(L_tot_global):.5f}."
    )

    # 1c. Standalone dense-box linear-in-theta prime-modulus escape
    for theta_inv, n_box in [(2, 100), (3, 100), (5, 100), (10, 200), (20, 500)]:
        M_val = theta_inv * n_box
        k = (theta_inv + 1) // 2 + 1  # ceil(1/(2*theta)) + 1
        assert 2 * (k - 1) * n_box >= M_val
        q = 2 * (k - 1) * n_box + 2
        while not is_prime(q):
            q += 1
        assert q > M_val and 2 * (k - 1) * n_box < q - 1
        ml_lb = Fraction(k, q)
        # Strict gain over 1/(2n), linear in theta = 1/theta_inv!
        gain_factor = ml_lb * (2 * n_box) - 1
        assert gain_factor > Fraction(1, theta_inv)  # > theta (approaches 2*theta!)
    print(
        "  [PASS] Standalone dense-box prime-modulus escape verified (strict gain > theta/(2n) "
        "for theta in {1/2, 1/3, 1/5, 1/10, 1/20})."
    )


# ============================================================================
# CHECK 2: Theorem 2 — Zero-C_2 Quadratic Sieve Q_{m*} & 3-Body Cumulant
# ============================================================================
def check_theorem_2() -> None:
    print("\n=== CHECK 2: Theorem 2 (Zero-C_2 Quadratic Sieve Q_{m*} & T_3 Criterion) ===")

    # 2a. Exact identity Q_m(a) = -(a-1)(a-m)^2 / m^2 <= 1_{a=0} for rational m* = (4n-5)/(n+1)
    for n in range(4, 21):
        m = Fraction(4 * n - 5, n + 1)
        c2 = 2 * (m - 1) / (m * m)
        c3 = -Fraction(1) / (m * m)
        for a in range(21):
            val = 1 - a + c2 * falling(a, 2) + c3 * falling(a, 3)
            expected = -((a - 1) * (a - m) ** 2) / (m * m)
            assert val == expected
            assert val <= (1 if a == 0 else 0)

    # 2b. Exact finite-n identity at delta = 1/(n+1) and exact Poisson identity at delta = alpha/n
    for n in range(4, 61):
        p = Fraction(2, n + 1)
        m = 1 + Fraction(3, 2) * (n - 2) * p
        assert m == Fraction(4 * n - 5, n + 1)
        c2_coeff = (2 * (m - 1) - 3 * (n - 2) * p) / (m * m)
        assert c2_coeff == 0
        q_indep = (
            1
            - n * p
            + (2 * (m - 1) / (m * m)) * n * (n - 1) * p**2
            - (1 / (m * m)) * n * (n - 1) * (n - 2) * p**3
        )
        closed = Fraction((n - 1) * (8 * n - 25), (n + 1) * (4 * n - 5) ** 2)
        assert q_indep == closed and closed > 0

    for num in range(1, 10):
        alpha = Fraction(num, 10)
        lam = 2 * alpha
        m_pois = 1 + 3 * alpha
        q_pois = (
            1
            - lam
            + (2 * (m_pois - 1) / (m_pois**2)) * lam**2
            - (1 / (m_pois**2)) * lam**3
        )
        expected_pois = (1 - alpha) * (2 * alpha**2 + 5 * alpha + 1) / (1 + 3 * alpha) ** 2
        assert q_pois == expected_pois and expected_pois > 0

    # 2c. Live exact check on all 13 canonical sets at delta = 1/(n+1)
    t3_certified = 0
    for name, vs, is_tight in CANONICAL_SETS:
        n = len(vs)
        d = Fraction(1, n + 1)
        p = 2 * d
        pr = exact_arc_profile(vs, d, False)
        g, moms = profile_moments(pr, 3)
        C2 = moms[2] - n * (n - 1) * p**2
        T3 = moms[3] - n * (n - 1) * (n - 2) * p**3 - 3 * (n - 2) * p * C2
        m = Fraction(4 * n - 5, n + 1)
        qm_direct = (
            1
            - moms[1]
            + (2 * (m - 1) / (m * m)) * moms[2]
            - (1 / (m * m)) * moms[3]
        )
        qm_zero_c2 = (
            Fraction((n - 1) * (8 * n - 25), (n + 1) * (4 * n - 5) ** 2)
            - (Fraction(n + 1, 4 * n - 5) ** 2) * T3
        )
        assert qm_direct == qm_zero_c2  # Exact zero-C_2 identity!
        assert qm_zero_c2 <= g
        if qm_zero_c2 > 0:
            assert not is_tight and T3 < Fraction((n - 1) * (8 * n - 25), (n + 1) ** 3)
            t3_certified += 1
    assert t3_certified == 3  # Powers of 2 (with huge C_2=+0.712!), Lacunary, Big-gap coprime
    print(
        f"  [PASS] Exact Q_{{m*}} zero-C_2 identity & closed form (n-1)(8n-25)/((n+1)(4n-5)^2) "
        f"verified (n=4..60); live full-LRC T_3 criterion certifies {t3_certified} sets including Powers of 2."
    )


# ============================================================================
# CHECK 3: Theorem 3 — Hankel-Stieltjes Moment Sieve Hierarchy (H_3, H_5, R_5)
# ============================================================================
def check_theorem_3() -> None:
    print("\n=== CHECK 3: Theorem 3 (Hankel-Stieltjes Sieves H_3, H_5 & Integer-Root R_5) ===")

    # 3a. Exact Stirling conversions & Poisson closed forms for H_3 and H_5
    for a in range(15):
        f2, f3, f4, f5 = falling(a, 2), falling(a, 3), falling(a, 4), falling(a, 5)
        assert a * (a - 1) == f2
        assert a**2 * (a - 1) == f3 + 2 * f2
        assert a**3 * (a - 1) == f4 + 5 * f3 + 4 * f2
        assert a**4 * (a - 1) == f5 + 9 * f4 + 19 * f3 + 8 * f2

    for num in range(1, 20):
        lam = Fraction(num, 5)
        s1 = lam**2
        s2 = lam**3 + 2 * lam**2
        s3 = lam**4 + 5 * lam**3 + 4 * lam**2
        s4 = lam**5 + 9 * lam**4 + 19 * lam**3 + 8 * lam**2
        h3 = 1 - lam + (s1 * s1) / s2
        assert h3 == (2 - lam) / (lam + 2)
        det = s2 * s4 - s3 * s3
        assert det == (lam**5) * (lam**2 + 4 * lam + 6)
        h5 = 1 - lam + (s1 * s1 * s4 - 2 * s1 * s2 * s3 + s2**3) / det
        assert h5 == 2 * (3 - lam) / (lam**2 + 4 * lam + 6)

    # 3b. Exact integer-root factorization of R_5 (Poisson-optimal at lam = 2)
    c2, c3, c4, c5 = Fraction(77, 162), Fraction(-23, 162), Fraction(1, 36), Fraction(-1, 324)
    for a in range(26):
        factored = -Fraction((a - 1) * (a - 3) ** 2 * (a - 6) ** 2, 324)
        expanded = (
            1
            - a
            + c2 * falling(a, 2)
            + c3 * falling(a, 3)
            + c4 * falling(a, 4)
            + c5 * falling(a, 5)
        )
        assert factored == expanded
        assert factored <= (1 if a == 0 else 0)
        if a in (0, 1, 3, 6):
            assert factored == (1 if a == 0 else 0)
    assert (1 - 2 + c2 * 4 + c3 * 8 + c4 * 16 + c5 * 32) == Fraction(1, 9)

    # 3c. Live exact H_3(M_delta) <= H_5(M_delta) <= g(delta) on all 13 sets at delta = 1/(n+1)
    exact_hits = 0
    min_capture = Fraction(1)
    for name, vs, is_tight in CANONICAL_SETS:
        d = Fraction(1, len(vs) + 1)
        pd = exact_arc_profile(vs, d, True)
        g = pd.get(0, Fraction(0))
        m1 = sum((mu * a for a, mu in pd.items()), Fraction(0))
        s = {
            j: sum((mu * (a**j) * (a - 1) for a, mu in pd.items() if a >= 2), Fraction(0))
            for j in range(1, 5)
        }
        h3 = 1 - m1 + (s[1] * s[1] / s[2] if s[2] > 0 else Fraction(0))
        det = s[2] * s[4] - s[3] * s[3]
        h5 = (
            1 - m1 + (s[1] ** 2 * s[4] - 2 * s[1] * s[2] * s[3] + s[2] ** 3) / det
            if det > 0
            else h3
        )
        assert h3 <= h5 <= g
        if h5 == g:
            exact_hits += 1
        if is_tight:
            assert g == 0 and h5 == 0
        else:
            assert h5 > 0
            ratio = h5 / g
            if ratio < min_capture:
                min_capture = ratio
    assert exact_hits == 7 and min_capture > Fraction(94, 100)
    print(
        f"  [PASS] Exact H_3 = (2-lam)/(lam+2), H_5 = 2(3-lam)/(lam^2+4lam+6), and "
        f"R_5 = -(a-1)(a-3)^2(a-6)^2/324 verified; H_5(M_delta) hits {exact_hits}/13 exact "
        f"and captures >= {100*float(min_capture):.1f}% of true g across all 11 non-tight sets."
    )


# ============================================================================
# CHECK 4: Theorem 4 — Zero-Dilation Explicit Full LRC & Beyond 1/n via R_5
# ============================================================================
def u_rel(r: int, lam: Fraction, C: Fraction, eta: Fraction) -> Fraction:
    dh = lam * C / Fraction(2 * (r - 1))
    return (1 + eta) ** r * (
        1 + Fraction(1, 4) / (eta * (1 + eta) * dh * dh)
    ) ** (r - 1) - 1


def l_rel(r: int, lam: Fraction, C: Fraction, eta: Fraction) -> Fraction:
    dh = lam * C / Fraction(2 * (r - 1))
    inner = 2 - (1 + Fraction(1, 4) / (eta * (1 - eta) * dh * dh)) ** (r - 1)
    return 1 - (1 - eta) ** r * inner


def h5_witness_coeffs(lam: Fraction) -> tuple[Fraction, Fraction, list[Fraction]]:
    s1 = lam**2
    s2 = lam**3 + 2 * lam**2
    s3 = lam**4 + 5 * lam**3 + 4 * lam**2
    s4 = lam**5 + 9 * lam**4 + 19 * lam**3 + 8 * lam**2
    det = s2 * s4 - s3 * s3
    u1 = (s4 * s1 - s3 * s2) / det
    u2 = (-s3 * s1 + s2 * s2) / det
    vals = [-(a - 1) * (1 - u1 * a - u2 * a * a) ** 2 for a in range(6)]
    d = list(vals)
    cs: list[Fraction] = []
    fact = 1
    for r in range(6):
        if r > 0:
            fact *= r
        cs.append(d[0] / fact)
        d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    return u1, u2, cs


def check_theorem_4() -> None:
    print("\n=== CHECK 4: Theorem 4 (Zero-Dilation Explicit 5-Body Full LRC & Beyond 1/n) ===")

    specs = [
        ("1.00/n (FULL LRC)", Fraction(2, 1), 5, 50, 122, Fraction(1, 149), Fraction(1, 94), Fraction(1, 68)),
        ("1.10/n", Fraction(11, 5), 5, 50, 197, Fraction(1, 265), Fraction(1, 167), Fraction(1, 121)),
        ("1.25/n", Fraction(5, 2), 8, 60, 514, Fraction(1, 787), Fraction(1, 495), Fraction(1, 359)),
        ("1.35/n", Fraction(27, 10), 15, 80, 1002, Fraction(1, 1657), Fraction(1, 1041), Fraction(1, 756)),
    ]

    for label, lam, n_min, N0, C_int, e3, e4, e5 in specs:
        C = Fraction(C_int)
        u1, u2, cs = h5_witness_coeffs(lam)
        c0, c1, c2, c3, c4, c5 = cs
        assert c0 == 1 and c1 == -1 and c2 > 0 and c3 < 0 and c4 > 0 and c5 < 0

        # Verify witness polynomial <= 1_{a=0} on a = 0..20
        for a in range(21):
            w_val = -(a - 1) * (1 - u1 * a - u2 * a * a) ** 2
            exp_val = (
                1 - a + c2 * falling(a, 2) + c3 * falling(a, 3) + c4 * falling(a, 4) + c5 * falling(a, 5)
            )
            assert w_val == exp_val and w_val <= (1 if a == 0 else 0)

        # Verify delta_+ = (1 + eta) * lam / (2*n_min) < 1/2
        for eta in (e3, e4, e5):
            assert Fraction(0) < eta <= Fraction(1, 2)
            assert (1 + eta) * lam / (2 * n_min) < Fraction(1, 2)

        # Exact polynomial lower bound for ALL n >= N0 in t = 1/n:
        # P(t) = a0 + a1*t + a2*t^2 + a3*t^3 + a4*t^4 >= a0 + sum_{ak < 0} ak / N0^k
        a0 = 1 - lam + c2 * lam**2 + c3 * lam**3 + c4 * lam**4 + c5 * lam**5
        a1 = -c2 * lam**2 - 3 * c3 * lam**3 - 6 * c4 * lam**4 - 10 * c5 * lam**5
        a2 = 2 * c3 * lam**3 + 11 * c4 * lam**4 + 35 * c5 * lam**5
        a3 = -6 * c4 * lam**4 - 50 * c5 * lam**5
        a4 = 24 * c5 * lam**5
        pure_lb_N0 = a0 + sum(
            (ak / (Fraction(N0) ** k) for k, ak in enumerate([a1, a2, a3, a4], 1) if ak < 0),
            Fraction(0),
        )

        err2_u = c2 * lam / C
        err3_u = (-c3) * (lam**3) * u_rel(3, lam, C, e3)
        err4_u = c4 * (lam**4) * l_rel(4, lam, C, e4)
        err5_u = (-c5) * (lam**5) * u_rel(5, lam, C, e5)
        err_inf = err2_u + err3_u + err4_u + err5_u
        margin_N0 = pure_lb_N0 - err_inf
        assert margin_N0 > 0

        # Check every finite n in [n_min, N0 - 1] individually with exact p_r(n)
        min_small_margin = None
        for n in range(n_min, N0):
            p2 = Fraction(n - 1, n)
            p3 = p2 * Fraction(n - 2, n)
            p4 = p3 * Fraction(n - 3, n)
            p5 = p4 * Fraction(n - 4, n)
            pure_n = 1 - lam + c2 * p2 * lam**2 + c3 * p3 * lam**3 + c4 * p4 * lam**4 + c5 * p5 * lam**5
            err_n = p2 * err2_u + p3 * err3_u + p4 * err4_u + p5 * err5_u
            m_n = pure_n - err_n
            assert m_n > 0, f"Failed at n={n} for {label}"
            if min_small_margin is None or m_n < min_small_margin:
                min_small_margin = m_n
        assert min_small_margin is not None
        print(
            f"  [PASS] {label:18s} (all n >= {n_min:2d}): C_5 = {C_int:4d}, "
            f"a0 = {str(a0):7s} ({float(a0):.6f}), n>={N0} margin >= {float(margin_N0):.6f}, "
            f"min(n={n_min}..{N0-1}) margin = {float(min_small_margin):.6f}"
        )


def main() -> None:
    check_theorem_1()
    check_theorem_2()
    check_theorem_3()
    check_theorem_4()
    print("\nALL FOUR EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
