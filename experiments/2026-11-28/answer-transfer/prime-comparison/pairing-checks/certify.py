from collections import defaultdict
from math import gcd
from test_pairing import sieve
limit = 1_021_070
factors, M = sieve(limit)

def clipped_branch(x, primes, p):
    def cofactors(i, y):
        if i == len(primes):
            return int(M[y])
        value = 0
        while y:
            value += cofactors(i+1, y)
            y //= primes[i]
        return value
    return -cofactors(0, x // p)

def certify(x, k, swap=(15,17)):
    a,b=swap
    window = set(n for n in range((x//2+1)|1,x+1,2) if factors[n] is not None)
    avail = window.copy()
    pairs = []
    chosen = []
    for p in range(x//(2*min(a,b))+1, x//max(a,b)+1):
        if len(chosen) >= k: break
        if p>max(a,b) and factors[p] == (p,):
            u,v=a*p,b*p
            avail.remove(u)
            avail.remove(v)
            chosen.append(p)
            pairs.append((u,v))
    assert len(chosen) == k
    groups = defaultdict(list)
    children = defaultdict(list)
    for n in sorted(avail):
        groups[n//factors[n][-1]].append(n)
    unmatched = []
    for core in sorted(groups, key=lambda r:len(factors[r]), reverse=True):
        own, below = groups[core], children[core]
        while own and below:
            pairs.append((own.pop(), below.pop()))
        unmatched.extend(below)
        if core == 1:
            unmatched.extend(own)
        else:
            children[core//factors[core][-1]].extend(own)
    used = set()
    for i,(u,v) in enumerate(pairs):
        assert u != v and u not in used and v not in used and {u,v} <= window
        assert (len(factors[u])-len(factors[v])) % 2 == 1
        used.update((u,v))
        g=gcd(u,v)
        if i<k:
            assert (u//g,v//g)==(a,b)
        else:
            assert sorted((len(factors[u//g]),len(factors[v//g])))==[1,2]
            for n in (u,v):
                assert factors[n//g]==factors[n][len(factors[g]):]
    assert set(unmatched) == window - used
    vals = {}
    for p,ps in ((3,(3,)),(5,(3,5))):
        subset=[n for n in window if factors[n][0] == p]
        plus=sum(len(factors[n])%2==0 for n in subset)
        minus=len(subset)-plus
        assert plus-minus==clipped_branch(x,ps,p)
        vals[p]=(plus,minus)
    print(x,k,swap,len(pairs),len(unmatched),int(M[x]),vals,chosen[:1],flush=True)

for x,k,swap in [(36_667,1,(15,17)),(511_006,55,(15,17)),
                 (1_021_070,1,(15,17)),(1_021_070,1,(35,37))]:
    certify(x,k,swap)
