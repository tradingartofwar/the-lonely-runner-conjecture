"""Two arbitrary added integer speeds for the fixed seven-runner core. Post-trial."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil
from rule import exit_labels, pair_gap
from score import feasible_intervals, forbidden_window

CORE = (2,5,8,14)
D = F(1,7)
WINDOWS = ((F(4,49),F(3,28)), (F(15,98),F(6,35)), (F(8,35),F(13,56)))
SECOND = {9:{11}, 10:{11,12,13,23,24,36,48}, 11:{18,19,28,29,38,47,57}}


def predict(u,v):
    if not 0<u<v or u in CORE or v in CORE:
        raise ValueError('Expected two distinct new speeds in ascending order')
    if u==1:
        index = 2 if v==6 else 1
    else:
        index = int(v in SECOND.get(u,()))
    a,b = WINDOWS[index]
    result = pair_gap(a,b,(u,v),D,3)
    assert result.status=='found'
    return index, result, min(exit_labels((*CORE,u,v),result.time,D))


def finite_reduction():
    assert feasible_intervals(CORE,D)[:3]==WINDOWS
    checked = 0
    for u in range(1,23):
        if u in CORE:
            continue
        index = int(u==1)
        a,b = WINDOWS[index]
        pieces = [(max(l,a),min(r,b)) for l,r in feasible_intervals((u,),D) if l<=b and r>=a]
        width = max(r-l for l,r in pieces)
        cap = ceil(2*D/width)
        exceptions = set()
        for v in range(u+1,cap):
            if v in CORE:
                continue
            physical = feasible_intervals((*CORE,u,v),D)[0]
            if physical[0]>b:
                exceptions.add(v)
            k,result,_ = predict(u,v)
            assert result.time==physical[0] and WINDOWS[k][0]<=result.time<=WINDOWS[k][1]
            checked += 1
        assert exceptions==({6} if u==1 else SECOND.get(u,set()))
        print('u',u,'usable width',width,'automatic for v >=',cap,'exceptions',sorted(exceptions))
    return checked


def main():
    print('Finite pairs in reduction:',finite_reduction())
    checked = 0
    for u,v in combinations([v for v in range(1,81) if v not in CORE],2):
        t = predict(u,v)[1].time
        exact = feasible_intervals((*CORE,u,v),D)[0]
        assert t==exact[0] and exact==forbidden_window((*CORE,u,v),7)
        checked += 1
    print('Supplemental whole-lineup checks:',checked)
    result = predict(22,72)[1]
    assert result.jumps==((72,6),(22,2),(72,7)) and result.time==F(25,252)
    print('Sharp three-exit example:',result)


if __name__=='__main__':
    main()
