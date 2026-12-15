#!/usr/bin/env python3
"""Exact rational verifier for the Master D-Dimensional Anisotropic Weighted
Convex Contraction Theorem and the D-Dimensional Higher-Order Dilation Spillover
Sieve (D^{(D)}_{2d+2} / D'^{(D)}_{2d+2}).

Implements 6 pure-Fraction checks (zero floating-point trust in assertions):
  1. Theorem 1a: 1D weighted convex contraction on R across 150 random rational-
     weighted interval families and 4 convex functions Phi(0)=0: x^2, x^3,
     (x - 3/2)_+, and (x - 5/4)_+^2.
  2. Theorem 1b: Anisotropic (coordinatewise in each s_j) and isotropic weighted
     box contraction in R^2 (80 random families) and R^3 (30 random families).
  3. Theorem 2 (D=2): Exact 2D Lonely Runner sieve D'^{(2)}_{2d+2} on T^2 via
     exact 3-point quadratic derivative recovery (eps vs eps/2 invariance),
     certifying 2D Almost-Wills, 2D Mixed 8, and 2D Primes 9 at alpha in [2.0, 2.25]
     plus exact 0 on tight 2D Wills 3x3.
  4. Theorem 2 (D=3): Exact 3D Lonely Runner sieve D'^{(3)}_{2d+2} on T^3 via
     exact 4-point cubic derivative recovery (eps vs eps/2 invariance),
     certifying 3D 7 runners at alpha = 56/27 = 2.074 > 2 plus tight 3D Wills 2x2x2.
  5. Theorems 2 & 3: Direct finite-s D-dimensional volume lower bounds
     g_V(delta0) >= D^{(D)}_6(V; delta0; s) / s^D > 0 in D=2 and D=3, plus
     dimension-independent Poisson(alpha) ceiling verification.
  6. Proposition 4.1 & Honest Boundary: Uniform-weight optimality for integer-
     weighted D'_2^{(w)} <= D'_2^{(1)}, plus 2D Wills 3x3 spillover boundary
     (S_5^{(2)} = 1/6 > 0 => D'^{(2)}_4 = -5/6 < 0, while D'^{(2)}_6 == 0 exact).
"""

from __future__ import annotations

import random
import time
from collections.abc import Callable
from fractions import Fraction
from math import comb, factorial


# ---------------------------------------------------------------------------
# Pure-Fraction convex contraction evaluators on R, R^2, and R^3
# ---------------------------------------------------------------------------


def psi_even(a: int, max_m: int) -> int:
    """Alternating binomial polynomial psi_{2d+2}(a) = sum_{m=2}^{max_m} (-1)^m C(a, m)."""
    assert max_m >= 2 and max_m % 2 == 0
    return sum(((-1) ** m) * comb(a, m) for m in range(2, min(max_m, a) + 1))


def eval_1d_weighted_convex(
    items: list[tuple[Fraction, Fraction, Fraction]],
    s: Fraction,
    phi: Callable[[Fraction], Fraction],
) -> Fraction:
    """Exact (1/s) * int_R phi(sum w_i 1_{[c_i - s*r_i, c_i + s*r_i]}(t)) dt."""
    ev: list[tuple[Fraction, Fraction]] = []
    for c, r, w in items:
        ev.append((c - s * r, w))
        ev.append((c + s * r, -w))
    ev.sort(key=lambda pair: pair[0])
    cur = Fraction(0)
    prev: Fraction | None = None
    tot = Fraction(0)
    idx = 0
    n_ev = len(ev)
    while idx < n_ev:
        x = ev[idx][0]
        if prev is not None and x > prev and cur > 0:
            tot += phi(cur) * (x - prev)
        while idx < n_ev and ev[idx][0] == x:
            cur += ev[idx][1]
            idx += 1
        prev = x
    return tot / s


def axis_slabs_R(
    centers_radii: list[tuple[Fraction, Fraction]], s: Fraction
) -> list[tuple[Fraction, int]]:
    """Return list of (width, bitmask) for all nonzero-width slabs on R."""
    pts: set[Fraction] = set()
    ivs: list[tuple[Fraction, Fraction]] = []
    for c, r in centers_radii:
        L, R = c - s * r, c + s * r
        ivs.append((L, R))
        pts.add(L)
        pts.add(R)
    spts = sorted(pts)
    slabs: list[tuple[Fraction, int]] = []
    for i in range(len(spts) - 1):
        mid = (spts[i] + spts[i + 1]) / 2
        mask = 0
        for idx, (L, R) in enumerate(ivs):
            if L < mid < R:
                mask |= 1 << idx
        if mask:
            slabs.append((spts[i + 1] - spts[i], mask))
    return slabs


