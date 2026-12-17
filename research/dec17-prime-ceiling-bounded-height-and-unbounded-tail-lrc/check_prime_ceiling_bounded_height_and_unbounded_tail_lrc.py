#!/usr/bin/env python3
"""Exact pure-integer / pure-Fraction verification for:
The Prime-Ceiling Bounded-Height Theorem (max V <= p - 1, all n >= 5),
Effective All-n Constants (max V <= (22/13)n for all n >= 1; up to 1.999n),
and Universal Semi-Bounded + Unbounded-Tail Positive-Measure LRC (up to 10^50).

Zero floating-point trust in all proof calculations and assertions.
Run with: python3 -W error <this_file>
"""

from fractions import Fraction
from itertools import combinations
import math
import time


# ---------------------------------------------------------------------------
# Exact integer & rational utilities
# ---------------------------------------------------------------------------

def torus_dist_exact(x: Fraction) -> Fraction:
    """Exact distance ||x|| to the nearest integer for rational x."""
    rem = x - math.floor(x)
    return rem if rem <= Fraction(1, 2) else Fraction(1) - rem


def min_dist_exact(V, t: Fraction) -> Fraction:
    """Exact min_{v in V} ||v * t||."""
    best = Fraction(1)
    for v in V:
        d = torus_dist_exact(v * t)
        if d < best:
            best = d
            if best == 0:
                return best
    return best


def is_lonely_exact(V, n: int, t: Fraction) -> bool:
    """Exact verification that ||v * t|| >= 1/(n+1) for all v in V."""
    delta = Fraction(1, n + 1)
    for v in V:
        if torus_dist_exact(v * t) < delta:
            return False
    return True


def is_interval_safe_exact(V_core, n: int, t_lo: Fraction, t_hi: Fraction) -> bool:
    """Exact certification that every v in V_core has ||v*t|| >= 1/(n+1)
    for ALL real t in the closed interval [t_lo, t_hi].

    Proof of sufficiency: for a fixed integer v > 0, as t increases from t_lo
    to t_hi, v*t increases monotonically from v*t_lo to v*t_hi. Thus v*t stays
    in [k + delta, k + 1 - delta] for a single integer k iff:
      floor(v*t_lo) == floor(v*t_hi) = k,
      v*t_lo - k >= delta, and v*t_hi - k <= 1 - delta.
    """
    assert t_lo < t_hi
    delta = Fraction(1, n + 1)
    one_minus_delta = Fraction(n, n + 1)
    for v in V_core:
        a = v * t_lo
        b = v * t_hi
        ka = math.floor(a)
        kb = math.floor(b)
        if ka != kb:
            return False
        if a - ka < delta or b - kb > one_minus_delta:
            return False
    return True


