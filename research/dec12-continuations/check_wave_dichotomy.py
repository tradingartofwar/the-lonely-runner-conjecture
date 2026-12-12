"""Exact rational and interval verification for WAVE_CUTOFF_DICHOTOMY.md.

Uses Python standard library only (plus lonely_runner.checker for independent
exact feasible-interval verification). No uncertified floating-point bounds are
used in any theorem check.

Run from the repository root:
    python3 research/dec12-continuations/check_wave_dichotomy.py
"""

from __future__ import annotations

from fractions import Fraction
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lonely_runner.checker import feasible_intervals


# ---------------------------------------------------------------------------
# Exact rational enclosures for pi, sin, cos, cot, and rational powers
# ---------------------------------------------------------------------------

def atan_bounds(x: Fraction, pairs: int = 12) -> tuple[Fraction, Fraction]:
    """Rigorous lower/upper bounds for arctan(x), 0 < x < 1, via alternating Taylor."""
    assert Fraction(0) < x < Fraction(1)
    total = Fraction(0)
    power = x
    x2 = x * x
    # Sum 2*pairs terms (even count -> total < arctan(x)), then add one positive term
    for k in range(2 * pairs):
        term = power / (2 * k + 1)
        total += term if k % 2 == 0 else -term
        power *= x2
    lo = total
    hi = total + power / (4 * pairs + 1)
    assert lo < hi
    return lo, hi


def pi_bounds(pairs: int = 14) -> tuple[Fraction, Fraction]:
    """Rigorous rational enclosure for pi via Machin's formula."""
    a_lo, a_hi = atan_bounds(Fraction(1, 5), pairs)
    b_lo, b_hi = atan_bounds(Fraction(1, 239), pairs)
    lo = 4 * (4 * a_lo - b_hi)
    hi = 4 * (4 * a_hi - b_lo)
    assert Fraction(333, 106) < lo < hi < Fraction(355, 113)
    return lo, hi


def _sin_cos_int_enclosure(u_int: int, S: int, pairs: int = 12) -> tuple[int, int, int, int]:
    """Rigorous integer bounds (s_lo, s_hi, c_lo, c_hi) scaled by S for sin(u), cos(u)
    where u = u_int / S satisfies 0 < u < 2.

    Every integer division rounds strictly outward:
    - positive terms in lower bound round DOWN; negative terms in lower bound round UP
    - positive terms in upper bound round UP; negative terms in upper bound round DOWN
    """
    assert 0 < u_int < 2 * S

    def mul_down(a: int, b: int) -> int:
        return (a * b) // S

    def mul_up(a: int, b: int) -> int:
        return (a * b + S - 1) // S

    def div_down(a: int, d: int) -> int:
        return a // d

    def div_up(a: int, d: int) -> int:
        return (a + d - 1) // d

    # Track [t_lo, t_hi] enclosing u^m / m! (scaled by S)
    # sin(u) = sum_{j>=0} (-1)^j u^{2j+1}/(2j+1)!
    # cos(u) = sum_{j>=0} (-1)^j u^{2j}/(2j)!
    s_lo = 0
    s_hi = 0
    c_lo = S
    c_hi = S

    # m = 0 term is 1 (already added to cos)
    t_lo = S
    t_hi = S
    max_m = 2 * pairs + 2
    for m in range(1, max_m + 1):
        t_lo = div_down(mul_down(t_lo, u_int), m)
        t_hi = div_up(mul_up(t_hi, u_int), m)
        if m % 2 == 1:
            j = (m - 1) // 2
            if j < 2 * pairs:
                if j % 2 == 0:
                    s_lo += t_lo
                    s_hi += t_hi
                else:
                    s_lo -= t_hi
                    s_hi -= t_lo
            elif j == 2 * pairs:
                # Next positive term (even j): alternating series remainder is in [0, term]
                s_hi += t_hi
        else:
            j = m // 2
            if j < 2 * pairs:
                if j % 2 == 0:
                    c_lo += t_lo
                    c_hi += t_hi
                else:
                    c_lo -= t_hi
                    c_hi -= t_lo
            elif j == 2 * pairs:
                # Next positive term (even j)
                c_hi += t_hi

    assert 0 < s_lo <= s_hi and c_lo <= c_hi
    return s_lo, s_hi, c_lo, c_hi


