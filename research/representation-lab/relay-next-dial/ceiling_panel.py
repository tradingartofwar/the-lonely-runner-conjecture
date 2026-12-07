"""Fresh relay-ceiling-v1 panel only. Run after the separate single-clock audit."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd

from ceiling_audit import COUNTS, NEON, audit, bench, save, summary
from replay import HERE, clocks, read_tsv, clearance
from retry import grid
from window_replay import distances

PANEL = HERE/'ceiling-panel.tsv'
CALLS = HERE/'ceiling-forecasts.tsv'
TRACES = HERE/'ceiling-traces.tsv'


# Same first-eligible-pair selector as peak_replay.py with the frozen ceiling seed.
def select(q, n, g, slot, k, excluded):
    seed = f'relay-ceiling-v1/{q}/{g}/{slot}/{k}'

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


def verify():
    assert sha256(PANEL.read_bytes()).hexdigest() == 'd4a40892eeadb932a54ff85a69f8798ab5b01da14d91a0e2d25354e82281b530'
    assert sha256(CALLS.read_bytes()).hexdigest() == '1eab3749db6ed581ed4cad5c9d3a44b18c6cc587376b10b021d753c9911e2510'
    assert sha256(TRACES.read_bytes()).hexdigest() == 'bddea2c2c226c2f5724147118685aec13ab7c75d56b3ffce195439594d0fe516'
    assert sha256((HERE/'ceiling_rule.py').read_bytes()).hexdigest() == 'b1ead441df499a03746cf1b187ac0631595996723b0327409ee0a601a0fc5b00'
    old = {tuple(sorted(c.speeds)) for f in ('panel','controls','fresh-panel','additive-panel',
           'barrier-panel','screen-panel','window-panel','search-panel','peak-panel')
           for c in clocks(HERE/(f+'.tsv'))}
    old.update([(4,20,21,24,28,30,35), (4,14,19,24,46,75,79,89), (1,2,10),
                (5,14,22,31,34,41,88,97), NEON[0]])
    order = [(q,n,g,i) for q,n in [(13,9),(17,12)] for g in 'IE' for i in range(1,5)]
    raw = read_tsv(TRACES)
    assert len(raw)==32
    traces = iter(raw)
    for c,p,r,(q,n,g,i) in zip(clocks(PANEL), read_tsv(PANEL), read_tsv(CALLS), order, strict=True):
        vs = c.speeds
        assert c.case == p['case'] == r['case'] == f'{q}-C-{g}{i}'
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
        records = {}
        for label in 'AB':
            rec = records[label] = next(traces)
            assert (rec['case'],rec['pick'],rec['start']) == (c.case,label,p[label])
            assert distances(vs,F(p[label])).count(F(1,n)) == int(p['contacts_'+label])
        yield c.case,g,(vs,n,a,b),r,records


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    data = list(verify())
    rows,moves = [],[]
    for case,g,pair,call,records in data:
        targets = {l:[tuple(z.split(':')) for z in rec['accepted_points'].split(',') if z]
                   for l,rec in records.items()}
        picks,steps = audit(case,g,pair,targets)
        for p in picks:
            label = p['pick']
            rec = records[label]
            assert p['sigma'] == float(rec['sigma']) == float(call['sigma_'+label])
            assert p['call']==call['call'] and p['final_hex']==rec['final_hex']
            assert all(p[k]==int(rec[k]) for k in COUNTS)
        rows.extend(picks)
        moves.extend(steps)
    save('ceiling-results.tsv',rows)
    save('ceiling-moves.tsv',moves)
    print('Checker single-runner intervals',sum(sum(pair[0]) for _,_,pair,_,_ in data))
    times = []
    for group in ('all','I','E'):
        pairs = [pair for _,g,pair,_,_ in data if group in ('all',g)]
        print(group)
        summary([p for p in rows if group in ('all',p['group'])])
        times.extend(dict(group=group,**r) for r in bench(pairs,5))
    save('ceiling-times.tsv',times)


if __name__ == '__main__':
    main()
