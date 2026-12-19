#!/usr/bin/env python3
"""
Exact int/Fraction verification suite for:
  Odd-Lifted CRT-Distortion on G_q (adapting Dai-Li-Li-Yi arXiv:2611.15110v1),
  4-Line Karamata-Lorentz-Tchen Multi-Pack Residue-Free CRT-Distortion, and
  PR #114 g=2 Sharpness Obstruction + Stage-Last mod-4 Sliver Closure for LRC.

Zero floating-point trust in any assertion; all arithmetic in exact int/Fraction.
Run under: python3 -B -W error check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py
"""

from collections import Counter
from fractions import Fraction
from math import gcd
import random
import time


# ---------------------------------------------------------------------------
# Exact arithmetic helpers
# ---------------------------------------------------------------------------

def euler_phi(m: int) -> int:
    res, x, p = m, m, 2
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
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if m == p:
            return True
        if m % p == 0:
            return False
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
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


def H_q_formula(q: int, g: int, n: int) -> int:
    assert q % g == 0
    if g == q:
        return euler_phi(q)
    qp = q // g
    k = (qp - 1) // (n + 1)
    phi_qp_k = sum(1 for c in range(1, k + 1) if gcd(c, qp) == 1)
    mult = euler_phi(q) // euler_phi(qp)
    assert mult * euler_phi(qp) == euler_phi(q)
    return mult * 2 * phi_qp_k


def dist_torus_frac(x: Fraction) -> Fraction:
    q = x.numerator // x.denominator
    r = x - q
    return r if r <= Fraction(1, 2) else 1 - r


def min_dist_at_t(V: list[int], t: Fraction) -> Fraction:
    return min(dist_torus_frac(t * v) for v in V)


def I_set(qp: int, k: int) -> list[int]:
    res = []
    for c in range(1, k + 1):
        if gcd(c, qp) == 1:
            res.append(c)
            res.append(qp - c)
    return res


def exact_crt_k_inter(q: int, runners: list[int], n: int) -> int:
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
    mult = euler_phi(q) // euler_phi(q // g_all)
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


# ---------------------------------------------------------------------------
# Core PR #117 Engines: Odd-Lifted CRT-Distortion & Karamata-LT Multi-Pack
# ---------------------------------------------------------------------------

