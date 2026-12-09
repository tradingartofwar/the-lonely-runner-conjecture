"""Independent relay-peak-v1 audit. Run with Python 3.10+ and assertions on."""
import csv
import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import floor, fsum, gcd, isclose, log, pi, sin, sqrt, tan

from replay import HERE, clocks, clearance, read_tsv
from retry import grid
from window_replay import choice, distances, predict
from lonely_runner.checker import feasible_intervals

PANEL = HERE / 'peak-panel.tsv'
CALLS = HERE / 'peak-forecasts.tsv'
METHODS = ('original', 'recentered')


def select(q, n, g, slot, k, excluded):
    seed = f'relay-peak-v1/{q}/{g}/{slot}/{k}'

    def ranked(items, kind):
        return sorted(items, key=lambda x: (sha256(f'{seed}/{kind}/{x}'.encode()).digest(), x))

    pool = ranked([v for v in range(1, 12*q+1) if v % q], 'speed')
    reps = {}
    for v in pool:
        reps.setdefault(min(v % q, -v % q), v)
    picked = set(reps.values())
    picked.update([v for v in pool if v not in picked][:n-1-len(picked)])
    vs = tuple(sorted(picked))
    if gcd(*vs) != 1 or vs in excluded or vs == tuple(range(1, n)):
        return
    dial = next((d for d in range(2, n+1) if all(v % d for v in vs)), None)
    if bool(dial) != (slot >= 3):
        return
    h = F(1,n)
    strict, edge = [], []
    for t in ranked(grid(q), 'point'):
        ds = distances(vs, t)
        if min(ds) > h:
            strict.append(t)
        elif min(ds) == h and ds.count(h) == 1:
            edge.append(t)
    pairs = combinations(strict, 2) if g == 'I' else product(edge, strict)
    for a,b in pairs:
        if clearance(vs, (a+b)/2) < h:
            return vs, min(a,b), max(a,b), str(dial or '-')


def recenter(vs, t):
    def wave(x):
        phases = [pi*((v*x) % 1) for v in vs]
        return (fsum(log(2*sin(z)**2) for z in phases),
                fsum(2*pi*v/tan(z) for v,z in zip(vs, phases)),
                fsum(2*pi*pi*v*v/sin(z)**2 for v,z in zip(vs, phases)))

    lo = max(F(floor(v*t),v) for v in vs)
    hi = min(F(floor(v*t)+1,v) for v in vs)
    x = float(t)
    g,s,k = wave(x)
    steps = trials = extra = 0
    for _ in range(3):
        for j in range(21):
            trials += 1
            y = x + (s/k)/(2**j)
            if not lo < y < hi:
                continue
            extra += 1
            trial = wave(y)
            if trial[0] > g:
                x = y
                g,s,k = trial
                steps += 1
                break
        else:
            break
    return k,x,steps,trials,extra


def verify():
    assert sha256(PANEL.read_bytes()).hexdigest() == 'eeaa1093f98855939ac9646e379c96f3768a5b60a05500de2c0e631f9df9484f'
    assert sha256(CALLS.read_bytes()).hexdigest() == '2da9a9af74a5f967d8db9a46d9798fdb11c0559aa0fb2ffae72f19dd0ae733d8'
    old = {tuple(sorted(c.speeds)) for f in ('panel','controls','fresh-panel','additive-panel',
           'barrier-panel','screen-panel','window-panel','search-panel') for c in clocks(HERE/(f+'.tsv'))}
    old.update([(4,20,21,24,28,30,35), (4,14,19,24,46,75,79,89), (1,2,10),
                (5,14,22,31,34,41,88,97)])
    order = [(q,n,g,i) for q,n in [(13,9),(17,12)] for g in 'IE' for i in range(1,5)]
    for c,p,r,(q,n,g,i) in zip(clocks(PANEL), read_tsv(PANEL), read_tsv(CALLS), order, strict=True):
        vs = c.speeds
        assert c.case == p['case'] == r['case'] == f'{q}-P-{g}{i}'
        assert (c.n,c.q,p['stratum']) == (n,q,g)
        a,b = F(p['A']),F(p['B'])
        assert (str(a),str(b)) == (p['A'],p['B'])
        for k in range(int(p['draw'])+1):
            found = select(q,n,g,i,k,old)
            if found is not None:
                break
        assert k == int(p['draw']) and found == (vs,a,b,p['small_dial']), (c.case,k,found)
        old.add(vs)
        assert (a+b)/2 == F(p['blocked_midpoint'])
        ds,sigmas,original,_ = predict(vs,(a,b))
        assert original == r['original_choice']
        kappas = []
        for label,t,d,sigma in zip('AB',(a,b),ds,sigmas,strict=True):
            assert d.count(F(1,n)) == int(p['contacts_'+label])
            kap,x,steps,trials,extra = recenter(vs,t)
            kappas.append(kap)
            for key,value in [('original',sigma), ('recentered',1/sqrt(kap)), ('iterate',x)]:
                assert isclose(value,float(r[key+'_'+label]),rel_tol=1e-12), (c.case,label,key,value)
            for key,value in [('steps',steps), ('trials',trials), ('extra_wave_evals',extra)]:
                assert value == int(r[key+'_'+label]), (c.case,label,key,value)
        ka,kb = kappas
        assert r['recentered_choice'] == ('tie' if abs(ka-kb) <= 1e-12*max(ka,kb) else choice(kb,ka))
        yield c,p,r


