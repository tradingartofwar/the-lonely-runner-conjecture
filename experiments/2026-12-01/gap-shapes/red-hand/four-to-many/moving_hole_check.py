"""Finite part of MOVING_HOLE.md. Run with Python 3.9+; all tests use integers."""

from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt, lcm


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes((limit - p * p) // p + 1)
    return [p for p, present in enumerate(sieve) if present]


def clears(v, k, q, n):
    residue = v * k % q
    return n * min(residue, q - residue) >= q


def certify_profile(n, h, counts):
    diameter = n - 2
    bmax = 4 * n * diameter // (n - 4)
    # All retained relative speeds are positive, at most diameter, and omit h.
    # The three-modulus proof certifies all b < K when h alone is a multiple
    # of h in that range. Otherwise the finite box starts at b=n.
    bmin = n
    if 2 * h > diameter:
        kmin = min(lcm(n, n - 1), lcm(n, h), lcm(n - 1, h))
        bmin = max(bmin, kmin)
    if bmin > bmax:
        counts["three moduli"] += 1
        return
    denominators = [q for q in range(n + h - 1, 2 * n + 1) if gcd(q, h) == 1]
    # If all inverse-hole times fail, every such q divides the same nonzero P.
    # A strict upper bound for |P| uses the largest b and c allowed by the proof.
    cap = ((bmax + h) * ((n - 1) * bmax + h)) ** 3
    divisor = 1
    for q in denominators:
        divisor = lcm(divisor, q)
        if divisor > cap:
            counts["lcm bound"] += 1
            return
    counts["finite profiles"] += 1
    pending = []
    for b in range(bmin, bmax + 1):
        # Each core-safe reciprocal grid must be hit by b or c.
        grids = [n, n - 1]
        if 2 * h > diameter:
            grids.append(h)
        step = lcm(*(q for q in grids if b % q))
        good_for_b = [q for q in denominators if b % q not in (0, h, q - h)]
        for c in range(((b + step - 1) // step) * step, (n - 1) * b, step):
            counts["bounded triples"] += 1
            if all(c % q in (0, h, q - h) for q in good_for_b):
                pending.append((b, c))
    counts["after inverse-hole grids"] += len(pending)
    if not pending:
        return
    # Retain a pair until an explicit rational k/q clears every opponent.
    fixed = tuple(v for v in range(1, diameter + 1) if v != h)
    for q in range(2, 8 * n + 1):
        for k in range(1, q // 2 + 1):
            if gcd(k, q) != 1 or not all(clears(v, k, q, n) for v in fixed):
                continue
            before = len(pending)
            pending = [(b, c) for b, c in pending
                       if not (clears(b, k, q, n) and clears(c, k, q, n))]
            if len(pending) < before:
                counts["largest explicit denominator"] = max(
                    counts["largest explicit denominator"], q)
            if not pending:
                return
    raise AssertionError((n, h, pending[:6]))


def main():
    # Dusart supplies the tail at 6,000. Verify the same 10-prime assertion
    # below this cutoff wherever it holds; smaller exceptions are handled separately.
    primes = primes_to(12000)
    counts = Counter()
    for n in range(11, 6000):
        prime_count = bisect_right(primes, 2 * n) - bisect_right(primes, 37 * n // 20)
        if prime_count >= 10 and n >= 100:
            counts["sizes fully covered by prime and high-hole bounds"] += 1
            continue
        for h in range(1, n - 1):
            certify_profile(n, h, counts)
    if counts["bounded triples"] != 219870 or counts["after inverse-hole grids"] != 63:
        raise AssertionError(f"Unexpected finite coverage: {counts}")
    for name, value in counts.items():
        print(name, value)


if __name__ == "__main__":
    main()
