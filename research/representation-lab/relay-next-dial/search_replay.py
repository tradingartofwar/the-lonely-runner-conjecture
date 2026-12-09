"""Standalone relay-search-v1 methods, audits and repeated end-to-end timings."""
import argparse
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from statistics import median
import sys
from time import perf_counter_ns

import numpy as np
from fresh_replay import factor
from replay import HERE, clocks, read_tsv
from retry import evaluate, grid

PANEL = HERE/'search-panel.tsv'


def fractions(cap):
    for b in range(2, cap+1):
        for a in range(1,b//2+1):
            if gcd(a,b)==1:
                yield a,b


def test(a,b,n,speeds):
    for i,v in enumerate(speeds,1):
        r = v*a % b
        if n*min(r,b-r) < b:
            return False,i
    return True,len(speeds)


def search(n, speeds, candidates):
    tests = points = 0
    for a,b in candidates:
        ok,k = test(a,b,n,speeds)
        tests += k
        points += 1
        if ok:
            return F(a,b),points,tests
    return None,points,tests


def direct(c):
    t,points,tests = search(c.n,sorted(c.speeds),fractions(3*c.q))
    return dict(direct=t,d_points=points,d_tests=tests)


def fit(vs,n):
    rem = set(vs)
    gens,m,options = factor(rem)
    modes = {0}
    for v in gens:
        modes |= {x+v for x in modes}
    f = np.array(sorted(modes))
    # Build once per frequency difference, then index the full symmetric matrix.
    delta = np.arange(int(f[-1])+1)
    lookup = np.zeros(len(delta))
    for v in vs:
        lookup[::v] += (2/n)*np.sinc(2*delta[::v]/(n*v))
    matrix = lookup[np.abs(f[:,None]-f[None,:])]
    u = np.linalg.eigh(matrix)[1][:,0]
    coeff = np.rint(u*(1024.0/np.max(np.abs(u))))
    return sorted(gens),sorted(rem),options,f,coeff


def rank(c):
    included,omitted,options,f,coeff = fit(sorted(c.speeds),c.n)
    # Distinct grid points are at least 1/(3q)^2 apart, so float keys preserve order.
    ticks = sorted(fractions(3*c.q),key=lambda ab:ab[0]/ab[1])
    eligible = []
    checks = 0
    for i,(a,b) in enumerate(ticks):
        ok,k = test(a,b,c.n,omitted)
        checks += k
        if ok:
            eligible.append(i)
    times = [ticks[i][0]/ticks[i][1] for i in eligible]
    weights = np.zeros(len(ticks)+2)
    weights[eligible] = abs(np.exp(2j*np.pi*np.outer(times,f)) @ coeff)**2/(coeff @ coeff)
    # Zero padding supplies the missing neighbor at either endpoint.
    def key(i):
        peak = weights[i-1] <= weights[i] >= weights[i+1]
        a,b = ticks[i]
        return not peak,-weights[i],b,a
    ordered = sorted(eligible,key=key)
    info = dict(omitted_tests=checks,grid=len(ticks),survivors=len(eligible),
                options=options,dimension=len(f),entries=len(f)**2,solves=1,
                mode_evals=len(f)*len(eligible))
    return included,[ticks[i] for i in ordered],info


def wave(c):
    included,ordered,info = rank(c)
    t,points,tests = search(c.n,included,ordered)
    return dict(wave=t,w_points=points,included_tests=tests,
                w_total_tests=tests+info['omitted_tests'],**info)


def draw(q,n,i,k,excluded):
    def key(v):
        return sha256(f'relay-search-v1/{q}/{i}/{k}/{v}'.encode()).digest(),v
    ranked = sorted((v for v in range(1,12*q+1) if v%q),key=key)
    reps = {}
    for v in ranked:
        reps.setdefault(min(v%q,-v%q),v)
    chosen = list(reps.values())
    chosen += [v for v in ranked if v not in chosen][:n-1-len(chosen)]
    vs = tuple(sorted(chosen))
    if gcd(*vs)!=1 or vs in excluded or vs==tuple(range(1,n)):
        return
    cover = [next((v for v in vs if v%d==0),None) for d in range(2,n+1)]
    if all(cover):
        return vs,','.join(map(str,cover))


def panel():
    assert sha256(PANEL.read_bytes()).hexdigest()=='38c3099f652998655e69848fb08ae8860e2ecce7aee98a4907888bb980261470'
    prior = ('controls','panel','fresh-panel','additive-panel','barrier-panel','screen-panel','window-panel')
    excluded = {tuple(sorted(c.speeds)) for f in prior for c in clocks(HERE/(f+'.tsv'))}
    excluded.update([(4,20,21,24,28,30,35),(4,14,19,24,46,75,79,89),(1,2,10)])
    order = [(q,n,i) for q,n in [(13,9),(17,12)] for i in range(1,9)]
    for c,r,(q,n,i) in zip(clocks(PANEL),read_tsv(PANEL),order,strict=True):
        assert c.case==f'{q}-X{i}' and (c.q,c.n,int(r['cap']))==(q,n,3*q)
        for k in range(int(r['draw'])+1):
            item = draw(q,n,i,k,excluded)
            if item:
                break
        assert k==int(r['draw']) and item==(c.speeds,r['cover_2_through_N']),c.case
        excluded.add(c.speeds)
        yield c


def audit(panel_rows):
    # Out-of-timer controls from the earlier frozen screen comparison.
    for c,r in zip(clocks(HERE/'screen-panel.tsv'),read_tsv(HERE/'screen-forecasts.tsv'),strict=True):
        _,ordered,info = rank(c)
        assert [str(F(*x)) for x in ordered[:2]]==[r['exact_first'],r['exact_second']]
        assert info['omitted_tests']==int(r['screen_omitted_tests'])
    rows = []
    for c in panel_rows:
        d,w = direct(c),wave(c)
        # Independent exact full-grid audit. Keep all hits for the exhaustion check.
        hits = {t:gap for t in grid(c.q) for gap,blockers in [evaluate(c,t)] if not blockers}
        assert bool(hits)==bool(d['direct'])==bool(w['wave'])
        assert d['direct']==min(hits,key=lambda x:(x.denominator,x.numerator),default=None)
        included,ordered,info = rank(c)
        assert len(ordered)==len(set(ordered))==info['survivors']
        rem = sorted(set(c.speeds)-set(included))
        eligible = {t for t in grid(c.q) if all(min(v*t%1,-v*t%1)>=F(1,c.n) for v in rem)}
        assert set(map(lambda x:F(*x),ordered))==eligible and hits.keys()<=eligible
        assert next((F(*x) for x in ordered if F(*x) in hits),None)==w['wave']
        rows.append(dict(case=c.case,q=c.q,**d,d_gap=hits.get(d['direct']),**w,
                         w_gap=hits.get(w['wave']),audit_grid_hits=len(hits)))
    return rows


def benchmark(cases,trials):
    groups = [(c.case,[c]) for c in cases]+[(f'q{q}',[c for c in cases if c.q==q]) for q in (13,17)]+[('all',cases)]
    for _ in range(5):
        for fn in (direct,wave):
            for c in cases:
                fn(c)
    records = []
    for i in range(trials):
        for name,group in groups:
            result = dict(trial=i+1,group=name)
            for fn in ((direct,wave) if i%2==0 else (wave,direct)):
                start = perf_counter_ns()
                for c in group:
                    fn(c)
                result[fn.__name__+'_ns'] = perf_counter_ns()-start
            records.append(result)
    for name,_ in groups:
        a,b = [median(r[k+'_ns'] for r in records if r['group']==name)/1e6 for k in ('direct','wave')]
        print(name,round(a,6),round(b,6),round(b/a,2),file=sys.stderr)
    return records


def emit(stream,rows):
    writer = csv.DictWriter(stream,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--timings', help='optional output path for raw timing trials')
    parser.add_argument('--trials',type=int,default=51)
    args = parser.parse_args()
    cases = list(panel())
    results = audit(cases)
    emit(sys.stdout,results)
    if args.timings:
        runs = benchmark(cases,args.trials)
        with open(args.timings,'w',newline='') as stream:
            emit(stream,runs)
