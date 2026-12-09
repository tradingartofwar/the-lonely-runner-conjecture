"""A targeted all-additions search using the necessary phase-measure condition."""
from fractions import Fraction as Q
from math import gcd,lcm
from challenge import HERE, distance, save
from stress import intersect
from sumsets import merge, width


def core_times(core):
    p=5*lcm(*core)
    intervals=[(0,p)]
    for v in core:
        u=p//(5*v)
        intervals=intersect(intervals,[((5*j+1)*u,(5*j+4)*u) for j in range(v)])
    return p,intervals


def phase_image(p,intervals,w):
    pieces=[]
    for a,b in intervals:
        start=w*a%p
        end=start+w*(b-a)
        if end>=p:
            pieces.extend(((start,p),(0,end-p)))
        else:
            pieces.append((start,end))
    return merge(pieces)


def diameter(p,B):
    best=0
    for j,(l,r) in enumerate(B):
        for s,t in B[j:]:
            a,b=s-r,t-l
            if 2*a<=p<=2*b or 2*a<=-p<=2*b:
                return Q(1,2)
            best=max(best,distance(a,p),distance(b,p))
    return Q(best,p)


def main():
    stats=dict(cores=0,large_core_mass=0,bounded_speeds=0,large_phase_mass=0,
               repeat_suffices=0,separate_times=0,failures=0)
    rows=[]
    for a in range(1,120):
        for b in range(a+1,121):
            for c in (a+b-1,a+b,a+b+1):
                if c<=max(b,101) or gcd(a,b,c)>1:
                    continue
                core=(a,b,c)
                stats["cores"]+=1
                p,A=core_times(core)
                if 5*sum(r-l for l,r in A)>=p:
                    stats["large_core_mass"]+=1
                    continue
                L=width(A,p)
                for w in range(1,(p+5*L-1)//(5*L)):
                    if w in core:
                        continue
                    stats["bounded_speeds"]+=1
                    B=phase_image(p,A,w)
                    mass=sum(r-l for l,r in B)
                    if 5*mass>=p:
                        stats["large_phase_mass"]+=1
                        continue
                    ranges=((2*p,3*p),(7*p,8*p))
                    if any(10*l<=hi and 10*r>=lo for l,r in B for lo,hi in ranges):
                        stats["repeat_suffices"]+=1
                        continue
                    D=diameter(p,B)
                    stats["separate_times"]+=1
                    stats["failures"]+=D<Q(2,5)
                    rows.append(dict(a=a,b=b,c=c,w=w,phase_mass=Q(mass,p),diameter=D))
    save("resonance-scores.csv",[stats],stats.keys())
    save("resonance-survivors.csv",rows,("a","b","c","w","phase_mass","diameter"))
    print(stats,flush=True)
    if rows:
        print("least residual score",min(rows,key=lambda r:r["diameter"]))


if __name__=="__main__":
    main()
