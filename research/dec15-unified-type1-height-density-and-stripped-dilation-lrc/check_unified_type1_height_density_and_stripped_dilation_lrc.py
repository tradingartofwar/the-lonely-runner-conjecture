#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #47:
Unified Type-I Height-Density Identity (rho(V)), Stripped Harmonic-Averaged
Dilation on M_delta (D2'_bar^strip), Smith / Paley-Zygmund GCD Lower Bound,
Vertex-Floor Small-Height Obstruction, General-Lambda Harmonic Representation,
and Simultaneous Type-I / Type-II Vise.

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import math
import time
from fractions import Fraction


def phi_int(m: int) -> int:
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


def divisors(m: int) -> list[int]:
    small: list[int] = []
    large: list[int] = []
    d = 1
    while d * d <= m:
        if m % d == 0:
            small.append(d)
            if d * d != m:
                large.append(m // d)
        d += 1
    return small + large[::-1]


def exact_rho_direct(V: list[int]) -> Fraction:
    """Direct exact formula: rho(V) = sum_{j=2}^n (1/v_j) sum_{q in D_<(v_j)} phi(q)."""
    Vs = sorted(V)
    rho = Fraction(0)
    for j in range(1, len(Vs)):
        vj = Vs[j]
        D: set[int] = set()
        for i in range(j):
            g = math.gcd(Vs[i], vj)
            for d in divisors(g):
                D.add(d)
        rho += Fraction(sum(phi_int(q) for q in D), vj)
    return rho


def exact_tau_height_density(heights: list[int]) -> Fraction:
    """Exact natural density of union_{m in heights} m*Z via primitive filtering
    and exact Fraction inclusion-exclusion.
    """
    prim: list[int] = []
    for m in sorted(set(heights)):
        if not any(m % p == 0 for p in prim):
            prim.append(m)
    dens = Fraction(0)

    def rec(idx: int, cur_lcm: int, sign: int) -> None:
        nonlocal dens
        for k in range(idx, len(prim)):
            nl = math.lcm(cur_lcm, prim[k])
            dens += Fraction(sign, nl)
            rec(k + 1, nl, -sign)

    rec(0, 1, 1)
    return dens


def exact_rho_height_density(V: list[int]) -> Fraction:
    """Scale-invariant height-density formula:
    rho(V) = sum_{j=2}^n dens(union_{i < j} w_{ij} Z), w_{ij} = v_j / gcd(v_i, v_j).
    """
    Vs = sorted(V)
    rho = Fraction(0)
    for j in range(1, len(Vs)):
        vj = Vs[j]
        ms = [vj // math.gcd(Vs[i], vj) for i in range(j)]
        rho += exact_tau_height_density(ms)
    return rho


def exact_K_Lambda_mode_sum(x: Fraction, y: Fraction, L: Fraction) -> Fraction:
    """Exact rational evaluation of general-Lambda K_tilde_Lambda(x, y) under
    d mu_L(s) = (2 / (1 - L^{-2})) s^{-3} ds on s in [1, L].
    """
    if x > y:
        x, y = y, x
    yp = x + y
    ym = y - x
    if L * yp <= 1:
        return Fraction(0)
    m_lo = int(ym // 1) + 1
    m_hi = int((L * yp) // 1)
    if m_lo > m_hi:
        return Fraction(0)
    Z = (Fraction(1) - Fraction(1) / (L * L)) / 2
    invL2 = Fraction(1) / (L * L)
    tot = Fraction(0)
    for m in range(m_lo, m_hi + 1):
        a_inv2 = Fraction(1) if m <= yp else (yp * yp) / (m * m)
        b_inv2 = (ym * ym) / (m * m) if (ym > 0 and m <= L * ym) else invL2
        if a_inv2 > b_inv2:
            tot += m * (a_inv2 - b_inv2)
    return (tot / (x * y)) / Z


def exact_K_Lambda_harmonic_integral(x: Fraction, y: Fraction, L: Fraction) -> Fraction:
    """Independent exact Fraction evaluation of:
        K_tilde_Lambda(x, y) = (1 / (2 x y)) * int_{y-x}^{y+x} z * h_L(z) dz,
    where h_L(z) = (8 / (1 - L^{-2})) * sum_{ceil(z) <= m <= floor(L z)} (1 / m).
    """
    if x > y:
        x, y = y, x
    a = y - x
    b = y + x
    if L * b <= 1:
        return Fraction(0)
    pref = Fraction(8) / (Fraction(1) - Fraction(1) / (L * L))
    # Collect all exact jump points of h_L(z) in (a, b):
    # integers m (where ceil(z) jumps) and rationals m / L (where floor(L z) jumps)
    pts = {a, b}
    for m in range(int(a // 1) + 1, int(b // 1) + 1):
        fm = Fraction(m)
        if a < fm < b:
            pts.add(fm)
    for m in range(int((L * a) // 1) + 1, int((L * b) // 1) + 1):
        fm = Fraction(m) / L
        if a < fm < b:
            pts.add(fm)
    spts = sorted(pts)
    integral = Fraction(0)
    for k in range(len(spts) - 1):
        lo, hi = spts[k], spts[k + 1]
        mid = (lo + hi) / 2
        m_start = int(mid // 1) + (0 if mid.denominator == 1 else 1)
        m_end = int((L * mid) // 1)
        if m_end >= m_start:
            h_val = pref * sum(Fraction(1, m) for m in range(m_start, m_end + 1))
            integral += h_val * (hi * hi - lo * lo) / 2
    return integral / (2 * x * y)


def exact_D2p_raw(V: list[int], d0: Fraction, L: Fraction) -> Fraction:
    n = len(V)
    tot = Fraction(0)
    for i in range(n):
        for j in range(i + 1, n):
            g = math.gcd(V[i], V[j])
            tot += exact_K_Lambda_mode_sum(d0 * (V[i] // g), d0 * (V[j] // g), L)
    return Fraction(1) - d0 * d0 * tot


def exact_stripped_centers(V: list[int]) -> list[tuple[Fraction, Fraction]]:
    """Return sorted list of surviving stripped intervals (center c = a/q, radius r = 1/m_q)."""
    centers: dict[Fraction, int] = {}
    for v in sorted(V):
        for k in range(v):
            g = math.gcd(k, v)
            c = Fraction(k // g, v // g)
            if c not in centers:
                centers[c] = v
    return sorted((c, Fraction(1, m_q)) for c, m_q in centers.items())


def exact_D2p_stripped(V: list[int], d0: Fraction, L: Fraction) -> tuple[Fraction, Fraction]:
    """Exact pure-Fraction stripped harmonic-averaged dilation sieve D2'_bar^strip
    on M_delta over [d0, L*d0] using sorted neighbor sweep (exact, fast for M <= 3000).
    Returns (D2'_bar^strip, n_eff = sum r_q = n - rho(V)).
    """
    pts = exact_stripped_centers(V)
    M = len(pts)
    Z = (Fraction(1) - Fraction(1) / (L * L)) / (2 * d0 * d0)
    max_d = 2 * L * d0 / min(V)
    half = Fraction(1, 2)
    tot = Fraction(0)
    for i in range(M):
        c1, r1 = pts[i]
        j = (i + 1) % M
        while j != i:
            c2, r2 = pts[j]
            d = c2 - c1
            if d < 0:
                d += 1
            if d >= max_d:
                break
            if d < half:
                rp = r1 + r2
                if d < L * d0 * rp:
                    rm = abs(r2 - r1)
                    a = max(d0, d / rp)
                    b = min(L * d0, d / rm) if rm > 0 else L * d0
                    if b > a:
                        tot += d * (Fraction(1) / (a * a) - Fraction(1) / (b * b)) / 2
            j = (j + 1) % M
    n_eff = sum((r for _, r in pts), Fraction(0))
    return Fraction(1) - tot / Z, n_eff


def exact_D2p_stripped_direct_integral(V: list[int], d0: Fraction, L: Fraction) -> Fraction:
    """Completely independent pure-Fraction cross-check integrating
    (d * d/dd - 1) E[binom(M_d, 2)] directly between all exact breakpoints.
    """
    pts = exact_stripped_centers(V)
    M = len(pts)
    half = Fraction(1, 2)

    def binom_M(d: Fraction) -> Fraction:
        s = Fraction(0)
        for i in range(M):
            c1, r1 = pts[i]
            for j in range(i + 1, M):
                c2, r2 = pts[j]
                dist = c2 - c1
                if dist > half:
                    dist = Fraction(1) - dist
                rmin = min(r1, r2)
                s += min(2 * rmin * d, max(Fraction(0), d * (r1 + r2) - dist))
        return s

    bks = {d0, L * d0}
    for i in range(M):
        c1, r1 = pts[i]
        for j in range(i + 1, M):
            c2, r2 = pts[j]
            dist = c2 - c1
            if dist > half:
                dist = Fraction(1) - dist
            t1 = dist / (r1 + r2)
            if d0 < t1 < L * d0:
                bks.add(t1)
            if r1 != r2:
                t2 = dist / abs(r2 - r1)
                if d0 < t2 < L * d0:
                    bks.add(t2)
    sbks = sorted(bks)
    Z = (Fraction(1) - Fraction(1) / (L * L)) / (2 * d0 * d0)
    tot = Fraction(0)
    for k in range(len(sbks) - 1):
        a, b = sbks[k], sbks[k + 1]
        fa, fb = binom_M(a), binom_M(b)
        slope = (fb - fa) / (b - a)
        intercept = fa - slope * a
        tot += (-intercept) * (Fraction(1) / (a * a) - Fraction(1) / (b * b)) / 2
    return Fraction(1) - tot / Z


def exact_circle_sweep_g0(V: list[int], d0: Fraction) -> Fraction:
    intervals: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = d0 / v
        for a in range(v):
            c = Fraction(a, v)
            lo, hi = c - r, c + r
            if lo < 0:
                intervals.append((Fraction(0), hi))
                intervals.append((lo + 1, Fraction(1)))
            elif hi > 1:
                intervals.append((lo, Fraction(1)))
                intervals.append((Fraction(0), hi - 1))
            else:
                intervals.append((lo, hi))
    intervals.sort()
    covered = Fraction(0)
    cur_lo, cur_hi = intervals[0]
    for lo, hi in intervals[1:]:
        if lo <= cur_hi:
            if hi > cur_hi:
                cur_hi = hi
        else:
            covered += cur_hi - cur_lo
            cur_lo, cur_hi = lo, hi
    covered += cur_hi - cur_lo
    return Fraction(1) - covered


def check_1_exact_height_density_and_conquest_of_prior_ces() -> None:
    print("[Check 1] Theorem 1: Exact Height-Density Identity rho(V) & Pure Type-I Conquest of PR #45/46 CEs")
    sets = [
        ("Wills {1..12}", list(range(1, 13))),
        ("Divisors of 120 (n=16)", [d for d in range(1, 121) if 120 % d == 0]),
        ("PR45 CE-1 (n=12)", [2, 4, 21, 38, 40, 42, 80, 420, 760, 840, 1600, 16800]),
        ("PR45 CE-2 (n=20)", [2, 4, 8, 16, 33, 35, 62, 66, 70, 74, 132, 140, 148, 264, 280, 1023, 1155, 1221, 2310, 2442]),
        ("PR45 CE-3 (n=20)", [2, 4, 8, 27, 29, 31, 33, 58, 62, 66, 70, 74, 132, 140, 891, 957, 1023, 1155, 1221, 2310]),
        ("PR46 CE-12 (17-adic)", [9, 48, 153, 180, 256, 816, 960, 3060, 4352, 5120, 16320, 87040]),
    ]
    for name, V in sets:
        r_dir = exact_rho_direct(V)
        r_ht = exact_rho_height_density(V)
        assert r_dir == r_ht, f"Mismatch on {name}: {r_dir} vs {r_ht}"
        # Check exact scale-invariance: scaling V by 7 leaves rho identical!
        assert exact_rho_height_density([7 * v for v in V]) == r_ht
        n = len(V)
        alpha_t1 = Fraction(n) / (Fraction(n) - r_ht)
        if "CE" in name:
            assert alpha_t1 > Fraction(111, 100), f"Expected strong Type-I on {name}, got {alpha_t1}"
        print(f"  {name:24s}: exact rho={float(r_ht):.5f}, rho/n={float(r_ht/n):.4f} => PURE TYPE-I alpha >= {float(alpha_t1):.5f}")


def check_2_stripped_harmonic_dilation_and_dominance() -> None:
    print("[Check 2] Theorem 2: Exact Stripped M_delta D2'_bar^strip vs Direct Integral & Dominance")
    # 1) Exact match against completely independent direct breakpoint integral
    for V in [[2, 4, 6, 9], [1, 2, 4, 7, 14], [1, 2, 3, 5, 10, 15]]:
        d0 = Fraction(6, 10 * len(V))  # alpha = 1.20
        for L in [Fraction(3, 2), Fraction(2, 1)]:
            if L * d0 >= Fraction(1, 3):
                continue
            f_strip, n_eff = exact_D2p_stripped(V, d0, L)
            f_direct = exact_D2p_stripped_direct_integral(V, d0, L)
            assert f_strip == f_direct, f"Stripped mismatch on {V}: {f_strip} vs {f_direct}"
            assert n_eff == Fraction(len(V)) - exact_rho_direct(V)
    print("  PASS: Exact Fraction identity verified against direct breakpoint integral on 6 cases.")

    # 2) Dominance D2'_bar^strip >= D2'_bar^raw & huge gains on rational boxes / divisor sets
    dom_sets = [
        ("Wills {1..12}", list(range(1, 13))),
        ("3-smooth (n=12)", sorted({2**a * 3**b for a in range(8) for b in range(6) if 2**a * 3**b <= 100})[:12]),
        ("Divisors of 120 (n=16)", [d for d in range(1, 121) if 120 % d == 0]),
        ("2-layer {1..6}U17*{1..6}", list(range(1, 7)) + [17 * k for k in range(1, 7)]),
        ("Scaled 17-adic (n=10)", [1, 2, 4, 8, 16, 17, 34, 68, 136, 272]),
    ]
    for name, V in dom_sets:
        n = len(V)
        d0 = Fraction(6, 10 * n)  # alpha = 1.20
        L = Fraction(3, 2)
        raw = exact_D2p_raw(V, d0, L)
        strip, n_eff = exact_D2p_stripped(V, d0, L)
        assert strip >= raw, f"Dominance violated on {name}: {strip} < {raw}"
        assert n_eff == Fraction(n) - exact_rho_direct(V)
        print(f"  {name:24s} (a=1.20, L=3/2): RAW={float(raw):+.5f}, STRIPPED={float(strip):+.5f} (gain={float(strip-raw):+.5f})")


def check_3_paley_zygmund_gcd_and_vertex_floor() -> None:
    print("[Check 3] Theorem 3a & 3b: Paley-Zygmund / Smith GCD Bound & Vertex-Floor Obstruction")
    sets = [
        ("Wills {1..15}", list(range(1, 16))),
        ("Divisors of 120 (n=16)", [d for d in range(1, 121) if 120 % d == 0]),
        ("PR46 CE-12 (17-adic)", [9, 48, 153, 180, 256, 816, 960, 3060, 4352, 5120, 16320, 87040]),
        ("PR45 CE-1 (n=12)", [2, 4, 21, 38, 40, 42, 80, 420, 760, 840, 1600, 16800]),
    ]
    for name, V in sets:
        Vs = sorted(V)
        rho_exact = exact_rho_height_density(Vs)
        rho_pz = Fraction(0)
        rho_vfloor = Fraction(0)
        min_w_list: list[int] = []
        for j in range(1, len(Vs)):
            vj = Vs[j]
            M_j = sorted({vj // math.gcd(Vs[i], vj) for i in range(j)})
            tau_ex = exact_tau_height_density(M_j)
            # Paley-Zygmund / Smith GCD lower bound (x_m = 1/m)
            num = sum((Fraction(1, m) for m in M_j), Fraction(0))
            den = sum((Fraction(1, math.lcm(m1, m2)) for m1 in M_j for m2 in M_j), Fraction(0))
            tau_pz = (num * num) / den
            tau_vf = Fraction(1, min(M_j))
            assert tau_vf <= tau_ex and tau_pz <= tau_ex
            rho_pz += tau_pz
            rho_vfloor += tau_vf
            min_w_list.append(min(M_j))
        assert rho_vfloor <= rho_exact and rho_pz <= rho_exact
        # Check Vertex-Floor counting inequality: N_in(K) <= K * rho(V) for K in {2, 5, 10, 20, 50}
        for K in [2, 5, 10, 20, 50]:
            N_in = sum(1 for mw in min_w_list if mw <= K)
            assert Fraction(N_in) <= K * rho_exact
        print(f"  {name:24s}: v_floor={float(rho_vfloor):.4f}, PZ_GCD={float(rho_pz):.4f} (both <= exact rho={float(rho_exact):.4f}; N_in(K) <= K*rho verified)")


def check_4_general_lambda_harmonic_and_zero_zone() -> None:
    print("[Check 4] Theorem 3c: General-Lambda in (1, 2] Harmonic Identity, Global Bound, & Zero-Zone Theorem")
    pairs = [
        (Fraction(1, 5), Fraction(1, 5)),
        (Fraction(1, 10), Fraction(9, 10)),
        (Fraction(3, 10), Fraction(7, 10)),
        (Fraction(1, 20), Fraction(7, 8)),
        (Fraction(1, 4), Fraction(7, 4)),
        (Fraction(2, 3), Fraction(4, 3)),
        (Fraction(1, 12), Fraction(41, 12)),
    ]
    checked = 0
    for L in [Fraction(5, 4), Fraction(3, 2), Fraction(9, 5), Fraction(2, 1)]:
        K_ceil = Fraction(8) / (Fraction(1) - Fraction(1) / (L * L))
        for x, y in pairs:
            km = exact_K_Lambda_mode_sum(x, y, L)
            ki = exact_K_Lambda_harmonic_integral(x, y, L)
            assert km == ki, f"General-L mismatch at L={L}, ({x},{y}): {km} vs {ki}"
            assert Fraction(0) <= km <= K_ceil
            if L * (x + y) <= 1:
                assert km == 0
            checked += 1
    # Check General-Lambda 1-line Zero-Zone Theorem on Wills {1..40} at alpha=1.20, L=3/2
    W40 = list(range(1, 41))
    alpha = Fraction(6, 5)
    L = Fraction(3, 2)
    cnt = sum(1 for i in range(40) for j in range(i + 1, 40) if L * alpha * (W40[i] // math.gcd(W40[i], W40[j]) + W40[j] // math.gcd(W40[i], W40[j])) <= 2 * 40)
    pz = Fraction(cnt, 40 * 39 // 2)
    req = Fraction(1) - (Fraction(1) - Fraction(1) / (L * L)) / (alpha * alpha)
    assert pz >= req  # One-line certified even at L=3/2, alpha=1.20!
    print(f"  PASS: Exact mode-sum == harmonic integral & 0 <= K_L <= 8/(1-L^-2) on {checked} (L, x, y) triples; Wills(40) 1-line certified at L=3/2, a=1.20 (pz={float(pz):.4f} >= {float(req):.4f}).")


def check_5_simultaneous_vise_and_sweep_countercheck() -> None:
    print("[Check 5] Theorem 4a: Simultaneous Type-I / Type-II Vise across families & climbers (up to alpha=1.08)")
    # Hardest climber sets from our combined integer & rational-space search!
    cases = [
        ("Wills {1..15}", list(range(1, 16)), Fraction(108, 100), Fraction(3, 2)),
        ("3-smooth (n=15)", sorted({2**a * 3**b for a in range(8) for b in range(6) if 2**a * 3**b <= 150})[:15], Fraction(108, 100), Fraction(3, 2)),
        ("Divisors of 120 (n=16)", [d for d in range(1, 121) if 120 % d == 0], Fraction(108, 100), Fraction(3, 2)),
        ("First 20 primes", [p for p in range(2, 100) if all(p % d != 0 for d in range(2, int(p**0.5) + 1))][:20], Fraction(108, 100), Fraction(3, 2)),
        ("PR46 CE-12 (17-adic)", [9, 48, 153, 180, 256, 816, 960, 3060, 4352, 5120, 16320, 87040], Fraction(108, 100), Fraction(3, 2)),
        ("Comb climber a=1.08 (n=12)", [8, 9, 13, 57, 59, 60, 117, 156, 234, 240, 260, 720], Fraction(108, 100), Fraction(3, 2)),
        ("Raw CE n=12 at a=1.08", [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116], Fraction(108, 100), Fraction(3, 2)),
    ]
    for name, V, alpha, L in cases:
        n = len(V)
        d0 = alpha / (2 * n)
        rho = exact_rho_height_density(V)
        t1 = Fraction(1) - alpha * (Fraction(1) - rho / n)
        t2 = exact_D2p_raw(V, d0, L)
        mx = max(t1, t2)
        assert mx > 0, f"Combined vise failed on {name}: T1={t1}, T2={t2}"
        print(f"  {name:26s} (a={float(alpha):.2f}, L={L}): T1={float(t1):+.5f}, T2={float(t2):+.5f} => MAX={float(mx):+.5f} > 0")

    # Independent exact circle-sweep countercheck at alpha=1.08
    for name, V in [("Wills {1..12}", list(range(1, 13))), ("First 12 primes", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37])]:
        d0 = Fraction(108, 200 * len(V))
        g0 = exact_circle_sweep_g0(V, d0)
        assert g0 > 0
        print(f"  Sweep countercheck {name:16s}: exact g_V(1.08/(2n)) = {float(g0):.5f} > 0.")


def check_6_honest_raw_boundary_and_stripped_recovery() -> None:
    print("[Check 6] Theorem 4b: Honest Raw Boundary at alpha=1.10, L=3/2 & Exact Stripped M_delta Recovery")
    V_raw_ce12 = [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]
    n = len(V_raw_ce12)
    alpha = Fraction(11, 10)
    L = Fraction(3, 2)
    d0 = alpha / (2 * n)  # 11 / 240
    rho = exact_rho_height_density(V_raw_ce12)
    t1 = Fraction(1) - alpha * (Fraction(1) - rho / n)
    t2_raw = exact_D2p_raw(V_raw_ce12, d0, L)
    t2_strip, n_eff = exact_D2p_stripped(V_raw_ce12, d0, L)
    assert n_eff == Fraction(n) - rho
    assert t1 < 0 and t2_raw < 0, f"Expected raw combined failure at a=1.10, got T1={t1}, T2_raw={t2_raw}"
    assert t2_strip > Fraction(1, 10), f"Expected strong stripped recovery, got {t2_strip}"
    print(f"  V_raw_ce12 at alpha=1.10, L=3/2: T1={float(t1):+.5f} (FAIL), RAW T2={float(t2_raw):+.5f} (FAIL) -> EXACT STRIPPED M_delta = {float(t2_strip):+.6f} (RECOVERED!)")


def main() -> None:
    t0 = time.monotonic()
    check_1_exact_height_density_and_conquest_of_prior_ces()
    check_2_stripped_harmonic_dilation_and_dominance()
    check_3_paley_zygmund_gcd_and_vertex_floor()
    check_4_general_lambda_harmonic_and_zero_zone()
    check_5_simultaneous_vise_and_sweep_countercheck()
    check_6_honest_raw_boundary_and_stripped_recovery()
    dt = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {dt:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
