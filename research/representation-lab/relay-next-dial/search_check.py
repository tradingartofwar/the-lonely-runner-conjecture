"""Untimed cross-check using the Lab's previous full-matrix fit and exact grid."""
from fractions import Fraction as F
import numpy as np

from barrier_audit import fit as previous_fit
from search_replay import direct, wave, rank, panel, grid, factor, evaluate


def count(seq, vs, n):
    total = 0
    for i,t in enumerate(seq, 1):
        for v in vs:
            total += 1
            if min((v*t)%1,(-v*t)%1) < F(1,n):
                break
        else:
            return t,i,total
    return None,len(seq),total


for c in panel():
    ticks = grid(c.q)
    rem = set(c.speeds)
    gens,size,_ = factor(rem)
    good = []
    tests = 0
    for t in ticks:
        ok,_,cost = count([t],sorted(rem),c.n)
        tests += cost
        if ok:
            good.append(t)
    values,_ = previous_fit(c,gens,np.array(list(map(float,ticks))))
    keep = set(good)
    weights = {t:w if t in keep else 0 for t,w in zip(ticks,values)}
    peaks = set()
    for i,t in enumerate(ticks):
        if t in keep and all(weights[t]>=weights[x] for x in ticks[max(i-1,0):i+2]):
            peaks.add(t)
    order = sorted(good,key=lambda x:(x not in peaks,-weights[x],x.denominator,x.numerator))
    inc,ranked,info = rank(c)
    assert order == [F(a,b) for a,b in ranked] and tests==info['omitted_tests']
    d,w = direct(c),wave(c)
    assert count(order,sorted(gens),c.n)==(w['wave'],w['w_points'],w['included_tests'])
    den_order = sorted(ticks,key=lambda x:(x.denominator,x.numerator))
    assert count(den_order,c.speeds,c.n)==(d['direct'],d['d_points'],d['d_tests'])
    for t in order[:w['w_points']-1]:
        print(c.case,'rejected',t,evaluate(c,t))
print('All sixteen orderings, stopping points and test counts match.')