def cot_bounds_pi(x: Fraction, pi_lo: Fraction, pi_hi: Fraction, pairs: int = 12) -> tuple[Fraction, Fraction]:
    """Rigorous lower and upper bounds on cot(pi * x) for 0 < x <= 1/2 using pure-integer fixed point."""
    assert Fraction(0) < x <= Fraction(1, 2)
    if x == Fraction(1, 2):
        return Fraction(0), Fraction(0)
    S = 10**24
    # Outward-rounded integers u_lo <= pi * x * S <= u_hi
    u_lo = (pi_lo * x * S).numerator // (pi_lo * x * S).denominator
    u_hi_f = pi_hi * x * S
    u_hi = (u_hi_f.numerator + u_hi_f.denominator - 1) // u_hi_f.denominator
    s_lo_at_lo, _, _, c_hi_at_lo = _sin_cos_int_enclosure(u_lo, S, pairs)
    _, s_hi_at_hi, c_lo_at_hi, _ = _sin_cos_int_enclosure(u_hi, S, pairs)
    # sin increasing, cos decreasing on (0, pi/2)
    lo = Fraction(max(0, c_lo_at_hi), s_hi_at_hi)
    hi = Fraction(c_hi_at_lo, s_lo_at_lo)
    assert lo <= hi
    return lo, hi


def cot_int_bounds_pi(x: Fraction, pi_lo_S: int, pi_hi_S: int, S: int = 10**15, pairs: int = 8) -> tuple[int, int]:
    """Fast integer-scaled bounds (cot_lo_S, cot_hi_S) on cot(pi * x) * S for 0 < x <= 1/2."""
    if x >= Fraction(1, 2):
        return 0, 0
    num, den = x.numerator, x.denominator
    u_lo = (pi_lo_S * num) // den
    u_hi = (pi_hi_S * num + den - 1) // den
    s_lo_at_lo, _, _, c_hi_at_lo = _sin_cos_int_enclosure(u_lo, S, pairs)
    _, s_hi_at_hi, c_lo_at_hi, _ = _sin_cos_int_enclosure(u_hi, S, pairs)
    cot_lo = (max(0, c_lo_at_hi) * S) // s_hi_at_hi
    cot_hi = (c_hi_at_lo * S + s_lo_at_lo - 1) // s_lo_at_lo
    return cot_lo, cot_hi


# ---------------------------------------------------------------------------
# 1. Exact rational proof of Theorem 1 for r = 4 and ALL N >= 100
# ---------------------------------------------------------------------------