def sieve_primes_up_to(limit: int) -> bytearray:
    """Exact integer Sieve of Eratosthenes."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = sieve[1] = 0
    r = math.isqrt(limit)
    for i in range(2, r + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return sieve


def is_prime_int(m: int) -> bool:
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


def prev_prime_int(m: int) -> int:
    while m >= 2 and not is_prime_int(m):
        m -= 1
    return m


# ---------------------------------------------------------------------------
# Theorem 1: 4-Case Single-Residue Prime-Ceiling Certifier
# ---------------------------------------------------------------------------

def certify_theorem1_fast_case(V, n: int, p: int, g: int) -> int:
    """Fast pure-integer case classifier for Theorem 1 (returns 0..3 or -1).
    Uses ONLY the single explicit residue a_r = -p^{-1} mod r in Case 2.
    """
    Vset = set(V)
    if 1 not in Vset and max(V) <= 2 * n:
        return 0
    for q in range(2, n + 2):
        hit = False
        for v in V:
            if v % q == 0:
                hit = True
                break
        if not hit:
            return 1
    for r in range(3, 2 * g + 2, 2):
        if r not in Vset:
            r0 = min(v for v in V if v % r == 0)
            ar = (-pow(p, -1, r)) % r
            D = r * r0 * (n + 1)
            lo = r * r0
            hi = D - lo
            step = ar * r0 * (n + 1) + r
            ok = True
            for v in V:
                num = (v * step) % D
                if num < lo or num > hi:
                    ok = False
                    break
            if ok:
                return 2
    if p not in Vset and max(V) < p:
        occ = set()
        for v in V:
            rem = v % p
            occ.add(rem if rem <= p - rem else p - rem)
        if len(occ) < (p - 1) // 2:
            return 3
    return -1


def witness_theorem1_exact(V, n: int, p: int, g: int):
    """Returns (case_id, Fraction witness t*) for Theorem 1 and asserts exact loneliness."""
    Vset = set(V)
    if 1 not in Vset and max(V) <= 2 * n:
        t = Fraction(1, 2 * (n + 1))
        assert is_lonely_exact(V, n, t)
        return (0, t)
    for q in range(2, n + 2):
        if all(v % q != 0 for v in V):
            t = Fraction(1, q)
            assert is_lonely_exact(V, n, t)
            return (1, t)
    for r in range(3, 2 * g + 2, 2):
        if r not in Vset:
            r0 = min(v for v in V if v % r == 0)
            ar = (-pow(p, -1, r)) % r
            t = Fraction(ar, r) + Fraction(1, r0 * (n + 1))
            if is_lonely_exact(V, n, t):
                return (2, t)
    if max(V) < p:
        occ = set()
        for v in V:
            rem = v % p
            occ.add(rem if rem <= p - rem else p - rem)
        for b in range(1, (p - 1) // 2 + 1):
            if b not in occ:
                a = pow(b, -1, p)
                t = Fraction(a, p)
                assert is_lonely_exact(V, n, t)
                return (3, t)
    return None


# ---------------------------------------------------------------------------
# Theorem 2A & 2B: Universal Safe-Interval Extractor & B2/B4 Spline Peeling
# ---------------------------------------------------------------------------

def extract_safe_interval_core(V_core, n: int, p: int, g: int):
    """Given V_core subset {1..p-1} of size n - k (k >= 1, 4g + 1 < n),
    returns (case_label, t_lo, t_hi) certifying V_core on the entire closed
    interval [t_lo, t_hi] with |I| >= 1 / (p * (p - 1) * (n + 1)).
    """
    k = n - len(V_core)
    assert k >= 1
    assert max(V_core) <= p - 1
    Vset = set(V_core)
    H = p - 1

    # Direct Case 3 when g == 0 or k >= g + 1: guaranteed >= k - g empty buckets mod p
    if g == 0 or k >= g + 1:
        occ = set()
        for v in V_core:
            rem = v % p
            occ.add(rem if rem <= p - rem else p - rem)
        for b in range(1, (p - 1) // 2 + 1):
            if b not in occ:
                a = pow(b, -1, p)
                eps = Fraction(2 * g + 1, p * H * (n + 1))
                t_lo = Fraction(a, p) - eps
                t_hi = Fraction(a, p) + eps
                assert is_interval_safe_exact(V_core, n, t_lo, t_hi)
                return ("Case3-Direct", t_lo, t_hi)
        raise AssertionError("Direct empty bucket must exist when g==0 or k>=g+1")

    # General 1 <= k <= g (with g >= 1): 4-case open-interval dichotomy (no q=n+1, no r=2g+1)
    if 1 not in Vset:
        t_lo = Fraction(1, 2 * (n + 1))
        t_hi = Fraction(n, H * (n + 1))
        assert is_interval_safe_exact(V_core, n, t_lo, t_hi)
        return ("Case0-CoreShift", t_lo, t_hi)

    for q in range(2, n + 1):
        if all(v % q != 0 for v in V_core):
            eps = Fraction(n + 1 - q, q * H * (n + 1))
            t_lo = Fraction(1, q) - eps
            t_hi = Fraction(1, q) + eps
            assert is_interval_safe_exact(V_core, n, t_lo, t_hi)
            return (f"Case1-ZeroColl(q={q})", t_lo, t_hi)

    for r in range(3, 2 * g, 2):
        if r not in Vset:
            r0 = min(v for v in V_core if v % r == 0)
            ar = (-pow(p, -1, r)) % r
            # Compute exact upper safe shift eps_max across all runners in V_core
            eps_lo = Fraction(1, r0 * (n + 1))
            eps_caps = []
            for v in V_core:
                if v % r == 0:
                    eps_caps.append(Fraction(n, v * (n + 1)))
                else:
                    d = (ar * v) % r
                    # Need d/r + v*eps <= n/(n+1)
                    eps_caps.append((Fraction(n, n + 1) - Fraction(d, r)) / v)
            eps_hi = min(eps_caps)
            t_lo = Fraction(ar, r) + eps_lo
            t_hi = Fraction(ar, r) + eps_hi
            assert is_interval_safe_exact(V_core, n, t_lo, t_hi)
            return (f"Case2-ShiftedOdd(r={r})", t_lo, t_hi)

    # Case 3: Hole-to-Double Pairing mod p (g pairs -> >= k empty buckets!)
    occ = set()
    for v in V_core:
        rem = v % p
        occ.add(rem if rem <= p - rem else p - rem)
    empty = [b for b in range(1, (p - 1) // 2 + 1) if b not in occ]
    assert len(empty) >= k, f"Expected >= {k} empty buckets, got {len(empty)}"
    b = empty[0]
    a = pow(b, -1, p)
    eps = Fraction(2 * g + 1, p * H * (n + 1))
    t_lo = Fraction(a, p) - eps
    t_hi = Fraction(a, p) + eps
    assert is_interval_safe_exact(V_core, n, t_lo, t_hi)
    return ("Case3-HoleDoublePair", t_lo, t_hi)


def b2_tail_bound_exact(V_tail, n: int, L: Fraction) -> Fraction:
    """PR #75 Theorem 1 exact pure-rational B_2 (tent) arbitrary-interval upper bound."""
    delta = Fraction(1, n + 1)
    one_m_2d = Fraction(n - 1, n + 1)
    total = Fraction(0)
    for v in V_tail:
        u = v * L
        total += 2 * delta + (2 * delta * one_m_2d) / (u * u)
    return total


