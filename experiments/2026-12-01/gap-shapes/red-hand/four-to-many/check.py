"""Predict witnesses from four hands, then measure the larger dial independently."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4]))
from lonely_runner.checker import feasible_intervals


def clearance_on_dial(speeds, time):
    p, q = time.numerator, time.denominator
    phases = sorted((v*p % q, index) for index, v in enumerate(speeds))
    answer = [0]*len(speeds)
    for i, (x, label) in enumerate(phases):
        left = (x-phases[i-1][0]) % q
        right = (phases[(i+1) % len(phases)][0]-x) % q
        answer[label] = min(left,right)
    return answer,q


def parent_witnesses(base, m):
    diameter = base[-1]-base[0]
    stride = 4*(1+m*diameter**2)
    times = []
    for r in base:
        diffs = {abs(v-r) for v in base if v!=r}
        intervals = feasible_intervals(diffs,F(1,4))
        lo,hi = max(intervals,key=lambda ab:ab[1]-ab[0])
        if hi==lo:
            assert diffs=={1,2,3}
            t = F(1,4)
        else:
            k = ceil((stride*lo-1)/m)
            t = F(1+m*k,stride)
            assert lo<=t<=hi
        assert (stride*t).denominator==1 and gcd(int(stride*t),m)==1
        times.append(t)
    return stride,times


def check_fold(base, m, stride, times):
    speeds = [v+j*stride for j in range(m) for v in base]
    assert len(speeds)==len(set(speeds))
    for T in set(times):
        parents,q0 = clearance_on_dial(base,T)
        children,q1 = clearance_on_dial(speeds,T/m)
        for i, parent_gap in enumerate(parents):
            if times[i]==T:
                assert 4*parent_gap>=q0
            # Check the exact scaling even for nonqualifying parent classes.
            assert all(m*q0*children[k]==parent_gap*q1 for k in range(i,len(children),4))
    return speeds


def census():
    bases = clocks = marks = 0
    for a,b,c in combinations(range(1,17),3):
        if gcd(a,b,c)>1:
            continue
        bases+=1
        for m in (2,3,250):
            base=(0,a,b,c)
            stride,times = parent_witnesses(base,m)
            check_fold(base,m,stride,times)
            clocks+=1
            marks+=4*m
    print("Primitive parents:",bases,"expanded clocks:",clocks,"marked hands:",marks)


def direct_witness_counts(speeds, time):
    # Each actual runner is compared against every actual opponent.
    p,q=time.numerator,time.denominator
    phases=[v*p%q for v in speeds]
    nearest = [min(min((x-y)%q,(y-x)%q) for j,y in enumerate(phases) if j!=i)
               for i,x in enumerate(phases)]
    return {i:F(z,q) for i,z in enumerate(nearest) if z*len(speeds)>=q}


def showcase():
    base=(1,2,3,6)
    times=(F(1,4),F(7,12),F(1,4),F(1,12))
    expanded=check_fold(base,250,12,times)
    for T in sorted(set(times)):
        found=direct_witness_counts(expanded,T/250)
        assert set(found)=={k for k in range(1000) if times[k%4]==T}
        print("Uneven base:",T/250,len(found),"hands; minimum",min(found.values()))
    assert 2 in expanded and 1002 in expanded and 1 in expanded

    base=(1,2,5,9)
    times=(F(1,3),F(13,27),F(1,9),F(1,3))
    expanded=check_fold(base,250,27,times)
    scaled=[8*v for v in expanded]
    for i,T in enumerate(times):
        pg,pq=clearance_on_dial(base,T)
        assert F(pg[i],pq) - T/4 >= F(1,4)
    plus_one=scaled.copy()
    plus_one[0]+=1
    assert sum(v%2 for v in plus_one)==1
    all_marks=set()
    for T in sorted(set(times)):
        found=direct_witness_counts(plus_one,T/(8*250))
        assert set(found)=={k for k in range(1000) if times[k%4]==T}
        all_marks.update(found)
        print("One odd speed:",T/2000,len(found),"hands; minimum",min(found.values()))
    assert len(all_marks)==1000
    for x,y,t in ((8,16,F(1,6000)),(16,4176,F(13,54000))):
        perturbed=scaled.copy()
        i,j=scaled.index(x),scaled.index(y)
        perturbed[i]+=1
        perturbed[j]-=1
        found=direct_witness_counts(perturbed,t)
        assert found[i]==F(1,1000)
        print("Perturbation at the boundary:",x,y,t,found[i])


if __name__=="__main__":
    census()
    showcase()
