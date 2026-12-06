"""Predict peak inheritance from the two guards' phases at core returns."""
import csv
import sys
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from score import circular_distance, exact_peak, feasible_intervals


def core_peaks(core):
    h = exact_peak(core)
    periods = feasible_intervals(core,h)
    assert all(a==b and 0<a<1 for a,b in periods)
    return h,[a for a,b in periods]


def drift_arcs(phase,h):
    p = phase % 1
    for lap in (0,1):
        a,b = max(0,lap+h-p),min(1,lap+1-h-p)
        if a<=b:
            yield a,b


def earliest(h,times,u,v,q,sign):
    hits = []
    for t in times:
        for a,b in drift_arcs(u*t,h):
            for c,d in drift_arcs(sign*v*t,h):
                first = max(0,ceil(q*max(a,c)-t))
                last = min(q-1,floor(q*min(b,d)-t))
                if first<=last:
                    hits.append(t+first)
    return min(hits,default=None)


def row(name,core,times,h,u,v,q):
    return dict(case=name,core=' '.join(map(str,core)),u=u,v=v,q=q,target=h,
                core_times=' '.join(map(str,times)),
                together=earliest(h,times,u,v,q,1),opposite=earliest(h,times,u,v,q,-1))


def forecast():
    main = (1,114,116,143,178)
    h,times = core_peaks(main)
    rows = [row('known',main,times,h,97,126,20)]
    assert rows[0]['together']==5+Q(143,294) and rows[0]['opposite'] is None
    rng = Random(98308)
    seen = set()
    for draw in range(1,10001):
        picks = rng.sample(range(2,41),6)
        core = (1,*sorted(picks[:4]))
        if core in seen:
            continue
        u,v = picks[4:]
        h,times = core_peaks(core)
        if any(circular_distance(w*t)>=h for t in times for w in (u,v)):
            continue
        seen.add(core)
        rows.extend(row(len(seen),core,times,h,u,v,q) for q in (7,31))
        if len(seen)==32:
            break
    with (HERE/'predictions.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f,rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(len(seen),'cores in',draw,'draws')


if __name__=='__main__':
    forecast()