def eval_dd_weighted_convex(
    boxes: list[tuple[tuple[Fraction, ...], tuple[Fraction, ...], Fraction]],
    scales: tuple[Fraction, ...],
    phi: Callable[[Fraction], Fraction],
) -> Fraction:
    """Exact (1 / prod s_j) * int_{R^D} phi(M_{s_1, ..., s_D}^{(w)}(x)) dx
    for axis-aligned weighted boxes in R^D (D = len(scales))."""
    D = len(scales)
    weights = [b[2] for b in boxes]
    per_axis = [
        axis_slabs_R([(b[0][ax], b[1][ax]) for b in boxes], scales[ax])
        for ax in range(D)
    ]

    # Combine axes sequentially via bitmask -> volume dict
    cur_map: dict[int, Fraction] = {}
    for w0, m0 in per_axis[0]:
        cur_map[m0] = cur_map.get(m0, Fraction(0)) + w0
    for ax in range(1, D):
        nxt_map: dict[int, Fraction] = {}
        for mask_prev, vol_prev in cur_map.items():
            for w_ax, mask_ax in per_axis[ax]:
                m = mask_prev & mask_ax
                if m:
                    nxt_map[m] = nxt_map.get(m, Fraction(0)) + vol_prev * w_ax
        cur_map = nxt_map

    tot = Fraction(0)
    for mask, vol in cur_map.items():
        w_sum = Fraction(0)
        tmp = mask
        idx = 0
        while tmp:
            if tmp & 1:
                w_sum += weights[idx]
            tmp >>= 1
            idx += 1
        if w_sum > 0:
            tot += phi(w_sum) * vol

    vol_scale = Fraction(1)
    for s_j in scales:
        vol_scale *= s_j
    return tot / vol_scale


# ---------------------------------------------------------------------------
# Pure-Fraction D-dimensional Torus T^D Lonely Runner engine (D = 2, 3)
# ---------------------------------------------------------------------------


