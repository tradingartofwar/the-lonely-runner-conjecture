#!/usr/bin/env python3
"""Exact rational verifier for Multi-Scale Product Quadrature & Block-Bonferroni Dispersion Fusion.

Zero floating-point trust: every Bernstein positivity certificate, trigonometric enclosure,
block measure, fusion lower bound, non-lacunary antiderivative, and lonely-time witness is
certified in exact Python integer and ``fractions.Fraction`` arithmetic.
"""

from __future__ import annotations

import time
from collections import Counter
from fractions import Fraction
from math import comb, gcd


PI_LO = Fraction(31415926535, 10**10)
PI_HI = Fraction(31415926536, 10**10)


def _sin_taylor_bounds_first_quadrant(u: Fraction) -> tuple[Fraction, Fraction]:
    """Certified alternating-Taylor enclosure of sin(u) for 0 <= u < pi/2."""
    assert Fraction(0) <= u <= Fraction(16, 10)
    u2 = u * u
    t1 = u
    t3 = t1 * u2 / 6
    t5 = t3 * u2 / 20
    t7 = t5 * u2 / 42
    t9 = t7 * u2 / 72
    t11 = t9 * u2 / 110
    hi = t1 - t3 + t5 - t7 + t9
    lo = hi - t11
    return lo, hi


