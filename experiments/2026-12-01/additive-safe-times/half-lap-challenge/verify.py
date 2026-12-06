"""Independent cells, independent phase images and exact descriptive checks."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from collections import Counter
import csv
from challenge import HERE, panel_cases
from sumsets import merge
from stress import intersect
from math import lcm
from lonely_runner.checker import exact_maximum


def cells_at_threshold(core):
    # Endpoint partition with direct evaluation; singleton contacts are kept.
    cuts={Q(0),Q(1)}
    for v in core:
        for k in range(v):
            cuts.update(((k+Q(1,5))/v,(k+Q(4,5))/v))
    cuts=sorted(cuts)
    good=lambda t: all(Q(1,5)<=v*t%1<=Q(4,5) for v in core)
    chunks=[(a,b) for a,b in zip(cuts,cuts[1:]) if good((a+b)/2)]
    chunks.extend((t,t) for t in cuts if good(t))
    return merge(chunks)


def phases(core_safe,w):
    chunks=[]
    for l,r in core_safe:
        l,r=w*l,w*r
        for j in range(l//1,r//1+1):
            chunks.append((max(l-j,0),min(r-j,1)))
    return merge(chunks)


def norm(x):
    return min(x%1,(-x)%1)


def max_separation(phase_intervals):
    best=Q(0)
    for (l,r),(s,t) in combinations_with_replacement(phase_intervals,2):
        lo,hi=s-r,t-l
        if any(lo<=half<=hi for half in (Q(-1,2),Q(1,2))):
            return Q(1,2)
        best=max(best,norm(lo),norm(hi))
    return best


def fast_core_mass(core):
    period=5*lcm(*core)
    safe=[(0,period)]
    for v in core:
        u=period//(5*v)
        safe=intersect(safe,[((5*j+1)*u,(5*j+4)*u) for j in range(v)])
    return sum(b-a for a,b in safe),period


def main():
    qualifying=Counter()
    for panel,core in panel_cases():
        length,p=fast_core_mass(core)
        qualifying[panel]+=5*length>=p
    print("core mass at least 1/5:",dict(qualifying))
    with (HERE/"below-half.csv").open() as stream:
        details={(tuple(map(int,r["core"].split())),int(r["added"])):Q(r["diameter"])
                 for r in csv.DictReader(stream)}
    low_mass=0
    for (core,w),expected in details.items():
        safe=cells_at_threshold(core)
        B=phases(safe,w)
        assert max_separation(B)==expected
        low_mass+=sum(b-a for a,b in B)<Q(1,5)
    print("distinct below-half cases checked",len(details),"of which image mass < 1/5",low_mass)
    with (HERE/"resonance-survivors.csv").open() as stream:
        survivors=list(csv.DictReader(stream))
    for r in survivors:
        speeds=tuple(int(r[k]) for k in ("a","b","c"))
        safe=cells_at_threshold(speeds)
        w=int(r["w"])
        B=phases(safe,w)
        assert sum(b-a for a,b in B)==Q(r["phase_mass"])
        assert max_separation(B)==Q(r["diameter"])
        assert all(b<Q(2,5) or a>Q(3,5) for a,b in phases(safe,2*w))
    print("independent distinct-time survivor checks",len(survivors))
    core,w=(1,4,5),3
    old=cells_at_threshold(core)
    assert old==[(Q(3,10),Q(9,25)),(Q(11,25),Q(9,20)),
                 (Q(11,20),Q(14,25)),(Q(16,25),Q(7,10))]
    assert phases(old,w)==[(0,Q(1,10)),(Q(8,25),Q(7,20)),
                           (Q(13,20),Q(17,25)),(Q(9,10),1)]
    s,t=Q(7,10),Q(9,20)
    assert all(any(a<=x<=b for a,b in old) for x in (s,t))
    assert norm(w*(s+t))==Q(9,20)
    result=exact_maximum((1,3,4,5))
    assert result.value==Q(2,9) and Q(4,9) in result.times
    B=[(0,Q(2,25)),(Q(61,200),Q(31,100)),(Q(69,100),Q(139,200)),(Q(23,25),1)]
    assert max_separation(B)==Q(39,100)
    print("real and artificial controls verified")


if __name__=="__main__":
    main()
