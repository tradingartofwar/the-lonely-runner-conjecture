"""Finite certificate for eleven blockers on the 361-tick dial. Python 3.10+."""
from itertools import combinations
from fractions import Fraction
from math import comb, prod

P = 19
Q = P * P
TICKS = tuple(a for a in range(1, Q // 2 + 1) if a % P)


def gap_ticks(v, a, q):
    phase = a * v % q
    return min(phase, q - phase)


def blocker(v):
    return sum(1 << i for i, a in enumerate(TICKS) if gap_ticks(v, a, Q) < P)


def upper_bound(covered, candidates, slots):
    """Ignore overlaps among the future gains, an upper bound on the union."""
    gains = sorted(((band & ~covered).bit_count() for band in candidates), reverse=True)
    return covered.bit_count() + sum(gains[:slots])


def verify_eleven():
    bands = [blocker(v) for v in TICKS]
    target = len(TICKS)
    assert target == 171 and all(b.bit_count() == 18 for b in bands)
    assert all(a & b for a, b in combinations(bands, 2))
    # A hypothetical full cover by eleven has a tick shared by at least five.
    # Rotate that tick to 1. Its blockers are exactly the speeds 1 through 18
    # up to sign. The other six speeds range over all 171 signed unit classes.
    seeds_passed = 0
    second_stage_max = 0
    for five in combinations(range(1, P), 5):
        covered = 0
        for v in five:
            covered |= bands[TICKS.index(v)]
        if upper_bound(covered, bands, 6) < target:
            continue
        seeds_passed += 1
        for i, first in enumerate(bands):
            # Order the remaining six distinct classes by their representatives.
            # Allowing bands from the seed again can only raise the bound.
            score = upper_bound(covered | first, bands[i+1:], 5)
            second_stage_max = max(second_stage_max, score)
            assert score < target
    assert seeds_passed == 17
    print(f'{comb(18,5)} five-speed seeds, {seeds_passed} reach the second check; '
          f'second-stage upper bound {second_stage_max}/{target}')


def clearance(speeds, red, a, q):
    return min(gap_ticks(v - red, a, q) for v in speeds if v != red)


def primes(n):
    factors = set()
    d = 2
    while d*d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d += 1
    if n > 1:
        factors.add(n)
    return factors


def spectator_test(opponents):
    # All reflected best observations on the square; preserve tied spoilers
    # by selecting only rows with a unique strict blocker.
    peaks = [a for a in range(1, Q//2+1) if min(gap_ticks(v, a, Q) for v in opponents) == 18]
    sole = set()
    for a in peaks:
        blocked = [v for v in opponents if gap_ticks(v, a, Q) < P]
        if len(blocked) == 1:
            sole.add(blocked[0])
    assert sole == {12, 122, 137, 340, 630}
    dials = set()
    for u, v in combinations(sorted(sole), 2):
        dials.update(primes(v-u), primes(u+v))
    retained = tuple(s for s in opponents if s != 5)
    missing = [q for q in dials if all(s % q for s in retained)]
    product = prod(missing)
    newcomer = product * ((5 * pow(product, -1, Q)) % Q)
    assert newcomer == 7121698924103064007496 and newcomer % Q == 5
    changed = (*retained, newcomer)
    assert len(dials) == 20 and all(any(s % q == 0 for s in changed) for q in dials)
    assert newcomer % 41 == 0 and min(gap_ticks(s, 9, 41) for s in retained) == 3
    t = Fraction(9, 41) + Fraction(1, 19*newcomer)
    assert min(abs(v*t-round(v*t)) for v in changed) == Fraction(1, 19)
    print('same five sole spoilers; all twenty selected prime grids fail; moved time earns 1/19')


def controls():
    regular = tuple(range(19))
    assert [a for a in range(Q) if 19*clearance(regular, 0, a, Q) >= Q] == list(range(19,Q,19))

    positive = (0, *range(1, 12), *(19*i for i in range(1, 8)))
    assert clearance(positive, 0, 20, Q) == 19
    for red in positive:
        assert any(clearance(positive, red, a, 19) >= 1 for a in range(1,19)) or any(
            clearance(positive, red, a, Q) >= P for a in TICKS)

    outside = (0, 5, 12, 19, 38, 44, 86, 93, 122, 137, 259, 312, 340,
               432, 528, 630, 690, 800, 812)
    assert all(any(v % b == 0 for v in outside[1:]) for b in range(2, 41))
    assert max(clearance(outside, 0, a, Q) for a in range(Q)) == 18
    for a, only_spoiler in [(104, 340), (179, 12)]:
        assert clearance(outside, 0, a, Q) == 18
        assert [v for v in outside[1:] if gap_ticks(v, a, Q) < P] == [only_spoiler]
    assert 340-12 == 8*41
    assert clearance(outside, 0, 9, 41) == 3
    spectator_test(outside[1:])
    print('regular isolated ticks and all nineteen choices of red on the positive control verified')
    print('second control: no denominator through 40; best on the square 18/361; '
          'two sole spoilers lead to 9/41 with clearance 3/41')


if __name__ == '__main__':
    verify_eleven()
    controls()