def crt_distortion_verified(
    V: list[int],
    q: int,
    n: int,
    order_primes: list[tuple[int, int, int]],
    deltas: list[Fraction],
) -> tuple[Fraction, list[Fraction], Fraction, dict[int, Fraction]]:
    """
    Exact rational Odd-Lifted CRT-Distortion on G_q = prod (Z/p^b Z)^*
    (adapting Dai-Li-Li-Yi arXiv:2611.15110v1 Lemma 2.1 & Corollary 2.2).
    Cross-verifies marginal preservation, conditional density cap, exact
    probability measure axioms, and mu(bigcup S_q(v)) <= sum L_j.
    """
    s = len(order_primes)
    prod_q = 1
    for p, b, pb in order_primes:
        assert p ** b == pb
        prod_q *= pb
    assert prod_q == q

    coords = [[y for y in range(1, pb) if gcd(y, pb) == 1] for _, _, pb in order_primes]
    stage_runners: list[list[tuple[int, int, int, int]]] = [[] for _ in range(s)]
    for v in V:
        g = gcd(v, q)
        if g == q:
            return Fraction(1), [Fraction(1)] + [Fraction(0)] * (s - 1), Fraction(1), {}
        qp = q // g
        k = (qp - 1) // (n + 1)
        if k == 0:
            continue
        last_j = max(j for j, (p, b, pb) in enumerate(order_primes) if euler_phi(gcd(qp, pb)) > 1)
        stage_runners[last_j].append((v, g, qp, k))

    mu: dict[int, Fraction] = {0: Fraction(1)}
    L_list: list[Fraction] = []
    mod_so_far = 1
    for j in range(s):
        p, b, pb = order_primes[j]
        dj = deltas[j]
        assert Fraction(0) <= dj < Fraction(1)
        cj = Fraction(1, 1 - dj)
        phi_pb = len(coords[j])
        new_mod = mod_so_far * pb
        inv_m = pow(mod_so_far, -1, pb) if mod_so_far > 1 else 1
        new_mu: dict[int, Fraction] = {}
        L_j = Fraction(0)

        for r_prev, weight in mu.items():
            if weight == 0:
                continue
            covered_y = set()
            for y in coords[j]:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                # Odd-lift invariant: every element of G_q (2 | q) is odd!
                a_test = a_cur if (q % 2 == 1 or new_mod % 2 == 0 or a_cur % 2 == 1) else a_cur + new_mod
                for v, g, qp, k in stage_runners[j]:
                    r = ((v // g) * a_test) % qp
                    if min(r, qp - r) * (n + 1) < qp:
                        covered_y.add(y)
                        break

            alpha = Fraction(len(covered_y), phi_pb)
            if alpha > dj:
                L_j += cj * (alpha - dj) * weight

            fibre_sum = Fraction(0)
            for y in coords[j]:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                w_tilde = weight / phi_pb
                if y in covered_y:
                    w_new = Fraction(0) if alpha <= dj else ((alpha - dj) / (alpha * (1 - dj))) * w_tilde
                else:
                    w_new = min(Fraction(1, 1 - alpha), cj) * w_tilde
                # Verify Lemma 2.1 conditional density cap: w_new <= c_j * w_tilde
                assert Fraction(0) <= w_new <= cj * w_tilde
                new_mu[a_cur] = w_new
                fibre_sum += w_new
            # Verify Lemma 2.1 exact marginal preservation on every fibre!
            assert fibre_sum == weight

        mu = new_mu
        mod_so_far = new_mod
        L_list.append(L_j)

    assert sum(mu.values()) == Fraction(1)
    assert all(w >= 0 for w in mu.values())
    # Exact +-1 symmetry verification on final measure mu!
    for a, w in mu.items():
        neg_a = q - a
        assert mu.get(neg_a, Fraction(0)) == w, f"Symmetry broken at a={a}: {w} vs {mu.get(neg_a)}"
    cov_mass = sum(
        w for a, w in mu.items()
        if any(min((v * a) % q, q - (v * a) % q) * (n + 1) < q for v in V)
    )
    tot_L = sum(L_list)
    assert cov_mass <= tot_L, f"Corollary 2.2 violated: {cov_mass} > {tot_L}"
    return tot_L, L_list, cov_mass, mu


def karamata_lt_bound(
    g_counts: dict[int, int],
    K_dict: dict[int, int],
    q: int,
    n: int,
    order_primes: list[tuple[int, int, int]],
    deltas: list[Fraction],
) -> tuple[Fraction, list[Fraction]]:
    """
    100% Residue-Free, Height-Free Karamata-Lorentz-Tchen Multi-Pack upper bound on sum L_j:
      L_j <= c_j * int_0^1 (sum_{g in D_j} (K_g * w_g) * 1_{U <= u_bar_g} - delta_j)_+ dU,
    where u_bar_g = min(1, (2*phi_{q/g}(k_g)*n_g / K_g) * prod_{i<j: phi(p_i^{e_i})>1} c_i / phi(p_i^{e_i})).
    """
    s = len(order_primes)
    cs = [Fraction(1, 1 - d) for d in deltas]
    stage_items: list[list[tuple[Fraction, Fraction]]] = [[] for _ in range(s)]
    for g, cnt in g_counts.items():
        if cnt == 0:
            continue
        if g == q:
            return Fraction(1), [Fraction(1)] + [Fraction(0)] * (s - 1)
        qp = q // g
        k = (qp - 1) // (n + 1)
        if k == 0:
            continue
        phi_qp_k = sum(1 for c in range(1, k + 1) if gcd(c, qp) == 1)
        last_j = -1
        exps = []
        for j, (p, b, pb) in enumerate(order_primes):
            pe = gcd(qp, pb)
            e = 0
            tmp = pe
            while tmp % p == 0:
                tmp //= p
                e += 1
            exps.append(e)
            if euler_phi(pe) > 1:
                last_j = j
        assert last_j >= 0
        p_j = order_primes[last_j][0]
        w_cyl = Fraction(1, euler_phi(p_j ** exps[last_j]))
        p_one = Fraction(1)
        for i in range(last_j):
            if exps[i] > 0 and euler_phi(order_primes[i][0] ** exps[i]) > 1:
                p_one *= cs[i] / euler_phi(order_primes[i][0] ** exps[i])
        K_g = K_dict[g]
        assert K_g >= 1
        N_g = 2 * phi_qp_k * cnt
        u_bar = min(Fraction(1), Fraction(N_g, K_g) * p_one)
        stage_items[last_j].append((K_g * w_cyl, u_bar))

    L_list: list[Fraction] = []
    for j in range(s):
        items = sorted(stage_items[j], key=lambda x: -x[1])
        dj, cj = deltas[j], cs[j]
        if not items:
            L_list.append(Fraction(0))
            continue
        exp_val = Fraction(0)
        s_acc = Fraction(0)
        for idx, (b_i, u_i) in enumerate(items):
            s_acc += b_i
            u_next = items[idx + 1][1] if idx + 1 < len(items) else Fraction(0)
            if s_acc > dj:
                exp_val += (u_i - u_next) * (s_acc - dj)
        L_list.append(cj * exp_val)
    return sum(L_list), L_list


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 — Exact 1/12 Zero-Slack CRT-Distortion on Balanced-Boss2-40
# ---------------------------------------------------------------------------

def check_1_balanced_boss2_40() -> None:
    print("[Check 1] Theorem 1: Odd-Lifted CRT-Distortion on PR #115 Balanced-Boss2-40 (exact 1/12!)")
    big_p = []
    c = 10 ** 12 + 39
    while len(big_p) < 40:
        if gcd(c, 420) == 1 and is_prime(c):
            big_p.append(c)
        c += 2
    V40 = (
        [r * big_p[i] for i, r in enumerate(range(21, 42))]
        + [6 * big_p[21 + j] for j in range(6)]
        + [big_p[27 + j] for j in range(13)]
    )
    assert len(V40) == 40 and gcd(*V40) == 1
    for r in range(1, 42):
        assert any(v % r == 0 for v in V40)
    union_40 = sum(H_q_formula(420, gcd(v, 420), 40) for v in V40)
    assert union_40 == 140 > 96  # PR #115 union bound fails (1.4583)

    order = [(7, 1, 7), (5, 1, 5), (2, 2, 4), (3, 1, 3)]
    deltas = [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]
    tot_L, Ls, cov_mass, mu = crt_distortion_verified(V40, 420, 40, order, deltas)
    assert Ls == [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 12)]
    assert tot_L == Fraction(1, 12) == cov_mass  # Literal zero slack, 12x below 1!

    # Extract explicit exact lonely witness from positive-weight support of mu!
    witness = next(a for a, w in sorted(mu.items()) if w > 0 and min_dist_at_t(V40, Fraction(a, 420)) >= Fraction(1, 41))
    assert witness == 13
    print(f"  PASS: Balanced-Boss2-40: union=140/96 (1.4583) -> CRT-Distortion = {tot_L} ({float(tot_L):.6f}), zero slack, +-symmetric mu, witness={witness}/420.")


# ---------------------------------------------------------------------------
# Check 2: Theorem 1 — Extreme 10^50 Boss #2 Where HW-1Tree & Disc-SeqDS Fail
# ---------------------------------------------------------------------------

def check_2_extreme_boss2_beats_all_uniform_sieves() -> None:
    print("[Check 2] Theorem 1: Extreme 10^50 Boss #2 (n=200, q=2100) — Crushing Past HW-1Tree & Disc-SeqDS")
    rng = random.Random(20261220)
    n_t, q_t = 200, 2100
    phi_q = euler_phi(q_t)
    assert phi_q == 480

    configs = [
        (0.35, [(5, 2, 25), (7, 1, 7), (2, 2, 4), (3, 1, 3)], [Fraction(0), Fraction(3, 4), Fraction(1, 2), Fraction(1, 2)], Fraction(929, 1200)),
        (0.40, [(3, 1, 3), (2, 2, 4), (5, 2, 25), (7, 1, 7)], [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], Fraction(169, 198)),
    ]
    rows = []
    for extra_frac, perm, d_vec, expected_tot in configs:
        M0 = (n_t + 1) // 2 + 1
        V = []
        for r in range(M0, n_t + 2):
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q_t) == 1:
                    V.append(r * x)
                    break
        extra = int(n_t * extra_frac)
        for j in range(extra):
            g_add = [6, 5, 7, 10][j % 4]
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q_t) == 1:
                    V.append(g_add * x)
                    break
        while len(V) < n_t:
            x = 10 ** 50 + rng.randrange(1, 10 ** 12)
            if gcd(x, q_t) == 1 and x not in V:
                V.append(x)

        assert len(V) == 200 and gcd(*V) == 1
        for r in range(1, n_t + 2):
            assert any(v % r == 0 for v in V)
        # Strictly NO 50% majority prime for 2 or 3!
        assert sum(1 for v in V if v % 2 == 0) * 2 < n_t
        assert sum(1 for v in V if v % 3 == 0) * 2 < n_t

        u_sum = sum(H_q_formula(q_t, gcd(v, q_t), n_t) for v in V)
        hw = discrete_hw_1tree(V, q_t, n_t)
        ds = discrete_seq_ds(V, q_t, n_t)
        R = [a for a in range(1, q_t) if gcd(a, q_t) == 1]
        ex_cov = sum(1 for a in R if any(min((v * a) % q_t, q_t - (v * a) % q_t) * (n_t + 1) < q_t for v in V))

        # Confirm ALL uniform-measure sieves FAIL (> 1)!
        assert u_sum > 2 * phi_q
        assert hw > phi_q
        assert ds > phi_q
        # Confirm CRT-Distortion CRUSHES it strictly below BOTH 1 AND the true unweighted covered fraction!
        tot_L, Ls, cov_mass, _ = crt_distortion_verified(V, q_t, n_t, perm, d_vec)
        assert tot_L == expected_tot == cov_mass
        assert tot_L < Fraction(ex_cov, phi_q) < Fraction(1)
        rows.append((extra_frac, f"{u_sum}/{phi_q}", f"{hw}/{phi_q}", f"{float(ds)/phi_q:.3f}", f"{ex_cov}/{phi_q}", str(tot_L)))

    print(f"  PASS: Extreme 10^50 Boss #2 (extra, union, HW1, SeqDS, exact_cov, CRT-Dist) = {rows} (zero slack, beats exact unweighted union!).")


