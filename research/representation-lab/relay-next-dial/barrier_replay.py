"""Exact relay-barrier-v1 replay. Run with assertions enabled."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import sys

from fresh_replay import factor
from retry import HERE, clocks, grid, read_tsv, score

RULES = ('grd6', 'product', 'barrier')


def draw(q, n, group, i, k, excluded):
    caps = [x for x in range(n+1, n+6) if x % q]
    low, high = (q+1, 12*q) if group == 'O' else (1, caps[i-1])
    def key(v):
        return sha256(f'relay-barrier-v1/{q}/{group}/{i}/{k}/{v}'.encode()).digest(), v
    pool = sorted((v for v in range(low, high+1) if v % q), key=key)
    reps = {}
    for v in pool:
        reps.setdefault(min(v % q, -v % q), v)
    assert len(reps) == q//2
    chosen = list(reps.values())
    chosen.extend([v for v in pool if v not in chosen][:n-1-len(chosen)])
    vs = tuple(sorted(chosen))
    if vs in excluded or vs == tuple(range(1, n)):
        return
    sums = Counter(a+b for a,b in combinations(vs, 2))
    triples = sum(sums[v] for v in vs)
    repeat = sum(x > 1 for x in sums.values())
    if group == 'O':
        ok = vs[-1]-vs[0] >= 5*q and triples <= 2 and repeat <= (2 if n == 9 else 6)
    else:
        ok = (vs[0] <= 2 and vs[-1] == high and triples >= (5 if n == 9 else 10)
              and len({b-a for a,b in zip(vs,vs[1:])}) > 1)
    if ok:
        return vs, low, high, triples, sum(2*v in vs for v in vs), repeat


def frozen():
    panel = HERE/'barrier-panel.tsv'
    forecasts = HERE/'barrier-forecasts.tsv'
    assert sha256(panel.read_bytes()).hexdigest() == 'd80e741ebe4ceef184bd7e4d0c74a7fba53a8e11a287c72d59ff5c78599732ec'
    assert sha256(forecasts.read_bytes()).hexdigest() == '770cf9f24120cea9e6415575748ea6c0ce3e553af9876afff103f7bd56bf082e'
    old = {tuple(sorted(c.speeds)) for f in ('panel','fresh-panel','additive-panel','controls')
           for c in clocks(HERE/(f+'.tsv'))}
    order = [(q,n,g,i) for q,n in [(13,9),(17,12)] for g in 'OT' for i in range(1,5)]
    for c, label, r, (q,n,g,i) in zip(clocks(panel), read_tsv(panel), read_tsv(forecasts), order, strict=True):
        assert c.case == r['case'] == f'{q}-B-{g}{i}' and (c.q,c.n,label['stratum']) == (q,n,g)
        k = int(label['draw'])
        assert all(draw(q,n,g,i,j,old) is None for j in range(k))
        fields = ('pool_min','pool_max','triples_a_lt_b','doubles','repeated_pair_sums')
        assert draw(q,n,g,i,k,old) == (c.speeds, *(int(label[x]) for x in fields)), c.case
        old.add(c.speeds)
        ticks = grid(q)
        assert len(ticks) == int(r['grid'])
        rem = set(c.speeds)
        fits = [factor(rem), factor(rem)]
        for j,(gens,size,_) in enumerate(fits,1):
            assert gens == list(map(int,r[f'generators{j}'].split(',')))
            assert size == int(r[f'modes{j}'])
            assert (F(r[f'upper{j}']) < 1) == bool(int(r[f'cert{j}']))
        yield c,g,r,fits,ticks


def main():
    rows = []
    for c,g,r,fits,ticks in list(frozen()):
        for method in RULES:
            used = fits if method == 'product' else fits[:1]
            cert = any(int(r[f'cert{i}']) for i in range(1,len(used)+1))
            raw = [r[method+'_'+j] for j in ('first','second')]
            ts = [F(t) if t != '-' else None for t in raw]
            assert all(t is None or (str(t) == s and t in ticks) for s,t in zip(raw,ts))
            assert ts == [None,None] or (cert and ts[0] is not None and ts[0] != ts[1])
            result = score(c,method,*ts)
            for key in ('edge','single_hand_tests'):
                del result[key]
            sizes = [size for _,size,_ in used]
            result.update(group=g, ruler=F(1,c.n), certified=int(cert),
                          options=sum(f[2] for f in used), dimensions=','.join(map(str,sizes)),
                          entries=sum(m*m for m in sizes), solves=len(used), grid=len(ticks),
                          modes=sum(sizes)*len(ticks),
                          cosines=(c.n-1-len(fits[0][0]))*len(ticks) if method=='barrier' else 0)
            assert result['modes'] == int(r[method+'_grid_mode_evals'])
            if method=='barrier':
                assert result['cosines'] == int(r['barrier_cosine_evals'])
            rows.append(result)
    out = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    for group in ('O','T','OT'):
        hits = {}
        for method in RULES:
            subset = [r for r in rows if r['group'] in group and r['rule']==method]
            hits[method] = {r['case'] for r in subset if r['result'] in ('first','recovered')}
            print(group,method,Counter(r['result'] for r in subset),
                  {k:sum(x[k] for x in subset) for k in
                   ('guesses','certified','options','entries','solves','grid','modes','cosines')},file=sys.stderr)
        for m in RULES[:2]:
            print(group,m,'gains',sorted(hits['barrier']-hits[m]),
                  'losses',sorted(hits[m]-hits['barrier']),file=sys.stderr)


if __name__ == '__main__':
    main()
