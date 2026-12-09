"""Exact independent checks for the spacing cutoff and strict departure tests."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def signed_size(value, modulus):
    residue = value % modulus
    return min(residue, modulus - residue)


def gap_in_progression(s, g):
    points = sorted({j * s % g for j in range(g // 3 - 1)})
    return max(b - a for a, b in zip(points, points[1:] + [g]))


def exceptional_steps(g):
    # Signs give identical gap lengths, so test one representative of each pair.
    return [s for s in range(1, g // 2 + 1) if g // gcd(g, s) > 3
            and s not in (1, 2) and signed_size(2 * s, g) != 1]


def spacing():
    assert gap_in_progression(3, 23) == 8
    expected = [7, 7, 8, 6, 9, 8, 8, 9, 9, 7, 10]
    for g, target in zip(range(24, 35), expected):
        observed = max(gap_in_progression(s, g) for s in exceptional_steps(g))
        assert observed == target and 3 * observed < g
    for g in (35, 36, 37, 599, 600, 601, 1000):
        assert all(3 * gap_in_progression(s, g) < g for s in exceptional_steps(g))
    print("Periods 24..34: maximum excluded-step gaps", expected)
    print("At period 23, step 3 leaves 8/23 open. Boundary checks passed.")


def blocking_steps(n, d, e):
    common = gcd(d, e)
    h, b = d // common, e // common
    # Each signed tick z corresponds to one residue of k modulo h.
    classes = {(((z - b) // n) * pow(b, -1, h)) % h
               for z in range(-h + 1, h) if (z - b) % n == 0}
    return {k for k in range(d) if k % h in classes}


def exits(n, d, speeds):
    masks = {e: blocking_steps(n, d, e) for e in speeds if e != d}
    for e, hits in masks.items():
        physical = set()
        for k in range(d):
            phase = Fraction(e * (n * k + 1), n * d) % 1
            if min(phase, 1 - phase) < Fraction(1, n):
                physical.add(k)
        assert hits == physical
    for prime in range(2, d + 1):
        if d % prime or any(prime % k == 0 for k in range(2, 1 + isqrt(prime))):
            continue
        cap = (2 * prime + n - 1) // n
        for k0 in range(d // prime):
            group = set(range(k0, d, d // prime))
            moving_hits = 0
            fixed_cover = False
            for e, hits in masks.items():
                hit_count = len(hits & group)
                if e % prime == 0:
                    assert hit_count in (0, prime)
                    fixed_cover |= hit_count == prime
                else:
                    assert hit_count <= cap
                    moving_hits += bool(hit_count)
            if not fixed_cover and group <= set().union(*masks.values()):
                assert moving_hits * cap >= prime
    counts = [sum(k in hit for hit in masks.values()) for k in range(d)]
    assert counts.count(0) == d - sum(map(len, masks.values())) + sum(max(c - 1, 0) for c in counts)
    return masks, set(range(d)) - set().union(*masks.values())


def direct_event_witness(n, speeds):
    events = {Fraction(n * k + sign, n * d) % 1
              for d in speeds for k in range(d) for sign in (-1, 1)}
    return any(all(n * signed_size(t.numerator * e, t.denominator) >= t.denominator
                   for e in speeds) for t in events)


def departures():
    # Small exact comparisons using the conjecture's ruler and an intentionally
    # larger auxiliary ruler which can leave the entire period blocked.
    panels = 0
    for speeds in combinations(range(1, 10), 3):
        for n in (3, 4):
            clean = [exits(n, d, speeds)[1] for d in speeds]
            assert any(clean) == direct_event_witness(n, speeds)
            panels += 1
    assert not any(exits(3, d, (1, 2, 3))[1] for d in (1, 2, 3))
    assert exits(3, 1, (1, 2))[1] == {0}  # The replacement just touches the edge.
    for k in (0, 1, 7, 83, 10**8):
        z = 10 + 30 * k
        speeds = (1, 2, 6, z)
        assert all((a + b) % 5 for a, b in combinations(speeds, 2))
        masks, clean = exits(5, 6, speeds)
        assert masks == {1: {0, 5}, 2: {0, 3}, z: {1, 4}} and clean == {2}
        assert [signed_size(11 * e, 30) for e in speeds] == [11, 8, 6, 10]
    counts_only = (2, 3, 7)
    assert all((a + b) % 4 for a, b in combinations(counts_only, 2))
    for d, wanted in zip(counts_only, (set(), {2}, {1, 5})):
        masks, clean = exits(4, d, counts_only)
        assert sum(map(len, masks.values())) == d and clean == wanted
    print(f"{panels} departure panels passed, including full-cover and edge-tie controls.")
    print("No-pair family: the sole clear exit of speed 6 is 11/30.")


def moving_speed():
    retained = (1, 3, 4, 5, 18)
    target = Fraction(4, 23)
    lo, hi = Fraction(94, 207), Fraction(21, 46)
    for speed, turns in zip(retained, (0, 1, 1, 2, 8)):
        assert turns + target <= speed * lo <= speed * hi <= turns + 1 - target
    assert hi - lo == Fraction(1, 414) == 2 * target / 144
    assert Fraction(3, 7) + Fraction(1, 7 * (5 + 18)) == Fraction(10, 23)
    for w in range(14, 144, 21):
        t = Fraction(5, 11) if w in (14, 140) else Fraction(10, 23)
        assert all(Fraction(signed_size(d * t.numerator, t.denominator), t.denominator) >= target
                   for d in (*retained, w))
    print("Moving-speed interval and all seven small lifts checked.")


if __name__ == "__main__":
    spacing()
    departures()
    moving_speed()