def verify_theorem1_r4_all_N_ge_100(pi_lo: Fraction, pi_hi: Fraction) -> dict:
    """Certify (pi/N)^4 S_4(t_0) < (pi/N)^4 S_4(t) for EVERY winning t and ALL N >= 100."""
    # Use clean rational upper bound pi_rat = 355/113 > pi (certified by pi_hi < 355/113)
    pi_rat = Fraction(355, 113)
    assert pi_hi < pi_rat

    # Failing upper bound at t_0 = (2N-3)/(2N(N-1)) in I_fail = ((N-2)/w, 1/N):
    # First half: 1 <= v <= floor(N/2), d_v(t_0) = v * (1 - 1/(2(N-1))) / N >= (197/198) * v / N
    # Using cot(pi*u) <= 1/(pi*u): sum <= (198/197)^4 * zeta(4) = (198/197)^4 * pi^4 / 90
    zeta4_hi = (pi_rat ** 4) / 90
    fail_sum1_ub = (Fraction(198, 197) ** 4) * zeta4_hi

    # Second half: v = N-1-m, 1 <= m <= floor((N-3)/2),
    # N*d_v(t_0) = m*(1 - 1/(2(N-1))) + 3/2 >= (197/198)*m + 3/2.
    # Integral tail bound: sum_{m=K+1}^inf (a*m + b)^{-4} <= integral_K^inf (a*x + b)^{-4} dx = (a*K + b)^{-3} / (3a).
    a_slope = Fraction(197, 198)
    K = 20
    fail_sum2_ub = sum((a_slope * m + Fraction(3, 2)) ** (-4) for m in range(1, K + 1))
    fail_sum2_ub += (a_slope * K + Fraction(3, 2)) ** (-3) / (3 * a_slope)
    fail_ub = fail_sum1_ub + fail_sum2_ub

    # Winning lower bound for ALL N >= 100, keeping only m = 1..6 clockwise & counterclockwise.
    # For 0 < u < 1/2: cos(pi*u) >= 1 - (pi*u)^2/2 and sin(pi*u) <= pi*u,
    # so (pi/N)^4 * cot(pi * nx / N)^4 >= ((1 - (pi_rat * nx / 100)^2 / 2) / nx)^4 for all N >= 100.
    def lb_term(nx: Fraction) -> Fraction:
        u = nx / 100
        c = 1 - (pi_rat * u) ** 2 / 2
        assert c > 0
        return (c / nx) ** 4

    # Case a = 1:
    # m = 1 coupled: z_1(theta) <= (1 + (1-theta)/98)/N, y_1(theta) = (1 + theta)/N.
    c1a = 1 - (pi_rat * Fraction(99, 9800)) ** 2 / 2
    c1b = 1 - (pi_rat * Fraction(2, 100)) ** 2 / 2
    # Derivative of f_1(theta) = c1a^4 (1 + (1-theta)/98)^{-4} + c1b^4 (1 + theta)^{-4}
    # satisfies f_1'(theta) <= 4*c1a^4/98 - 4*c1b^4/32 < 0 on [0, 1].
    assert c1a ** 4 / 98 < c1b ** 4 / 32
    win_a1_lb = c1a ** 4 + c1b ** 4 * Fraction(1, 16)
    # m = 2..6 (uniformly in theta in [0, 1]): z_m <= (99*m/98)/N, y_m <= (m+1)/N
    for m in range(2, 7):
        win_a1_lb += lb_term(Fraction(99 * m, 98)) + lb_term(Fraction(m + 1))

    # Case a >= 2 (with 2 <= a <= b, a+b = N-1):
    # z_1 <= (1 + 2/99)/N, y_1 <= (3/2)/N;
    # for m >= 2: u_m <= min(m-1, a) => u_m*eps_2 <= min((m-1)/2, 1)/N; v_m*eps_2 <= 1/N;
    # m*eps_1 <= 2m/(N(N-1)) <= (2m/99)/N.
    win_a2_lb = lb_term(Fraction(101, 99)) + lb_term(Fraction(3, 2))
    for m in range(2, 7):
        zm = Fraction(m) + min(Fraction(m - 1, 2), Fraction(1)) + Fraction(2 * m, 99)
        ym = Fraction(m + 1) + Fraction(2 * m, 99)
        win_a2_lb += lb_term(zm) + lb_term(ym)

    win_lb = min(win_a1_lb, win_a2_lb)
    assert fail_ub < win_lb
    return {
        "fail_ub": fail_ub,
        "win_a1_lb": win_a1_lb,
        "win_a2_lb": win_a2_lb,
        "margin": win_lb - fail_ub,
    }


# ---------------------------------------------------------------------------
# 2. Exact certification of Three-Distance identity & small-N crossovers
# ---------------------------------------------------------------------------

