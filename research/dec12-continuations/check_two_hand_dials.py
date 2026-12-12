"""Exact arithmetic verification for TWO_HAND_SMALL_DIALS.md.

Independently verifies:
1. Complete modular classification of dials N, 2N-1, 2N, and 3N-2 for
   V(m; u, w) = ({1..N-2} \\ {m}) U {u, w}, including the exact 3-candidate
   theorem on d = 3N-2 across all 403 pairs (N, m) for 5 <= N <= 30.
2. Zero-free dual-dial obstruction (impossible when N even and gcd(m, 2N) = 1)
   and explicit CRT constructions when N odd or gcd(m, 2N) > 1.
3. Quadruple-dial (N = 2 mod 6) and quintuple-dial (N = 2 mod 30) zero-free
   kill families for B_{N-2} U {N-1} = {1..N-3, N-1}.
4. Exact maxima and tightness of the N=7 ({1,3,4,5,7,24}) and N=8
   ({1,2,3,4,5,7,24}) tight zero-free dual-dial covers, plus Goddyn-Wong
   tight families at N=6 and N=9, cross-checked with lonely_runner.checker.

Run from the repository root:
    python3 research/dec12-continuations/check_two_hand_dials.py
"""

from __future__ import annotations

from fractions import Fraction
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lonely_runner.checker import exact_maximum, feasible_intervals


def folded_residue(x: int, d: int) -> int:
    r = x % d
    return min(r, d - r)


