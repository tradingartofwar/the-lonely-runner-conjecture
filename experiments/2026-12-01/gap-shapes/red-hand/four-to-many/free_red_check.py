"""Exact checks for a marked free hand in the two-free-speed family.

The fixed speeds are 0,...,N-4 and N-2. The two other speeds are w and z;
this file marks w. Swapping their names gives the other free-red role.
The formulas below cover N >= 11. Only Python's standard library is needed.
Run with: python free_red_check.py
"""

from collections import Counter
from fractions import Fraction
from math import ceil


def in_core(n, speed):
    return 0 <= speed <= n - 4 or speed == n - 2


def lr7_zero(n, d):
    """Witness against 1,...,N-3, N-1, and the additional magnitude d."""
    if d % n:
        return Fraction(1, n)
    q = n - 2
    if d % q:
        return Fraction(1, q)
    return Fraction(1, q) + Fraction(1, n * d)


def clear_on_interval(n, d, left, right):
    """Find an exact d-safe point in a core-safe closed interval."""
    delta = Fraction(1, n)
    assert right - left >= 2 * delta / d
    phase = (d * left) % 1
    if delta <= phase <= 1 - delta:
        return left
    # Move to the next phase +delta. A bad component has length 2*delta/d.
    time = left + ((delta - phase) % 1) / d
    assert left <= time <= right
    return time


def free_red_witness(n, w, z):
    """Return a rational witness and the branch used; z is the other free hand."""
    if n < 11 or w == z or in_core(n, w) or in_core(n, z):
        raise ValueError("Need N >= 11 and two distinct speeds outside the core")

    d = abs(z - w)
    if w == n - 3:
        return lr7_zero(n, d), "hole"
    if w == -1:
        return lr7_zero(n, d), "adjacent left"
    if w == n - 1:
        if d % n:
            return Fraction(1, n), "adjacent right, grid"
        left = Fraction(1, 2) + Fraction(1, 4 * n)
        right = Fraction(1, 2) + Fraction(n - 2, 2 * n * (n - 1))
        return clear_on_interval(n, d, left, right), "adjacent right, interval"

    # Fixed relative magnitudes lie between a and A, with one omission.
    a = min(abs(w), abs(w - (n - 2)))
    A = a + n - 2
    left = Fraction(1, n * a)
    right = Fraction(n - 1, n * A)
    if d >= A:
        return clear_on_interval(n, d, left, right), "large free difference"
    if (n - 1) * d >= A:
        return right, "band endpoint"

    if d >= 2:
        # An odd numerator places the midpoint of the fixed block at half a turn.
        M = a + A
        j = ceil(Fraction(M, n * d))
        if j % 2 == 0:
            j += 1
        time = Fraction(j, M)
        assert time <= Fraction(1, n)
        assert Fraction(1, n) <= d * time <= Fraction(n - 1, n)
        return time, "small free difference"

    if a >= 3:
        return Fraction(1, 2) + Fraction(1, n * a), "unit difference, parity"
    if w < 0:
        return Fraction(1, n - 1), "unit difference, missing N-1"
    return Fraction(1, 3) + Fraction(1, 6 * n), "unit difference, missing 3"


def verify(n, w, z, counts):
    time, branch = free_red_witness(n, w, z)
    p, q = time.numerator, time.denominator
    # Check each original opponent, independently of range/parity arguments.
    for opponent in (*range(n - 3), n - 2, z):
        residue = (opponent - w) * p % q
        if n * min(residue, q - residue) < q:
            raise AssertionError((n, w, z, opponent, time, branch))
    counts[branch] += 1


def run_checks():
    counts = Counter()
    for n in range(11, 26):
        free_speeds = [v for v in range(-2 * n, 2 * n + 1) if not in_core(n, v)]
        for w in free_speeds:
            for z in free_speeds:
                if z != w:
                    verify(n, w, z, counts)
    dense = sum(counts.values())

    # Straddle the exact range-ratio boundaries and odd-numerator branches.
    # Include large divisibility collisions on each side and in the core hole.
    for n in (11, 12, 17, 24, 63, 101, 256, 1000):
        for a in (1, 2, 3, n - 1, n, n + 1, 2 * n, 2 * n + 1, n**2, 10**60 + n):
            A = a + n - 2
            d0 = A // (n - 1)
            d1 = (n - 1) * a
            differences = {
                1, 2, 3, n - 2, n, n * (n - 2), 10**80 * n * (n - 2),
                d0 - 1, d0, d0 + 1, d1 - 1, d1, d1 + 1,
            }
            for w in (-a, n - 2 + a, n - 3):
                for d in sorted(differences):
                    if d <= 0:
                        continue
                    for z in (w - d, w + d):
                        if not in_core(n, z):
                            verify(n, w, z, counts)

    required = {
        "hole", "adjacent left", "adjacent right, grid", "adjacent right, interval",
        "band endpoint", "large free difference", "small free difference",
        "unit difference, parity", "unit difference, missing N-1",
        "unit difference, missing 3",
    }
    assert set(counts) == required
    print(f"Dense panel: {dense} marked-free instances")
    print(f"Boundary and large-speed panel: {sum(counts.values()) - dense} checks")
    print(f"Total: {sum(counts.values())} checks; {len(counts)} branches")
    for branch in sorted(counts):
        print(f"  {branch}: {counts[branch]}")


if __name__ == "__main__":
    run_checks()
