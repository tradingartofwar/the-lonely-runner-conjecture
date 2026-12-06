"""Verify the two-moment criterion and two 17-hand finishing-speed examples.

Use Python 3.10 or later. All comparisons include equality as safe for red.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def distance_numerator(speed, tick, denominator):
    position = speed * tick % denominator
    return min(position, denominator - position)


def blocks(speed, tick, denominator, hands):
    return hands * distance_numerator(speed, tick, denominator) < denominator


def half_grid_openings(speeds):
    return {j for j in range(1, 145) if all(not blocks(v, j, 289, 17) for v in speeds)}


def closing_residues(openings):
    return {v for v in range(289) if all(blocks(v, j, 289, 17) for j in openings)}


def check_examples():
    common = {1, 4, 6, 7, 10, 16, 19, 22, 23, 25, 26, 29}
    for a, b, c in product((14, 28), (15, 30), (17, 34)):
        old = common | {a, b, c}
        assert len(old) == 15
        openings = half_grid_openings(old)
        assert openings == {24, 32, 64, 112, 128}
        assert closing_residues(openings) == closing_residues((24, 112)) == {0, 36, 253}
        assert min(distance_numerator(v, 11, 24) for v in old) == 2
        assert distance_numerator(36, 11, 24) == 12
        assert max(old) <= 34
    assert 8 * 36 % 289 == 288
    assert 24 == 3 * 8 and 112 == 14 * 8
    assert Fraction(34, 17 * 82) <= Fraction(1, 12) - Fraction(1, 17)
    print('Eight old lineups leave five reflected pairs. Only 0 and ±36 mod 289 close them all.')

    # Old basis from the previous 33-magnitude family, removing 6 and 19
    # and inserting 3. The calculation of the remaining speed uses its two ticks.
    old = {2, 3, 8, 10, 14, 17, 18, 20, 22, 23, 24, 25, 26, 30, 32}
    assert half_grid_openings(old) == {31, 47}
    assert 9 * 164 % 289 == 31 and -5 * 164 % 289 == 47
    assert 164 * 37 % 289 == 288
    assert closing_residues((31, 47)) == {0, 37, 252}
    assert min(distance_numerator(v, 1, 28) for v in old | {37}) >= 2
    print('Different old lineup: only 0 and ±37 mod 289 close both remaining reflected pairs.')


def two_change_replacements(maximum, originals):
    # The budget fixes 17 or 34 for the non-unit ticks. On the unit ticks
    # ignore this interchangeable non-unit speed. Test every two-label change
    # from the three previously known unit patterns, independently of new covers.
    unit_ticks = [j for j in range(1, 145) if j % 17]
    hit = {v: sum(1 << i for i, j in enumerate(unit_ticks) if blocks(v, j, 289, 17))
           for v in range(1, maximum+1) if v % 17}
    full = (1 << len(unit_ticks)) - 1
    patterns = set()
    for seed in originals:
        old = seed - {17}
        for pair in combinations(old, 2):
            core = old.difference(pair)
            holes = full
            for v in core:
                holes &= ~hit[v]
            # Permit an unchanged member of the removed pair to return, so
            # this covers one-label changes as well as two-label changes.
            for u, w in combinations(sorted(set(hit)-core), 2):
                if w != maximum or holes & ~(hit[u] | hit[w]):
                    continue
                patterns.add(frozenset(core | {u, w}))
    return patterns


def check_exchanges():
    core = {2, 6, 8, 10, 14, 17, 18, 19, 20, 22, 25, 26, 30}
    originals = [core | s for s in ({12, 16, 31}, {12, 31, 32}, {23, 24, 32})]
    assert not two_change_replacements(36, originals)
    for maximum, removed, added in [(37, {6, 19}, {3, 37}), (38, {18, 24}, {36, 38})]:
        predicted = frozenset((originals[-1] - {17} - removed) | added)
        assert two_change_replacements(maximum, originals) == {predicted}
    print('Two substitutions yield patterns at 37 and 38 and miss the new class at 36.')


def check_general_rule():
    # Independent rational probes of the continuous identity, including exact
    # threshold hits. The algebra in the note covers irrational phases as well.
    for n in range(3, 22):
        for h, k in combinations(range(1, n), 2):
            if gcd(h, k) != 1 or h + k > n:
                continue
            for denom in (n, n * k, n*n, 2*n + 1):
                for a in range(denom):
                    joint = blocks(a, h, denom, n) and blocks(a, k, denom, n)
                    assert joint == (n*k*distance_numerator(a, 1, denom) < denom)
    for n in range(3, 26):
        q = n*n
        joint = {v for v in range(q) if blocks(v, 1, q, n) and blocks(v, n-1, q, n)}
        assert joint == {0, 1, q-1}
        assert {v for v in joint if blocks(v, n+1, q, n)} == {0}
        # Normalize one invertible tick to 1. The only candidates are 0, ±1,...,±(n−1).
        for u in range(1, q):
            if gcd(u, q) == 1:
                assert any(blocks(v, u, q, n) for v in range(1, n))
    print('Two- and three-tick bounds verified through N=25. The proof applies for all N≥3.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the certificate checks.')
    check_examples()
    check_exchanges()
    check_general_rule()
