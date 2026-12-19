r"""Exact pure-int/Fraction verification for PR #119:
Universal S0-Omitted Primorial Crossing & All-n Medium-Prime Density Floor
+ Primorial Fibre-Minimum Projection on G_{P_r} x (Z/ell Z)^*
+ Prime-Extended Multi-Modulus Exhaustion Cost & Honest Uniform-Flatness Frontier.

All assertions use exact Python int / Fraction arithmetic (zero floating-point trust).
Run with: python3 -B -W error check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py
"""

from fractions import Fraction
from math import gcd
import time


# ---------------------------------------------------------------------------
# Pure-integer number theory helpers
# ---------------------------------------------------------------------------

def primes_up_to(limit: int) -> list[int]:
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    i = 2
    while i * i <= limit:
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
        i += 1
    return [p for p, ok in enumerate(sieve) if ok]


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


def euler_phi(m: int) -> int:
    res = m
    x = m
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res = res // p * (p - 1)
        p += 1
    if x > 1:
        res = res // x * (x - 1)
    return res


def prime_factors(m: int) -> list[int]:
    facs: list[int] = []
    x = m
    p = 2
    while p * p <= x:
        if x % p == 0:
            facs.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        facs.append(x)
    return facs


def psi_smooth(x: int, allowed_primes: list[int]) -> int:
    """Exact count of 1 <= u <= x whose prime factors all lie in allowed_primes."""
    if x < 1:
        return 0
    nums = [1]
    for p in allowed_primes:
        nxt: list[int] = []
        for u in nums:
            v = u
            while v <= x:
                nxt.append(v)
                v *= p
        nums = nxt
    return len(nums)


def brute_hits_Rq(v: int, q: int, n: int) -> int:
    """Exact brute-force count of a in (Z/qZ)^* with ||v*a/q|| < 1/(n+1)."""
    cnt = 0
    for a in range(1, q):
        if gcd(a, q) != 1:
            continue
        r = (v * a) % q
        d = r if r <= q - r else q - r
        if d * (n + 1) < q:
            cnt += 1
    return cnt


def is_lonely_rational(V: list[int], a: int, q: int, n: int) -> bool:
    """Exact integer verification that ||v*a/q|| >= 1/(n+1) for every v in V."""
    for v in V:
        r = (v * a) % q
        d = r if r <= q - r else q - r
        if d * (n + 1) < q:
            return False
    return True