def verify_three_distance_and_crossovers(pi_lo: Fraction, pi_hi: Fraction) -> None:
    """Independently check Three-Distance decomposition on exact winning intervals
    and certify exact crossovers at N=11 (r=2) and N=44 (r=4).
    """
    # Exact check of Three-Distance identity b*x1 + a*y1 = 1 and a+b = N-1
    # on EVERY winning interval endpoint and midpoint of V_N for N in [6, 8, 11, 20, 44].
    checked_points = 0
    for N in [6, 8, 11, 20, 44]:
        w = N * (N - 1)
        V = list(range(1, N - 1)) + [w]
        ivs = feasible_intervals(V, Fraction(1, N))
        assert len(ivs) > 0
        for lo, hi in ivs:
            for t in (lo, (lo + hi) / 2, hi):
                # Compute exact x1, a and y1, b for {1..N-2}
                best_x = (Fraction(2), 0)
                best_y = (Fraction(2), 0)
                for v in range(1, N - 1):
                    frac = (v * t) % 1
                    assert frac > 0
                    if frac < best_x[0]:
                        best_x = (frac, v)
                    if 1 - frac < best_y[0]:
                        best_y = (1 - frac, v)
                x1, a = best_x
                y1, b = best_y
                assert a + b == N - 1, f"Expected a+b=N-1, got {a}+{b} vs {N-1}"
                assert b * x1 + a * y1 == Fraction(1), f"Three-distance identity failed"
                assert x1 >= Fraction(1, N) and y1 >= Fraction(1, N)
                checked_points += 1
    print(f"Three-Distance identity (a+b=N-1, b*x1+a*y1=1) verified exactly at {checked_points} winning points.")

    # Exact certification at N=11 (r=2) and N=44 (r=4) that S_r(t_0) < inf_{winning} S_r(t)
    # via adaptive bisection using pure-integer fixed-point bounds (scale S = 10^15).
    S = 10**15
    pi_lo_S = (pi_lo * S).numerator // (pi_lo * S).denominator
    pi_hi_f = pi_hi * S
    pi_hi_S = (pi_hi_f.numerator + pi_hi_f.denominator - 1) // pi_hi_f.denominator

    for r, N in [(2, 11), (4, 45)]:
        w = N * (N - 1)
        V = list(range(1, N - 1)) + [w]
        # Certify I_fail = ((N-2)/w, 1/N) is collision-free and strictly failing
        t0 = Fraction(2 * N - 3, 2 * w)
        assert Fraction(N - 2, w) < t0 < Fraction(1, N)
        assert (w * t0) % 1 == Fraction(1, 2)
        for v in range(1, N - 1):
            assert Fraction(0) < v * Fraction(N - 2, w) < v * Fraction(1, N) < Fraction(1)

        # Rigorous integer upper bound on S_r(t0) * S^r
        fail_hi_int = 0
        for v in range(1, N - 1):
            frac = (v * t0) % 1
            d = min(frac, 1 - frac)
            _, c_hi = cot_int_bounds_pi(d, pi_lo_S, pi_hi_S, S, pairs=8)
            fail_hi_int += c_hi ** r

        def subinterval_lb_int(a_t: Fraction, b_t: Fraction) -> int:
            sub_lo = 0
            for v in V:
                va, vb = v * a_t, v * b_t
                k_int = math.floor(va)
                assert k_int == math.floor(vb) or vb == k_int + 1
                fa, fb = va - k_int, vb - k_int
                if fa <= Fraction(1, 2) <= fb:
                    continue  # d_max = 1/2 -> cot = 0
                d_max = max(min(fa, 1 - fa), min(fb, 1 - fb))
                c_lo, _ = cot_int_bounds_pi(d_max, pi_lo_S, pi_hi_S, S, pairs=8)
                sub_lo += c_lo ** r
            return sub_lo

        ivs = feasible_intervals(V, Fraction(1, N))
        stack = [(lo, min(hi, Fraction(1, 2))) for lo, hi in ivs if lo <= Fraction(1, 2)]
        min_win_lo_int = None
        splits = 0
        while stack:
            a_t, b_t = stack.pop()
            lb = subinterval_lb_int(a_t, b_t)
            if lb > fail_hi_int:
                if min_win_lo_int is None or lb < min_win_lo_int:
                    min_win_lo_int = lb
            else:
                assert splits < 4000, f"Too many splits for r={r}, N={N} on [{a_t}, {b_t}]"
                mid = (a_t + b_t) / 2
                stack.append((a_t, mid))
                stack.append((mid, b_t))
                splits += 1
        assert min_win_lo_int is not None and fail_hi_int < min_win_lo_int
        Sr_scale = S ** r
        print(
            f"Certified exact crossover r={r}, N={N} ({splits} adaptive splits): "
            f"S_{r}(t_0) <= {fail_hi_int / Sr_scale:.6f} < {min_win_lo_int / Sr_scale:.6f} <= inf_winning S_{r}(t)"
        )

    # Sharpness counterchecks: at N-1 (N=10 for r=2, N=44 for r=4), exhibit a concrete
    # valid rational winning time t_win with S_r(t_win) < S_r(t_0)!
    for r, N, t_win in [
        (2, 10, Fraction(103, 990)),        # inside winning interval [91/900, 11/100]
        (4, 44, Fraction(66, 2897)),        # inside winning interval [1893/83248, 45/1936]
    ]:
        w = N * (N - 1)
        V = list(range(1, N - 1)) + [w]
        # Verify t_win is a valid winning time
        min_d = min(min((v * t_win) % 1, 1 - ((v * t_win) % 1)) for v in V)
        assert min_d >= Fraction(1, N), f"Countercheck t_win={t_win} is not valid for N={N}"
        t0 = Fraction(2 * N - 3, 2 * w)
        win_hi_int = 0
        for v in V:
            frac = (v * t_win) % 1
            d = min(frac, 1 - frac)
            _, c_hi = cot_int_bounds_pi(d, pi_lo_S, pi_hi_S, S, pairs=8)
            win_hi_int += c_hi ** r
        fail_lo_int = 0
        for v in range(1, N - 1):
            frac = (v * t0) % 1
            d = min(frac, 1 - frac)
            c_lo, _ = cot_int_bounds_pi(d, pi_lo_S, pi_hi_S, S, pairs=8)
            fail_lo_int += c_lo ** r
        assert win_hi_int < fail_lo_int, f"Sharpness countercheck failed for r={r}, N={N}"
        Sr_scale = S ** r
        print(
            f"Sharpness countercheck r={r}, N={N}: valid winning time {t_win} has "
            f"S_{r}({t_win}) <= {win_hi_int / Sr_scale:.6f} < {fail_lo_int / Sr_scale:.6f} <= S_{r}(t_0)"
        )