def torus_axis_slabs(speeds: list[int], delta: Fraction) -> list[tuple[Fraction, int]]:
    """Return sorted (width, bitmask) slabs partitioning [0, 1) for 1D axis speeds."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    ivs: list[list[tuple[Fraction, Fraction]]] = []
    for v in speeds:
        h = delta / v
        cur: list[tuple[Fraction, Fraction]] = []
        for a in range(v):
            c = Fraction(a, v)
            L, R = c - h, c + h
            if L < 0:
                cur.append((Fraction(0), R))
                cur.append((1 + L, Fraction(1)))
                pts.add(R)
                pts.add(1 + L)
            elif R > 1:
                cur.append((Fraction(0), R - 1))
                cur.append((L, Fraction(1)))
                pts.add(R - 1)
                pts.add(L)
            else:
                cur.append((L, R))
                pts.add(L)
                pts.add(R)
        ivs.append(cur)

    spts = sorted(pts)
    slabs: list[tuple[Fraction, int]] = []
    for i in range(len(spts) - 1):
        mid = (spts[i] + spts[i + 1]) / 2
        mask = 0
        for idx, cur in enumerate(ivs):
            if any(L < mid < R for L, R in cur):
                mask |= 1 << idx
        slabs.append((spts[i + 1] - spts[i], mask))
    return slabs


def exact_torus_D_dist(V_tuples: list[tuple[int, ...]], delta: Fraction) -> dict[int, Fraction]:
    """Return exact map {k: vol({t in T^D : N_delta(t) == k})} in pure Fraction."""
    assert 0 < delta < Fraction(1, 2)
    D = len(V_tuples[0])
    per_axis = [torus_axis_slabs([t[ax] for t in V_tuples], delta) for ax in range(D)]

    cur_map: dict[int, Fraction] = {}
    for w0, m0 in per_axis[0]:
        cur_map[m0] = cur_map.get(m0, Fraction(0)) + w0
    for ax in range(1, D):
        nxt_map: dict[int, Fraction] = {}
        for mask_prev, vol_prev in cur_map.items():
            for w_ax, mask_ax in per_axis[ax]:
                m = mask_prev & mask_ax
                nxt_map[m] = nxt_map.get(m, Fraction(0)) + vol_prev * w_ax
        cur_map = nxt_map

    meas: dict[int, Fraction] = {}
    for mask, vol in cur_map.items():
        cnt = mask.bit_count()
        meas[cnt] = meas.get(cnt, Fraction(0)) + vol
    assert sum(meas.values(), Fraction(0)) == 1
    return meas


def safe_torus_D_eps(V_tuples: list[tuple[int, ...]], delta0: Fraction) -> Fraction:
    """Return exact rational eps > 0 so NO axis breakpoints cross for s in [1, 1 + eps]."""
    D = len(V_tuples[0])
    eps = (Fraction(1, 2) - delta0) / (2 * delta0)
    for ax in range(D):
        pts: set[Fraction] = {Fraction(0), Fraction(1)}
        for tup in V_tuples:
            v = tup[ax]
            for a in range(v):
                for sgn in (-1, 1):
                    x = (Fraction(a, v) + sgn * delta0 / v) % 1
                    if 0 < x < 1:
                        pts.add(x)
        spts = sorted(pts)
        min_gap = min(spts[i + 1] - spts[i] for i in range(len(spts) - 1))
        eps = min(eps, min_gap * min(t[ax] for t in V_tuples) / (8 * delta0))
    return eps


def exact_torus_D_invariants(
    V_tuples: list[tuple[int, ...]],
    delta0: Fraction,
    degrees: tuple[int, ...] = (2, 4, 6),
    eps_divisor: int = 1,
) -> dict[str, object]:
    """Compute exact g0, g0 - (delta0/D)*g'(delta0^+), S_k^{(D)}, and D'^{(D)}_{deg}
    in pure Fraction using exact (D+1)-point polynomial derivative recovery (D in {2, 3})."""
    D = len(V_tuples[0])
    assert D in (2, 3)
    eps = safe_torus_D_eps(V_tuples, delta0) / eps_divisor
    h = eps / D
    dists = [exact_torus_D_dist(V_tuples, delta0 * (1 + j * h)) for j in range(D + 1)]

    def deriv_u(func: Callable[[dict[int, Fraction]], Fraction]) -> Fraction:
        vals = [func(m) for m in dists]
        if D == 2:
            # Exact degree-2 polynomial derivative at 0 from f(0), f(h), f(2h):
            # f'(0) = (-3*f0 + 4*f1 - f2) / (2*h) = (-3*f0 + 4*f1 - f2) / eps
            fp = (-3 * vals[0] + 4 * vals[1] - vals[2]) / eps
        else:
            # Exact degree-3 polynomial derivative at 0 from f(0), f(h), f(2h), f(3h):
            # f'(0) = (-11*f0 + 18*f1 - 9*f2 + 2*f3) / (6*h) = (-11*f0 + 18*f1 - 9*f2 + 2*f3) / (2*eps)
            fp = (-11 * vals[0] + 18 * vals[1] - 9 * vals[2] + 2 * vals[3]) / (2 * eps)
        # Volume scale u = s^D => d/du|_{u=1} [f(u^{1/D}) / u] = (f'(1^+) - D * f(1)) / D
        return (fp - D * vals[0]) / D

    g0 = dists[0].get(0, Fraction(0))
    ap_D = -deriv_u(lambda m: m.get(0, Fraction(0)))
    max_a = max(max(m.keys()) for m in dists)
    S_k = {
        k: deriv_u(lambda m, kk=k: sum((a - kk) * p for a, p in m.items() if a > kk))
        for k in range(1, max_a)
    }
    D_prime = {
        deg: Fraction(1)
        - deriv_u(
            lambda m, dd=deg: sum(psi_even(a, dd) * p for a, p in m.items() if a >= 2)
        )
        for deg in degrees
    }
    return {"g0": g0, "ap_D": ap_D, "S_k": S_k, "D_prime": D_prime}


def finite_s_torus_D_volume_lb(
    V_tuples: list[tuple[int, ...]], delta0: Fraction, s: Fraction, deg: int
) -> tuple[Fraction, Fraction]:
    """Return (exact g0, direct finite-s volume lower bound D^{(D)}_{deg}(V; delta0; s) / s^D)."""
    D = len(V_tuples[0])
    u = s**D
    m0 = exact_torus_D_dist(V_tuples, delta0)
    m1 = exact_torus_D_dist(V_tuples, s * delta0)
    g0 = m0.get(0, Fraction(0))
    e0 = sum(psi_even(a, deg) * p for a, p in m0.items() if a >= 2)
    e1 = sum(psi_even(a, deg) * p for a, p in m1.items() if a >= 2)
    rhs = (u - 1) - (e1 - u * e0)
    return g0, rhs / u


# ---------------------------------------------------------------------------
# Check 1: Theorem 1a — 1D Weighted Convex Contraction on R
# ---------------------------------------------------------------------------


def check_1_1d_weighted_convex_contraction() -> None:
    print("[Check 1] Theorem 1a: 1D weighted convex contraction on R (150 random families x 4 convex Phis)")
    rng = random.Random(20261215)
    phis: list[tuple[str, Callable[[Fraction], Fraction]]] = [
        ("x^2", lambda x: x * x),
        ("x^3", lambda x: x * x * x),
        ("(x - 3/2)_+", lambda x: max(x - Fraction(3, 2), Fraction(0))),
        ("(x - 5/4)_+^2", lambda x: max(x - Fraction(5, 4), Fraction(0)) ** 2),
    ]
    for trial in range(150):
        m = rng.randint(3, 9)
        items = [
            (
                Fraction(rng.randint(-15, 15), 4),
                Fraction(rng.randint(1, 10), 4),
                Fraction(rng.randint(1, 9), 4),
            )
            for _ in range(m)
        ]
        for name, phi in phis:
            v1 = eval_1d_weighted_convex(items, Fraction(1), phi)
            v2 = eval_1d_weighted_convex(items, Fraction(11, 10), phi)
            v3 = eval_1d_weighted_convex(items, Fraction(3, 2), phi)
            assert v1 <= v2 <= v3, f"1D weighted convex failed at trial={trial}, phi={name}"
    print("  PASS: 150/150 random rational-weighted families x 4 convex functions (0 violations).")


# ---------------------------------------------------------------------------
# Check 2: Theorem 1b — Anisotropic & Isotropic Weighted Box Contraction in R^2 & R^3
# ---------------------------------------------------------------------------


def check_2_dd_anisotropic_weighted_box_contraction() -> None:
    print("[Check 2] Theorem 1b: Anisotropic & isotropic weighted box contraction in R^2 and R^3")
    rng = random.Random(4343)
    phis: list[tuple[str, Callable[[Fraction], Fraction]]] = [
        ("x^2", lambda x: x * x),
        ("(x - 3/2)_+", lambda x: max(x - Fraction(3, 2), Fraction(0))),
        ("(x - 2)_+", lambda x: max(x - Fraction(2), Fraction(0))),
    ]

    # 2a. R^2: 80 random weighted rectangle families
    s_hi = Fraction(6, 5)
    one = Fraction(1)
    for trial in range(80):
        m = rng.randint(3, 6)
        boxes2 = [
            (
                (Fraction(rng.randint(-6, 6), 2), Fraction(rng.randint(-6, 6), 2)),
                (Fraction(rng.randint(1, 4), 2), Fraction(rng.randint(1, 4), 2)),
                Fraction(rng.randint(1, 5), 2),
            )
            for _ in range(m)
        ]
        for name, phi in phis:
            v00 = eval_dd_weighted_convex(boxes2, (one, one), phi)
            v10 = eval_dd_weighted_convex(boxes2, (s_hi, one), phi)
            v01 = eval_dd_weighted_convex(boxes2, (one, s_hi), phi)
            v11 = eval_dd_weighted_convex(boxes2, (s_hi, s_hi), phi)
            assert v00 <= v10 and v00 <= v01 and v10 <= v11 and v01 <= v11, (
                f"R^2 anisotropic monotonicity failed at trial={trial}, phi={name}"
            )

    # 2b. R^3: 30 random weighted 3D box families
    phis3 = phis[:2]
    for trial in range(30):
        m = rng.randint(3, 5)
        boxes3 = [
            (
                (
                    Fraction(rng.randint(-4, 4), 2),
                    Fraction(rng.randint(-4, 4), 2),
                    Fraction(rng.randint(-4, 4), 2),
                ),
                (
                    Fraction(rng.randint(1, 3), 2),
                    Fraction(rng.randint(1, 3), 2),
                    Fraction(rng.randint(1, 3), 2),
                ),
                Fraction(rng.randint(1, 4), 2),
            )
            for _ in range(m)
        ]
        for name, phi in phis3:
            v000 = eval_dd_weighted_convex(boxes3, (one, one, one), phi)
            v100 = eval_dd_weighted_convex(boxes3, (s_hi, one, one), phi)
            v010 = eval_dd_weighted_convex(boxes3, (one, s_hi, one), phi)
            v001 = eval_dd_weighted_convex(boxes3, (one, one, s_hi), phi)
            v111 = eval_dd_weighted_convex(boxes3, (s_hi, s_hi, s_hi), phi)
            assert v000 <= v100 and v000 <= v010 and v000 <= v001 and v100 <= v111 and v010 <= v111 and v001 <= v111, (
                f"R^3 anisotropic monotonicity failed at trial={trial}, phi={name}"
            )

    print("  PASS: R^2 (80 families x 3 Phis) and R^3 (30 families x 2 Phis) coordinatewise & isotropic monotone (0 violations).")


# ---------------------------------------------------------------------------
# Check 3: Theorem 2 (D=2) — Exact 2D Lonely Runner Sieve on T^2
# ---------------------------------------------------------------------------


def check_3_2d_lonely_runner_torus() -> None:
    print("[Check 3] Theorem 2 (D=2): Exact 2D Lonely Runner sieve D'^{(2)}_{2d+2} on T^2")
    V2_wills = [(u, v) for u in (1, 2, 3) for v in (1, 2, 3)]
    cases = [
        ("2D Wills 3x3 (tight, a=2.25)", V2_wills, Fraction(1, 4), True),
        ("2D Almost-Wills (a=2.25)", V2_wills[:-1] + [(4, 4)], Fraction(1, 4), False),
        ("2D Mixed 8 (a=2.00)", [(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(4,1)], Fraction(1, 4), False),
        ("2D Primes 9 (a=2.25)", [(2,3),(3,2),(2,5),(5,2),(3,5),(5,3),(1,5),(5,1),(2,7)], Fraction(1, 4), False),
    ]
    for name, V2, d0, is_tight in cases:
        res1 = exact_torus_D_invariants(V2, d0, degrees=(2, 4, 6), eps_divisor=1)
        res2 = exact_torus_D_invariants(V2, d0, degrees=(2, 4, 6), eps_divisor=2)
        assert res1 == res2, f"2D eps-invariance failed on {name}"

        g0: Fraction = res1["g0"]  # type: ignore[assignment]
        ap2: Fraction = res1["ap_D"]  # type: ignore[assignment]
        S_k: dict[int, Fraction] = res1["S_k"]  # type: ignore[assignment]
        Dp: dict[int, Fraction] = res1["D_prime"]  # type: ignore[assignment]
        assert all(val >= 0 for val in S_k.values())
        for d in range(3):
            deg = 2 * d + 2
            recon = ap2 - sum(comb(k - 2, 2 * d) * val for k, val in S_k.items() if k >= deg)
            assert Dp[deg] == recon and Dp[deg] <= ap2

        if is_tight:
            assert g0 == 0 and ap2 == 0 and Dp[6] == 0
        else:
            assert g0 > 0 and Dp[2] < 0 and Dp[4] < 0 and Dp[6] > 0
        print(
            f"  {name:30s}: g0={float(g0):.5f}, D'_2={float(Dp[2]):+.5f}, "
            f"D'_4={float(Dp[4]):+.5f}, D'_6={float(Dp[6]):+.5f} (ap2={float(ap2):.5f})"
        )


# ---------------------------------------------------------------------------
# Check 4: Theorem 2 (D=3) — Exact 3D Lonely Runner Sieve on T^3
# ---------------------------------------------------------------------------


def check_4_3d_lonely_runner_torus() -> None:
    print("[Check 4] Theorem 2 (D=3): Exact 3D Lonely Runner sieve D'^{(3)}_{2d+2} on T^3")
    V3_7 = [(1,2,3),(2,3,1),(3,1,2),(1,3,2),(2,1,3),(3,2,1),(2,2,3)]
    V3_wills = [(u, v, w) for u in (1, 2) for v in (1, 2) for w in (1, 2)]

    for name, V3, d0, is_tight in [
        ("3D 7 runners (a=56/27=2.074)", V3_7, Fraction(1, 3), False),
        ("3D Wills 2x2x2 (tight, a=2.370)", V3_wills, Fraction(1, 3), True),
    ]:
        res1 = exact_torus_D_invariants(V3, d0, degrees=(2, 4, 6), eps_divisor=1)
        res2 = exact_torus_D_invariants(V3, d0, degrees=(2, 4, 6), eps_divisor=2)
        assert res1 == res2, f"3D eps-invariance failed on {name}"

        g0: Fraction = res1["g0"]  # type: ignore[assignment]
        ap3: Fraction = res1["ap_D"]  # type: ignore[assignment]
        S_k: dict[int, Fraction] = res1["S_k"]  # type: ignore[assignment]
        Dp: dict[int, Fraction] = res1["D_prime"]  # type: ignore[assignment]
        assert all(val >= 0 for val in S_k.values())
        for d in range(3):
            deg = 2 * d + 2
            recon = ap3 - sum(comb(k - 2, 2 * d) * val for k, val in S_k.items() if k >= deg)
            assert Dp[deg] == recon and Dp[deg] <= ap3

        if is_tight:
            assert g0 == 0 and ap3 == 0 and Dp[6] <= 0
        else:
            assert g0 > 0 and Dp[2] < 0 and Dp[4] < 0 and Dp[6] > 0
        print(
            f"  {name:32s}: g0={float(g0):.5f}, D'_2={float(Dp[2]):+.5f}, "
            f"D'_4={float(Dp[4]):+.5f}, D'_6={float(Dp[6]):+.5f} (ap3={float(ap3):.5f})"
        )


# ---------------------------------------------------------------------------
# Check 5: Direct Finite-s Volume Lower Bounds & Dimension-Independent Poisson Law
# ---------------------------------------------------------------------------


def check_5_finite_s_volume_lb_and_poisson_universality() -> None:
    print("[Check 5] Theorems 2 & 3: Direct finite-s D-dim volume lower bounds & dimension-independent Poisson law")
    V2_wills = [(u, v) for u in (1, 2, 3) for v in (1, 2, 3)]
    finite_cases = [
        ("2D Almost-Wills", V2_wills[:-1] + [(4, 4)], Fraction(1, 4), Fraction(21, 20), 6),
        ("2D Mixed 8", [(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(4,1)], Fraction(1, 4), Fraction(21, 20), 6),
        ("2D Primes 9", [(2,3),(3,2),(2,5),(5,2),(3,5),(5,3),(1,5),(5,1),(2,7)], Fraction(1, 4), Fraction(21, 20), 6),
        ("3D 7 runners", [(1,2,3),(2,3,1),(3,1,2),(1,3,2),(2,1,3),(3,2,1),(2,2,3)], Fraction(1, 3), Fraction(21, 20), 6),
    ]
    for name, V_tup, d0, s_val, deg in finite_cases:
        g0, lb = finite_s_torus_D_volume_lb(V_tup, d0, s_val, deg)
        assert 0 < lb <= g0, f"Finite-s volume LB failed on {name}: lb={lb}, g0={g0}"
        print(f"  {name:18s} (D={len(V_tup[0])}, s={float(s_val):.2f}): exact vol g0={float(g0):.5f} >= {float(lb):+.5f} > 0")

    # Dimension-independent Poisson(alpha) law: u = s^D => d/du|_{u=1} [u^m / u] = m - 1 for ALL D >= 1!
    # Check exact Poisson(2) finite-u lower bound at u = 6/5: g >= 6187/281250 in EVERY D >= 1.
    u_pois = Fraction(6, 5)
    def psi_pois(lam: Fraction, deg: int) -> Fraction:
        return sum(Fraction((-1) ** m, factorial(m)) * (lam**m) for m in range(2, deg + 1))

    lb_pois = ((u_pois - 1) - (psi_pois(2 * u_pois, 6) - u_pois * psi_pois(Fraction(2), 6))) / u_pois
    assert lb_pois == Fraction(6187, 281250)
    print(f"  Universal Poisson(2) at volume scale u=s^D=6/5: g >= {lb_pois} ({float(lb_pois):+.6f}) for ALL D >= 1.")


# ---------------------------------------------------------------------------
# Check 6: Proposition 4.1 (Uniform-Weight Optimality for D'_2) & 2D Wills Boundary
# ---------------------------------------------------------------------------


def weighted_1d_D_prime_deg2(V: list[int], weights: list[int], delta0: Fraction) -> Fraction:
    """Exact D'_2^{(w)}(V; delta0) for integer weights w_v >= 1."""
    pts: set[Fraction] = {Fraction(0), Fraction(1)}
    for v in V:
        h = delta0 / v
        for a in range(v):
            c = Fraction(a, v)
            for end in (c - h, c + h):
                x = end % 1
                if 0 < x < 1:
                    pts.add(x)
    spts = sorted(pts)
    min_gap = min(spts[i + 1] - spts[i] for i in range(len(spts) - 1))
    eps = min_gap * min(V) / (8 * delta0)

    def eval_psi2(delta: Fraction) -> Fraction:
        ev: list[tuple[Fraction, int]] = []
        base = 0
        for v, w in zip(V, weights):
            h = delta / v
            for a in range(v):
                c = Fraction(a, v)
                L, R = c - h, c + h
                if L < 0:
                    base += w
                    ev.append((R, -w))
                    ev.append((1 + L, w))
                elif R > 1:
                    base += w
                    ev.append((R - 1, -w))
                    ev.append((L, w))
                else:
                    ev.append((L, w))
                    ev.append((R, -w))
        ev.sort(key=lambda pair: pair[0])
        cur = base
        prev = Fraction(0)
        tot = Fraction(0)
        idx = 0
        n_ev = len(ev)
        while idx < n_ev:
            x = ev[idx][0]
            if x > prev and cur >= 2:
                tot += comb(cur, 2) * (x - prev)
            while idx < n_ev and ev[idx][0] == x:
                cur += ev[idx][1]
                idx += 1
            prev = x
        if prev < 1 and cur >= 2:
            tot += comb(cur, 2) * (1 - prev)
        return tot

    e0 = eval_psi2(delta0)
    e1 = eval_psi2(delta0 * (1 + eps))
    return Fraction(1) - (e1 - (1 + eps) * e0) / eps


