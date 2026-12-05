"""Exact checks for Session 19. Run with Python 3.9+."""
from fractions import Fraction
from math import gcd, lcm

N = 19
A = (0, 2, 3, 5, 7, 11, 13, 17, 19)
B = tuple(range(10))
PRIMES = A[1:]


def tick_gap(value, q):
    residue = value % q
    return min(residue, q - residue)


def gap(speeds, red, time):
    a, q = time.as_integer_ratio()
    return Fraction(min(tick_gap((v-red)*a, q) for v in speeds if v != red), q)


def choose_schedule(low, w, red):
    """Select from residues, before taking a full-clock clearance."""
    high = tuple(w + b for b in B)
    red_is_high = red in high
    own, other = (high, low) if red_is_high else (low, high)
    for q in range(11, N):
        if any((v-red) % q == 0 for v in own if v != red):
            continue
        for m in sorted(range(-(q//2), q//2 + 1), key=lambda k: (abs(k), -k)):
            target = red + m if red_is_high else red
            other_shift = 0 if red_is_high else m
            if all((v + other_shift - target) % q for v in other):
                return q, m, Fraction(w + m, q * w)
    raise AssertionError("No admissible schedule")


def small_range():
    # A direct finite certificate independent of the two-band calculation.
    candidates = [(a, q) for q in range(2, 32) for a in range(1, q//2 + 1) if gcd(a, q) == 1]
    rows = largest_q = 0
    for w in range(20, 310):
        speeds = A + tuple(w + b for b in B)
        for red in speeds:
            distances = [abs(v-red) for v in speeds if v != red]
            q = next(q for a, q in candidates
                     if all(N * tick_gap(d*a, q) >= q for d in distances))
            largest_q = max(largest_q, q)
            rows += 1
    assert (rows, largest_q) == (5510, 31)
    print("Small-W certificate:", rows, "red choices, largest denominator", largest_q)


def hard_controls():
    w = 19 * lcm(*range(2, 41))
    changed = (0, 3, 5, 7, 11, 12, 13, 17, 19)
    for low, predicted_q, nearest_low in [(A, 12, 11), (changed, 14, 13)]:
        speeds = low + tuple(w + b for b in B)
        assert all(w % q == 0 for q in (*range(2, 41), 361))
        for p in PRIMES:
            slowest = min(v for v in speeds if v and v % p == 0)
            assert w % (19 * slowest) == 0
        q, m, t = choose_schedule(low, w, 0)
        assert (q, m) == (predicted_q, 1)
        assert gap(speeds, 0, t) == Fraction(w-nearest_low, q*w) > Fraction(1, N)
        if low != A:
            assert gap(speeds, 0, Fraction(w+1, 12*w)) == Fraction(1, w)
        print("Hard control:", w, "dial", q, "shift", m, "clearance", gap(speeds, 0, t))
    return w


if __name__ == "__main__":
    w_hard = hard_controls()
    assert Fraction(1, 12) - Fraction(19, 2*310) >= Fraction(1, N)
    # Every original low red can use 11 or 12. Consecutive high offsets are distinct on 11.
    assert all(any(all((v-r) % q for v in A if v != r) for q in (11, 12)) for r in A)
    for w in (310, 311, 361, 57499762320, w_hard):
        speeds = A + tuple(w + b for b in B)
        for red in speeds:
            q, m, time = choose_schedule(A, w, red)
            assert q in (11, 12) and 2*abs(m) <= q
            assert gap(speeds, red, time) >= Fraction(1, q) - Fraction(19, 2*w)
    small_range()