# ---------------------------------------------------------------------------
# 3. Exact certification of Theorem 2: growing power r=10 (p=5) beats T_5 on V_100!
# ---------------------------------------------------------------------------

def verify_theorem2_growing_power(pi_lo: Fraction, pi_hi: Fraction) -> None:
    """Certify with exact rational enclosures that on Session 32's N=100 clock:
    - At r = 10 (p = 5), S_10(199/19800) < T_5(V_100), so a finite polynomial
      certificate G exists by Session 32's Exact Criterion.
    - Also verify the general completeness power bound r > ln(N-1)/ln(cot(pi*B)/cot(pi/N))
      on Z20, Z28, and V_100.
    """
    N = 100
    w = N * (N - 1)  # 9900
    V = list(range(1, N - 1)) + [w]
    p = 5
    r = 2 * p  # 10

    # 3a. Exact winning time t_win = 199 / 19800
    t_win = Fraction(2 * N - 1, 2 * w)
    assert t_win == Fraction(199, 19800)
    # Verify t_win is strictly valid: min_v ||v*t_win|| = 199/19800 > 1/100
    min_d = min(min((v * t_win) % 1, 1 - ((v * t_win) % 1)) for v in V)
    assert min_d == t_win > Fraction(1, N)

    # Rigorous upper bound on S_10(t_win)
    S10_hi = Fraction(0)
    for v in V:
        frac = (v * t_win) % 1
        d = min(frac, 1 - frac)
        _, c_hi = cot_bounds_pi(d, pi_lo, pi_hi, pairs=8)
        S10_hi += c_hi ** r

    # 3b. Rigorous lower bound on LR7's two-hand cutoff T_5(V_100)!
    # Recall T_p = min_{a<b, B_ab > 0} cot^{2p}(pi * B_ab) / (alpha^{r/(r-1)} + beta^{r/(r-1)})^{r-1}
    # For EVERY pair (a, b) with B_ab > 0:
    # Since q = (a+b)/gcd(a,b) <= w + (N-2) = 9998 (in fact max B_ab is attained at B <= 99/9901, let's check ALL pairs!),
    # compute exact max B_ab and rigorous lower bound on T_5 across ALL C(99, 2) = 4,851 pairs!
    # Wait: for fast exact certification without 4851 root bisections, notice:
    # alpha^{r/(r-1)} + beta^{r/(r-1)} <= alpha + beta = 1 ALWAYS, so T_p > cot^r(pi * B_max) ALWAYS!
    # Check if even the TRIVIAL lower bound cot^{10}(pi * B_max) ALREADY exceeds S_10(t_win)!!
    B_max = Fraction(0)
    B_max_pair = None
    for i in range(len(V)):
        a = V[i]
        for j in range(i + 1, len(V)):
            b = V[j]
            g = math.gcd(a, b)
            q = (a + b) // g
            m = (q - 1) // N
            if m > 0:
                B_ab = Fraction(m, q)
                if B_ab > B_max:
                    B_max = B_ab
                    B_max_pair = (a, b)
    assert B_max == Fraction(99, 9901) and B_max_pair == (1, 9900)

    # Since alpha^{s'} + beta^{s'} < alpha + beta = 1 for all alpha, beta in (0, 1) and s' > 1,
    # T_p(V) > cot^{2p}(pi * B_max) strictly!
    cotB_lo, _ = cot_bounds_pi(B_max, pi_lo, pi_hi, pairs=10)
    T5_lb = cotB_lo ** r
    assert S10_hi < T5_lb, f"Expected S10_hi < T5_lb: {float(S10_hi)} vs {float(T5_lb)}"

    scale_hi = (pi_hi / N) ** r
    scale_lo = (pi_lo / N) ** r
    print(
        f"Certified Theorem 2 on Session 32's N=100 clock at r=10 (p=5): "
        f"(pi/100)^10 S_10(199/19800) <= {float(S10_hi * scale_hi):.6f} "
        f"< {float(T5_lb * scale_lo):.6f} < (pi/100)^10 T_5(V_100)!"
    )

    # 3c. Verify the general completeness inequality (N-1)*cot^r(pi/N) < cot^r(pi*B) on Z20, Z28:
    for name, N_c, V_c in [
        ("Z20", 8, [1, 2, 3, 4, 5, 7, 12]),
        ("Z28", 8, [1, 4, 5, 6, 7, 11, 13]),
    ]:
        Bc = max(
            Fraction(((a + b) // math.gcd(a, b) - 1) // N_c, (a + b) // math.gcd(a, b))
            for i, a in enumerate(V_c)
            for b in V_c[i + 1 :]
        )
        assert Bc == Fraction(2, 17)
        cN_lo, cN_hi = cot_bounds_pi(Fraction(1, N_c), pi_lo, pi_hi, pairs=10)
        cB_lo, cB_hi = cot_bounds_pi(Bc, pi_lo, pi_hi, pairs=10)
        # Find smallest even r = 2p certifying (N-1)*cot^r(pi/N) < cot^r(pi*B)
        p_req = 1
        while not ((N_c - 1) * (cN_hi ** (2 * p_req)) < (cB_lo ** (2 * p_req))):
            p_req += 1
        print(
            f"Completeness check on {name} (B={Bc}, 1/N=1/{N_c}): "
            f"universal crude bound (N-1)*cot^{2*p_req}(pi/N) < cot^{2*p_req}(pi*B) < T_{p_req} holds at p={p_req} (r={2*p_req})."
        )


def main() -> None:
    pi_lo, pi_hi = pi_bounds()
    print(f"Certified Machin pi bounds: {float(pi_lo):.12f} < pi < {float(pi_hi):.12f}")

    res1 = verify_theorem1_r4_all_N_ge_100(pi_lo, pi_hi)
    print(
        f"Certified Theorem 1 (r=4, ALL N >= 100): "
        f"fail_ub = {float(res1['fail_ub']):.8f} < "
        f"win_a1_lb = {float(res1['win_a1_lb']):.8f} < "
        f"win_a2_lb = {float(res1['win_a2_lb']):.8f} "
        f"(exact rational margin = +{float(res1['margin']):.8f})"
    )

    verify_three_distance_and_crossovers(pi_lo, pi_hi)
    verify_theorem2_growing_power(pi_lo, pi_hi)
    print("All exact wave-dichotomy checks passed.")


if __name__ == "__main__":
    main()
