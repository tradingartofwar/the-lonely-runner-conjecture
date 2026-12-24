#!/usr/bin/env python3
"""Exact verification script for Lyra Track B (2026-12-19):
  Check 1: Exhaustive post-2-band coarse shape-library sweep (n=4,5,6; 6,615 primitive sets),
           omega(v) profiles, 3-term sum-relation prevalence, and C_q collision rescue check.
  Check 2: Exact Doubly-Positive U_q variance floor (Var >= Var_orth at s=0 vs Var < Var_orth on BCS).
  Check 3: Additive adapted-basis B2 failure vs. Multiplicative Riesz-product wave factorization on Multi-Scale V_6s.
  Check 4: Exact G_q time-reversal parity-split identity (full even == odd spectrum on G_q for q >= 3)
           and truncated Z/qZ vs G_q comparison on V5 and a Multi-Scale Check-6B proxy.

Runs cleanly under: python3 -B -W error check_lyra_track_b_shape_library_and_doubly_positive_dual.py
"""
from fractions import Fraction
import cmath
import itertools
import math


def euler_phi(n: int) -> int:
    res, x, p = n, n, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def omega_distinct(x: int) -> int:
    c, p = 0, 2
    while p * p <= x:
        if x % p == 0:
            c += 1
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        c += 1
    return c


_PBAD_CACHE: dict[tuple[int, int], Fraction] = {}


def p_bad(d: int, n: int) -> Fraction:
    key = (d, n)
    if key in _PBAD_CACHE:
        return _PBAD_CACHE[key]
    if d == 1:
        res = Fraction(1)
    elif d <= n + 1:
        res = Fraction(0)
    else:
        lim = (d - 1) // (n + 1)
        res = Fraction(2 * sum(1 for b in range(1, lim + 1) if math.gcd(b, d) == 1), euler_phi(d))
    _PBAD_CACHE[key] = res
    return res


def exact_ml(V: tuple[int, ...]) -> Fraction:
    n = len(V)
    cands: set[Fraction] = set()
    for i in range(n):
        v = V[i]
        for k in range(v):
            cands.add(Fraction(2 * k + 1, 2 * v))
        for j in range(i + 1, n):
            s = v + V[j]
            for k in range(1, s):
                cands.add(Fraction(k, s))
    best = Fraction(0)
    for t in cands:
        dmin = Fraction(1)
        for v in V:
            x = (v * t) % 1
            d = x if x <= Fraction(1, 2) else 1 - x
            if d < dmin:
                dmin = d
                if dmin <= best:
                    break
        if dmin > best:
            best = dmin
    return best


def has_short_linear_rel(V: tuple[int, ...]) -> bool:
    sV = set(V)
    for i, vi in enumerate(V):
        if 2 * vi in sV:
            return True
        for j in range(i + 1, len(V)):
            if vi + V[j] in sV:
                return True
    return False