def measure(c,p,r):
    vs,h = c.speeds,F(1,c.n)
    intervals = feasible_intervals(vs,h)
    row = dict(case=c.case, group=p['stratum'], small_dial=p['small_dial'], ruler=h)
    for label in 'AB':
        # Only the original rational pick enters the measurement.
        t = F(p[label])
        back = {v: ((v*t)%1-h)/v for v in vs}
        ahead = {v: (1-h-(v*t)%1)/v for v in vs}
        left,right = min(back.values()),min(ahead.values())
        assert min(left,right) >= 0
        lo,hi = t-left,t+right
        assert [(x,y) for x,y in intervals if x<=t<=y] == [(lo,hi)]
        assert clearance(vs,lo) == clearance(vs,hi) == h
        opening = ','.join(str(v) for v in vs if back[v] == left)
        closing = ','.join(str(v) for v in vs if ahead[v] == right)
        assert opening == ','.join(str(v) for v in vs if (v*lo)%1 == h)
        assert closing == ','.join(str(v) for v in vs if (v*hi)%1 == 1-h)
        # Diagnostic only. Even a blocked iterate does not change the target.
        x = F(r['iterate_'+label])
        assert min(abs(x-lo),abs(x-hi)) > F(1,10**12)
        row['iterate_inside_'+label] = lo <= x <= hi
        for field,value in zip(('time','start','end','before','after','width','opens','closes'),
                               (t,lo,hi,left,right,hi-lo,opening,closing),strict=True):
            row[field+'_'+label] = value
    assert row['end_A'] < F(p['blocked_midpoint']) < row['start_B']
    winner = row['winner'] = choice(row['width_A'],row['width_B'])
    for m in METHODS:
        call = row[m] = r[m+'_choice']
        row[m+'_result'] = ('equal width' if winner=='tie' else 'predicted tie' if call=='tie'
                            else 'correct' if call==winner else 'wrong')
    a,b = (row[m+'_result'] for m in METHODS)
    row['paired'] = ('equal width' if winner=='tie' else 'both '+a if a==b else
                     'gain' if b=='correct' else 'loss' if a=='correct' else 'unresolved')
    return row


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    data = list(verify())
    rows = [measure(*item) for item in data]
    out = csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    for name,test in [('all',lambda x: True), ('I',lambda x:x['group']=='I'),
                      ('E',lambda x:x['group']=='E'), ('no small dial',lambda x:x['small_dial']=='-'),
                      ('small dial',lambda x:x['small_dial']!='-')]:
        group = [x for x in rows if test(x)]
        print(name, *(Counter(x[m+'_result'] for x in group) for m in METHODS),
              Counter(x['paired'] for x in group),file=sys.stderr)
    print('Printed iterates outside',sum(not row['iterate_inside_'+l] for row in rows for l in 'AB'),
          file=sys.stderr)
    print('Initial terms per arm',sum(2*len(c.speeds) for c,_,_ in data),
          'checker single-runner intervals',sum(sum(c.speeds) for c,_,_ in data),file=sys.stderr)
    for key in ('steps','trials','extra_wave_evals'):
        counts = [(int(r[key+'_'+label]),len(c.speeds)) for c,_,r in data for label in 'AB']
        print(key,sum(v for v,_ in counts),'weighted by runner count',sum(v*n for v,n in counts),file=sys.stderr)


if __name__ == '__main__':
    main()
