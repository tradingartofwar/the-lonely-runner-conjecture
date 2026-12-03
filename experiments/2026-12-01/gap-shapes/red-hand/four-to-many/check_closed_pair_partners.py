"""Check unit-grid counts and the partner bound for closed failed pair families."""
from fractions import Fraction
from itertools import combinations
from math import ceil, gcd, prod


def ticks(d, j, q):
    return min(d*j % q, -d*j % q)


def unit_count(s, n):
    phi = sum(gcd(j, s) == 1 for j in range(1, s))
    low = sum(gcd(x, s) == 1 for x in range(1, (s-1)//n + 1))
    return Fraction(2*low, phi)


def verify_unit_counts():
    cases = 0
    for q in range(3, 121):
        units = [j for j in range(1, q) if gcd(j, q) == 1]
        for n in (3, 5, 6, 7, 11, 23):
            by_order = {s: unit_count(s, n) for s in range(2, q+1) if q % s == 0}
            for d in range(1, q):
                bad = sum(n*ticks(d, j, q) < q for j in units)
                assert Fraction(bad, len(units)) == by_order[q//gcd(q, d)]
                cases += 1
    return cases


def switches(ds, n, pair):
    a, b = pair
    q = a+b
    edges = set()
    for j in range(1, q//2+1):
        if n*ticks(a, j, q) < q:
            continue
        blockers = [c for c in ds if n*ticks(c, j, q) < q]
        if not blockers:
            return True, edges
        for c in blockers:
            edges.update((tuple(sorted((a, c))), tuple(sorted((b, c)))))
    return False, edges


def verify_infeasible_control():
    ds = tuple(range(1, 7))
    n = 6  # Seven physical hands; the intentionally long target is 1/6.
    pairs = list(combinations(ds, 2))
    successors = {}
    for pair in pairs:
        wins, successors[pair] = switches(ds, n, pair)
        assert not wins
    for removed in ds:
        sub = tuple(d for d in ds if d != removed)
        assert any(switches(sub, n, pair)[0] for pair in combinations(sub, 2))
    for initial in pairs:
        reached = {initial}
        queue = [initial]
        while queue:
            for edge in successors[queue.pop()] - reached:
                reached.add(edge)
                queue.append(edge)
        assert {v for edge in reached for v in edge} == set(ds)
        private = set()
        for a, b in reached:
            q = a+b
            for j in range(1, q//2+1):
                if n*ticks(a, j, q) >= q:
                    blockers = [d for d in ds if n*ticks(d, j, q) < q]
                    if len(blockers) == 1:
                        private.add(blockers[0])
        assert private == set(ds)
        for v in ds:
            partners = {b if a == v else a for a, b in reached if v in (a, b)}
            b = max(partners)
            q = v+b
            common = {c for c in partners if c != b and tuple(sorted((b, c))) in reached}
            budget = sum(unit_count(q//gcd(q, d), n) for d in {v} | common)
            assert budget >= 1
            for j in range(1, q):
                if gcd(j, q) == 1:
                    assert any(n*ticks(d, j, q) < q for d in {v} | common)
    assert all(7*ticks(d, 1, 7) >= 7 for d in ds)
    return len(pairs)


def verify_overlap():
    cases = 0
    for q in range(3, 76):
        for n in (4, 7, 11):
            units = [j for j in range(1, q) if gcd(j, q) == 1]
            for d in range(1, q):
                for k in range(2, n//2 + 1):
                    overlap = sum(n*ticks(d, j, q) < q and n*ticks(k*d, j, q) < q
                                  for j in units)
                    assert Fraction(overlap, len(units)) == unit_count(q//gcd(q, d), k*n)
                    cases += 1
    ds = (1, 2, 3, 5, 6, 9)
    half_units = (1, 2, 4, 7)
    masks = [{j for j in half_units if 7*ticks(d, j, 15) < 15} for d in ds]
    assert masks == [{1, 2}, {1, 7}, set(), set(), set(), set()]
    assert min(ticks(d, 4, 15) for d in ds) == 3
    return cases


def verify_million():
    n = 10**6
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    assert prod(primes) < n*n < 37*prod(primes)
    ratio = prod(Fraction(p, p-1) for p in primes)
    assert (2*ratio - 2)**2 > 30 and 2*ratio > 2
    partners = ceil(n/(2*ratio))
    assert partners == 76427
    return ratio, partners


if __name__ == "__main__":
    print("Primitive numerator counts verified:", verify_unit_counts())
    print("Starting pairs checked on the long-ruler control:", verify_infeasible_control())
    print("Exact overlap comparisons:", verify_overlap())
    ratio, partners = verify_million()
    print("Small-order totient ratio bound:", ratio)
    print("Million-hand necessary partners per participating speed:", partners)
