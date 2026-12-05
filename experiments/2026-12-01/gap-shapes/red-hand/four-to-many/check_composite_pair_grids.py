"""Check the gcd-layer criterion, the erased pair grids, and the CRT family."""
from itertools import combinations
from math import gcd


def prime_factors(q):
    factors = []
    for p in range(2,q+1):
        if q%p==0 and all(p%r for r in factors):
            factors.append(p)
    return factors


def direct_count(n,differences,q):
    return sum(all(n*min((a*d)%q,(-a*d)%q)>=q for d in differences)
               for a in range(q))


def short_grid_count(n,differences,q):
    """q<=2n; count primitive and imprimitive numerators, preserving equality."""
    assert 2<=q<=2*n
    total = 0
    for s in range(2,q+1):
        if q%s or any(d%s==0 for d in differences):
            continue
        units = sum(gcd(j,s)==1 for j in range(1,s))
        blocked_pairs = set()
        if s>n:
            blocked_pairs = {min(d%s,(-d)%s) for d in differences if gcd(d,s)==1}
        total += units-2*len(blocked_pairs)
    return total


def sharp_pattern(n,differences,q):
    """Non-alias composite q in (N,2N]. Return whether all its times fail."""
    factors = prime_factors(q)
    assert factors != [q] and n<q<=2*n and all(d%q for d in differences)
    pairs = {min(d%q,(-d)%q) for d in differences if gcd(d,q)==1}
    required = sum(gcd(j,q)==1 for j in range(1,q))//2
    return (len(pairs)==required and
            all(any(d%(q//p)==0 for d in differences) for p in factors))


def check_layers():
    checks = 0
    for n in range(3,9):
        for ds in combinations(range(1,13),n-1):
            for q in range(2,2*n+1):
                hits = direct_count(n,ds,q)
                assert hits==short_grid_count(n,ds,q)
                if n<q and prime_factors(q)!=[q] and all(d%q for d in ds):
                    assert bool(hits) != sharp_pattern(n,ds,q)
                checks += 1
    print('Layer counts compared with full integer grids:',checks)


def check_erasure():
    for r in (5,7,11,13,17,23,31,53,101):
        q = 3*r
        n = (q+1)//2
        ds = (set(range(1,n))-{6})|{q-1}
        assert len(ds)==n-1 and 1 in ds and n-1 in ds and q-1 in ds
        assert sharp_pattern(n,ds,q) and direct_count(n,ds,q)==0
        assert min(min(d%n,(-d)%n) for d in ds)==1
    ds = {1,2,3,4,5,7,14}
    assert short_grid_count(8,ds,15)==0
    ds.remove(5)
    ds.add(8)
    valid = [a for a in range(15) if all(8*min(a*d%15,-a*d%15)>=15 for d in ds)]
    assert valid==[3,6,9,12] and all(gcd(a,15)!=1 for a in valid)
    print('Matched q=15 change: zero survivors; then only', valid)


def crt_target(primes,radius):
    q = 1
    x = 0
    offsets = [i for i in range(-radius,radius+1) if i]
    assert len(primes)==len(offsets)
    for p,h in zip(primes,offsets):
        assert p>radius and gcd(q,p)==1
        x += q*((-h-x)*pow(q,-1,p)%p)
        q *= p
    assert gcd(x,q)==1 and all(gcd(x+h,q)>1 for h in offsets)
    return q,x


def check_crt():
    q,x = crt_target((5,7),1)
    assert (q,x)==(35,6)
    base = [i for i in range(1,q) if gcd(i,q)==1]
    offsets = [0,q, -q*10**57]
    for labels in (base,base[:18]):
        speeds = [v+offsets[i%3]*(i+1) for i,v in enumerate(labels)]
        for red in speeds:
            a = x*pow(red,-1,q)%q
            nearest = min(min((a*(v-red))%q,(-a*(v-red))%q) for v in speeds if v!=red)
            assert nearest>=2 and nearest*len(speeds)>=q
            if labels==base:
                assert nearest==2
    q,x = crt_target((3,5,7,11),2)
    base = [i for i in range(1,q) if gcd(i,q)==1]
    assert len(base)==480 and 3*len(base)>=q
    for red in base:
        a = x*pow(red,-1,q)%q
        nearest = min(min((a*(v-red))%q,(-a*(v-red))%q) for v in base if v!=red)
        assert nearest>=3 and nearest*len(base)>=q
    print('CRT unit families: every red checked at q=35 and q=1155.')


def check_named_pairs():
    count = 0
    for p in (5,13):
        q = 7*p
        allowed = set(range(1,p-1)) if p!=5 else set(range(1,p))
        labels = [v for v in range(q) if v%7 and v%p in allowed]
        n = len(labels)
        assert 2*n>=q and all(gcd(v,q)==1 for v in labels)
        target = next(x for x in range(q) if x%7==1 and x%p==p-1)
        speed = {v: v+(1 if v%7 in (3,5,6) else -1)*q*(10**51+v*v)
                 for v in labels}
        for r in labels:
            left,right = (next(v for v in labels if v%p==r%p and v%7==m*r%7)
                          for m in (3,6))
            ds = [abs(speed[v]-speed[r]) for v in labels if v!=r]
            pair = abs(speed[left]-speed[r])+abs(speed[right]-speed[r])
            assert pair%q==0
            a = target*pow(r,-1,q)%q
            num = a*(pair//q)
            nearest = min(min(num*d%pair,-num*d%pair) for d in ds)
            assert n*nearest>=pair and q*nearest>=2*pair
            count += 1
    print('Named generating pairs checked against all opponents:',count)


if __name__=='__main__':
    assert __debug__
    check_layers()
    check_erasure()
    check_crt()
    check_named_pairs()
