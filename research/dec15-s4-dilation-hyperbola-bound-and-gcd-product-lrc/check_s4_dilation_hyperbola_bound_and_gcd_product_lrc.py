#!/usr/bin/env python3
"""Exact pure-Fraction verification for PR #50:
Exact s^{-4} Rational-Limit Dilation Kernel, 6-Line Hyperbola Bound
K_1(x, y) <= 48/7 + 6/(7*x*y), Clamped GCD-Product Energy Criterion,
Unconditional Pairwise-/Near-Coprime Gap Past 1/(2n), Honest Refutation
of PR #46/#47's Naive Height-Only Implication, and Simultaneous Type-I/s^{-4} Vise.

Zero floating-point trust in any assertion (floats used strictly for display).
"""

import math
import time
from fractions import Fraction


# ---------------------------------------------------------------------------
# Pure-Fraction Polynomial Arithmetic (for exact all-integer proofs)
# ---------------------------------------------------------------------------

def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    res = [
        (a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
        for i in range(n)
    ]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_pow(a: list[Fraction], k: int) -> list[Fraction]:
    res = [Fraction(1)]
    base = a[:]
    e = k
    while e > 0:
        if e & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        e >>= 1
    return res


def poly_shift(p: list[Fraction], scale: int, offset: int) -> list[Fraction]:
    """Return polynomial Q(u) = P(scale * u + offset)."""
    res: list[Fraction] = []
    lin = [Fraction(offset), Fraction(scale)]
    for deg, c in enumerate(p):
        if c != 0:
            res = poly_add(res, [c * x for x in poly_pow(lin, deg)])
    return res


# ---------------------------------------------------------------------------
# Exact s^{-4} Kernel K_1(x, y), PR #46 Kernel K_0(x, y), and Type-I rho(V)
# ---------------------------------------------------------------------------

def K1_exact(x: Fraction, y: Fraction) -> Fraction:
    """Exact pure-Fraction s^{-4} kernel K_1(x, y) for 0 < x <= y:
    K_1(x, y) = (16 / (7*x*y)) * sum_{m = floor(y-x)+1}^{floor(2*(x+y))}
                    (1/m^2) * (min(y+x, m)^3 - max(y-x, m/2)^3).
    """
    if x > y:
        x, y = y, x
    a = y - x
    b = y + x
    m1 = max(1, math.floor(a) + 1)
    m2 = math.floor(2 * b)
    if m1 > m2:
        return Fraction(0)
    tot = Fraction(0)
    for m in range(m1, m2 + 1):
        lo = a if a > Fraction(m, 2) else Fraction(m, 2)
        hi = b if b < Fraction(m) else Fraction(m)
        if hi > lo:
            tot += (hi * hi * hi - lo * lo * lo) / Fraction(m * m)
    return Fraction(16, 7) * tot / (x * y)


def K0_exact(x: Fraction, y: Fraction) -> Fraction:
    """Exact pure-Fraction PR #46 s^{-3} kernel K_0(x, y) for comparison."""
    if x > y:
        x, y = y, x
    a = y - x
    b = y + x
    m1 = max(1, math.floor(a) + 1)
    m2 = math.floor(2 * b)
    if m1 > m2:
        return Fraction(0)
    tot = Fraction(0)
    for m in range(m1, m2 + 1):
        lo = a if a > Fraction(m, 2) else Fraction(m, 2)
        hi = b if b < Fraction(m) else Fraction(m)
        if hi > lo:
            tot += (hi * hi - lo * lo) / Fraction(m)
    return Fraction(8, 3) * tot / (x * y)


def M_k1_exact(k: int) -> Fraction:
    """Exact pure-Fraction upper bound M_k^{(1)} = (96/7) * k * sum_{m=k}^{2k-1} 1/m^2."""
    return Fraction(96 * k, 7) * sum(Fraction(1, m * m) for m in range(k, 2 * k))


def D2_phi1_exact(V: list[int], alpha: Fraction) -> Fraction:
    """Exact pure-Fraction s^{-4} averaged dilation sieve D2'_{phi1}(V; alpha/(2n); 2)."""
    n = len(V)
    d0 = alpha / (2 * n)
    tot = Fraction(0)
    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            g = math.gcd(vi, vj)
            u, w = vi // g, vj // g
            if u > w:
                u, w = w, u
            tot += K1_exact(d0 * u, d0 * w)
    return Fraction(1) - d0 * d0 * tot


def D2_phi0_exact(V: list[int], alpha: Fraction) -> Fraction:
    """Exact pure-Fraction PR #46 s^{-3} averaged dilation sieve for comparison."""
    n = len(V)
    d0 = alpha / (2 * n)
    tot = Fraction(0)
    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            g = math.gcd(vi, vj)
            u, w = vi // g, vj // g
            if u > w:
                u, w = w, u
            tot += K0_exact(d0 * u, d0 * w)
    return Fraction(1) - d0 * d0 * tot


def D2_phi1_direct_breakpoint_integral(V: list[int], alpha: Fraction) -> Fraction:
    """Independent exact pure-Fraction evaluation via direct breakpoint integration
    of D_2'(V; delta) against dmu_1(delta) = (24/7) * d0^3 * delta^{-4} ddelta on [d0, 2*d0].
    """
    n = len(V)
    d0 = alpha / (2 * n)
    d1 = 2 * d0
    # Collect all active mode boxes (m/(u+w), m/(w-u)) intersecting [d0, 2*d0]
    events: dict[Fraction, Fraction] = {}
    pts: set[Fraction] = {d0, d1}
    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            g = math.gcd(vi, vj)
            u, w = vi // g, vj // g
            if u > w:
                u, w = w, u
            m_min = max(1, math.floor(d0 * (w - u)) + 1)
            m_max = math.floor(d1 * (u + w))
            for m in range(m_min, m_max + 1):
                a = Fraction(m, u + w)
                b = Fraction(m, w - u)
                lo = d0 if d0 > a else a
                hi = d1 if d1 < b else b
                if hi > lo:
                    wt = Fraction(2 * m, u * w)
                    events[lo] = events.get(lo, Fraction(0)) + wt
                    events[hi] = events.get(hi, Fraction(0)) - wt
                    pts.add(lo)
                    pts.add(hi)
    spts = sorted(pts)
    # Integrate (1 - C) * (24/7) * d0^3 * delta^{-4} ddelta on each subinterval [p_k, p_{k+1}].
    # Note: int_a^b (24/7) * d0^3 * delta^{-4} ddelta = (8/7) * d0^3 * (a^{-3} - b^{-3}).
    cur_c = Fraction(0)
    integral_c = Fraction(0)
    for k in range(len(spts) - 1):
        a = spts[k]
        b = spts[k + 1]
        cur_c += events.get(a, Fraction(0))
        mu_mass = Fraction(8, 7) * (d0 ** 3) * (Fraction(1) / (a ** 3) - Fraction(1) / (b ** 3))
        integral_c += cur_c * mu_mass
    return Fraction(1) - integral_c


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


def exact_rho(V: list[int]) -> Fraction:
    """Exact pure-Fraction Type-I height-density rho(V) = sum_{j=2}^n (1/v_j) sum_{q in D_<(v_j)} phi(q)."""
    Vs = sorted(V)
    rho = Fraction(0)
    for j in range(1, len(Vs)):
        vj = Vs[j]
        D: set[int] = set()
        for i in range(j):
            g = math.gcd(Vs[i], vj)
            if g in D:
                continue
            d = 1
            while d * d <= g:
                if g % d == 0:
                    D.add(d)
                    D.add(g // d)
                d += 1
        rho += Fraction(sum(phi_int(q) for q in D), vj)
    return rho


def E_prod_nz_exact(V: list[int], alpha: Fraction) -> tuple[Fraction, Fraction]:
    """Return exact (E_prod_nz, p_zero) for Theorem 3."""
    n = len(V)
    cap = 2 * alpha * alpha / Fraction(n * n)
    thresh_sum = Fraction(n) / alpha
    e_sum = Fraction(0)
    n_zero = 0
    for i in range(n):
        vi = V[i]
        for j in range(i + 1, n):
            vj = V[j]
            g = math.gcd(vi, vj)
            u, w = vi // g, vj // g
            if Fraction(u + w) <= thresh_sum:
                n_zero += 1
            else:
                inv_uw = Fraction(1, u * w)
                e_sum += cap if cap < inv_uw else inv_uw
    p_zero = Fraction(n_zero, n * (n - 1) // 2)
    return e_sum, p_zero


def exact_lonely_measure_circle(V: list[int], delta: Fraction) -> Fraction:
    """Independent exact pure-Fraction 1D circle sweep for g_V(delta)."""
    segs: list[tuple[Fraction, Fraction]] = []
    for v in V:
        r = delta / v
        if 2 * r >= 1:
            return Fraction(0)
        for a in range(v):
            c = Fraction(a, v)
            lo = c - r
            hi = c + r
            if lo < 0:
                segs.append((Fraction(0), hi))
                segs.append((lo + 1, Fraction(1)))
            elif hi > 1:
                segs.append((lo, Fraction(1)))
                segs.append((Fraction(0), hi - 1))
            else:
                segs.append((lo, hi))
    segs.sort()
    covered = Fraction(0)
    cur_l, cur_r = segs[0]
    for l, r in segs[1:]:
        if l <= cur_r:
            if r > cur_r:
                cur_r = r
        else:
            covered += cur_r - cur_l
            cur_l, cur_r = l, r
    covered += cur_r - cur_l
    return Fraction(1) - covered


def first_primes(count: int) -> list[int]:
    ps: list[int] = []
    x = 2
    while len(ps) < count:
        if all(x % p != 0 for p in ps if p * p <= x):
            ps.append(x)
        x += 1
    return ps


# ---------------------------------------------------------------------------
# Six Exact Pure-Fraction Checks
# ---------------------------------------------------------------------------

def check_1_exact_identity_and_power_laws() -> None:
    print("[Check 1] Exact s^{-4} identity vs. direct breakpoint integration & power-law rational limits")
    A12 = [9, 48, 180, 256, 960, 5120]
    V_ce12 = sorted(A12 + [17 * a for a in A12])
    V_raw_ce12 = [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]
    cases = [
        ("Wills {1..6}", [1, 2, 3, 4, 5, 6], Fraction(101, 100)),
        ("Primes {2,3,5,7,11,13}", [2, 3, 5, 7, 11, 13], Fraction(21, 20)),
        ("Mixed {1,4,9,15,25,36}", [1, 4, 9, 15, 25, 36], Fraction(21, 20)),
        ("Shifted {15..22}", list(range(15, 23)), Fraction(21, 20)),
        ("PR46 V_ce12 (alpha=1.01)", V_ce12, Fraction(101, 100)),
        ("PR47 V_raw_ce12 (alpha=1.05)", V_raw_ce12, Fraction(21, 20)),
    ]
    for name, V, alpha in cases:
        v_mode = D2_phi1_exact(V, alpha)
        v_bp = D2_phi1_direct_breakpoint_integral(V, alpha)
        assert v_mode == v_bp, f"Mismatch on {name}: {v_mode} != {v_bp}"
        print(f"  {name:30s}: exact D2'_phi1 == direct_bp == {float(v_mode):+.6f} (bit-exact Fraction)")

    # Verify exact rational asymptotic limits L_p = 16*(p+2)*(2^p - 1) / (p*(2^(p+2) - 1))
    expected_limits = {
        1: Fraction(48, 7),
        2: Fraction(32, 5),
        3: Fraction(560, 93),
        4: Fraction(40, 7),
    }
    for p, exp_L in expected_limits.items():
        # c_p = (p+2) / (2 * (1 - 2^{-(p+2)})), L_p = 8 * c_p * (1 - 2^{-p}) / p
        c_p = Fraction(p + 2, 2) / (Fraction(1) - Fraction(1, 2 ** (p + 2)))
        L_p = 8 * c_p * (Fraction(1) - Fraction(1, 2 ** p)) / p
        assert L_p == exp_L, f"L_{p} mismatch: {L_p} != {exp_L}"
        dissoc_sq = Fraction(8) / L_p
        print(f"  Power-law p={p} (s^-{p+3}): exact L_{p} = {L_p} ({float(L_p):.6f}), dissoc alpha^2 = {dissoc_sq} (alpha = {math.sqrt(float(dissoc_sq)):.4f})")
    print("  PASS\n")


def check_2_polynomial_proofs_and_hyperbola_bound() -> None:
    print("[Check 2] Exact symbolic polynomial proofs for Theorem 2 & Hyperbola bound K_1(x,y) <= 48/7 + 6/(7xy)")
    c5 = Fraction(7, 240)
    tm1 = [Fraction(-1), Fraction(1)]  # t - 1
    tp1 = [Fraction(1), Fraction(1)]   # t + 1
    t2 = [Fraction(0), Fraction(0), Fraction(1)]

    def g_part_t(s: list[Fraction], o: list[Fraction]) -> list[Fraction]:
        inner = poly_add(
            poly_add([Fraction(2) * x for x in poly_pow(s, 4)], [Fraction(-2, 3) * x for x in poly_pow(s, 2)]),
            [32 * c5],
        )
        return poly_mul(inner, poly_pow(o, 5))

    # 2a. Exact telescoping lemma: g(m-1/2) - g(m+1/2) - 1/m^2 > 0 for ALL m >= 1
    # Numerator N(t) = t^2*(t-1)^5*(t+1)^5 * [g((t-1)/2) - g((t+1)/2) - 4/t^2]
    N_t = poly_add(
        poly_mul(t2, poly_add(g_part_t(tm1, tp1), [-x for x in g_part_t(tp1, tm1)])),
        [Fraction(-4) * x for x in poly_mul(poly_pow(tm1, 5), poly_pow(tp1, 5))],
    )
    # Substitute t = 2m: verify exact quadratic in m^2: 15*N(2m) = 9920 m^4 - 928 m^2 + 60
    N_2m = poly_shift(N_t, 2, 0)
    scaled_N = [15 * x for x in N_2m]
    assert scaled_N == [Fraction(60), Fraction(0), Fraction(-928), Fraction(0), Fraction(9920)], scaled_N
    # Discriminant of 9920 u^2 - 928 u + 60 is (-928)^2 - 4*9920*60 < 0!
    disc = (-928) ** 2 - 4 * 9920 * 60
    assert disc < 0
    print(f"  2a. Telescoping numerator 15*N(2m) = 9920 m^4 - 928 m^2 + 60 (disc={disc} < 0 => >0 for ALL m >= 1)")

    # 2b. Shifted-unit ceiling D_1(r) < 48/7 for ALL r >= 1
    p2r1 = [Fraction(1), Fraction(2)]  # 2r + 1
    p4r1 = [Fraction(1), Fraction(4)]  # 4r + 1
    r2 = [Fraction(0), Fraction(0), Fraction(1)]
    A_r = [Fraction(1), Fraction(0), Fraction(12)]  # 12 r^2 + 1
    lhs_base = [Fraction(-3, 32), Fraction(18, 32), Fraction(-36, 32), Fraction(48, 32)]
    LHS_D = poly_mul(lhs_base, poly_mul(poly_pow(p2r1, 5), poly_pow(p4r1, 5)))
    RHS_D = poly_mul(
        poly_mul([Fraction(1, 4) * x for x in r2], A_r),
        poly_add(g_part_t(p2r1, p4r1), [-x for x in g_part_t(p4r1, p2r1)]),
    )
    DIFF_D = poly_add(LHS_D, [-x for x in RHS_D])
    DIFF_D_shift = poly_shift(DIFF_D, 1, 1)  # r = v + 1
    assert len(DIFF_D_shift) == 10 and all(c > 0 for c in DIFF_D_shift), DIFF_D_shift
    print(f"  2b. D_1(r) < 48/7: shifted poly at r=v+1 has all {len(DIFF_D_shift)} coeffs > 0 (min={min(DIFF_D_shift)})")

    # 2c. Strictly decreasing M_k^(1): k S_k^- - (k+1) S_{k+1}^- > (24k^2 + 32k + 9) / [4k(2k+1)^2(4k+3)] > 0
    for k in range(1, 25):
        Sk = sum(Fraction(1, m * m) for m in range(k, 2 * k))
        Sk1 = sum(Fraction(1, m * m) for m in range(k + 1, 2 * k + 2))
        lb = Fraction(24 * k * k + 32 * k + 9, 4 * k * (2 * k + 1) ** 2 * (4 * k + 3))
        assert k * Sk - (k + 1) * Sk1 > lb > 0
    # Verify exact rational thresholds M_5 < 8, M_6 < 8/1.01^2, M_14 < 8/1.05^2
    assert M_k1_exact(5) < Fraction(8)
    assert M_k1_exact(6) < Fraction(8) / (Fraction(101, 100) ** 2)
    assert M_k1_exact(14) < Fraction(8) / (Fraction(21, 20) ** 2)
    print(
        f"  2c. M_k^(1) thresholds: M_5={float(M_k1_exact(5)):.5f}<8, "
        f"M_6={float(M_k1_exact(6)):.5f}<7.8424 (a=1.01), "
        f"M_14={float(M_k1_exact(14)):.5f}<7.2562 (a=1.05)"
    )

    # 2d. Single-spike excess E(r) < 12/7 for ALL r >= 1
    E1 = Fraction(32, 7) * (Fraction(1) - Fraction(1, 8)) * Fraction(1) - Fraction(24, 7) * (Fraction(1) - Fraction(1, 4))
    assert E1 == Fraction(10, 7) < Fraction(12, 7)
    p2rm1 = [Fraction(-1), Fraction(2)]
    p4rm1 = [Fraction(-1), Fraction(4)]
    LHS_E = poly_mul([Fraction(3), Fraction(12)], poly_mul(poly_pow(p2rm1, 5), poly_pow(p4rm1, 5)))
    RHS_E = poly_mul(
        [Fraction(2), Fraction(-12), Fraction(24)],
        poly_add(g_part_t(p2rm1, p4rm1), [-x for x in g_part_t(p4rm1, p2rm1)]),
    )
    DIFF_E = poly_add(LHS_E, [-x for x in RHS_E])
    DIFF_E_shift = poly_shift(DIFF_E, 1, 2)  # r = v + 2
    assert len(DIFF_E_shift) == 9 and all(c > 0 for c in DIFF_E_shift), DIFF_E_shift
    print(f"  2d. E(r) < 12/7: E(1)=10/7 < 12/7 and shifted poly at r=v+2 has all {len(DIFF_E_shift)} coeffs > 0")

    # 2e. Pointwise pure-Fraction verification of K_1(x,y) <= min(96/7, M_{floor(x+y)}, 48/7 + 6/(7xy))
    xs = [Fraction(a, 12) for a in range(1, 30)] + [Fraction(a, 4) for a in range(11, 25)]
    checked = 0
    for i, x in enumerate(xs):
        for y in xs[i:]:
            val = K1_exact(x, y)
            assert val >= 0
            if x + y <= Fraction(1, 2):
                assert val == 0
            ub_global = Fraction(96, 7)
            ub_hyp = Fraction(48, 7) + Fraction(6, 7) / (x * y)
            assert val <= ub_global
            assert val <= ub_hyp, f"Hyperbola failed at ({x}, {y}): {val} > {ub_hyp}"
            k_sum = math.floor(x + y)
            if k_sum >= 1:
                assert val <= M_k1_exact(k_sum), f"M_k failed at ({x}, {y})"
            checked += 1
    print(f"  2e. Verified exact K_1(x, y) <= min(96/7, M_floor(x+y), 48/7 + 6/(7xy)) on {checked} exact rational pairs")
    print("  PASS\n")


def check_3_gcd_product_energy_and_corollaries() -> None:
    print("[Check 3] Theorem 3: Clamped GCD-Product Energy Criterion & Corollaries 3.2, 3.3")
    ps300 = first_primes(300)
    V_rough100 = [x for x in range(200, 1400) if all(x % p != 0 for p in ps300 if p <= 101)][:100]
    V_sh_primes100 = [p for p in ps300 if p >= 200][:100]
    V_sh_primes50 = [p for p in ps300 if p >= 100][:50]
    V_wills30 = list(range(1, 31))
    V_primes40 = ps300[:40]

    for name, V, alpha in [
        ("101-rough n=100 (a=1.05)", V_rough100, Fraction(21, 20)),
        ("Primes>=200 n=100 (a=1.05)", V_sh_primes100, Fraction(21, 20)),
        ("Primes>=100 n=50 (a=1.05)", V_sh_primes50, Fraction(21, 20)),
        ("Wills {1..30} (a=1.05)", V_wills30, Fraction(21, 20)),
        ("First 40 primes (a=1.01)", V_primes40, Fraction(101, 100)),
    ]:
        n = len(V)
        e_nz, p_zero = E_prod_nz_exact(V, alpha)
        lb = Fraction(1) - Fraction(6, 7) * alpha * alpha * Fraction(n - 1, n) * (Fraction(1) - p_zero) - Fraction(6, 7) * e_nz
        exact_val = D2_phi1_exact(V, alpha)
        assert exact_val >= lb, f"Sound LB violated on {name}: {exact_val} < {lb}"
        print(f"  {name:28s}: E_prod_nz={float(e_nz):.5f}, p_zero={float(p_zero):.4f} | LB={float(lb):+.5f} <= exact={float(exact_val):+.5f}")

    # Corollary 3.2: Pure-rational proof that ALL pairwise-coprime V subset [2n, inf) (n >= 4) satisfy ML(V) > 1.05/(2n)
    # First prove ln(2) < 7/10 in pure Fraction via ln(2) = 2 * sum_{j>=0} 1/((2j+1) * 3^(2j+1)):
    # Tail from j=3 onward: 2 * sum_{j>=3} 1/(7 * 3^(2j+1)) = 2 / (7 * 3^7 * (1 - 1/9)) = 9 / (28 * 3^7) = 1 / (28 * 243)
    ln2_ub = 2 * (Fraction(1, 3) + Fraction(1, 3 * 27) + Fraction(1, 5 * 243)) + Fraction(1, 28 * 243)
    assert ln2_ub < Fraction(7, 10)
    # Check pure-rational inequality (1/2) * (1/(2n) + (1/2)*(7/10))^2 < 7/6 - (21/20)^2 * (n-1)/n for all n >= 4:
    # Constant term: (7/20)^2 / 2 = 49/800 < 7/6 - 441/400 = 77/1200
    assert Fraction(49, 800) < Fraction(7, 6) - Fraction(441, 400)
    # 1/n term at n >= 4: (7/40)/n + (1/8)/n^2 <= (7/40 + 1/32)/n = 33/(160 n) < 441/(400 n)
    assert Fraction(33, 160) < Fraction(441, 400)
    for n in [4, 5, 6, 10, 20, 40]:
        # Worst-case termwise lower bound Vw = {2n} U {2n+1, 2n+3, ..., 4n-3} for any pairwise-coprime V subset [2n, inf):
        Vw = [2 * n] + [2 * n + 2 * k + 1 for k in range(n - 1)]
        e_coprime_ub = sum(
            Fraction(1, Vw[i] * Vw[j]) for i in range(n) for j in range(i + 1, n)
        )
        thresh = Fraction(7, 6) - Fraction(441, 400) * Fraction(n - 1, n)
        assert e_coprime_ub < thresh
        # Also verify actual pairwise-coprime set (primes >= 2n) via exact E_prod_nz_exact:
        V_pc = [p for p in ps300 if p >= 2 * n][:n]
        e_nz_pc, _ = E_prod_nz_exact(V_pc, Fraction(21, 20))
        assert e_nz_pc <= e_coprime_ub < thresh
    print(f"  Cor 3.2 verified: ln(2) < {float(ln2_ub):.6f} < 7/10, 49/800 < 77/1200, 33/160 < 441/400 (ALL n >= 4!)")

    # Corollary 3.3: Pure-Fraction explicit constants at alpha = 101/100 (W = 199, eps = 7/200, eta = 10^-8)
    # and pure pairwise-coprime (W = 139, eps = 4/125, eta = 0)
    # Pure-Fraction upper bound on ln(a/b) for a > b > 0:
    # Using ln(x) = ln(2^k * r) <= k * (7/10) + (r - 1) (since ln(r) <= r - 1 for r >= 1)
    def ln_ub(x: Fraction) -> Fraction:
        k = 0
        r = x
        while r >= Fraction(2):
            r /= 2
            k += 1
        # Even tighter on [1, 2): write r = (1+u)/(1-u) => u = (r-1)/(r+1) < 1/3
        # ln(r) = 2*(u + u^3/3 + u^5/5 + ...) <= 2*(u + u^3/3 + u^5/(5*(1 - u^2)))
        u = (r - 1) / (r + 1)
        u2 = u * u
        ln_r = 2 * (u + u * u2 / 3 + u * u2 * u2 / (5 * (1 - u2)))
        return k * ln2_ub + ln_r

    ps199 = [p for p in ps300 if p <= 199]
    delta199 = Fraction(1)
    for p in ps199:
        delta199 *= Fraction(p - 1, p)
    alpha = Fraction(101, 100)
    eps = Fraction(7, 200)
    sqrt_eta = Fraction(1, 10000)  # eta = 10^-8
    eta = sqrt_eta * sqrt_eta
    r_frac = len(ps199) * sqrt_eta + eps
    ub_near = alpha * alpha * r_frac * (2 - r_frac) + alpha * alpha * eta + Fraction(1, 2) * (delta199 * ln_ub(Fraction(1) / eps)) ** 2
    thresh_101 = Fraction(7, 6) - alpha * alpha
    assert ub_near < thresh_101, f"Cor 3.3 near-coprime failed: {float(ub_near)} >= {float(thresh_101)}"

    ps139 = [p for p in ps300 if p <= 139]
    delta139 = Fraction(1)
    for p in ps139:
        delta139 *= Fraction(p - 1, p)
    eps0 = Fraction(4, 125)
    ub_coprime = alpha * alpha * eps0 * (2 - eps0) + Fraction(1, 2) * (delta139 * ln_ub(Fraction(1) / eps0)) ** 2
    assert ub_coprime < thresh_101
    print(
        f"  Cor 3.3 verified at alpha=1.01 (thresh={float(thresh_101):.5f}): "
        f"W=199, eta=1e-8 -> ub={float(ub_near):.5f}; "
        f"W=139, eta=0 -> ub={float(ub_coprime):.5f}"
    )
    print("  PASS\n")


def check_4_honest_refutation_and_recovery() -> None:
    print("[Check 4] Honest refutation of PR #46/#47 naive height-only implication & 1-line recovery at alpha=1.05")
    ps = first_primes(60)
    V_rough100 = [x for x in range(200, 1400) if all(x % p != 0 for p in ps if p <= 101)][:100]
    n = len(V_rough100)
    assert n == 100
    pairs = n * (n - 1) // 2
    n_zero = 0
    n_red = 0
    for i in range(n):
        for j in range(i + 1, n):
            g = math.gcd(V_rough100[i], V_rough100[j])
            u, w = V_rough100[i] // g, V_rough100[j] // g
            if (u + w) * 101 <= 100 * n:
                n_zero += 1
            elif (u + w) * 101 < 2800 * n:
                n_red += 1
    p_zero = Fraction(n_zero, pairs)
    p_red = Fraction(n_red, pairs)
    rho_val = exact_rho(V_rough100)
    rho_ratio = rho_val / n
    # Confirm refutation of PR #46/#47 naive bridge:
    assert p_zero == 0 and p_zero < Fraction(2701, 10201)
    assert p_red == 1 and p_red > Fraction(9, 100)
    assert rho_ratio < Fraction(1, 101), f"Expected rho/n < 1/101, got {float(rho_ratio)}"
    # Confirm immediate 1-line recovery at alpha = 1.05 via Theorem 3 AND exact D2'_phi1!
    e_nz, pz_105 = E_prod_nz_exact(V_rough100, Fraction(21, 20))
    thresh_105 = Fraction(7, 6) - Fraction(441, 400)
    assert e_nz < thresh_105
    d2_105 = D2_phi1_exact(V_rough100, Fraction(21, 20))
    assert d2_105 > 0
    print(
        f"  V_rough100 (101-rough in [{V_rough100[0]}..{V_rough100[-1]}]): "
        f"p_zero={float(p_zero):.4f}, p_red(H<28n)={float(p_red):.4f}, "
        f"rho/n={float(rho_ratio):.6f} << 1/101={1/101:.6f} (REFUTES naive bridge!)"
    )
    print(
        f"  1-Line Recovery at alpha=1.05: E_prod_nz={float(e_nz):.5f} < {float(thresh_105):.5f}, "
        f"exact D2'_phi1(1.05) = {float(d2_105):+.6f} > 0"
    )
    print("  PASS\n")


def check_5_prior_ces_and_circle_counterchecks() -> None:
    print("[Check 5] Full recovery & margin boost over PR #46 across all 5 prior CEs + exact circle counterchecks")
    A12 = [9, 48, 180, 256, 960, 5120]
    V_ce12 = sorted(A12 + [17 * a for a in A12])
    V_raw_ce12 = [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]
    CE1 = [2, 4, 21, 38, 40, 42, 80, 420, 760, 840, 1600, 16800]
    CE2 = [2, 4, 8, 16, 33, 35, 62, 66, 70, 74, 132, 140, 148, 264, 280, 1023, 1155, 1221, 2310, 2442]
    CE3 = [2, 4, 8, 27, 29, 31, 33, 58, 62, 66, 70, 74, 132, 140, 891, 957, 1023, 1155, 1221, 2310]
    Primes40 = first_primes(40)

    checks = [
        ("PR46 V_ce12", V_ce12, Fraction(101, 100), True),
        ("PR47 V_raw_ce12", V_raw_ce12, Fraction(21, 20), True),
        ("PR45 CE1 (n=12)", CE1, Fraction(101, 100), False),
        ("PR45 CE2 (n=20)", CE2, Fraction(101, 100), False),
        ("PR45 CE3 (n=20)", CE3, Fraction(101, 100), False),
        ("First 40 primes (a=1.10!)", Primes40, Fraction(11, 10), False),
    ]
    for name, V, alpha, do_circle in checks:
        v0 = D2_phi0_exact(V, alpha)
        v1 = D2_phi1_exact(V, alpha)
        assert v1 > 0, f"Expected D2'_phi1 > 0 on {name}, got {float(v1)}"
        msg = f"  {name:26s} alpha={float(alpha):.2f}: PR46(s^-3)={float(v0):+.5f} -> NEW(s^-4)={float(v1):+.5f}"
        if do_circle:
            g_exact = exact_lonely_measure_circle(V, alpha / (2 * len(V)))
            assert g_exact > 0
            msg += f" | circle g_V(d0)={float(g_exact):+.6f} > 0"
        print(msg)
    print("  PASS\n")


def check_6_simultaneous_vise_and_honest_boundary() -> None:
    print("[Check 6] Simultaneous Type-I / s^{-4} Vise on hardest red-team climbers to alpha=1.08 & honest boundary at 1.10")
    climbers = [
        ("Climber a=1.03 (n=16)", [12, 95, 104, 147, 162, 174, 276, 314, 336, 366, 403, 456, 1403, 3145, 11143, 88060], Fraction(103, 100), True),
        ("Climber a=1.05 (n=12)", [7, 10, 36, 39, 95, 105, 218, 220, 221, 337, 342, 1066], Fraction(21, 20), True),
        ("Climber a=1.08 (n=16)", [23, 25, 105, 127, 197, 216, 339, 405, 575, 700, 2268, 2700, 3683, 4531, 9153, 27850], Fraction(27, 25), True),
        ("Boundary a=1.10 (n=12)", [6, 19, 45, 51, 126, 166, 228, 290, 351, 374, 1071, 3320], Fraction(11, 10), False),
    ]
    for name, V, alpha, expect_pos in climbers:
        n = len(V)
        r = exact_rho(V)
        t1 = Fraction(1) - alpha * (Fraction(1) - r / n)
        d2 = D2_phi1_exact(V, alpha)
        best = t1 if t1 > d2 else d2
        if expect_pos:
            assert best > 0, f"Expected vise > 0 on {name}: T1={float(t1)}, D2={float(d2)}"
        else:
            assert t1 < 0 and d2 < 0, f"Expected honest boundary < 0 on {name}"
            g_exact = exact_lonely_measure_circle(V, alpha / (2 * n))
            assert g_exact > 0
            print(
                f"  {name:24s}: T1={float(t1):+.5f}, D2'_phi1={float(d2):+.5f} (honest boundary > sqrt(7/6)=1.0801), "
                f"circle g_V={float(g_exact):+.6f} > 0"
            )
            continue
        print(f"  {name:24s}: T1={float(t1):+.5f}, D2'_phi1={float(d2):+.5f} -> max={float(best):+.5f} > 0")
    print("  PASS\n")


def main() -> None:
    t0 = time.time()
    check_1_exact_identity_and_power_laws()
    check_2_polynomial_proofs_and_hyperbola_bound()
    check_3_gcd_product_energy_and_corollaries()
    check_4_honest_refutation_and_recovery()
    check_5_prior_ces_and_circle_counterchecks()
    check_6_simultaneous_vise_and_honest_boundary()
    print(f"ALL 6 PURE-FRACTION CHECKS PASSED in {time.time() - t0:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
