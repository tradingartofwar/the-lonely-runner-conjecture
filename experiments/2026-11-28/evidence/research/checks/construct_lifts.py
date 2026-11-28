"""Construct all 19 exact witnesses when up to two nonzero entries are lifted by multiples of 37."""
from fractions import Fraction as F
from itertools import combinations
from math import floor
from prime_audit import base, intersect, original, slot

def residue_clear(r, others):
    for a in range(1,19):
        if all(19*min(((s-r)*a)%37,((r-s)*a)%37)>=37 for s in others):
            return F(a,37)
    raise AssertionError(r)

def stationary(vs):
    changed = [i for i,s in enumerate(original) if vs[i]!=s]
    assert len(changed)<=2
    changed += [k for k in range(len(vs)) if k not in changed][:2-len(changed)]
    x,y = sorted(abs(vs[i]) for i in changed)
    if x<867:
        arc = base(*sorted((slot(x),slot(y))))
    else:
        L=F(2,342*19)
        a=F(1,18)-L/2
        arc=[(a,a+min(L,F(1,x)))]
    for left,right in intersect(arc,x):
        t=left
        u=y*t
        near=floor(u+F(1,2))
        if abs(u-near)<F(1,19):
            t=F(19*near+1,19*y)
        if t<=right:
            return t
    raise AssertionError((x,y))

def certify(vs):
    assert len(vs)==18 and all((a-b)%37==0 for a,b in zip(vs,original))
    times={0:stationary(vs)}
    for r in vs:
        times[r]=residue_clear(r,[s for s in [0]+vs if s!=r])
    for r,t in times.items():
        assert all(abs((s-r)*t-round((s-r)*t))>=F(1,19)
                   for s in [0]+vs if s!=r)
    return times

if __name__=="__main__":
    import json,sys
    vs=json.loads(sys.argv[1]) if len(sys.argv)>1 else original
    print(json.dumps({str(r):str(t) for r,t in certify(vs).items()}))
