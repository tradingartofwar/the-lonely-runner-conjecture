"""Exact arithmetic replay for one added speed in a previously occupied grid slot.

Run with Python 3.10+ and assertions enabled. See ARBITRARY_LAST_SPEED.md.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from random import Random


def distant_pair(p, holes, residue):
    for x, y in combinations(sorted(holes), 2):
        a = pow(y-x, -1, p)
        offset = residue*a % p
        if min(offset, p-offset) >= len(holes):
            return x, a, offset
    raise AssertionError('The reciprocal spacing lemma guarantees a pair.')


def tick(p, red, opposite, holes):
    q = p*p
    x, a, offset = distant_pair(p, holes, (red-opposite) % p)
    return (p*x*a+offset)*pow(red-opposite, -1, q) % q


def clears(delta, numerator, denominator, hand_count):
    residue = delta * numerator % denominator
    return hand_count * min(residue, denominator-residue) >= denominator


def nearest_clearance(old, red, numerator, denominator):
    return min(min(r, denominator-r) for u in old if u != red
               for r in ((u-red)*numerator % denominator,))


def colliding_witness(old, red, copy, p, opposite, holes, newcomer):
    """old includes original red. Return a time for it or the colliding newcomer."""
    n, q = len(old)+1, p*p
    d = copy - red
    assert d and d % q == 0 and max(old)-min(old) < q
    # Apply the proof after negating all speeds if the copy is slower.
    anchor = min(old) if d > 0 else max(old)
    z = abs(red-anchor)
    if newcomer and (abs(d) >= 2*q or z*(n-2) >= q):
        a = min(abs(copy-min(old)), abs(copy-max(old)))
        b = max(abs(copy-min(old)), abs(copy-max(old)))
        return Fraction(1, a+b)
    j = tick(p, red, opposite, holes)
    observer = copy if newcomer else red
    # Distances at j and directions are computed directly. The proof shows
    # at most one of these neighbors requires a particular perturbation sign.
    sign = 1
    demands = []
    if abs(d) == q:
        for u in old:
            if u == red or u % p != red % p:
                continue
            delta = u-observer
            phase = j*delta % q
            if 2*abs(delta) > q and phase in (p, q-p):
                demands.append(1 if (phase == p) == (delta > 0) else -1)
        assert len(demands) <= 1
        if demands:
            sign = demands[0]
    return Fraction(j, q) + Fraction(sign, n*abs(d))


def check_case(p, columns, holes, observers=None):
    q = p*p
    old = sorted(c+p*i for c, h in zip(columns,holes) for i in range(p) if i not in h)
    n = len(old)+1
    used = (range(len(old)) if observers is None else observers)
    checks = 0
    for index in used:
        red = old[index]
        side = 1 - columns.index(red % p)
        j = tick(p, red, columns[side], holes[side])
        opposite_gap = min(min(r, q-r) for v in old if v % p == columns[side]
                           for r in ((v-red)*j % q,))
        assert opposite_gap >= p+len(holes[side])
        for multiplier in (-2, -1, 1, 2):
            copy = red + multiplier*q
            for newcomer in (False, True):
                t = colliding_witness(old, red, copy, p, columns[side], holes[side], newcomer)
                observer = copy if newcomer else red
                num, den = t.as_integer_ratio()
                assert n * nearest_clearance(old, observer, num, den) >= den
                assert clears(copy-red, num, den, n)
                checks += 1
    return checks


def check_hole_spacing():
    # Normalize r to 1 by dividing all hole indices by r. Translate a hole
    # to 0. This covers all four-slot configurations at the first test prime.
    p = 83
    allowed = {d for d in range(1, p) if min(pow(d, -1, p), -pow(d, -1, p) % p) >= 4}
    for triple in combinations(range(1, p), 3):
        holes = (0, *triple)
        assert any((y-x) % p in allowed for x, y in combinations(holes, 2))


def check_fractional_speed():
    p = 83
    old = [c+p*k for c in (0, 1) for k in range(p-4)]
    holes = set(range(p-4, p))
    n = len(old)+1
    for w in (Fraction(123, 17), Fraction(-87, 2), 8+Fraction(1, 10**50+1)):
        frac = w % 1
        delta = min(frac, 1-frac)
        k = max(1, -(-delta.denominator // (3*delta.numerator)))
        assert clears(w.numerator, k, w.denominator, n)
        for red in old:
            j = tick(p, red, 1-red%p, holes)
            t0 = Fraction(j, p*p)
            assert all(clears(v-red, j, p*p, n) for v in old if v != red)
            assert any(clears((w-red).numerator, t.numerator, (w-red).denominator*t.denominator, n)
                       for t in (t0, t0+k))


def shared_witness_example():
    p, n = 500_009, 1_000_001
    q = p*p
    red, newcomer = 0, q
    # For these selected slots the same perturbation clears both observers.
    time = Fraction(125_006_500_077, q) - Fraction(1, n*q)
    num, den = time.as_integer_ratio()
    assert clears(newcomer-red, num, den, n)
    assert n * min((q*num) % den, (-q*num) % den) == den
    for level in range(500_000):
        for old in (p*level, p*level+1):
            if old != red:
                assert clears(old-red, num, den, n)
            assert clears(old-newcomer, num, den, n)
    print('The same shifted time gives both members of the coinciding pair exactly one ruler.')


def verify():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    check_hole_spacing()
    check_fractional_speed()
    shared_witness_example()
    rng = Random(3817)
    p, h = 83, 4
    assert p >= 5*h*h
    # Test the hard duplicated observers for every old red across several
    # distinct slot geometries. All other observers retain their grid times.
    count = 0
    for columns, holes in [((0,1), ({0,1,2,3}, {1,3,5,7})),
                           ((2,82), ({4,20,39,82}, {3,13,27,54})),
                           ((1,50), tuple(set(rng.sample(range(p), h)) for _ in range(2)))]:
        count += check_case(p, columns, holes)
    assert count == 3792
    print('3,792 exact duplicate-observer witnesses passed on 159-hand clocks.')
    p, h = 500_009, 9
    n, q = 2*(p-h)+1, p*p
    assert n == 1_000_001 and all(p % d for d in range(2, isqrt(p)+1))
    assert (p-2*h*h+h)*(n-2) >= q and 2*n >= 3*p
    # The two opposite extremes directly exercise the near-edge perturbation
    # and early-time branches in both orientations at the target size.
    count = check_case(p, (0,p-1), (set(range(1,10)), set(range(12,21))), (0, -1))
    assert count == 16
    print('16 witnesses checked against a million original speeds. Both edge observers and both directions passed.')


if __name__ == '__main__':
    verify()