# ---------------------------------------------------------------------------
# Check 3: Theorem 2 — 4-Line Karamata-Lorentz-Tchen Multi-Pack Theorem
# ---------------------------------------------------------------------------

def check_3_karamata_lorentz_tchen_multipack() -> None:
    print("[Check 3] Theorem 2: Karamata-Lorentz-Tchen Multi-Pack Residue-Free CRT-Distortion")
    # Part A: Verify Karamata majorization inequality directly on 200 deterministic unbalanced vs balanced pack distributions!
    rng = random.Random(117)
    for _ in range(200):
        # 3 classes with random weights w_g, caps K_g in {1,2,3}, and random unbalanced pack probabilities u_{g,t}
        delta = Fraction(rng.randint(1, 5), 6)
        unbal_items = []
        bal_items = []
        for _g in range(3):
            w_g = Fraction(1, rng.choice([4, 6, 10, 12]))
            K_g = rng.randint(1, 3)
            us = [Fraction(rng.randint(0, 10), 10) for _ in range(K_g)]
            u_bar = min(Fraction(1), Fraction(sum(us), K_g))
            for u in us:
                unbal_items.append((w_g, u))
            bal_items.append((K_g * w_g, u_bar))

        def eval_lt(items: list[tuple[Fraction, Fraction]]) -> Fraction:
            it = sorted(items, key=lambda x: -x[1])
            acc = Fraction(0)
            s_cur = Fraction(0)
            for idx, (b_i, u_i) in enumerate(it):
                s_cur += b_i
                u_nx = it[idx + 1][1] if idx + 1 < len(it) else Fraction(0)
                if s_cur > delta:
                    acc += (u_i - u_nx) * (s_cur - delta)
            return acc

        assert eval_lt(unbal_items) <= eval_lt(bal_items)

    # Part B: 100% Residue-Free Certifications (ZERO knowledge of v mod q, ZERO height dependence!)
    # Case 1: Balanced-Boss2-40 GCD profile (union = 140/96 = 1.4583 > 1; deterministic fibre bound fails: 7/6 > 1!)
    g40 = {1: 18, 2: 4, 3: 3, 4: 1, 5: 1, 6: 6, 12: 2, 20: 1, 21: 1, 28: 1, 30: 1, 35: 1}
    assert sum(g40.values()) == 40
    assert sum(cnt * H_q_formula(420, g, 40) for g, cnt in g40.items()) == 140 > 96
    tot40, Ls40 = karamata_lt_bound(
        g40, {g: 1 for g in g40}, 420, 40,
        [(5, 1, 5), (3, 1, 3), (2, 2, 4), (7, 1, 7)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2)],
    )
    assert tot40 == Fraction(2, 3) < 1 and Ls40 == [Fraction(0), Fraction(0), Fraction(0), Fraction(2, 3)]

    # Case 2: q = 2310, n = 200 (30% composites, union = 796/480 = 1.6583 > 1)
    g200 = {1: 140, 2: 12, 3: 12, 5: 10, 6: 8, 7: 8, 10: 5, 11: 5}
    assert sum(g200.values()) == 200
    assert sum(cnt * H_q_formula(2310, g, 200) for g, cnt in g200.items()) == 796 > 480
    tot200, Ls200 = karamata_lt_bound(
        g200, {g: 1 for g in g200}, 2310, 200,
        [(2, 1, 2), (5, 1, 5), (7, 1, 7), (3, 1, 3), (11, 1, 11)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 2)],
    )
    assert tot200 == Fraction(1, 3) < 1

    # Case 3: P_6 = 30030, n = 2000 (45% composites, union = 11280/5760 = 1.9583 > 1) -> LITERAL 0!
    g2000 = {1: 1100, 2: 200, 3: 150, 5: 120, 6: 100, 7: 100, 10: 60, 11: 60, 13: 50, 14: 30, 15: 30}
    assert sum(g2000.values()) == 2000
    assert sum(cnt * H_q_formula(30030, g, 2000) for g, cnt in g2000.items()) == 11280 > 5760
    tot2000, _ = karamata_lt_bound(
        g2000, {g: 1 for g in g2000}, 30030, 2000,
        [(2, 1, 2), (3, 1, 3), (5, 1, 5), (7, 1, 7), (11, 1, 11), (13, 1, 13)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 5), Fraction(5, 6)],
    )
    assert tot2000 == Fraction(0)

    # Case 4: P_7 = 510510, n = 30000 (40% composites, union = 173600/92160 = 1.8837 > 1) -> LITERAL 0!
    g30k = {1: 18000, 2: 2400, 3: 1800, 5: 1500, 6: 1200, 7: 1200, 10: 900, 11: 800, 13: 700, 14: 600, 15: 500, 17: 400}
    assert sum(g30k.values()) == 30000
    assert sum(cnt * H_q_formula(510510, g, 30000) for g, cnt in g30k.items()) == 173600 > 92160
    tot30k, _ = karamata_lt_bound(
        g30k, {g: 1 for g in g30k}, 510510, 30000,
        [(2, 1, 2), (3, 1, 3), (5, 1, 5), (7, 1, 7), (11, 1, 11), (13, 1, 13), (17, 1, 17)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 4), Fraction(3, 4)],
    )
    assert tot30k == Fraction(0)

    print("  PASS: 200/200 Karamata majorization checks OK; residue-free certifications: Boss2-40=2/3 (beyond 7/6 fibre cap!), q=2310=1/3, P_6=0, P_7=0.")


