"""Construct endpoint witnesses when both holes h < k lie above 17n/20.

The endpoint is stationary. Its moving opponents have positive magnitudes
{1, ..., n-1} minus {h, k}, together with b and c. Equal magnitudes are valid.
Run this file with Python 3.9+ to verify a deterministic panel of examples.
"""
from collections import Counter
from fractions import Fraction
from math import lcm


def clears(speed, time, n):
    residue = (speed * time.numerator) % time.denominator
    return n * min(residue, time.denominator - residue) >= time.denominator


def slide(n, modulus, collider, other):
    """Move a colliding speed one division; choose the sign using the other speed."""
    center = Fraction(1, modulus)
    shift = Fraction(1, n * collider)
    for time in (center + shift, center - shift):
        if clears(other, time, n):
            return time
    raise AssertionError(("both shifts failed", n, modulus, collider, other))


def high_hole_witness(n, h, k, b, c):
    """Return (exact time, proof branch) for two high holes and two positive extras."""
    if not (n >= 5 and 17 * n < 20 * h and h < k < n and min(b, c) > 0):
        raise ValueError("Require 17n/20 < h < k < n and two positive magnitudes.")
    b, c = sorted((b, c))
    for modulus in (h, k, n):
        if b % modulus and c % modulus:
            return Fraction(1, modulus), "grid"

    # B = h(n-1)/(n-h) is smaller than every pairwise least common multiple
    # of h, k, n. Below B, c therefore covers at least two of the three moduli.
    if b * (n - h) < h * (n - 1):
        if b % h:
            return slide(n, h, c, b), "small b, slide at h"
        return slide(n, k, c, b), "small b, slide at k"
    if b % h:
        return slide(n, h, c, b), "slide c at h"
    if 2 * c <= (n - 2) * b:
        return slide(n, h, b, c), "slide b at h"
    if b % k:
        return slide(n, k, c, b), "slide c at k"

    # Here h and k both divide b. The entire following interval clears the
    # fixed core and b, and is at least as wide as an open bad arc for c.
    start = Fraction(1, h)
    first_good = Fraction(1, n * b)
    core_radius = Fraction(n - h, n * h * (n - 1))
    left = start + first_good
    right = start + min(core_radius, (n - 1) * first_good)
    assert right - left >= Fraction(2, n * c)
    if clears(c, left, n):
        return left, "interval starts clear"

    # A bad phase lies within 1/n of a unique integer. Move forward to its
    # exact boundary, where equality qualifies.
    phase = c * left
    nearest = (phase + Fraction(1, 2)) // 1
    time = (nearest + Fraction(1, n)) / c
    assert left < time <= right
    return time, "exit bad interval"


def verify_panel():
    counts = Counter()
    max_digits = 0
    for n in (14, 21, 29, 48, 65):
        for h in range(17 * n // 20 + 1, n - 1):
            for k in range(h + 1, n):
                core = [v for v in range(1, n) if v not in (h, k)]
                # Force single, double and triple divisibilities, both orders,
                # repeated magnitudes, near-boundary ratios, and very large c.
                basis = {1, h, k, n, lcm(h, k), lcm(h, n),
                         lcm(k, n), lcm(h, k, n)}
                for b in basis:
                    speeds = {b, b * (n - 1), b * n, b * n + 1,
                              b * (10**32 + 1)}
                    speeds.update(basis)
                    for c in speeds:
                        time, branch = high_hole_witness(n, h, k, b, c)
                        assert all(clears(v, time, n) for v in [*core, b, c]), (
                            n, h, k, b, c, branch, time)
                        counts[branch] += 1
                        max_digits = max(max_digits, len(str(c)))
    assert len(counts) == 8 and max_digits > 30
    print(f"{sum(counts.values())} witnesses verified, largest speed {max_digits} digits")
    for branch, count in sorted(counts.items()):
        print(f"{count:5}  {branch}")


if __name__ == "__main__":
    verify_panel()
