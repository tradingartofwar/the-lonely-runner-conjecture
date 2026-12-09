"""Finite certificates for SEVEN_CLASSES_ALL_RED.md; Python 3.9+, standard library."""
from collections import Counter
from math import isqrt

P = 500_009
PAIRS = 499_999
M = 1_000_000
N = M + 1


def blocks():
    """Each triple (c,lo,hi) denotes the speeds P*h+c for lo<=h<=hi."""
    yield 0, 0, 1
    for c in (1, 2, 3):
        lo = ((c - 1) * PAIRS + 2) // 3
        hi = (c * PAIRS + 2) // 3 - 1
        yield c, lo, hi
        yield -c, lo + 1, hi + 1


BLOCKS = tuple(blocks())
R = max(hi * P + c for c, lo, hi in BLOCKS)
LABELS = tuple(1 + i * P // 101 for i in range(101))


def old_speeds():
    for c, lo, hi in BLOCKS:
        yield from range(P * lo + c, P * hi + c + 1, P)


def good_ranges(c, lo, hi, j):
    """Complement the other classes' forbidden circular intervals of indices H."""
    forbidden = []
    for a, low, high in BLOCKS:
        if a == c:
            continue
        first = (low - (a - c) * j - 1) % P
        last = first + high - low + 2
        for start, end in ((first, last), (first - P, last - P)):
            left, right = max(lo, start), min(hi, end)
            if left <= right:
                forbidden.append((left, right))
    cursor = lo
    for left, right in sorted(forbidden):
        if cursor < left:
            yield cursor, left - 1
        cursor = max(cursor, right + 1)
    if cursor <= hi:
        yield cursor, hi


def check_original_reds():
    minima = []
    for c, lo, hi in BLOCKS:
        events = Counter({lo: 0, hi + 1: 0})
        for j in LABELS:
            for left, right in good_ranges(c, lo, hi, j):
                events[left] += 1
                events[right + 1] -= 1
        count = 0
        minimum = len(LABELS)
        for point in sorted(events):
            count += events[point]
            if point <= hi:
                minimum = min(minimum, count)
        minima.append(minimum)
    assert minima == [12, 8, 8, 9, 9, 10, 10]
    # Independently inspect all opponents at the first certified time for three reds.
    for c, h in ((1, 0), (2, 177000), (-3, 499999)):
        j = next(j for j in LABELS if list(good_ranges(c, h, h, j)))
        red = P * h + c
        different = (v for v in old_speeds() if (v - red) % P)
        denominator = P * P
        def gap(v):
            phase = (v - red) * (P * j - 1) % denominator
            return min(phase, denominator - phase)
        assert min(map(gap, different)) >= 2 * P - 6
    assert (2 * P - 6) * M * N > P * P * (M + N)
    assert M * (N - 1) > P * N
    print("Minimum good labels in block order 0,+1,-1,+2,-2,+3,-3:", minima)


def check_new_reds():
    pad = (R + N - 3) // (N - 2)
    # For z=P*H+c, a collision mod q with P*h+a is equivalent to H
    # lying in the translated old index interval h+(a-c)/P modulo q.
    unresolved = {}
    for c, lo, hi in BLOCKS:
        first = (-pad - c) // P + 1
        last = (R + pad - 1 - c) // P
        sides = [(first, min(last, lo - 1)), (max(first, hi + 1), last)]
        unresolved[c] = [(l, r) for l, r in sides if l <= r]

    def count():
        return sum(r - l + 1 for parts in unresolved.values() for l, r in parts)

    counts = [count()]
    for q in range(999999, 999972, -2):
        inv = pow(P, -1, q)
        for c, parts in unresolved.items():
            kept = []
            for l, r in parts:
                for a, lo, hi in BLOCKS:
                    start = (lo + (a - c) * inv) % q
                    end = start + hi - lo
                    for k in range(-((end - l) // q), (r - start) // q + 1):
                        left, right = max(l, start + k*q), min(r, end + k*q)
                        if left <= right:
                            kept.append((left, right))
            merged = []
            for left, right in sorted(kept):
                if merged and left <= merged[-1][1] + 1:
                    merged[-1] = (merged[-1][0], max(merged[-1][1], right))
                else:
                    merged.append((left, right))
            unresolved[c] = merged
        counts.append(count())
    assert R == 250003999988 and pad == 250005
    assert counts == [2500000, 1596488, 1378441, 918273, 576670, 196677,
                      196677, 90174, 40254, 40254, 23273, 23273, 23273, 15730, 0]
    print("Possible new integer reds left after each dial:", counts)


if __name__ == "__main__":
    assert all(P % d for d in range(2, isqrt(P) + 1))
    assert sum(hi - lo + 1 for _, lo, hi in BLOCKS) == M
    check_original_reds()
    check_new_reds()
