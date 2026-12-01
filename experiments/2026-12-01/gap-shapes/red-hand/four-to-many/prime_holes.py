"""Exact finite controls and explicit all-red construction for N < prime p < 2N."""
from itertools import combinations
from math import isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def qualifying_observers(occupied, p):
    """The speeds have distinct residues. Return red residues and witness numerators."""
    holes = sorted(set(range(p)) - set(occupied))
    red = set(occupied)
    inverse_two = (p + 1) // 2
    witnesses = {}
    for x, y in combinations(holes, 2):
        r = (x + y) * inverse_two % p
        if r in red and r not in witnesses:
            witnesses[r] = pow((x - r) % p, -1, p)
    return witnesses


def audit_small_primes():
    configurations = 0
    for p in (3, 5, 7, 11, 13):
        for n in range((p + 1) // 2, p):
            for occupied in combinations(range(p), n):
                configurations += 1
                witnesses = qualifying_observers(occupied, p)
                holes = set(range(p)) - set(occupied)
                sums = {(x + y) % p for x in holes for y in holes}
                brute = set()
                for r in occupied:
                    for j in range(1, (p + 1) // 2):
                        if all(n * min((j*(u-r)) % p, (j*(r-u)) % p) >= p
                               for u in occupied if u != r):
                            brute.add(r)
                            break
                assert brute == witnesses.keys()
                assert n - len(brute) == p - len(sums) <= 2*n - p + 1
    return configurations


def reserved_residues(p):
    k = isqrt(p - 1) + 1
    return k, set(range(k)) | set(range(0, p, k))


def construction(n, p):
    """Validate both adjacent empty ticks for every possible red residue in O(p log p)."""
    assert prime(p) and n < p < 2*n
    k, holes = reserved_residues(p)
    assert len(holes) == k + (p-1)//k and p-len(holes) >= n
    for r in range(p):
        if r in holes:
            continue
        target = 2*r % p
        x = target % k
        y = target - x
        assert x != y and x in holes and y in holes
        j = pow((x - r) % p, -1, p)
        assert j*(x-r) % p == 1 and j*(y-r) % p == p-1
    return len(holes), p - len(holes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("Small prime configurations audited:", audit_small_primes())
    interval = set(range(17))
    witnesses = qualifying_observers(interval, 31)
    assert set(interval) - set(witnesses) == {0, 1, 15, 16}
    print("17 consecutive speeds: exactly 13 of 17 observers qualify on the 31-grid.")
    assert construction(17, 31) == (11, 20)
    assert construction(1_000_000, 1_500_007) == (2449, 1_497_558)
    print("Million-hand family: checked the two empty adjacent ticks for all 1,497,558 allowed red residues.")