def b4_tail_bound_exact(V_tail, n: int, L: Fraction) -> Fraction:
    """PR #75 Theorem 1 exact pure-rational B_4 (cubic B-spline) arbitrary-interval upper bound."""
    delta = Fraction(1, n + 1)
    one_m_2d = Fraction(n - 1, n + 1)
    poly = Fraction(1) + 2 * delta - 4 * delta * delta
    coeff = Fraction(32, 3) * delta * one_m_2d * poly
    total = Fraction(0)
    for v in V_tail:
        u = v * L
        u2 = u * u
        total += 2 * delta + coeff / (u2 * u2)
    return total


def find_witness_in_interval(V_all, n: int, t_lo: Fraction, t_hi: Fraction, max_den: int = 2000) -> Fraction:
    """Deterministic exact rational witness finder inside [t_lo, t_hi]."""
    L = t_hi - t_lo
    for D in (100, 500, max_den):
        for j in range(1, D):
            t = t_lo + Fraction(j, D) * L
            if is_lonely_exact(V_all, n, t):
                return t
    raise AssertionError("Failed to locate rational witness inside certified positive-measure interval")


# ---------------------------------------------------------------------------
# 6 Verification Checks
# ---------------------------------------------------------------------------

def check_1_exhaustive_composite_2n_plus_1():
    print("=== CHECK 1: Exhaustive Composite-(2n+1) Certification of Theorem 1 at H = p - 1 ===")
    # Also certify sole 4g+1 >= n exception (n=4, H=8) directly using discrete moduli
    n4_ok = 0
    for V in combinations(range(1, 9), 4):
        found = False
        for q in range(2, 16):
            for a in range(1, q):
                if math.gcd(a, q) == 1 and is_lonely_exact(V, 4, Fraction(a, q)):
                    found = True
                    break
            if found:
                break
        assert found, f"n=4 failed on {V}"
        n4_ok += 1
    assert n4_ok == 70
    print(f"  [n=4 exception closure] H=8 (2n): {n4_ok}/70 subsets certified (100%).")

    total_all = 0
    for n in (7, 10, 12, 13):
        p = prev_prime_int(2 * n + 1)
        g = (2 * n + 1 - p) // 2
        assert 4 * g + 1 < n
        H = p - 1
        counts = [0, 0, 0, 0]
        sample_witnesses = {}
        tot = 0
        for V in combinations(range(1, H + 1), n):
            tot += 1
            c = certify_theorem1_fast_case(V, n, p, g)
            assert c >= 0, f"Theorem 1 failed on n={n}, V={V}"
            counts[c] += 1
            if c not in sample_witnesses:
                cid, t_star = witness_theorem1_exact(V, n, p, g)
                assert cid == c
                sample_witnesses[c] = (V, t_star)
        assert sum(counts) == tot
        total_all += tot
        print(
            f"  [n={n:2d}, 2n+1={2*n+1}, p={p}, g={g}, H=p-1={H:2d}] "
            f"{tot:7d}/{tot:7d} (100%), C0..C3={counts}"
        )
        for c in range(4):
            V_ex, t_ex = sample_witnesses[c]
            d_ex = min_dist_exact(V_ex, t_ex)
            assert d_ex >= Fraction(1, n + 1)
            if n == 13:
                print(f"    sample Case {c}: t*={t_ex}, min_dist={d_ex} >= 1/{n+1}")
    assert total_all == 1188616
    print(f"  PASS: All {total_all:,} composite-(2n+1) subsets + 70 (n=4) certified with 0 failures.\n")