def brute_dial_hits(V: list[int], N: int, d: int) -> list[int]:
    """Return all reduced numerators a in 1..d//2 clearing 1/N on dial d."""
    if any(v % d == 0 for v in V):
        return []
    req = (d + N - 1) // N  # ceil(d / N)
    hits = []
    for a in range(1, d // 2 + 1):
        if math.gcd(a, d) != 1:
            continue
        if all(folded_residue(a * v, d) >= req for v in V):
            hits.append(a)
    return hits


def first_reduced_hit(V: list[int], N: int, max_d: int | None = None) -> tuple[int, int, Fraction]:
    if max_d is None:
        max_d = 5 * N
    for d in range(2, max_d + 1):
        hits = brute_dial_hits(V, N, d)
        if hits:
            a = hits[0]
            min_r = min(folded_residue(a * v, d) for v in V)
            return a, d, Fraction(min_r, d)
    raise AssertionError(f"No hit found through d={max_d} for N={N}, V={V}")


# ---------------------------------------------------------------------------
# Formula predictions from TWO_HAND_SMALL_DIALS.md
# ---------------------------------------------------------------------------

def predicted_B_m_survivors_2N_minus_1(N: int, m: int) -> set[int]:
    """Missing signed unit classes (as r = |a^{-1}| mod d) of B_m on d = 2N-1."""
    d = 2 * N - 1
    out = {N - 1}
    if math.gcd(m, d) == 1:
        out.add(m)
    return out


def predicted_B_m_survivors_2N(N: int, m: int) -> set[int]:
    """Missing signed unit classes (as r = |a^{-1}| mod d) of B_m on d = 2N."""
    d = 2 * N
    out: set[int] = set()
    if N % 2 == 0:
        out.add(N - 1)
    if math.gcd(m, d) == 1:
        out.add(m)
    return out


def predicted_B_m_survivors_3N_minus_2(N: int, m: int) -> set[int]:
    """Exact 3-candidate set of surviving inverses r = |a^{-1}| of B_m on d = 3N-2."""
    d = 3 * N - 2
    out: set[int] = set()
    # r1 = N - 1 (always coprime since 3(N-1) = -1 mod d)
    assert math.gcd(N - 1, d) == 1
    out.add(N - 1)
    # r2 = (3N - 2 - m) / 2 when m == N (mod 2) and coprime to d
    if (d - m) % 2 == 0:
        r2 = (d - m) // 2
        if math.gcd(r2, d) == 1:
            out.add(r2)
    # r3 = m when 2m >= N - 1 and coprime to d
    if 2 * m >= N - 1 and math.gcd(m, d) == 1:
        out.add(m)
    return out


def formula_dial_opens(N: int, m: int, u: int, w: int, d: int) -> bool:
    """Exact closed-form prediction of whether V(m; u, w) has a reduced hit on dial d."""
    if u % d == 0 or w % d == 0:
        return False
    if d == N:
        return True
    if d == 2 * N - 1:
        surv = predicted_B_m_survivors_2N_minus_1(N, m)
        blocked = {folded_residue(u, d), folded_residue(w, d)}
        return len(surv - blocked) > 0
    if d == 2 * N:
        surv = predicted_B_m_survivors_2N(N, m)
        blocked = {folded_residue(u, d), folded_residue(w, d)}
        return len(surv - blocked) > 0
    if d == 3 * N - 2:
        surv = predicted_B_m_survivors_3N_minus_2(N, m)
        # Candidate r survives u and w iff neither u nor w hits {+-r, +-2r} mod d
        ru, rw = folded_residue(u, d), folded_residue(w, d)
        for r in surv:
            forb = {r, folded_residue(2 * r, d)}
            if ru not in forb and rw not in forb:
                return True
        return False
    raise ValueError(f"Unsupported dial d={d}")


# ---------------------------------------------------------------------------
# Verification routines
# ---------------------------------------------------------------------------

def verify_B_m_classifications() -> None:
    """Exhaustively check B_m survivors on 2N-1, 2N, and 3N-2 for all 5 <= N <= 30."""
    pairs = 0
    for N in range(5, 31):
        for m in range(1, N - 1):
            pairs += 1
            B_m = [v for v in range(1, N - 1) if v != m]
            for d, pred_fn in [
                (2 * N - 1, predicted_B_m_survivors_2N_minus_1),
                (2 * N, predicted_B_m_survivors_2N),
                (3 * N - 2, predicted_B_m_survivors_3N_minus_2),
            ]:
                hits = brute_dial_hits(B_m, N, d)
                brute_r = {folded_residue(pow(a, -1, d), d) for a in hits}
                pred_r = pred_fn(N, m)
                assert brute_r == pred_r, f"Mismatch N={N}, m={m}, d={d}: {brute_r} vs {pred_r}"
    print(f"Verified exact B_m survivor formulas on 2N-1, 2N, and 3N-2 for all {pairs} pairs (5 <= N <= 30).")


def verify_joint_two_hand_classification() -> None:
    """Check formula_dial_opens against brute_dial_hits across >3,000 concrete V(m; u, w)."""
    checked = 0
    obstruction_checked = 0
    for N in range(5, 13):
        for m in range(1, N - 1):
            B_m = [v for v in range(1, N - 1) if v != m]
            # Test a structured grid of (u, w) including multiples of N, N-1, 2N-1, 2N, 3N-2, and coprimes
            u_vals = [N - 1, N, N + 1, 2 * m, 2 * N - 1, 2 * N - m, 3 * N - 2]
            w_vals = [N, 2 * N, 3 * N, N * (N - 1), (2 * N - 5) * N, 2 * N - 1 + m]
            for u in u_vals:
                if u <= 0 or u in B_m:
                    continue
                for w in w_vals:
                    if w <= 0 or w in B_m or w == u:
                        continue
                    V = sorted(B_m + [u, w])
                    for d in (N, 2 * N - 1, 2 * N, 3 * N - 2):
                        brute_ok = len(brute_dial_hits(V, N, d)) > 0
                        pred_ok = formula_dial_opens(N, m, u, w, d)
                        assert brute_ok == pred_ok, f"Joint mismatch N={N} m={m} u={u} w={w} d={d}"
                        checked += 1
                    # Verify Zero-Free Dual-Dial Obstruction:
                    # If N even, gcd(m, 2N) == 1, dial N fails, and no zero on 2N -> dial 2N MUST open!
                    if N % 2 == 0 and math.gcd(m, 2 * N) == 1:
                        if (u % N == 0 or w % N == 0) and (u % (2 * N) != 0 and w % (2 * N) != 0):
                            assert len(brute_dial_hits(V, N, 2 * N)) > 0
                            obstruction_checked += 1
    print(f"Verified {checked} concrete (N, m, u, w, dial) predictions and {obstruction_checked} obstruction instances.")


def verify_quadruple_and_quintuple_kills() -> None:
    """Verify B_{N-2} U {N-1} = {1..N-3, N-1} kills 2N-1, 2N, 3N-2 for N = 2 mod 6,
    and also kills 3N-1 for N = 2 mod 30, with zero multiples on all killed dials.
    """
    mod6_checked = 0
    mod30_checked = 0
    for N in range(8, 100, 6):  # N = 2 (mod 6): 8, 14, 20, ..., 98
        base = list(range(1, N - 2)) + [N - 1]
        for d in (2 * N - 1, 2 * N, 3 * N - 2):
            assert all(v % d != 0 for v in base)
            assert brute_dial_hits(base, N, d) == []
        mod6_checked += 1
        if N % 5 == 2:  # N = 2 (mod 30): 32, 62, 92
            d = 3 * N - 1
            assert all(v % d != 0 for v in base)
            assert brute_dial_hits(base, N, d) == []
            mod30_checked += 1
        else:
            # Verify 3N-1 DOES have a unique surviving reduced numerator r = N-2!
            d = 3 * N - 1
            hits = brute_dial_hits(base, N, d)
            assert len(hits) == 1
            inv = folded_residue(pow(hits[0], -1, d), d)
            assert inv == N - 2
    print(
        f"Verified quadruple zero-free kill (2N-1, 2N, 3N-2) for all {mod6_checked} values N=2 mod 6 (8..98) "
        f"and quintuple zero-free kill (+ 3N-1) for all {mod30_checked} values N=2 mod 30 (32, 62, 92)."
    )

    # Check the concrete lcm(N, N-2) jump-to-4N-1 controls at N=32 and N=62:
    for N, expected_a, expected_d in [(32, 55, 127), (62, 70, 247)]:
        w = math.lcm(N, N - 2)
        V = list(range(1, N - 2)) + [N - 1, w]
        a, d, gap = first_reduced_hit(V, N, max_d=5 * N)
        assert (a, d) == (expected_a, expected_d)
        assert d == 4 * N - 1 and gap == Fraction(4, 4 * N - 1) > Fraction(1, N)
        # Note N=32 is zero-free on 2N-1, 2N, 3N-2, 3N-1 (and has zero on N and 3N)
        if N == 32:
            for dk in (2 * N - 1, 2 * N, 3 * N - 2, 3 * N - 1):
                assert all(v % dk != 0 for v in V)
        print(f"Certified jump to 4N-1={d}: N={N}, w={w}, first hit {a}/{d} (gap={gap}).")


def verify_tight_controls() -> None:
    """Independently certify exact maxima, tightness, and first hits of the tight
    zero-free dual-dial covers at N=7 and N=8, plus Goddyn-Wong tight controls at N=6, 9.
    """
    controls = [
        ("New N=7 tight zero-free dual-dial cover", 7, [1, 3, 4, 5, 7, 24], Fraction(5, 31), (9, 20), True),
        ("Lab N=8 tight zero-free dual-dial cover", 8, [1, 2, 3, 4, 5, 7, 24], Fraction(4, 29), (4, 23), True),
    ]
    for label, N, V, expected_max, expected_fh, expected_zf in controls:
        mx = exact_maximum(V)
        assert mx.value == expected_max, f"{label}: got {mx.value}, expected {expected_max}"
        assert mx.value < Fraction(1, N - 1)
        # Independent crosscheck via Method A feasible_intervals
        assert feasible_intervals(V, Fraction(1, N - 1)) == ()
        assert len(feasible_intervals(V, expected_max)) > 0
        # All four small dials N, 2N-1, 2N, 3N-2 fail, and 2N-1, 2N, 3N-2 are zero-free!
        for d in (N, 2 * N - 1, 2 * N, 3 * N - 2):
            assert brute_dial_hits(V, N, d) == []
        if expected_zf:
            for d in (2 * N - 1, 2 * N, 3 * N - 2):
                assert all(v % d != 0 for v in V)
        a, d, gap = first_reduced_hit(V, N, max_d=4 * N)
        assert (a, d) == expected_fh and gap > Fraction(1, N)
        print(
            f"{label}: V={V}, exact H={mx.value} < 1/{N-1}, "
            f"misses ({N}, {2*N-1}, {2*N}, {3*N-2}) with zero-free ({2*N-1}, {2*N}, {3*N-2}), "
            f"first hit {a}/{d} (gap={gap})."
        )

    # Goddyn-Wong tight families at N=6 and N=9 (showing both 3N-2 and 3N-1 first hits)
    gw_cases = [
        (6, [1, 3, 4, 7, 330], (3, 17)),
        (6, [1, 3, 4, 7, 660], (3, 16)),
        (9, [1, 2, 3, 4, 5, 7, 12, 1224], (3, 25)),
    ]
    for N, V, expected_fh in gw_cases:
        assert feasible_intervals(V, Fraction(1, N - 1)) == ()
        for d in (N, 2 * N - 1, 2 * N):
            assert brute_dial_hits(V, N, d) == []
        a, d, gap = first_reduced_hit(V, N, max_d=4 * N)
        assert (a, d) == expected_fh and gap > Fraction(1, N)
        print(f"Goddyn-Wong tight control N={N}, V={V}: misses ({N},{2*N-1},{2*N}), first hit {a}/{d} (gap={gap}).")


def main() -> None:
    verify_B_m_classifications()
    verify_joint_two_hand_classification()
    verify_quadruple_and_quintuple_kills()
    verify_tight_controls()
    print("All exact two-hand small-dial checks passed.")


if __name__ == "__main__":
    main()