# ---------------------------------------------------------------------------
# Check 4: Theorem 2 — Honest Unbounded-K Sharpness Boundary on Boss2-40 Profile
# ---------------------------------------------------------------------------

def check_4_honest_residue_free_boundary() -> None:
    print("[Check 4] Theorem 2 (Honest Boundary): Why Unbounded-K Residue-Free Bounds Cannot Beat Boss2-40 on R_420")
    g40 = {1: 18, 2: 4, 3: 3, 4: 1, 5: 1, 6: 6, 12: 2, 20: 1, 21: 1, 28: 1, 30: 1, 35: 1}
    q, n = 420, 40
    R = [a for a in range(1, q) if gcd(a, q) == 1]
    R_idx = {a: i for i, a in enumerate(R)}
    # Greedy adversarial residue assignment with EXACT GCD profile g40 achieves 96/96 (100% cover of R_420)!
    cand_sets: dict[int, list[int]] = {}
    for g in g40:
        qp = q // g
        seen = set()
        masks = []
        for vp in range(1, qp):
            if gcd(vp, qp) == 1:
                mask = 0
                for a in R:
                    r = (g * vp * a) % q
                    if min(r, q - r) * (n + 1) < q:
                        mask |= (1 << R_idx[a])
                if mask not in seen:
                    seen.add(mask)
                    masks.append(mask)
        cand_sets[g] = masks
    covered = 0
    for g in sorted(g40.keys(), reverse=True):
        for _ in range(g40[g]):
            best_m = max(cand_sets[g], key=lambda mk: (mk & ~covered).bit_count())
            covered |= best_m
    assert covered.bit_count() == len(R) == 96
    # Confirm Karamata-LT with K=2 honestly stays > 1 (5/4) on this profile!
    tot_k2, _ = karamata_lt_bound(
        g40, {g: 2 for g in g40}, 420, 40,
        [(5, 1, 5), (3, 1, 3), (2, 2, 4), (7, 1, 7)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    )
    assert tot_k2 == Fraction(5, 4) > 1
    print("  PASS: Adversarial residue assignment with Boss2-40 profile tiles 96/96 of R_420 => proves K-cap is mathematically necessary (K=2 gives 5/4 > 1).")


# ---------------------------------------------------------------------------
# Check 5: Theorem 3(1) — Exact 1/2-Periodicity Sharpness of PR #114 g=2 (43.1%)
# ---------------------------------------------------------------------------

def check_5_pr114_g2_sharpness_obstruction() -> None:
    print("[Check 5] Theorem 3(1): Exact 1/2-Periodicity Sharpness of PR #114 g=2 Threshold (43.1%)")
    # For independent odd tail of fraction x with mu_S = 1/3:
    # mu(U_2) = 2*e^{-2x} - e^{-4x} = 1 - mu_S = 2/3  <=>  (1 - e^{-2x})^2 = 1/3  <=>  e^{-2x} = 1 - 1/sqrt(3).
    # Verify exact rational bracket for y = e^{-2x} = 1 - 1/sqrt(3):
    # y_lo = 4226/10000 < 1 - 1/sqrt(3) < 4227/10000 = y_hi  <=>  3*(1 - y_hi)^2 < 1 < 3*(1 - y_lo)^2
    y_lo = Fraction(4226, 10000)
    y_hi = Fraction(4227, 10000)
    assert 3 * (1 - y_hi) ** 2 < 1 < 3 * (1 - y_lo) ** 2
    assert 2 * y_lo - y_lo ** 2 < Fraction(2, 3) < 2 * y_hi - y_hi ** 2

    # Construct concrete discrete 1/2-periodic extremal pair (E, F) on Z/12Z showing exact zero intersection
    # whenever mu(E) + mu(F U (F - 1/2)) <= 1:
    # Let period = 12 (half-period shift = +6 mod 12), F = {0, 1, 7, 8} (mu(F) = 4/12),
    # U = F U (F + 6) = {0, 1, 2, 6, 7, 8} (mu(U) = 6/12 = 1/2; notice 1/2 = 6 in U and 0 in U!).
    # Taking E = complement(U) = {3, 4, 5, 9, 10, 11} is 1/2-periodic, mu(E) = 1/2 = 1 - mu(U), and E cap F == empty!
    F = {0, 1, 7, 8}
    U = F | {(x + 6) % 12 for x in F}
    E = set(range(12)) - U
    assert all((x + 6) % 12 in E for x in E)  # E is 1/2-periodic
    assert len(E) + len(U) == 12
    assert len(E & F) == 0  # Exact zero intersection at mu(E) + mu(U) == 1!

    # Also verify exact common-start 1/2-shift collision on ANY odd tail T:
    # For any odd v, v * (1/2) = 1/2 mod 1 => ||v * (1/2)||_T = 1/2 >= delta (so 1/2 in G_T),
    # while for any even v in S = 2A, ||v * 0||_T = ||v * (1/2)||_T = 0 < delta (so 0, 1/2 not in G_S).
    for v_odd in (1, 3, 5, 7, 10 ** 50 + 1):
        assert dist_torus_frac(Fraction(v_odd, 2)) == Fraction(1, 2)
    for v_even in (2, 4, 6, 10 ** 50 + 2):
        assert dist_torus_frac(Fraction(v_even, 2)) == Fraction(0)

    print("  PASS: Exact rational bracket 3*(1-4227/10000)^2 < 1 < 3*(1-4226/10000)^2 & 1/2-periodic extremal E cap F = empty verified.")


# ---------------------------------------------------------------------------
# Check 6: Theorem 3(2) — Stage-Last mod-4 CRT-Distortion Crushes Boss #1 45%-48% Sliver
# ---------------------------------------------------------------------------

def check_6_boss1_g2_sliver_crushed_by_crt_distortion() -> None:
    print("[Check 6] Theorem 3(2): Stage-Last mod-4 CRT-Distortion Crushing 10^50 Boss #1 g=2 45%-48% Sliver")
    rng = random.Random(20261219)
    specs = [
        (40, 420, 18, [(7, 1, 7), (3, 1, 3), (5, 1, 5), (2, 2, 4)], Fraction(7, 18)),          # 45.0% odd
        (40, 420, 19, [(5, 1, 5), (3, 1, 3), (7, 1, 7), (2, 2, 4)], Fraction(7, 16)),          # 47.5% odd
        (200, 2100, 90, [(7, 1, 7), (3, 1, 3), (5, 2, 25), (2, 2, 4)], Fraction(45007, 83160)),  # 45.0% odd
        (200, 2100, 96, [(5, 2, 25), (7, 1, 7), (3, 1, 3), (2, 2, 4)], Fraction(43, 80)),        # 48.0% odd
    ]
    summary = []
    for n, q, odd_cnt, perm, expected_L in specs:
        even_cnt = n - odd_cnt
        M0 = (n + 1) // 2 + 1
        ev_req = [r for r in range(M0, n + 2) if r % 2 == 0]
        od_req = [r for r in range(M0, n + 2) if r % 2 == 1]
        V = []
        for r in ev_req:
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q) == 1:
                    V.append(r * x)
                    break
        while len(V) < even_cnt:
            x = 10 ** 50 + rng.randrange(1, 10 ** 12)
            if gcd(x, q) == 1 and 2 * x not in V:
                V.append(2 * x)
        for r in od_req:
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, q) == 1:
                    V.append(r * x)
                    break
        while len(V) < n:
            x = 10 ** 50 + rng.randrange(1, 10 ** 12)
            if gcd(x, q) == 1 and x not in V:
                V.append(x)

        assert len(V) == n and sum(1 for v in V if v % 2 == 1) == odd_cnt
        for r in range(1, n + 2):
            assert any(v % r == 0 for v in V)
        phi_q = euler_phi(q)
        u_sum = sum(H_q_formula(q, gcd(v, q), n) for v in V)
        assert u_sum > phi_q  # Raw R_q union bound fails!

        # Verify stage-last mod-4 CRT-Distortion with standard delta = (0, 1/2, 1/2, 1/2) crushes it < 0.55!
        deltas = [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]
        tot_L, Ls, cov_mass, mu = crt_distortion_verified(V, q, n, perm, deltas)
        assert tot_L == expected_L < Fraction(11, 20)
        # Confirm explicit exact rational lonely witness exists in support of mu
        wit = next(a for a, w in sorted(mu.items()) if w > 0 and min_dist_at_t(V, Fraction(a, q)) >= Fraction(1, n + 1))
        assert min_dist_at_t(V, Fraction(wit, q)) >= Fraction(1, n + 1)
        summary.append((n, f"{100*odd_cnt/n:.1f}%", f"{u_sum}/{phi_q}", str(tot_L), f"{wit}/{q}"))

    print(f"  PASS: All 4 Boss #1 45%-48% odd-tail 10^50 slivers crushed < 0.55: {summary}.")


def main() -> None:
    t0 = time.perf_counter()
    check_1_balanced_boss2_40()
    check_2_extreme_boss2_beats_all_uniform_sieves()
    check_3_karamata_lorentz_tchen_multipack()
    check_4_honest_residue_free_boundary()
    check_5_pr114_g2_sharpness_obstruction()
    check_6_boss1_g2_sliver_crushed_by_crt_distortion()
    dt = time.perf_counter() - t0
    print(f"\nALL 6/6 CHECKS PASSED (100% exact int/Fraction) in {dt:.2f}s.")


if __name__ == "__main__":
    main()