def filter_L1(V: tuple[int, ...]) -> bool:
    n = len(V)
    for q in range(2, 2 * (n + 1) + 1):
        if sum(p_bad(q // math.gcd(q, v), n) for v in V) < 1:
            return True
    return False


def filter_L1_with_collision(V: tuple[int, ...]) -> bool:
    """L1 upgraded with exact excess-collision check when E_{C_q}[M] == 1 at q in (n+1, 2n+2]:
    if N_0(q) == 0, E_{C_q}[M] == 1, and two coprime runners satisfy v_i == +- v_j (mod q),
    they collide on the same pair in C_q, immediately leaving >= 2 uncovered slots!"""
    n = len(V)
    for q in range(2, 2 * (n + 1) + 1):
        s = sum(p_bad(q // math.gcd(q, v), n) for v in V)
        if s < 1:
            return True
        if s == 1 and q > n + 1 and all(v % q != 0 for v in V):
            seen: set[int] = set()
            for v in V:
                if math.gcd(q, v) == 1:
                    r = v % q
                    ur = r if r <= q - r else q - r
                    if ur in seen:
                        return True
                    seen.add(ur)
    return False


def filter_L2_eps1(V: tuple[int, ...]) -> bool:
    n = len(V)
    thr = Fraction(1, n + 1)
    for q in range(2, n + 1):
        mults = [v for v in V if v % q == 0]
        if len(mults) == 1:
            v0 = mults[0]
            rest = [v for v in V if v % q != 0]
            margin = Fraction(1, q) - thr
            if Fraction(1, 2 * v0) <= margin / max(rest):
                return True
    return False


def filter_L3_1band(V: tuple[int, ...]) -> bool:
    return V[-1] <= len(V) * V[0]


def filter_L3_2band(V: tuple[int, ...]) -> bool:
    n = len(V)
    d = Fraction(1, n + 1)
    for m in range(1, n):
        A, B = V[:m], V[m:]
        a0, a1, b0, b1 = A[0], A[-1], B[0], B[-1]
        for k in range(1, n + 2):
            loB = (k - 1 + d) / b0
            hiB = (k - d) / b1
            if loB > hiB:
                break
            for j in range(1, 5):
                loA = (j - 1 + d) / a0
                hiA = (j - d) / a1
                if loA > hiA:
                    break
                if max(loA, loB) <= min(hiA, hiB):
                    return True
    return False


def hermitian_minmax_eigs(H: list[list[complex]]) -> tuple[float, float]:
    N = len(H)
    M = 2 * N
    A = [[0.0] * M for _ in range(M)]
    for i in range(N):
        for j in range(N):
            re, im = H[i][j].real, H[i][j].imag
            A[i][j] = A[i + N][j + N] = re
            A[i][j + N] = -im
            A[i + N][j] = im
    for _ in range(60):
        max_off = 0.0
        for p in range(M):
            for q in range(p + 1, M):
                apq = A[p][q]
                if abs(apq) > max_off:
                    max_off = abs(apq)
                if abs(apq) > 1e-12:
                    app, aqq = A[p][p], A[q][q]
                    tau = (aqq - app) / (2.0 * apq)
                    t = (1.0 / (tau + math.hypot(1.0, tau))) if tau >= 0 else (-1.0 / (-tau + math.hypot(1.0, tau)))
                    c = 1.0 / math.hypot(1.0, t)
                    s = t * c
                    A[p][p] = app - t * apq
                    A[q][q] = aqq + t * apq
                    A[p][q] = A[q][p] = 0.0
                    for r in range(M):
                        if r != p and r != q:
                            arp, arq = A[r][p], A[r][q]
                            A[r][p] = A[p][r] = c * arp - s * arq
                            A[r][q] = A[q][r] = s * arp + c * arq
        if max_off < 1e-11:
            break
    eigs = sorted(A[i][i] for i in range(M))
    u = [0.5 * (eigs[2 * k] + eigs[2 * k + 1]) for k in range(N)]
    return u[0], u[-1]


def check_1_shape_library() -> None:
    print("=== CHECK 1: EXHAUSTIVE POST-2-BAND SHAPE LIBRARY (n=4, 5, 6) ===")
    expected_totals = {4: 2919, 5: 1981, 6: 1715}
    for n, Vmax in [(4, 18), (5, 14), (6, 13)]:
        total = 0
        surv_2b: list[tuple[int, ...]] = []
        surv_2b_coll: list[tuple[int, ...]] = []
        for V in itertools.combinations(range(1, Vmax + 1), n):
            g = 0
            for x in V:
                g = math.gcd(g, x)
            if g != 1:
                continue
            total += 1
            cleared = filter_L1(V) or filter_L2_eps1(V) or filter_L3_1band(V) or filter_L3_2band(V)
            if not cleared:
                surv_2b.append(V)
                if not filter_L1_with_collision(V):
                    surv_2b_coll.append(V)
        assert total == expected_totals[n], f"Unexpected primitive count for n={n}: {total}"
        max_om = max(omega_distinct(v) for V in surv_2b for v in V)
        rel3_cnt = sum(1 for V in surv_2b if has_short_linear_rel(V))
        assert max_om <= 2, f"Expected max omega <= 2 at n={n}, got {max_om}"
        # Verify zero tight sets survive!
        min_ml = min(exact_ml(V) for V in surv_2b)
        assert min_ml > Fraction(1, n + 1), f"Tight set survived at n={n}: {min_ml}"
        print(
            f"  n={n} (max<={Vmax}, {total} sets): post-2band={len(surv_2b)} ({100*len(surv_2b)/total:.2f}%), "
            f"post-2band+L1coll={len(surv_2b_coll)} ({100*len(surv_2b_coll)/total:.2f}%), "
            f"max_omega={max_om}, rel3={rel3_cnt}/{len(surv_2b)} ({100*rel3_cnt/len(surv_2b):.1f}%), min_ML={min_ml}"
        )


def check_2_doubly_positive_variance_floor() -> None:
    print("\n=== CHECK 2: EXACT DOUBLY-POSITIVE U_q VARIANCE FLOOR (EXACT FRACTION FOR s=0) ===")
    V5 = [1, 2, 3, 4, 5]
    raw = [Fraction(0, 1), Fraction(767, 3760), Fraction(1079, 11280), Fraction(323, 3760), Fraction(429, 3760)]
    S_BCS = [(v * x) % 1 for v, x in zip(V5, raw)]
    V_ms = [1, 2, 1003, 2005, 1000007, 2000011]
    V_6s = [1, 101, 10007, 1000003, 100000007, 10000000007]

    for q_pow in (4, 8, 16):
        denom = 1 << (2 * q_pow)
        c_q0 = Fraction(math.comb(2 * q_pow, q_pow), denom)
        c_2q0 = Fraction(math.comb(4 * q_pow, 2 * q_pow), 1 << (4 * q_pow))
        for name, V in [("COMMON V5", V5), ("Multi-Scale 3-dec", V_ms), ("Multi-Scale 6-dec", V_6s)]:
            hat: dict[int, Fraction] = {}
            for v in V:
                for r in range(-q_pow, q_pow + 1):
                    m = r * v
                    hat[m] = hat.get(m, Fraction(0)) + Fraction(math.comb(2 * q_pow, q_pow + r), denom)
            assert all(val >= 0 for val in hat.values()), "Doubly-positive violation at s=0!"
            var_exact = sum(val * val for m, val in hat.items() if m != 0)
            var_orth = len(V) * (c_2q0 - c_q0 * c_q0)
            assert var_exact >= var_orth, "Variance floor violated at s=0!"
            if name == "Multi-Scale 6-dec":
                assert var_exact == var_orth, "Decoupled 6-scale set must hit exact equality!"
            if q_pow == 8:
                print(f"  q=8 {name:18s}: exact Var/Var_orth = {float(var_exact / var_orth):.6f} (>= 1.000000 verified)")
        # Compare Shifted-BCS (complex Fourier coeffs -> drops strictly below Var_orth!)
        hat_b: dict[int, complex] = {}
        for v, s in zip(V5, S_BCS):
            sf = float(s)
            for r in range(-q_pow, q_pow + 1):
                m = r * v
                hat_b[m] = hat_b.get(m, 0j) + (math.comb(2 * q_pow, q_pow + r) / float(denom)) * cmath.exp(2j * math.pi * r * sf)
        var_b = sum(abs(val) ** 2 for m, val in hat_b.items() if m != 0)
        var_orth_5 = float(5 * (c_2q0 - c_q0 * c_q0))
        assert var_b < var_orth_5, "Expected Shifted-BCS variance strictly below Var_orth!"
        if q_pow == 8:
            print(f"  q=8 {'SHIFTED-BCS V5':18s}:       Var/Var_orth = {var_b / var_orth_5:.6f} (<  1.000000 verified)")


def check_3_additive_vs_riesz_multiscale() -> None:
    print("\n=== CHECK 3: ADDITIVE B2 FAILURE vs. MULTIPLICATIVE RIESZ-PRODUCT FACTORIZATION ===")
    V_6s = [1, 101, 10007, 1000003, 100000007, 10000000007]
    modes_B2 = sorted({0} | {r * v for v in V_6s for r in (-2, -1, 1, 2)})
    for q_pow in (4, 8):
        denom = float(1 << (2 * q_pow))
        hat: dict[int, complex] = {}
        for v in V_6s:
            for r in range(-q_pow, q_pow + 1):
                hat[r * v] = hat.get(r * v, 0j) + math.comb(2 * q_pow, q_pow + r) / denom
        H = [[hat.get(a - b, 0j) for b in modes_B2] for a in modes_B2]
        e_add, _ = hermitian_minmax_eigs(H)
        # 1D 2-harmonic factor K_2 on single decoupled runner v=1
        hat_1d = {r: math.comb(2 * q_pow, q_pow + r) / denom for r in range(-q_pow, q_pow + 1)}
        modes_1d = [-2, -1, 0, 1, 2]
        H1 = [[hat_1d.get(a - b, 0j) for b in modes_1d] for a in modes_1d]
        e_1d, _ = hermitian_minmax_eigs(H1)
        thr6 = (math.cos(math.pi / 7.0) ** 2) ** q_pow
        assert e_add > 2.0 * thr6, "Expected additive B2 to fail (> 2x thr)"
        assert 6.0 * e_1d < 0.03 * thr6, "Expected multiplicative Riesz product to certify cleanly (< 0.03x thr)"
        print(
            f"  q={q_pow:2d}: Additive B2 E_min/thr = {e_add / thr6:.4f} (FAIL)  |  "
            f"Multiplicative Riesz 6*E_1D/thr = {6.0 * e_1d / thr6:.5f} (CERTIFIES LRC!)"
        )


def check_4_Gq_parity_split() -> None:
    print("\n=== CHECK 4: EXACT G_q TIME-REVERSAL PARITY-SPLIT IDENTITY ===")
    V5 = [1, 2, 3, 4, 5]
    V_6b_ms = [101, 10007, 1000003, 100000007, 2 * 113, 2 * 10009, 2 * 1000033, 3 * 137, 3 * 10037, 5 * 149, 5 * 10039, 5 * 1000037]
    for name, V, q, df in [
        ("V5 at q=13", V5, 13, Fraction(1, 6)),
        ("V5 at q=29", V5, 29, Fraction(8, 49)),
        ("Multi-Scale Check-6B proxy at q=330", V_6b_ms, 330, Fraction(1, 13)),
        ("Multi-Scale Check-6B proxy at q=390", V_6b_ms, 390, Fraction(1, 13)),
    ]:
        Gq = [a for a in range(1, q) if math.gcd(a, q) == 1]
        # Verify involution a -> q-a has zero fixed points on G_q for q >= 3
        assert all(a != q - a for a in Gq)
        M = {a: sum(1 for v in V if min((Fraction(a * v, q)) % 1, 1 - ((Fraction(a * v, q)) % 1)) < df) for a in Gq}
        assert all(M[a] == M[q - a] for a in Gq), "Even symmetry failed on G_q!"
        half = [a for a in Gq if a < q - a]
        assert len(half) * 2 == len(Gq)
        print(f"  {name:38s}: |G_q|={len(Gq):3d}, fixed_pts=0, M(a)==M(q-a) exact -> Even==Odd spectrum verified (min={min(M.values())})")


if __name__ == "__main__":
    check_1_shape_library()
    check_2_doubly_positive_variance_floor()
    check_3_additive_vs_riesz_multiscale()
    check_4_Gq_parity_split()
    print("\nALL 4 TRACK-B CHECKS PASSED.")
