"""Compare three pair-sum certificates against an exact fixed-red integer oracle."""
from collections import Counter
from functools import lru_cache, reduce
from itertools import combinations
from math import gcd, isqrt
from random import Random


@lru_cache(None)
def divisors(q):
    ds = set()
    for d in range(1,isqrt(q)+1):
        if q%d==0:
            ds.update((d,q//d))
    return tuple(sorted(ds-{1}))


@lru_cache(None)
def unit_mask(r):
    return sum(1<<a for a in range(1,r) if gcd(a,r)==1)


@lru_cache(maxsize=100000)
def forbidden(n,r,d):
    return unit_mask(r) & sum(
        1<<a for a in range(1,r) if n*min(a*d%r,-a*d%r)<r
    )


def score(speeds,q):
    return len(speeds)-len({min(d%q,-d%q) for d in speeds})


def tree_saving(blocked):
    """Prim's algorithm for the maximum sum of pairwise intersection sizes."""
    if len(blocked)<2:
        return 0
    gains = [(a & blocked[0]).bit_count() for a in blocked]
    gains[0] = -1
    saving = 0
    for _ in range(len(blocked)-1):
        i = max(range(len(gains)),key=gains.__getitem__)
        saving += gains[i]
        gains[i] = -1
        for j,gain in enumerate(gains):
            if gain>=0:
                gains[j] = max(gain,(blocked[i]&blocked[j]).bit_count())
    return saving


def grid(speeds,r):
    """Return (number of successes, grouped lower bound, tree lower bound)."""
    values = {min(d%r,-d%r) for d in speeds}
    if 0 in values:
        return 0,0,0
    n = 1+len(speeds)
    blocked = [forbidden(n,r,d) for d in sorted(values)]
    free = unit_mask(r)
    for m in blocked:
        free &= ~m
    count = free.bit_count()
    simple = unit_mask(r).bit_count()-sum(m.bit_count() for m in blocked)
    tree = simple+tree_saving(blocked) if simple<=0 else simple
    assert simple<=tree<=count
    return count,simple,tree


def analyze(speeds):
    qs = sorted({d+e for d,e in combinations(speeds,2)})
    viable = [q for q in qs if all(d%q for d in speeds)]
    best = max(viable,key=lambda q:score(speeds,q))
    rs = sorted({r for q in viable for r in divisors(q)})
    data = {r:grid(speeds,r) for r in rs}
    actual = any(t[0]>0 for t in data.values())
    assert actual
    chosen = any(data[r][0] for r in divisors(best))
    primitive = any(data[q][0] for q in viable)
    simple = any(t[1]>0 for t in data.values())
    tree = any(t[2]>0 for t in data.values())
    assert (not simple or tree) and (not tree or actual)
    return (chosen,primitive,simple,tree,actual), (best,score(speeds,best))


def compact(n):
    return (s for s in combinations(range(1,n+4),n-1) if reduce(gcd,s)==1)


def stress(n,rng):
    for design in ('dispersed','two_bands'):
        accepted = set()
        while len(accepted)<24:
            if design=='dispersed':
                s = rng.sample(range(1,8*n+1),n-1)
            else:
                m = (n-1)//2
                s = rng.sample(range(1,2*n+1),m)+rng.sample(range(7*n+1,9*n+1),n-1-m)
            s = tuple(sorted(s))
            if s not in accepted and reduce(gcd,s)==1:
                accepted.add(s)
                yield design,s


def run():
    rng = Random(120327)
    summary = {}
    first = {}
    for n in range(5,15):
        compact_cases = (('compact',s) for s in compact(n))
        for stream in (compact_cases,stress(n,rng)):
            for design,s in stream:
                results,selected = analyze(s)
                row = summary.setdefault((n,design),Counter())
                row['total']+=1
                for key,ok in zip(('ranking','primitive','grouped','tree','exact'),results):
                    row[key]+=bool(ok)
                    if not ok:
                        first.setdefault((design,key),(s,selected))
        print(n,[(d,dict(summary[n,d])) for d in ('compact','dispersed','two_bands')],flush=True)
    print('Totals')
    for design in ('compact','dispersed','two_bands'):
        print(design,dict(sum((row for (n,d),row in summary.items() if d==design),Counter())))
    print('First failures',first)


if __name__=='__main__':
    run()
