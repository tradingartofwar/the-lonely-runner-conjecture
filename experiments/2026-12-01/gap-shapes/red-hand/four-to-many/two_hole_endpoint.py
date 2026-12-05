"""Exact finite part of the two-hole endpoint argument (Python 3.9+)."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm


def primes_to(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((limit - p * p) // p + 1)
    return [i for i, bit in enumerate(flags) if bit]


def residue(v, a, q):
    x = a * v % q
    return min(x, q - x)


def core_grids(n, h):
    """(denominator, numerator, guaranteed minimum residue) for one omitted speed."""
    grids = [(q, pow(h, -1, q), 2) for q in range(n + h, 2 * n + 1)
             if gcd(h, q) == 1]
    if 2 * h >= n:
        grids.append((h, 1, 1))
    return grids


def find_old_margin(n, h, k, b):
    # This branch is a finite verification. Return only a directly measured
    # positive margin for the old fixed differences and b.
    old = [v for v in range(1, n) if v not in (h, k)] + [b]
    for q in range(2, 6 * n + 1):
        for a in range(1, q // 2 + 1):
            if gcd(a, q) == 1:
                m = min(residue(v, a, q) for v in old)
                if n * m > q:
                    return Fraction(m, q) - Fraction(1, n)
    raise AssertionError(("missing strict old witness", n, h, k, b))


def check_final(n, h, b, c, holes, counts):
    # One exact snapshot covers all second holes when the original block
    # with h removed has no blocker. With exactly one blocker it certifies
    # removing that speed. Stop only when every requested hole is covered.
    remaining = set(holes)
    for q in range(2, 10 * n + 1):
        for a in range(1, q // 2 + 1):
            if (gcd(a, q) != 1 or n * residue(b, a, q) < q
                    or n * residue(c, a, q) < q):
                continue
            blockers = []
            for v in range(1, n):
                if v != h and n * residue(v, a, q) < q:
                    blockers.append(v)
                    if len(blockers) == 2:
                        break
            before = len(remaining)
            if not blockers:
                remaining.clear()
            elif len(blockers) == 1:
                remaining.discard(blockers[0])
            if len(remaining) < before:
                counts["largest final denominator"] = max(
                    counts["largest final denominator"], q)
            if not remaining:
                return
    raise AssertionError(("unresolved", n, h, b, c, remaining))


def check_profile(n, h, counts):
    grids = core_grids(n, h)
    old_threshold = max([Fraction(1, n - 1)] + [Fraction(m, q) for q, _, m in grids])
    margin = old_threshold - Fraction(1, n)
    bmax = int(2 * (n - 1) / ((n - 4) * margin))
    # If enough strict inverse-hole denominators are available, every b has
    # an old witness with margin at least 1/(2*n*n). This gives c < 2*n*b.
    strict_lcm = lcm(*(q for q, _, m in grids if n * m > q))
    if strict_lcm > (bmax + h) ** 3:
        cmax = 2 * n * max(bmax, n - 1)
        if lcm(*(q for q, _, _ in grids)) > ((bmax + h) * (cmax + h)) ** 3:
            counts["profiles closed by lcm"] += 1
            return
    all_holes = range(h + 1, n)
    for b in range(n, bmax + 1):
        good = [(q, a, min(m, residue(b, a, q))) for q, a, m in grids
                if n * residue(b, a, q) >= q]
        strict = max([Fraction(0)] + [Fraction(m, q) - Fraction(1, n) for q, _, m in good])
        if strict > 0:
            groups = [(all_holes, strict)]
        else:
            counts["explicit old margins"] += len(all_holes)
            groups = [([k], find_old_margin(n, h, k, b)) for k in all_holes]
        for holes, slack in groups:
            # A closed old window has radius slack/b. If c >= b/(n*slack)
            # it cannot fit inside one open bad component for c.
            limit = Fraction(b, n) / slack
            stop = (limit.numerator + limit.denominator - 1) // limit.denominator
            step = n if b % n else 1
            for c in range((b // step + 1) * step, stop, step):
                if any(n * residue(c, a, q) >= q for q, a, _ in good):
                    continue
                counts["final hole-pair tuples"] += len(holes)
                check_final(n, h, b, c, holes, counts)


def check_example():
    n = 20
    speeds = [v for v in range(n) if v not in (9, 14)] + [20, 40]
    readings = [(1, 20, [v for v in speeds if 0 < v < 20]),
                (5, 23, [0]), (1, 11, [20]), (2, 31, [40])]
    certified = set()
    for a, q, reds in readings:
        for red in reds:
            if any(n * residue(v - red, a, q) < q for v in speeds if v != red):
                raise AssertionError((red, a, q))
            certified.add(red)
    if certified != set(speeds):
        raise AssertionError("Example omits a red hand")


def main():
    check_example()
    prime_limit = 20000
    primes = primes_to(prime_limit)
    counts = Counter()
    for n in range(11, prime_limit // 2):
        lo = bisect_right(primes, 37 * n // 20)
        hi = bisect_right(primes, 39 * n // 20)
        if n >= 102 and hi - lo >= 10:
            counts["sizes closed by short prime interval"] += 1
            continue
        for h in range(1, min(n - 2, 17 * n // 20) + 1):
            if n >= 102 and hi - bisect_right(primes, n + h - 1) >= 10:
                counts["profiles closed by short prime interval"] += 1
            else:
                check_profile(n, h, counts)
    if counts["final hole-pair tuples"] != 15498 or counts["explicit old margins"] != 21:
        raise AssertionError(f"Unexpected finite coverage: {counts}")
    for label, total in counts.items():
        print(label, total)


if __name__ == "__main__":
    main()
