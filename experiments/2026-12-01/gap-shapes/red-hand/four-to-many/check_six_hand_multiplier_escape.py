"""Verify SIX_HAND_MULTIPLIER_ESCAPE.md with exact integer residues."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd

from check_last_blocker_handoffs import centered, maximum


def gap(speeds, p, q):
    return Fraction(min(abs(centered(p*d, q)) for d in speeds), q)


def predicted_witness(a, b, u, v, z):
    g = gcd(a, b)
    h = g // gcd(u, g)
    assert h in (2, 4) and g // gcd(v, g) == h
    n = g//h
    assert z % n == 0
    z0 = z//n
    if h == 2:
        residue = z0 % 12
        assert residue in (2, 3, 4, 6, 8, 9, 10)
        return False, Fraction(1, (3 if residue % 3 else 4)*n)
    residue = z0 % 24
    assert residue in (4, 6, 8, 12, 16, 18, 20)
    if residue in (4, 8, 16, 20):
        return False, Fraction(1, 6*n)
    if residue in (6, 18):
        return False, Fraction(1, 12*n)
    x, y = u//n, v//n
    ratio = abs(centered(y*pow(x, -1, 16), 16))
    assert ratio in (3, 5)
    p = ((7 if ratio == 3 else 5)*pow(x, -1, 16)) % 16
    return True, Fraction(p, 16*n)


def panel(limit):
    counts = Counter()
    universe = range(1, limit+1)
    for a, b in combinations(universe, 2):
        # Generate events from the phase equations directly on the physical pair sum.
        denom = a+b
        handoffs = [p for p in range(1, denom) if 6*abs(centered(p*a, denom)) == denom]
        if not handoffs:
            continue
        g = gcd(a, b)
        grid = 6*g
        assert denom % grid == 0 and denom//grid in handoffs
        full = (1 << len(handoffs))-1
        masks = defaultdict(list)
        for d in universe:
            if d not in (a, b):
                mask = sum(1 << i for i, p in enumerate(handoffs)
                           if 6*abs(centered(d*p, denom)) < denom)
                masks[mask].append(d)
        for mask, first in list(masks.items()):
            complement = full ^ mask
            if not 0 < mask < complement:
                continue
            for u in first:
                for v in masks.get(complement, ()):
                    core = (a, b, u, v)
                    core_gaps = [min(abs(centered(p*d, grid)) for d in core) for p in range(grid)]
                    for z in masks[0]:
                        erased, t = predicted_witness(*core, z)
                        best_tick = max(min(core_gap, abs(centered(p*z, grid)))
                                        for p, core_gap in enumerate(core_gaps))
                        assert erased == (6*best_tick <= grid)
                        assert erased or 4*best_tick >= grid
                        assert gap((*core, z), t.numerator, t.denominator) >= Fraction(1, 4)
                        if erased:
                            assert 8*best_tick <= grid
                        else:
                            multiplier = t*grid
                            assert multiplier in (2, 3, 4)
                            assert all(4*min(abs(centered(d*p*int(multiplier), denom)) for d in (*core, z))
                                       >= denom for p in handoffs)
                        counts['clock/pair choices'] += 1
                        counts['entirely erased grids'] += erased
                        counts['period '+str(g//gcd(g, u))] += 1
    return counts


def expanded_cases():
    # Exercise both quarter-turn repair branches, sign changes, very large lifts,
    # several scale factors and the full classification of clear spectators.
    for n in (1, 7, 48):
        for lift in (0, 10**30):
            a, b = 4*n, 4*n*(5+6*lift)
            for x, y in ((3, 9), (3, 15), (21, 9), (21, 15)):
                core = (a, b, (x+24*lift)*n, (y+24*lift)*n)
                for z0 in (4, 6, 12, 36, 12+24*lift):
                    z = z0*n
                    if z in core:
                        continue
                    # These cases are used only when z clears every original handoff.
                    if any(6*abs(centered(z*(1+6*j), 24*n)) < 24*n for j in range(4*n)):
                        continue
                    erased, t = predicted_witness(*core, z)
                    assert erased == (z0 % 24 == 12)
                    assert gap((*core, z), t.numerator, t.denominator) >= Fraction(1, 4)
    # Classify *all* clear spectator residues on each full handoff grid independently.
    for g in range(1, 81):
        for z in range(6*g):
            observed = all(abs(centered(z*(1+6*j), 6*g)) >= g for j in range(g))
            predicted = ((z % g == 0 and z % (6*g) != 0) or
                         (g % 2 == 0 and z % (g//2) == 0 and (z//(g//2)) % 6 == 3))
            assert observed == predicted


if __name__ == '__main__':
    counts = panel(40)
    assert counts['entirely erased grids'] > 0
    print(dict(counts))
    expanded_cases()
    example = (3, 4, 9, 12, 20)
    assert max(gap(example, p, 24) for p in range(24)) == Fraction(1, 8)
    assert gap(example, 3, 16) == Fraction(1, 4)
    assert maximum(example)[0] == Fraction(1, 4)
    print('Exact grid maximum 1/8 and global maximum 1/4 for (3,4,9,12,20).')
    active = (1, 3, 4, 5, 15)
    assert [[d for d in active if 6*abs(centered(d*p, 18)) < 18]
            for p in (1, 7, 13)] == [[1], [5], [4]]
    assert maximum(active) == (Fraction(2, 9), {Fraction(4, 9), Fraction(5, 9)})
    print('Three active spoilers give the sharp control value 2/9 for (1,3,4,5,15).')
