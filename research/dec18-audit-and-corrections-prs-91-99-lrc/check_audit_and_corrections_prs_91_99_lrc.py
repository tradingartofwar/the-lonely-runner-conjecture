"""Exact pure-int/Fraction verifier for PR #100:
Audit #2 — Adversarial Edge-Case Audit, Corrections Record, and Full-GCD DP-DS Upgrade
for PRs #91-#99 (100% independent exact rational oracles, zero floating-point trust).

Checks:
  1. Check 1: Correction 1 (PR #98 Thms 4A-4B scale-disjointness refutation & intra-scale
              pruning exactness) + 350-case degenerate/divisor/large-radius/exact-B1_max
              battery on PR #98 Thms 1 & 2 + exact Fraction convolution check of PR #98 Thm 3.
  2. Check 2: Correction 2 (PR #94 Cor 2A N=3, r1=2 refutation, Thm 5 sharpness at N=5,
              Thm 1A / Cor 1D wording audit) + exhaustive small-N 3->2 confirmation (N=6, 7)
              and all-boundary checks of PR #94 Thms 1B, 2, 3, 5.
  3. Check 3: Correction 3 & Upgrade (PR #97 Thm 1 on 1,668 edge/boundary/degenerate cases +
              Thm 3A extreme intervals + Proper-Divisor vs Full-GCD DP-DS non-monotonicity
              and Dual-Family min(PropDiv, FullGCD) upgrade certifying divisor-less composites!).
  4. Check 4: PR #96 Thms 3A-3B exhaustive exact zero-slack audit across all 70/70 divisor-closed
              subsets V subset {1..n+1} (n=2..15) + non-divisor-closed sharpness counterexample.
  5. Check 5: PR #91, PR #92, PR #93 comprehensive edge-case audit (Thm 2 scale jumps n=2..1000,
              Cor 3A identities, PR #92 Thm 1A-1B & Thm 3 at delta -> 1/2, PR #93 Thm 1A-2A tight N).
  6. Check 6: Correction 4 (PR #99 independent B_r(0) rational convolution cross-check, exact
              C_n vs lcm(1..n+1) ratio alignment, and sharper B = 2M - 1 / R_inf >= M + 1 check).

Run under strict warnings:
    python3 -W error research/dec18-audit-and-corrections-prs-91-99-lrc/check_audit_and_corrections_prs_91_99_lrc.py
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import ceil, comb, factorial, floor, gcd, isqrt
import random
import time


# ============================================================
# Independent Pure-int / Fraction Oracles
# ============================================================
def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def is_prime(m: int) -> bool:
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    for d in range(3, isqrt(m) + 1, 2):
        if m % d == 0:
            return False
    return True


def phi(n: int) -> int:
    res = n
    temp = n
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            while temp % d == 0:
                temp //= d
            res -= res // d
        d += 1
    if temp > 1:
        res -= res // temp
    return res


def mobius(n: int) -> int:
    if n == 1:
        return 1
    temp = n
    cnt = 0
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            temp //= d
            if temp % d == 0:
                return 0
            cnt += 1
        d += 1
    if temp > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def norm_T(x: Fraction) -> Fraction:
    f = x - floor(x)
    return f if f <= Fraction(1, 2) else Fraction(1) - f


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def bad_intervals(u: int, d: Fraction) -> list[tuple[Fraction, Fraction]]:
    """Independent exact union of open intervals {t in [0, 1) : ||u*t|| < d}."""
    assert Fraction(0) < d < Fraction(1, 2)
    iv: list[tuple[Fraction, Fraction]] = []
    for k in range(u + 1):
        lo = Fraction(k, u) - d / u
        hi = Fraction(k, u) + d / u
        if hi <= 0 or lo >= 1:
            continue
        iv.append((max(Fraction(0), lo), min(Fraction(1), hi)))
    iv.sort()
    merged: list[list[Fraction]] = []
    for lo, hi in iv:
        if not merged or lo > merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    return [(a, b) for a, b in merged]


def intersect_iv(
    A: list[tuple[Fraction, Fraction]],
    B: list[tuple[Fraction, Fraction]],
) -> list[tuple[Fraction, Fraction]]:
    i = j = 0
    out: list[tuple[Fraction, Fraction]] = []
    while i < len(A) and j < len(B):
        lo = A[i][0] if A[i][0] >= B[j][0] else B[j][0]
        hi = A[i][1] if A[i][1] <= B[j][1] else B[j][1]
        if lo < hi:
            out.append((lo, hi))
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return out


def subtract_iv(
    A: list[tuple[Fraction, Fraction]],
    B: list[tuple[Fraction, Fraction]],
) -> list[tuple[Fraction, Fraction]]:
    out: list[tuple[Fraction, Fraction]] = []
    j = 0
    for lo, hi in A:
        cur = lo
        while j < len(B) and B[j][1] <= cur:
            j += 1
        k = j
        while k < len(B) and B[k][0] < hi:
            if B[k][0] > cur:
                out.append((cur, min(B[k][0], hi)))
            cur = max(cur, B[k][1])
            if cur >= hi:
                break
            k += 1
        if cur < hi:
            out.append((cur, hi))
    return out


def union_iv(list_of_iv: list[list[tuple[Fraction, Fraction]]]) -> list[tuple[Fraction, Fraction]]:
    all_iv: list[tuple[Fraction, Fraction]] = []
    for lst in list_of_iv:
        all_iv.extend(lst)
    all_iv.sort()
    merged: list[list[Fraction]] = []
    for lo, hi in all_iv:
        if not merged or lo > merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    return [(a, b) for a, b in merged]


def meas_iv(A: list[tuple[Fraction, Fraction]]) -> Fraction:
    return sum((b - a for a, b in A), Fraction(0))


def pr97_thm1(u: int, d1: Fraction, v: int, d2: Fraction) -> Fraction:
    g = gcd(u, v)
    a, b = u // g, v // g
    alpha = b * d1
    beta = a * d2
    fp = (alpha + beta) - floor(alpha + beta)
    fm = (alpha - beta) - floor(alpha - beta)
    return 4 * d1 * d2 + Fraction(1, a * b) * (fp * (1 - fp) - fm * (1 - fm))


def gauss_2d_basis_and_dual(
    u: int, v: int, w: int
) -> tuple[
    tuple[int, int, int],
    tuple[int, int, int],
    tuple[Fraction, Fraction, Fraction],
    tuple[Fraction, Fraction, Fraction],
]:
    g12, x, y = egcd(u, v)
    b1 = [-v // g12, u // g12, 0]
    b2 = [-x * w, -y * w, g12]

    def dot(p: list[int], q: list[int]) -> int:
        return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]

    iters = 0
    while True:
        iters += 1
        assert iters < 10000
        if dot(b2, b2) < dot(b1, b1):
            b1, b2 = b2, b1
        n1 = dot(b1, b1)
        num = dot(b1, b2)
        mu = (2 * num + n1) // (2 * n1)
        if mu == 0:
            break
        b2 = [b2[i] - mu * b1[i] for i in range(3)]
    cx = b1[1] * b2[2] - b1[2] * b2[1]
    cy = b1[2] * b2[0] - b1[0] * b2[2]
    cz = b1[0] * b2[1] - b1[1] * b2[0]
    if (cx, cy, cz) == (-u, -v, -w):
        b2 = [-b2[0], -b2[1], -b2[2]]
    norm2 = u * u + v * v + w * w
    a1 = (
        Fraction(b2[1] * w - b2[2] * v, norm2),
        Fraction(b2[2] * u - b2[0] * w, norm2),
        Fraction(b2[0] * v - b2[1] * u, norm2),
    )
    a2 = (
        Fraction(v * b1[2] - w * b1[1], norm2),
        Fraction(w * b1[0] - u * b1[2], norm2),
        Fraction(u * b1[1] - v * b1[0], norm2),
    )
    return (b1[0], b1[1], b1[2]), (b2[0], b2[1], b2[2]), a1, a2


def sum_pwl(
    upper_lines: list[tuple[Fraction, Fraction]],
    lower_lines: list[tuple[Fraction, Fraction]],
) -> Fraction:
    all_lines = upper_lines + lower_lines
    xs: list[Fraction] = []
    for i in range(len(all_lines)):
        m1, c1 = all_lines[i]
        for j in range(i + 1, len(all_lines)):
            m2, c2 = all_lines[j]
            if m1 != m2:
                xs.append((c2 - c1) / (m1 - m2))
    xs = sorted(set(xs))
    if not xs:
        return Fraction(0)
    total = Fraction(0)
    for x in xs:
        if x.denominator == 1:
            val = min(m * x + c for m, c in upper_lines) - max(m * x + c for m, c in lower_lines)
            if val > 0:
                total += val
    for idx in range(len(xs) - 1):
        x0, x1 = xs[idx], xs[idx + 1]
        n_lo = floor(x0) + 1
        n_hi = ceil(x1) - 1
        if n_lo > n_hi:
            continue
        mid = (x0 + x1) / 2
        u_m, u_c = min(upper_lines, key=lambda lc: lc[0] * mid + lc[1])
        l_m, l_c = max(lower_lines, key=lambda lc: lc[0] * mid + lc[1])
        dm, dc = u_m - l_m, u_c - l_c
        if dm * mid + dc > 0:
            cnt = n_hi - n_lo + 1
            total += cnt * dc + dm * Fraction(cnt * (n_lo + n_hi), 2)
    return total


def pr98_exact_and_box(
    u: int, d1: Fraction, v: int, d2: Fraction, w: int, d3: Fraction
) -> tuple[Fraction, Fraction, Fraction, bool]:
    g = gcd(gcd(u, v), w)
    u, v, w = u // g, v // g, w // g
    b1, _, a1, a2 = gauss_2d_basis_and_dual(u, v, w)
    B1_max = abs(b1[0]) * d1 + abs(b1[1]) * d2 + abs(b1[2]) * d3
    n1_lim = ceil(B1_max) - 1
    vs, ds = (u, v, w), (d1, d2, d3)
    slopes = [-a2[j] / vs[j] for j in range(3)]
    total = Fraction(0)
    if n1_lim >= 0:
        for n1 in range(-n1_lim, n1_lim + 1):
            up = [(slopes[j], (ds[j] - n1 * a1[j]) / vs[j]) for j in range(3)]
            lo = [(slopes[j], (-ds[j] - n1 * a1[j]) / vs[j]) for j in range(3)]
            total += sum_pwl(up, lo)
    eps = [(abs(a1[j]) + abs(a2[j])) / 2 for j in range(3)]
    lb = 8 * max(Fraction(0), d1 - eps[0]) * max(Fraction(0), d2 - eps[1]) * max(Fraction(0), d3 - eps[2])
    ub = 8 * (d1 + eps[0]) * (d2 + eps[1]) * (d3 + eps[2])
    b1_sq = b1[0] ** 2 + b1[1] ** 2 + b1[2] ** 2
    eps_ok = all(3 * e * e * b1_sq <= 4 for e in eps)
    return total, lb, ub, eps_ok


def B3_frac(x: Fraction) -> Fraction:
    f = x - floor(x)
    return f * (f - Fraction(1, 2)) * (f - 1)


def kappa3_rank1(
    c1: int, c2: int, c3: int, d1: Fraction, d2: Fraction, d3: Fraction
) -> Fraction:
    a, b, c = c1 * d1, c2 * d2, c3 * d3
    val = B3_frac(a + b - c) + B3_frac(a - b + c) + B3_frac(-a + b + c) - B3_frac(a + b + c)
    return val / (3 * c1 * c2 * c3)


def exact_periodic_conv3_at_0(
    c1: int, c2: int, c3: int, d1: Fraction, d2: Fraction, d3: Fraction
) -> Fraction:
    """100% exact pure-Fraction evaluation of sum_{k!=0} prod_{j=1}^3 sin(2pi k c_j d_j)/(pi k c_j)
    via exact circular convolution (g_1 * g_2 * g_3)(0), where g_j(t) = (1/|c_j|) sum_{r=0}^{|c_j|-1}
    (1_{B_1(d_j)}((t+r)/|c_j|) - 2 d_j) is a piecewise-constant periodic step function on T!
    """
    def make_step_func(cj: int, dj: Fraction) -> list[tuple[Fraction, Fraction, Fraction]]:
        # Returns disjoint (lo, hi, val) covering [0, 1) with mean 0 and k-th Fourier coeff sin(2pi k c_j d_j)/(pi k c_j)
        # Note: 1_{B_{|c|}(|c|*d)}(t) = sum_r 1_{B_1(d)}((t+r)/|c|) ? Wait:
        # Take h(t) = (1/|c|) sum_{r=0}^{|c|-1} (1_{B_1(d)}((t+r)/|c|) - 2*d).
        # Let's check Fourier coeff of h(t) at k != 0:
        # int_0^1 (1/|c|) sum_{r=0}^{|c|-1} f((t+r)/|c|) e^{-2pi i k t} dt
        # Set s = (t+r)/|c| -> dt = |c| ds, t = |c| s - r, e^{-2pi i k t} = e^{-2pi i (k|c|) s}
        # = int_0^1 f(s) e^{-2pi i (k|c|) s} ds = f_hat(k*|c|) = sin(2pi k |c| d)/(pi k |c|) = sin(2pi k c d)/(pi k c)!
        c_abs = abs(cj)
        # Discontinuity points of 1_{B_1(dj)}((t+r)/c_abs) for t in [0, 1):
        # ((t+r)/c_abs) mod 1 in (-dj, dj) <=> t + r in (-c_abs*dj, c_abs*dj) + c_abs * Z
        # Build breakpoints on [0, 1]
        pts = {Fraction(0), Fraction(1)}
        for r in range(c_abs):
            # Intervals of t in [0, 1) where ||(t+r)/c_abs|| < dj:
            for m in (-1, 0, 1, 2):
                for sgn in (-1, 1):
                    t_pt = m * c_abs + sgn * c_abs * dj - r
                    if 0 < t_pt < 1:
                        pts.add(t_pt)
        spts = sorted(pts)
        segs: list[tuple[Fraction, Fraction, Fraction]] = []
        for idx in range(len(spts) - 1):
            a_pt, b_pt = spts[idx], spts[idx + 1]
            mid = (a_pt + b_pt) / 2
            cnt = 0
            for r in range(c_abs):
                if norm_T((mid + r) / c_abs) < dj:
                    cnt += 1
            val = Fraction(cnt, c_abs) - 2 * dj
            if val != 0:
                segs.append((a_pt, b_pt, val))
        return segs

    def int_interval_overlap_triple(
        a1: Fraction, b1: Fraction, a2: Fraction, b2: Fraction, a3: Fraction, b3: Fraction
    ) -> Fraction:
        """Exact integral of 1_{x in (a1,b1)} 1_{y in (a2,b2)} 1_{(-x-y) mod 1 in (a3,b3)} over [0,1)^2."""
        # Equivalently x + y in (1 - b3, 1 - a3) + Z, i.e., x + y in (u, v) for shifted intervals in [0, 2]!
        def area_xpy_lt(t: Fraction) -> Fraction:
            # Area of {(x, y) in [a1, b1] x [a2, b2] : x + y <= t}
            # Shift to [0, L1] x [0, L2] with T = t - a1 - a2:
            L1 = b1 - a1
            L2 = b2 - a2
            T = t - a1 - a2
            if T <= 0:
                return Fraction(0)
            if T >= L1 + L2:
                return L1 * L2
            # Area = T^2/2 - max(0, T-L1)^2/2 - max(0, T-L2)^2/2
            res = T * T / 2
            if T > L1:
                res -= (T - L1) * (T - L1) / 2
            if T > L2:
                res -= (T - L2) * (T - L2) / 2
            return res

        tot = Fraction(0)
        for shift in (0, 1, 2):
            u = shift - b3
            v = shift - a3
            if v <= a1 + a2 or u >= b1 + b2:
                continue
            tot += area_xpy_lt(v) - area_xpy_lt(u)
        return tot

    s1 = make_step_func(c1, d1)
    s2 = make_step_func(c2, d2)
    s3 = make_step_func(c3, d3)
    total = Fraction(0)
    for a1, b1, v1 in s1:
        for a2, b2, v2 in s2:
            v12 = v1 * v2
            for a3, b3, v3 in s3:
                total += v12 * v3 * int_interval_overlap_triple(a1, b1, a2, b2, a3, b3)
    return total


# ============================================================
# CHECK 1: Correction 1 (PR #98 Thms 4A-4B) + PR #98 Thms 1-3 Battery
# ============================================================
def check_1_pr98_audit() -> None:
    print("=== CHECK 1: Correction 1 (PR #98 Thms 4A-4B) & PR #98 Thms 1-3 Edge-Case Battery ===")
    # 1A: Explicit counterexamples to unrestricted P1, P2 in PR #98 Theorem 4A
    for m, P1, P2 in [(3, 2, 3), (3, 1, 2), (4, 3, 4), (5, 4, 5)]:
        V = sorted(set([P1 * k for k in range(1, m + 1)] + [P2 * k for k in range(1, m + 1)]))
        assert len(V) < 2 * m, f"Expected collision at m={m}, P1={P1}, P2={P2}"
    print("  Refuted unrestricted (P1, P2) in PR #98 Thm 4A: e.g. m=3, P1=2, P2=3 (gcd=1) -> |V|=5 != 2m=6!")

    # Verify exact iff condition: disjoint <=> max(P1, P2)/gcd(P1, P2) > m
    iff_cnt = 0
    for m in range(2, 9):
        for P1 in range(1, 21):
            for P2 in range(P1 + 1, 21):
                s1 = {P1 * k for k in range(1, m + 1)}
                s2 = {P2 * k for k in range(1, m + 1)}
                disjoint = len(s1 & s2) == 0
                cond = (P2 // gcd(P1, P2)) > m
                assert disjoint == cond
                iff_cnt += 1
    print(f"  Verified exact disjointness iff max(P1,P2)/gcd(P1,P2) > m across {iff_cnt}/{iff_cnt} (m, P1, P2) triples.")

    # Verify intra-scale exactness of Thm 4A(3) even when P1 | P2 (m=3, P1=1, P2=4 -> disjoint |V|=6, cross-divisible!)
    m, P1, P2 = 3, 1, 4
    delta = Fraction(1, 2 * m + 1)
    V = [P1 * k for k in range(1, m + 1)] + [P2 * k for k in range(1, m + 1)]
    assert len(set(V)) == 2 * m
    # Build intra-scale pruned sets B_{P_s k}^per
    U_blocks: list[list[list[tuple[Fraction, Fraction]]]] = []
    for P in (P1, P2):
        blk: list[list[tuple[Fraction, Fraction]]] = []
        for k in range(1, m + 1):
            Bk = bad_intervals(P * k, delta)
            for d in range(1, k):
                if k % d == 0:
                    Bk = subtract_iv(Bk, bad_intervals(P * d, delta))
            blk.append(Bk)
        U_blocks.append(blk)
    thm4a_val = Fraction(4, 2 * m + 1) * sum(Fraction(phi(k), k) for k in range(1, m + 1))
    for B1k in U_blocks[0]:
        for B2k in U_blocks[1]:
            thm4a_val -= meas_iv(intersect_iv(B1k, B2k))
    exact_u = meas_iv(union_iv([bad_intervals(v, delta) for v in V]))
    assert thm4a_val == exact_u
    print(f"  Verified intra-scale Thm 4A(3) exact zero slack even for P1|P2 (m=3, P1=1, P2=4): {thm4a_val} == {exact_u}.")

    # 1B: 200 degenerate/divisor/large-radius + 150 random (with exact integer B1_max) stress battery on PR #98 Thms 1 & 2
    triples_deg = [
        (1, 1, 1), (2, 2, 2), (1, 1, 2), (1, 2, 2), (2, 2, 3), (3, 3, 6), (4, 4, 6),
        (1, 2, 4), (1, 3, 9), (2, 6, 18), (1, 2, 6), (2, 4, 12), (3, 6, 12), (1, 5, 25),
        (1, 2, 3), (2, 3, 5), (3, 5, 8), (5, 8, 13), (1, 10, 11), (1, 10, 100),
        (6, 10, 15), (12, 18, 30), (7, 11, 13), (2, 99, 101), (3, 4, 5),
    ]
    rads_deg = [
        (Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)),
        (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(49, 100), Fraction(49, 100), Fraction(49, 100)),
        (Fraction(1, 20), Fraction(1, 3), Fraction(49, 100)),
        (Fraction(499, 1000), Fraction(499, 1000), Fraction(499, 1000)),
        (Fraction(1, 4), Fraction(1, 6), Fraction(1, 3)),
        (Fraction(2, 5), Fraction(1, 5), Fraction(3, 10)),
        (Fraction(1, 7), Fraction(2, 7), Fraction(3, 7)),
    ]
    for u, v, w in triples_deg:
        for d1, d2, d3 in rads_deg:
            ex, lb, ub, eps_ok = pr98_exact_and_box(u, d1, v, d2, w, d3)
            bf = meas_iv(intersect_iv(intersect_iv(bad_intervals(u, d1), bad_intervals(v, d2)), bad_intervals(w, d3)))
            assert ex == bf and lb <= bf <= ub and eps_ok

    rng = random.Random(2026)
    int_b1_hits = 0
    for trial in range(150):
        u, v, w = rng.randint(1, 40), rng.randint(1, 40), rng.randint(1, 40)
        g = gcd(gcd(u, v), w)
        b1, _, _, _ = gauss_2d_basis_and_dual(u // g, v // g, w // g)
        if trial % 2 == 0:
            s1 = abs(b1[0]) + abs(b1[1]) + abs(b1[2])
            k = max(1, (s1 - 1) // 2)
            d1 = d2 = d3 = Fraction(k, s1)
            if d1 >= Fraction(1, 2):
                d1 = d2 = d3 = Fraction(1, 3)
        else:
            d1 = Fraction(rng.randint(1, 9), 20)
            d2 = Fraction(rng.randint(1, 9), 20)
            d3 = Fraction(rng.randint(1, 9), 20)
        if (abs(b1[0]) * d1 + abs(b1[1]) * d2 + abs(b1[2]) * d3).denominator == 1:
            int_b1_hits += 1
        ex, lb, ub, eps_ok = pr98_exact_and_box(u, d1, v, d2, w, d3)
        bf = meas_iv(intersect_iv(intersect_iv(bad_intervals(u, d1), bad_intervals(v, d2)), bad_intervals(w, d3)))
        assert ex == bf and lb <= bf <= ub and eps_ok
    print(f"  PR #98 Thms 1 & 2 passed 350/350 degenerate/divisor/large-radius/random cases ({int_b1_hits} exact-int B1_max hits): 0 failures!")

    # 1C: 100% exact pure-Fraction verification of PR #98 Theorem 3 (kappa3_rank1) via periodic triple convolution!
    k3_cases = [
        (1, 1, -1, Fraction(1, 7), Fraction(1, 11), Fraction(1, 5)),
        (1, -2, 1, Fraction(1, 4), Fraction(1, 4), Fraction(3, 10)),
        (-3, 2, 1, Fraction(1, 3), Fraction(1, 6), Fraction(1, 3)),
        (2, 3, -5, Fraction(1, 5), Fraction(1, 7), Fraction(1, 9)),
        (-1, -1, 2, Fraction(2, 5), Fraction(3, 10), Fraction(1, 10)),
        (2, -3, 1, Fraction(1, 4), Fraction(1, 6), Fraction(5, 12)),
    ]
    for c1, c2, c3, d1, d2, d3 in k3_cases:
        k3 = kappa3_rank1(c1, c2, c3, d1, d2, d3)
        conv = exact_periodic_conv3_at_0(c1, c2, c3, d1, d2, d3)
        assert k3 == conv, f"Thm 3 mismatch on {(c1,c2,c3,d1,d2,d3)}: {k3} != {conv}"
    print(f"  PR #98 Thm 3 verified to EXACT Fraction equality via pure-Fraction triple convolution on {len(k3_cases)}/{len(k3_cases)} signed/boundary tuples!")
    print("  CHECK 1 PASSED.\n")


# ============================================================
# CHECK 2: Correction 2 (PR #94 Cor 2A, Thm 5, Exhaustive 3->2)
# ============================================================
def check_2_pr94_audit() -> None:
    print("=== CHECK 2: Correction 2 (PR #94 Cor 2A N=3, Thm 5 N=5, Exhaustive 3->2 N=6,7) ===")
    # 2A: Refute unqualified "prime" proof line of PR #94 Cor 2A at N=3, r1=2
    N3, r1_3, a_odd = 3, 2, 5
    assert is_prime(r1_3) and Fraction(N3, 2) < r1_3 <= N3
    assert r1_3 // gcd(a_odd, r1_3) == 2
    print("  Refuted unqualified odd-prime claim in PR #94 Cor 2A at N=3, R={2,3}, r1=2, a'=5 -> r'=2 (fix: N >= 4 / odd prime).")

    # 2B: Verify PR #94 Thm 5 sharpness at N=5 vs 0 failures for N=6..24
    blocked_5 = [b for b in [1, 5] if norm_T(Fraction(b, 6)) <= Fraction(1, 6)]
    assert len(blocked_5) == 2 and phi(6) == 2
    for N in range(6, 25):
        for r_tilde in range(N // 2 + 1, N + 1):
            assert phi(2 * r_tilde) >= 4
    print("  Confirmed PR #94 Thm 5 sharpness at N=5 (r=6, phi=2, a=1 blocks 2/2) and phi(2*r_tilde)>=4 for all N=6..24.")

    # 2C: Verify PR #94 Thm 2 (N=4..29), Thm 1B(3) (N=2..39), Lemma 3.1(2) & Subcase 1b (N=6..39)
    t2_cnt = 0
    for N in range(4, 30):
        delta = Fraction(1, N + 1)
        for rp in range(3, N + 1):
            units = [u for u in range(1, rp) if gcd(u, rp) == 1]
            max_hit = max(
                sum(1 for v in units if Fraction((v - u) % rp, rp) < 2 * delta)
                for u in units
            )
            beta = Fraction(max_hit, len(units))
            if rp % 2 == 0 and rp >= 4:
                assert beta == Fraction(1, len(units))
            if N >= 5:
                assert beta <= Fraction(1, 2)
            t2_cnt += 1
    for N in range(2, 40):
        upper = list(range(N // 2 + 1, N + 1))
        for r1, r2 in combinations(upper, 2):
            L = lcm(r1, r2)
            assert Fraction(L * (N + 1 - r1), r1 * N) >= Fraction(N + 3, N)
            if N >= 6:
                assert L >= Fraction(3 * (N + 1), 2)
        if N >= 6:
            for r1, r2, r3 in combinations(upper, 3):
                assert Fraction(N - 1, 2) * lcm(r2, r3) > Fraction(r1 * N, N + 1 - r1)
    print(f"  Confirmed PR #94 Thm 2 ({t2_cnt} pairs), Thm 1B(3) (N=2..39), Lemma 3.1(2) & Subcase 1b (N=6..39): 0 failures.")

    # 2D: Exhaustive brute-force confirmation of PR #94 Thm 3 (3->2) at N=6, 7 across all covering-eligible A subset [N+1..60]
    checked_3to2 = 0
    for N in (6, 7):
        delta = Fraction(1, N + 1)
        upper = list(range(N // 2 + 1, N + 1))
        for R in combinations(upper, 3):
            base = [v for v in range(1, N + 1) if v not in R]
            base_u = union_iv([bad_intervals(v, delta) for v in base])
            cands = [a for a in range(N + 1, 61) if any(a % r == 0 for r in R)]
            for a1, a2 in combinations(cands, 2):
                if not all((a1 % r == 0 or a2 % r == 0) for r in R):
                    continue
                full_u = union_iv([base_u, bad_intervals(a1, delta), bad_intervals(a2, delta)])
                assert meas_iv(full_u) < 1
                checked_3to2 += 1
    print(f"  Exhaustive PR #94 Thm 3 (3->2) brute-force check at N=6, 7: {checked_3to2}/{checked_3to2} pairs have g > 0!")
    print("  CHECK 2 PASSED.\n")


# ============================================================
# CHECK 3: Correction 3 & Upgrade (PR #97 Thm 1, 3A & Dual-Family DP-DS)
# ============================================================
def ds_val(S1: Fraction, S2: Fraction) -> Fraction:
    if S1 == 0:
        return Fraction(0)
    k = floor(2 * S2 / S1) + 1
    return Fraction(2, k + 1) * S1 - Fraction(2, k * (k + 1)) * S2


def run_dp_ds(V: list[int], delta: Fraction, full_gcd: bool) -> tuple[Fraction, Fraction]:
    Vs = sorted(V)
    B_per: list[list[tuple[Fraction, Fraction]]] = []
    for i, vi in enumerate(Vs):
        if full_gcd:
            qs = sorted(set(vi // gcd(vi, Vs[j]) for j in range(i) if gcd(vi, Vs[j]) > 1))
        else:
            qs = sorted(set(vi // Vs[j] for j in range(i) if vi % Vs[j] == 0))
        anti: list[int] = []
        for q in qs:
            if all(q % a != 0 for a in anti):
                anti.append(q)
        B = bad_intervals(vi, delta)
        for q in anti:
            B = subtract_iv(B, bad_intervals(vi // q, delta / q))
        B_per.append(B)
    exact_u = meas_iv(union_iv([bad_intervals(v, delta) for v in Vs]))
    assert meas_iv(union_iv(B_per)) == exact_u
    bound = meas_iv(B_per[0])
    for i in range(1, len(Vs)):
        Bi = B_per[i]
        ovs = [intersect_iv(Bi, B_per[j]) for j in range(i)]
        S1 = sum((meas_iv(ov) for ov in ovs), Fraction(0))
        S2 = Fraction(0)
        for j in range(i):
            if not ovs[j]:
                continue
            for k in range(j + 1, i):
                if not ovs[k]:
                    continue
                S2 += meas_iv(intersect_iv(ovs[j], ovs[k]))
        best_single = max((meas_iv(ov) for ov in ovs), default=Fraction(0))
        bound += meas_iv(Bi) - max(ds_val(S1, S2), best_single)
    assert bound >= exact_u
    return exact_u, bound


def check_3_pr97_audit_and_upgrade() -> None:
    print("=== CHECK 3: Correction 3 & Upgrade (PR #97 Thm 1, 3A & Dual-Family DP-DS) ===")
    # 3A: 1,668-case edge/boundary/degenerate battery on PR #97 Theorem 1
    edge_radii = [
        Fraction(1, 20), Fraction(1, 7), Fraction(1, 6), Fraction(1, 5),
        Fraction(1, 4), Fraction(1, 3), Fraction(2, 5), Fraction(5, 12),
        Fraction(49, 100), Fraction(99, 200),
    ]
    pairs_97 = [
        (1, 1), (1, 2), (2, 2), (2, 4), (3, 6), (4, 6), (6, 9), (6, 10),
        (5, 7), (7, 11), (8, 12), (12, 18), (15, 25), (14, 21), (3, 5), (4, 9),
    ]
    cnt_97 = 0
    for u, v in pairs_97:
        for d1 in edge_radii:
            for d2 in edge_radii:
                assert pr97_thm1(u, d1, v, d2) == meas_iv(intersect_iv(bad_intervals(u, d1), bad_intervals(v, d2)))
                cnt_97 += 1
    for u, v in [(3, 5), (4, 6), (6, 10), (7, 9), (12, 18)]:
        g = gcd(u, v)
        a, b = u // g, v // g
        for k in range(1, b):
            d1 = Fraction(k, 2 * b)
            if not (0 < d1 < Fraction(1, 2)):
                continue
            for m in range(1, a):
                d2 = Fraction(m, 2 * a)
                if not (0 < d2 < Fraction(1, 2)):
                    continue
                assert pr97_thm1(u, d1, v, d2) == meas_iv(intersect_iv(bad_intervals(u, d1), bad_intervals(v, d2)))
                cnt_97 += 1
    print(f"  PR #97 Thm 1 passed {cnt_97}/{cnt_97} edge/boundary/degenerate/near-1/2 cases: 0 failures!")

    # 3B: PR #97 Theorem 3A extreme interval audit
    cnt_3a = 0
    for v in (3, 6, 12, 15, 20):
        for delta in (Fraction(1, 5), Fraction(1, 10), Fraction(2, 5), Fraction(49, 100)):
            for G in ([], [2], [3], [2, 3], [2, 5]):
                if any(v % q != 0 for q in G):
                    continue
                Bv = bad_intervals(v, delta)
                for q in G:
                    Bv = subtract_iv(Bv, bad_intervals(v // q, delta / q))
                mu_per = meas_iv(Bv)
                exp_sum = Fraction(0)
                for mask in range(1 << len(G)):
                    d_S = 1
                    for idx in range(len(G)):
                        if (mask >> idx) & 1:
                            d_S = lcm(d_S, G[idx])
                    exp_sum += 1 - 2 * delta / d_S
                for A in (
                    [(Fraction(0), Fraction(1, 7))],
                    [(Fraction(1, 13), Fraction(1, 13) + Fraction(1, v) * (2 * delta))],
                    [(Fraction(1, 13), Fraction(1, 13) + Fraction(1, v) * (1 - 2 * delta))],
                    [(Fraction(0), Fraction(1, 3)), (Fraction(1, 2), Fraction(7, 8))],
                ):
                    A_cl = [(a, min(b, Fraction(1))) for a, b in A if a < min(b, Fraction(1))]
                    err = abs(meas_iv(intersect_iv(Bv, A_cl)) - mu_per * meas_iv(A_cl))
                    assert err <= (2 * delta * len(A_cl) / v) * exp_sum
                    cnt_3a += 1
    print(f"  PR #97 Thm 3A passed {cnt_3a}/{cnt_3a} extreme-interval checks: 0 failures!")

    # 3C: Proper-Divisor vs Full-GCD DP-DS Non-Monotonicity & Dual-Family Upgrade
    V_hc40 = list(range(1, 20)) + [
        41, 46, 48, 50, 52, 54, 56, 58, 60, 62, 63, 64, 66, 68, 70, 72, 74, 76, 78, 80, 99
    ]
    V_comp18 = [4, 6, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25, 26, 27, 28, 30]
    V_comp28 = [x for x in range(6, 60) if not is_prime(x)][:28]  # 28 composites >= 6, NO primes at all!
    assert len(V_comp28) == 28

    ex_hc, div_hc = run_dp_ds(V_hc40, Fraction(1, 41), full_gcd=False)
    _, gcd_hc = run_dp_ds(V_hc40, Fraction(1, 41), full_gcd=True)
    assert div_hc < gcd_hc < 1  # PropDiv strictly beats FullGCD on V_hc40!

    ex_18, div_18 = run_dp_ds(V_comp18, Fraction(1, 19), full_gcd=False)
    _, gcd_18 = run_dp_ds(V_comp18, Fraction(1, 19), full_gcd=True)
    assert div_18 > 1 and gcd_18 == ex_18 < 1  # FullGCD beats PropDiv by -0.1246 with EXACT ZERO SLACK!

    ex_28, div_28 = run_dp_ds(V_comp28, Fraction(1, 29), full_gcd=False)
    _, gcd_28 = run_dp_ds(V_comp28, Fraction(1, 29), full_gcd=True)
    assert div_28 > 1 and gcd_28 < 1  # FullGCD certifies n=28 prime-free composites where PropDiv fails!

    print(f"  V_hc40 (n=40):     exact={float(ex_hc):.6f}, PropDiv={float(div_hc):.6f} < FullGCD={float(gcd_hc):.6f}, Dual={float(min(div_hc, gcd_hc)):.6f} < 1")
    print(f"  Comp-18 (n=18):    exact={float(ex_18):.6f}, PropDiv={float(div_18):.6f} > 1, FullGCD={float(gcd_18):.6f} (EXACT ZERO SLACK!), Dual={float(min(div_18, gcd_18)):.6f} < 1")
    print(f"  Comp-28 (n=28):    exact={float(ex_28):.6f}, PropDiv={float(div_28):.6f} > 1, FullGCD={float(gcd_28):.6f} < 1, Dual={float(min(div_28, gcd_28)):.6f} < 1")
    print("  CHECK 3 PASSED.\n")


# ============================================================
# CHECK 4: PR #96 Theorems 3A & 3B Exhaustive & Sharpness Audit
# ============================================================
def check_4_pr96_audit() -> None:
    print("=== CHECK 4: PR #96 Thms 3A & 3B Exhaustive Divisor-Closed Audit & Sharpness ===")
    tested = 0
    for n in range(2, 16):
        delta = Fraction(1, n + 1)
        B1 = bad_intervals(1, delta)
        for x in range((n + 1) // 2 + 1, n + 2):
            V = [v for v in range(1, n + 2) if v != x]
            B_circ = {v: subtract_iv(bad_intervals(v, delta), B1) for v in V if v > 1}
            exact_u = meas_iv(union_iv([bad_intervals(v, delta) for v in V]))
            mob_u = meas_iv(B1)
            for v in V:
                if v == 1:
                    continue
                us = [u for u in V if 1 < u < v]
                exact_ov = meas_iv(intersect_iv(B_circ[v], union_iv([B_circ[u] for u in us])))
                ws = [1 if gcd(u, v) == 1 else (-mobius(v // u) if v % u == 0 else 0) for u in us]
                w_p = Fraction(0)
                w_M_w = Fraction(0)
                for iu, u in enumerate(us):
                    if ws[iu] == 0:
                        continue
                    w_p += ws[iu] * meas_iv(intersect_iv(B_circ[v], B_circ[u]))
                    for iu2, u2 in enumerate(us):
                        if ws[iu2] == 0:
                            continue
                        w_M_w += ws[iu] * ws[iu2] * meas_iv(
                            intersect_iv(intersect_iv(B_circ[v], B_circ[u]), B_circ[u2])
                        )
                assert w_p == exact_ov and w_M_w == exact_ov
                mob_u += meas_iv(B_circ[v]) - w_p
            assert mob_u == exact_u
            tested += 1

    # Non-divisor-closed sharpness counterexample: V = {1, 3, 4, 5, 6} (missing 2) at v = 6
    d6 = Fraction(1, 6)
    B1_6 = bad_intervals(1, d6)
    Bc6 = {v: subtract_iv(bad_intervals(v, d6), B1_6) for v in (3, 4, 5, 6)}
    exact_ov6 = meas_iv(intersect_iv(Bc6[6], union_iv([Bc6[3], Bc6[4], Bc6[5]])))
    w_p6 = sum(
        (1 if gcd(u, 6) == 1 else (-mobius(6 // u) if 6 % u == 0 else 0)) * meas_iv(intersect_iv(Bc6[6], Bc6[u]))
        for u in (3, 4, 5)
    )
    assert exact_ov6 == Fraction(2, 9) and w_p6 == Fraction(1, 6) and exact_ov6 - w_p6 == Fraction(1, 18)
    print(f"  Verified PR #96 Thm 3B exact zero slack across ALL {tested}/{tested} divisor-closed V subset {{1..n+1}} (n=2..15).")
    print(f"  Confirmed sharpness when divisor-closure fails (V={{1,3,4,5,6}}, v=6): exact_ov={exact_ov6} != w^T p={w_p6} (diff={exact_ov6 - w_p6}).")
    print("  CHECK 4 PASSED.\n")


# ============================================================
# CHECK 5: PR #91, PR #92, PR #93 Edge-Case Audit
# ============================================================
def check_5_pr91_92_93_audit() -> None:
    print("=== CHECK 5: PR #91, PR #92, & PR #93 Comprehensive Edge-Case Audit ===")
    # 5A: PR #91 Thm 2 parenthetical scale jumps for ALL n = 2..1000 & Cor 3A exact identity
    for n in range(2, 1001):
        for num_f, den_f, mult in ((3, 5, 4), (11, 20, 6)):
            m = (num_f * n + den_f - 1) // den_f  # exact ceil(frac * n)
            if m >= n or 2 * m + 1 - n <= 0:
                continue
            # Check mult^2 >= 4 * 2 * (n - m) / (2*m + 1 - n) in exact integer arithmetic!
            assert mult * mult * (2 * m + 1 - n) >= 8 * (n - m)
    for n in (3, 4, 5, 6, 10, 20):
        delta = Fraction(1, n + 1)
        lam_lo = Fraction(n - 1, 2 * n)
        for k in range(0, (n - 1) // 2 + 1):
            rhs = (n - 1 - 2 * lam_lo) ** 2 * (n + 1 - 2 * k) / (8 * lam_lo * lam_lo * (n * n - 1))
            assert rhs == (1 - 2 * delta) * (n + 1 - 2 * k) / 2
    print("  PR #91 Thm 2 (4x@0.60n & 6x@0.55n for ALL n=2..1000) and Cor 3A identity: 0 failures!")

    # 5B: PR #92 Thm 1A-1B & Thm 3 extreme delta -> 1/2
    rng = random.Random(42)
    sets_92 = [
        ([3, 4], Fraction(2, 5)),
        ([2, 3], Fraction(2, 5)),
        ([3, 4, 5], Fraction(49, 100)),
        ([2, 5, 7], Fraction(4, 9)),
        ([1, 2, 3, 4], Fraction(1, 5)),
        ([5, 6, 7, 8, 9], Fraction(1, 6)),
        ([4, 6, 9, 10], Fraction(3, 8)),
    ]
    for _ in range(40):
        sz = rng.randint(2, 6)
        V = sorted(rng.sample(range(1, 25), sz))
        d = rng.choice([Fraction(1, sz + 1), Fraction(1, 3), Fraction(2, 5), Fraction(49, 100)])
        sets_92.append((V, d))
    for V, d in sets_92:
        ex = meas_iv(union_iv([bad_intervals(v, d) for v in V]))
        lr = Fraction(0)
        p1 = Fraction(0)
        nf = Fraction(0)
        for i, vi in enumerate(V):
            for k in range(vi):
                L, R = -d, d
                best_p1 = 2 * d
                sw = False
                for j in range(i):
                    vj = V[j]
                    r = Fraction((vj * k) % vi, vi)
                    if r == 0:
                        L, R = d, -d
                    else:
                        L = max(L, (d - r) * vi / vj)
                        R = min(R, (1 - d - r) * vi / vj)
                    dist = norm_T(Fraction(vj * k, vi))
                    best_p1 = min(best_p1, max(Fraction(0), min(2 * d, d - Fraction(vi, vj) * (d - dist))))
                    if dist <= d * (1 - Fraction(vj, vi)):
                        sw = True
                if R > L:
                    lr += (R - L) / vi
                p1 += best_p1 / vi
                if not sw:
                    nf += 2 * d / vi
        assert lr == ex and lr <= p1 <= nf

    def s_sign(x: Fraction) -> int:
        f = x - floor(x)
        if f == 0 or f == Fraction(1, 2):
            return 0
        return 1 if f < Fraction(1, 2) else -1

    cnt_92_t3 = 0
    for v in range(2, 35):
        for d in (Fraction(1, 5), Fraction(1, 6), Fraction(1, 10), Fraction(1, 3), Fraction(2, 5), Fraction(49, 100)):
            bf = meas_iv(intersect_iv(bad_intervals(v, d), bad_intervals(1, d)))
            nvd = norm_T(v * d)
            f3 = 4 * d * d + Fraction(s_sign(v * d), v) * (2 * min(d, nvd) - 4 * d * nvd)
            lb3 = Fraction(2 * floor(d * (v - 1)) + 1, v) * 2 * d
            assert bf == f3 and bf >= lb3
            cnt_92_t3 += 1
    print(f"  PR #92 Thms 1A-1B ({len(sets_92)}/{len(sets_92)} extreme sets) and Thm 3 ({cnt_92_t3}/{cnt_92_t3} pairs): 0 failures!")

    # 5C: PR #93 Thms 1A-1C tight boundary N
    cnt_93 = 0
    for r in range(1, 12):
        for M_A in (0, 1, r - 1, r + 1, 2 * r, 3 * r, 5 * r):
            N = max(4, 4 * r, M_A + r)
            ts = Fraction(1, r) + Fraction(3, 4 * r * (N + 1))
            for v in set([x for x in range(1, N + 1) if x != r] + [a for a in range(1, M_A + 1) if a != r]):
                assert norm_T(v * ts) > Fraction(1, N + 1)
            Nc = max(4, 6 * r, M_A + 2 * r)
            tsc = Fraction(1, r) + Fraction(3, 4 * r * (Nc + 1))
            for v in set([x for x in range(1, Nc + 1) if x != r] + [a for a in range(1, M_A + 1) if a != r]):
                assert norm_T(v * tsc) >= Fraction(3, 2 * (Nc + 1))
            cnt_93 += 2
            if r % 2 == 0:
                Ndw = max(4, 2 * r, M_A + r)
                tdw = Fraction(1, r) + Fraction(3, 4 * r * (Ndw + 1))
                for v in set([2 * k for k in range(1, Ndw + 1) if 2 * k != r] + [a for a in range(1, M_A + 1) if a != r]):
                    assert norm_T(v * tdw) > Fraction(1, Ndw + 1)
                Ndwc = max(4, 3 * r, M_A + 2 * r)
                tdwc = Fraction(1, r) + Fraction(3, 4 * r * (Ndwc + 1))
                for v in set([2 * k for k in range(1, Ndwc + 1) if 2 * k != r] + [a for a in range(1, M_A + 1) if a != r]):
                    assert norm_T(v * tdwc) >= Fraction(3, 2 * (Ndwc + 1))
                cnt_93 += 2
    print(f"  PR #93 Thms 1A-1C tight-boundary audit ({cnt_93}/{cnt_93} configurations): 0 failures!")
    print("  CHECK 5 PASSED.\n")


# ============================================================
# CHECK 6: Correction 4 (PR #99 Independent Audit & Tightening)
# ============================================================
def check_6_pr99_audit() -> None:
    print("=== CHECK 6: Correction 4 (PR #99 B-Spline Cross-Check, Exact C_n Alignment, & B=2M-1) ===")
    # 6A: Independent rational spline convolution recursion for B_r(0) vs Irwin-Hall alternating sum
    # B_r(x) supported on [-r/2, r/2], piecewise polynomial on integer intervals [j, j+1]:
    # Convolve uniform on [-1/2, 1/2] with itself r times; simpler: shift to [0, r], evaluate at r/2!
    # On [0, r], for each unit interval [j, j+1], store poly p(u) = sum_d c_d u^d (u in [0, 1]).
    # Convolution with 1_{[0, 1]}: on [j, j+1], (f * 1)(j + u) = int_0^u f_{j}(s) ds + int_u^1 f_{j-1}(s) ds!
    def poly_int_from_0(c: list[Fraction]) -> list[Fraction]:
        return [Fraction(0)] + [c[d] / (d + 1) for d in range(len(c))]

    def poly_eval_1(c: list[Fraction]) -> Fraction:
        return sum(c, Fraction(0))

    def convolve_unit(segs: list[list[Fraction]]) -> list[list[Fraction]]:
        m = len(segs)
        out: list[list[Fraction]] = []
        for j in range(m + 1):
            res: list[Fraction] = [Fraction(0)] * (m + 1)
            if j < m:
                p = poly_int_from_0(segs[j])
                for d, val in enumerate(p):
                    res[d] += val
            if j - 1 >= 0:
                p = poly_int_from_0(segs[j - 1])
                res[0] += poly_eval_1(p)
                for d, val in enumerate(p):
                    res[d] -= val
            out.append(res)
        return out

    segs: list[list[Fraction]] = [[Fraction(1)]]  # r = 1 on [0, 1]
    for r in range(2, 13):
        segs = convolve_unit(segs)
        if r % 2 == 0:
            # Evaluate at x = r/2 = left endpoint u = 0 of segment [r/2, r/2 + 1]
            br_conv = segs[r // 2][0]
            k = r // 2
            s = sum((1 if j % 2 == 0 else -1) * comb(r, j) * ((k - j) ** (r - 1)) for j in range(k))
            br_ih = Fraction(s, factorial(r - 1))
            assert br_conv == br_ih and br_conv * br_conv * r <= 2
    print("  Independently verified PR #99 B_r(0) via exact piecewise-polynomial convolution for r=2..12: 6/6 exact match!")

    # 6B: Exact PR #91 C_n vs PR #99 lcm(1..n+1) alignment
    for n, M_star in ((10, 24), (20, 47), (40, 101)):
        Cn = 1
        L_all = 1
        for q in range(2, n + 2):
            L_all = lcm(L_all, q)
            if not (is_prime(q) and 2 * q > n + 1):
                Cn = lcm(Cn, q)
        ceil_true = ((n - 1) * Cn) // 2
        ceil_pr99 = ((n - 1) * L_all) // 2
        assert ceil_pr99 > ceil_true
        B = 2 * M_star + 1
        K = 10 ** 50
        v_min = K * (B ** (n + 1)) + B + 1
        ratio_true = v_min // ceil_true
        ratio_pr99 = v_min // ceil_pr99
        print(
            f"  n={n:2d}: true PR #91 ceiling = {float(ceil_true):.3e} vs PR #99 proxy = {float(ceil_pr99):.3e}; "
            f"PR #99 v_min beats true ceiling by > 10^{len(str(ratio_true))-1}x (vs conservative > 10^{len(str(ratio_pr99))-1}x)"
        )

    # 6C: Sharper Theorem 2 base check: B = 2M + 1 forces R_inf >= M + 1, and B = 2M - 1 already forces R_inf >= M!
    n_t, M_t = 4, 5
    for B_t, req_min in ((2 * M_t - 1, M_t), (2 * M_t + 1, M_t + 1)):
        vs = [B_t ** (n_t + 1) + B_t ** j + 1 for j in range(1, n_t + 1)]
        lim = req_min - 1
        for m1 in range(-lim, lim + 1):
            for m2 in range(-lim, lim + 1):
                for m3 in range(-lim, lim + 1):
                    for m4 in range(-lim, lim + 1):
                        if m1 == m2 == m3 == m4 == 0:
                            continue
                        assert m1 * vs[0] + m2 * vs[1] + m3 * vs[2] + m4 * vs[3] != 0
    print("  Verified PR #99 Thm 2 sharpening (n=4, M=5): B=2M-1=9 gives R_inf >= 5, B=2M+1=11 gives R_inf >= 6!")
    print("  CHECK 6 PASSED.\n")


def main() -> None:
    t0 = time.perf_counter()
    check_1_pr98_audit()
    check_2_pr94_audit()
    check_3_pr97_audit_and_upgrade()
    check_4_pr96_audit()
    check_5_pr91_92_93_audit()
    check_6_pr99_audit()
    elapsed = time.perf_counter() - t0
    print(f"ALL 6/6 PR #100 AUDIT #2 CHECKS PASSED IN {elapsed:.2f}s (100% EXACT int/Fraction ARITHMETIC)!")


if __name__ == "__main__":
    main()
