"""Reproduce relay-screen-v1. Run with Python 3.10+, NumPy and assertions."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, cos, gcd, pi, prod
import sys

import numpy as np
from barrier_audit import fit
from fresh_replay import factor
from retry import HERE, clocks, formatted, grid, read_tsv, score

PANEL = HERE / 'screen-panel.tsv'
CALLS = HERE / 'screen-forecasts.tsv'
METHODS = ('smooth', 'exact')


def residue(v, b):
    return min(v % b, -v % b)


def draw(q, n, group, slot, k, excluded):
    b = 3*n + (group == 'B')
    isolated = group == 'E' and slot in (1, 4)
    def key(v):
        return sha256(f'relay-screen-v1/{q}/{group}/{slot}/{k}/{v}'.encode()).digest(), v
    pool = sorted((v for v in range(1,12*q+1) if v % q), key=key)
    strict = [v for v in pool if residue(v,b) >= 4]
    seed = next((v for v in pool if residue(v,b)==3), None)
    if seed is None:
        return
    chosen = [seed]
    contacts = []
    if isolated:
        other = next((v for v in pool if (v+seed)%b == 0), None)
        if other is None:
            return
        chosen.append(other)
        contacts.append(other)
    if slot % 2:
        mate = next((v for v in strict if v % seed == 0 and v//seed % 2 and v//seed >= 3), None)
        if mate is None:
            return
        chosen.append(mate)
    used = {residue(v,q) for v in chosen}
    for v in strict:
        if residue(v,q) not in used:
            chosen.append(v)
            used.add(residue(v,q))
    if len(used) != q//2 or len(chosen)>n-1:
        return
    chosen += [v for v in strict if v not in chosen][:n-1-len(chosen)]
    vs = tuple(sorted(chosen))
    if len(vs)!=n-1 or gcd(*vs)!=1 or vs in excluded or vs==tuple(range(1,n)):
        return
    small = next((d for d in range(2,n+1) if all(v%d for v in vs)), None)
    if bool(small) != (slot>=3):
        return
    gens,_,_ = factor(set(vs))
    mates = sorted(v for v in gens if v%seed==0 and v//seed>=3 and v//seed%2)
    if seed in gens or bool(mates)!=bool(slot%2):
        return
    return vs,F(1,b),seed,F(3,b),formatted(contacts),int(isolated),str(small or '-'),formatted(mates)


def panel():
    assert sha256(PANEL.read_bytes()).hexdigest()=='2ac2e9729f516209634933b562296b98a934400b52a3f9463948ba970187d4ed'
    assert sha256(CALLS.read_bytes()).hexdigest()=='8a84fb4d60ef7104767a51180e24c873fea2346bd92a3c20b119d5527604fc90'
    excluded = {tuple(sorted(c.speeds)) for f in ('panel','controls','fresh-panel','additive-panel','barrier-panel')
                for c in clocks(HERE/(f+'.tsv'))}
    excluded.update([(4,20,21,24,28,30,35),(4,14,19,24,46,75,79,89)])
    order = [(q,n,g,i) for q,n in [(13,9),(17,12)] for g in 'BE' for i in range(1,5)]
    for c,p,r,(q,n,g,i) in zip(clocks(PANEL),read_tsv(PANEL),read_tsv(CALLS),order,strict=True):
        assert c.case==r['case']==f'{q}-S-{g}{i}' and (c.q,c.n,p['stratum'])==(q,n,g)
        for k in range(int(p['draw'])+1):
            found = draw(q,n,g,i,k,excluded)
            if found:
                break
        assert k==int(p['draw']) and found==(c.speeds,F(p['anchor']),int(p['omitted_anchor_speed']),
            F(p['anchor_gap']),p['other_contacts'],int(p['isolated_at_anchor']),p['small_dial'],
            p['odd_mates_in_g1']), (c.case,k,found)
        excluded.add(c.speeds)
        yield c,p,r


def nominate(ticks, weights, eligible):
    # Keep rejected points as zero-weight neighbors, not candidates.
    w = [v if ok else 0. for v,ok in zip(weights,eligible,strict=True)]
    if max(w)==0:
        return []
    allowed = [i for i,ok in enumerate(eligible) if ok]
    rank = lambda i: (-w[i],ticks[i].denominator,ticks[i].numerator)
    peaks = [i for i in allowed if w[i]>=max(w[max(0,i-1):i+2])]
    order = sorted(peaks,key=rank)+sorted(set(allowed)-set(peaks),key=rank)
    return [ticks[i] for i in order[:2]]


def audit(c,p,r):
    ticks = grid(c.q)
    rem = set(c.speeds)
    gens,m,options = factor(rem)
    omitted = sorted(rem)
    assert (formatted(gens),formatted(omitted),m)==(r['g1'],r['omitted'],int(r['modes']))
    wave,(lo,hi) = fit(c,gens,np.array(list(map(float,ticks))))
    assert ceil(lo*100000)==ceil(hi*100000)==F(r['upper1'])*100000
    assert hi<1 and r['cert1']=='1'
    smooth,keep = [],[]
    checks = 0
    for t,w in zip(ticks,wave,strict=True):
        a,b = t.numerator,t.denominator
        smooth.append(w*prod(1-cos(2*pi*((v*a%b)/b)) for v in omitted))
        for v in omitted:
            checks += 1
            if c.n*residue(v*a,b)<b:
                keep.append(False)
                break
        else:
            keep.append(True)
    work = dict(grid=len(ticks),scored_grid=len(ticks),screen_survivors=sum(keep),
                smooth_mode_evals=m*len(ticks),smooth_cosines=len(omitted)*len(ticks),
                screen_mode_evals=m*sum(keep),screen_omitted_tests=checks)
    assert all(int(r[key])==v for key,v in work.items())
    calls = {}
    for method,weights,mask in [('smooth',smooth,[True]*len(ticks)),('exact',wave,keep)]:
        proposed = nominate(ticks,weights,mask)
        raw = [r[method+'_'+s] for s in ('first','second')]
        assert list(map(str,proposed))+['-']*(2-len(proposed))==raw,(c.case,method,proposed,raw)
        calls[method] = [F(x) if x!='-' else None for x in raw]
    return c,p,calls,omitted,options,m,work


def replay(data):
    for c,p,calls,omitted,options,m,work in data:
        for method,ts in calls.items():
            row = score(c,method,*ts)
            del row['edge'],row['single_hand_tests']
            row.update(group=p['stratum'],small_dial=p['small_dial'],odd=p['odd_mates_in_g1']!='-',
                       ruler=F(1,c.n),anchor_nominated=F(p['anchor']) in ts,
                       equality=F(1,c.n) in (row['gap1'],row['gap2']))
            for j in (1,2):
                bs = row['blockers'+str(j)]
                row['membership'+str(j)] = ','.join(
                    v+(' omitted' if int(v) in omitted else ' included') for v in bs.split(',')
                ) if bs and bs!='-' else ''
            smooth = method=='smooth'
            row.update(certified=1,options=options,dimension=m,entries=m*m,solves=1,
                       grid=work['grid'],weighted=work['grid'] if smooth else work['screen_survivors'],
                       modes=work['smooth_mode_evals' if smooth else 'screen_mode_evals'],
                       cosines=work['smooth_cosines'] if smooth else 0,
                       tests=0 if smooth else work['screen_omitted_tests'])
            yield row


def summary(rows):
    for group,test in [('B',lambda x:x['group']=='B'),('E',lambda x:x['group']=='E'),
                       ('small',lambda x:x['small_dial']!='-'),('covered',lambda x:x['small_dial']=='-'),
                       ('odd',lambda x:x['odd']),('no odd',lambda x:not x['odd']),('all',lambda x:True)]:
        hits = {}
        for method in METHODS:
            rr = [r for r in rows if test(r) and r['rule']==method]
            hits[method] = [{r['case'] for r in rr if r['result'] in outcomes}
                            for outcomes in [('first',),('first','recovered')]]
            print(group,method,Counter(r['result'] for r in rr),
                  {k:sum(x[k] for x in rr) for k in ('guesses','certified','options','entries','solves',
                   'grid','weighted','modes','cosines','tests')},file=sys.stderr)
        for j in range(2):
            a,b = (hits[m][j] for m in METHODS)
            print(group,j+1,'smooth gains',sorted(a-b),'losses',sorted(b-a),file=sys.stderr)


def paired(rows):
    """Descriptive clearance comparison on reached first hits, separate from hit counts."""
    pairs = list(zip(rows[::2], rows[1::2], strict=True))
    for a,b in pairs:
        assert a['case']==b['case'] and (a['rule'],b['rule'])==METHODS
        assert a['result']==b['result']=='first'
    for name,test in [('all',lambda r:True),('B',lambda r:r['group']=='B'),
                      ('E',lambda r:r['group']=='E'),('no small dial',lambda r:r['small_dial']=='-'),
                      ('small dial',lambda r:r['small_dial']!='-'),('odd',lambda r:r['odd']),
                      ('no odd',lambda r:not r['odd'])]:
        group = [(a,b) for a,b in pairs if test(a)]
        counts = Counter('smooth' if a['gap1']>b['gap1'] else 'exact' if a['gap1']<b['gap1'] else 'tie'
                         for a,b in group)
        print(name, 'different times',sum(a['first']!=b['first'] for a,b in group),
              'larger first gap',counts,file=sys.stderr)
    print('anchors nominated',sum(r['anchor_nominated'] for r in rows),
          'equality hits',sum(r['equality'] for r in rows),file=sys.stderr)


if __name__=='__main__':
    data = [audit(*item) for item in panel()]
    rows = list(replay(data))
    out = csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    summary(rows)
    paired(rows)
