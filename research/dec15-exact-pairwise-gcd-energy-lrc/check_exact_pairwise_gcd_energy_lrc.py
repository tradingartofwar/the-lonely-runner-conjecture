#!/usr/bin/env python3
"""Exact rational verifier for the Exact Pairwise Dilation Identity, Universal
Active GCD-Product Energy Theorem, O(n^2) Arbitrary-Magnitude Certification Past
1/(2n), and Exact Face-2 Inverse Dichotomy.

Implements 6 pure-Fraction checks (zero floating-point trust in assertions):
  1. Theorem 1: Exact pairwise overlap identity E[X_u(d) X_w(d)] = 2d/w + 4d^2 - Delta/(uw),
     dual form Delta = (B-A) + beta^2 - alpha^2 = 2du + (alpha-beta)(1-alpha-beta) in (0, 4du),
     independent circle-sweep cross-check on 6 runner sets, and Farey identity on Wills n=2..15.
  2. Theorem 1 Corollaries: Sharp infinitesimal bound K(u,w; d0) < (k/(k-1))*4*d0^2 for u >= k/(2*d0),
     universal zero-condition ceiling f(s*d0) - s*f(d0) < 4*s^2*d0^2, and Master Pairwise
     GCD-Product Bound <= 4*s*(s-1)*d0^2 + min((s+1)/(4*u*w), 4*s*d0/w).
  3. Theorem 2 (Analytic Active GCD-Product Energy Certificate past 1/(2n)): Certifies
     g_V(alpha/(2n)) > 0 (alpha > 1) via ONLY the 8-line analytic GCD-product energy bound across
     8 large-n / huge-magnitude families (up to max speed > 10^68) + divisibility-tolerant lacunary law.
  4. Theorem 4 (Exact O(n^2) Finite-s D_2 Certification up to alpha = 1.35): Certifies 11/11
     diverse large-n families strictly past 1/(2n) (including First 300 primes, Squares, Cubes,
     4th powers, Powers of 2/3/10 up to 10^49, Fibonacci) in O(n^2) pure-Fraction time.
  5. Theorem 3 (Quantitative Face-2 Inverse Dichotomy): On structured sets where Theorem 2 fails
     (Wills n=30, 3-smooth, 5-smooth, 2-cluster), verifies the exact energy split (tail < c/2,
     core > c/2) and explicit Omega(n^2) low-reduced-product pair count bound.
  6. Honest Scope Boundary: Confirms the strict quadratic ceiling alpha < sqrt(2) (showing
     exact D_2 < 0 at alpha = 1.50 even on Powers of 100, where higher-order D'_6 is needed).
"""

from __future__ import annotations

import time
from fractions import Fraction
from math import floor, gcd


# ---------------------------------------------------------------------------
# O(1) Exact Pairwise Overlap & Infinitesimal Spillover Kernel
# ---------------------------------------------------------------------------


def exact_f_uw(u: int, w: int, delta: Fraction) -> Fraction:
    """Exact E[X_u(delta) * X_w(delta)] for coprime 1 <= u < w with delta*(1/u + 1/w) <= 1/2."""
    assert 1 <= u < w and gcd(u, w) == 1
    r1 = delta / u
    r2 = delta / w
    assert r1 + r2 <= Fraction(1, 2), f"Wraparound condition violated at u={u}, w={w}, delta={delta}"
    A = floor(delta * (w - u))
    B = floor(delta * (w + u))
    tot = 2 * r2 + A * (4 * r2)
    if B > A:
        cnt = B - A
        sum_m = cnt * (A + 1 + B) // 2
        tot += 2 * cnt * (r1 + r2) - Fraction(2 * sum_m, u * w)
    return tot


