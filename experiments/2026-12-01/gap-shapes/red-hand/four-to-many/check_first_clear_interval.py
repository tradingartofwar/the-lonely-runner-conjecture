"""Finite exact proofs for the first clear interval. Python 3, standard library."""
from fractions import Fraction as F
from math import ceil, floor, gcd


def maximal_masks(masks):
    """A smaller set of blocked tests cannot help cover all tests."""
    kept = []
    for mask in sorted(set(masks), key=int.bit_count, reverse=True):
        if all(mask & other != mask for other in kept):
            kept.append(mask)
    return kept


def blocker_masks(residue, lower, upper, tests):
    """All maximal sets of tests a hand of this residue can spoil.

    Speed ratio v ranges over (lower,upper). A closed test [x,y] meets
    a strict bad band iff (n-1)/y < v < (n+1)/x for an eligible n.
    """
    events = {}
    for bit, (j, x, y) in enumerate(tests):
        for n in range((-j * residue) % 7, int(y * upper) + 2, 7):
            start = max(F(lower), (n - 1) / y)
            end = min(F(upper), (n + 1) / x)
            if start < end:
                # Bands of different n can overlap for a positive-width
                # test. Counts preserve coverage when just one band ends.
                events.setdefault(start, []).append((bit, 1))
                events.setdefault(end, []).append((bit, -1))
    active = [0] * len(tests)
    masks = {0}
    for value in sorted(events):
        for bit, change in events[value]:
            active[bit] += change
        masks.add(sum(1 << bit for bit, count in enumerate(active) if count))
    # At a cut itself the strict conditions give a subset of either
    # neighboring mask. The open cells suffice even for exact speeds.
    return maximal_masks(masks)


def can_cover(domains, missing):
    """Choose one speed-cell mask per hand. Can the union cover missing?"""
    if not missing:
        return True
    if not domains:
        return False
    # Branch on a hand after checking tests only that hand can block.
    unions = []
    for domain in domains:
        union = 0
        for mask in domain:
            union |= mask
        unions.append(union)
    choices = []
    for i, domain in enumerate(domains):
        required = missing
        for j, union in enumerate(unions):
            if i != j:
                required &= ~union
        allowed = [m for m in domain if m & required == required]
        if not allowed:
            return False
        choices.append(allowed)
    i = min(range(len(domains)), key=lambda j: len(choices[j]))
    rest = domains[:i] + domains[i + 1:]
    return any(can_cover(rest, missing & ~m) for m in choices[i])


def seven_case(k, wide):
    # Multiply shift labels by h modulo 7, so the fast residue is 1.
    excluded = {pow(k, -1, 7), pow(k + 1, -1, 7)}
    residues = sorted(set(range(1, 7)) - excluded)
    width = F(1, 2) if wide else F(0)
    tests = [(j, F(a, 2), F(a, 2) + width)
             for j in range(7) for a in range(2, 12 if wide else 13)]
    domains = [blocker_masks(r, 0, 1, tests) for r in residues]
    if not wide:
        domains.append(blocker_masks(1, k, k + 1, tests))
    return can_cover(domains, (1 << len(tests)) - 1)


ELEVEN = (24, 135, 137, 166, 171, 183, 218, 239, 286, 602)


def gap(speeds, t):
    return min(abs(v * t - round(v * t)) for v in speeds)


def covered_at_radius(speeds, left, right, radius):
    """Does every time in [left,right] have a hand at most radius away?"""
    bands = []
    for v in speeds:
        for n in range(ceil(v * left - radius), floor(v * right + radius) + 1):
            bands.append(((n - radius) / v, (n + radius) / v))
    reach = left
    for start, end in sorted(bands):
        if start > reach:
            break
        reach = max(reach, end)
        if reach >= right:
            return True
    return False


def eleven_check():
    p, d = 11, 286
    first_max = F(29, 320)
    for j in range(p):
        left = F(j, p) + F(1, p * d)
        right = F(j, p) + F(p - 1, p * d)
        assert covered_at_radius(ELEVEN, left, right, first_max)
    t = F(117, 320)
    assert 1 <= (t - F(4, p)) * p * d <= p - 1
    assert gap(ELEVEN, t) == first_max
    assert [v for v in ELEVEN if gap([v], t) == first_max] == [137, 183]
    assert F(1, p) - first_max == F(1, 3520)
    second = F(14, 17)
    assert p + 1 <= (second - F(9, p)) * p * d <= 2 * p - 1
    assert gap(ELEVEN, second) == F(3, 17)
    # The two closest opponents at the best first photo meet modulo 23.
    assert (183 - 137) % 23 == 0 and gap(ELEVEN, F(3, 23)) == F(3, 23)
    assert [v % 23 for v in ELEVEN] == [1, 20, 22, 5, 10, 22, 11, 9, 10, 4]
    for q in [124, 254, 507, 1000001]:
        assert gcd(q, 11) == 1
        family = (24 * q + 11,) + tuple(v * q for v in ELEVEN[1:])
        assert gcd(*family) == 1
        assert first_max + F(10, 286 * q) < F(1, 11)
        if q % 23 == 1:
            assert gap(family, F(3, 23)) == F(3, 23)
    print('eleven: exact first maximum 29/320; second interval 14/17; '
          'blocker-pair witness 3/23')


if __name__ == '__main__':
    for wide, cases in [(True, range(1, 6)), (False, range(1, 4))]:
        for k in cases:
            result = seven_case(k, wide)
            assert result is False, (k, wide)
            print('seven:', 'slow windows' if wide else 'all-hand ticks',
                  'k =', k, 'full cover impossible', flush=True)
    eleven_check()
