"""Primitive-numerator singleton and pair blocker counts without enumerating numerators."""
from functools import lru_cache
from math import gcd


def floor_sum(n,m,a,b):
    """Sum floor((a*i+b)/m) for i=0,...,n-1; a,b may be negative."""
    qa,a=divmod(a,m)
    qb,b=divmod(b,m)
    total=qa*n*(n-1)//2+qb*n
    while True:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        total+=qa*n*(n-1)//2+qb*n
        top=a*n+b
        if top<m:
            return total
        n,b=divmod(top,m)
        a,m=m,a


@lru_cache(maxsize=400000)
def all_numerators(n,m,d,e):
    """Count 0<=a<m for which d and e are both strictly within one ruler."""
    T=(m-1)//n
    g=gcd(d,m)
    H=T//g
    if d==e:
        return g*(2*H+1)
    s=m//g
    u=pow(d//g,-1,s)
    h=gcd(e,g)
    f=e*u
    index=2*H+1
    return h*(floor_sum(index,s*h,-f,T+f*H)-floor_sum(index,s*h,-f,-T-1+f*H))


@lru_cache(maxsize=30000)
def prime_factors(n):
    """Trial division for modest declared examples; for large inputs supply factors externally."""
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p=3 if p==2 else p+2
    if n>1:
        out.append(n)
    return tuple(out)


@lru_cache(maxsize=30000)
def mobius_terms(primes):
    terms=[(1,1)]
    for p in primes:
        terms+= [(v*p,-sgn) for v,sgn in terms]
    return terms


def primitive_overlap(n,r,d,e,primes):
    value=0
    for v,sgn in mobius_terms(tuple(primes)):
        m=r//v
        dij=sorted([min(d%m,(-d)%m),min(e%m,(-e)%m)])
        value+=sgn*all_numerators(n,m,*dij)
    return value


def tree_grid(n,r,speeds,primes):
    ds=sorted({min(d%r,-d%r) for d in speeds})
    phi=r
    for p in primes:
        phi=phi//p*(p-1)
    if 0 in ds:
        return 0,0
    N=phi-sum(primitive_overlap(n,r,d,d,primes) for d in ds)
    gains=[-1]+[primitive_overlap(n,r,ds[0],e,primes) for e in ds[1:]]
    saving=0
    for _ in range(len(ds)-1):
        i=max(range(len(ds)),key=gains.__getitem__)
        saving+=gains[i]
        gains[i]=-1
        for j,val in enumerate(gains):
            if val>=0:
                gains[j]=max(val,primitive_overlap(n,r,ds[i],ds[j],primes))
    return N,N+saving


def crosscheck():
    from check_pair_sum_panel import forbidden
    for n in (4,5,7,11):
        for r in range(2,50):
            fac=prime_factors(r)
            for d in range(r//2+1):
                for e in range(d,r//2+1):
                    assert primitive_overlap(n,r,d,e,fac)==(forbidden(n,r,d)&forbidden(n,r,e)).bit_count()



def hostile_clock():
    from itertools import combinations
    from check_pair_sum_panel import divisors, forbidden

    base = 44_924_880
    speeds = (base,) + tuple(base*t+1 for t in (1, 6, 8, 27, 35, 36, 47))
    pair_sums = {d+e for d,e in combinations(speeds,2)}
    reduced = {r for q in pair_sums for r in divisors(q)}
    eligible = {r for r in reduced if all(d%r for d in speeds)}
    bounds = {r:tree_grid(9,r,speeds,prime_factors(r)) for r in eligible}
    assert (len(pair_sums), len(reduced), len(eligible)) == (28,118,113)
    assert max(tree for grouped,tree in bounds.values()) == 0
    assert bounds[31] == (-12,0)
    winners = [
        a for a in range(1,31)
        if all(9*min(a*d%31, -a*d%31)>=31 for d in speeds)
    ]
    assert winners == [13,18]
    classes = sorted({min(d%31, -d%31) for d in speeds})
    blocked = {d:forbidden(9,31,d) for d in classes}
    edges = {
        (d,e):(blocked[d]&blocked[e]).bit_count()
        for d,e in combinations(classes,2) if blocked[d]&blocked[e]
    }
    triangles = {
        triple for triple in combinations(classes,3)
        if all(pair in edges for pair in combinations(triple,2))
    }
    assert triangles == {(4,8,13), (4,9,13)}
    # Deleting the common edge leaves a forest on every clique of size up to 3.
    # No larger cliques exist, since each such clique would contain 4 triangles.
    edge_savings = sum(edges.values())-edges[4,13]
    assert 30-sum(mask.bit_count() for mask in blocked.values())+edge_savings == 2
    print(f"{len(pair_sums)} pair sums, {len(reduced)} reduced denominators, "
          f"{len(eligible)} grids without a zero opponent.")
    print("Maximum tree lower bound 0. At r=31 the winning numerators are", winners)
    print("A graph allowing compatible cycles certifies 2 using only pair counts.")


if __name__ == '__main__':
    crosscheck()
    print('Exact pair counts agree with direct enumeration in the test range.')
    hostile_clock()
