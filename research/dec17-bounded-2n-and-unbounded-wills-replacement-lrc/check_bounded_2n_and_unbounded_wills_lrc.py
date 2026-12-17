"""Exact pure-integer / Fraction verification for:
  1. Exact 4-Modulus Proof of LRC for V subset {1..2n} (2n+1 prime) & Exhaustive Verification
     of ALL 250,950 n-subsets of {1..2n} for n = 2..10;
  2. Exact Unbounded 1-Replacement Theorem for Tight Wills ({1..n} \\ {j}) U {r} (all gcd(j, n+1)=1,
     arbitrary unbounded r up to 10^50+);
  3. Exact Sharp Period-Remainder Bound & Unbounded k-Replacement Harmonic-Mean Theorem for
     Wills {1..n} and Doubled Wills {2, 4, ..., 2n} (up to 45% replacement, zero upper bound on r!).

Zero floating-point trust: floating-point arithmetic is used ONLY for console formatting.
Every subset check, exact O(1) periodic bad-measure integral, harmonic-mean lower bound,
lonely-measure certification, and rational lonely-time witness is verified strictly in exact
Python ``int`` and ``fractions.Fraction``.
"""

from __future__ import annotations

import time
from fractions import Fraction
from itertools import combinations
from math import gcd


def exact_frac_dist(x: Fraction) -> Fraction:
    r = x - (x.numerator // x.denominator)
    return r if r <= Fraction(1, 2) else Fraction(1) - r


def min_dist_exact(V: list[int], t: Fraction) -> Fraction:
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


def is_prime(k: int) -> bool:
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def exact_F_delta(x: Fraction, delta: Fraction) -> Fraction:
    """Exact cumulative bad measure meas({u in [0, x] : ||u|| < delta}) for x >= 0, 0 < delta < 1/2."""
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
    """Exact O(1) pure-Fraction measure of {t in [lo, hi] : ||r*t|| < delta} (works even for r = 10^1000!)."""
    assert r >= 1 and lo <= hi
    return (exact_F_delta(r * hi, delta) - exact_F_delta(r * lo, delta)) / r


def has_lonely_on_nu_q(V: tuple[int, ...] | list[int], q: int, n: int) -> bool:
    n1 = n + 1
    for a in range(1, q):
        if gcd(a, q) != 1:
            continue
        if all(min((v * a) % q, q - (v * a) % q) * n1 >= q for v in V):
            return True
    return False


def theorem1_four_modulus_witness(V: tuple[int, ...] | list[int], n: int) -> tuple[int, Fraction]:
    """Exact constructive 4-modulus proof (Theorem 1) for V subset {1..2n} when 2n+1 is prime."""
    assert len(V) == n and is_prime(2 * n + 1)
    assert all(1 <= v <= 2 * n for v in V)
    V_set = set(V)
    if 1 not in V_set:
        return 2 * n + 2, Fraction(1, 2 * n + 2)
    if (n + 1) not in V_set:
        return n + 1, Fraction(1, n + 1)
    if n not in V_set and (2 * n) not in V_set:
        return n, Fraction(1, n)
    # Otherwise 1 and n+1 and at least one of {n, 2n} lie in V -> guaranteed mod-(2n+1) collision!
    q = 2 * n + 1
    buckets = {v if 2 * v <= q else q - v for v in V}
    assert len(buckets) <= n - 1  # Strictly fewer than n buckets => at least one empty bucket!
    for b in range(1, n + 1):
        if b not in buckets:
            a = pow(b, -1, q)
            return q, Fraction(min(a, q - a), q)
    raise AssertionError("Unreachable by Theorem 1!")


# =============================================================================
# CHECK 1: Theorem 1 — Exact 4-Modulus Proof (2n+1 prime) + Exhaustive {1..2n} n = 2..10
# =============================================================================
def check_1_bounded_2n_exact_and_exhaustive() -> None:
    print("=== Check 1: Theorem 1 (4-Modulus Proof for 2n+1 Prime & Exhaustive Verification of ALL {1..2n}, n=2..10) ===")
    total_subsets = 0
    for n in range(2, 11):
        # 1A. When 2n+1 is prime, certify EVERY SINGLE n-subset of {1..2n} using ONLY {n, n+1, 2n+1, 2n+2}!
        if is_prime(2 * n + 1):
            cnt_n = 0
            d0 = Fraction(1, n + 1)
            for V in combinations(range(1, 2 * n + 1), n):
                q_used, t_star = theorem1_four_modulus_witness(V, n)
                assert q_used in (n, n + 1, 2 * n + 1, 2 * n + 2)
                # Fast exact integer verification of min||v*t*|| >= 1/(n+1)
                a, q = t_star.numerator, t_star.denominator
                for v in V:
                    r = (v * a) % q
                    if 2 * r > q:
                        r = q - r
                    assert r * (n + 1) >= q
                cnt_n += 1
            total_subsets += cnt_n
            print(f"  [PASS] n={n:2d} (2n+1={2*n+1:2d} PRIME): ALL {cnt_n:6d}/{cnt_n:6d} subsets of {{1..{2*n:2d}}} certified by 4 moduli {{{n},{n+1},{2*n+1},{2*n+2}}}!")
        else:
            # 1B. When 2n+1 is composite (n = 4, 7, 10), exhaustively certify ALL C(2n, n) subsets via [2, 3n+3]!
            H_top = euler_phi(2 * n + 1) // 2
            cnt_n = 0
            surv_2n2 = 0
            max_q_needed = 2 * n + 2
            for V in combinations(range(1, 2 * n + 1), n):
                cnt_n += 1
                V_set = set(V)
                # Fast path 1: 1 not in V -> t = 1/(2n+2)
                if 1 not in V_set:
                    continue
                # Fast path 2: n+1 not in V -> t = 1/(n+1)
                if (n + 1) not in V_set:
                    continue
                # Fast path 3: any q in [2, n] divides no v in V
                if any(all(v % q != 0 for v in V) for q in range(2, n + 1)):
                    continue
                # Fast path 4: check q = 2n+1 first
                seen_top = set()
                for v in V:
                    if gcd(v, 2 * n + 1) == 1:
                        r = v % (2 * n + 1)
                        seen_top.add(r if 2 * r <= 2 * n + 1 else 2 * n + 1 - r)
                if len(seen_top) < H_top:
                    continue
                # Full Golden Window [n+2, 2n]
                gw_ok = False
                for q in range(n + 2, 2 * n + 1):
                    if any(v % q == 0 for v in V):
                        continue
                    H_q = euler_phi(q) // 2
                    seen = set()
                    for v in V:
                        if gcd(v, q) == 1:
                            r = v % q
                            seen.add(r if 2 * r <= q else q - r)
                    if len(seen) < H_q:
                        gw_ok = True
                        break
                if gw_ok:
                    continue
                # Must be reduced (gcd=1) or else divide by gcd and reduce to smaller max speed (which still works in [2, 3n+3]!)
                if has_lonely_on_nu_q(V, 2 * n + 2, n):
                    continue
                surv_2n2 += 1
                wq = next((q for q in range(2 * n + 3, 3 * n + 4) if has_lonely_on_nu_q(V, q, n)), None)
                assert wq is not None, f"Failed on {V}"
                if wq > max_q_needed:
                    max_q_needed = wq
            total_subsets += cnt_n
            print(
                f"  [PASS] n={n:2d} (2n+1={2*n+1:2d} comp.): ALL {cnt_n:6d}/{cnt_n:6d} subsets of {{1..{2*n:2d}}} certified "
                f"(surv [2..2n+2]={surv_2n2:2d}, max q needed={max_q_needed} <= 3n+3)"
            )
    assert total_subsets == 250950
    print(f"  [PASS] TOTAL EXHAUSTIVE SUBSETS CERTIFIED ACROSS n = 2..10: {total_subsets:,}/250,950 (100.00%)")


# =============================================================================
# CHECK 2: Theorem 2 — Exact Unbounded 1-Replacement Theorem for Tight Wills
# =============================================================================
def theorem2_unbounded_1rep_witness(n: int, j: int, r: int) -> Fraction:
    """Exact closed-form rational witness for ({1..n} \\ {j}) U {r} (gcd(j, n+1)=1, arbitrary unbounded r >= 1)."""
    assert n >= 2 and 1 <= j <= n and gcd(j, n + 1) == 1 and r >= 1
    if r % (n + 1) != 0:
        return Fraction(1, n + 1)
    m = r // (n + 1)
    # Unique a in {1..n} with a * j == -1 (mod n+1)
    a = (-pow(j, -1, n + 1)) % (n + 1)
    assert 1 <= a <= n and (a * j) % (n + 1) == n
    if m <= n - 1:
        return Fraction(a, n + 1) + Fraction(1, n * (n + 1))
    return Fraction(a, n + 1) + Fraction(1, 2 * r)


def check_2_unbounded_1_replacement_wills() -> None:
    print("=== Check 2: Theorem 2 (Exact Unbounded 1-Replacement of Tight Wills, r up to 10^50!) ===")
    checked = 0
    for n in range(2, 31):
        d0 = Fraction(1, n + 1)
        m_list = [1, 2, n - 1, n, n + 1, 10**6, 10**50]
        for j in range(1, n + 1):
            if gcd(j, n + 1) != 1:
                continue
            base = [x for x in range(1, n + 1) if x != j]
            for m in m_list:
                r = m * (n + 1)
                t_star = theorem2_unbounded_1rep_witness(n, j, r)
                # Verify exact distance >= 1/(n+1) for all v in base U {r}
                assert exact_frac_dist(r * t_star) >= d0
                for v in base:
                    assert exact_frac_dist(v * t_star) >= d0
                checked += 1
            # Also verify non-multiple replacement r = 10^50 + 1 -> t* = 1/(n+1)
            r_nm = 10**50 + 1
            if r_nm % (n + 1) == 0:
                r_nm += 1
            t_nm = theorem2_unbounded_1rep_witness(n, j, r_nm)
            assert t_nm == d0 and exact_frac_dist(r_nm * t_nm) >= d0
            checked += 1
    print(f"  [PASS] All {checked:,} unbounded 1-replacement instances (n=2..30, all gcd(j,n+1)=1, r up to 10^50) certified!")


# =============================================================================
# CHECK 3: Lemma 3A & Theorem 3B — Sharp Period-Remainder Bound & Unbounded k-Replacements
# =============================================================================
def check_3_sharp_bound_and_unbounded_k_replacements() -> None:
    print("=== Check 3: Lemma 3A & Theorem 3B (Sharp Period-Remainder Bound & Unbounded k-Replacements of Wills & Doubled Wills) ===")
    # 3A. Stress-test Lemma 3A: meas(B_r cap I) <= 2*delta*|I| + 2*delta*(1 - 2*delta)/r across 1,000 exact intervals
    tested = 0
    for n in [5, 10, 20, 50]:
        delta = Fraction(1, n + 1)
        for r in [1, 2, 7, 31, 1009, 10**25]:
            for num_lo, den_lo in [(0, 1), (1, n + 1), (3, 17), (7, 29)]:
                lo = Fraction(num_lo, den_lo)
                for width in [Fraction(1, 3 * r), Fraction(2 * delta, r), Fraction(1, r) + Fraction(2 * delta, r), Fraction(1, n)]:
                    hi = lo + width
                    exact_m = exact_bad_measure_in_interval(r, lo, hi, delta)
                    bound_m = 2 * delta * (hi - lo) + (2 * delta * (Fraction(1) - 2 * delta)) / r
                    assert exact_m <= bound_m, f"Lemma 3A violated: {exact_m} > {bound_m}"
                    tested += 1
    print(f"  [PASS] Lemma 3A verified identically across {tested} exact pure-Fraction intervals (r up to 10^25)")

    # 3B. Verify Theorem 3B (Top-L block & general a-congruence block & Doubled Wills) with HUGE unbounded R!
    cases = [
        # (label, n, L, a_shift, R_list, doubled)
        ("Wills n=20, 25% top-5 (min R=4n+1..10^50)", 20, 5, 1, [81, 105, 503, 10**12, 10**50], False),
        ("Wills n=60, 33% top-20 (multiples of n+1 + primes > 4n)", 60, 20, 1, [61 * (5 + i) for i in range(10)] + [10**6 + 7 * i for i in range(10)], False),
        ("Wills n=100, 40% top-40 (min R > 10n, up to 10^50!)", 100, 40, 1, [101 * (11 + i) for i in range(20)] + [10**20 + 13 * i for i in range(19)] + [10**50], False),
        ("Wills n=100, 45% top-45 (min R > 12n, up to 10^50!)", 100, 45, 1, [101 * (13 + i) for i in range(25)] + [10**30 + 17 * i for i in range(19)] + [10**50], False),
        ("Wills n=30, a=7 congruence 6-block (20%, unbounded R)", 30, 6, 7, [31 * 10, 31 * 12, 31 * 15, 10**8, 10**16, 10**50], False),
        ("Doubled Wills n=40, 25% top-10 (unbounded even/odd R)", 40, 10, 1, [41 * (6 + i) for i in range(5)] + [10**15 + 2 * i + 1 for i in range(5)], True),
    ]
    for label, n, L, a_shift, R, doubled in cases:
        k = len(R)
        assert k == L and gcd(a_shift, n + 1) == 1
        d0 = Fraction(1, n + 1)
        if not doubled:
            # Build deleted a-congruence L-block D = {d in {1..n} : a_shift * d == -s (mod n+1), s=1..L}
            inv_a = pow(a_shift, -1, n + 1)
            D = {((-s) * inv_a) % (n + 1) for s in range(1, L + 1)}
            surv = [v for v in range(1, n + 1) if v not in D]
            assert len(surv) == n - L
            # Exact interval length: L / ((n - L)(n + 1)) when a_shift == 1, else >= L / (n(n + 1))
            eps_max = Fraction(L, (n - L) * (n + 1)) if a_shift == 1 else Fraction(L, n * (n + 1))
            I_lo = Fraction(a_shift, n + 1)
            I_hi = I_lo + eps_max
        else:
            # Doubled Wills {2, 4, ..., 2n} minus top L even speeds {2(n-L+1), ..., 2n} -> interval [1/(2(n+1)), n/(2(n-L)(n+1))]
            surv = [2 * v for v in range(1, n - L + 1)]
            I_lo = Fraction(1, 2 * (n + 1))
            I_hi = Fraction(n, 2 * (n - L) * (n + 1))
        I_len = I_hi - I_lo
        # Verify EVERY surviving runner in surv is 100% lonely at BOTH endpoints (hence on all of [I_lo, I_hi]!)
        for v in surv:
            # No integer multiple of 1/v lies inside (I_lo, I_hi) and endpoints have distance >= d0!
            assert exact_frac_dist(v * I_lo) >= d0
            assert exact_frac_dist(v * I_hi) >= d0
            # Verify floor(v*I_lo) == floor(v*I_hi) (no integer crossing inside I!)
            assert (v * I_lo).numerator // (v * I_lo).denominator == (v * I_hi).numerator // (v * I_hi).denominator
        # Compute Theorem 3B analytic upper bound on bad fraction in I
        harm_sum = sum((Fraction(1, r) for r in R), Fraction(0))
        bad_frac_ub = Fraction(2 * k, n + 1) + (Fraction(2 * (n - 1), (n + 1) ** 2) / I_len) * harm_sum
        assert bad_frac_ub < Fraction(1), f"Theorem 3B bound failed on {label}: {float(bad_frac_ub)}"
        # Cross-check against exact O(1) sum of exact_bad_measure_in_interval(r, I_lo, I_hi, d0) / I_len!
        exact_union_ub = sum((exact_bad_measure_in_interval(r, I_lo, I_hi, d0) for r in R), Fraction(0)) / I_len
        assert exact_union_ub <= bad_frac_ub < Fraction(1)
        lonely_meas_lb = (Fraction(1) - exact_union_ub) * I_len
        assert lonely_meas_lb > Fraction(0)
        print(
            f"  [PASS] {label:54s} | Thm3B bad_ub={float(bad_frac_ub):.4f} < 1 "
            f"(exact union={float(exact_union_ub):.4f}), g(V) >= {float(lonely_meas_lb):.2e} > 0"
        )


# =============================================================================
# CHECK 4 & 5: Independent Constructive Rational Witnesses Inside I_a for Unbounded Replacements
# =============================================================================
def find_witness_in_interval(V: list[int], I_lo: Fraction, I_hi: Fraction, d0: Fraction) -> Fraction:
    """Find an exact rational lonely time inside [I_lo, I_hi] via dyadic/grid probing (certified in pure Fraction)."""
    for denom_steps in [10, 50, 200, 1000]:
        for j in range(denom_steps + 1):
            t = I_lo + (I_hi - I_lo) * Fraction(j, denom_steps)
            if all(exact_frac_dist(v * t) >= d0 for v in V):
                return t
    raise AssertionError("No witness found in interval!")


def check_4_and_5_constructive_witnesses_for_unbounded_cases() -> None:
    print("=== Check 4 & 5: Independent Constructive Pure-Fraction Witnesses Inside I_a (Including r = 10^50!) ===")
    # Re-verify concrete witnesses inside I_a for all 6 Theorem 3B cases (even with r = 10^50!)
    cases = [
        ("Wills n=20, 25% top-5 (r up to 10^50)", 20, 5, 1, [81, 105, 503, 10**12, 10**50], False),
        ("Wills n=60, 33% top-20 (mults + primes)", 60, 20, 1, [61 * (5 + i) for i in range(10)] + [10**6 + 7 * i for i in range(10)], False),
        ("Wills n=100, 40% top-40 (r up to 10^50)", 100, 40, 1, [101 * (11 + i) for i in range(20)] + [10**20 + 13 * i for i in range(19)] + [10**50], False),
        ("Wills n=100, 45% top-45 (r up to 10^50)", 100, 45, 1, [101 * (13 + i) for i in range(25)] + [10**30 + 17 * i for i in range(19)] + [10**50], False),
        ("Wills n=30, a=7 congruence 6-block", 30, 6, 7, [31 * 10, 31 * 12, 31 * 15, 10**8, 10**16, 10**50], False),
        ("Doubled Wills n=40, 25% top-10", 40, 10, 1, [41 * (6 + i) for i in range(5)] + [10**15 + 2 * i + 1 for i in range(5)], True),
    ]
    for label, n, L, a_shift, R, doubled in cases:
        d0 = Fraction(1, n + 1)
        if not doubled:
            inv_a = pow(a_shift, -1, n + 1)
            D = {((-s) * inv_a) % (n + 1) for s in range(1, L + 1)}
            V = [v for v in range(1, n + 1) if v not in D] + R
            eps_max = Fraction(L, (n - L) * (n + 1)) if a_shift == 1 else Fraction(L, n * (n + 1))
            I_lo = Fraction(a_shift, n + 1)
            I_hi = I_lo + eps_max
        else:
            V = [2 * v for v in range(1, n - L + 1)] + R
            I_lo = Fraction(1, 2 * (n + 1))
            I_hi = Fraction(n, 2 * (n - L) * (n + 1))
        assert len(V) == n and len(set(V)) == n
        t_star = find_witness_in_interval(V, I_lo, I_hi, d0)
        md = min_dist_exact(V, t_star)
        assert I_lo <= t_star <= I_hi and md >= d0
        print(f"  [PASS] {label:42s} | witness t*={t_star} in I_a, min||v*t*||={md} >= {d0}")


# =============================================================================
# CHECK 6: Honest Boundaries & Preserved Limitations
# =============================================================================
def check_6_honest_boundaries() -> None:
    print("=== Check 6: Honest Boundaries & Preserved Limitations ===")
    # 6A. Exact sharpness of Lemma 3A: at lo = -delta/r (shifted by 1 to stay >= 0) and width = (1 + 2*delta)/r,
    # exact_bad_measure == 2*delta*|I| + 2*delta*(1 - 2*delta)/r with ZERO slack!
    delta = Fraction(1, 11)
    r = 7
    lo = Fraction(1) - delta / r
    hi = lo + Fraction(1 + 2 * delta, r)
    exact_m = exact_bad_measure_in_interval(r, lo, hi, delta)
    bound_m = 2 * delta * (hi - lo) + (2 * delta * (Fraction(1) - 2 * delta)) / r
    assert exact_m == bound_m
    print(f"  [PASS] 6A Lemma 3A exact sharpness attained: exact_m == bound_m == {exact_m} (zero slack!)")

    # 6B. Composite 2n+1 boundary for Theorem 1: at n=7 (2n+1=15), V=(1,5,6,7,8,11,13) defeats ALL q in [2, 16]!
    V_c7 = [1, 5, 6, 7, 8, 11, 13]
    for q in range(2, 17):
        assert not has_lonely_on_nu_q(V_c7, q, 7)
    assert has_lonely_on_nu_q(V_c7, 19, 7)
    print("  [PASS] 6B Composite 2n+1 boundary: n=7 V=(1,5,6,7,8,11,13) defeats ALL q in [2,16]; first win q=19")

    # 6C. Scattered low-height replacement boundary for Theorem 3B:
    # Deleting L=1 (j=20) from Wills n=20 and adding k=5 low-height speeds {21, 22, 23, 24, 25} gives bad_ub > 1!
    n = 20
    I_len = Fraction(1, 19 * 21)
    R_low = [21, 22, 23, 24, 25]
    bad_ub = Fraction(2 * 5, 21) + (Fraction(2 * 19, 21 * 21) / I_len) * sum(Fraction(1, r) for r in R_low)
    assert bad_ub > Fraction(1)
    print(f"  [PASS] 6C Low-height scattered boundary (L=1, k=5 near n+1): Thm3B bad_ub={float(bad_ub):.4f} > 1 (needs high harmonic mean or block L)")


def main() -> None:
    t0 = time.perf_counter()
    check_1_bounded_2n_exact_and_exhaustive()
    check_2_unbounded_1_replacement_wills()
    check_3_sharp_bound_and_unbounded_k_replacements()
    check_4_and_5_constructive_witnesses_for_unbounded_cases()
    check_6_honest_boundaries()
    dt = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED IN PURE EXACT INTEGER/FRACTION ARITHMETIC ({dt:.2f}s).")


if __name__ == "__main__":
    main()
