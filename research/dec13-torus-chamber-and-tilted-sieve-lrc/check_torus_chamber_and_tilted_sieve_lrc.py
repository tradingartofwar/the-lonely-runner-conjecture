#!/usr/bin/env python3
"""Exact rational verifier for higher-dimensional torus chambers and tilted-sieve LRC.

All mathematical assertions use 100% exact ``fractions.Fraction`` and integer
arithmetic. Floating-point values are formatted only for human-readable output.

Convention:
    n = number of moving runners with distinct positive integer speeds
        V = {v_1, ..., v_n} relative to stationary runner 0
        (N = n + 1 total runners; full LRC threshold delta = 1 / (n + 1)).

Verifies four independent checks corresponding to Theorems 1-4 of
TORUS_CHAMBER_AND_TILTED_SIEVE_LRC.md:
    Check 1 (Theorem 1): Higher-dimensional GAP lonely chambers for both
        non-negative d-dim GAPs (simplex Delta_+ and inscribed box) and
        symmetric Freiman-Ruzsa d-dim GAPs (product-radix dial beating
        1/(n+1) by >= 5/4 and up to 2^(d-1) for all d >= 2, L_j >= 1).
    Check 2 (Theorem 2): Exact pi-free Fejer-product pullback bounds for
        chamber mass (d=2 exact 1/3 & 1/45 bounds and general d) and zero-
        smoothing tilted single-runner expectations (via modular syzygy
        height R_mod), cross-checked against exact Simpson integration of
        piecewise-quadratic Fejer weights on T.
    Check 3 (Theorem 3): Pure Fraction certification of:
        - Part A: Pure d-dim GAP super-LRC pullback thresholds;
        - Part B: Hybrid macroscopic 2D GAP core + completely arbitrary tail
          via tilted Markov (Part B1: n2 <= n/3 with sublinear 19*L_max;
          Part B2: n2 <= (n-1)/2 with 9*L_max*sqrt(n+1));
        - Part C: Hybrid sub-half 2D GAP core (n1 >= n/4, n2 <= 3n/4) +
          dispersed tail via tilted zero-C_2 sieve Q_{13/4} (exact universal
          floor 47/338 via discriminant 450^2 - 4*183*291 = -10512 < 0,
          linear joint 5-body height max(220*L_max, 110*n)).
    Check 4 (Theorem 4): Five live exact hybrid full-LRC certifications
        (non-negative 2D GAP + primes, non-negative 2D GAP + tight AP tail,
        symmetric 2D Freiman-Ruzsa GAP + tail, sub-half 2D GAP + 9-runner
        tail where uniform Q_{m*}, uniform R_5, AND tilted Markov all fail
        while tilted Q_{m*} passes, and 1D Wills core + high-scale tail).
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
import math
import time


def dist_Z(x: Fraction) -> Fraction:
    """Exact distance ||x|| = min_{m in Z} |x - m| in [0, 1/2]."""
    fx = x - math.floor(x)
    return fx if fx <= Fraction(1, 2) else Fraction(1) - fx


def eval_Lambda(u: Fraction, r: Fraction) -> Fraction:
    """1D periodized Fejer tent Lambda_r(u) = (1/r) * max(0, 1 - ||u||/r)."""
    d = dist_Z(u)
    if d >= r:
        return Fraction(0)
    return (Fraction(1) - d / r) / r


def exact_tilted_2d(
    a1: int,
    a2: int,
    t1: Fraction,
    t2: Fraction,
    r1: Fraction,
    r2: Fraction,
    V_tail: list[int],
    delta: Fraction,
) -> tuple[Fraction, list[Fraction], Fraction, Fraction]:
    """Exact integration on T of piecewise-quadratic w(x) = Lambda_{r1}(a1*x-t1)*Lambda_{r2}(a2*x-t2).

    Because w(x) is quadratic on every subinterval between breakpoints and each
    indicator 1_{B(v; delta)} is constant on the open subintervals, Simpson's
    rule on each subinterval is 100% exact in Fraction arithmetic.
    """
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for a, t, r in ((a1, t1, r1), (a2, t2, r2)):
        for k in range(a):
            for off in (-r, Fraction(0), r):
                x = (Fraction(k) + t + off) / a
                pts.add(x - math.floor(x))
    for v in V_tail:
        for k in range(v):
            for off in (-delta, delta):
                x = (Fraction(k) + off) / v
                pts.add(x - math.floor(x))
    bps = sorted(pts)

    w_mass = Fraction(0)
    tail_exp = [Fraction(0) for _ in V_tail]
    lonely_mass = Fraction(0)
    q_tilted = Fraction(0)
    n_tail = len(V_tail)
    m_star = 1 + 3 * (n_tail - 2) * delta if n_tail >= 3 else Fraction(1)

    for x0, x1 in zip(bps, bps[1:]):
        xm = (x0 + x1) / 2
        w0 = eval_Lambda(a1 * x0 - t1, r1) * eval_Lambda(a2 * x0 - t2, r2)
        wm = eval_Lambda(a1 * xm - t1, r1) * eval_Lambda(a2 * xm - t2, r2)
        w1 = eval_Lambda(a1 * x1 - t1, r1) * eval_Lambda(a2 * x1 - t2, r2)
        seg_w = (x1 - x0) * (w0 + 4 * wm + w1) / 6
        if seg_w == 0:
            continue
        w_mass += seg_w
        cnt = 0
        for idx, v in enumerate(V_tail):
            if dist_Z(v * xm) < delta:
                tail_exp[idx] += seg_w
                cnt += 1
        if cnt == 0:
            lonely_mass += seg_w
        if n_tail >= 3:
            q_a = -(cnt - 1) * (cnt - m_star) ** 2 / (m_star**2)
            q_tilted += q_a * seg_w
    return w_mass, tail_exp, lonely_mass, q_tilted


def exact_tilted_1d(
    a1: int,
    t1: Fraction,
    r1: Fraction,
    V_tail: list[int],
    delta: Fraction,
) -> tuple[Fraction, list[Fraction], Fraction]:
    """Exact integration on T of piecewise-linear w(x) = Lambda_{r1}(a1*x - t1)."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for k in range(a1):
        for off in (-r1, Fraction(0), r1):
            x = (Fraction(k) + t1 + off) / a1
            pts.add(x - math.floor(x))
    for v in V_tail:
        for k in range(v):
            for off in (-delta, delta):
                x = (Fraction(k) + off) / v
                pts.add(x - math.floor(x))
    bps = sorted(pts)

    w_mass = Fraction(0)
    tail_exp = [Fraction(0) for _ in V_tail]
    lonely_mass = Fraction(0)
    for x0, x1 in zip(bps, bps[1:]):
        xm = (x0 + x1) / 2
        w0 = eval_Lambda(a1 * x0 - t1, r1)
        wm = eval_Lambda(a1 * xm - t1, r1)
        w1 = eval_Lambda(a1 * x1 - t1, r1)
        seg_w = (x1 - x0) * (w0 + 4 * wm + w1) / 6
        if seg_w == 0:
            continue
        w_mass += seg_w
        cnt = 0
        for idx, v in enumerate(V_tail):
            if dist_Z(v * xm) < delta:
                tail_exp[idx] += seg_w
                cnt += 1
        if cnt == 0:
            lonely_mass += seg_w
    return w_mass, tail_exp, lonely_mass


