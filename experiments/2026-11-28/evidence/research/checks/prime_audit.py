"""Independent interval-intersection audit of the 19-runner two-lift family."""
from fractions import Fraction as F
from functools import cache
from math import ceil, floor
from itertools import combinations

def slot(v):
    return min(v%37, -v%37)

def intersect(pieces, v):
    out = []
    for left, right in pieces:
        # The closed safe arc of period m spans [(m+1/19)/v,(m+18/19)/v].
        for m in range(ceil(v*left-F(18,19)), floor(v*right-F(1,19))+1):
            lo, hi = max(left,F(19*m+1,19*v)), min(right,F(19*m+18,19*v))
            if lo<=hi:
                out.append((lo,hi))
    return out

original = [*range(1,18),19]
@cache
def base(i,j):
    known = ((F(0),F(1,2)),)
    for v in original:
        if slot(v) not in (i,j):
            known = intersect(known,v)
    return known

def main():
    assert F(4,19*867) < F(15,19)*F(2,342*19)
    for r in original:
        assert any(all(19 * min(((s-r)*a)%37, ((r-s)*a)%37)>=37
                       for s in [0]+original if s!=r) for a in range(1,19))
    nodes = leaves = 0
    for x in range(1,867):
        i = slot(x)
        if i == 0: continue
        for j in range(1,19):
            if i == j: continue
            nodes += 1
            intervals = intersect(base(*sorted((i,j))),x)
            width = max(hi-lo for lo,hi in intervals)
            assert width > 0
            for y in range(x,ceil(F(2,19)/width)):
                if slot(y)!=j: continue
                leaves += 1
                assert intersect(intervals,y), (x,y)
    print(f"{nodes} reduced nodes; {leaves} terminal checks; all passed")
if __name__=="__main__":
    main()
