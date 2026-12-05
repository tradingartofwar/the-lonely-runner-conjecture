"""Independent full-period time checks and a continuous upper bound."""
import csv
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, floor
from predict import HERE, circular_distance, exact_peak, feasible_intervals


def relaxed_peak(core,m):
    # The last function is the best possible pair clearance for freely
    # adjustable drift when a phase difference of m*t is preserved.
    curves = [lambda t,v=v: circular_distance(v*t) for v in core]
    curves.append(lambda t: (1-circular_distance(m*t))/2)
    cuts = sorted({Q(i,2*v) for v in (*core,m) for i in range(v+1)})
    candidates = set(cuts)
    for a,b in zip(cuts,cuts[1:]):
        values = [(f(a),f(b)) for f in curves]
        for (la,lb),(ra,rb) in combinations(values,2):
            ya,yb = la-ra,lb-rb
            if ya*yb<0:
                candidates.add(a+(b-a)*ya/(ya-yb))
    heights = {t:min(f(t) for f in curves) for t in candidates}
    peak = max(heights.values())
    return peak,sorted(t for t,h in heights.items() if h==peak)


def check_relaxed_equality(core,m,h,times):
    # Independent closed-interval certificate. Any point strictly above the
    # claimed ceiling would have a neighborhood still at or above it.
    slack = 1-2*h
    points = set()
    for a,b in feasible_intervals(core,h):
        for j in range(ceil(m*a-slack),floor(m*b+slack)+1):
            l,r = max(a,(j-slack)/m),min(b,(j+slack)/m)
            assert l==r
            points.add(l)
    assert points==set(times)|{1-t for t in times}


def check():
    with (HERE/'predictions.csv').open() as f:
        rows = list(csv.DictReader(f))
    result = []
    counts = Counter()
    for r in rows:
        q,u,v = (int(r[col]) for col in ('q','u','v'))
        core = tuple(map(int,r['core'].split()))
        h = Q(r['target'])
        hit = []
        for sign,name in ((1,'together'),(-1,'opposite')):
            speeds = (*[q*w for w in core],q*u+1,q*v+sign)
            windows = feasible_intervals(speeds,h)
            assert all(a==b for a,b in windows)
            first = q*windows[0][0] if windows else None
            assert (str(first) if first is not None else '')==r[name]
            hit.append(bool(windows))
            result.append(dict(case=r['case'],q=q,edit=name,target=h,
                               reaches=int(bool(windows)),first_time=first,
                               instants=len(windows)))
            if r['case']=='known':
                peak = exact_peak(speeds)
                times = [q*a for a,b in feasible_intervals(speeds,peak)]
                print(name,'q=',q,'peak',peak,'first time',times[0],'count',len(times))
        if r['case']!='known':
            counts[q,tuple(hit)] += 1
    core = (1,114,116,143,178)
    for m in (29,223):
        h,ts = relaxed_peak(core,m)
        check_relaxed_equality(core,m,h,ts)
        print('relaxed',m,'peak',h,'first-half times',ts)
    for q in (7,31):
        print(q,[counts[q,k] for k in ((True,False),(False,True),(True,True),(False,False))])
    with (HERE/'checked.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f,result[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(result)


if __name__=='__main__':
    check()
