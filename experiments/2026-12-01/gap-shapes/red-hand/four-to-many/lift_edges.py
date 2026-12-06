"""Exact checks for missing pairs of lifts on an odd prime-square clock.

All proofs covering infinitely many primes are in PRIME_SQUARE_OPENINGS.md. This replay
checks the formulas, sharp 17-hand example, and finite five-hole comparisons.
Run with Python 3.10+ and assertions enabled. No third-party packages required.
"""
from itertools import combinations
from math import comb


def blocks(p, speed, tick):
    q = p*p
    residue = (speed*tick) % q
    return min(residue, q-residue) < p


def tick_for_pair(p, r, x, y):
    """Return the smaller representative of two reflected primitive ticks."""
    a = pow((y-x) % p, -1, p)
    c = (r*a) % p
    q = p*p
    j = ((c-p)*pow(r+p*x, -1, q)) % q
    return min(j, q-j)


def edges_for_class(p, r):
    edges = {tick_for_pair(p, r, x, y): (x, y)
             for x, y in combinations(range(p), 2)}
    assert len(edges) == comb(p, 2)
    return edges


def graph(p, v, edges):
    neighbors = [set() for _ in range(p)]
    for j, (x, y) in edges.items():
        if blocks(p, v, j):
            neighbors[x].add(y)
            neighbors[y].add(x)
    return neighbors


def contains_clique(neighbors, order):
    def extend(candidates, still_needed):
        if still_needed == 0:
            return True
        while len(candidates) >= still_needed:
            vertex = candidates.pop()
            if extend(candidates & neighbors[vertex], still_needed-1):
                return True
        return False

    return extend(set(range(len(neighbors))), order)


def five_hole_check(p):
    # Multiplying all magnitudes by an invertible residue permutes grid times.
    # Set the reference class to 1. Then a multiplier congruent to 1 mod p
    # translates its lift indices and takes the first outsider, up to sign, to
    # its representative between 2 and (p-1)/2. The second remains arbitrary.
    edges = edges_for_class(p, 1)
    units = [v for v in range(1, p*p//2+1) if v % p not in (0, 1, p-1)]
    graphs = {v: graph(p, v, edges) for v in units}
    return any(contains_clique([x | y for x, y in zip(graphs[a], graphs[b])], 5)
               for a in range(2, (p+1)//2) for b in units)


def verify():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for r in range(1, p):
            edges = edges_for_class(p, r)
            assert all(j % p for j in edges)
            for j, pair in edges.items():
                assert tuple(k for k in range(p) if blocks(p, r+p*k, j)) == pair
                assert not any(blocks(p, p*k, j) for k in range(1, p))
        edges = edges_for_class(p, 1)
        for v in range(1, p*p//2+1):
            if v % p:
                g = graph(p, v, edges)
                assert sum(map(len, g)) == 2*(p-1)
                assert not contains_clique(g, 3)
    print('Pair correspondence and outsider triangle theorem checked through p=23.')

    p = 17
    holes = {7, 11, 13, 15}
    reference = {1+p*k for k in range(p) if k not in holes}
    q = p*p
    edges = edges_for_class(p, 1)
    available = {j for j, (a, b) in edges.items() if a in holes and b in holes}
    speeds = reference | {17, 7, 11}
    assert len(speeds) == 16 and len(available) == 6
    assert all(any(blocks(p, v, j) for v in (7, 11)) for j in available)
    assert all(any(blocks(p, v, j) for v in speeds) for j in range(q))
    assert min(min(v % 8, (-v) % 8) for v in speeds) == 1
    print('Two outsiders, 7 and 11, erase all six four-hole candidates and all 289 ticks.')
    print('Minimum clearance at t=1/8 for the same red hand is 1/8.')

    # For p=17, exact maximum number of edges a single outsider can erase
    # from every h-subset. The normalization in five_hole_check applies here.
    best = [0]*(p+1)
    for v in range(2, (p+1)//2):
        m = [sum(1 << x for x in nbrs) for nbrs in graph(p, v, edges)]
        e = [0]*(1 << p)
        for subset in range(1, 1 << p):
            smaller = subset & (subset-1)
            vertex = (subset ^ smaller).bit_length()-1
            e[subset] = e[smaller] + (smaller & m[vertex]).bit_count()
            size = subset.bit_count()
            best[size] = max(best[size], e[subset])
    assert best[2:] == [1,2,4,5,6,8,9,10,11,12,13,13,14,15,15,16]
    print('Single-outsider maxima, h=2..17:', best[2:])
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    for p in primes:
        assert not five_hole_check(p)
    print('No two-outsider cover of five holes at these primes:', primes)


if __name__ == '__main__':
    verify()
