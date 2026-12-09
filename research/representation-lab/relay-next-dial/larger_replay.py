"""Reproduce relay-larger-dial-v1 selection, then scan. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
import csv
import sys

from replay import HERE, clocks, read_tsv, clearance, feasible_intervals, formatted
from retry import grid, evaluate
from window_replay import component

SCI = HERE.parents[1]/'scientific-dream-team'/'sessions'
sys.path.insert(0,str(SCI))
import check_frequency_interference as energy

PANEL = HERE/'larger-panel.tsv'
SCALE = 10**9
LR7 = (8,45,48,70,84,144,320,400)


def prior():
    old = {tuple(sorted(c.speeds)) for name in ('panel','fresh-panel','additive-panel',
           'barrier-panel','screen-panel','window-panel','search-panel','peak-panel',
           'ceiling-panel','controls') for c in clocks(HERE/(name+'.tsv'))}
    return old | {tuple(range(1,9)),tuple(range(1,12)),(1,2,10),(4,20,21,24,28,30,35),
                  (4,14,19,24,46,75,79,89),(5,14,22,31,34,41,88,97),
                  (37,38,45,63,82,99,102,107),LR7}


def draw(n,q,slot,k):
    prefix = f'relay-larger-dial-v1/{q}/{slot}/{k}/'
    pool = sorted((sha256((prefix+str(v)).encode()).digest(),v)
                  for v in range(1,12*q+1) if v%q)
    seen,chosen,extra = set(),[],[]
    for _,v in pool:
        if v%q in seen:
            extra.append(v)
        else:
            chosen.append(v)
            seen.update((v%q,-v%q))
    assert seen == set(range(1,q))
    return tuple(sorted(chosen+extra[:n-1-len(chosen)]))


def handoffs(vs,n):
    return [(a,b) for a,b in combinations(vs,2) if (a+b)%(n*gcd(a,b))==0]


def pair_lower(norm,G):
    # Bottom-up maximum weight matching, permitting any number of singletons.
    m = len(G)
    weight = {}
    for i,j in combinations(range(m),2):
        s = G[i][i]+G[j][j]
        u,v = s+2*G[i][j],s-2*G[i][j]
        assert min(u,v)>=0 and u%4==v%4==0
        x,y = u//4,v//4
        weight[i,j] = (x+y)*SCALE-2*isqrt(x*y*SCALE**2)
    best = [0]*(1<<m)
    for mask in range(1,1<<m):
        j = mask.bit_length()-1
        rest = mask^(1<<j)
        best[mask] = max([best[rest]]+[best[rest^(1<<i)]+weight[i,j]
                                       for i in range(j) if rest & (1<<i)])
    return F(sum(G[i][i] for i in range(m))*SCALE-best[-1],norm*SCALE)


def independent_gram(vs):
    # Expand by signed subset sums rather than multiplying polynomials.
    m = len(vs)
    rows = defaultdict(lambda:[0]*(m+1))
    for mask in range(1<<m):
        s = sum(v for i,v in enumerate(vs) if mask & (1<<i))
        sign = (-1)**mask.bit_count()
        rows[s][m] += sign
        for i in range(m):
            rows[s][i] += -sign if mask & (1<<i) else sign
    return (sum(r[m]**2 for r in rows.values()),
            [[sum(r[i]*r[j] for r in rows.values()) for j in range(m)] for i in range(m)])


def scores(vs,n):
    norm,G = energy.data(vs)
    diagonal = F(sum(row[i] for i,row in enumerate(G)),norm)
    if energy.below_threshold(diagonal,n):
        return 'diagonal'
    lower = pair_lower(norm,G)
    if energy.below_threshold(lower,n):
        return 'pair'
    matrix = energy.correlated_score(norm,G)
    if matrix is not None and energy.below_threshold(matrix,n):
        return 'matrix'
    return diagonal,lower,matrix


def verify():
    assert sha256(PANEL.read_bytes()).hexdigest()=='00ad015ed4c20932131b147b54382db0b696f1cf9ca591cd1ccd098af1ba15d5'
    assert sha256((SCI/'check_frequency_interference.py').read_bytes()).hexdigest()=='b7aa9753eacafd3f38883cdbf2c283fd356570cc1e9058407c709da90489823e'
    assert (320,400) in handoffs(LR7,9)
    assert isinstance(scores((5,18,36,42,53,113,123,143,172,176,190),12),str)
    assert scores(tuple(2520**i for i in range(8)),9)==(8,8,8)
    excluded = prior()
    order = [(n,q,i) for n,q in ((9,13),(12,17)) for i in range(1,9)]
    stats = defaultdict(Counter)
    for c,p,(n,q,i) in zip(clocks(PANEL),read_tsv(PANEL),order,strict=True):
        assert (c.case,c.n,c.q,int(p['cap'])) == (f'{q}-D{i}',n,q,3*q)
        count = stats[n]
        for k in range(int(p['draw'])+1):
            count['draws'] += 1
            vs = draw(n,q,i,k)
            if gcd(*vs)!=1 or vs in excluded:
                count['repeat_or_gcd'] += 1
                continue
            cover = [next((v for v in vs if v%d==0),None) for d in range(2,n+1)]
            if None in cover:
                count['small'] += 1
                continue
            if handoffs(vs,n):
                count['handoff'] += 1
                continue
            result = scores(vs,n)
            if isinstance(result,str):
                count[result] += 1
                continue
            break
        else:
            raise AssertionError(c.case+' did not qualify')
        assert (vs,k,formatted(cover)) == (c.speeds,int(p['draw']),p['cover_2_through_N'])
        assert tuple(map(str,result)) == tuple(p[key] for key in
            ('diagonal_score','best_pair_score_lower','published_matrix_score'))
        assert independent_gram(vs)==energy.data(vs)
        assert all(clearance(vs,F(j,q))==F(1,q) for j in range(1,q))
        count['accepted'] += 1
        excluded.add(vs)
        yield c
    print(dict(stats),file=sys.stderr)


def scan(c):
    candidates = checks = 0
    for d in range(c.n+1,3*c.q+1):
        for a in range(1,d//2+1):
            if gcd(a,d)>1:
                continue
            candidates += 1
            for v in c.speeds:
                checks += 1
                r = a*v%d
                if c.n*min(r,d-r)<d:
                    break
            else:
                return F(a,d),candidates,checks
    return None,candidates,checks


def replay(c):
    t,count,checks = scan(c)
    vs,n,h = c.speeds,c.n,F(1,c.n)
    # Separate audit. Verify firstness and stopping cost against the full-period set.
    full = feasible_intervals(vs,h)
    ticks = sorted((x for x in grid(c.q) if x.denominator>n),
                   key=lambda x:(x.denominator,x.numerator))
    audit_checks = 0
    first = None
    for idx,x in enumerate(ticks,1):
        gap,blockers = evaluate(c,x)
        assert (not blockers)==any(lo<=x<=hi for lo,hi in full)
        if not blockers:
            first = x
            audit_checks += len(vs)
            break
        audit_checks += vs.index(blockers[0])+1
    assert (first,idx,audit_checks)==(t,count,checks)
    # Independent short-dial audit after the frozen scan. On N<d<2N, precisely
    # residues 0, 1 and d-1 block. This is a panel observation, not a new cap.
    if t is not None and t.denominator<2*n:
        short = next(x for x in ticks if x.denominator<2*n and
                     all(v*x.numerator%x.denominator not in (0,1,x.denominator-1) for v in vs))
        assert short==t
    row = dict(case=c.case,n=n,q=c.q,cap=3*c.q,speeds=formatted(vs),
               first=t,denominator=t.denominator if t else None,candidates=count,runner_checks=checks,
               residues=None,gap=None,nearest_speeds=None,status='cap exhausted',
               lower=None,upper=None,width=None,opens=None,closes=None,
               full_period_components=len(full),first_component_if_missed=None)
    if t is None:
        row['first_component_if_missed']=formatted(full[0]) if full else 'empty'
        return row
    a,d = t.numerator,t.denominator
    residues = [a*v%d for v in vs]
    distances = [F(min(r,d-r),d) for r in residues]
    assert min(distances)==gap>=h
    lo,hi,w,op,cl = component(vs,h,t)
    assert [(l,u) for l,u in full if l<=t<=u]==[(lo,hi)]
    assert clearance(vs,lo)==clearance(vs,hi)==h
    assert (gap>h)==(lo<t<hi)
    row.update(residues=formatted(residues),gap=gap,
               nearest_speeds=formatted([v for v,g in zip(vs,distances) if g==gap]),
               status='interior' if gap>h else 'isolated' if w==0 else 'equality',
               lower=lo,upper=hi,width=w,opens=op,closes=cl)
    return row


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    panel = list(verify())
    rows = [replay(c) for c in panel]
    out = csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    for size in (9,12,None):
        subset = [r for r in rows if not size or r['n']==size]
        print(size or 'all',Counter(r['status'] for r in subset),
              Counter(r['denominator'] for r in subset),
              sum(r['candidates'] for r in subset),sum(r['runner_checks'] for r in subset),file=sys.stderr)


if __name__=='__main__':
    main()
