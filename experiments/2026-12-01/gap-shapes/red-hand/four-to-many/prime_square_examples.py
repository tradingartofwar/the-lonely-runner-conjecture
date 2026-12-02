"""A prime-square clock for groups of speeds congruent modulo p.

An old speed class is a residue c+p*s modulo p²; s is its level in column c.
All arithmetic is integral. Run with Python 3.10+ and assertions enabled.
"""
from itertools import combinations
from math import isqrt


def residue_distance(v, j, q):
    phase = v*j % q
    return min(phase, q-phase)


def blocked(v, j, p):
    return residue_distance(v, j, p*p) < p


def edge(p, a, speed):
    """Indices k for which speed s+p*h crowds red at (a+p*k)/p²; p∤s."""
    h, s = divmod(speed, p)
    inverse = pow(s, -1, p)
    last = -inverse * (a*s // p + a*h) % p
    return frozenset((last, (last-inverse) % p))


def speed_of_edge(p, a, k, other):
    """A speed that blocks the two distinct lifts k,other. The other choice is its sign."""
    s = pow(other-k, -1, p)
    r = a*s % p
    return (r-p)*pow(a+p*k, -1, p*p) % (p*p)


def tick_from_two_holes(p, red, opposite_residue, first_hole, second_hole):
    """Time j/p² from two vacant levels of a different residue column.

    The red hand and any hands congruent to it must occupy distinct levels.
    Opposite hands may occupy any levels except the given two.
    """
    q = p*p
    difference = (red-opposite_residue) % q
    a = pow(second_hole-first_hole, -1, p)
    interior_offset = difference*a % p
    if interior_offset == 0:
        raise ValueError('Red must lie in a different column from the two holes')
    desired = (p*first_hole*a + interior_offset) % q
    return pow(difference, -1, q) * desired % q


def witness_for_two_columns(p, speeds, red):
    q = p*p
    slots = {v % q for v in speeds}
    if len(slots) != len(speeds) or red % q not in slots:
        raise ValueError('Use distinct occupied residues including red')
    groups = {v % p for v in slots}
    others = groups - {red % p}
    if not others:
        return 1
    if len(others) != 1:
        raise ValueError('Expected at most two occupied columns')
    if sum(v % p == red % p for v in slots) == 1:
        return p
    opposite = others.pop()
    missing = (h for h in range(p) if opposite+p*h not in slots)
    holes = [h for _,h in zip(range(2), missing)]
    if len(holes) < 2:
        raise ValueError('The opposite column needs two empty levels for this construction')
    return tick_from_two_holes(p, red, opposite, *holes)


def check_edge_rule(p):
    q = p*p
    for a in range(1, p):
        all_edges = set()
        for v in range(1, q//2+1):
            actual = {k for k in range(p) if blocked(v, a+p*k, p)}
            if v % p == 0:
                assert not actual
                continue
            assert actual == edge(p, a, v) and len(actual) == 2
            all_edges.add(frozenset(actual))
            i, j = sorted(actual)
            assert speed_of_edge(p, a, i, j) in {v, q-v}
        assert len(all_edges) == p*(p-1)//2
        assert all(blocked(0, a+p*k, p) for k in range(p))


def check_hole_count(p):
    q = p*p
    for opposite in range(1,p):
        for count in range(1,p+1):
            holes = set(range(count))
            red = p*(p-1)
            generated = {tick_from_two_holes(p, red, opposite, h, h2)
                         for h in holes for h2 in holes if h != h2}
            opposite_slots = [opposite+p*s for s in range(p) if s not in holes]
            actual = {j for j in range(1,q) if j%p and
                      all(not blocked(v-red, j, p) for v in opposite_slots)}
            assert generated == actual and len(actual) == count*(count-1)


def check_small_clocks(p):
    # Column translations and exchanging their names allow only c0=0 here.
    # Sweep every choice of p slots from c0=0 and every possible opposite column.
    q = p*p
    for opposite in range(1,p):
        available = [p*h+c for c in (0, opposite) for h in range(p)]
        for speeds in combinations(available,p):
            for red in speeds:
                j = witness_for_two_columns(p,speeds,red)
                assert all(not blocked(v-red, j, p) for v in speeds if v!=red)


def verify():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    for p in (3,5,7,11,17):
        check_edge_rule(p)
        check_hole_count(p)
    for p in (3,5,7):
        check_small_clocks(p)
    # Densest two-column small cases below the stated p-2 cap, including
    # lineups with more than p hands and negative independent integer lifts.
    for p in (5,7,17):
        q = p*p
        for c in range(1,p):
            slots = [a+p*h for a in (0,c) for h in range(p) if h not in (0,1)]
            speeds = [v-(v+1)*q for v in slots]
            for v in speeds:
                j = witness_for_two_columns(p,speeds,v)
                assert all(not blocked(u-v, j, p) for u in speeds if u!=v)
    p = 500_009
    assert all(p % d for d in range(2,isqrt(p)+1))
    assert p-500_000 == 9
    assert 9*8 == 72 and 8*7 == 56 and 7*6 == 42
    # A worked million-hand instance. Both columns leave the first nine levels
    # empty. Verify two observers across all 999,999 opponents. The formula
    # and proof apply equally to any two sets of nine empty levels.
    q = p*p
    for col, opposite in ((0,1),(1,0)):
        red = col + p*(p-1)
        j = tick_from_two_holes(p, red, opposite, 0, 1)
        gap = min(residue_distance(c+p*h-red, j, q)
                  for c in (0,1) for h in range(9,p) if c+p*h!=red)
        assert gap == p
        moments = {tick_from_two_holes(p, red, opposite, x, y)
                   for x in range(9) for y in range(9) if x != y}
        assert len(moments) == 72
        # Fill holes 0 and 1 one at a time in the opposite remainder class.
        after_one = {k for k in moments if not blocked(opposite-red, k, p)}
        after_two = {k for k in after_one if not blocked(opposite+p-red, k, p)}
        assert len(after_one) == 56 and len(after_two) == 42
        assert all(not blocked(col-red, k, p) for k in moments)
    print('Edge formula and inverse verified for p=3,5,7,11,17.')
    print('Every slot selection and observer for two columns passed at p=3,5,7.')
    print('Million-hand check: 500000 per column, p=500009, clearance 1/500009.')


if __name__ == '__main__':
    verify()