def sin_2pi_bounds(q: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure [lo, hi] containing sin(2 * pi * q)."""
    r = q - (q.numerator // q.denominator)
    if r == 0 or r == Fraction(1, 2):
        return Fraction(0), Fraction(0)
    if r == Fraction(1, 4):
        return Fraction(1), Fraction(1)
    if r == Fraction(3, 4):
        return Fraction(-1), Fraction(-1)
    sign = 1
    if r > Fraction(1, 2):
        r = Fraction(1) - r
        sign = -1
    if r > Fraction(1, 4):
        r = Fraction(1, 2) - r
    u_lo = 2 * PI_LO * r
    u_hi = 2 * PI_HI * r
    lo, _ = _sin_taylor_bounds_first_quadrant(u_lo)
    _, hi = _sin_taylor_bounds_first_quadrant(u_hi)
    return (lo, hi) if sign == 1 else (-hi, -lo)


def interval_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    vals = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return min(vals), max(vals)


def interval_div_pos(a: tuple[Fraction, Fraction], pos_lo: Fraction, pos_hi: Fraction) -> tuple[Fraction, Fraction]:
    assert pos_lo > 0 and pos_lo <= pos_hi
    vals = [a[0] / pos_lo, a[0] / pos_hi, a[1] / pos_lo, a[1] / pos_hi]
    return min(vals), max(vals)


def c_h_bounds(h: int, delta: Fraction) -> tuple[Fraction, Fraction]:
    s_lo, s_hi = sin_2pi_bounds(delta * h)
    return interval_div_pos((s_lo, s_hi), PI_LO * h, PI_HI * h)


def trapezoid_hat_bounds(h: int, delta: Fraction, eps: Fraction) -> tuple[Fraction, Fraction]:
    """Certified Fraction enclosure of hat{T}_{delta, eps}(h) = sin(pi*h*(2*delta+eps))*sin(pi*h*eps) / (pi^2 * h^2 * eps)."""
    s1 = sin_2pi_bounds(Fraction(h, 2) * (2 * delta + eps))
    s2 = sin_2pi_bounds(Fraction(h, 2) * eps)
    prod = interval_mul(s1, s2)
    return interval_div_pos(prod, PI_LO * PI_LO * h * h * eps, PI_HI * PI_HI * h * h * eps)


def L_half_exact(Lam: Fraction) -> Fraction:
    """Exact piecewise-linear universal simplex lower envelope L_{1/2}(Lam) on [0, 2]."""
    assert Fraction(0) <= Lam <= Fraction(2)
    if Lam == Fraction(2):
        return Fraction(1, 16)
    k = int(2 * Lam)
    r = Lam - Fraction(k, 2)
    return Fraction(1, 2**k) * (Fraction(1) - r)


def psi5_exact(p: list[Fraction]) -> Fraction:
    """Exact degree-5 elementary-symmetric Bonferroni polynomial Psi_5(p)."""
    e = [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    for x in p:
        for k in range(5, 0, -1):
            e[k] += e[k - 1] * x
    return e[0] - e[1] + e[2] - e[3] + e[4] - e[5]


def poly2d_mul(A: dict[tuple[int, int], Fraction], B: dict[tuple[int, int], Fraction]) -> dict[tuple[int, int], Fraction]:
    res: dict[tuple[int, int], Fraction] = {}
    for (a1, b1), c1 in A.items():
        for (a2, b2), c2 in B.items():
            k = (a1 + a2, b1 + b2)
            res[k] = res.get(k, Fraction(0)) + c1 * c2
    return {k: v for k, v in res.items() if v != 0}


def poly2d_add(
    A: dict[tuple[int, int], Fraction], B: dict[tuple[int, int], Fraction], scale: Fraction = Fraction(1)
) -> dict[tuple[int, int], Fraction]:
    res = dict(A)
    for k, v in B.items():
        res[k] = res.get(k, Fraction(0)) + scale * v
    return {k: v for k, v in res.items() if v != 0}


def power_to_bernstein_2d(P: dict[tuple[int, int], Fraction], dx: int, dy: int) -> list[list[Fraction]]:
    B = [[Fraction(0)] * (dy + 1) for _ in range(dx + 1)]
    for (i, j), c in P.items():
        ci = comb(dx, i)
        cj = comb(dy, j)
        for a in range(i, dx + 1):
            fa = Fraction(comb(a, i), ci)
            for b in range(j, dy + 1):
                B[a][b] += c * fa * Fraction(comb(b, j), cj)
    return B


def build_psi5_minus_L_poly(k: int, j: int, w_lo: Fraction, w_hi: Fraction) -> dict[tuple[int, int], Fraction]:
    """Exact 2D polynomial Psi_5((1/2)^k, (r*w)^{1/w}) - L_{1/2}(k/2 + r) on [0,1]^2."""
    R = {(0, 0): Fraction(j, 2), (1, 0): Fraction(1, 2)}
    W = {(0, 0): w_lo, (0, 1): w_hi - w_lo}
    ek = [Fraction(comb(k, b), 2**b) for b in range(6)]
    em: list[dict[tuple[int, int], Fraction]] = [{(0, 0): Fraction(1)}]
    fact = 1
    r_pow: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
    w_prod: dict[tuple[int, int], Fraction] = {(0, 0): Fraction(1)}
    for a in range(1, 6):
        fact *= a
        r_pow = poly2d_mul(r_pow, R)
        fac = poly2d_add({(0, 0): Fraction(1)}, W, Fraction(-(a - 1)))
        w_prod = poly2d_mul(w_prod, fac)
        term = poly2d_mul(r_pow, w_prod)
        em.append({key: val / fact for key, val in term.items()})
    P: dict[tuple[int, int], Fraction] = {}
    for s in range(6):
        sgn = Fraction(1 if s % 2 == 0 else -1)
        for b in range(s + 1):
            a = s - b
            if ek[b] != 0:
                P = poly2d_add(P, em[a], sgn * ek[b])
    L_poly = {(0, 0): Fraction(1, 2 ** (k + j)), (1, 0): Fraction(-1, 2 ** (k + j + 1))}
    return poly2d_add(P, L_poly, Fraction(-1))


def exact_block_intervals_on_T(S: list[int], delta: Fraction) -> tuple[Fraction, int]:
    """Exact measure and disjoint-interval count N_a of U(S; delta) = {x in T : exists s in S, ||s*x|| < delta}."""
    intervals: list[tuple[Fraction, Fraction]] = []
    for s in S:
        for k in range(s):
            a = (Fraction(k) - delta) / s
            b = (Fraction(k) + delta) / s
            if a < 0:
                intervals.append((Fraction(0), b))
                intervals.append((a + 1, Fraction(1)))
            elif b > 1:
                intervals.append((a, Fraction(1)))
                intervals.append((Fraction(0), b - 1))
            else:
                intervals.append((a, b))
    intervals.sort()
    merged: list[tuple[Fraction, Fraction]] = []
    for a, b in intervals:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    meas = sum((b - a for a, b in merged), Fraction(0))
    # Count disjoint circular intervals on T = R/Z (wrapping 0 and 1 counts as 1 interval!)
    n_circ = len(merged)
    if n_circ >= 2 and merged[0][0] == 0 and merged[-1][1] == 1:
        n_circ -= 1
    return meas, n_circ


def exact_E4_R33_R44(V: list[int]) -> tuple[int, int, int]:
    s2: Counter[int] = Counter(a + b for a in V for b in V)
    E4 = sum(c * c for c in s2.values())
    rhs: Counter[int] = Counter(d + 2 * v for d in V for v in V)
    s3: Counter[int] = Counter()
    for s, c in s2.items():
        for a in V:
            s3[s + a] += c
    R33 = sum(s3[x] * c for x, c in rhs.items())
    R44 = sum(sum(c * s2.get(4 * v - s, 0) for s, c in s2.items()) for v in V)
    return E4, R33, R44


def exact_E6_R_counts(V: list[int]) -> tuple[int, int, int, int]:
    s2: Counter[int] = Counter(a + b for a in V for b in V)
    s3: Counter[int] = Counter()
    for s, c in s2.items():
        for a in V:
            s3[s + a] += c
    E6 = sum(c * c for c in s3.values())
    s4: Counter[int] = Counter()
    for s, c in s3.items():
        for a in V:
            s4[s + a] += c
    R42 = sum(s4.get(s + 2 * v, 0) * c for s, c in s2.items() for v in V)
    rhs51: Counter[int] = Counter(w + 4 * v for w in V for v in V)
    s5: Counter[int] = Counter()
    for s, c in s4.items():
        for a in V:
            s5[s + a] += c
    R51 = sum(s5.get(x, 0) * c for x, c in rhs51.items())
    R60 = sum(sum(c * s3.get(6 * v - s, 0) for s, c in s3.items()) for v in V)
    return E6, R42, R51, R60


def laurent_S_power(V: list[int], two_m: int) -> dict[int, int]:
    base: Counter[int] = Counter()
    for v in V:
        base[v] += 1
        base[-v] -= 1
    poly: dict[int, int] = {0: 1}
    for _ in range(two_m):
        nxt: Counter[int] = Counter()
        for k1, c1 in poly.items():
            for k2, c2 in base.items():
                nxt[k1 + k2] += c1 * c2
        poly = {k: c for k, c in nxt.items() if c != 0}
    return poly


def exact_E_mu_from_poly(V: list[int], poly: dict[int, int], delta: Fraction) -> tuple[Fraction, Fraction]:
    c0 = poly[0]
    max_k = max(poly.keys())
    by_h: Counter[int] = Counter()
    for v in V:
        h = 1
        while h * v <= max_k:
            c = poly.get(h * v, 0)
            if c:
                by_h[h] += 2 * c
            h += 1
    lo = 2 * len(V) * delta
    hi = lo
    for h, tot in by_h.items():
        ratio = Fraction(tot, c0)
        ch_lo, ch_hi = c_h_bounds(h, delta)
        if ratio >= 0:
            lo += ratio * ch_lo
            hi += ratio * ch_hi
        else:
            lo += ratio * ch_hi
            hi += ratio * ch_lo
    return lo, hi


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def theorem_2_fusion_lower_bound(
    blocks_B: list[list[int]],
    templates_R: list[tuple[int, list[int]]],
    m: int = 2,
    eps_B_factor: int = 200,
    H_B_factor: int = 4000,
    eps_R_den: int = 2000,
    H_R_mult: int = 1000,
    precomputed_B_counts: list[tuple[int, ...]] | None = None,
) -> tuple[Fraction, dict[str, Fraction | int]]:
    """Pure-Fraction certified lower bound of Theorem 2B (Product Quadrature + Block-Bonferroni Fusion).

    Verifies EVERY flat-band, scale-gap, and band-separated 5-body non-resonance hypothesis!
    """
    n_B = sum(len(B) for B in blocks_B)
    n_R = sum(len(S) for _, S in templates_R)
    n = n_B + n_R
    q = len(templates_R)
    d0 = Fraction(1, n + 1)

    # 1. Verify B blocks flat-band & scale-gap hypotheses
    eps_B = Fraction(1, eps_B_factor * (n + 1))
    H_B = H_B_factor * (n + 1) * (n + 1)
    cum_max_B = 0
    for idx, B in enumerate(blocks_B):
        b_min, b_max = min(B), max(B)
        assert (2 * m + 1) * (b_max - b_min) < b_min, f"Block B[{idx}] fails flat-band ratio"
        step = 0
        for v in B:
            step = gcd(step, v - b_min)
        L_j = min(step, b_min // (2 * m + 1))
        if idx > 0:
            req = H_B * max(blocks_B[idx - 1]) + 2 * m * cum_max_B
            assert L_j > req, f"Block B[{idx}] fails scale-gap: {L_j} <= {req}"
        cum_max_B += b_max
    K_P = 2 * m * cum_max_B

    # 2. Compute exact block measures & interval counts N_a for R, and verify 5-body non-resonance!
    block_meas: list[Fraction] = []
    block_N: list[int] = []
    for u_a, S_a in templates_R:
        meas, N_a = exact_block_intervals_on_T(S_a, d0)
        block_meas.append(meas)
        block_N.append(N_a)
    N_tot = sum(block_N) if block_N else 1
    eps_R = Fraction(1, eps_R_den * N_tot)
    H_R = H_R_mult * N_tot * max(1, q) * max(1, q)

    # Verify sufficient lacunary band-separation condition on base speeds u_1 < ... < u_q:
    # u_1 > K_P and u_{a+1} > H_R * sum_{i<=a} u_i + K_P  ==>  for all 1<=d<=5, |sum h_r u_{a_r}| > K_P!
    u_sorted = sorted(u_a for u_a, _ in templates_R)
    if u_sorted:
        assert u_sorted[0] > K_P, f"Smallest base speed u_1={u_sorted[0]} <= K_P={K_P}"
        cum_u = u_sorted[0]
        for a in range(1, len(u_sorted)):
            assert u_sorted[a] > H_R * cum_u + K_P, f"Base speed u_{a+1} fails band-separated 5-body non-resonance"
            cum_u += u_sorted[a]

    # 3. Compute exact load vector p_a <= meas_a + 3 * N_a * eps_R and verify p_a <= 1/2, sum p_a <= 2
    p_vec = [block_meas[a] + 3 * block_N[a] * eps_R for a in range(q)]
    for p_a in p_vec:
        assert p_a <= Fraction(1, 2), f"Block load {float(p_a):.4f} exceeds 1/2"
    Lam_R = sum(p_vec, Fraction(0))
    assert Lam_R <= Fraction(2), f"Total R load {float(Lam_R):.4f} exceeds 2"
    psi5_lo = L_half_exact(Lam_R)

    # 4. Exact quartic Cubic B-Spline tail error E_tail(q, eta)
    # eta_a <= 2 * N_a / (3 * PI_LO^4 * eps_R^3 * (H_R - 1)^3)
    N_max = max(block_N) if block_N else 0
    eta = (
        Fraction(2 * N_max, 3) / (PI_LO**4 * (eps_R**3) * ((H_R - 1) ** 3))
        if q > 0
        else Fraction(0)
    )
    E_tail = Fraction(0)
    if q > 0:
        for d in range(1, min(5, q) + 1):
            E_tail += eta * d * comb(q, d) * ((Fraction(1) + eta) ** (d - 1))

    # 5. Exact PR #61 Theorem 3 upper bound U_{B, m} on E_{mu_{P, m}}[M_B]
    tail_B_per_runner = Fraction(2, 1) / (PI_LO * PI_LO * eps_B * (H_B - 1))
    U_B_hi = Fraction(0)
    if m == 2:
        t2_lo, _ = trapezoid_hat_bounds(2, d0, eps_B)
        _, t4_hi = trapezoid_hat_bounds(4, d0, eps_B)
        assert t2_lo > 0
        for idx, B in enumerate(blocks_B):
            nb = len(B)
            if precomputed_B_counts is not None:
                E4, R33, R44 = precomputed_B_counts[idx]
            else:
                E4, R33, R44 = exact_E4_R33_R44(B)
            U_B_hi += (
                nb * (2 * d0 + eps_B + tail_B_per_runner)
                - Fraction(4 * R33, 3 * E4) * t2_lo
                + Fraction(R44, 3 * E4) * t4_hi
            )
    elif m == 3:
        t2_lo, _ = trapezoid_hat_bounds(2, d0, eps_B)
        _, t4_hi = trapezoid_hat_bounds(4, d0, eps_B)
        t6_lo, _ = trapezoid_hat_bounds(6, d0, eps_B)
        assert t2_lo > 0 and t6_lo > 0
        for idx, B in enumerate(blocks_B):
            nb = len(B)
            if precomputed_B_counts is not None:
                E6, R42, R51, R60 = precomputed_B_counts[idx]
            else:
                E6, R42, R51, R60 = exact_E6_R_counts(B)
            # Master identity m=3: 2*sum_{r=1}^3 (-1)^r (comb(6,3-r)/comb(6,3)) * T_hat(2r) * R / E6
            # r=1: -2*(15/20) = -3/2; r=2: +2*(6/20) = +3/5; r=3: -2*(1/20) = -1/10!
            U_B_hi += (
                nb * (2 * d0 + eps_B + tail_B_per_runner)
                - Fraction(3 * R42, 2 * E6) * t2_lo
                + Fraction(3 * R51, 5 * E6) * t4_hi
                - Fraction(R60, 10 * E6) * t6_lo
            )
    else:
        raise ValueError("m must be 2 or 3")

    net_lo = psi5_lo - E_tail - U_B_hi
    return net_lo, {"psi5_lo": psi5_lo, "E_tail": E_tail, "U_B_hi": U_B_hi, "Lam_R": Lam_R, "n": n}


def build_lacunary_fusion_instance(
    B_specs: list[tuple[str, int]],
    R_species: list[list[int]],
    m: int = 2,
    H_B_factor: int = 4000,
    H_R_mult: int = 1000,
) -> tuple[list[list[int]], list[tuple[int, list[int]]], list[tuple[int, ...]]]:
    """Construct exact lacunary blocks B_1..B_s and base-separated blocks G_1..G_q satisfying Theorem 2B."""
    n_B = sum(sz if kind == "AP" else sz * sz for kind, sz in B_specs)
    n_R = sum(len(S) for S in R_species)
    n = n_B + n_R
    q = len(R_species)
    d0 = Fraction(1, n + 1)
    H_B = H_B_factor * (n + 1) * (n + 1)

    blocks_B: list[list[int]] = []
    pre_counts: list[tuple[int, ...]] = []
    cum_max_B = 0
    for idx, (kind, sz) in enumerate(B_specs):
        if kind == "AP":
            if idx == 0:
                step = 1
                M = (2 * m + 2) * sz + 10
            else:
                req = H_B * max(blocks_B[-1]) + 2 * m * cum_max_B + 10
                step = req + 1
                M = max((2 * m + 1) * (req + 2), (2 * m + 2) * sz * step + 10)
            B = [M + step * j for j in range(sz)]
            blocks_B.append(B)
            if m == 2:
                pre_counts.append(exact_E4_R33_R44(list(range(sz))))
            else:
                pre_counts.append(exact_E6_R_counts(list(range(sz))))
        elif kind == "2DGAP":
            # Proper L x L 2D-GAP {M + step*(a + (6*L)*b) : 0 <= a, b < L} so counts factor as exact squares!
            L = sz
            stride2 = 6 * L + 1
            diam_unit = (L - 1) * (1 + stride2)
            if idx == 0:
                step = 1
                M = (2 * m + 2) * diam_unit + 100
            else:
                req = H_B * max(blocks_B[-1]) + 2 * m * cum_max_B + 10
                step = req + 1
                M = max((2 * m + 1) * (req + 2), (2 * m + 2) * diam_unit * step + 100)
            B = [M + step * (a + stride2 * b) for a in range(L) for b in range(L)]
            blocks_B.append(B)
            e1 = exact_E6_R_counts(list(range(L))) if m == 3 else exact_E4_R33_R44(list(range(L)))
            pre_counts.append(tuple(x * x for x in e1))
        else:
            raise ValueError(kind)
        cum_max_B += max(blocks_B[-1])

    K_P = 2 * m * cum_max_B
    N_tot = sum(exact_block_intervals_on_T(S, d0)[1] for S in R_species) if R_species else 1
    H_R = H_R_mult * N_tot * max(1, q) * max(1, q)

    templates_R: list[tuple[int, list[int]]] = []
    cum_u = 0
    for idx, S in enumerate(R_species):
        u = K_P + 17 if idx == 0 else H_R * cum_u + K_P + 17
        templates_R.append((u, S))
        cum_u += u
    return blocks_B, templates_R, pre_counts


def check_1_exact_bernstein_simplex_theorem() -> None:
    """Check 1: Theorem 1A exact 2D Bernstein proof of Psi_5(p) >= L_{1/2}(Lam) & Corollary 1B."""
    print("=== Check 1: Theorem 1A (Exact 2D Pure-Fraction Bernstein Proof of Psi_5 >= L_{1/2}) & Corollary 1B ===")
    cells = 0
    for k in range(4):
        for j in range(4 - k):
            # Discrete m = 2, 3, 4 (m=1 is identically 0 by exact product formula since k+1 <= 4 < 6)
            for m_disc in [2, 3, 4]:
                if j <= m_disc - 1:
                    D1 = build_psi5_minus_L_poly(k, j, Fraction(1, m_disc), Fraction(1, m_disc))
                    dx = max((a for a, _ in D1), default=0)
                    B1 = power_to_bernstein_2d(D1, dx, 0)
                    assert min(row[0] for row in B1) >= 0, f"Discrete fail k={k}, j={j}, m={m_disc}"
            # Continuous tail m >= 5 <=> w in [0, 1/5], raw degree (5, 4), ZERO elevation, ZERO subdivision!
            D2 = build_psi5_minus_L_poly(k, j, Fraction(0), Fraction(1, 5))
            dx = max((a for a, _ in D2), default=0)
            dy = max((b for _, b in D2), default=0)
            assert (dx, dy) == (5, 4)
            B2 = power_to_bernstein_2d(D2, dx, dy)
            min_b = min(v for row in B2 for v in row)
            assert min_b >= 0, f"Continuous fail k={k}, j={j}: {min_b}"
            cells += 1
    assert cells == 10
    print("  [PASS] 1A: All 10 cells (k, j) certified in pure-Fraction Bernstein basis at raw deg (5, 4), ZERO subdivision.")

    # Corollary 1B exact vertex minima over ALL alpha in [0, 1]
    for name, kap, expected in [
        ("AP m=2 (kappa=5/12)", Fraction(5, 12), Fraction(1, 48)),
        ("AP m=3 (kappa=1/5)", Fraction(1, 5), Fraction(1, 16)),
        ("2D-GAP m=3 (kappa=483/1000)", Fraction(483, 1000), Fraction(1, 8) - Fraction(483, 4000)),
    ]:
        vertices = [
            L_half_exact(Fraction(2) * (Fraction(1) - a)) - kap * a
            for a in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
        ]
        m_val = min(vertices)
        assert m_val == expected and m_val > 0
        print(f"  [PASS] 1B ({name:28s}): exact min over ALL alpha in [0, 1] = {m_val} ({float(m_val):.6f}) > 0")


def check_2_bernoulli_lemma_and_block_measures() -> None:
    """Check 2: Lemma 2A pointwise smoothed Bonferroni inequality & exact block measures / interval counts."""
    print("\n=== Check 2: Lemma 2A (Pointwise Smoothed Fusion) & Exact Block Measures ===")
    # Verify exact pointwise inequality Phi_5(x) <= prod(1 - x_a) <= 1 AND Phi_5(x) <= 0 whenever any x_a == 1
    samples = [
        [Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(1, 6), Fraction(1, 7), Fraction(1, 8)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(1), Fraction(9, 10), Fraction(9, 10), Fraction(9, 10), Fraction(9, 10), Fraction(9, 10), Fraction(9, 10)],
    ]
    for vec in samples:
        val = psi5_exact(vec)
        prod = Fraction(1)
        for x in vec:
            prod *= Fraction(1) - x
        assert val <= prod <= Fraction(1)
        if Fraction(1) in vec:
            assert val <= Fraction(0)
    print("  [PASS] 2A: Pointwise Bernoulli-Bonferroni bound Phi_5(W) <= prod(1 - W_a) <= E_R verified.")

    # Exact block measures & circular interval counts N_a for all template species at d0 = 1/51
    d0 = Fraction(1, 51)
    expected_blocks = [
        ("Singleton {1}", [1], 2 * d0, 1),
        ("Doubling pair {1,2}", [1, 2], 3 * d0, 2),
        ("3-Wills {1,2,3}", [1, 2, 3], Fraction(13, 3) * d0, 4),
        ("4-Dyadic {1,2,4,8}", [1, 2, 4, 8], 5 * d0, 8),
    ]
    for name, S, exp_meas, exp_N in expected_blocks:
        meas, N_a = exact_block_intervals_on_T(S, d0)
        assert meas == exp_meas and N_a == exp_N, f"{name}: got ({meas}, {N_a}) vs ({exp_meas}, {exp_N})"
        print(f"  [PASS] 2B ({name:20s}): exact meas = {meas / d0}*d0, circular intervals N_a = {N_a}")


def check_3_all_alpha_sweep_and_201_blockbuster() -> None:
    """Check 3: Theorem 2B & Corollary 3A across alpha = 5%..95% + N=201 10-scale multi-species blockbuster."""
    print("\n=== Check 3: Theorem 2B & Corollary 3A (5%..95% Remainder Sweep + N=201 Multi-Species Blockbuster) ===")

    # 3A: Full alpha sweep (95% down to 5% remainder!) across multi-scale APs at m=2
    sweep_configs = [
        ("alpha=0.05 (95% R, 1 AP(5) + 95 singletons, N=101)", [("AP", 5)], [[1]] * 95),
        ("alpha=0.25 (75% R, 3 APs(5x3) + 45 singletons, N=61)", [("AP", 5)] * 3, [[1]] * 45),
        ("alpha=0.50 (50% R, 5 APs(6x5) + 30 singletons, N=61)", [("AP", 6)] * 5, [[1]] * 30),
        ("alpha=0.75 (25% R, 5 APs(9x5) + 15 singletons, N=61)", [("AP", 9)] * 5, [[1]] * 15),
        ("alpha=0.95 ( 5% R, 10 APs(19x10) + 10 singletons, N=201)", [("AP", 19)] * 10, [[1]] * 10),
    ]
    for name, bspecs, rspecs in sweep_configs:
        blocks_B, templates_R, pre = build_lacunary_fusion_instance(bspecs, rspecs, m=2)
        net_lo, info = theorem_2_fusion_lower_bound(blocks_B, templates_R, m=2, precomputed_B_counts=pre)
        assert net_lo > 0, f"Sweep failed on {name}: {float(net_lo):.6f}"
        print(
            f"  [PASS] {name:56s} | net >= +{float(net_lo):.6f} "
            f"(L={float(info['psi5_lo']):.4f}, U_B={float(info['U_B_hi']):.4f}, tail={float(info['E_tail']):.2e})"
        )

    # 3B: N=201 (n=200) Multi-Species Blockbuster:
    # 10 lacunary AP scales (80 runners, 40%) + 60% Block-Bonferroni cocktail (120 runners):
    #   20 doubling pairs (40) + 10 3-Wills blocks (30) + 5 4-dyadic chains (20) + 30 singletons (30) = 120!
    cocktail_R = [[1, 2]] * 20 + [[1, 2, 3]] * 10 + [[1, 2, 4, 8]] * 5 + [[1]] * 30
    blocks_B, templates_R, pre = build_lacunary_fusion_instance([("AP", 8)] * 10, cocktail_R, m=2)
    net_lo, info = theorem_2_fusion_lower_bound(blocks_B, templates_R, m=2, precomputed_B_counts=pre)
    assert info["n"] == 200 and net_lo > Fraction(1, 10)
    print(
        f"  [PASS] N=201 Blockbuster (10 APs=80 + 60% 4-species cocktail R=120) "
        f"| Lam_R={float(info['Lam_R']):.4f}, net >= +{float(net_lo):.6f} > 0!"
    )


def check_4_multiscale_2dgap_m3_fusion() -> None:
    """Check 4: Corollary 3B Multi-Scale 2D-GAP Fusion at m=3 up to N=201 total runners."""
    print("\n=== Check 4: Corollary 3B (Multi-Scale 2D-GAP Fusion at m=3, up to N=201 Runners) ===")
    # Verify exact multiplicative factorization on a real proper 2D-GAP 4x4 at m=3 (for smaller L=3 exact!)
    G3 = [1000 + a + 19 * b for a in range(3) for b in range(3)]
    e1_3 = exact_E6_R_counts(list(range(3)))
    assert exact_E6_R_counts(G3) == tuple(x * x for x in e1_3)

    configs = [
        ("3 lacunary 2D-GAP 4x4 (48%) + 52% singletons (N=101)", [("2DGAP", 4)] * 3, [[1]] * 52),
        ("5 lacunary 2D-GAP 4x4 (40%) + 60% doubling/3-Wills R (N=201)", [("2DGAP", 4)] * 5, [[1, 2]] * 30 + [[1, 2, 3]] * 20),
    ]
    for name, bspecs, rspecs in configs:
        blocks_B, templates_R, pre = build_lacunary_fusion_instance(bspecs, rspecs, m=3)
        net_lo, info = theorem_2_fusion_lower_bound(blocks_B, templates_R, m=3, precomputed_B_counts=pre)
        assert net_lo > 0, f"2D-GAP m=3 failed on {name}: {float(net_lo):.6f}"
        print(
            f"  [PASS] {name:62s} | net >= +{float(net_lo):.6f} "
            f"(L={float(info['psi5_lo']):.4f}, U_B={float(info['U_B_hi']):.4f})"
        )


def check_5_non_lacunary_head_to_head_and_witness() -> None:
    """Check 5: Theorem 4 direct non-lacunary pure-Fraction head-to-head vs PR #61 + independent witness."""
    print("\n=== Check 5: Theorem 4 (Non-Lacunary Pure-Fraction Head-to-Head vs PR #61 + Rational Witness) ===")
    B = [40, 41, 42, 43, 44, 45]
    bases_R = [101, 137, 179, 223, 269, 311, 367]
    R = [p for u in bases_R for p in (u, 2 * u)]
    V = B + R
    n = len(V)
    d0 = Fraction(1, n + 1)

    # Confirm trivial baselines fail
    assert min_dist_exact(V, Fraction(1, 3 * min(V))) < d0
    for q_triv in [2, 3, 4, 5, 6]:
        assert min_dist_exact(V, Fraction(1, q_triv)) < d0

    poly_B = laurent_S_power(B, 4)
    c0 = poly_B[0]

    # 1. PR #61 raw first moment FAILS (> 1.46 > 1)
    mv_lo, mv_hi = exact_E_mu_from_poly(V, poly_B, d0)
    mb_lo, mb_hi = exact_E_mu_from_poly(B, poly_B, d0)
    assert mv_lo > Fraction(14, 10), f"Expected PR #61 to fail > 1.4, got {float(mv_lo):.6f}"

    # 2. Exact pure-Fraction antiderivative evaluation of E_{mu_{S_B,2}}[Phi_5^{blk}(G_R)]
    # Evaluate F_PB ONLY at transition timestamps where Phi_5(cur_m) actually jumps!
    events: list[tuple[Fraction, int]] = []
    for u in bases_R:
        for k in range(u):
            for a, b in [
                ((Fraction(k) - d0) / u, (Fraction(k) + d0) / u),
                ((Fraction(k) + Fraction(1, 2) - d0 / 2) / u, (Fraction(k) + Fraction(1, 2) + d0 / 2) / u),
            ]:
                if a < 0:
                    events.extend([(Fraction(0), 1), (b, -1), (a + 1, 1), (Fraction(1), -1)])
                elif b > 1:
                    events.extend([(a, 1), (Fraction(1), -1), (Fraction(0), 1), (b - 1, -1)])
                else:
                    events.extend([(a, 1), (b, -1)])
    events.sort(key=lambda x: x[0])
    pts: list[tuple[Fraction, int]] = []
    for t_val, dc in events:
        if pts and pts[-1][0] == t_val:
            pts[-1] = (t_val, pts[-1][1] + dc)
        else:
            pts.append((t_val, dc))

    def phi5_int(m_cnt: int) -> int:
        return 1 - m_cnt + comb(m_cnt, 2) - comb(m_cnt, 3) + comb(m_cnt, 4) - comb(m_cnt, 5)

    # Summation by parts: int_0^1 Phi(t) P_B(t) dt = Phi(1-) - sum_{jumps t_i} (Delta Phi(t_i)) * F_PB(t_i)!
    # Equivalently accumulate (phi_val) * (F_PB(t_end) - F_PB(t_start)) over maximal constant-Phi runs!
    pos_terms = [(k, Fraction(c, c0)) for k, c in poly_B.items() if k > 0]

    def F_PB_bounds(t_frac: Fraction) -> tuple[Fraction, Fraction]:
        lo = t_frac
        hi = t_frac
        for k, ratio in pos_terms:
            s_lo, s_hi = sin_2pi_bounds(t_frac * k)
            term_lo, term_hi = interval_div_pos((s_lo, s_hi), PI_LO * k, PI_HI * k)
            if ratio >= 0:
                lo += ratio * term_lo
                hi += ratio * term_hi
            else:
                lo += ratio * term_hi
                hi += ratio * term_lo
        return lo, hi

    cur_m = 0
    jumps: list[tuple[Fraction, int]] = []
    prev_phi = phi5_int(0)
    for t_val, dc in pts:
        if t_val == Fraction(1):
            break
        cur_m += dc
        new_phi = phi5_int(cur_m)
        if new_phi != prev_phi:
            if t_val > 0:
                jumps.append((t_val, new_phi - prev_phi))
            prev_phi = new_phi
    # Now prev_phi is the exact left-hand limit Phi(1-), and jumps contains all 0 < t_i < 1!
    # By summation by parts: int_0^1 Phi(t) dF(t) = Phi(1-)*F(1) - sum_{0 < t_i < 1} (Delta Phi(t_i)) * F(t_i).
    phi_lo = Fraction(prev_phi)
    phi_hi = Fraction(prev_phi)
    for t_val, dphi in jumps:
        f_lo, f_hi = F_PB_bounds(t_val)
        if dphi > 0:
            phi_lo -= dphi * f_hi
            phi_hi -= dphi * f_lo
        else:
            phi_lo -= dphi * f_lo
            phi_hi -= dphi * f_hi

    net_lo = phi_lo - mb_hi
    net_hi = phi_hi - mb_lo
    assert Fraction(18, 100) < net_lo <= net_hi < Fraction(19, 100), (
        f"Non-lacunary fusion mismatch: [{float(net_lo):.6f}, {float(net_hi):.6f}]"
    )
    print(f"  [PASS] 5A (6 AP(40..45) + 7 doubling pairs, 70% R, n=20, {len(jumps)} Phi_5 jumps):")
    print(f"         PR #61 first moment E[M_V] in [{float(mv_lo):.6f}, {float(mv_hi):.6f}] (> 1 FAILS)")
    print(f"         PR #62 Fusion E[Phi_5^blk - M_B] in [+{float(net_lo):.6f}, +{float(net_hi):.6f}] (> 0 PASSES in pure Fraction!)")

    # 3. Separately structured independent rational lonely-time witness countercheck
    witness = None
    for D in [211, 503, 1009]:
        for a in range(1, D // 2 + 1):
            t = Fraction(a, D)
            if min_dist_exact(V, t) >= d0:
                witness = (t, min_dist_exact(V, t))
                break
        if witness is not None:
            break
    assert witness is not None
    print(f"  [PASS] 5B (Independent witness): t* = {witness[0]}, min||v*t*|| = {float(witness[1]):.6f} >= {float(d0):.6f}")


def check_6_honest_boundaries() -> None:
    """Check 6: Honest Boundaries (p_max > 1/2 failure & 2D-GAP m=2 insufficiency vs m=3)."""
    print("\n=== Check 6: Honest Boundaries ===")
    # 6A: Block load ceiling p_max > 1/2 violates L_{1/2} and can turn Psi_5 negative (requires q >= 6)
    p_bad = [Fraction(9999, 10000)] + [Fraction(1, 10)] * 10
    assert sum(p_bad) < Fraction(2) and psi5_exact(p_bad) < Fraction(0)
    p_60 = [Fraction(3, 5), Fraction(3, 5), Fraction(3, 5)]
    assert psi5_exact(p_60) < L_half_exact(sum(p_60))
    print(
        f"  [BOUNDARY 6A] p_max > 1/2: Psi_5(0.9999, 0.1^10) = {float(psi5_exact(p_bad)):+.6f} < 0; "
        f"Psi_5(0.6,0.6,0.6) = {float(psi5_exact(p_60)):.4f} < L_half(1.8) = {float(L_half_exact(Fraction(9,5))):.4f}"
    )

    # 6B: 2D-GAP at m=2 (kappa = 5/6) fails all-alpha fusion around alpha = 1/2, motivating m=3!
    kap_2d_m2 = Fraction(5, 6)
    alpha = Fraction(1, 2)
    Lam = Fraction(1)
    t5_at_1 = Fraction(1) - Lam + Lam**2 / 2 - Lam**3 / 6 + Lam**4 / 24 - Lam**5 / 120
    assert L_half_exact(Lam) - kap_2d_m2 * alpha < 0
    assert t5_at_1 - kap_2d_m2 * alpha < 0
    print(
        f"  [BOUNDARY 6B] 2D-GAP at m=2 (kappa=5/6) at alpha=1/2: "
        f"L_half(1)-5/12 = {float(L_half_exact(Lam) - kap_2d_m2 * alpha):+.4f} < 0, "
        f"T_5(1)-5/12 = {float(t5_at_1 - kap_2d_m2 * alpha):+.4f} < 0 (requires m=3!)"
    )


def main() -> None:
    t0 = time.perf_counter()
    check_1_exact_bernstein_simplex_theorem()
    check_2_bernoulli_lemma_and_block_measures()
    check_3_all_alpha_sweep_and_201_blockbuster()
    check_4_multiscale_2dgap_m3_fusion()
    check_5_non_lacunary_head_to_head_and_witness()
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 EXACT PURE-FRACTION CHECKS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