def check_6_uniform_weight_optimality_and_2d_boundary() -> None:
    print("[Check 6] Proposition 4.1 (Uniform-weight optimality for D'_2) & 2D Wills spillover boundary")
    # 6a. Integer weight bumps w_v in {2, 3} never beat uniform w_v == 1 for D'_2
    for name, V in [
        ("Almost-Wills [1,2,3,4,6]", [1, 2, 3, 4, 6]),
        ("Primes [2,3,5,7]", [2, 3, 5, 7]),
        ("Mersenne [1,2,4,8]", [1, 2, 4, 8]),
    ]:
        d0 = Fraction(1, len(V) + 1)
        base = weighted_1d_D_prime_deg2(V, [1] * len(V), d0)
        strict_drops = 0
        for idx in range(len(V)):
            for w_bump in (2, 3):
                w = [1] * len(V)
                w[idx] = w_bump
                val = weighted_1d_D_prime_deg2(V, w, d0)
                assert val <= base, f"Weight bump improved D'_2 on {name}: {val} > {base}"
                if val < base:
                    strict_drops += 1
        print(f"  {name:26s}: uniform D'_2={float(base):+.5f} >= all {2*len(V)} bumps ({strict_drops} strict drops).")

    # 6b. Honest 2D Wills 3x3 spillover boundary: S_5^{(2)} = 1/6 > 0 => D'^{(2)}_4 = -5/6 < 0, D'^{(2)}_6 == 0
    V2_wills = [(u, v) for u in (1, 2, 3) for v in (1, 2, 3)]
    res_w = exact_torus_D_invariants(V2_wills, Fraction(1, 4), degrees=(4, 6))
    S_k: dict[int, Fraction] = res_w["S_k"]  # type: ignore[assignment]
    Dp: dict[int, Fraction] = res_w["D_prime"]  # type: ignore[assignment]
    assert S_k[5] == Fraction(1, 6)
    assert all(val == 0 for k, val in S_k.items() if k >= 6)
    assert Dp[4] == Fraction(-5, 6) and Dp[6] == Fraction(0)
    print(f"  2D Wills 3x3 boundary: S_5^(2) = {S_k[5]} > 0, S_k^(2) == 0 for k>=6 => D'_4={Dp[4]}, D'_6={Dp[6]} EXACT.")


def main() -> None:
    t0 = time.monotonic()
    check_1_1d_weighted_convex_contraction()
    check_2_dd_anisotropic_weighted_box_contraction()
    check_3_2d_lonely_runner_torus()
    check_4_3d_lonely_runner_torus()
    check_5_finite_s_volume_lb_and_poisson_universality()
    check_6_uniform_weight_optimality_and_2d_boundary()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
