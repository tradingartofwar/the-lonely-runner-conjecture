"""Independent endpoint-cell oracle and real-line sums folded only at the end."""
import csv
from fractions import Fraction as Q
from random import Random
from sumsets import HERE, feasible_intervals


def join(pieces):
    merged=[]
    for lo,hi in sorted(pieces):
        if not merged or lo>merged[-1][1]:
            merged.append([lo,hi])
        elif hi>merged[-1][1]:
            merged[-1][1]=hi
    return merged


def safe(core,n):
    h=Q(1,n)
    cuts=sorted({Q(0),Q(1)} | {(j+b)/v for v in core for j in range(v) for b in (h,1-h)})
    def clear(t):
        return all(h<=v*t%1<=1-h for v in core)
    pieces=[(x,x) for x in cuts if clear(x)]
    pieces.extend((a,b) for a,b in zip(cuts,cuts[1:]) if clear((a+b)/2))
    return join(pieces)


def sums(core,n,m):
    base=safe(core,n)
    current=base
    for _ in range(1,m):
        current=join((a+c,b+d) for a,b in current for c,d in base)
    return join((max(a,k)-k,min(b,k+1)-k) for a,b in current
                for k in range(m) if max(a,k)<=min(b,k+1))


def main():
    with (HERE/"census.csv").open() as stream:
        rows=list(csv.DictReader(stream))
    checks=Random(29141).sample([r for r in rows if r["panel"]=="box"],48)
    checks.extend(r for r in rows if r["panel"]=="one-edit" or r["missed_speeds"])
    speeds_checked=set()
    for r in checks:
        core=tuple(map(int,r["core"].split()))
        n=int(r["n"])
        m=int(r["m"])
        pieces=sums(core,n,m)
        assert sum(b-a for a,b in pieces)==Q(r["sum_measure"])
        for v in {1,n-1,n,n*(n-1),*map(int,r["missed_speeds"].split())} - set(core):
            case=(core,n,v)
            if case not in speeds_checked:
                assert feasible_intervals((*core,v),Q(1,n))
                speeds_checked.add(case)
        for v in map(int,r["missed_speeds"].split()):
            assert not any(a<=Q(2*j+1,2*v)<=b for a,b in pieces for j in range(v))
    for v in (2,):
        t1,t2=Q(1,2),Q(3,4)
        assert (v*(t1+t2))%1==Q(1,2)
        assert all(Q(1,4)<=w*t2%1<=Q(3,4) for w in (1,5,v))
    print("Independent closed-set comparisons",len(checks),"distinct original-race checks",len(speeds_checked))


if __name__=="__main__":
    main()