def check_2_prime_ceiling_breakpoints_and_dusart_stitch():
    print("=== CHECK 2: Exact Prime-Ceiling Breakpoints (n=1..200,000) & Rational Dusart Stitch ===")
    Nmax = 200000
    sieve = sieve_primes_up_to(2 * Nmax + 1)
    last_p = 2
    min_ratio = Fraction(10, 1)
    min_n = -1

    # Track last n strictly below each target rational ratio
    targets = [
        Fraction(22, 13),
        Fraction(17, 10),
        Fraction(18, 10),
        Fraction(19, 10),
        Fraction(195, 100),
        Fraction(199, 100),
        Fraction(1999, 1000),
    ]
    last_below = {t: 0 for t in targets}

    for n in range(1, Nmax + 1):
        if sieve[2 * n + 1]:
            last_p = 2 * n + 1
        elif sieve[2 * n]:
            last_p = 2 * n
        p = last_p
        g = (2 * n + 1 - p) // 2
        if n >= 5:
            assert 4 * g + 1 < n, f"4g+1 < n failed at n={n}"
            H = 2 * n if g == 0 else p - 1
            r = Fraction(H, n)
            if r < min_ratio:
                min_ratio = r
                min_n = n
            for t in targets:
                if r < t:
                    last_below[t] = n

    assert min_ratio == Fraction(22, 13) and min_n == 13
    assert last_below[Fraction(22, 13)] == 0
    assert last_below[Fraction(17, 10)] == 13
    assert last_below[Fraction(18, 10)] == 17
    assert last_below[Fraction(19, 10)] == 73
    assert last_below[Fraction(195, 100)] == 269
    assert last_below[Fraction(199, 100)] == 2810
    assert last_below[Fraction(1999, 1000)] == 78002

    # Pure-Fraction certification of Dusart (2010, Prop. 6.8) stitch:
    # For x >= 396738, prime in (x, x*(1 + 1/(25*ln^2(x)))].
    # First prove ln(396738) > 1289/100 by proving e^(1289/100) < 396738
    # via exact rational Taylor upper bound on e^(1289/1600)^16.
    y = Fraction(1289, 1600)
    term = Fraction(1)
    s = Fraction(1)
    for k in range(1, 20):
        term = term * y / k
        s += term
    # Remainder <= term * (y/20) / (1 - y/21) < 2 * term * y / 20
    rem_ub = 2 * term * y / 20
    e_y_ub = s + rem_ub
    e_1289_ub = e_y_ub ** 16
    assert e_1289_ub < 396738, "Failed rational proof of e^(12.89) < 396738"

    ln_lb = Fraction(1289, 100)
    eps_dusart_ub = Fraction(1) / (25 * ln_lb * ln_lb)
    # For 2n+1 >= 396738 * (1 + eps_dusart_ub), x = (2n+1)/(1 + eps_dusart_ub) >= 396738
    x0 = Fraction(396738)
    rhs_2n1 = x0 * (1 + eps_dusart_ub)
    n_stitch = math.ceil((rhs_2n1 - 1) / 2)
    assert n_stitch <= 198418 <= Nmax
    # Verify (p - 1)/n > 1999/1000 for all n >= n_stitch
    # Since p > (2n+1)/(1 + eps_dusart_ub), p - 1 > (2n+1)/(1 + eps_dusart_ub) - 1
    # Check at n = n_stitch (and monotone increasing in n):
    ratio_dusart_lb = (Fraction(2 * n_stitch + 1) / (1 + eps_dusart_ub) - 1) / n_stitch
    assert ratio_dusart_lb > Fraction(19995, 10000) > Fraction(1999, 1000)

    print(f"  Global min (p-1)/n for ALL n >= 5 (and all n >= 1 via n=4): {min_ratio} (at n={min_n})")
    for t in targets:
        print(f"    max V <= {str(t):>9s}*n holds for ALL n >= {last_below[t] + 1:6d}")
    print(f"  Exact rational Dusart stitch: e^(12.89) < 396738 certified; n_stitch = {n_stitch} <= {Nmax}")
    print(f"  Certified asymptotic ratio at n >= {n_stitch}: > {float(ratio_dusart_lb):.6f}*n > 1.999n")
    print("  PASS: All-n effective prime-ceiling ladder certified with zero overlap gap.\n")


