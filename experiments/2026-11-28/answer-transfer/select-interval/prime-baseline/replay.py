"""Classify every specified lineup on the single fixed prime grid for its size."""

import csv
from itertools import combinations
from math import gcd, isqrt
import sys


def first_prime_above(n):
    for candidate in range(n + 1, 2 * n):
        if all(candidate % d for d in range(2, isqrt(candidate) + 1)):
            return candidate
    raise ValueError(f"No prime found between {n} and {2*n}")


def direct_numerators(n, p, speed):
    """Use the exact distance inequality independently for every numerator."""
    mask = 0
    for a in range(1, p):
        # |av/p - nearest integer| >= 1/n with no rounded comparison.
        residue = a * speed % p
        if n * min(residue, p - residue) >= p:
            mask |= 1 << a
    return mask


def score(n):
    p = first_prime_above(n)
    pool = range(1, 2 * n + 1)
    collision_masks = {v: sum(1 << q for q in range(2, n + 1) if v % q == 0)
                       for v in pool}
    all_collisions = sum(1 << q for q in range(2, n + 1))
    numerator_masks = {v: direct_numerators(n, p, v) for v in pool}
    all_numerators = sum(1 << a for a in range(1, p))
    eligible = decoded = reciprocal = p_divisor = full_fold = 0
    for speeds in combinations(pool, n - 1):
        collisions = 0
        for v in speeds:
            collisions |= collision_masks[v]
        if collisions != all_collisions or gcd(*speeds) != 1:
            continue

        eligible += 1
        safe = all_numerators
        for v in speeds:
            safe &= numerator_masks[v]
        reciprocal += bool(safe & (1 << 1))

        folded = {min(v % p, (-v) % p) for v in speeds}
        if 0 in folded:
            p_divisor += 1
            assert safe == 0, (n, speeds)
            continue

        missing = [b for b in range(1, (p + 1) // 2) if b not in folded]
        if not missing:
            full_fold += 1
            assert safe == 0, (n, speeds)
            continue

        a = pow(missing[0], -1, p)
        assert safe & (1 << a), (n, speeds, a)
        assert safe.bit_count() == 2 * len(missing), (n, speeds)
        decoded += 1

    assert decoded + p_divisor + full_fold == eligible
    return n, p, eligible, decoded, reciprocal, p_divisor, full_fold


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("n", "p", "eligible", "decoded_prime", "reciprocal",
                     "p_divisor_miss", "full_fold_miss"))
    for n in range(5, 12):
        writer.writerow(score(n))
