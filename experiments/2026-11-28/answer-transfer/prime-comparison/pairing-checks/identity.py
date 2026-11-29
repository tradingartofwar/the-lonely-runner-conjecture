from math import isqrt
from test_pairing import sieve
factor, M=sieve(1_021_070)
for x in (36_667,511_006,1_021_070):
    primes=[p for p in range(3,isqrt(x)+1,2) if factor[p]==(p,)]
    # All smooth d <= x/3, bucketed by their largest prime.
    # Repeated factors are allowed; these are the inverse Euler factors.
    largest=[1]*(x//3+1)
    for p in range(3,len(largest),2):
        if largest[p]==1:
            for d in range(p,len(largest),2*p): largest[d]=p
    group={}
    for p in primes:
        group[p]=-sum(int(M[x//(p*d)]) for d in range(1,x//p+1,2) if largest[d]<=p)
    prime_count=sum(factor[y]==(y,) for y in range((x//2+1)|1,x+1,2))
    predicted=sum(group.values())-prime_count
    assert predicted==M[x]
    direct={p:0 for p in primes}
    for n in range((x//2+1)|1,x+1,2):
        f=factor[n]
        if f and len(f)>1: direct[f[0]]+=(-1)**len(f)
    assert direct==group
    print(x,prime_count,sum(group.values()),group[3],group[5],predicted,flush=True)