def check_3_high_n_adversarial_stress_tests():
    print("=== CHECK 3: High-n Adversarial Stress Tests (n = 62, 269, 1100; g = 6, 8, 11) ===")
    for n, p, g in [(62, 113, 6), (269, 523, 8), (1100, 2179, 11)]:
        assert is_prime_int(p) and p == prev_prime_int(2 * n + 1)
        assert 2 * n + 1 - p == 2 * g and 4 * g + 1 < n
        H = p - 1

        # (A) Adversarial Case 2 at r = 2g + 1 with EXACT ZERO SLACK (v = p - r = 2(n+1-r)!)
        r_top = 2 * g + 1
        # Keep 1, all {n+1-g..n+1}, all odd < r_top, omit r_top, include 2*r_top and p - r_top,
        # and make sure every q in [2..n+1] has a multiple!
        V_c2 = set(range(1, n + 2))
        V_c2.remove(r_top)
        V_c2.add(p - r_top)  # exact zero-slack runner!
        # Also replace r_top's slot carefully: |V_c2| currently n+1; remove one element whose double <= H
        # Wait: removing (n - g) keeps 2*(n-g) = 2n - 2g = H in V_c2 if we add H? Simpler:
        # start from {1..n+1} \ {r_top, n - g} U {p - r_top} -> size n!
        # Ensure 2*(n-g) = H is NOT needed? Wait: if n-g removed and 2*(n-g) not in V, Case 1 triggers at q=n-g!
        # So remove {r_top, n - 2g} and add {p - r_top} -> wait size n?
        # Let's build cleanly: start with {1..n} (size n), remove r_top, add p - r_top (size n, all <= H).
        # Wait: n+1 isn't in {1..n}! So add n+1, remove r_top and one element q0 with 2*q0 <= H (and add 2*q0? No, size n).
        # Cleanest: start with {1..n+1} (size n+1). Delete r_top and delete q0 = n - g (so size n-1),
        # wait we need q0 to have a multiple! So include 2*q0 = 2n - 2g = H (size n) AND p - r_top (size n+1)
        # -> delete one more element q1 whose double is ALREADY in set or add 2*q1:
        # Actually, take S = {1..n+1} \ {r_top} (size n). Wait: S has n+1 in it, 1 in it, every q in [2..n+1] has a multiple
        # (since 2*r_top <= n for all three n=62,269,1100!), and r_top is missing!
        # Now swap one non-critical element u in [2g+2, n-2g-1] (with 2*u <= n+1, e.g. u = 2g+2) out for p - r_top!
        u_swap = 2 * g + 2
        assert 2 * u_swap <= n + 1 and u_swap != r_top
        V_c2 = (set(range(1, n + 2)) - {r_top, u_swap}) | {p - r_top}
        assert len(V_c2) == n and max(V_c2) <= H
        cid2, t2 = witness_theorem1_exact(sorted(V_c2), n, p, g)
        assert cid2 == 2, f"Expected Case 2 at n={n}, got {cid2}"
        # Verify exact zero slack: min_dist == 1/(n+1)
        d2 = min_dist_exact(sorted(V_c2), t2)
        assert d2 == Fraction(1, n + 1), f"Expected exact zero slack 1/{n+1}, got {d2}"

        # (B) Adversarial Case 2 at COMPOSITE odd r = 15 (for n=269, 1100 where 15 <= 2g+1)
        if 15 <= 2 * g + 1:
            V_c2_comp = (set(range(1, n + 2)) - {15, u_swap}) | {p - 15}
            cid_comp, t_comp = witness_theorem1_exact(sorted(V_c2_comp), n, p, g)
            assert cid_comp == 2
            assert min_dist_exact(sorted(V_c2_comp), t_comp) >= Fraction(1, n + 1)

        # (C) Adversarial Case 3 (defeats Cases 0, 1, 2; forces Hole-to-Double Pairing mod p!)
        # Keep 1, all odd in [1..2g+1], all [n+1-g..n+1], AND replace ALL g+1 elements
        # q in [n-2g..n-g] with their doubles 2*q in [2n-4g..2n-2g]!
        # Wait: {1..n+1} has size n+1. We remove {n-2g..n-g} (g+1 elements) and add {2*(n-2g)..2*(n-g)} (g+1 elements),
        # and remove one extra element u_swap = 2g+2 (whose double 2*u_swap <= n+1 stays in V!) so size = n!
        holes = set(range(n - 2 * g, n - g + 1))
        doubles = {2 * q for q in holes}
        V_c3 = (set(range(1, n + 2)) - holes - {u_swap}) | doubles
        assert len(V_c3) == n and max(V_c3) == H
        cid3, t3 = witness_theorem1_exact(sorted(V_c3), n, p, g)
        assert cid3 == 3, f"Expected Case 3 at n={n}, got {cid3}"
        d3 = min_dist_exact(sorted(V_c3), t3)
        assert d3 >= Fraction(2, p) > Fraction(1, n + 1)

        print(
            f"  [n={n:4d}, p={p:4d}, g={g:2d}, H={H:4d}] "
            f"Case 2 (r={r_top}, zero-slack): d={d2}; "
            f"Case 3 (all {g+1} holes->doubles): t*={t3}, d={d3} >= 2/{p}"
        )
    print("  PASS: All high-n composite-(2n+1) adversarial instances certified.\n")


