"""Prime-square progressions and the two-outsider theorem. Python 3.10+."""
from functools import lru_cache
from itertools import combinations, product


def blocked(p, j, w):
    q = p*p
    return min(j*w % q, -j*w % q) < p


def tick(p, r, x, y):
    q = p*p
    a = pow((y-x) % p, -1, p)
    c = r*a % p
    return (c-p)*pow(r+p*x, -1, q) % q


def curve(p, r, d, w):
    return frozenset(x for x in range(p) if blocked(p, tick(p, r, x, x+d), w))


def matching_bound(p, r, d, holes, residues):
    starts = frozenset(x for x in holes if (x+d) % p in holes)
    @lru_cache(None)
    def pairs(i, unused):
        if i == len(residues):
            return 0
        best = pairs(i+1, unused)
        step = r*d*pow(residues[i], -1, p) % p
        for x in unused:
            y = (x+step) % p
            if y in unused:
                best = max(best, 1+pairs(i+1, unused-{x, y}))
        return best
    return min(len(starts), len(residues)+pairs(0, starts))


def check_matching():
    for p in (5, 7, 11):
        for r,d in ((1,1),(2,3)):
            for residues in ((1,), (2,3), (1,2,3)):
                rows = []
                for s in residues:
                    expected_step = r*d*pow(s, -1, p) % p
                    expected = {frozenset((x,(x+expected_step)%p)) for x in range(p)}
                    actual = {curve(p,r,d,s+p*k) for k in range(p)}
                    assert actual == expected
                    rows.append(actual)
                for holes in (set(range(p)),set(range(p-2)),{x*x%p for x in range(p)}):
                    starts = {x for x in holes if (x+d)%p in holes}
                    actual = max(len(starts.intersection(frozenset.union(*edges)))
                                 for edges in product(*rows))
                    assert actual == matching_bound(p,r,d,holes,residues)


def check_five(p):
    # Multiplication by a unit sends any five-term progression of lift indices
    # to consecutive indices, and its translation can be chosen arbitrarily by
    # varying the multiplier's next digit. Sweep every possible resulting r.
    q = p*p
    for r in range(1,p):
        moments = [tick(p,r,x,y) for x,y in combinations(range(5),2)]
        assert len({min(j,q-j) for j in moments}) == 10
        masks = {sum(1<<i for i,j in enumerate(moments) if blocked(p,j,w))
                 for w in range(1,q//2+1)}
        assert all((a | b) != (1<<10)-1 for a in masks for b in masks)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    check_matching()
    reference = {2+7*x for x in (4,5,6)}
    old = reference | {7}
    openings = {j for j in range(1,25) if all(not blocked(7,j,w) for w in old)}
    assert len(openings) == 6
    assert all(blocked(7,j,1) or blocked(7,j,20) for j in openings)
    assert min(min(2*w%9,-2*w%9) for w in old|{1,20}) == 2
    for p in (5,7,11,13,17,19,23,29,31,37,41,43):
        check_five(p)
    print('All two-hand masks leave an opening on every five-term progression for the tested primes through 43.')
    print('Parallel-edge formula and exact matching bound passed independent small cases.')
