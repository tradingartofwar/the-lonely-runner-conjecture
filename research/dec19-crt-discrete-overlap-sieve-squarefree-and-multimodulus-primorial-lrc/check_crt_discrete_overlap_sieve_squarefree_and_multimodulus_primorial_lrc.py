#!/usr/bin/env python3
"""
Exact int/Fraction verification suite for:
  Exact Height-Free Generalized CRT Discrete Overlap Sieve on R_q,
  Unconditional Squarefree Primorial Hit Cap, and Multi-Modulus Primorial
  Convex Stacking for the Lonely Runner Conjecture.

Zero floating-point trust in any assertion; all arithmetic in exact int/Fraction.
Run under: python3 -B -W error check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py
"""

from fractions import Fraction
from math import gcd, lcm
import random
import time


# ---------------------------------------------------------------------------
# Exact arithmetic & CRT primitives
# ---------------------------------------------------------------------------

def divisors(m: int) -> list[int]:
    small, large = [], []
    d = 1
    while d * d <= m:
        if m % d == 0:
            small.append(d)
            if d * d != m:
                large.append(m // d)
        d += 1
    return small + large[::-1]


def euler_phi(m: int) -> int:
    res = m
    x = m
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def is_prime(m: int) -> bool:
    """Deterministic Miller-Rabin (100% exact for all m < 3.3e24)."""
    if m < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_primes:
        if m == p:
            return True
        if m % p == 0:
            return False
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small_primes:
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % m
            if x == m - 1:
                break
        else:
            return False
    return True


def is_g_smooth(c: int, g: int) -> bool:
    while c > 1:
        d = gcd(c, g)
        if d == 1:
            return False
        c //= d
    return True


def psi_g(x: int, g: int) -> int:
    return sum(1 for c in range(1, x + 1) if is_g_smooth(c, g))


def dist_torus_frac(x: Fraction) -> Fraction:
    q = x.numerator // x.denominator
    r = x - q
    return r if r <= Fraction(1, 2) else 1 - r


def min_dist_at_t(V: list[int], t: Fraction) -> Fraction:
    return min(dist_torus_frac(t * v) for v in V)


def H_q_formula(q: int, g: int, n: int) -> int:
    assert q % g == 0
    if g == q:
        return euler_phi(q)
    qp = q // g
    k = (qp - 1) // (n + 1)
    assert k == (q - 1) // (g * (n + 1))
    phi_qp_k = sum(1 for c in range(1, k + 1) if gcd(c, qp) == 1)
    mult = euler_phi(q) // euler_phi(qp)
    assert mult * euler_phi(qp) == euler_phi(q)
    return mult * 2 * phi_qp_k


def I_set(qp: int, k: int) -> list[int]:
    res = []
    for c in range(1, k + 1):
        if gcd(c, qp) == 1:
            res.append(c)
            res.append(qp - c)
    return res


def exact_crt_k_inter(q: int, runners: list[int], n: int) -> int:
    """
    Exact |bigcap_{v in runners} S_q(v)| via Generalized CRT on (Z/qZ)^*,
    with ZERO enumeration of R_q and ZERO dependence on max(V).
    """
    gs = [gcd(v, q) for v in runners]
    active = [(v, g) for v, g in zip(runners, gs) if g < q]
    if not active:
        return euler_phi(q)
    qs = [q // g for _, g in active]
    vps = [(v // g) % qp for (v, g), qp in zip(active, qs)]
    ks = [(qp - 1) // (n + 1) for qp in qs]
    if any(k == 0 for k in ks):
        return 0
    Is = [I_set(qp, k) for qp, k in zip(qs, ks)]
    g_all = 0
    for _, g in active:
        g_all = gcd(g_all, g)
    L_all = q // g_all
    mult = euler_phi(q) // euler_phi(L_all)
    assert mult * euler_phi(L_all) == euler_phi(q)
    t = len(active)
    d = [[gcd(qs[i], qs[j]) for j in range(t)] for i in range(t)]
    chosen = [0] * t

    def dfs(idx: int) -> int:
        if idx == t:
            return 1
        cnt = 0
        vi = vps[idx]
        for bi in Is[idx]:
            ok = True
            for j in range(idx):
                if (vps[j] * bi - vi * chosen[j]) % d[j][idx] != 0:
                    ok = False
                    break
            if ok:
                chosen[idx] = bi
                cnt += dfs(idx + 1)
        return cnt

    return mult * dfs(0)


def discrete_hw_1tree(V: list[int], q: int, n: int) -> int:
    """
    Height-free Discrete Hunter-Worsley 1-Tree upper bound on |bigcup_{v in V} S_q(v)|
    via Prim's maximum spanning tree over exact O(1) CRT pairwise overlaps.
    """
    m_len = len(V)
    H = [H_q_formula(q, gcd(v, q), n) for v in V]
    union_ub = sum(H)
    in_tree = [False] * m_len
    in_tree[0] = True
    best_edge = [exact_crt_k_inter(q, [V[0], V[j]], n) for j in range(m_len)]
    mst_w = 0
    for _ in range(m_len - 1):
        u = max((j for j in range(m_len) if not in_tree[j]), key=lambda j: best_edge[j])
        in_tree[u] = True
        mst_w += best_edge[u]
        for j in range(m_len):
            if not in_tree[j]:
                ov = exact_crt_k_inter(q, [V[u], V[j]], n)
                if ov > best_edge[j]:
                    best_edge[j] = ov
    return union_ub - mst_w


def discrete_seq_ds(V: list[int], q: int, n: int) -> Fraction:
    """
    Height-free Discrete Sequential Dawson-Sankoff upper bound on |bigcup_{v in V} S_q(v)|
    using ONLY exact O(1) CRT pairs and triples (zero R_q enumeration).
    """
    m_len = len(V)
    H = [H_q_formula(q, gcd(v, q), n) for v in V]
    ord_idx = sorted(range(m_len), key=lambda i: -H[i])
    pair: dict[tuple[int, int], int] = {}
    for a_i in range(m_len):
        for b_i in range(a_i + 1, m_len):
            w = exact_crt_k_inter(q, [V[ord_idx[a_i]], V[ord_idx[b_i]]], n)
            if w > 0:
                pair[(a_i, b_i)] = w

    total = Fraction(H[ord_idx[0]])
    for i in range(1, m_len):
        hi = H[ord_idx[i]]
        if hi == 0:
            continue
        ov_priors = [(j, pair[(j, i)]) for j in range(i) if (j, i) in pair]
        if not ov_priors:
            total += hi
            continue
        S1 = sum(w for _, w in ov_priors)
        S2 = 0
        for p1 in range(len(ov_priors)):
            j1 = ov_priors[p1][0]
            for p2 in range(p1 + 1, len(ov_priors)):
                j2 = ov_priors[p2][0]
                if (j1, j2) in pair:
                    S2 += exact_crt_k_inter(q, [V[ord_idx[i]], V[ord_idx[j1]], V[ord_idx[j2]]], n)
        k_opt = 1 if S2 == 0 else max(1, (2 * S2) // S1 + 1)
        ds_lb = max(
            Fraction(2 * S1, k + 1) - Fraction(2 * S2, k * (k + 1))
            for k in (k_opt, max(1, k_opt - 1), k_opt + 1)
        )
        ds_lb = max(ds_lb, Fraction(max(w for _, w in ov_priors)))
        total += max(Fraction(0), hi - ds_lb)
    return total


def exact_rq_union_count(V: list[int], q: int, n: int) -> int:
    R = [a for a in range(1, q) if gcd(a, q) == 1]
    cov = set()
    for v in V:
        for a in R:
            r = (v * a) % q
            if min(r, q - r) * (n + 1) < q:
                cov.add(a)
    return len(cov)


# ---------------------------------------------------------------------------
# Check 1: Theorem 1(1) — Exact Generalized CRT t-Tuple Law & Group Average
# ---------------------------------------------------------------------------

def check_1_crt_tuple_law() -> None:
    print("[Check 1] Theorem 1(1): Exact Generalized CRT t-Tuple Law (t=2,3,4 at 10^50) & Group Average")
    pair_total = 0
    for q, n in [(420, 40), (1050, 100)]:
        R = [a for a in range(1, q) if gcd(a, q) == 1]
        divs = [g for g in divisors(q) if g < q][:12]
        runners = []
        for i, g in enumerate(divs):
            qp = q // g
            x = 10 ** 50 + 3 * i + 1
            while gcd(x, qp) != 1:
                x += 1
            runners.append(g * x)
            x2 = x + 1
            while gcd(x2, qp) != 1:
                x2 += 1
            runners.append(g * x2)
        S_bf = [{a for a in R if min((v * a) % q, q - (v * a) % q) * (n + 1) < q} for v in runners]
        for i in range(len(runners)):
            for j in range(i, len(runners)):
                assert exact_crt_k_inter(q, [runners[i], runners[j]], n) == len(S_bf[i] & S_bf[j])
                pair_total += 1

    # Triples (t=3) and quadruples (t=4) at q=420, n=40, height 10^50
    q, n = 420, 40
    R = [a for a in range(1, q) if gcd(a, q) == 1]
    sample_divs = [1, 2, 3, 4, 5, 6, 7, 10, 12]
    r_samp = []
    for i, g in enumerate(sample_divs):
        qp = q // g
        x = 10 ** 50 + 5 * i + 1
        while gcd(x, qp) != 1:
            x += 1
        r_samp.append(g * x)
    S_samp = [{a for a in R if min((v * a) % q, q - (v * a) % q) * (n + 1) < q} for v in r_samp]
    triple_total = 0
    for i in range(len(r_samp)):
        for j in range(i, len(r_samp)):
            for k in range(j, len(r_samp)):
                assert exact_crt_k_inter(q, [r_samp[i], r_samp[j], r_samp[k]], n) == len(S_samp[i] & S_samp[j] & S_samp[k])
                triple_total += 1
    quad_total = 0
    for i in range(7):
        for j in range(i + 1, 7):
            for k in range(j + 1, 7):
                for l_i in range(k + 1, 7):
                    f_val = exact_crt_k_inter(q, [r_samp[i], r_samp[j], r_samp[k], r_samp[l_i]], n)
                    bf_val = len(S_samp[i] & S_samp[j] & S_samp[k] & S_samp[l_i])
                    assert f_val == bf_val
                    quad_total += 1

    # Exact Group-Averaged Pairwise Overlap Identity:
    # E_{u', v'}[|S_q(g1*u') cap S_q(g2*v')|] == H_q(g1)*H_q(g2) / phi(q)
    phi_420 = euler_phi(420)
    for g1, g2 in [(10, 6), (10, 7), (6, 7), (10, 10), (6, 6)]:
        q1, q2 = 420 // g1, 420 // g2
        U1 = [u for u in range(1, q1) if gcd(u, q1) == 1]
        U2 = [v for v in range(1, q2) if gcd(v, q2) == 1]
        tot = sum(exact_crt_k_inter(420, [g1 * u, g2 * v], 40) for u in U1 for v in U2)
        lhs = Fraction(tot, len(U1) * len(U2))
        rhs = Fraction(H_q_formula(420, g1, 40) * H_q_formula(420, g2, 40), phi_420)
        assert lhs == rhs, f"Group avg failed at ({g1},{g2}): {lhs} != {rhs}"

    print(f"  PASS: {pair_total} pairs, {triple_total} triples, {quad_total} quadruples (0 discrepancies at 10^50) + 5 exact group-average identities OK.")


# ---------------------------------------------------------------------------
# Check 2: Theorem 1(2) — Height-Free Discrete Overlap Sieves vs. Boss #2
# ---------------------------------------------------------------------------

def check_2_discrete_overlap_sieves() -> None:
    print("[Check 2] Theorem 1(2): Height-Free HW-1Tree & Disc-SeqDS Crushing 10^12-10^50 Boss #2")
    # Part A: PR #115's exact Balanced-Boss2-40
    big_p = []
    c = 10 ** 12 + 39
    while len(big_p) < 40:
        if gcd(c, 420) == 1 and is_prime(c):
            big_p.append(c)
        c += 2
    V40 = [r * big_p[i] for i, r in enumerate(range(21, 42))] + [6 * big_p[21 + j] for j in range(6)] + [big_p[27 + j] for j in range(13)]
    phi_420 = euler_phi(420)
    union_40 = sum(H_q_formula(420, gcd(v, 420), 40) for v in V40)
    hw_40 = discrete_hw_1tree(V40, 420, 40)
    ds_40 = discrete_seq_ds(V40, 420, 40)
    ex_40 = exact_rq_union_count(V40, 420, 40)
    assert union_40 == 140 >= phi_420
    # Literal zero-slack exact match!
    assert hw_40 == 72 == ex_40 < phi_420
    assert ds_40 == Fraction(72)
    assert min_dist_at_t(V40, Fraction(13, 420)) >= Fraction(1, 41)

    # Part B: Seeded uniformly random 10^50 Boss #2 at n = 40, 100, 200
    rng = random.Random(20261219)
    results = []
    for n_t, q_t in [(40, 420), (100, 1050), (200, 2100)]:
        M0 = (n_t + 1) // 2 + 1
        V = []
        for r in range(M0, n_t + 2):
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q_t) == 1:
                    V.append(r * x)
                    break
        extra6 = max(1, (3 * n_t) // 20)
        for _ in range(extra6):
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q_t) == 1:
                    V.append(6 * x)
                    break
        while len(V) < n_t:
            x = 10 ** 50 + rng.randrange(1, 10 ** 12)
            if gcd(x, q_t) == 1 and x not in V:
                V.append(x)
        assert len(V) == n_t and gcd(*V) == 1
        for r in range(1, n_t + 2):
            assert any(v % r == 0 for v in V)
        # Confirm strictly no 50% majority prime for 2 or 3
        assert sum(1 for v in V if v % 2 == 0) * 2 < n_t
        assert sum(1 for v in V if v % 3 == 0) * 2 < n_t
        phi_q = euler_phi(q_t)
        u_ub = sum(H_q_formula(q_t, gcd(v, q_t), n_t) for v in V)
        hw = discrete_hw_1tree(V, q_t, n_t)
        ds = discrete_seq_ds(V, q_t, n_t)
        ex = exact_rq_union_count(V, q_t, n_t)
        assert u_ub >= phi_q  # Raw union bound FAILS
        assert ex <= ds <= hw < phi_q  # Both height-free discrete sieves CERTIFY < phi(q)!
        results.append((n_t, f"{u_ub}/{phi_q}", f"{hw}/{phi_q}", f"{ds}/{phi_q}", f"{ex}/{phi_q}"))

    print(f"  PASS: PR115 Boss2-40: 140/96 -> HW1=SeqDS=72/96 (exact zero slack!); 10^50 Boss2 (n, union, HW1, SeqDS, exact) = {results}.")


# ---------------------------------------------------------------------------
# Check 3: Theorem 1(3) — Exact Cubic Threshold Lambda* & Zero-Slack CRT Cubic P_3
# ---------------------------------------------------------------------------

def check_3_cubic_threshold_and_p3() -> None:
    print("[Check 3] Theorem 1(3): Exact Sequential-DS Threshold Lambda* & Zero-Slack CRT Cubic P_3")

    def f_ds(lam: Fraction) -> Fraction:
        return lam - Fraction(1, 3) * lam ** 2 + Fraction(1, 18) * lam ** 3 - Fraction(1, 18)

    assert f_ds(Fraction(1)) == Fraction(2, 3)
    assert f_ds(Fraction(2)) == Fraction(19, 18)  # PR #96 Thm 4 continuous wall!
    assert f_ds(Fraction(9, 5)) == Fraction(1112, 1125) < 1
    assert f_ds(Fraction(1834, 1000)) < 1 < f_ds(Fraction(1835, 1000))

    # Height-free CRT-moment Tuned Cubic P_3(k; 2) = (1 - k)(2 - k)(3 - k)/6
    # = 1 - (11/6) k + k^2 - (1/6) k^3 = 1 - S_1 + S_2 - S_3 (binomial moments!)
    # Check using ONLY exact CRT sums S_1, S_2, S_3 (zero R_q enumeration!) on PR115 Balanced-Boss2-40:
    big_p = []
    c = 10 ** 12 + 39
    while len(big_p) < 40:
        if gcd(c, 420) == 1 and is_prime(c):
            big_p.append(c)
        c += 2
    V40 = [r * big_p[i] for i, r in enumerate(range(21, 42))] + [6 * big_p[21 + j] for j in range(6)] + [big_p[27 + j] for j in range(13)]
    q, n = 420, 40
    phi_q = euler_phi(q)
    S1 = sum(H_q_formula(q, gcd(v, q), n) for v in V40)
    # Only iterate overlapping pairs to keep S2 & S3 super fast
    pairs_pos = []
    S2 = 0
    for i in range(n):
        for j in range(i + 1, n):
            w = exact_crt_k_inter(q, [V40[i], V40[j]], n)
            if w > 0:
                S2 += w
                pairs_pos.append((i, j))
    # Build adjacency set for fast triple check
    adj: dict[int, set[int]] = {i: set() for i in range(n)}
    for i, j in pairs_pos:
        adj[i].add(j)
    S3 = 0
    for i, j in pairs_pos:
        common = adj[i] & adj[j]
        for k in common:
            S3 += exact_crt_k_inter(q, [V40[i], V40[j], V40[k]], n)
    # E[P_3] = 1 - S1/phi + S2/phi - S3/phi <= P(N = 0)
    p3_lb = Fraction(phi_q - S1 + S2 - S3, phi_q)
    assert S1 == 140 and p3_lb == Fraction(24, 96) == Fraction(1, 4)

    print(f"  PASS: f_DS(1834/1000)<1<f_DS(1835/1000), f_DS(2)=19/18; CRT-moment P_3 on Boss2-40: S1={S1}, S2={S2}, S3={S3} => E[P_3]={p3_lb} (exact zero slack!).")


# ---------------------------------------------------------------------------
# Check 4: Theorem 2 — Unconditional Squarefree Primorial Hit Cap
# ---------------------------------------------------------------------------

def check_4_squarefree_primorial_cap() -> None:
    print("[Check 4] Theorem 2: Unconditional Squarefree Primorial Hit Cap & 4-Line Logarithmic Prime Law")
    primes = [p for p in range(2, 200) if is_prime(p)]

    # 1. Elementary lemma: 2 * m * (p - 1) <= p^m for ALL primes p <= 200 and m = 2..10
    for p in primes:
        for m_exp in range(2, 11):
            assert 2 * m_exp * (p - 1) <= p ** m_exp

    # 2. Verify exact 2*phi(g)*Psi_g(floor((p_{r+1}-1)/g)) <= 2*(p_r - 1) for ALL r = 2..39 (0 violations!)
    checked_pairs = 0
    for r in range(2, 40):
        p_r = primes[r - 1]
        p_next = primes[r]
        assert p_next <= 2 * p_r - 1  # Bertrand
        for g in range(2, p_next):
            if any(g % (p * p) == 0 for p in primes[:r]):
                continue
            checked_pairs += 1
            k_max = (p_next - 1) // g
            cap = 2 * euler_phi(g) * psi_g(k_max, g)
            assert cap <= 2 * (p_r - 1), f"r={r}, g={g}: cap={cap} > {2*(p_r-1)}"
            # Also check unconditional ratio bound: cap <= (2*phi(g)/g)*(p_{r+1}-1)
            assert cap * g <= 2 * euler_phi(g) * (p_next - 1)

    # 3. Verify against exact H_q_formula on concrete squarefree primorials r = 4, 5, 6, 7
    sqf_cases = [
        (4, 7, 11, 9870, 1000),      # 210 * 47
        (5, 11, 13, 2310, 200),      # P_5
        (6, 13, 17, 30030, 2000),    # P_6
        (7, 17, 19, 510510, 30000),  # P_7
    ]
    for r, p_r, p_next, q, n in sqf_cases:
        for g in divisors(q):
            if 1 < g < p_next:
                h = H_q_formula(q, g, n)
                k_max = (p_next - 1) // g
                assert h <= 2 * euler_phi(g) * psi_g(k_max, g) <= 2 * (p_r - 1)
                if is_prime(g):
                    # Exact logarithmic prime bound
                    m_log = 0
                    pw = g
                    while pw <= p_next - 1:
                        m_log += 1
                        pw *= g
                    assert h <= 2 * (g - 1) * m_log <= 2 * (p_r - 1)
        # Verify sharp attainment at g = p_r: H_q(p_r) == 2*(p_r - 1)
        assert H_q_formula(q, p_r, n) == 2 * (p_r - 1)
    # Exponential prime-2 savings check at P_7 = 510510: H(2) = 8 vs 2*(19-1) = 36
    assert H_q_formula(510510, 2, 30000) == 8

    print(f"  PASS: {checked_pairs} squarefree (r,g) pairs for r=2..39 (0 violations); H_q(p_r)=2(p_r-1) sharp on P_4*47, P_5, P_6, P_7; H_510510(2)=8 vs 36 OK.")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3(1)-(2) — Multi-Modulus Convex Stacking & Single-q Tiling Defeat
# ---------------------------------------------------------------------------

def check_5_multimodulus_stacking_and_tiling_defeat() -> None:
    print("[Check 5] Theorem 3(1)-(2): Multi-Modulus Primorial Stacking (+60% at n=200) & Single-q Tiling Defeat")
    # Part A: Exhaustive verification over ALL divisors of Q = lcm(1890, 2100, 2310) = 207900 at n = 200
    n = 200
    Q_all = lcm(1890, 2100, 2310)
    assert Q_all == 207900
    divs_Q = [g for g in divisors(Q_all) if g > 1 and g % 1890 != 0 and g % 2100 != 0 and g % 2310 != 0]
    w_1890, w_2100, w_2310 = 1, 4, 5
    rhs_tot = w_1890 * (euler_phi(1890) - 2 * n) + w_2100 * (euler_phi(2100) - 2 * n) + w_2310 * (euler_phi(2310) - 2 * n)
    assert rhs_tot == 1 * 32 + 4 * 80 + 5 * 80 == 752

    max_W = 0
    tight_gs = []
    for g in divs_Q:
        W = (
            w_1890 * (H_q_formula(1890, gcd(g, 1890), n) - 2)
            + w_2100 * (H_q_formula(2100, gcd(g, 2100), n) - 2)
            + w_2310 * (H_q_formula(2310, gcd(g, 2310), n) - 2)
        )
        if W > max_W:
            max_W = W
            tight_gs = [g]
        elif W == max_W:
            tight_gs.append(g)
    assert max_W == 100
    assert 7 in tight_gs and 10 in tight_gs
    k_floor_joint = (rhs_tot + max_W - 1) // max_W
    assert k_floor_joint == 8  # +60% jump over single-q floor of 5!

    # Part B: Explicit Adversarial Single-q Tiling Attack on R_2100 (24 multiples of 10 => 480/480 DEAD!)
    # Construct 24 distinct +-classes mod 210 (scaled by 10^50*210 + u so heights ~ 10^52)
    U210_half = [u for u in range(1, 105) if gcd(u, 210) == 1]
    assert len(U210_half) == 24
    V_tile = [10 * (10 ** 50 * 210 + u) for u in U210_half]
    # Pad with 176 huge coprime speeds (> 10^50, coprime to 207900)
    cand = 10 ** 50 + 1
    while len(V_tile) < n:
        if gcd(cand, Q_all) == 1:
            V_tile.append(cand)
        cand += 2
    assert len(V_tile) == 200
    # Confirm R_2100 is 100% DEAD (480/480 covered, 0 witnesses!)
    assert exact_rq_union_count(V_tile, 2100, n) == euler_phi(2100) == 480
    # Confirm neighbor modulus R_1890 INSTANTLY CRUSHES IT (H_1890(10) = 0 => union <= 352 < 432!)
    hits_1890 = sum(H_q_formula(1890, gcd(v, 1890), n) for v in V_tile)
    assert hits_1890 == 176 * 2 == 352 < euler_phi(1890) == 432
    # Extract an EXPLICIT exact rational lonely witness in R_1890 and verify it!
    witness = None
    for a in range(1, 1890):
        if gcd(a, 1890) == 1:
            t = Fraction(a, 1890)
            if min_dist_at_t(V_tile, t) >= Fraction(1, n + 1):
                witness = t
                break
    assert witness is not None

    print(f"  PASS: {len(divs_Q)} divisors of 207900 checked => max W=100 (tight at {tight_gs[:4]}), joint floor k_comp>=8 (+60% vs 5); R_2100-tiling attack (480/480 dead) crushed on R_1890 (352<432, witness={witness}).")


# ---------------------------------------------------------------------------
# Check 6: Theorem 3(3) — Honest Remaining Frontier (Simultaneous 3-Modulus Tiling)
# ---------------------------------------------------------------------------

def check_6_honest_simultaneous_tiling_frontier() -> None:
    print("[Check 6] Theorem 3(3): Honest Frontier — Simultaneous 3-Modulus Tiling Attack at n=200")
    n = 200
    Q_all = lcm(1890, 2100, 2310)  # 207900
    # Construct 24 multiples of 10 (tiling R_2100), 24 multiples of 9 (tiling R_1890),
    # and 24 multiples of 11 (tiling R_2310) -> 72 composites (36%) + 128 coprimes!
    U210_half = [u for u in range(1, 105) if gcd(u, 210) == 1]  # size 24
    # Multiples of 10, 9, 11: pick exact shifts (10^50 + s)*210 + u avoiding accidental divisibility by 11 or 9
    V_sim = []
    for mult_g, forbid_p in ((10, 11), (9, 11), (11, 3)):
        for u in U210_half:
            s = 0
            while True:
                q_cand = (10 ** 50 + s) * 210 + u
                if q_cand % forbid_p != 0 and (mult_g * q_cand) % 199 != 0:
                    V_sim.append(mult_g * q_cand)
                    break
                s += 1
    # Pad with 128 huge speeds coprime to Q_all and 199
    cand = 10 ** 50 + 1
    while len(V_sim) < n:
        if gcd(cand, Q_all) == 1 and cand % 199 != 0:
            V_sim.append(cand)
        cand += 2
    assert len(V_sim) == 200 and len(set(V_sim)) == 200
    assert gcd(*V_sim) == 1
    # Confirm strictly NO 50% majority prime (exact max prime count across 2,3,5,7,11 is 24 = 12%!)
    for p in (2, 3, 5, 7, 11):
        assert sum(1 for v in V_sim if v % p == 0) <= 24
    # Confirm ALL THREE primorial moduli {1890, 2100, 2310} are 100% EXHAUSTED (0 witnesses!)
    for q_dead in (1890, 2100, 2310):
        assert exact_rq_union_count(V_sim, q_dead, n) == euler_phi(q_dead)
    # Check whether a non-P_4 modulus or next primorial P_5*m / P_4*m? Wait: at n=200,
    # Check 3 of our earlier probe showed {1890, 2100, 2310} are the ONLY moduli <= 2600 with H_q(1)<=2 & phi>400!
    # Yet V_sim STILL has an exact lonely witness on a DIFFERENT rational denominator (e.g., q = 201 = n+1,
    # since 201 = 3*67 and no runner is a multiple of 67 -> let's test t = 1/67 or 1/199!):
    # Check prime p = 199 (199 < n+1 = 201, so t = 1/199 works iff 199 divides NO runner of V_sim!):
    assert all(v % 199 != 0 for v in V_sim)
    assert min_dist_at_t(V_sim, Fraction(1, 199)) >= Fraction(1, 199) > Fraction(1, 201)

    print("  PASS: 72-composite (36%, max prime density 12%) simultaneous attack kills 100% of R_1890, R_2100, AND R_2310 (0 witnesses) — honest frontier documented (t*=1/199 still certifies this instance).")


def main() -> None:
    t0 = time.perf_counter()
    check_1_crt_tuple_law()
    check_2_discrete_overlap_sieves()
    check_3_cubic_threshold_and_p3()
    check_4_squarefree_primorial_cap()
    check_5_multimodulus_stacking_and_tiling_defeat()
    check_6_honest_simultaneous_tiling_frontier()
    dt = time.perf_counter() - t0
    print(f"\nALL 6/6 CHECKS PASSED (100% exact int/Fraction) in {dt:.2f}s.")


if __name__ == "__main__":
    main()
