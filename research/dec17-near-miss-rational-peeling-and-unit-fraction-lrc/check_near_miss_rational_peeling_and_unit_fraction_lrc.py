"""Exact pure-integer / Fraction verification for Near-Miss Golden-Window Rational-Atom Peeling,
Same-Sign Multi-Collider Escape, Complete Pure-[2, 2n+1] Closure of ALL 250,950 n-Subsets of
{1..2n} (n = 2..10), and Distinct Unit-Fraction Harmonic Sharpening.

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every clearance radius, same-sign escape witness, exhaustive 250,950-subset check, interleaved
benchmark, distinct harmonic ceiling, O(1) bad-measure integral, and rational lonely-time
witness is certified strictly in exact Python ``int`` and ``fractions.Fraction``.
"""

from __future__ import annotations

import random
import time
from fractions import Fraction
from itertools import combinations
from math import gcd


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def frac_part(x: Fraction) -> Fraction:
    return x - (x.numerator // x.denominator)


def min_dist_exact(V: list[int] | tuple[int, ...], t: Fraction) -> Fraction:
    return min(exact_frac_dist(v * t) for v in V)


def euler_phi(q: int) -> int:
    res = q
    m = q
    p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            res -= res // p
        p += 1
    if m > 1:
        res -= res // m
    return res


def exact_F_delta(x: Fraction, delta: Fraction) -> Fraction:
    assert x >= 0 and Fraction(0) < delta < Fraction(1, 2)
    m = x.numerator // x.denominator
    f = x - m
    if f <= delta:
        rem = f
    elif f <= Fraction(1) - delta:
        rem = delta
    else:
        rem = delta + (f - (Fraction(1) - delta))
    return 2 * delta * m + rem


def exact_bad_measure_in_interval(r: int, lo: Fraction, hi: Fraction, delta: Fraction) -> Fraction:
    assert r >= 1 and lo <= hi
    return (exact_F_delta(r * hi, delta) - exact_F_delta(r * lo, delta)) / r


def exact_clearance_radii_safe(S: list[int], q: int, a: int, n: int) -> tuple[Fraction, Fraction]:
    """Exact left/right clearance radii eps^-(a/q), eps^+(a/q) of safe set S around a/q."""
    d0 = Fraction(1, n + 1)
    em = Fraction(1)
    ep = Fraction(1)
    for v in S:
        fp = frac_part(Fraction(a * v, q))
        assert d0 <= fp <= Fraction(1) - d0
        lo_m = (fp - d0) / v
        hi_p = (Fraction(1) - d0 - fp) / v
        if lo_m < em:
            em = lo_m
        if hi_p < ep:
            ep = hi_p
    return em, ep


def near_miss_gw_shift_witness(V: list[int] | tuple[int, ...], q: int) -> tuple[Fraction, int, list[int]] | None:
    """Theorem 1: Try exact 1-step Same-Sign Multi-Collider Escape at clean Golden-Window modulus q in [n+2, 2n+1].

    Returns (t_star, a, C_pos) where t_star = a/q + eps_esc certifies min||v*t_star|| >= 1/(n+1), or None.
    """
    n = len(V)
    assert n + 2 <= q <= 2 * n + 1
    d0 = Fraction(1, n + 1)
    if any(v % q == 0 for v in V):
        return None
    for a in range(1, q):
        if gcd(a, q) != 1:
            continue
        C_pos: list[int] = []
        C_neg: list[int] = []
        S: list[int] = []
        for v in V:
            r = (v * a) % q
            if r == 1:
                C_pos.append(v)
            elif r == q - 1:
                C_neg.append(v)
            else:
                S.append(v)
        if not C_pos and not C_neg:
            return Fraction(a, q), a, []
        if C_pos and not C_neg:
            eps_esc = Fraction(q - (n + 1), q * (n + 1) * min(C_pos))
            _, eps_cap = exact_clearance_radii_safe(S, q, a, n)
            eps_self = (Fraction(1) - d0 - Fraction(1, q)) / max(C_pos)
            if eps_esc <= eps_cap and eps_esc <= eps_self:
                t_star = Fraction(a, q) + eps_esc
                return t_star, a, C_pos
    return None


def find_witness_in_interval(V: list[int], I_lo: Fraction, I_hi: Fraction, d0: Fraction) -> Fraction:
    for steps in [12, 60, 240, 1200]:
        for j in range(steps + 1):
            t = I_lo + (I_hi - I_lo) * Fraction(j, steps)
            if all(exact_frac_dist(v * t) >= d0 for v in V):
                return t
    raise AssertionError("No rational witness found inside interval!")


# =============================================================================
# CHECK 1: Theorem 1 — Universal Clearance Bound, Same-Sign Multi-Collider Escape, & q=n+2 Corollary
# =============================================================================
def check_1_near_miss_clearance_and_same_sign_escape() -> None:
    print("=== Check 1: Theorem 1 (Golden-Window Safe Clearance, Same-Sign Multi-Collider Escape & q=n+2 Corollary) ===")
    # 1A. Verify universal clearance lower bound eps^{+/-}(a/q) >= (2n+2-q)/(q(n+1) M_S) across random sets & moduli
    rng = random.Random(7301)
    checked = 0
    for n in [10, 20, 40]:
        V = sorted(rng.sample(range(1, 500), n))
        for q in [n + 2, n + 3, (3 * n) // 2, 2 * n + 1]:
            if any(v % q == 0 for v in V):
                continue
            for a in [1, 2, 3, q - 1]:
                if gcd(a, q) != 1:
                    continue
                S = [v for v in V if (v * a) % q not in (1, q - 1)]
                if not S:
                    continue
                em, ep = exact_clearance_radii_safe(S, q, a, n)
                lb = Fraction(2 * n + 2 - q, q * (n + 1) * max(S))
                assert em >= lb > Fraction(0) and ep >= lb > Fraction(0)
                checked += 1
    print(f"  [PASS] 1A Universal Golden-Window clearance bound eps^+/-(a/q) >= (2n+2-q)/(q(n+1)M_S) verified ({checked} checks)")

    # 1B. Explicit Same-Sign 2-Collider and 3-Collider Escape (multiple runners in C_+(a) escaping simultaneously!)
    # Construct n=16, q=18 (= n+2), C_+(1) = {19, 37, 55} (ALL == +1 mod 18!), S = 13 safe runners in [2..50] with r not in {0,1,17} mod 18
    n = 16
    q = 18  # n + 2
    C_pos_3 = [19, 37, 55]  # 3 simultaneous colliders at t_0 = 1/18, ALL with v == +1 mod 18!
    S_13 = [v for v in range(2, 50) if (v % 18) not in (0, 1, 17)][:13]
    V_3col = sorted(S_13 + C_pos_3)
    assert len(V_3col) == 16
    res = near_miss_gw_shift_witness(V_3col, q)
    assert res is not None
    t_star, a_used, c_pos = res
    assert a_used == 1 and sorted(c_pos) == C_pos_3
    md = min_dist_exact(V_3col, t_star)
    assert md >= Fraction(1, 17)
    print(f"  [PASS] 1B Same-Sign 3-Collider simultaneous escape (n=16, q=18, C_+={c_pos}): t*={t_star}, min||v*t*||={md} >= 1/17")

    # 1C. General Multi-Collider Measure Peeling at Golden-Window atom a/q with MIXED-SIGN / MULTIPLE colliders!
    # n = 30, q = 32 (= n+2): 24 safe runners in [2..60] (r not in {0,1,31} mod 32) + 6 huge colliders (3 mults of 32 + 3 off-zero)
    n_m = 30
    q_m = 32
    d0_m = Fraction(1, 31)
    S_24 = [v for v in range(2, 60) if (v % 32) not in (0, 1, 31)][:24]
    C_0 = [32 * 100, 32 * 200, 32 * 10**20]          # phase-locked (q | r)
    C_off = [32 * 150 + 1, 32 * 180 - 1, 32 * 10**20 + 1]  # mixed-sign off-zero colliders!
    V_mix = sorted(S_24 + C_0 + C_off)
    assert len(V_mix) == 30
    em, ep = exact_clearance_radii_safe(S_24, q_m, 1, n_m)
    I_lo, I_hi = Fraction(1, q_m) - em, Fraction(1, q_m) + ep
    I_len = em + ep
    harm_all = sum((Fraction(1, r) for r in C_0 + C_off), Fraction(0))
    bad_ub = Fraction(2 * len(C_0 + C_off), n_m + 1) + (Fraction(2 * (n_m - 1), (n_m + 1) ** 2) / I_len) * harm_all
    ex_ub = sum((exact_bad_measure_in_interval(r, I_lo, I_hi, d0_m) for r in C_0 + C_off), Fraction(0)) / I_len
    assert ex_ub <= bad_ub < Fraction(1)
    t_mix = find_witness_in_interval(V_mix, I_lo, I_hi, d0_m)
    assert min_dist_exact(V_mix, t_mix) >= d0_m
    print(f"  [PASS] 1C Mixed-sign 6-collider GW interval peeling (n=30, q=32): bad_ub={float(bad_ub):.4f} < 1 (ex={float(ex_ub):.4f}), w={t_mix}")


# =============================================================================
# CHECK 2: Theorem 2A — Complete Pure-[2, 2n+1] Closure of ALL 250,950 Subsets of {1..2n} (n=2..10)!
# =============================================================================
def check_2_complete_pure_2n1_closure() -> None:
    print("=== Check 2: Theorem 2A (Complete Pure-[2, 2n+1] Closure of ALL 250,950 Subsets of {1..2n}, n=2..10, NO q=2n+2!) ===")
    total_checked = 0
    for n in range(2, 11):
        d0 = Fraction(1, n + 1)
        H_top = euler_phi(2 * n + 1) // 2
        phi_half = {q: euler_phi(q) // 2 for q in range(n + 2, 2 * n + 2)}
        cnt_n = 0
        nm_used = 0
        for V in combinations(range(1, 2 * n + 1), n):
            cnt_n += 1
            # Stage 1: Pure sub-critical [2..n+1]
            if any(all(v % q != 0 for v in V) for q in range(2, n + 2)):
                continue
            # Stage 2: Pure Golden Window [n+2..2n+1] (check q = 2n+1 first for speed)
            if not any(v % (2 * n + 1) == 0 for v in V):
                seen_top = {min(v % (2 * n + 1), (2 * n + 1) - (v % (2 * n + 1))) for v in V if gcd(v, 2 * n + 1) == 1}
                if len(seen_top) < H_top:
                    continue
            gw_pure = False
            for q in range(n + 2, 2 * n + 1):
                if any(v % q == 0 for v in V):
                    continue
                if len({min(v % q, q - (v % q)) for v in V if gcd(v, q) == 1}) < phi_half[q]:
                    gw_pure = True
                    break
            if gw_pure:
                continue
            # Stage 3: Near-Miss Golden-Window Shift ONLY inside [n+2..2n+1]!
            found = None
            for q in range(n + 2, 2 * n + 2):
                res = near_miss_gw_shift_witness(V, q)
                if res is not None:
                    found = res[0]
                    break
            assert found is not None, f"Failed pure-[2, 2n+1] closure at n={n}, V={V}"
            assert min_dist_exact(V, found) >= d0
            nm_used += 1
        total_checked += cnt_n
        print(f"  [PASS] n={n:2d} ({{1..{2*n:2d}}}): ALL {cnt_n:6d}/{cnt_n:6d} certified inside [2..{2*n+1:2d}] (Near-Miss closed {nm_used:3d}/{nm_used:3d} pure defeaters!)")
    assert total_checked == 250950
    print(f"  [PASS] TOTAL PURE-[2, 2n+1] CLOSURE (NO q=2n+2!): {total_checked:,}/250,950 (100.00%!)")


# =============================================================================
# CHECK 3: Theorem 2B — Near-Miss GW Closure of Almost-Wills (n=3..50) & Interleaved Sets!
# =============================================================================
def check_3_almost_wills_and_interleaved_near_miss() -> None:
    print("=== Check 3: Theorem 2B (Near-Miss GW Closure of Almost-Wills n=3..50 & 6 Interleaved/Chaotic Sets) ===")
    for n in range(3, 51):
        V = list(range(1, n)) + [n + 1]
        d0 = Fraction(1, n + 1)
        win = None
        for q in range(n + 2, 2 * n + 2):
            res = near_miss_gw_shift_witness(V, q)
            if res is not None:
                win = (q, res[0])
                break
        assert win is not None and min_dist_exact(V, win[1]) >= d0
    print("  [PASS] 3A Almost-Wills {1..n-1, n+1} for ALL n = 3..50 (48/48) certified purely inside [n+2, 2n+1]!")

    rng = random.Random(73)
    interleaved = [
        ("2-pert Wills n=30 {1..28,31,62}", list(range(1, 29)) + [31, 62]),
        ("5-pert Wills n=30 {1..25,31..35} (PR71 6C!)", list(range(1, 26)) + [31, 32, 33, 34, 35]),
        ("5-pert Wills n=20 {1..15,21..25}", list(range(1, 16)) + [21, 22, 23, 24, 25]),
        ("Interleaved chaotic n=30 [1..90] + 31", sorted(set([31] + rng.sample(range(1, 90), 29)))),
        ("Interleaved dense AP {10..39} (n=30)", list(range(10, 40))),
        ("Interleaved 2D-GAP 5x6 {50+a+7b} + 31", sorted(set([31] + [50 + a + 7 * b for a in range(5) for b in range(6)][:-1]))),
    ]
    for name, V in interleaved:
        n = len(V)
        d0 = Fraction(1, n + 1)
        win = None
        for q in range(n + 2, 2 * n + 2):
            res = near_miss_gw_shift_witness(V, q)
            if res is not None:
                win = (q, res[0], res[2])
                break
        assert win is not None
        md = min_dist_exact(V, win[1])
        assert md >= d0
        print(f"  [PASS] 3B {name:44s} -> q={win[0]:2d} (|C_+|={len(win[2])}): t*={str(win[1]):9s}, min={md} >= {d0}")


# =============================================================================
# CHECK 4 & 5: Theorem 3 — Distinct Unit-Fraction Harmonic Sharpening + Constructive Witnesses
# =============================================================================
def check_4_and_5_distinct_unit_fraction_sharpening() -> None:
    print("=== Check 4 & 5: Theorem 3 (Distinct Unit-Fraction Harmonic Sharpening of Modular-Interval Peeling + Witnesses) ===")
    # Show concrete speed sets where the naive linear bound s/(q*m_1) FAILS (> 1),
    # while the exact distinct unit-fraction bound (1/q) * sum_{j=m1}^{m1+s-1} 1/j PASSES (< 1)!
    cases = [
        # (label, q, V_non, m1, s)  => R_q = {q*m1, q*(m1+1), ..., q*(m1+s-1)} (worst-case tightest distinct multiples!)
        ("q=2 Parity split (n=60, s=20, M2=79, m1=71)", 2, [2 * i + 1 for i in range(40)], 71, 20),
        ("q=2 Parity split (n=100, s=35, M2=129, m1=135)", 2, [2 * i + 1 for i in range(65)], 135, 35),
        ("q=3 Mod-3 split (n=60, s=18, M3=62, m1=42)", 3, [x for x in range(1, 65) if x % 3 != 0][:42], 42, 18),
    ]
    for label, q, V_non, m1, s in cases:
        R_q = [q * (m1 + i) for i in range(s)]
        V = sorted(V_non + R_q)
        n = len(V)
        assert len(V_non) + s == n and len(set(V)) == n
        d0 = Fraction(1, n + 1)
        M_q = max(V_non)
        coeff = Fraction(q * (n - 1) * M_q, (n + 1 - q) * (n + 1))
        naive_sum = Fraction(s, q * m1)
        egypt_sum = sum((Fraction(1, q * (m1 + i)) for i in range(s)), Fraction(0))
        # Verify exact distinct unit-fraction upper bound strictly beats naive linear bound!
        assert egypt_sum < naive_sum
        naive_ub = Fraction(2 * s, n + 1) + coeff * naive_sum
        egypt_ub = Fraction(2 * s, n + 1) + coeff * egypt_sum
        assert naive_ub > Fraction(1) and egypt_ub < Fraction(1), f"Expected naive>1 & egypt<1: {float(naive_ub)}, {float(egypt_ub)}"
        # Cross-check exact O(1) bad measure on I_q^{+-} and find constructive witness!
        eps_q = Fraction(n + 1 - q, q * (n + 1) * M_q)
        I_lo, I_hi = Fraction(1, q) - eps_q, Fraction(1, q) + eps_q
        ex_ub = sum((exact_bad_measure_in_interval(r, I_lo, I_hi, d0) for r in R_q), Fraction(0)) / (2 * eps_q)
        assert ex_ub <= egypt_ub < Fraction(1)
        t_star = find_witness_in_interval(V, I_lo, I_hi, d0)
        md = min_dist_exact(V, t_star)
        assert I_lo <= t_star <= I_hi and md >= d0
        print(
            f"  [PASS] {label:48s} | naive={float(naive_ub):.4f} (FAIL) -> "
            f"distinct={float(egypt_ub):.4f} < 1 (ex={float(ex_ub):.4f}), w={t_star}"
        )


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries() -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    # 6A. Opposite-sign 2-collider obstruction: on Almost-Wills n=11 at q=13, a=1 has BOTH 1 == +1 and 12 == -1 (mod 13)!
    V_aw11 = list(range(1, 11)) + [12]
    C_pos = [v for v in V_aw11 if (v * 1) % 13 == 1]
    C_neg = [v for v in V_aw11 if (v * 1) % 13 == 12]
    assert C_pos == [1] and C_neg == [12]  # opposite signs trap t_0 = 1/13 in both directions!
    print("  [PASS] 6A Opposite-sign 2-collider obstruction: AW n=11 at t_0=1/13 has C_+={1} and C_-={12} (blocks both +- shifts)")

    # 6B. Small-collider vs huge-M_S boundary: single collider v*=1 with M_S=10000 at q=n+2 fails 1-step shift at a=1
    n_b = 10
    q_b = 12
    S_big = [10000 - 2 * i for i in range(9) if (10000 - 2 * i) % 12 not in (0, 1, 11)][:9]
    eps_esc = Fraction(1, 12 * 11 * 1)
    _, eps_cap = exact_clearance_radii_safe(S_big, q_b, 1, n_b)
    assert eps_esc > eps_cap
    print(f"  [PASS] 6B Small-collider vs huge-M_S boundary (v*=1, M_S~10^4): eps_esc={float(eps_esc):.2e} > eps_cap={float(eps_cap):.2e}")

    # 6C. Tight Wills {1..15} (g=0): Near-Miss GW Shift at q=17, a=1 hits EXACT zero-slack equality
    # eps_esc == eps_cap == 1/(16*17), landing on the isolated point t* = 1/17 + 1/(16*17) = 1/16 (zero open interval)!
    V_w15 = list(range(1, 16))
    res_w15 = near_miss_gw_shift_witness(V_w15, 17)
    assert res_w15 is not None and res_w15[0] == Fraction(1, 16)
    _, eps_cap_w = exact_clearance_radii_safe(list(range(2, 16)), 17, 1, 15)
    eps_esc_w = Fraction(1, 16 * 17)
    assert eps_esc_w == eps_cap_w  # zero open-interval slack (reflecting g = 0!)
    print(f"  [PASS] 6C Tight Wills {{1..15}} (g=0) zero-slack boundary: q=17 shift has eps_esc == eps_cap == {eps_esc_w} -> isolated t*=1/16")


def main() -> None:
    t0 = time.perf_counter()
    check_1_near_miss_clearance_and_same_sign_escape()
    check_2_complete_pure_2n1_closure()
    check_3_almost_wills_and_interleaved_near_miss()
    check_4_and_5_distinct_unit_fraction_sharpening()
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
