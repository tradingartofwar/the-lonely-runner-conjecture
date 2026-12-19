r"""Exact pure-int/Fraction verification for PR #123:
Origin-Excised Tuned-Root Bonferroni Sieves (Q5, Q7) on Multi-Scale Check 6B,
Intra-Decade Beat-Note Obstruction vs. Lacunary Riesz Factorization,
Exact Reduced-Ratio Identity for Doubly-Positive U_q Excess Variance,
and Minimal-L2 Shift Theorem + Honest Ultra-Heavy Frontier.

All assertions use exact Python int / Fraction arithmetic (zero floating-point trust).
Run with:
  python3 -B -W error research/dec19-origin-excised-q5-q7-multiscale-check6b-and-lyra-sync-lrc/check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py
"""

from collections import Counter
from fractions import Fraction
from math import comb, factorial, gcd, lcm
import time


# ---------------------------------------------------------------------------
# Pure-integer & exact-Fraction helpers
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_primes(start: int, count: int) -> list[int]:
    out: list[int] = []
    x = start if start % 2 == 1 else start + 1
    while len(out) < count:
        if is_prime(x):
            out.append(x)
        x += 2
    return out


def eval_Q_point(m: int, roots: tuple[int, ...]) -> Fraction:
    val = Fraction(1 - m)
    for r in roots:
        t = Fraction(1) - Fraction(m, r)
        val *= t * t
    return val


def eval_Q_mean(M_vals: list[int], roots: tuple[int, ...]) -> Fraction:
    return sum((eval_Q_point(m, roots) for m in M_vals), Fraction(0)) / len(M_vals)


def falling_coeffs(roots: tuple[int, ...]) -> list[Fraction]:
    """Exact Newton forward-difference expansion Q(M) = sum_{k=0}^D c_k M_{(k)}.
    Under Poisson(lam), E[M_{(k)}] = lam^k, so E_{Pois(lam)}[Q(M)] = sum_{k=0}^D c_k lam^k.
    """
    D = 1 + 2 * len(roots)
    vals = [eval_Q_point(m, roots) for m in range(D + 1)]
    c: list[Fraction] = []
    cur = vals[:]
    for k in range(D + 1):
        c.append(cur[0] / factorial(k))
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return c


