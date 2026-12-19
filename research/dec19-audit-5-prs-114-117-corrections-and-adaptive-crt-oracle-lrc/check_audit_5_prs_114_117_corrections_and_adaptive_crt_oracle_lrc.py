#!/usr/bin/env python3
"""
Exact int/Fraction adversarial verification suite for:
  Audit #5 & Corrections Record (PRs #114-#117) and Audit-Born Theorem U1
  (Adaptive-delta* Complete CRT-Distortion Oracle with Dead-Fibre Pruning on G_q).

Zero floating-point trust in any assertion; all arithmetic in exact int/Fraction.
Run under: python3 -B -W error check_audit_5_prs_114_117_corrections_and_adaptive_crt_oracle_lrc.py
"""

from collections import Counter
from fractions import Fraction
import itertools
from math import gcd, lcm
import random
import time


# ---------------------------------------------------------------------------
# Exact arithmetic primitives (100% self-contained)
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
    """Deterministic Miller-Rabin (exact for all m < 3.3e24)."""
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


def dist_torus(x: Fraction) -> Fraction:
    q = x.numerator // x.denominator
    r = x - q
    return r if r <= Fraction(1, 2) else 1 - r


def exact_g_measure(V: list[int], delta: Fraction) -> Fraction:
    """Exact Lebesgue measure mu({t in [0,1) : min_{v in V} ||vt||_T >= delta})."""
    if delta > Fraction(1, 2):
        return Fraction(0)
    if not V:
        return Fraction(1)
    bad = []
    for v in V:
        for k in range(v + 1):
            a = max(Fraction(0), Fraction(k, v) - delta / v)
            b = min(Fraction(1), Fraction(k, v) + delta / v)
            if a < b:
                bad.append((a, b))
    bad.sort()
    merged = []
    for a, b in bad:
        if merged and a <= merged[-1][1]:
            if b > merged[-1][1]:
                merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return Fraction(1) - sum(b - a for a, b in merged)


