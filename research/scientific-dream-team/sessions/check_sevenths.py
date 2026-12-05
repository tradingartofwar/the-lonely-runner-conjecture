"""Exact replay of the retained-hand prediction in Dream Team session 2."""
from fractions import Fraction

RETAINED = (1, 2, 15)
SPOILERS = (1, 15)
HAND_COUNT = 5


def prime_factors(value):
    factors = set()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.add(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def distances(speeds, j, q):
    phases = [(speed * j) % q for speed in speeds]
    return tuple(min(x, q - x) for x in phases)


def choose_from_core(retained, spoilers, hand_count):
    """Test primes at which the two distinct positive spoilers agree up to sign."""
    u, v = spoilers
    primes = sorted(prime_factors(abs(u - v)) | prime_factors(u + v))
    for q in primes:
        for j in range(1, q // 2 + 1):
            if hand_count * min(distances(retained, j, q)) > q:
                return j, q
    return None


def main():
    j, q = choose_from_core(RETAINED, SPOILERS, HAND_COUNT)
    assert (j, q) == (2, 7)
    print(f"Retained hands {RETAINED} predict {j}/{q}.")
    safe_ticks = [p for p in range(q)
                  if HAND_COUNT * min(distances(RETAINED, p, q)) > q]
    assert safe_ticks == [2, 5]
    for w in (8, 48):
        assert distances((1, 2, w, 15), j, q) == (2, 3, 2, 2)

    for k in range(7):
        w = 8 + 40 * k
        speeds = (1, 2, w, 15)
        for den in (10, 40):
            assert all(w * p % den == 8 * p % den for p in range(den))
        ticks = [p for p in range(q)
                 if HAND_COUNT * min(distances(speeds, p, q)) > q]
        expected = w % 7 in (1, 2, 5, 6)
        assert ticks == ([2, 5] if expected else [])
        clearance = Fraction(min(distances(speeds, j, q)), q)
        print(f"w={w:3}, residue={w % q}, clearance={clearance}, strict ticks={ticks}")

    assert distances((168,), 1, 7) == (0,)
    assert min(distances((1, 2, 88, 15), 3, 10)) == 3


if __name__ == "__main__":
    main()