def check_4_universal_safe_interval_floor():
    print("=== CHECK 4: Theorem 2A — Universal Safe-Interval Floor Across All 4 Cases (k >= 1) ===")
    cases_tested = 0
    for n, p, g in [(62, 113, 6), (100, 199, 1), (269, 523, 8)]:
        H = p - 1
        L_floor = Fraction(1, p * H * (n + 1))

        # Construct 4 distinct adversarial cores V_core subset {1..H} of size n - k:
        # 1) Case 0 (k=1, omit 1)
        V0 = list(range(2, n + 1))
        lbl0, lo0, hi0 = extract_safe_interval_core(V0, n, p, g)
        assert hi0 - lo0 >= L_floor

        # 2) Case 1 (k=1, keep 1, omit q = n-g and its double H)
        V1 = sorted((set(range(1, n + 1)) - {n - g}))
        lbl1, lo1, hi1 = extract_safe_interval_core(V1, n, p, g)
        assert hi1 - lo1 >= L_floor

        # 3) Case 2 (k=1, g>=2: omit odd r = 2g-1 (or 15 at n=269) and include p - r!)
        if g >= 2:
            r_test = 15 if 15 <= 2 * g - 1 else 2 * g - 1
            u1, u2 = 2 * g + 2, 2 * g + 3
            V2 = sorted((set(range(1, n + 1)) - {r_test, u1}) | {p - r_test})
            lbl2, lo2, hi2 = extract_safe_interval_core(V2, n, p, g)
            assert hi2 - lo2 >= L_floor
            cases_tested += 1
        else:
            lbl2, lo2, hi2 = ("(g=1 vacuous)", Fraction(0), Fraction(1))

        # 4) Case 3 Hole-to-Double with k = 1 <= g (all holes in [n-2g+1..n-g] replaced by doubles!)
        holes = set(range(n - 2 * g + 1, n - g + 1))
        doubles = {2 * q for q in holes}
        u1 = 2 * g + 2
        V3 = sorted((set(range(1, n + 1)) - holes - {u1}) | doubles)
        assert len(V3) == n - 1
        lbl3, lo3, hi3 = extract_safe_interval_core(V3, n, p, g)
        assert hi3 - lo3 >= L_floor

        # 5) Case 3 Direct with k = max(g + 1, n // 3)
        k_big = max(g + 1, n // 3)
        V4 = list(range(1, n - k_big + 1))
        lbl4, lo4, hi4 = extract_safe_interval_core(V4, n, p, g)
        assert hi4 - lo4 >= L_floor

        cases_tested += 4
        print(
            f"  [n={n:3d}, p={p:3d}, g={g}] floor={float(L_floor):.2e} | "
            f"{lbl0}:{float(hi0-lo0):.2e}, {lbl1}:{float(hi1-lo1):.2e}, "
            f"{lbl2}:{float(hi2-lo2):.2e}, {lbl3}:{float(hi3-lo3):.2e}, {lbl4}:{float(hi4-lo4):.2e}"
        )
    print(f"  PASS: {cases_tested}/{cases_tested} adversarial cores certified with |I| >= 1/(p(p-1)(n+1)).\n")


def check_5_unbounded_tail_positive_measure():
    print("=== CHECK 5: Theorem 2B — Unbounded-Tail Semi-Bounded Full LRC up to 10^50 ===")
    benchmarks = [
        # (label, n, k, tail_scheme, deg, mode)
        ("n=62 (k=4<=g=6 Hole-Double core + 10^50 tail)", 62, 4, "B2", 2, "hole_double"),
        ("n=62 (45% unbounded tail, non-Wills top-heavy core)", 62, 28, "B2", 2, "top_heavy"),
        ("n=100 (45% unbounded tail, composite-gap core)", 100, 45, "B2", 2, "top_heavy"),
        ("n=100 (49% unbounded tail, cubic B4 peeling)", 100, 49, "B4", 4, "top_heavy"),
        ("n=200 (45% unbounded tail, up to 10^50)", 200, 90, "B2", 2, "top_heavy"),
        ("n=200 (49% unbounded tail, cubic B4 up to 10^50)", 200, 98, "B4", 4, "top_heavy"),
    ]
    for label, n, k, tag, deg, mode in benchmarks:
        p = prev_prime_int(2 * n + 1)
        g = (2 * n + 1 - p) // 2
        H = p - 1
        core_size = n - k
        if mode == "hole_double":
            # Force Case3-HoleDoublePair with k <= g (defeats Cases 0, 1, 2!)
            holes = set(range(n - 2 * g + 1, n - g + 1))
            doubles = {2 * q for q in holes}
            # Remove k extra elements u in [2g+2..2g+1+k] whose doubles stay <= n
            extras = set(range(2 * g + 2, 2 * g + 2 + k))
            V_core = sorted((set(range(1, n + 1)) - holes - extras) | doubles)
        else:
            # Top-heavy scattered core nowhere near {1..n} or {2..2n}
            V_core = sorted({1} | set(range(H - core_size + 2, H + 1)))
        assert len(V_core) == core_size and max(V_core) <= H

        lbl, t_lo, t_hi = extract_safe_interval_core(V_core, n, p, g)
        if mode == "hole_double":
            assert lbl == "Case3-HoleDoublePair", f"Expected HoleDoublePair, got {lbl}"
        L = t_hi - t_lo
        assert L >= Fraction(1, p * H * (n + 1))

        # Construct arbitrary unbounded tail V_tail of size k, including multiples of p and n+1,
        # and speeds scaling up to 10^50!
        M_base = math.ceil(Fraction(5, 1) / L)  # u_0 >= 5
        V_tail = []
        for j in range(k):
            if j == k - 1:
                v = 10**50 + 7
            elif j == k - 2 and k >= 2:
                v = (10**40 // (n + 1)) * (n + 1)
            elif j == k - 3 and k >= 3:
                v = (10**30 // p) * p
            else:
                v = M_base + j * (p + 1) + (j % 3)
            V_tail.append(v)
        V_tail = sorted(set(V_tail))
        assert len(V_tail) == k and min(V_tail) > H

        if deg == 2:
            eb = b2_tail_bound_exact(V_tail, n, L)
            g_lb = (Fraction(1) - eb) * L / 2
        else:
            eb = b4_tail_bound_exact(V_tail, n, L)
            g_lb = (Fraction(1) - eb) * Fraction(3, 8) * L

        assert eb < 1, f"Expected E[M_tail] < 1, got {float(eb)}"
        assert g_lb > 0

        V_all = sorted(V_core + V_tail)
        assert len(V_all) == n
        t_star = find_witness_in_interval(V_all, n, t_lo, t_hi)
        assert t_lo <= t_star <= t_hi
        d_star = min_dist_exact(V_all, t_star)
        assert d_star >= Fraction(1, n + 1)
        print(
            f"  [{label}]\n"
            f"    core={lbl}, |I|={float(L):.2e}, {tag}_bound={float(eb):.4f} < 1, "
            f"g(V)>={float(g_lb):.2e}, max(V)=10^50+7, witness ok (min_dist >= 1/{n+1})"
        )
    print("  PASS: All 6 semi-bounded + unbounded-tail (up to 10^50) benchmarks certified.\n")


def check_6_honest_sharpness_boundaries():
    print("=== CHECK 6: Honest Exact Sharpness Boundaries (H = p, Zero-Slack r=2g+1, n=4) ===")
    # 6A: H = p boundary at n = 7 (p = 13, g = 1)
    n, p, g = 7, 13, 1
    survivors = []
    for V in combinations(range(1, p + 1), n):
        if certify_theorem1_fast_case(V, n, p, g) < 0:
            survivors.append(V)
    assert len(survivors) == 15
    assert all(p in V for V in survivors)
    c2_break = [V for V in survivors if 3 not in V]
    c3_break = [V for V in survivors if 3 in V]
    assert len(c2_break) == 11 and len(c3_break) == 4
    # Verify every survivor is still certified by discrete Ramanujan q <= 19
    for V in survivors:
        found_q = None
        for q in range(2, 25):
            for a in range(1, q):
                if math.gcd(a, q) == 1 and is_lonely_exact(V, n, Fraction(a, q)):
                    found_q = (a, q)
                    break
            if found_q:
                break
        assert found_q is not None
    print(f"  [6A: H = p boundary at n=7, p=13] Exactly {len(survivors)}/1716 subsets defeat 4-case Thm 1:")
    print(f"       100% contain p=13 ({len(c2_break)} break Case 2 via v=p, {len(c3_break)} break Case 3 via p|v).")
    print(f"       First Case-3 survivor: {c3_break[0]} (showing H = p-1 is sharp to +-1).")

    # 6B: Exact zero-slack equality at r = 2g + 1, v = p - r = 2(n + 1 - r)
    n, p, g = 13, 23, 2
    r = 2 * g + 1
    v_edge = p - r
    assert v_edge == 2 * (n + 1 - r)
    lhs = Fraction(r - 1, r) + Fraction(v_edge, 2 * r * (n + 1))
    rhs = Fraction(n, n + 1)
    assert lhs == rhs
    print(f"  [6B: Zero-slack at n=13, p=23, g=2, r=5, v=p-r=18] LHS = {lhs} == 1 - 1/14 = {rhs} (0 slack).")

    # 6C: Sole exception n = 4 to 4g + 1 < n
    p4 = prev_prime_int(9)
    g4 = (9 - p4) // 2
    assert p4 == 7 and g4 == 1 and 4 * g4 + 1 == 5 > 4
    assert 2 * g4 + 1 == 3 > 2 == 4 - 2 * g4
    print(f"  [6C: Sole exception n=4] p=7, g=1 gives 4g+1=5 > 4 (2g+1=3 > n-2g=2); closed directly in Check 1.")
    print("  PASS: All 3 exact boundaries reproduced cleanly.\n")


def main():
    t0 = time.time()
    check_1_exhaustive_composite_2n_plus_1()
    check_2_prime_ceiling_breakpoints_and_dusart_stitch()
    check_3_high_n_adversarial_stress_tests()
    check_4_universal_safe_interval_floor()
    check_5_unbounded_tail_positive_measure()
    check_6_honest_sharpness_boundaries()
    elapsed = time.time() - t0
    print(f"ALL 6/6 CHECKS PASSED (100% pure int/Fraction, {elapsed:.2f}s).")


if __name__ == "__main__":
    main()