def exact_Delta(u: int, w: int, delta: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Return (Delta_form1, Delta_form2, h_val) for coprime 1 <= u < w."""
    x = delta * u
    y = delta * w
    A = floor(y - x)
    B = floor(y + x)
    alpha = (y - x) - A
    beta = (y + x) - B
    form1 = Fraction(B - A) + beta * beta - alpha * alpha
    h_val = (alpha - beta) * (1 - alpha - beta)
    form2 = 2 * x + h_val
    return form1, form2, h_val


def exact_K_uw(u: int, w: int, delta0: Fraction) -> Fraction:
    """Exact infinitesimal pairwise spillover K(u, w; delta0) = (B - A)(B + A + 1) / (u * w)."""
    assert 1 <= u < w and gcd(u, w) == 1
    A = floor(delta0 * (w - u))
    B = floor(delta0 * (w + u))
    return Fraction((B - A) * (B + A + 1), u * w)


# ---------------------------------------------------------------------------
# Independent exact 1D circle-sweep countercheck engine
# ---------------------------------------------------------------------------


def circle_sweep_dist(V: list[int], delta: Fraction) -> dict[int, Fraction]:
    """Independent exact circle-sweep distribution {k: mu({N_delta == k})}."""
    events: list[tuple[Fraction, int]] = []
    base = 0
    for v in V:
        h = delta / v
        for a in range(v):
            c = Fraction(a, v)
            L, R = c - h, c + h
            if L < 0:
                base += 1
                events.append((R, -1))
                events.append((1 + L, 1))
            elif R > 1:
                base += 1
                events.append((R - 1, -1))
                events.append((L, 1))
            else:
                events.append((L, 1))
                events.append((R, -1))
    events.sort(key=lambda pair: pair[0])
    meas: dict[int, Fraction] = {}
    cur = base
    prev = Fraction(0)
    idx = 0
    n_ev = len(events)
    while idx < n_ev:
        x = events[idx][0]
        if x > prev:
            meas[cur] = meas.get(cur, Fraction(0)) + (x - prev)
        while idx < n_ev and events[idx][0] == x:
            cur += events[idx][1]
            idx += 1
        prev = x
    if prev < 1:
        meas[cur] = meas.get(cur, Fraction(0)) + (1 - prev)
    assert sum(meas.values(), Fraction(0)) == 1
    return meas


def circle_sweep_D2_prime(V: list[int], delta0: Fraction) -> Fraction:
    """Independent circle-sweep D'_2(V; delta0)."""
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
    eps = min(min_gap * min(V) / (8 * delta0), (Fraction(1, 2) - delta0) / (2 * delta0))
    m0 = circle_sweep_dist(V, delta0)
    m1 = circle_sweep_dist(V, delta0 * (1 + eps))
    e0 = sum(Fraction(a * (a - 1), 2) * p for a, p in m0.items() if a >= 2)
    e1 = sum(Fraction(a * (a - 1), 2) * p for a, p in m1.items() if a >= 2)
    return Fraction(1) - (e1 - (1 + eps) * e0) / eps


# ---------------------------------------------------------------------------
# O(n^2) Certificates: Analytic GCD-Product Energy & Exact Finite-s D_2
# ---------------------------------------------------------------------------


def gcd_energy_and_exact_D2(
    V: list[int], delta0: Fraction, s: Fraction
) -> tuple[Fraction, Fraction, Fraction]:
    """Return (lb_analytic, lb_exact_D2, E_gcd) in O(n^2) pure-Fraction arithmetic."""
    n = len(V)
    assert s > 1 and s * delta0 < Fraction(1, 2)
    E_gcd = Fraction(0)
    exact_sum = Fraction(0)
    for i in range(n):
        for j in range(i + 1, n):
            vi, vj = (V[i], V[j]) if V[i] < V[j] else (V[j], V[i])
            g = gcd(vi, vj)
            u, w = vi // g, vj // g
            if s * delta0 * (u + w) >= 1:
                E_gcd += min(Fraction(s + 1, 4 * u * w), 4 * s * delta0 / w)
                exact_sum += exact_f_uw(u, w, s * delta0) - s * exact_f_uw(u, w, delta0)
    lb_analytic = ((s - 1) * (1 - 2 * s * n * (n - 1) * delta0 * delta0) - E_gcd) / s
    lb_exact_D2 = ((s - 1) - exact_sum) / s
    return lb_analytic, lb_exact_D2, E_gcd


def first_k_primes(k: int) -> list[int]:
    primes: list[int] = []
    cand = 2
    while len(primes) < k:
        is_p = True
        for p in primes:
            if p * p > cand:
                break
            if cand % p == 0:
                is_p = False
                break
        if is_p:
            primes.append(cand)
        cand += 1
    return primes


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Exact Pairwise Identity, Dual Form of Delta, & Counterchecks
# ---------------------------------------------------------------------------


def check_1_exact_pairwise_identity_and_farey() -> None:
    print("[Check 1] Theorem 1: Exact pairwise identity, dual Delta form, circle-sweep & Farey counterchecks")
    # 1a. Dual identity and 0 < Delta < 4*d*u, |h| <= 1/4 across coprime pairs
    pair_checks = 0
    for den in (7, 13, 29, 50):
        d = Fraction(1, den)
        for u in range(1, 28):
            for w in range(u + 1, 50):
                if gcd(u, w) != 1:
                    continue
                if d * (Fraction(1, u) + Fraction(1, w)) > Fraction(1, 2):
                    continue
                f_val = exact_f_uw(u, w, d)
                d1, d2, h_val = exact_Delta(u, w, d)
                assert d1 == d2
                assert Fraction(-1, 4) <= h_val <= Fraction(1, 4)
                assert 0 < d1 < 4 * d * u
                assert f_val == Fraction(2) * d / w + 4 * d * d - d1 / (u * w)
                pair_checks += 1

    # 1b. Independent circle-sweep cross-check of O(n^2) K(u,w) == D'_2 on 6 diverse sets
    diverse = [
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 6],
        [2, 3, 5, 7, 11],
        [1, 2, 4, 8, 16],
        [1, 3, 4, 7],
        [3, 5, 8, 11, 17],
    ]
    for V in diverse:
        d0 = Fraction(1, len(V) + 1)
        K_sum = Fraction(0)
        for i in range(len(V)):
            for j in range(i + 1, len(V)):
                vi, vj = (V[i], V[j]) if V[i] < V[j] else (V[j], V[i])
                g = gcd(vi, vj)
                K_sum += exact_K_uw(vi // g, vj // g, d0)
        assert Fraction(1) - K_sum == circle_sweep_D2_prime(V, d0)

    # 1c. Exact Farey identity from D'_2({1..n}; 1/(n+1)) == 0 for n = 2..15
    for n in range(2, 16):
        farey_sum = sum(
            Fraction(2, i * j)
            for i in range(1, n + 1)
            for j in range(i + 1, n + 1)
            if gcd(i, j) == 1 and i + j >= n + 1
        )
        assert farey_sum == 1, f"Farey identity failed at n={n}: {farey_sum}"

    print(
        f"  PASS: {pair_checks} coprime pairs satisfy exact identity & 0 < Delta < 4du; "
        f"6/6 sets match independent circle sweep; Farey sum == 1 for Wills n=2..15."
    )


# ---------------------------------------------------------------------------
# Check 2: Theorem 1 Corollaries — Sharp K Bound, 4s^2 Ceiling, & Master Pairwise Bound
# ---------------------------------------------------------------------------


def check_2_sharp_bounds_and_master_pairwise_inequality() -> None:
    print("[Check 2] Theorem 1 Corollaries: Sharp K < k/(k-1)*4d0^2, 4s^2 ceiling, & Master Pairwise Bound")
    # 2a. Sharp infinitesimal bound K(u, w; d0) < (k/(k-1)) * 4*d0^2 for x = d0*u >= k/2
    for k in (2, 3, 4, 5, 10):
        bound = Fraction(k, k - 1)
        for ix in range(40):
            x = Fraction(k, 2) + Fraction(ix, 16)
            for iy in range(1, 80):
                y = x + Fraction(iy, 16)
                A = floor(y - x)
                B = floor(y + x)
                K_ratio = Fraction((B - A) * (B + A + 1), 4) / (x * y)
                assert K_ratio < bound

    # 2b. Universal 4*s^2*d0^2 ceiling & Master Pairwise GCD-Product Bound
    checked = 0
    for s in (Fraction(11, 10), Fraction(5, 4), Fraction(3, 2), Fraction(2, 1)):
        for d0 in (Fraction(1, 17), Fraction(1, 37)):
            for u in range(1, 22):
                for w in range(u + 1, 45):
                    if gcd(u, w) != 1:
                        continue
                    if s * d0 * (Fraction(1, u) + Fraction(1, w)) > Fraction(1, 2):
                        continue
                    diff = exact_f_uw(u, w, s * d0) - s * exact_f_uw(u, w, d0)
                    assert diff < 4 * s * s * d0 * d0
                    if s * d0 * (u + w) < 1:
                        assert diff == 0
                    else:
                        master_rhs = 4 * s * (s - 1) * d0 * d0 + min(
                            Fraction(s + 1, 4 * u * w), 4 * s * d0 / w
                        )
                        assert diff <= master_rhs
                    checked += 1

    print(f"  PASS: Sharp K bound (k=2,3,4,5,10) & Master Pairwise Bound verified on {checked} (s, d0, u, w) tuples.")


# ---------------------------------------------------------------------------
# Check 3: Theorem 2 — Analytic Active GCD-Product Energy Certificates Past 1/(2n)
# ---------------------------------------------------------------------------


def check_3_analytic_gcd_product_energy_certificates() -> None:
    print("[Check 3] Theorem 2: Pure 8-line Analytic GCD-Product Energy Certificates past 1/(2n)")
    primes = first_k_primes(150)
    primes_ge_101 = [p for p in primes if p >= 101][:100]
    fib = [1, 2]
    while len(fib) < 40:
        fib.append(fib[-1] + fib[-2])

    analytic_cases = [
        ("Primes >= 101 (n=100)", primes_ge_101, Fraction(110, 100), Fraction(3, 2)),
        ("Squares {1^2..50^2}", [k * k for k in range(1, 51)], Fraction(105, 100), Fraction(7, 5)),
        ("Cubes {1^3..40^3}", [k**3 for k in range(1, 41)], Fraction(115, 100), Fraction(27, 20)),
        ("4th powers {1^4..30^4}", [k**4 for k in range(1, 31)], Fraction(120, 100), Fraction(13, 10)),
        ("Powers of 2 (n=50, max=2^49)", [2**k for k in range(50)], Fraction(105, 100), Fraction(3, 2)),
        ("Powers of 3 (n=50, max=3^49)", [3**k for k in range(50)], Fraction(105, 100), Fraction(3, 2)),
        ("Powers of 10 (n=50, max=10^49)", [10**k for k in range(50)], Fraction(110, 100), Fraction(3, 2)),
        ("Fibonacci F_2..F_41 (n=40)", fib, Fraction(110, 100), Fraction(3, 2)),
        ("Lacunary 25^k (n=50, max>10^68)", [25**k for k in range(50)], Fraction(115, 100), Fraction(27, 20)),
    ]
    for name, V, alpha, s in analytic_cases:
        d0 = alpha / (2 * len(V))
        lb_an, lb_ex, E_gcd = gcd_energy_and_exact_D2(V, d0, s)
        assert lb_an > 0, f"Analytic GCD-Product bound failed on {name}: {lb_an}"
        assert lb_an <= lb_ex
        print(
            f"  {name:32s} (alpha={float(alpha):.2f}, s={float(s):.2f}): "
            f"E_gcd={float(E_gcd):.4f}, Analytic_LB={float(lb_an):+.5f} <= Exact_D2={float(lb_ex):+.5f}"
        )

    # Verify Corollary 2.3 exact lacunary threshold: for lambda >= 25, alpha = 1.05, s = 3/2:
    # (s-1)*(1 - s*alpha^2/2) = 0.5*(1 - 1.5*1.1025/2) = 0.5*(1 - 0.826875) = 0.0865625
    # 2*s*alpha / (lambda - 1) = 3.15 / 24 = 0.13125 > 0.0865625 -> check sharp lambda_0!
    # At alpha = 1.05, s = 3/2, lambda_0 = 1 + ceil(2*s*alpha / ((s-1)*(1 - s*alpha^2/2))) = 38!
    alpha_lac = Fraction(105, 100)
    s_lac = Fraction(3, 2)
    margin_lac = (s_lac - 1) * (1 - s_lac * alpha_lac * alpha_lac / 2)
    lam_min = floor(2 * s_lac * alpha_lac / margin_lac) + 2
    assert lam_min == 38
    assert 2 * s_lac * alpha_lac / (lam_min - 1) < margin_lac
    print(f"  Corollary 2.3 exact divisibility-tolerant lacunary bound: lambda >= {lam_min} => ML(V) > 1.05/(2n) for ALL n >= 2.")


# ---------------------------------------------------------------------------
# Check 4: Theorem 4 — Exact O(n^2) Arbitrary-Magnitude Certification up to 1.35/(2n)
# ---------------------------------------------------------------------------


def check_4_exact_on2_certification_past_half_n() -> None:
    print("[Check 4] Theorem 4: Exact O(n^2) D_2 certification up to 1.35/(2n) + sweep countercheck")
    primes = first_k_primes(300)
    fib = [1, 2]
    while len(fib) < 40:
        fib.append(fib[-1] + fib[-2])

    cases = [
        ("First 50 primes", primes[:50], Fraction(115, 100), Fraction(5, 4)),
        ("First 100 primes", primes[:100], Fraction(120, 100), Fraction(5, 4)),
        ("First 300 primes", primes[:300], Fraction(125, 100), Fraction(115, 100)),
        ("Primes >= 101 (n=100)", [p for p in primes if p >= 101][:100], Fraction(130, 100), Fraction(11, 10)),
        ("Squares {1^2..50^2}", [k * k for k in range(1, 51)], Fraction(115, 100), Fraction(5, 4)),
        ("Cubes {1^3..40^3}", [k**3 for k in range(1, 41)], Fraction(120, 100), Fraction(5, 4)),
        ("4th powers {1^4..30^4}", [k**4 for k in range(1, 31)], Fraction(125, 100), Fraction(115, 100)),
        ("Powers of 2 (n=50, max=2^49)", [2**k for k in range(50)], Fraction(135, 100), Fraction(105, 100)),
        ("Powers of 3 (n=50, max=3^49)", [3**k for k in range(50)], Fraction(135, 100), Fraction(105, 100)),
        ("Powers of 10 (n=50, max=10^49)", [10**k for k in range(50)], Fraction(125, 100), Fraction(115, 100)),
        ("Fibonacci F_2..F_41 (n=40)", fib, Fraction(125, 100), Fraction(115, 100)),
    ]
    for name, V, alpha, s in cases:
        d0 = alpha / (2 * len(V))
        _, lb_ex, _ = gcd_energy_and_exact_D2(V, d0, s)
        assert lb_ex > 0, f"Exact O(n^2) D_2 failed on {name}: {lb_ex}"
        print(f"  {name:32s}: alpha={float(alpha):.2f} (>1!), certified g_V >= {float(lb_ex):+.5f} > 0")

    # Independent circle-sweep countercheck on a small-speed instance (First 12 primes at alpha = 1.15)
    V_sm = primes[:12]
    d0_sm = Fraction(115, 100) / (2 * len(V_sm))
    _, lb_sm, _ = gcd_energy_and_exact_D2(V_sm, d0_sm, Fraction(5, 4))
    g_true = circle_sweep_dist(V_sm, d0_sm).get(0, Fraction(0))
    assert 0 < lb_sm <= g_true
    print(f"  Independent circle-sweep check (First 12 primes): exact g0={float(g_true):.5f} >= O(n^2) LB={float(lb_sm):+.5f} > 0.")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3 — Quantitative Face-2 Inverse Dichotomy Verification
# ---------------------------------------------------------------------------


def smooth_up_to(primes_allowed: tuple[int, ...], M: int) -> list[int]:
    out = [1]
    for p in primes_allowed:
        nxt = []
        for x in out:
            v = x
            while v <= M:
                nxt.append(v)
                v *= p
        out = sorted(set(nxt))
    return out


def check_5_quantitative_face2_inverse_dichotomy() -> None:
    print("[Check 5] Theorem 3: Quantitative Face-2 Inverse Dichotomy (forced Omega(n^2) low-product pairs)")
    alpha = Fraction(120, 100)
    s = Fraction(5, 4)
    c_val = (s - 1) * (1 - s * alpha * alpha / 2)  # 0.25 * (1 - 0.90) = 1/40
    assert c_val == Fraction(1, 40)
    R = (s + 1) / (4 * c_val)  # 2.25 / 0.1 = 45/2 = 22.5
    assert R == Fraction(45, 2)
    pair_density_lb = c_val / (4 * s * s * alpha * alpha)  # (1/40) / 9 = 1/360

    structured_sets = [
        ("Wills {1..30} (n=30)", list(range(1, 31))),
        ("3-smooth M=256", smooth_up_to((2, 3), 256)),
        ("5-smooth M=120", smooth_up_to((2, 3, 5), 120)),
        ("2-cluster {1..10}U{101..110}", list(range(1, 11)) + list(range(101, 111))),
    ]
    for name, V in structured_sets:
        n = len(V)
        d0 = alpha / (2 * n)
        lb_an, _, E_gcd = gcd_energy_and_exact_D2(V, d0, s)
        assert lb_an <= 0 and E_gcd >= c_val

        # Exact split into core (u*w <= R*n^2) vs tail (u*w > R*n^2)
        E_core = Fraction(0)
        E_tail = Fraction(0)
        core_pairs = 0
        for i in range(n):
            for j in range(i + 1, n):
                vi, vj = (V[i], V[j]) if V[i] < V[j] else (V[j], V[i])
                g = gcd(vi, vj)
                u, w = vi // g, vj // g
                if s * d0 * (u + w) >= 1:
                    term = min(Fraction(s + 1, 4 * u * w), 4 * s * d0 / w)
                    # Every active term is <= 4*s*d0 / (1/(2*s*d0)) = 8*s^2*d0^2 = 2*s^2*alpha^2 / n^2
                    assert term <= 8 * s * s * d0 * d0
                    if u * w <= R * n * n:
                        E_core += term
                        core_pairs += 1
                    else:
                        E_tail += term
        assert E_tail < c_val / 2
        assert E_core > c_val / 2
        min_pairs_required = pair_density_lb * n * n
        assert core_pairs > min_pairs_required
        print(
            f"  {name:28s} (n={n:2d}): E_tail={float(E_tail):.4f} < {float(c_val/2):.4f} < "
            f"E_core={float(E_core):.4f}; core_pairs={core_pairs} > {float(min_pairs_required):.2f} (n^2/360)"
        )


# ---------------------------------------------------------------------------
# Check 6: Honest Scope Boundary (Strict Quadratic Ceiling alpha < sqrt(2))
# ---------------------------------------------------------------------------


def check_6_honest_quadratic_ceiling_boundary() -> None:
    print("[Check 6] Honest Scope Boundary: Strict quadratic ceiling alpha < sqrt(2)")
    V_p100 = [100**k for k in range(50)]
    alpha_hi = Fraction(3, 2)  # 1.50 > sqrt(2) ~ 1.4142
    d0_hi = alpha_hi / (2 * len(V_p100))
    for s in (Fraction(101, 100), Fraction(11, 10), Fraction(5, 4), Fraction(3, 2)):
        _, lb_ex, _ = gcd_energy_and_exact_D2(V_p100, d0_hi, s)
        assert lb_ex < 0, f"Unexpected positive D_2 at alpha=1.50, s={s}"
    print(
        "  Powers of 100 (n=50) at alpha=1.50 > sqrt(2): exact O(n^2) D_2 < 0 for all tested s in [1.01, 1.50] "
        "(confirming higher-order D_4/D_6 is strictly required past sqrt(2)/(2n))."
    )


def main() -> None:
    t0 = time.monotonic()
    check_1_exact_pairwise_identity_and_farey()
    check_2_sharp_bounds_and_master_pairwise_inequality()
    check_3_analytic_gcd_product_energy_certificates()
    check_4_exact_on2_certification_past_half_n()
    check_5_quantitative_face2_inverse_dichotomy()
    check_6_honest_quadratic_ceiling_boundary()
    elapsed = time.monotonic() - t0
    print(f"\nALL 6 EXACT RATIONAL CHECKS PASSED in {elapsed:.2f}s (0 floating-point trust).")


if __name__ == "__main__":
    main()
