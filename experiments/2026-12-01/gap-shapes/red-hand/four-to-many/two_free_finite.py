"""Exact finite part of the LR7 two-free-speed proof candidate.

Run with Python 3. For the three fixed-red profiles, the note proves that
a case outside these loops already has a witness. A pair in the loops is
removed only after an integer comparison checks every opponent at a/q.
"""
from math import gcd


def clears(v, a, q, n):
    phase = a * v % q
    return n * min(phase, q - phase) >= q


def check_profile(n, core):
    easy = [q for q in range(2, n + 1) if all(v % q for v in core)]
    diameter = n - 2
    last_b = 4 * n * diameter // (n - 4)
    pending = [(b, c)
               for b in range(1, last_b + 1)
               for c in range(b, (n - 1) * max(b, diameter))
               if all(b % q == 0 or c % q == 0 for q in easy)]
    count = len(pending)
    largest = 0
    for q in range(n + 1, 65):
        for a in range(1, q // 2 + 1):
            if gcd(a, q) != 1 or not all(clears(v, a, q, n) for v in core):
                continue
            before = len(pending)
            pending = [(b, c) for b, c in pending
                       if not (clears(b, a, q, n) and clears(c, a, q, n))]
            if len(pending) < before:
                largest = q
            if not pending:
                return count, largest
    raise AssertionError((n, core, pending[:5]))


if __name__ == "__main__":
    total = 0
    for n in range(11, 17):
        profiles = {"zero": (*range(1, n - 3), n - 2),
                    "interior": tuple(range(1, n - 2))}
        if n == 11:
            profiles["right"] = tuple(range(2, n - 1))
        for name, core in profiles.items():
            count, largest = check_profile(n, core)
            print(n, name, count, "pairs; largest witness denominator", largest)
            total += count
    print("Profile/pair checks:", total)
