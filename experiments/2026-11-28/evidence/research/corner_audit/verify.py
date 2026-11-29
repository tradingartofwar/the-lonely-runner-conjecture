"""Independent exact check of the target rectangles and the finite projection cases."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

shape = [(i, j) for i in range(6) for j in range(3) if (i, j) != (5, 2)] + [(6, 2)]
groups = [
    ((2, 9, 30), [(2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(4,2)]),
    ((1, 9, 11), [(0,2),(1,2),(4,0),(5,0)]),
    ((1, 7, 15), [(0,1),(1,1),(4,1),(5,1)]),
    ((1, 2, 12), [(0,0),(1,0),(6,2)]),
]
centers = {r: c for c, roles in groups for r in roles}
assert set(centers) == set(shape)
safest_radius = 1
for (a,b), (u,v,h) in centers.items():
    for i,j in shape:
        if (i,j)==(a,b): continue
        di,dj=i-a,j-b
        z=(di*u+dj*v)%h
        initial=Fraction(min(z,h-z),h)
        radius=(initial-Fraction(1,18))/(abs(di)+abs(dj))
        assert radius>=Fraction(1,90), ((a,b),(i,j),radius)
        safest_radius=min(safest_radius,radius)
print("Uniform radius:",safest_radius)

def endpoint(speeds):
    # A nonempty closed safe set has a left endpoint, where an unsigned
    # opponent phase enters its safe interval at (k+1/18)/speed.
    for speed in sorted(speeds,reverse=True):
        den=18*speed
        for k in range(speed):
            num=18*k+1
            if all(min((w*num)%den,(-w*num)%den)>=speed for w in speeds):
                return Fraction(num,den)
    raise AssertionError(speeds)

pairs,collisions,roles=0,0,0
out=[]
for p in range(1,44):
    for q in range(1,45-p):
        if gcd(p,q)!=1: continue
        vals=[i*p+j*q for i,j in shape]
        if len(set(vals))<18:
            collisions+=1
            continue
        pairs+=1
        ts=[]
        for r in vals:
            w={abs(x-r) for x in vals if x!=r}
            t=endpoint(w)
            assert all(min((x-r)*t%1, (r-x)*t%1)>=Fraction(1,18) for x in vals if x!=r)
            roles+=1
            ts.append(str(t))
        out.append({'p':p,'q':q,'times':ts})
print(f"Ordered distinct coprime projections: {pairs}, excluded collisions: {collisions}, verified roles: {roles}")
Path(__file__).with_name('certificates.json').write_text(json.dumps({'shape':shape,'panels':out},indent=1)+'\n')