def exact_orbit_union_measure(T: list[int], g: int, delta: Fraction) -> Fraction:
    """Exact mu(bigcup_{j=0}^{g-1} (G_T(delta) - j/g)) via exact breakpoint integration."""
    pts = {Fraction(0), Fraction(1)}
    for v in T:
        for k in range(v + 1):
            for j in range(g):
                sh = Fraction(j, g)
                for sgn in (-1, 1):
                    p = (Fraction(k, v) + sgn * delta / v - sh)
                    p = p - (p.numerator // p.denominator)
                    pts.add(p)
    s_pts = sorted(pts)
    total = Fraction(0)
    for i in range(len(s_pts) - 1):
        mid = (s_pts[i] + s_pts[i + 1]) / 2
        if any(all(dist_torus(v * (mid + Fraction(j, g))) >= delta for v in T) for j in range(g)):
            total += s_pts[i + 1] - s_pts[i]
    return total


def exact_shift_inter_measure(T: list[int], shift: Fraction, delta: Fraction) -> Fraction:
    """Exact mu(G_T(delta) cap (G_T(delta) - shift))."""
    pts = {Fraction(0), Fraction(1)}
    for v in T:
        for k in range(v + 1):
            for sh in (Fraction(0), shift):
                for sgn in (-1, 1):
                    p = Fraction(k, v) + sgn * delta / v - sh
                    p = p - (p.numerator // p.denominator)
                    pts.add(p)
    s_pts = sorted(pts)
    total = Fraction(0)
    for i in range(len(s_pts) - 1):
        mid = (s_pts[i] + s_pts[i + 1]) / 2
        ok1 = all(dist_torus(v * mid) >= delta for v in T)
        ok2 = all(dist_torus(v * (mid + shift)) >= delta for v in T)
        if ok1 and ok2:
            total += s_pts[i + 1] - s_pts[i]
    return total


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


def crt_distortion_verified(
    V: list[int],
    q: int,
    n: int,
    order_primes: list[tuple[int, int, int]],
    deltas: list[Fraction],
) -> tuple[Fraction, list[Fraction], Fraction]:
    s = len(order_primes)
    coords = [[y for y in range(1, pb) if gcd(y, pb) == 1] for _, _, pb in order_primes]
    stage_runners: list[list[tuple[int, int, int, int]]] = [[] for _ in range(s)]
    for v in V:
        g = gcd(v, q)
        if g == q:
            return Fraction(1), [Fraction(1)] + [Fraction(0)] * (s - 1), Fraction(1)
        qp = q // g
        k = (qp - 1) // (n + 1)
        if k == 0:
            continue
        lj = max(j for j, (p, b, pb) in enumerate(order_primes) if euler_phi(gcd(qp, pb)) > 1)
        stage_runners[lj].append((v, g, qp, k))

    mu: dict[int, Fraction] = {0: Fraction(1)}
    L_list: list[Fraction] = []
    mod_so_far = 1
    for j in range(s):
        p, b, pb = order_primes[j]
        dj = deltas[j]
        cj = Fraction(1, 1 - dj)
        phi_pb = len(coords[j])
        new_mod = mod_so_far * pb
        inv_m = pow(mod_so_far, -1, pb) if mod_so_far > 1 else 1
        new_mu: dict[int, Fraction] = {}
        L_j = Fraction(0)
        for r_prev, w in mu.items():
            if w == 0:
                continue
            cov = set()
            for y in coords[j]:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                a_test = a_cur if (q % 2 == 1 or new_mod % 2 == 0 or a_cur % 2 == 1) else a_cur + new_mod
                for v, g, qp, k in stage_runners[j]:
                    r = ((v // g) * a_test) % qp
                    if min(r, qp - r) * (n + 1) < qp:
                        cov.add(y)
                        break
            alpha = Fraction(len(cov), phi_pb)
            if alpha > dj:
                L_j += cj * (alpha - dj) * w
            f_sum = Fraction(0)
            for y in coords[j]:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                wt = w / phi_pb
                if y in cov:
                    w_new = Fraction(0) if alpha <= dj else ((alpha - dj) / (alpha * (1 - dj))) * wt
                else:
                    w_new = min(Fraction(1, 1 - alpha), cj) * wt
                assert Fraction(0) <= w_new <= cj * wt
                new_mu[a_cur] = w_new
                f_sum += w_new
            assert f_sum == w
        mu = new_mu
        mod_so_far = new_mod
        L_list.append(L_j)
    assert sum(mu.values()) == Fraction(1)
    for a, w in mu.items():
        assert mu.get(q - a, Fraction(0)) == w
    cov_mass = sum(
        w for a, w in mu.items()
        if any(min((v * a) % q, q - (v * a) % q) * (n + 1) < q for v in V)
    )
    assert cov_mass <= sum(L_list)
    return sum(L_list), L_list, cov_mass


def karamata_lt_feasible(
    g_counts: dict[int, int],
    K_dict: dict[int, int],
    q: int,
    n: int,
    order_primes: list[tuple[int, int, int]],
    deltas: list[Fraction],
    enforce_pigeonhole: bool = True,
) -> tuple[Fraction, list[Fraction]]:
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
        lj = -1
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
                lj = j
        m_g = 1
        for i in range(lj):
            m_g *= gcd(qp, order_primes[i][2])
        phi_mg = euler_phi(m_g)
        N_g = 2 * phi_qp_k * cnt
        K_min = (N_g + phi_mg - 1) // phi_mg
        K_g = K_dict[g]
        if enforce_pigeonhole:
            assert K_g >= K_min, f"Pigeonhole violated at g={g}: K_g={K_g} < K_min={K_min}"
        p_j = order_primes[lj][0]
        w_cyl = Fraction(1, euler_phi(p_j ** exps[lj]))
        p_one = Fraction(1)
        for i in range(lj):
            if exps[i] > 0 and euler_phi(order_primes[i][0] ** exps[i]) > 1:
                p_one *= cs[i] / euler_phi(order_primes[i][0] ** exps[i])
        u_bar = min(Fraction(1), Fraction(N_g, K_g) * p_one)
        stage_items[lj].append((K_g * w_cyl, u_bar))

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
            u_nx = items[idx + 1][1] if idx + 1 < len(items) else Fraction(0)
            if s_acc > dj:
                exp_val += (u_i - u_nx) * (s_acc - dj)
        L_list.append(cj * exp_val)
    return sum(L_list), L_list


def adaptive_crt_oracle(
    V: list[int],
    q: int,
    n: int,
    order_primes: list[tuple[int, int, int]],
) -> tuple[Fraction, list[Fraction], list[Fraction], dict[int, Fraction]]:
    r"""
    Audit-Born Theorem U1: Adaptive-delta* Complete CRT-Distortion Oracle
    with Dead-Fibre Pruning on G_q.
    Satisfies exact conservation sum(L_dead) + sum(mu.values()) == 1,
    supp(mu) == G_q \ bigcup S_q(v), and sum(L_dead) < 1 <=> R_q has a witness.
    """
    s = len(order_primes)
    coords = [[y for y in range(1, pb) if gcd(y, pb) == 1] for _, _, pb in order_primes]
    stage_runners: list[list[tuple[int, int, int, int]]] = [[] for _ in range(s)]
    for v in V:
        g = gcd(v, q)
        if g == q:
            return Fraction(1), [Fraction(1)] + [Fraction(0)] * (s - 1), [Fraction(0)] * s, {}
        qp = q // g
        k = (qp - 1) // (n + 1)
        if k == 0:
            continue
        lj = max(j for j, (p, b, pb) in enumerate(order_primes) if euler_phi(gcd(qp, pb)) > 1)
        stage_runners[lj].append((v, g, qp, k))

    mu: dict[int, Fraction] = {0: Fraction(1)}
    L_dead: list[Fraction] = []
    deltas_star: list[Fraction] = []
    mod_so_far = 1
    for j in range(s):
        p, b, pb = order_primes[j]
        phi_pb = len(coords[j])
        new_mod = mod_so_far * pb
        inv_m = pow(mod_so_far, -1, pb) if mod_so_far > 1 else 1
        fibre_info = {}
        max_partial = Fraction(0)
        for r_prev, w in mu.items():
            if w == 0:
                continue
            cov = set()
            for y in coords[j]:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                a_test = a_cur if (q % 2 == 1 or new_mod % 2 == 0 or a_cur % 2 == 1) else a_cur + new_mod
                for v, g, qp, k in stage_runners[j]:
                    r = ((v // g) * a_test) % qp
                    if min(r, qp - r) * (n + 1) < qp:
                        cov.add(y)
                        break
            alpha = Fraction(len(cov), phi_pb)
            fibre_info[r_prev] = (w, cov, alpha)
            if alpha < 1 and alpha > max_partial:
                max_partial = alpha
        deltas_star.append(max_partial)
        new_mu: dict[int, Fraction] = {}
        L_j = Fraction(0)
        for r_prev, (w, cov, alpha) in fibre_info.items():
            if alpha == 1:
                L_j += w
                continue
            uncov = [y for y in coords[j] if y not in cov]
            assert len(uncov) > 0
            w_each = w / len(uncov)
            for y in uncov:
                a_cur = y if mod_so_far == 1 else r_prev + mod_so_far * (((y - r_prev) * inv_m) % pb)
                new_mu[a_cur] = w_each
        mu = new_mu
        mod_so_far = new_mod
        L_dead.append(L_j)

    tot_dead = sum(L_dead)
    assert tot_dead + sum(mu.values()) == Fraction(1)
    # Verify exact witness purity and exact support equality!
    R = [a for a in range(1, q) if gcd(a, q) == 1]
    true_witnesses = {a for a in R if all(min((v * a) % q, q - (v * a) % q) * (n + 1) >= q for v in V)}
    assert set(mu.keys()) == true_witnesses
    assert all(w > 0 for w in mu.values())
    assert (tot_dead < 1) == (len(true_witnesses) > 0)
    return tot_dead, L_dead, deltas_star, mu


# ---------------------------------------------------------------------------
# Check 1: PR #114 Adversarial Boundary Audit
# ---------------------------------------------------------------------------

def check_1_audit_pr114() -> None:
    print("[Check 1] Audit PR #114: g-Orbit Union Coupling & Half-Shift / g=3 Boundary Cases")
    # 1. Half-Shift Doubling at boundary delta = 1/4 (2*delta = 1/2!)
    for T in ([1, 3], [3, 5], [1, 5, 7]):
        d = Fraction(1, 4)
        mu_u2 = exact_orbit_union_measure(T, 2, d)
        assert mu_u2 == 2 * exact_g_measure(T, d) - exact_g_measure(T, 2 * d)
    # 2. Boundary delta = 1/3 (2*delta = 2/3 > 1/2 => g_T(2*delta) = 0!)
    for T in ([1, 3], [1, 5]):
        d = Fraction(1, 3)
        mu_u2 = exact_orbit_union_measure(T, 2, d)
        assert exact_g_measure(T, 2 * d) == 0
        assert mu_u2 == 2 * exact_g_measure(T, d)
    # 3. Non-odd T (contains even runner v=2): Half-Shift Doubling FAILS (must require T odd!),
    #    while Universal Coupling Inequality STILL HOLDS unconditionally!
    T_even = [2, 3]
    d = Fraction(1, 5)
    mu_u2_ev = exact_orbit_union_measure(T_even, 2, d)
    assert mu_u2_ev != 2 * exact_g_measure(T_even, d) - exact_g_measure(T_even, 2 * d)
    S = [2, 4, 6]
    assert exact_g_measure(S + T_even, d) >= max(Fraction(0), exact_g_measure(S, d) + mu_u2_ev - 1) / 2
    # 4. g=3 exact identity at boundary delta = 1/6 (3*delta = 1/2) & delta = 1/5 (3*delta = 3/5 > 1/2 -> g_T(3d)=0!)
    for T3 in ([1, 2], [2, 4], [1, 5]):
        for d in (Fraction(1, 6), Fraction(1, 5), Fraction(1, 8)):
            mu_u3 = exact_orbit_union_measure(T3, 3, d)
            g1 = exact_g_measure(T3, d)
            c13 = exact_shift_inter_measure(T3, Fraction(1, 3), d)
            g3 = exact_g_measure(T3, 3 * d)  # = 0 when 3*d > 1/2!
            assert mu_u3 == 3 * g1 - 3 * c13 + g3, f"g=3 failed on {T3}, d={d}"
    print("  PASS: PR #114 verified across boundary delta=1/4, 1/3, 1/6, 1/5 & non-coprime T (boundary note: g_T(g*delta):=0 when g*delta > 1/2).")


# ---------------------------------------------------------------------------
# Check 2: PR #115 Adversarial Boundary Audit
# ---------------------------------------------------------------------------

def check_2_audit_pr115() -> None:
    print("[Check 2] Audit PR #115: Small-n, r=1..3 Primorials, and Theorem 3(1) Sharpness Failure Boundaries")
    # 1. Theorem 1(3) lcm(M_{n+1}) == L_{n+1} at small boundaries n = 2..100
    for n in range(2, 101):
        M0 = (n + 1) // 2 + 1
        l_up = 1
        for r in range(M0, n + 2):
            l_up = lcm(l_up, r)
        l_all = 1
        for r in range(1, n + 2):
            l_all = lcm(l_all, r)
        assert l_up == l_all
    # 2. Theorem 2 at small r = 1, 2, 3 (P_1=2, P_2=6, P_3=30) AND degenerate q = n+1 (H_q(1) = 0!)
    for r, P_r, p_next, q, n in [
        (1, 2, 3, 6, 2),       # q = 3*(2+1) -> wait: 6 <= 9!
        (1, 2, 3, 4, 3),       # q = n+1 => H_4(1) = 0!
        (2, 6, 5, 18, 4),      # 18 <= 5*5 = 25
        (3, 30, 7, 60, 10),    # 60 <= 7*11 = 77
    ]:
        assert q % P_r == 0 and q <= p_next * (n + 1)
        R = [a for a in range(1, q) if gcd(a, q) == 1]
        for g in range(1, q):
            if q % g != 0:
                continue
            h_f = H_q_formula(q, g, n)
            h_bf = sum(1 for a in R if min((g * a) % q, q - (g * a) % q) * (n + 1) < q)
            assert h_f == h_bf
            if g == 1:
                assert h_f <= 2
            elif g < p_next:
                assert h_f <= 2 * (p_next - 1)
            else:
                assert h_f == 0
    assert H_q_formula(4, 1, 3) == 0
    # 3. Theorem 3(1) exact boundary sharpness failure: v = 2*m*n passes, v = 2*m*n + m FAILS!
    for n, m in [(2, 1), (3, 1), (4, 2), (10, 3), (10, 5), (25, 12)]:
        t_s = Fraction(2 * n + 1, 2 * m * (n + 1))
        d = Fraction(1, n + 1)
        assert dist_torus(t_s * (2 * m)) == d
        assert dist_torus(t_s * (2 * m * n)) == d
        assert dist_torus(t_s * (2 * m * n + m)) < d
        if m >= 2:
            v_nm = 2 * (n + 1 - m)
            while v_nm % m != 1:
                v_nm -= 1
            assert dist_torus(t_s * v_nm) >= d
            if v_nm + m <= 2 * (n + 1):
                assert dist_torus(t_s * (v_nm + m)) < d
    print("  PASS: PR #115 verified at n=2..100, r=1..3 & q=n+1, and exact sharpness failure at v=2mn+m.")


# ---------------------------------------------------------------------------
# Check 3: PR #116 Adversarial Boundary Audit
# ---------------------------------------------------------------------------

def check_3_audit_pr116() -> None:
    print("[Check 3] Audit PR #116: Degenerate CRT Tuples (g=q, k=0, odd q, cubes) & Squarefree Law r=1..60")
    checked_pairs = 0
    checked_triples = 0
    for q_e, n_e, runners_e in [
        (105, 10, [105, 1, 3, 5, 7, 15, 21, 35]),          # odd q + g=q + k=0
        (216, 20, [216, 1, 2, 3, 4, 6, 8, 9, 12, 18, 27]),  # prime cubes 2^3 * 3^3!
        (420, 40, [420, 14, 15, 20, 21, 10, 6, 3, 1]),      # mixed g=q, k=0, active
    ]:
        R = [a for a in range(1, q_e) if gcd(a, q_e) == 1]
        S = [{a for a in R if min((v * a) % q_e, q_e - (v * a) % q_e) * (n_e + 1) < q_e} for v in runners_e]
        for i in range(len(runners_e)):
            for j in range(i, len(runners_e)):
                assert exact_crt_k_inter(q_e, [runners_e[i], runners_e[j]], n_e) == len(S[i] & S[j])
                checked_pairs += 1
        for i in range(min(6, len(runners_e))):
            for j in range(i, min(6, len(runners_e))):
                for k_i in range(j, min(6, len(runners_e))):
                    assert exact_crt_k_inter(q_e, [runners_e[i], runners_e[j], runners_e[k_i]], n_e) == len(S[i] & S[j] & S[k_i])
                    checked_triples += 1

    # Extend Squarefree Logarithmic Prime Law verification to ALL r = 1..60 (p_60 = 281)!
    primes = [p for p in range(2, 350) if is_prime(p)]
    prime_checks = 0
    for r in range(1, 61):
        p_r, p_next = primes[r - 1], primes[r]
        for p in primes[:r]:
            m_log = 0
            pw = p
            while pw <= p_next - 1:
                m_log += 1
                pw *= p
            assert 2 * (p - 1) * m_log <= 2 * (p_r - 1)
            prime_checks += 1
    print(f"  PASS: PR #116 degenerate CRT ({checked_pairs} pairs, {checked_triples} triples, 0 discrepancies) & r=1..60 Prime Law ({prime_checks} checks) OK.")


# ---------------------------------------------------------------------------
# Check 4: PR #117 Theorem 1 Stress Audit (Odd q, Prime Cubes, Edge Deltas)
# ---------------------------------------------------------------------------

def check_4_audit_pr117_thm1() -> None:
    print("[Check 4] Audit PR #117 Theorem 1: Odd q=1155, Prime Cubes q=840 & 1890, Marginal & +-Symmetry")
    rng = random.Random(118)
    cases = [
        (1155, 100, [(11, 1, 11), (7, 1, 7), (5, 1, 5), (3, 1, 3)]),
        (840, 80, [(7, 1, 7), (5, 1, 5), (3, 1, 3), (2, 3, 8)]),
        (840, 80, [(7, 1, 7), (2, 3, 8), (5, 1, 5), (3, 1, 3)]),
        (1890, 200, [(7, 1, 7), (5, 1, 5), (3, 3, 27), (2, 1, 2)]),
        (1890, 200, [(2, 1, 2), (7, 1, 7), (5, 1, 5), (3, 3, 27)]),
    ]
    for q_t, n_t, pp_t in cases:
        V = []
        for i in range(n_t):
            g = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12][i % 11]
            if q_t % g != 0:
                g = 1
            qp = q_t // g
            while True:
                x = 10 ** 20 + rng.randrange(1, 10 ** 8)
                if gcd(x, qp) == 1 and (g * x) not in V:
                    V.append(g * x)
                    break
        for ds in ([Fraction(0)] * len(pp_t), [Fraction(0)] + [Fraction(1, 2)] * (len(pp_t) - 1)):
            tot, Ls, cov_m = crt_distortion_verified(V, q_t, n_t, pp_t, ds)
            assert cov_m <= tot
    print("  PASS: PR #117 Theorem 1 passed 10/10 odd-q / prime-cube / zero-delta stress runs (exact marginal, density cap, +-symmetry OK).")


# ---------------------------------------------------------------------------
# Check 5: PR #117 Theorem 2 Pigeonhole Correction + Concrete Verified Replacement
# ---------------------------------------------------------------------------

def check_5_pr117_thm2_pigeonhole_correction() -> None:
    print("[Check 5] CORRECTION to PR #117 Check 3: Pigeonhole Floor K_g >= ceil(N_g/phi(m_g)) + Real 10^50 V_real")
    # Part A: Reproduce the 4 Pigeonhole violations from PR #117 Check 3 (K=1 infeasible!)
    pr117_cases = [
        ("Boss2-40", {1: 18, 2: 4, 3: 3, 4: 1, 5: 1, 6: 6}, 420, 40, [(5, 1, 5), (3, 1, 3), (2, 2, 4), (7, 1, 7)], 3),
        ("q=2310", {1: 140}, 2310, 200, [(2, 1, 2), (5, 1, 5), (7, 1, 7), (3, 1, 3), (11, 1, 11)], 6),
        ("P_6=30030", {1: 1100}, 30030, 2000, [(2, 1, 2), (3, 1, 3), (5, 1, 5), (7, 1, 7), (11, 1, 11), (13, 1, 13)], 5),
        ("P_7=510510", {1: 18000}, 510510, 30000, [(2, 1, 2), (3, 1, 3), (5, 1, 5), (7, 1, 7), (11, 1, 11), (13, 1, 13), (17, 1, 17)], 7),
    ]
    for _name, gc, q, n, pp, expected_k1_min in pr117_cases:
        # Check g = 1 minimum Pigeonhole multiplicity
        qp = q
        lj = max(j for j, (p, b, pb) in enumerate(pp) if euler_phi(gcd(qp, pb)) > 1)
        m1 = 1
        for i in range(lj):
            m1 *= gcd(qp, pp[i][2])
        N1 = 2 * gc[1]  # phi_q(k_1) = 1
        K1_min = (N1 + euler_phi(m1) - 1) // euler_phi(m1)
        assert K1_min == expected_k1_min > 1

    # Part B: Verify Pigeonhole-feasible Boss2-40 still beats union bound (140/96 = 1.458 -> 7/6 = 1.167)!
    g40 = {1: 18, 2: 4, 3: 3, 4: 1, 5: 1, 6: 6, 12: 2, 20: 1, 21: 1, 28: 1, 30: 1, 35: 1}
    pp_40 = [(7, 1, 7), (5, 1, 5), (2, 2, 4), (3, 1, 3)]
    K_min_40 = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 2, 12: 1, 20: 1, 21: 1, 28: 1, 30: 1, 35: 1}
    tot_b40, _ = karamata_lt_feasible(g40, K_min_40, 420, 40, pp_40, [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0)], True)
    assert tot_b40 == Fraction(7, 6) < Fraction(140, 96)

    # Part C: Construct a REAL concrete 10^50-height speed set V_real (n=40, q=420, union=104/96=1.0833 > 1)
    # whose DIRECTLY MEASURED K_g == 1 for ALL active classes, and certify sum L_j = 5/6 < 1 via Theorem 2!
    ord_p = [(7, 1, 7), (2, 2, 4), (5, 1, 5), (3, 1, 3)]
    V_real = []
    # 24 coprimes covering all 24 +-pairs mod 140 (exact K_1 == 1!)
    U140_half = [u for u in range(1, 70) if gcd(u, 140) == 1]
    assert len(U140_half) == 24
    for u in U140_half:
        x = 10 ** 50 * 420 + u
        while gcd(x, 420) != 1:
            x += 140
        V_real.append(x)
    # 4 runners with g=2 (distinct +-pairs mod 70 -> K_2 == 1)
    for u in [u for u in range(1, 35) if gcd(u, 70) == 1][:4]:
        x = 10 ** 50 * 210 + u
        while gcd(x, 210) != 1:
            x += 70
        V_real.append(2 * x)
    # 2 runners with g=3 (qp=140, m_3=28, k=3, I={1,3,137,139}; vp in {1, 5} gives disjoint residues mod 28 -> K_3 == 1)
    for u in (1, 5):
        x = 10 ** 50 * 140 + u
        while gcd(x, 140) != 1:
            x += 28
        V_real.append(3 * x)
    # 1 runner with g=5 (qp=84, m_5=28, k=2 -> K_5 == 1)
    x5 = 10 ** 50 * 84 + 1
    while gcd(x5, 84) != 1:
        x5 += 28
    V_real.append(5 * x5)
    # 2 runners with g=6 (qp=70, m_6=14, k=1; vp in {1, 3} disjoint mod 14 -> K_6 == 1)
    for u in (1, 3):
        x = 10 ** 50 * 70 + u
        while gcd(x, 70) != 1:
            x += 14
        V_real.append(6 * x)
    # 7 runners with g=12 (0 hits on R_420!)
    for u in [u for u in range(1, 35) if gcd(u, 35) == 1][:7]:
        V_real.append(12 * (10 ** 50 * 35 + u))

    assert len(V_real) == 40 and len(set(V_real)) == 40
    union_real = sum(H_q_formula(420, gcd(v, 420), 40) for v in V_real)
    assert union_real == 104 > 96  # Strictly beats PR #115 union bound (104/96 = 1.0833 > 1)!

    # DIRECTLY MEASURE K_g from V_real (zero assumptions!)
    K_measured: dict[int, int] = {}
    g_cnts_real = Counter(gcd(v, 420) for v in V_real)
    for g in g_cnts_real:
        qp = 420 // g
        k = (qp - 1) // 41
        if k == 0:
            K_measured[g] = 1
            continue
        lj = max(j for j, (p, b, pb) in enumerate(ord_p) if euler_phi(gcd(qp, pb)) > 1)
        mg = 1
        for i in range(lj):
            mg *= gcd(qp, ord_p[i][2])
        I_qpk = I_set(qp, k)
        cnt_r: Counter[int] = Counter()
        for v in V_real:
            if gcd(v, 420) != g:
                continue
            vp_inv = pow(v // g, -1, qp)
            for b in I_qpk:
                cnt_r[(vp_inv * b) % mg] += 1
        K_measured[g] = max(cnt_r.values())
    assert all(k_val == 1 for k_val in K_measured.values())

    # Certify V_real via Karamata-LT Theorem 2 with MEASURED K_g == 1 (100% Pigeonhole feasible!)
    tot_real, Ls_real = karamata_lt_feasible(
        dict(g_cnts_real), K_measured, 420, 40, ord_p,
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2)],
        enforce_pigeonhole=True,
    )
    assert tot_real == Fraction(5, 6) < 1 and Ls_real == [Fraction(0), Fraction(0), Fraction(1, 3), Fraction(1, 2)]
    print(f"  PASS: Pigeonhole floor K_min=(3,6,5,7) confirmed; Boss2-40 feasible=7/6<140/96; CONCRETE 10^50 V_real (union=104/96>1, measured K_g=1) certified at {tot_real} < 1!")


# ---------------------------------------------------------------------------
# Check 6: Audit-Born Theorem U1 — Adaptive-delta* Complete CRT-Distortion Oracle
# ---------------------------------------------------------------------------

def check_6_adaptive_crt_complete_oracle() -> None:
    print("[Check 6] Audit-Born Theorem U1: Adaptive-delta* Complete CRT-Distortion Oracle (Zero False Negatives)")
    # 1. PR #115 Balanced-Boss2-40: certify across ALL 24 permutations of [7, 5, 4, 3]!
    big_p = []
    c = 10 ** 12 + 39
    while len(big_p) < 40:
        if gcd(c, 420) == 1 and is_prime(c):
            big_p.append(c)
        c += 2
    V40 = [r * big_p[i] for i, r in enumerate(range(21, 42))] + [6 * big_p[21 + j] for j in range(6)] + [big_p[27 + j] for j in range(13)]
    pp420 = [(7, 1, 7), (5, 1, 5), (2, 2, 4), (3, 1, 3)]
    for perm in itertools.permutations(pp420):
        tot_d, _, _, _ = adaptive_crt_oracle(V40, 420, 40, list(perm))
        assert tot_d < 1
    tot_7543, _, _, _ = adaptive_crt_oracle(V40, 420, 40, pp420)
    assert tot_7543 == Fraction(1, 12)

    # 2. Both exact PR #117 Check 2 Extreme 10^50 Boss #2 instances (extra=0.35 and 0.40):
    #    Fixed-delta on [7,25,3,4] FAILS (>1) on both, while Adaptive-delta* crushes both perms far below PR #117!
    rng = random.Random(20261220)
    expected_ext = [
        (0.35, Fraction(12053, 12012), Fraction(3085, 4004), Fraction(97, 154), Fraction(929, 1200)),
        (0.40, Fraction(1261, 1260), Fraction(193, 252), Fraction(53, 88), Fraction(169, 198)),
    ]
    for extra_frac, exp_fix, exp_ad1, exp_ad2, pr117_best in expected_ext:
        V_ex = []
        for r in range(101, 202):
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, 2100) == 1:
                    V_ex.append(r * x)
                    break
        for j in range(int(200 * extra_frac)):
            g_add = [6, 5, 7, 10][j % 4]
            while True:
                x = 10 ** 50 + rng.randrange(1, 10 ** 12)
                if gcd(x, 2100) == 1:
                    V_ex.append(g_add * x)
                    break
        while len(V_ex) < 200:
            x = 10 ** 50 + rng.randrange(1, 10 ** 12)
            if gcd(x, 2100) == 1 and x not in V_ex:
                V_ex.append(x)
        tot_fix, _, _ = crt_distortion_verified(
            V_ex, 2100, 200,
            [(7, 1, 7), (5, 2, 25), (3, 1, 3), (2, 2, 4)],
            [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        )
        assert tot_fix == exp_fix > 1
        tot_ad1, _, _, _ = adaptive_crt_oracle(V_ex, 2100, 200, [(7, 1, 7), (5, 2, 25), (3, 1, 3), (2, 2, 4)])
        tot_ad2, _, _, _ = adaptive_crt_oracle(V_ex, 2100, 200, [(3, 1, 3), (2, 2, 4), (5, 2, 25), (7, 1, 7)])
        assert tot_ad1 == exp_ad1 < pr117_best < 1
        assert tot_ad2 == exp_ad2 < tot_ad1 < 1

    # 3. 100%-Exhausted R_2100 Tiling Attack (24 multiples of 10): must return EXACT L_dead == 1!
    U210_half = [u for u in range(1, 105) if gcd(u, 210) == 1]
    V_tile = [10 * (10 ** 50 * 210 + u) for u in U210_half]
    cand = 10 ** 50 + 1
    while len(V_tile) < 200:
        if gcd(cand, 2100) == 1:
            V_tile.append(cand)
        cand += 2
    tot_dead_tile, _, _, mu_tile = adaptive_crt_oracle(V_tile, 2100, 200, [(7, 1, 7), (5, 2, 25), (3, 1, 3), (2, 2, 4)])
    assert tot_dead_tile == Fraction(1) and len(mu_tile) == 0

    print(f"  PASS: 24/24 perms certified on Boss2-40; Extreme Boss#2: fixed=1261/1260>1 -> Adaptive={tot_ad1} & {tot_ad2}; 100%-tiled R_2100 returns exact 1.")


def main() -> None:
    t0 = time.perf_counter()
    check_1_audit_pr114()
    check_2_audit_pr115()
    check_3_audit_pr116()
    check_4_audit_pr117_thm1()
    check_5_pr117_thm2_pigeonhole_correction()
    check_6_adaptive_crt_complete_oracle()
    dt = time.perf_counter() - t0
    print(f"\nALL 6/6 AUDIT #5 CHECKS PASSED (100% exact int/Fraction) in {dt:.2f}s.")


if __name__ == "__main__":
    main()