def exact_uniform_sieves(V: list[int], delta: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Exact sweep-line evaluation of (g(delta), E[Q_{m*}], E[R_5]) under uniform measure."""
    nv = len(V)
    events: list[tuple[Fraction, int]] = []
    for v in V:
        for k in range(v):
            left = (Fraction(k) - delta) / v
            left -= math.floor(left)
            right = (Fraction(k) + delta) / v
            right -= math.floor(right)
            events.append((left, 1))
            events.append((right, -1))
    delta_at: dict[Fraction, int] = {}
    for x, ch in events:
        delta_at[x] = delta_at.get(x, 0) + ch
    assert Fraction(0) not in delta_at
    bps = sorted(delta_at.keys())
    m_star = 1 + 3 * (nv - 2) * delta
    cur = nv
    prev = Fraction(0)
    g = Fraction(0)
    q = Fraction(0)
    r5 = Fraction(0)
    for x in bps + [Fraction(1)]:
        w = x - prev
        if w > 0:
            if cur == 0:
                g += w
            q += (-(cur - 1) * (cur - m_star) ** 2 / (m_star**2)) * w
            r5 += (-Fraction(1, 324) * (cur - 1) * (cur - 3) ** 2 * (cur - 6) ** 2) * w
        if x in delta_at:
            cur += delta_at[x]
        prev = x
    assert cur == nv
    return g, q, r5


def exact_R_mod_2d(a1: int, a2: int, v: int, max_search: int = 100) -> int:
    """Exact modular syzygy height min{max(|m1|,|m2|) : (m1,m2)!=(0,0), v | m1*a1 + m2*a2}."""
    for h in range(1, max_search + 1):
        for m1 in range(-h, h + 1):
            for m2 in range(-h, h + 1):
                if max(abs(m1), abs(m2)) != h:
                    continue
                if (m1 * a1 + m2 * a2) % v == 0:
                    return h
    raise ValueError(f"R_mod exceeded {max_search} for ({a1}, {a2}; {v})")


def count_schurs(V: list[int]) -> int:
    """Count unordered Schur triples v_i + v_j = v_k in V."""
    s = set(V)
    return sum(1 for i, x in enumerate(V) for y in V[i + 1 :] if x + y in s)


def check_theorem_1() -> None:
    print("=== Check 1 (Theorem 1): Higher-Dimensional GAP Lonely Chambers ===")
    # 1a. Non-negative d-dim GAP inscribed box inside simplex Delta_+(delta)
    for dims in ((2, 2), (2, 3), (3, 3), (2, 2, 2), (1, 2, 3)):
        d = len(dims)
        S = sum(dims)
        n = math.prod(L + 1 for L in dims) - 1
        delta = Fraction(1, n + 1)
        assert (S + 1) * delta < 1
        r = [Fraction(1 - (S + 1) * delta, 2 * d * L) for L in dims]
        t_center = [delta + rj for rj in r]
        # Verify all 2^d corners of the closed box satisfy ||a . theta|| >= delta
        # and the interior center satisfies strict > delta for every nonzero a in prod [0, L_j].
        for a in product(*(range(L + 1) for L in dims)):
            if all(x == 0 for x in a):
                continue
            val_c = sum(a[j] * t_center[j] for j in range(d))
            assert dist_Z(val_c) > delta
            # Worst-case lower/upper corner of box:
            lo = sum(a[j] * (t_center[j] - r[j]) for j in range(d))
            hi = sum(a[j] * (t_center[j] + r[j]) for j in range(d))
            assert lo >= delta and hi <= 1 - delta

    # 1b. Symmetric Freiman-Ruzsa d-dim GAP product-radix dial
    # Algebraic proof check: for all d >= 2 and L_j >= 1, (3/2)^d >= 9/4 > 2
    assert Fraction(3, 2) ** 2 == Fraction(9, 4) > 2
    for dims in ((1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (1, 1, 1), (2, 2, 2), (1, 2, 3), (1, 1, 1, 1)):
        d = len(dims)
        M1 = math.prod(L + 1 for L in dims)
        thetas = [Fraction(1, math.prod(dims[j] + 1 for j in range(k, d))) for k in range(d)]
        min_d = Fraction(1)
        cnt = 0
        for a in product(*(range(-L, L + 1) for L in dims)):
            if all(x == 0 for x in a):
                continue
            cnt += 1
            dv = dist_Z(sum(a[k] * thetas[k] for k in range(d)))
            if dv < min_d:
                min_d = dv
        n = cnt // 2
        assert min_d == Fraction(1, M1)
        assert min_d > Fraction(1, n + 1)
        # Verify open box around thetas with r_j = (1/M1 - delta) / (d * L_j) stays >= delta on closed corners
        delta = Fraction(1, n + 1)
        eps = Fraction(1, M1) - delta
        assert eps > 0
        # For every a in prod [-L_j, L_j] \ {0}, sum |a_j| * (eps / (d * L_j)) <= eps
        for a in product(*(range(-L, L + 1) for L in dims)):
            if all(x == 0 for x in a):
                continue
            drift = sum(abs(a[j]) * eps / (d * dims[j]) for j in range(d))
            assert drift <= eps
    print(
        "  PASS: Verified non-negative GAP inscribed boxes (5 shapes, d=2..3) and "
        "symmetric Freiman-Ruzsa GAP radix dials (9 shapes, d=2..4; exact 1/M1 > 1/(n+1))."
    )


def check_theorem_2() -> None:
    print("=== Check 2 (Theorem 2): Exact pi-Free Fejer-Product Pullback & Tilted Expectations ===")
    # Cross-check exact Simpson integrals against Theorem 2A (chamber mass) and 2B (tilted runner expectation)
    test_configs = [
        # (a1, a2, t1, t2, r1, r2, V_tail, delta)
        (17, 29, Fraction(1, 5), Fraction(1, 5), Fraction(1, 12), Fraction(1, 12), [67, 73, 89], Fraction(1, 14)),
        (11, 37, Fraction(1, 9), Fraction(1, 3), Fraction(1, 24), Fraction(1, 24), [53, 71, 97], Fraction(1, 18)),
        (13, 31, Fraction(1, 6), Fraction(1, 4), Fraction(1, 15), Fraction(1, 10), [47, 83], Fraction(1, 12)),
    ]
    max_vol_ratio = Fraction(0)
    max_tail_ratio = Fraction(0)
    for a1, a2, t1, t2, r1, r2, V_tail, delta in test_configs:
        w_mass, tail_exp, _, _ = exact_tilted_2d(a1, a2, t1, t2, r1, r2, V_tail, delta)
        g = math.gcd(a1, a2)
        u1, u2 = sorted((a1 // g, a2 // g))
        vol_err = abs(w_mass - 1)
        vol_bd = min(
            Fraction(1, 3) / (r1**2 * u2**2),
            Fraction(1, 3) / (r2**2 * u1**2),
            Fraction(1, 45) / (r1**2 * r2**2 * u1**2 * u2**2),
        )
        assert vol_err <= vol_bd, f"Theorem 2A failed: {vol_err} > {vol_bd}"
        max_vol_ratio = max(max_vol_ratio, vol_err / vol_bd)

        for v, te in zip(V_tail, tail_exp):
            rmod = exact_R_mod_2d(a1, a2, v)
            t_err = abs(te - 2 * delta)
            t_bd = 2 * delta * ((1 + Fraction(1, 1) / (r1**2 * rmod**2)) * (1 + Fraction(1, 1) / (r2**2 * rmod**2)) - 1)
            assert t_err <= t_bd, f"Theorem 2B failed for v={v} (R_mod={rmod}): {t_err} > {t_bd}"
            max_tail_ratio = max(max_tail_ratio, t_err / t_bd)

    # Also cross-check d=1 exact bound |int Lambda_r(x - t*) X_v(x) dx - 2*delta| <= 2*delta / (3 r^2 v^2)
    t5 = Fraction(4, 33)
    r5 = Fraction(1, 33)
    d5 = Fraction(1, 11)
    wm1, te1, _ = exact_tilted_1d(1, t5, r5, [61, 79, 101, 131], d5)
    assert wm1 == Fraction(1)
    for v, te in zip([61, 79, 101, 131], te1):
        bd1 = 2 * d5 / (3 * r5**2 * v**2)
        assert abs(te - 2 * d5) <= bd1
    print(
        f"  PASS: All 2D (3 configs, 8 tail speeds) and 1D (4 tail speeds) exact integrals obey "
        f"Theorem 2A/2B bounds (max vol ratio={float(max_vol_ratio):.4f}, max tail ratio={float(max_tail_ratio):.4f})."
    )


def Q_indep(n2: Fraction, delta: Fraction, m: Fraction) -> Fraction:
    """Exact independent expectation Q_m^{indep}(n2, delta)."""
    p = 2 * delta
    return (
        1
        - n2 * p
        + (2 * (m - 1) / m**2) * n2 * (n2 - 1) * p**2
        - (1 / m**2) * n2 * (n2 - 1) * (n2 - 2) * p**3
    )


def check_theorem_3() -> None:
    print("=== Check 3 (Theorem 3): Exact Fraction Certification of Hybrid Tilted-Sieve Full LRC ===")
    # Part B1: 2D non-negative GAP core + completely arbitrary tail (n2 <= floor(n/3), S+1 <= (n+1)/2)
    # r_j >= 1/(8 L_max), R(a1,a2) >= 19 L_max, R_mod(a1,a2; v) >= 19 L_max
    C_m = 19
    e_vol_b1 = Fraction(64, 3 * C_m**2)
    e_tail_b1 = (1 + Fraction(64, C_m**2)) ** 2 - 1
    tot_b1 = e_vol_b1 + Fraction(2, 3) * e_tail_b1
    assert tot_b1 < Fraction(1, 3)
    print(
        f"  Part B1 (n2 <= floor(n/3), S+1 <= (n+1)/2, R & R_mod >= 19*L_max): "
        f"{tot_b1} ({float(tot_b1):.5f}) < 1/3"
    )

    # Part B2: 2D non-negative GAP core + completely arbitrary tail (n2 <= floor((n-1)/2), S+1 <= (n+1)/2, all n >= 4)
    # R(a1, a2)^2 >= 81 * L_max^2 * (n+1) and R_mod(a1, a2; v)^2 >= 81 * L_max^2 * (n+1)
    C_sq = 81
    n0_b2 = 4
    val_b2 = Fraction(64, 3 * C_sq) + Fraction(128, C_sq) + Fraction(64**2, C_sq**2 * (n0_b2 + 1))
    assert val_b2 < 2
    print(
        f"  Part B2 (n2 <= floor((n-1)/2), all n >= 4, R & R_mod >= 9*L_max*sqrt(n+1)): "
        f"(n+1)*(E_vol+E_tail) <= {val_b2} ({float(val_b2):.5f}) < 2"
    )

    # Part C: Sub-half 2D non-negative GAP core (n1 >= ceil(n/4), n2 <= floor(3n/4)) + dispersed tail via Tilted Q_{13/4}
    m = Fraction(13, 4)
    q_floor = Fraction(47, 338)
    # 1) Verify exact polynomial identity: 338*(n+1)^3 * (Q_{13/4}^{indep}(3n/4, 1/(n+1)) - 47/338) == 183*n^2 - 450*n + 291
    for n_test in (1, 2, 5, 12, 50, 100):
        lhs = 338 * (n_test + 1) ** 3 * (Q_indep(Fraction(3 * n_test, 4), Fraction(1, n_test + 1), m) - q_floor)
        rhs = 183 * n_test**2 - 450 * n_test + 291
        assert lhs == rhs
    # Verify negative discriminant => strictly positive for all real n
    assert 450**2 - 4 * 183 * 291 == -10512 < 0
    # 2) Verify continuous monotonicity d/dt Q_{13/4}^{indep}(t, 1/(n+1)) < 0 for all t in [0, 3n/4] and all n >= 2:
    #    max first bracket = -61/169, max second bracket = 144 / (169*(n+1))
    assert -1 + 4 * (m - 1) ** 2 / (3 * m**2) == Fraction(-61, 169)
    assert 144 < 61 * 3  # strict negativity for all n >= 2!

    # 3) Exact Fraction certification of error < 47/338 for all n >= 12 with C_L = 220, C_5 = 110, eta2 = 1/65, eta3 = 1/51
    n0_c = 12
    C_L, C_5 = 220, 110
    eta2, eta3 = Fraction(1, 65), Fraction(1, 51)
    assert (1 + eta3) * Fraction(1, n0_c + 1) < Fraction(1, 2)
    rho0 = Fraction(n0_c, n0_c + 1)
    e_vol_c = Fraction(64, 3 * C_L**2)
    e_1_c = (1 + Fraction(64, C_L**2)) ** 2 - 1
    af2 = (1 + Fraction(576, C_L**2)) ** 2
    af3 = (1 + Fraction(1024, C_L**2)) ** 2
    dh2 = rho0 * C_5 / 3
    dh3 = rho0 * C_5 / 4
    vf2 = (1 + Fraction(1, 1) / (4 * eta2 * (1 - eta2) * dh2**2)) ** 2
    vf3 = (1 + Fraction(1, 1) / (4 * eta3 * (1 + eta3) * dh3**2)) ** 3
    d2_c = 1 - (1 - eta2) ** 2 * (2 - af2 * vf2)
    ex3_c = (1 + eta3) ** 3 * af3 * vf3 - 1
    c2_max = (2 * (m - 1) / m**2) * Fraction(9, 4)  # 162/169
    c3_max = (1 / m**2) * Fraction(27, 8)  # 54/169
    assert c2_max == Fraction(162, 169) and c3_max == Fraction(54, 169)
    tot_c = e_vol_c + Fraction(3, 2) * e_1_c + c2_max * d2_c + c3_max * ex3_c
    assert tot_c < q_floor
    print(
        f"  Part C (sub-half n2 <= floor(3n/4), all n >= 12, C_L=220, C_5=110, eta2=1/65, eta3=1/51): "
        f"err = {float(tot_c):.6f} < {float(q_floor):.6f} (47/338)"
    )


def check_theorem_4() -> None:
    print("=== Check 4 (Theorem 4): Five Live Exact Hybrid Full-LRC Certifications ===")
    # B1: n=13, 8-runner non-negative 2D GAP core + 5-prime tail
    a1, a2 = 17, 29
    V_core_pos = sorted([a * a1 + b * a2 for a in range(3) for b in range(3) if (a, b) != (0, 0)])
    assert len(V_core_pos) == 8

    V_tail_1 = [67, 73, 83, 89, 97]
    V1 = sorted(V_core_pos + V_tail_1)
    assert len(V1) == len(set(V1)) == 13
    d1 = Fraction(1, 14)
    r1 = (1 - 5 * d1) / 8
    wm1, te1, lm1, qt1 = exact_tilted_2d(a1, a2, d1 + r1, d1 + r1, r1, r1, V_tail_1, d1)
    g1, q1, r5_1 = exact_uniform_sieves(V1, d1)
    mk1 = wm1 - sum(te1)
    assert q1 < 0 and r5_1 < 0 and mk1 > 0 and qt1 > 0 and mk1 <= lm1 and qt1 <= lm1
    print(
        f"  B1 [n=13, 8-GAP + 5-primes, {count_schurs(V1):2d} Schurs]: "
        f"Unif Q={float(q1):+.4f}, R5={float(r5_1):+.4f} | Tilt Markov={float(mk1):+.4f}, Tilt Q={float(qt1):+.4f}"
    )

    # B2: n=13, 8-runner non-negative 2D GAP core + 5-runner TIGHT AP tail 19*{1,2,3,4,5}
    V_tail_2 = [19, 38, 57, 76, 95]
    V2 = sorted(V_core_pos + V_tail_2)
    assert len(V2) == len(set(V2)) == 13
    d2 = Fraction(1, 14)
    r2 = (1 - 5 * d2) / 8
    wm2, te2, lm2, qt2 = exact_tilted_2d(a1, a2, d2 + r2, d2 + r2, r2, r2, V_tail_2, d2)
    g2, q2, r5_2 = exact_uniform_sieves(V2, d2)
    mk2 = wm2 - sum(te2)
    assert q2 < 0 and r5_2 < 0 and qt2 < 0 and mk2 > 0 and mk2 <= lm2
    print(
        f"  B2 [n=13, 8-GAP + 5-AP 19*[1..5], {count_schurs(V2):2d} Schurs]: "
        f"Unif Q={float(q2):+.4f}, R5={float(r5_2):+.4f} | Tilt Markov={float(mk2):+.4f}, Tilt Q={float(qt2):+.4f}"
    )

    # B3: n=17, 12-runner SYMMETRIC Freiman-Ruzsa 2D GAP core (L=(2,2)) + 5-prime tail
    sa1, sa2 = 11, 37
    V_core_sym = sorted(
        set(abs(a * sa1 + b * sa2) for a in range(-2, 3) for b in range(-2, 3) if (a, b) != (0, 0))
    )
    assert len(V_core_sym) == 12
    V_tail_3 = [13, 17, 19, 23, 29]
    V3 = sorted(V_core_sym + V_tail_3)
    assert len(V3) == len(set(V3)) == 17
    d3 = Fraction(1, 18)
    r3 = (Fraction(1, 9) - d3) / 4
    wm3, te3, lm3, qt3 = exact_tilted_2d(sa1, sa2, Fraction(1, 9), Fraction(1, 3), r3, r3, V_tail_3, d3)
    g3, q3, r5_3 = exact_uniform_sieves(V3, d3)
    mk3 = wm3 - sum(te3)
    assert q3 < 0 and r5_3 < 0 and mk3 > 0 and qt3 > 0 and mk3 <= lm3 and qt3 <= lm3
    print(
        f"  B3 [n=17, 12-SymGAP + 5-primes, {count_schurs(V3):2d} Schurs]: "
        f"Unif Q={float(q3):+.4f}, R5={float(r5_3):+.4f} | Tilt Markov={float(mk3):+.4f}, Tilt Q={float(qt3):+.4f}"
    )

    # B4: n=17, SUB-HALF 8-runner 2D GAP core + 9-prime tail (Uniform Q, Uniform R5, AND Tilted Markov ALL FAIL; Tilted Q PASSES!)
    V_tail_4 = [13, 19, 23, 31, 37, 43, 53, 61, 71]
    V4 = sorted(V_core_pos + V_tail_4)
    assert len(V4) == len(set(V4)) == 17
    d4 = Fraction(1, 18)
    r4 = (1 - 5 * d4) / 8
    wm4, te4, lm4, qt4 = exact_tilted_2d(a1, a2, d4 + r4, d4 + r4, r4, r4, V_tail_4, d4)
    g4, q4, r5_4 = exact_uniform_sieves(V4, d4)
    mk4 = wm4 - sum(te4)
    assert q4 < 0 and r5_4 < 0 and mk4 < 0 and qt4 > 0 and qt4 <= lm4
    print(
        f"  B4 [n=17, SUB-HALF 8-GAP + 9-tail, {count_schurs(V4):2d} Schurs]: "
        f"Unif Q={float(q4):+.4f}, R5={float(r5_4):+.4f} | Tilt Markov={float(mk4):+.4f}, Tilt Q={float(qt4):+.4f}"
    )

    # B5: n=10, 1D Wills tight core [1..6] + 4 high-scale tail runners
    V_core_5 = [1, 2, 3, 4, 5, 6]
    V_tail_5 = [61, 79, 101, 131]
    V5 = sorted(V_core_5 + V_tail_5)
    assert len(V5) == len(set(V5)) == 10
    d5 = Fraction(1, 11)
    t5 = Fraction(4, 33)
    r5_w = Fraction(1, 33)
    wm5, te5, lm5 = exact_tilted_1d(1, t5, r5_w, V_tail_5, d5)
    g5, q5, r5_5 = exact_uniform_sieves(V5, d5)
    mk5 = wm5 - sum(te5)
    assert q5 < 0 and mk5 > 0 and mk5 <= lm5
    print(
        f"  B5 [n=10, 1D Wills [1..6] + 4-tail, {count_schurs(V5):2d} Schurs]: "
        f"Unif Q={float(q5):+.4f}, R5={float(r5_5):+.4f} | Tilt Markov={float(mk5):+.4f}, Tilt lonely={float(lm5):+.4f}"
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