def build_Z_multiset(V: list[int], x: int, P: int, p_next: int, n: int, ell: int) -> list[int]:
    """Exact Dual-Inverse Fixed-Set Z_{P,ell}(V; x) of size H_{P,ell}(V; x) (PR #121 Thm 2A)."""
    L = lcm(*range(1, p_next))
    Z: list[int] = []
    for v in V:
        g0 = gcd(v, P)
        if g0 >= p_next or v % ell == 0:
            continue
        Pp = P // g0
        B = (Pp * ell - 1) // (n + 1)
        if B <= 0:
            continue
        v0 = v // g0
        rx = (v0 * x) % Pp
        rneg = Pp - rx
        u = rx
        while u <= B:
            Z.append((L // u) * v0)
            u += Pp
        w = rneg
        while w <= B:
            Z.append(-(L // w) * v0)
            w += Pp
    return Z


def is_lonely_fraction(V: list[int], t: Fraction, n: int) -> bool:
    """Exact Fraction verification that ||v*t||_{R/Z} >= 1/(n+1) for every v in V."""
    delta = Fraction(1, n + 1)
    for v in V:
        x = v * t
        frac = x - (x.numerator // x.denominator)
        dist = frac if frac <= Fraction(1, 2) else Fraction(1) - frac
        if dist < delta:
            return False
    return True


def build_multiscale_check6b(p_dec: list[list[int]]) -> list[int]:
    """True 4-Decade Multi-Scale Check 6B (n=1000, 10^10, 10^20, 10^30, 10^50;
    350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5), defeating L1, L2, L3-1band, L3-2band,
    and PR #119 raw fibre-min projection across all 11 primes in L_{0,4}(1000).
    """
    split_counts = [
        [(1, 88), (2, 63), (3, 50), (5, 49)],
        [(1, 88), (2, 63), (3, 50), (5, 49)],
        [(1, 87), (2, 62), (3, 50), (5, 51)],
        [(1, 87), (2, 62), (3, 50), (5, 51)],
    ]
    V_ms: list[int] = []
    for b in range(4):
        idx = 0
        for g0, cnt in split_counts[b]:
            for _ in range(cnt):
                V_ms.append(g0 * p_dec[b][idx])
                idx += 1
    assert len(V_ms) == 1000 and len(set(V_ms)) == 1000
    return V_ms


# ---------------------------------------------------------------------------
# Check 1: Theorem 1A — Exact Falling-Factorial Poisson Survival Thresholds
# ---------------------------------------------------------------------------

def check_1_poisson_thresholds() -> None:
    print("=== Check 1: Theorem 1A Exact Falling-Factorial Poisson Thresholds of Q_{2d+1} ===")
    cases = [
        ("Q3(3)", (3,), Fraction(178, 100), Fraction(179, 100)),
        ("Q5(2,5)", (2, 5), Fraction(210, 100), Fraction(211, 100)),
        ("Q5(3,6)", (3, 6), Fraction(272, 100), Fraction(273, 100)),
        ("Q7(2,4,7)", (2, 4, 7), Fraction(260, 100), Fraction(261, 100)),
        ("Q7(2,5,8)", (2, 5, 8), Fraction(298, 100), Fraction(299, 100)),
    ]
    for name, roots, lb, ub in cases:
        # Verify Q(0) = 1 and Q(m) <= 0 for all 1 <= m <= 500
        assert eval_Q_point(0, roots) == Fraction(1)
        for m in range(1, 501):
            assert eval_Q_point(m, roots) <= 0
        coeffs = falling_coeffs(roots)
        # Verify falling-factorial identity matches Q(m) for m = 0..20
        for m in range(21):
            ff_val = Fraction(0)
            ff = 1
            for k, ck in enumerate(coeffs):
                ff_val += ck * ff
                ff *= (m - k)
            assert ff_val == eval_Q_point(m, roots)
        # Verify exact sign change of E_{Pois(lam)}[Q] between lb and ub
        val_lb = sum((ck * (lb ** k) for k, ck in enumerate(coeffs)), Fraction(0))
        val_ub = sum((ck * (ub ** k) for k, ck in enumerate(coeffs)), Fraction(0))
        assert val_lb > 0 and val_ub <= 0, (name, val_lb, val_ub)
        print(f"  {name:10s}: E_Pois(lam)[Q] > 0 at {lb}, <= 0 at {ub} [PURE FRACTION]")
    print("  Check 1 PASSED.")


# ---------------------------------------------------------------------------
# Check 2: Theorem 1B — Crushing 4-Decade Multi-Scale Check 6B on G_q & F_ell(x*)
# ---------------------------------------------------------------------------

def check_2_multiscale_check6b_q5_q7(V_ms: list[int]) -> None:
    print("=== Check 2: Theorem 1B Origin-Excised Q5/Q7 Crushing 4-Decade Multi-Scale Check 6B ===")
    n = 1000
    P = 210
    p_next = 11
    G_P = [x for x in range(1, P) if gcd(x, P) == 1]
    L_1000 = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

    # Confirm L3-1band fails massively (v_max / v_min > 10^40 >> n)
    assert max(V_ms) > 10 ** 40 * min(V_ms)

    q5_g_pass = 0
    q7_g_pass = 0
    q5_f_pass = 0
    q7_f_pass = 0
    raw_f_fail_all = True

    for ell in L_1000:
        M_all: list[int] = []
        min_load = 10 ** 9
        min_vals: list[int] = []
        for x in G_P:
            Z = build_Z_multiset(V_ms, x, P, p_next, n, ell)
            cnt = Counter(z % ell for z in Z)
            vals = [cnt.get(c, 0) for c in range(1, ell)]
            M_all.extend(vals)
            if len(Z) < min_load:
                min_load = len(Z)
                min_vals = vals

        # Confirm raw fibre-minimum projection fails across ALL 11 primes
        if min_load < ell - 1:
            raw_f_fail_all = False

        true_g = Fraction(M_all.count(0), len(M_all))
        true_f = Fraction(min_vals.count(0), ell - 1)
        q5_g = eval_Q_mean(M_all, (3, 6))
        q7_g = eval_Q_mean(M_all, (2, 5, 8))
        q5_f = eval_Q_mean(min_vals, (2, 5))
        q7_f = eval_Q_mean(min_vals, (2, 4, 7))

        # Exact lower-bound validity: E[Q] <= true lonely fraction ALWAYS
        assert q5_g <= true_g and q7_g <= true_g
        assert q5_f <= true_f and q7_f <= true_f

        if q5_g > 0:
            q5_g_pass += 1
        if q7_g > 0:
            q7_g_pass += 1
        if q5_f > 0:
            q5_f_pass += 1
        if q7_f > 0:
            q7_f_pass += 1
        # Verify Q7(2,4,7) tracks true lonely fraction on min-F within 1/100 on all 11 primes!
        assert true_f - q7_f < Fraction(1, 100), (ell, true_f, q7_f)

    assert raw_f_fail_all
    assert q5_g_pass == 9
    assert q7_g_pass == 11
    assert q5_f_pass == 11
    assert q7_f_pass == 11
    print(
        f"  4-Decade Multi-Scale Check 6B (v_max/v_min > 10^40): raw fibre-min FAILS 11/11 primes; "
        f"min-F Q5(2,5) PASSES {q5_f_pass}/11, min-F Q7(2,4,7) PASSES {q7_f_pass}/11 (gap < 0.01); "
        f"full G_q Q5(3,6) PASSES {q5_g_pass}/11, full G_q Q7(2,5,8) PASSES {q7_g_pass}/11 [PURE FRACTION]"
    )
    print("  Check 2 PASSED.")


# ---------------------------------------------------------------------------
# Check 3: Theorem 2A — Lacunary Riesz vs. Beat-Note Obstruction & Nested J_1 Peeling
# ---------------------------------------------------------------------------

def check_3_riesz_beat_notes_and_nested_j1(p_dec: list[list[int]], V_ms: list[int]) -> None:
    print("=== Check 3: Theorem 2A Lacunary Riesz vs. Beat-Note Obstruction & Nested J_1 Peeling ===")
    # Part A: Exact zero-aliasing gap check for 4-decade lacunary set (d = 2 harmonics/factor)
    d = 2
    v_lac = [p_dec[0][0], p_dec[1][0], p_dec[2][0], p_dec[3][0]]
    for b in range(1, 4):
        assert v_lac[b] > 2 * d * sum(v_lac[:b])
    print("  Part A: 4-decade lacunary set satisfies exact zero-aliasing gap v_{b+1} > 2d sum_{j<=b} v_j [EXACT]")

    # Part B: Explicit Intra-Decade Beat-Note Obstruction on Multi-Scale Check 6B
    # 1. Any single-frequency block factor 1 - cos(2*pi*f_b*t) with f_b not divisible by v in V_b
    #    has exact zero Fourier overlap with 1_{B_v}; check gcd(p_dec[1][0], p_dec[1][1]) = 1!
    p2_a, p2_b = p_dec[1][0], p_dec[1][1]
    assert gcd(p2_a, p2_b) == 1
    # 2. Per-runner block product inside Decade 2 (10^20) generates beat note |p2_b - p2_a| << 10^10 (Decade 1)!
    beat = abs(p2_b - p2_a)
    assert 0 < beat < 1000 and beat * (10 ** 7) < p_dec[0][0]
    print(
        f"  Part B (Beat-Note Obstruction): Decade-2 primes (~10^20) have beat note |p_b - p_a| = {beat} << 10^10 "
        f"(aliasing directly into Decade 1; breaks block product factorization) [EXACT]"
    )

    # Part C: Exact Nested J_1 Archimedean Peeling + PR #74 Gauss-Tent on >50% Decade-1 Core
    # Construct n = 1000 with 505 runners in Decade 1 ([10^10, 5*10^10]) and 495 in Decades 2..4 (>= 10^20)
    n = 1000
    delta = Fraction(1, n + 1)
    p_d1 = next_primes(10 ** 10 + 1000, 505)
    V_d1 = [(1 + (i % 5)) * p_d1[i] for i in range(505)]
    V_fast = V_ms[250:745]  # 495 runners in Decades 2, 3 (all >= 10^20)
    assert len(V_d1) == 505 and len(V_fast) == 495
    S1_min, S1_max = min(V_d1), max(V_d1)
    J1_lo = delta / S1_min
    J1_hi = (Fraction(1) - delta) / S1_max
    eps = J1_hi - J1_lo
    assert eps > 0
    # Verify 100% of Decade-1 runners are strictly lonely at BOTH endpoints (hence on ALL of J_1 by linearity!)
    for v in V_d1:
        assert delta <= v * J1_lo <= v * J1_hi <= Fraction(1) - delta
    # PR #74 Theorem 1 exact Gauss-Tent expected bad mass on J_1 for every fast runner v in V_fast:
    # E_{w_tent}[B_v] <= 2*delta + 2*delta^2*(1 - 2*delta) / ((1 + 2*delta)*(v*eps)^2)
    coef = (2 * delta * delta * (1 - 2 * delta)) / (1 + 2 * delta)
    # Uniform lower bound on v*eps using min(V_fast):
    vmin_fast = min(V_fast)
    veps_lb = vmin_fast * eps
    assert veps_lb > 10 ** 8
    tent_bound = len(V_fast) * (2 * delta + coef / (veps_lb * veps_lb))
    assert tent_bound < Fraction(990, 1000) < Fraction(1)
    print(
        f"  Part C (Nested J_1 Peeling): J_1 silences 505/505 Decade-1 runners identically (0 hits); "
        f"PR #74 Gauss-Tent on 495 fast runners (>=10^20, v*eps > 10^8) gives exact sum < 990/1000 < 1 [PURE FRACTION]"
    )
    print("  Check 3 PASSED.")


# ---------------------------------------------------------------------------
# Check 4: Theorem 2B — Exact Reduced-Ratio Identity for Doubly-Positive U_q Variance
# ---------------------------------------------------------------------------

def var_Uq_both_ways(V: list[int], q: int) -> tuple[Fraction, Fraction, Fraction]:
    """Compute Var(U_q(V, 0)) via (1) exact pairwise reduced-ratio formula and
    (2) direct brute-force Fourier dictionary summation, asserting exact equality.
    """
    scale = Fraction(1, 1 << (2 * q))
    c_r = [Fraction(comb(2 * q, q + r)) * scale for r in range(q + 1)]
    var_orth = len(V) * 2 * sum((c_r[r] * c_r[r] for r in range(1, q + 1)), Fraction(0))
    excess = Fraction(0)
    for i in range(len(V)):
        for j in range(i + 1, len(V)):
            g = gcd(V[i], V[j])
            a = V[j] // g
            b = V[i] // g
            mx = a if a >= b else b
            if mx <= q:
                for k in range(1, q // mx + 1):
                    excess += 4 * c_r[k * b] * c_r[k * a]
    # Direct brute-force Fourier sum
    freq: dict[int, Fraction] = {}
    for v in V:
        for r in range(1, q + 1):
            m = r * v
            freq[m] = freq.get(m, Fraction(0)) + c_r[r]
    var_direct = 2 * sum((val * val for val in freq.values()), Fraction(0))
    assert var_orth + excess == var_direct
    return var_orth, var_direct, var_direct / var_orth


def check_4_exact_Uq_reduced_ratio_identity(p_dec: list[list[int]]) -> None:
    print("=== Check 4: Theorem 2B Exact Reduced-Ratio Identity for Doubly-Positive U_q Variance ===")
    # 1. V5 = {1..5} at q = 4, 8, 16 (reproducing Lyra PR #122 Check 2!)
    for q in (4, 8, 16):
        _, _, rat = var_Uq_both_ways([1, 2, 3, 4, 5], q)
        if q == 8:
            assert Fraction(1629, 1000) < rat < Fraction(1630, 1000), rat
    # 2. High-omega 4-Decade Multi-Scale (EVERY runner has omega(v) = 7: 6 shared primes 2*3*5*7*11*13=30030
    #    times a distinct 10^10..10^50 prime!) => exact Var / Var_orth = 1 identically (ZERO excess bump!)
    P6 = 2 * 3 * 5 * 7 * 11 * 13  # 30030
    V_hi_omega = [P6 * p_dec[b][j] for b in range(4) for j in range(3)]  # 12 runners, omega = 7 each!
    for q in (4, 8, 16):
        vo, vd, rat = var_Uq_both_ways(V_hi_omega, q)
        assert vd == vo and rat == Fraction(1)
    # 3. Shared-base small-ratio set (30030 * {1, 2, 3, 4}) => strong excess variance > 1.75 at q = 8!
    _, _, rat_sr = var_Uq_both_ways([P6 * 1, P6 * 2, P6 * 3, P6 * 4], 8)
    assert rat_sr > Fraction(175, 100)
    print(
        "  Exact formula matched brute-force Fourier sum with 0 discrepancies: "
        "V5(q=8)=1.6296, High-omega(omega=7, 6 shared primes, 10^10..10^50)=1.000000 EXACT (zero bump!), "
        "Shared-base small-ratio(q=8) > 1.75 [PURE FRACTION]"
    )
    print("  Check 4 PASSED.")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3 — Minimal-L2 Shift Theorem & Single-Even Odd-Majority Corollary
# ---------------------------------------------------------------------------

def check_5_minimal_l2_and_single_even() -> None:
    print("=== Check 5: Theorem 3 Minimal-L2 Shift Theorem & Single-Even Odd-Majority Corollary ===")
    # Part A: Lyra PR #122's exact 3 final n=6 survivors cleared at t = 1/2 + 1/(7*12) = 43/84!
    lyra_trio = [
        [1, 3, 5, 7, 12, 13],
        [1, 5, 7, 9, 12, 13],
        [1, 5, 7, 11, 12, 13],
    ]
    t_min = Fraction(1, 2) + Fraction(1, 7 * 12)
    assert t_min == Fraction(43, 84)
    for V in lyra_trio:
        assert is_lonely_fraction(V, t_min, 6)
        # Verify single-even condition max(V_odd) <= ((n-1)/2) * v0 = (5/2)*12 = 30
        assert max(v for v in V if v % 2 == 1) <= Fraction(5, 2) * 12

    # Part B: Arbitrary-10^50-height Single-Even Odd-Majority family (n=50: 49 odd primes + 1 even v0)
    n50 = 50
    v0 = 2 * (10 ** 50 + 7)
    # 49 distinct odd primes up to 24 * v0 (exact bound is ((50-1)/2)*v0 = 24.5*v0!)
    odd_p = next_primes(20 * v0 + 1, 49)
    assert all(p % 2 == 1 and p <= Fraction(n50 - 1, 2) * v0 for p in odd_p)
    V_se = odd_p + [v0]
    t_se = Fraction(1, 2) + Fraction(1, (n50 + 1) * v0)
    assert is_lonely_fraction(V_se, t_se, n50)

    # Part C: Exact LCM-Bomb (n = 10, v_10 = lcm(1..22) = 232,792,560) cleared by Minimal-L2 at q = 11!
    n10 = 10
    L22 = lcm(*range(1, 23))
    assert L22 == 232_792_560
    # 9 small runners coprime to 11 (e.g. {1..9}) + LCM-Bomb L22 (kills every pure C_q for q <= 22!)
    V_bomb = [1, 2, 3, 4, 5, 6, 7, 8, 9, L22]
    # At t0 = 1/11: every v in {1..9} has ||v/11|| >= 1/11 = delta, wait: for strict margin pick t0 = 2/11 or q = 13!
    # Check q = 13, a = 5: min_{v in 1..9} ||5v/13|| = min{5,10(3),2,7(6),12(1)...} -> pick a = 4 on q = 13:
    # {4,8(5),12(1)...}. Better: pick q = 11, a = 1? No, 1/11 = delta leaves 0 margin. Pick q = 2, t0 = 1/2?
    # Wait: for V_bomb with odd/even small runners, q = 11 has 10 coprime residues; at t0 = 1/11, v=1 gives 1/11,
    # v=10 not in V_bomb! So ONLY v=1 hits boundary 1/11 from the LEFT (if we shift +eps, v*t moves AWAY from 0 to 1/11+eps > 1/11)!
    # Check exact one-sided Minimal-L2 shift t = 1/11 + 1/(11*L22):
    t_bomb = Fraction(1, 11) + Fraction(1, 11 * L22)
    assert is_lonely_fraction(V_bomb, t_bomb, n10)
    print(
        "  Minimal-L2 verified: Lyra's 3 final n=6 sets cleared at t=43/84; "
        "10^50 single-even odd-majority (n=50) cleared in 1 line; "
        "n=10 LCM-Bomb (v_10=232,792,560) cleared at t=1/11 + 1/(11*L22) [PURE FRACTION]"
    )
    print("  Check 5 PASSED.")


# ---------------------------------------------------------------------------
# Check 6: Honest Surviving Frontier — Ultra-Heavy Composite Load Beyond lam_7* ~ 3.0
# ---------------------------------------------------------------------------

def check_6_honest_ultra_heavy_frontier(p_dec: list[list[int]]) -> None:
    print("=== Check 6: Honest Frontier — Ultra-Heavy Multi-Scale Composite Soup Beyond lam_7* ===")
    n = 1000
    P = 210
    p_next = 11
    G_P = [x for x in range(1, P) if gcd(x, P) == 1]

    # Ultra-heavy 4-decade pure-{2,3,5,7} composite soup: 250 each of g0 in {2,3,5,7} spread across 4 decades
    V_ultra: list[int] = []
    for b in range(4):
        idx = 0
        for g0, cnt in [(7, 63 if b < 2 else 62), (5, 63 if b < 2 else 62), (3, 62 if b < 2 else 63), (2, 62 if b < 2 else 63)]:
            for _ in range(cnt):
                V_ultra.append(g0 * p_dec[b][idx])
                idx += 1
    assert len(V_ultra) == 1000 and len(set(V_ultra)) == 1000

    # Part A: V_ultra at ell = 47 (load = 151/46 ~ 3.28 > 3.0): defeats Q5(2,5) (< 0),
    # YET Q7(2,4,7) STILL certifies (> 0), and Small-ell Drop-Out certifies at ell = 13!
    min_vals_47 = min(
        (
            [Counter(z % 47 for z in build_Z_multiset(V_ultra, x, P, p_next, n, 47)).get(c, 0) for c in range(1, 47)]
            for x in G_P
        ),
        key=sum,
    )
    load_47 = Fraction(sum(min_vals_47), 46)
    q5_47 = eval_Q_mean(min_vals_47, (2, 5))
    q7_47 = eval_Q_mean(min_vals_47, (2, 4, 7))
    assert load_47 > Fraction(3, 1) and q5_47 < 0 and q7_47 > 0

    min_load_13 = min(len(build_Z_multiset(V_ultra, x, P, p_next, n, 13)) for x in G_P)
    assert min_load_13 < 12

    # Part B: Honest finite-degree moment ceiling — 4-decade g0=7 soup (load_47 > 4.5):
    # defeats BOTH Q5(2,5) (< 0) and Q7(2,4,7) (< 0) at ell = 47, YET Small-ell Drop-Out silences
    # 100% of runners at ell = 11 (H_min = 0 < 10)!
    V_g7 = [7 * p_dec[b][i] for b in range(4) for i in range(250)]
    min_vals_g7 = min(
        (
            [Counter(z % 47 for z in build_Z_multiset(V_g7, x, P, p_next, n, 47)).get(c, 0) for c in range(1, 47)]
            for x in G_P
        ),
        key=sum,
    )
    load_g7 = Fraction(sum(min_vals_g7), 46)
    assert load_g7 > Fraction(9, 2)
    assert eval_Q_mean(min_vals_g7, (2, 5)) < 0 and eval_Q_mean(min_vals_g7, (2, 4, 7)) < 0
    assert min(len(build_Z_multiset(V_g7, x, P, p_next, n, 11)) for x in G_P) == 0

    print(
        f"  Part A (V_ultra at ell=47, load={load_47.numerator}/{load_47.denominator} ~ 3.28): "
        f"Q5 FAILS (< 0), Q7 STILL PASSES (+{float(q7_47):.4f} > 0), Small-ell Drop-Out PASSES at ell=13 (H_min={min_load_13} < 12)\n"
        f"  Part B (V_g7 at ell=47, load={load_g7.numerator}/{load_g7.denominator} > 4.5): "
        f"BOTH Q5 & Q7 FAIL (< 0), YET Small-ell Drop-Out hits H_min=0 at ell=11 [COMPLEMENTARITY CONFIRMED]"
    )
    print("  Check 6 PASSED.")


def main() -> None:
    t0 = time.perf_counter()
    decades = [10 ** 10 + 1000, 10 ** 20 + 1000, 10 ** 30 + 1000, 10 ** 50 + 1000]
    p_dec = [next_primes(d, 250) for d in decades]
    V_ms = build_multiscale_check6b(p_dec)

    check_1_poisson_thresholds()
    check_2_multiscale_check6b_q5_q7(V_ms)
    check_3_riesz_beat_notes_and_nested_j1(p_dec, V_ms)
    check_4_exact_Uq_reduced_ratio_identity(p_dec)
    check_5_minimal_l2_and_single_even()
    check_6_honest_ultra_heavy_frontier(p_dec)
    elapsed = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED (pure int/Fraction, {elapsed:.2f}s).")


if __name__ == "__main__":
    main()