def h_fibre_formula(v: int, x: int, P: int, p_next: int, n: int, ell: int | None = None) -> int:
    """Exact ell-blind fibre hit count h_{P,ell}(v; x) (if ell given) or
    universal ell-independent upper envelope h_P(v; x) (if ell is None).
    Assumes P = P_{r0, r} >= p_next, ell >= p_next prime (when given), P*ell <= p_next*(n+1),
    and P*ell does not divide v.
    """
    g0 = gcd(v, P)
    if g0 >= p_next:
        return 0
    Pp = P // g0
    if ell is None:
        B = (p_next - 1) // g0
    else:
        if v % ell == 0:
            return 0
        B = (Pp * ell - 1) // (n + 1)
    if B <= 0:
        return 0
    rx = ((v // g0) * x) % Pp
    rneg = Pp - rx
    c1 = 0 if B < rx else 1 + (B - rx) // Pp
    c2 = 0 if B < rneg else 1 + (B - rneg) // Pp
    return c1 + c2


def brute_fibre_hits(v: int, x: int, P: int, ell: int, n: int) -> int:
    """Exact brute-force count of a in F_ell(x) = {a in G_{P*ell} : a == x mod P}
    hit by runner v at threshold 1/(n+1).
    """
    q = P * ell
    cnt = 0
    for k in range(ell):
        a = x + k * P
        if a % ell == 0:
            continue
        r = (v * a) % q
        d = r if r <= q - r else q - r
        if d * (n + 1) < q:
            cnt += 1
    return cnt


def fibre_witnesses(V: list[int], x: int, P: int, ell: int, n: int) -> list[int]:
    """Return all exact lonely witness numerators a in F_ell(x) for V at modulus P*ell."""
    q = P * ell
    wits: list[int] = []
    for k in range(ell):
        a = x + k * P
        if a % ell == 0:
            continue
        if is_lonely_rational(V, a, q, n):
            wits.append(a)
    return wits


# ---------------------------------------------------------------------------
# Check 1: Theorem 1(1) — S0-Omitted Hit Caps, Squarefree Sharpening, & Zero-Hit Law
# ---------------------------------------------------------------------------

def check_1_s0_omitted_hit_caps() -> None:
    print("=== Check 1: Theorem 1(1) S0-Omitted Hit Caps & Zero-Hit Law ===")
    # Test configs: (label, S0, P_r0_r, m, p_next, n) with q = P_r0_r * m <= p_next*(n+1)
    configs = [
        ("P_{1,4}=105 (omit {2})", [2], 3 * 5 * 7, 1, 11, 12),
        ("P_{2,5}=385 (omit {2,3})", [2, 3], 5 * 7 * 11, 1, 13, 30),
        ("P_{1,5}=1155 (omit {2})", [2], 3 * 5 * 7 * 11, 1, 13, 90),
        ("P_{0,4}*13=2730 (prime ext)", [], 2 * 3 * 5 * 7, 13, 11, 250),
        ("P_{1,4}*13=1365 (S0+ext)", [2], 3 * 5 * 7, 13, 11, 125),
        ("P_{1,3}*11=165 (S0+ext)", [2], 3 * 5, 11, 7, 24),
    ]
    total_divisors_checked = 0
    for label, S0, P_base, m, p_next, n in configs:
        q = P_base * m
        assert q <= p_next * (n + 1), f"Need q <= p_next*(n+1) for {label}"
        psi_bound = 2 * psi_smooth(p_next - 1, S0)
        # Enumerate every proper divisor g | q
        divs = [g for g in range(1, q) if q % g == 0]
        # Also test runners with large powers of S0 primes coprime to q (g=1)
        s0_prod = 1
        for p in S0:
            s0_prod *= p ** 5
        assert gcd(s0_prod, q) == 1
        h_s0_pow = brute_hits_Rq(s0_prod, q, n)
        h_one = brute_hits_Rq(1, q, n)
        assert h_s0_pow == h_one <= psi_bound, (h_s0_pow, h_one, psi_bound)

        for g in divs:
            total_divisors_checked += 1
            h = brute_hits_Rq(g, q, n)
            if g == 1:
                assert h <= psi_bound, (label, g, h, psi_bound)
            elif g < p_next:
                # Universal bound 2*(p_next - 1)
                assert h <= 2 * (p_next - 1), (label, g, h)
                # Squarefree sharpened S0-omitted bound (all configs above have squarefree q)
                allowed = sorted(set(S0) | set(prime_factors(g)))
                sf_cap = 2 * euler_phi(g) * psi_smooth((p_next - 1) // g, allowed)
                assert h <= sf_cap <= 2 * (p_next - 1), (label, g, h, sf_cap)
            else:
                assert h == 0, f"Expected 0 hits for g={g} >= p_next={p_next} in {label}, got {h}"

            # If m > 1 and P^-(m) >= p_next and m | g and P_base does not divide g:
            if m > 1 and min(prime_factors(m)) >= p_next and g % m == 0 and g % P_base != 0:
                assert h == 0, (label, g, h)
                # Also verify when n >= P_base - 1 directly
                if n >= P_base - 1:
                    assert h == 0

        print(
            f"  {label}: q={q}, n={n}, p_next={p_next}, "
            f"H_q(1)={h_one} <= 2*Psi({p_next-1},{S0})={psi_bound}, "
            f"proper divisors checked={len(divs)} [EXACT]"
        )

    # Extra check: non-squarefree m = p_{r+1}^2 with P^-(m) >= p_{r+1} (all g with gcd(v, P_base)=1, gcd(v, m)>1 give 0 hits!)
    P_ns = 3 * 5  # P_{1,3} = 15, p_4 = 7
    m_ns = 7 * 7  # 49, P^-(m) = 7 = p_4
    q_ns = P_ns * m_ns  # 735
    n_ns = 105  # 7 * 106 = 742 >= 735
    assert q_ns <= 7 * (n_ns + 1)
    assert brute_hits_Rq(7, q_ns, n_ns) == 0
    assert brute_hits_Rq(49, q_ns, n_ns) == 0
    assert brute_hits_Rq(2 ** 9 * 7, q_ns, n_ns) == 0
    assert brute_hits_Rq(2 ** 9, q_ns, n_ns) <= 2 * psi_smooth(6, [2])
    print(
        f"  Non-squarefree m=p_4^2=49, q=735, n=105: "
        f"H_q(2^9)={brute_hits_Rq(2**9, q_ns, n_ns)} <= 6, "
        f"H_q(2^9*7)=0, H_q(49)=0 [EXACT]"
    )
    print(f"  Check 1 PASSED ({total_divisors_checked} proper divisors verified against brute force).")


# ---------------------------------------------------------------------------
# Check 2: Theorem 1(2)-(3) — Exact Crossing Table, Bertrand All-n Thresholds, & Floors
# ---------------------------------------------------------------------------

def check_2_crossings_bertrand_and_floors() -> None:
    print("=== Check 2: Exact Crossing Table r*(0..3), Bertrand r_bert(0..3), & Peak Floors ===")
    P = primes_up_to(5000)
    expected_cross = {0: (4, 7, 11), 1: (12, 37, 41), 2: (30, 113, 127), 3: (62, 293, 307)}
    expected_bert = {0: (9, 23, 29), 1: (30, 113, 127), 2: (91, 467, 479), 3: (205, 1259, 1277)}
    # Verified lower bounds (exact Fraction thresholds) for peak density floors in r <= 499
    expected_floor_lb = {
        0: (16, Fraction(528, 10000)),   # 5.2887%
        1: (94, Fraction(732, 10000)),   # 7.3221%
        2: (376, Fraction(894, 10000)),  # 8.9474%
        3: (499, Fraction(958, 10000)),  # 9.5823%
    }

    for r0 in range(4):
        S0 = P[:r0]
        phi_ratio = Fraction(1)
        first_cross = None
        first_bert = None
        best_floor = Fraction(0)
        best_r = None
        best_stats = None

        for r in range(r0 + 1, 500):
            pr = P[r - 1]
            pr1 = P[r]
            phi_ratio *= Fraction(pr - 1, pr)
            two_C = pr1 * phi_ratio
            two_psi = 2 * psi_smooth(pr1 - 1, S0)

            if two_C > two_psi:
                if first_cross is None:
                    first_cross = (r, pr, pr1, two_C, two_psi)
                floor_frac = (two_C - two_psi) / (2 * (pr1 - 1) - two_psi)
                if floor_frac > best_floor:
                    best_floor = floor_frac
                    best_r = r
                    best_stats = (pr, pr1, two_C, two_psi)
            else:
                # Before crossing, confirm strictly <=
                if first_cross is None:
                    assert two_C <= two_psi

            bert_lhs = Fraction(1, 2) * Fraction(pr1 - 1, pr1) * two_C
            if first_bert is None and bert_lhs > two_psi:
                first_bert = (r, pr, pr1, bert_lhs, two_psi)

        assert first_cross is not None
        assert first_bert is not None
        assert best_r is not None and best_stats is not None

        assert first_cross[:3] == expected_cross[r0], (r0, first_cross[:3], expected_cross[r0])
        assert first_bert[:3] == expected_bert[r0], (r0, first_bert[:3], expected_bert[r0])
        exp_best_r, exp_lb = expected_floor_lb[r0]
        assert best_r == exp_best_r, (r0, best_r, exp_best_r)
        assert best_floor > exp_lb, (r0, best_floor, exp_lb)

        pct_num = (best_floor * 10000).numerator // (best_floor * 10000).denominator
        print(
            f"  r0={r0} S0={S0}: r*={first_cross[0]} (p_r={first_cross[1]}, p_{{r+1}}={first_cross[2]}), "
            f"r_bert={first_bert[0]} (p_r={first_bert[1]}, p_{{r+1}}={first_bert[2]}), "
            f"best_r<=499={best_r} (p_r={best_stats[0]}), floor={pct_num/100:.2f}% [EXACT]"
        )

    print("  Check 2 PASSED (all crossings, Bertrand thresholds, and exact Fraction floors verified).")


# ---------------------------------------------------------------------------
# Check 3: Theorem 1(3A)-(3B) — Zero-Escape Closure of 2-Power + 10^50 g=2 Slivers
# ---------------------------------------------------------------------------

def check_3_zero_escape_odd_primorial_closure() -> None:
    print("=== Check 3: Odd Primorial P_{1,12} Zero-Escape Closure & Concrete R_210 Witness ===")
    # (A) Exact integer verification for r0=1, r=12 (odd primorial 3*5*...*37)
    odd_primes_12 = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    P_1_12 = 1
    phi_1_12 = 1
    for p in odd_primes_12:
        P_1_12 *= p
        phi_1_12 *= (p - 1)
    assert P_1_12 == 3_710_369_067_405
    assert phi_1_12 == 1_103_619_686_400
    p_13 = 41
    two_psi = 2 * psi_smooth(p_13 - 1, [2])
    assert two_psi == 12  # 2-smooth numbers <= 40: 1,2,4,8,16,32 (6 of them -> 2*6 = 12)

    # Exact n-window where q = P_{1,12} <= 41*(n+1) AND phi(q) > 12*n simultaneously:
    n_min = (P_1_12 + p_13 - 1) // p_13 - 1
    n_max = (phi_1_12 - 1) // two_psi
    assert P_1_12 <= p_13 * (n_min + 1)
    assert P_1_12 > p_13 * n_min
    assert phi_1_12 > two_psi * n_min
    assert phi_1_12 > two_psi * n_max
    assert phi_1_12 <= two_psi * (n_max + 1)
    surplus_at_nmin = phi_1_12 - two_psi * n_min
    window_width = n_max - n_min + 1
    assert n_min == 90_496_806_522
    assert n_max == 91_968_307_199
    assert surplus_at_nmin == 17_658_008_136
    assert window_width == 1_471_500_678
    print(
        f"  P_{{1,12}} = {P_1_12}, phi = {phi_1_12}, 2*Psi(40,2) = {two_psi}: "
        f"exact zero-escape window n in [{n_min}, {n_max}] (width {window_width}, "
        f"surplus at n_min = {surplus_at_nmin} witnesses) [EXACT]"
    )

    # (B) Exact Bertrand all-n >= 2*P_{1,30} - 1 closure for r0=1, r=30 (omit {2}, avoid odd primes <= 113)
    P_list = primes_up_to(200)
    odd_primes_30 = P_list[1:30]  # 3..113 (29 primes)
    assert odd_primes_30[0] == 3 and odd_primes_30[-1] == 113 and len(odd_primes_30) == 29
    p_31 = P_list[30]
    assert p_31 == 127
    P_1_30 = 1
    phi_1_30 = 1
    for p in odd_primes_30:
        P_1_30 *= p
        phi_1_30 *= (p - 1)
    two_psi_30 = 2 * psi_smooth(p_31 - 1, [2])
    assert two_psi_30 == 14  # 1,2,4,8,16,32,64 -> 7 -> 2*7=14
    bert_factor = Fraction(phi_1_30, P_1_30) * Fraction(p_31 - 1, 2)
    assert bert_factor > two_psi_30
    print(
        f"  Bertrand all-n closure P_{{1,30}} (digits={len(str(P_1_30))}, p_30=113, p_31=127): "
        f"(1/2)(1-1/127)*2C = {bert_factor.numerator // bert_factor.denominator}."
        f"{((bert_factor.numerator % bert_factor.denominator) * 10000) // bert_factor.denominator:04d} "
        f"> 2*Psi(126,2) = {two_psi_30} [EXACT]"
    )

    # (C) Concrete 10^50 brute-force witness certification on P_{0,4} = 210 at n = 20
    q210 = 210
    n20 = 20
    assert q210 <= 11 * (n20 + 1)
    assert euler_phi(q210) == 48 > 2 * n20
    big_p = next_primes(10 ** 50 + 1000, n20)
    assert all(gcd(v, q210) == 1 for v in big_p)
    wits210 = [a for a in range(1, q210) if gcd(a, q210) == 1 and is_lonely_rational(big_p, a, q210, n20)]
    assert len(wits210) >= 48 - 2 * n20  # >= 8 guaranteed unconditionally
    print(
        f"  Concrete 10^50 {{2,3,5,7}}-free set (n=20, q=210): "
        f"{len(wits210)} exact lonely witnesses >= guaranteed {48 - 2 * n20} [EXACT]"
    )
    print("  Check 3 PASSED.")


# ---------------------------------------------------------------------------
# Check 4: Theorem 2 — Exact Formula Verification & Fibre-Minimum Projection Beating Union
# ---------------------------------------------------------------------------

def check_4_fibre_min_projection(big_p: list[int]) -> None:
    print("=== Check 4: Theorem 2 Exact Fibre Identity & Fibre-Minimum Projection ===")
    # Part A: Brute-force verification of exact fibre-hit identity on G_{P*ell}
    pair_tests = [
        (30, 7, 11, 50),    # P_3 = 30, p_4 = 7, ell = 11, q = 330 <= 7*51 = 357
        (210, 11, 13, 250), # P_4 = 210, p_5 = 11, ell = 13, q = 2730 <= 11*251 = 2761
        (105, 11, 13, 125), # P_{1,4} = 105 (S0={2}), p_5 = 11, ell = 13, q = 1365 <= 11*126 = 1386
    ]
    total_fibre_checks = 0
    for P, p_next, ell, n in pair_tests:
        assert P >= p_next and ell >= p_next and P * ell <= p_next * (n + 1)
        G_P = [x for x in range(1, P) if gcd(x, P) == 1]
        # Test a diverse set of speeds: every proper divisor of P, multiples of ell, and 10^20-scaled multiples
        test_vs: list[int] = []
        for g0 in range(1, P + 1):
            if P % g0 == 0:
                mult = 10 ** 20 + 7
                while gcd(mult, P * ell) != 1:
                    mult += 2
                test_vs.append(g0 * mult)
                if g0 < P:
                    test_vs.append(g0 * ell)  # ell | v, P does not divide v -> 0 hits!
        for v in test_vs:
            assert v % (P * ell) != 0
            for x in G_P:
                exact_bf = brute_fibre_hits(v, x, P, ell, n)
                exact_fm = h_fibre_formula(v, x, P, p_next, n, ell=ell)
                env_fm = h_fibre_formula(v, x, P, p_next, n, ell=None)
                assert exact_bf == exact_fm, (P, ell, n, v, x, exact_bf, exact_fm)
                assert exact_bf <= env_fm, (P, ell, n, v, x, exact_bf, env_fm)
                total_fibre_checks += 1
    print(f"  Part A: {total_fibre_checks} (v, x) fibre-hit checks matched brute force with 0 discrepancies [EXACT]")

    # Part B: Concrete 10^50 skewed Boss #2 (n=1000, P_4=210) where raw union FAILS 3.53x
    # yet H_min(V; 210) = 22 certifies ALL SIX primes ell in {29,31,37,41,43,47} with ZERO mod-ell knowledge!
    P = 210
    p_next = 11
    n = 1000
    G_P = [x for x in range(1, P) if gcd(x, P) == 1]
    assert len(G_P) == 48

    V4: list[int] = []
    idx = 0
    for g0, cnt in [(7, 200), (5, 250), (3, 250), (2, 200), (1, 100)]:
        added = 0
        while added < cnt:
            p = big_p[idx]
            idx += 1
            v = g0 * p
            if h_fibre_formula(v, 1, P, p_next, n, ell=None) == 0 or added % 5 == 0:
                V4.append(v)
                added += 1
    assert len(V4) == n and len(set(V4)) == n

    loads = {x: sum(h_fibre_formula(v, x, P, p_next, n, ell=None) for v in V4) for x in G_P}
    raw_union = sum(loads.values())
    x_star = min(G_P, key=lambda x: loads[x])
    H_min = loads[x_star]
    phi_9870 = 48 * 46  # 2208
    assert raw_union == 7800 > phi_9870
    assert H_min == 22 and x_star == 1

    # Verify band of certified primes ell in [H_min + 2, floor(11*1001/210)] = [24, 52]
    max_ell = (p_next * (n + 1)) // P
    assert max_ell == 52
    cert_primes = [ell for ell in primes_up_to(max_ell) if ell >= H_min + 2]
    assert cert_primes == [29, 31, 37, 41, 43, 47]
    for ell in cert_primes:
        assert all(v % (P * ell) != 0 for v in V4)
        wits = fibre_witnesses(V4, x_star, P, ell, n)
        guaranteed = (ell - 1) - H_min
        assert len(wits) >= guaranteed > 0, (ell, len(wits), guaranteed)
        assert is_lonely_rational(V4, wits[0], P * ell, n)

    wits_47 = fibre_witnesses(V4, x_star, P, 47, n)
    wits_43 = fibre_witnesses(V4, x_star, P, 43, n)
    print(
        f"  Part B (10^50 n=1000 skewed Boss #2): raw union = {raw_union} > phi(9870) = {phi_9870} "
        f"(FAILS {Fraction(raw_union, phi_9870).numerator}/{Fraction(raw_union, phi_9870).denominator} ~ 3.53x), "
        f"yet H_min = {H_min} at x*={x_star} certifies ALL 6 primes {cert_primes} simultaneously "
        f"(F_47: {len(wits_47)} >= 24, F_43: {len(wits_43)} >= 20 exact witnesses) [EXACT]"
    )
    print("  Check 4 PASSED.")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3 — Multi-Prime Dodge Height Floor & 48x Fibre-Restricted Oracle
# ---------------------------------------------------------------------------

def check_5_dodge_height_and_fibre_oracle(big_p: list[int]) -> None:
    print("=== Check 5: Theorem 3 Multi-Prime Dodge Height Floor & 48x Fibre-Restricted Oracle ===")
    P = 210
    p_next = 11

    # Part A: Exact integer Multi-Prime Dodge Height Floor on L_{0,4}(2000) and L_{0,4}(5000)
    for n_val, exp_count, exp_digits in [(2000, 23, 39), (5000, 51, 101)]:
        ell_max = (p_next * (n_val + 1)) // P
        L_set = [ell for ell in primes_up_to(ell_max) if ell >= p_next]
        assert len(L_set) == exp_count, (n_val, len(L_set), exp_count)
        prod_L = 1
        for ell in L_set:
            prod_L *= ell
        assert len(str(prod_L)) == exp_digits, (n_val, len(str(prod_L)), exp_digits)
        m4_2_lo = 0
        for m4 in (1, 2, 3):
            rhs = (P ** m4) * prod_L
            lo, hi = 1, rhs
            while lo < hi:
                mid = (lo + hi) // 2
                if mid ** m4 >= rhs:
                    hi = mid
                else:
                    lo = mid + 1
            assert lo ** m4 >= rhs and (lo - 1) ** m4 < rhs
            if m4 == 2:
                m4_2_lo = lo
                if n_val == 5000:
                    assert lo > 10 ** 52
                elif n_val == 2000:
                    assert lo > 10 ** 21
        print(
            f"  L_{{0,4}}({n_val}): {len(L_set)} primes in [{L_set[0]}..{L_set[-1]}], "
            f"prod_L has {len(str(prod_L))} digits (m_4=2 dodge forces max(V) >= 10^{len(str(m4_2_lo)) - 1}) [EXACT]"
        )

    # Part B: 48x Fibre-Restricted Fast Oracle on Heavy 10^50 Boss #2 (H_min = 78 > 46)
    n = 1000
    G_P = [x for x in range(1, P) if gcd(x, P) == 1]
    V5: list[int] = []
    idx = 0
    for g0, cnt in [(1, 600), (2, 160), (3, 100), (5, 80), (7, 60)]:
        for _ in range(cnt):
            V5.append(g0 * big_p[idx])
            idx += 1
    assert len(V5) == n and len(set(V5)) == n

    loads5 = {x: sum(h_fibre_formula(v, x, P, p_next, n, ell=None) for v in V5) for x in G_P}
    raw_sum5 = sum(loads5.values())
    x_star5 = min(G_P, key=lambda x: loads5[x])
    H_min5 = loads5[x_star5]
    assert raw_sum5 == 4320
    assert Fraction(raw_sum5, 48) == Fraction(90, 1)
    assert H_min5 == 78 > 46 and x_star5 == 17

    # Search ONLY the 46-point fibre F_47(17) (48x reduction over R_9870)
    wits5 = fibre_witnesses(V5, x_star5, P, 47, n)
    assert len(wits5) == 8
    for a in wits5:
        assert gcd(a, P * 47) == 1 and a % P == x_star5
        assert is_lonely_rational(V5, a, P * 47, n)

    print(
        f"  Part B (Heavy 10^50 n=1000 Boss #2): raw sum={raw_sum5}, avg=90, H_min={H_min5} at x*={x_star5} > 46; "
        f"48x fibre-restricted search on F_47({x_star5}) (46 points) found {len(wits5)} exact lonely witnesses [EXACT]"
    )
    print("  Check 5 PASSED.")


# ---------------------------------------------------------------------------
# Check 6: Small-ell Zero-Hit Drop-Out & True Coprime+Composite Uniform-Flatness Frontier
# ---------------------------------------------------------------------------

def check_6_small_ell_dropout_and_honest_frontier(big_p: list[int]) -> None:
    print("=== Check 6: Small-ell Zero-Hit Drop-Out & Honest Coprime+Composite Frontier ===")
    P = 210
    p_next = 11
    n = 1000
    G_P = [x for x in range(1, P) if gcd(x, P) == 1]
    L_1000 = [ell for ell in primes_up_to((p_next * (n + 1)) // P) if ell >= p_next]
    assert L_1000 == [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

    # Part A (Corollary 2B — Small-ell Zero-Hit Drop-Out):
    # Pure {2,3,5,7}-composite 10^50 Boss #2 defeats ell=47 completely (H_min=156 > 46, 0 witnesses on F_47(31)),
    # YET sweeping ell-exact projection down to ell=11 and ell=13 silences ALL 750 runners with g0 in {3,5,7}
    # (since 210*13/1001 < 3), certifying LRC with ZERO mod-ell knowledge!
    V_comp: list[int] = []
    idx = 0
    for g0, cnt in [(7, 250), (5, 250), (3, 250), (2, 250)]:
        for _ in range(cnt):
            V_comp.append(g0 * big_p[idx])
            idx += 1
    assert len(V_comp) == n and len(set(V_comp)) == n

    loads47 = {x: sum(h_fibre_formula(v, x, P, p_next, n, ell=47) for v in V_comp) for x in G_P}
    x47 = min(G_P, key=lambda x: loads47[x])
    assert loads47[x47] == 156 > 46
    assert len(fibre_witnesses(V_comp, x47, P, 47, n)) == 0

    for ell_small, exp_min, exp_raw_sum in [(11, 6, 500), (13, 6, 500)]:
        loads_s = {x: sum(h_fibre_formula(v, x, P, p_next, n, ell=ell_small) for v in V_comp) for x in G_P}
        raw_s = sum(loads_s.values())
        xs = min(G_P, key=lambda x: loads_s[x])
        hmin_s = loads_s[xs]
        assert raw_s == exp_raw_sum and hmin_s == exp_min < ell_small - 1
        wits_s = fibre_witnesses(V_comp, xs, P, ell_small, n)
        assert len(wits_s) >= (ell_small - 1) - hmin_s > 0
        for a in wits_s:
            assert is_lonely_rational(V_comp, a, P * ell_small, n)
    print(
        "  Part A (Small-ell Zero-Hit Drop-Out on pure {2,3,5,7} 10^50 Boss #2): "
        "ell=47 FAILS (H_min=156 > 46, 0 wits on F_47(31)), YET ell=11 silences all 750 g0>=3 runners "
        "(raw sum 500 > 480 FAILS union, H_min=6 < 10 PASSES -> >=4 exact wits) and ell=13 gives H_min=6 < 12 [EXACT]"
    )

    # Part B (True Honest Surviving Frontier):
    # Coprime+Composite Hybrid (350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5) defeats ell-exact Fibre-Minimum
    # Projection across EVERY prime ell in L_{0,4}(1000) = {11..47} simultaneously!
    V_hybrid: list[int] = []
    idx = 0
    for g0, cnt in [(1, 350), (2, 250), (3, 200), (5, 200)]:
        for _ in range(cnt):
            V_hybrid.append(g0 * big_p[idx])
            idx += 1
    assert len(V_hybrid) == n and len(set(V_hybrid)) == n

    min_ratio = Fraction(10 ** 9, 1)
    best_ell_info = None
    for ell in L_1000:
        ell_min = min(sum(h_fibre_formula(v, x, P, p_next, n, ell=ell) for v in V_hybrid) for x in G_P)
        ratio = Fraction(ell_min, ell - 1)
        assert ratio >= Fraction(3, 2), (ell, ell_min, ell - 1)
        if ratio < min_ratio:
            min_ratio = ratio
            best_ell_info = (ell, ell_min, ell - 1)
    assert best_ell_info == (13, 18, 12) and min_ratio == Fraction(3, 2)
    print(
        f"  Part B (True Honest Frontier — Coprime+Composite Hybrid 10^50 Boss #2): "
        f"defeats ell-exact Fibre-Minimum Projection across ALL 11 primes in L_{{0,4}}(1000) "
        f"(closest: ell=13 with H_min=18 vs ell-1=12, ratio 3/2) [HONEST FRONTIER CONFIRMED]"
    )
    print("  Check 6 PASSED.")


def main() -> None:
    t0 = time.perf_counter()
    big_p = next_primes(10 ** 50 + 50_000, 1500)
    check_1_s0_omitted_hit_caps()
    check_2_crossings_bertrand_and_floors()
    check_3_zero_escape_odd_primorial_closure()
    check_4_fibre_min_projection(big_p)
    check_5_dodge_height_and_fibre_oracle(big_p)
    check_6_small_ell_dropout_and_honest_frontier(big_p)
    elapsed = time.perf_counter() - t0
    print(f"\nALL 6 CHECKS PASSED (pure int/Fraction, {elapsed:.2f}s).")


if __name__ == "__main__":
    main()
