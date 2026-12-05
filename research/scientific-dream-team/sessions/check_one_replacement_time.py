"""Construct a fixed-red lonely time after one speed of 1,...,N-1 changes."""
from collections import Counter
from fractions import Fraction


def one_replacement_time(n, removed, added):
    """Return a time and the case of the proof, for n >= 4 and added >= n."""
    if not (n >= 4 and 1 <= removed < n and added >= n):
        raise ValueError("Expected n >= 4, 1 <= removed < n, and added >= n")
    if added % n:
        return Fraction(1, n), "original grid"

    if 2 * removed > n:
        base = Fraction(1, removed)
        branch = "upper half"
    else:
        lower = n + removed
        q = lower + (1 - lower) % removed
        base = Fraction((q - 1) // removed, q)
        branch = "lower half"

    phase = (added * base) % 1
    gap = min(phase, 1 - phase)
    shortfall = Fraction(1, n) - gap
    if shortfall <= 0:
        return base, branch + ", already clear"

    step = shortfall / added
    if phase > Fraction(1, 2):
        step = -step
    kind = "collision" if not phase else "one tick"
    return base + step, branch + ", " + kind


def tick_distances(speeds, time):
    j, q = time.as_integer_ratio()
    return tuple(min(j * d % q, -j * d % q) for d in speeds)


def main():
    assert tick_distances((1, 2, 3), Fraction(1, 4)) == (1, 2, 1)
    t, _ = one_replacement_time(4, 2, 4)
    assert t == Fraction(3, 7) and tick_distances((1, 3, 4), t) == (3, 2, 2)
    t, _ = one_replacement_time(5, 2, 5)
    assert t == Fraction(11, 25) and tick_distances((1, 3, 4, 5), t) == (11, 8, 6, 5)
    assert tick_distances((1, 4, 5, 9), Fraction(5, 14)) == (5, 6, 3, 3)

    counts = Counter()
    for n in range(4, 41):
        for removed in range(1, n):
            retained = [d for d in range(1, n) if d != removed]
            additions = set(range(n, 9 * n + 1))
            additions.update(m * n for m in range(1, 2 * n + 1))
            additions.update((n * 10**30, n * 10**30 + 1))
            for added in sorted(additions):
                t, case = one_replacement_time(n, removed, added)
                distances = tick_distances([*retained, added], t)
                assert n * min(distances) >= t.denominator, (n, removed, added, t)
                counts[case] += 1
    print(sum(counts.values()), "clock choices")
    for case, count in sorted(counts.items()):
        print(case, count)


if __name__ == "__main__":
    main()
