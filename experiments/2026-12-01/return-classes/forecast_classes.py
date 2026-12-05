"""Generate preregistered cases and classify them without edited-race peaks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from random import Random
from geometry import HERE,core_peaks,eventual,loss_lines,model,order,peak_at,phases,write

GROUPS = 'ABCD'


def equality_mask(t,h,u,v,s):
    xs = [a-u*t for j,a,b in phases(t,h,s*v-u)]
    return tuple(r for r in range(t.denominator) if any((r*x-t)%1==0 for x in xs))


def find_pair(t,h,guard_order,filled):
    den = t.denominator
    tol = int((1-2*h)*den)
    close = [u for u in guard_order if min(u*t.numerator%den,-u*t.numerator%den)<h*den]
    best = {}
    for u,v in combinations(close,2):
        a = (v-u)*t.numerator%den
        b = (-v-u)*t.numerator%den
        da,db = min(a,den-a),min(b,den-b)
        if max(da,db)>tol:
            continue
        if min(da,db)==tol:
            if filled['A']==filled['B']==8:
                continue
            g = 'A' if equality_mask(t,h,u,v,1)==equality_mask(t,h,u,v,-1) else 'B'
        else:
            g = 'C' if max(da,db)==tol else 'D'
        if filled[g]<8 and g not in best:
            best[g] = (u,v)
            if g==next(x for x in GROUPS if filled[x]<8):
                break
    if best:
        g = min(best)
        return g,*best[g]


def panel():
    cases = [('prior-seven',(1,15,43,50,55),49,23)]
    rng,shuffle = Random(98310),Random(98311)
    seen = set()
    counts = Counter()
    eligible = 0
    while eligible<800 and any(counts[g]<8 for g in GROUPS):
        core = (1,*sorted(rng.sample(range(2,77),4)))
        if core[-1]<=60 or core in seen:
            continue
        seen.add(core)
        h,times = core_peaks(core)
        if len(times)!=2 or times[0]>=Q(1,2) or times[0].denominator>150:
            continue
        eligible += 1
        guards = [s for s in range(2,171) if s not in core]
        shuffle.shuffle(guards)
        found = find_pair(times[0],h,guards,counts)
        if found:
            g,u,v = found
            counts[g] += 1
            cases.append((g+str(counts[g]),core,u,v))
    return cases,eligible


def coeff(lines):
    return 'exact' if lines is None else ' '.join(map(str,max(lines)))


def classify(name,core,u,v):
    h,times = core_peaks(core)
    p,m = (model(core,u,v,s,h,times) for s in (1,-1))
    period = lcm(p.period,m.period)
    start = max(p.cutoff,m.cutoff)
    classes = []
    for r in range(period):
        a,b = loss_lines(p,r),loss_lines(m,r)
        winner,cutoff = eventual(a,b,start)
        classes.append(dict(case=name,residue=r,period=period,plus_hits=int(a is None),
                    minus_hits=int(b is None),plus_line=coeff(a),minus_line=coeff(b),
                    winner=winner,valid_from=cutoff))
    qs = sorted({7,31}|{97+(r-97)%period for r in range(min(4,period))})
    calls = []
    for q in qs:
        r = q%period
        hp = peak_at(p,loss_lines(p,r),q)
        hm = peak_at(m,loss_lines(m,r),q)
        calls.append(dict(case=name,q=q,p_pred=hp,m_pred=hm,p_cert=int(q>=p.cutoff),
                          m_cert=int(q>=m.cutoff),finite=order(hp,hm),tail=classes[r]['winner'],
                          tail_cert=int(q>=classes[r]['valid_from'])))
    signs = {r['winner'] for r in classes}
    outcome = 'switch' if {'+','-'}<=signs else ''.join(sorted(signs))
    hidden = any(r['winner']=='+' and not r['plus_hits'] and not r['minus_hits'] for r in classes) and any(
                 r['winner']=='-' and not r['plus_hits'] and not r['minus_hits'] for r in classes)
    summary = dict(case=name,core=' '.join(map(str,core)),u=u,v=v,H=h,first_core_time=times[0],
                   period=period,p_cutoff=p.cutoff,m_cutoff=m.cutoff,
                   valid_from=max(r['valid_from'] for r in classes),outcome=outcome,
                   switches_among_misses=int(hidden))
    return summary,classes,calls


def main():
    cases,n = panel()
    summaries,classes,calls = [],[],[]
    for name,core,u,v in cases:
        summary,cl,qs = classify(name,core,u,v)
        summaries.append(summary)
        classes.extend(cl)
        calls.extend(qs)
    write(HERE/'cases.csv',summaries)
    write(HERE/'classes.csv',classes)
    write(HERE/'predictions.csv',calls)
    print(n,'eligible cores visited;',len(cases)-1,'fresh;',len(classes),'classes;',len(calls),'test calls')


if __name__=='__main__':
    main()
