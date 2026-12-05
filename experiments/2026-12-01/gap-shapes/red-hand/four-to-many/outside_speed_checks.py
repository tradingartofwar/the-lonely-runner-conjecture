"""Independent checks for prime probes and the centered-fiber guarantee."""
from math import isqrt


def prime_list(a,b):
    return [k for k in range(max(a,2),b+1) if all(k%d for d in range(2,isqrt(k)+1))]


def dist_mod(value, q):
    residue = value % q
    return min(residue, q-residue)


def check_numeric():
    p = 500_009
    q = p*p
    b = (q-1)//1_000_000
    assert b == 250_009
    lo, hi = b//2+1, min(b,p-1-b)
    primes = prime_list(lo,hi)
    assert len(primes) == 10_309 and min(primes) == 125_017 and max(primes) == 249_989
    assert (q-1)//1_000_020 == 250_004 and (q-1)//1_000_021 == 250_003
    assert 10_309-1 >= 21 and p-2 == 500_007
    # Simulate the largest possible addition for one red, with arbitrary
    # deterministic second digits for all 500,007 outsider residues. In
    # the chosen family each has at most one blocked k. The two old speed
    # columns clear throughout. Check an actual surviving time directly.
    n = 1_000_000 + p-2
    b_enlarged = (q-1)//n
    a = (p-1)//2
    old_columns = (0, 1)
    outsiders = [s + p*((s*s+2) % p) for s in range(2, p)]
    spoiled = set()
    for v in outsiders:
        phase = (v*a) % p
        small = phase if phase <= b_enlarged else phase-p
        if abs(small) <= b_enlarged:
            k = ((small - v*a)//p)*pow(v, -1, p) % p
            spoiled.add(k)
    assert len(spoiled) <= len(outsiders)
    k = next(k for k in range(p) if k not in spoiled)
    j = a+p*k
    assert all(n*dist_mod(v*j, q) >= q for v in outsiders)
    assert all(n*dist_mod(v*j, q) >= q for c in old_columns for k in range(500_000)
               if (v := c+p*k) != 0)


def check_general(p, b):
    q = p*p
    probes = prime_list(b//2+1, min(b,p-1-b))
    assert 2*b*b < q
    # Normalize one arbitrary missing opposite slot to 1 by multiplying by its inverse.
    # Then the occupied non-missing slots all have residue 1 modulo p.
    for ell in probes:
        assert all(dist_mod(v*ell,q)>b for v in range(p+1,q,p))
    for v in range(2,q-1):
        assert sum(dist_mod(v*ell,q)<=b for ell in probes) <= 1
    # Once the center fiber becomes available, full columns stay clear.
    b2 = (q-1)//(2*p+3)
    assert b2 < (p-1)//2
    a = (p-1)//2
    for k in range(p):
        j = a+p*k
        assert all(dist_mod(v*j,q)>b2 for v in range(1,q,p))
    for v in range(1,q):
        assert sum(dist_mod(v*(a+p*k),q)<=b2 for k in range(p))<=1


def repeated_residue_failure(p,h):
    # Two groups of size p-h with disjoint missing levels after reflecting the
    # second group's speeds. Red 0 and its classmate p fill the same new class.
    q = p*p
    assert 2*h <= p
    first = [1+p*k for k in range(p) if k >= h]
    second = [-(1+p*k) for k in range(p) if not (h <= k < 2*h)]
    # Each positive unit lift of 1 occurs in at least one group's signed speeds.
    assert set(first).union(-v for v in second) == set(range(1,q,p))
    assert all((v % p) in (1,p-1) for v in first+second)
    all_opponents = first+second+[p]
    n = len(all_opponents)+1
    assert n==2*(p-h)+2
    assert n*(p-1)<2*q
    for j in range(q):
        if j%p:
            assert min(dist_mod(v*j,q) for v in all_opponents) <= (p-1)//2
        else:
            assert dist_mod(p*j,q)==0
    odd = [v if v%2 else v+q for v in all_opponents]
    assert all(v%2 for v in odd)   # t=1/2 clears red by half a turn


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    check_numeric()
    for p in (7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        for b in (p//2, p//2+min(3,p//8)):
            check_general(p,b)
    for p,h in ((17,4),(23,6),(31,9)):
        repeated_residue_failure(p,h)
    print('Prime constants, all small relative speed residues, centered bounds, and repeated-class boundary passed.')
