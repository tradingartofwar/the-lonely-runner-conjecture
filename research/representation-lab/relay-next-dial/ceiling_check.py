"""Untimed audit of saved exact traces, changes of side, and timing summaries."""
from collections import Counter
from fractions import Fraction as F
from statistics import median
from replay import HERE, read_tsv
from ceiling_audit import NEON

for prefix in ('ceiling-neon','ceiling'):
    def read(tag):
        return read_tsv(HERE/f'{prefix}-{tag}.tsv')
    clocks = {r['case']:tuple(map(int,r['opponents'].split(','))) for r in
              read_tsv(HERE/'ceiling-panel.tsv')} if prefix=='ceiling' else {'Neon':NEON[0]}
    moves = read('moves')
    picks = read('results')
    assert len(moves)==sum(int(p['nudge_accepted'])+int(p['newton_accepted']) for p in picks)
    sides = Counter()
    for p in picks:
        name,label = p['case'],p['pick']
        vs = clocks[name]
        t,lo,hi = map(F,(p['t'],p['lower'],p['upper']))
        h = F(1,len(vs)+1)
        assert t-min(((t*v)%1-h)/v for v in vs)==lo
        assert t+min((1-h-(t*v)%1)/v for v in vs)==hi
        assert hi-lo==F(p['width'])
        mid = (lo+hi)/2
        start = t
        for m in moves:
            if (m['case'],m['pick'])!=(name,label):
                continue
            end = F(float.fromhex(m['target']))
            assert end==F(m['exact_target']) and lo<=start<=hi and lo<=end<=hi
            if (start-mid)*(end-mid)<0:
                sides[name+' '+label] += 1
            start = end
        assert start==F(float.fromhex(p['final_hex']))
    print(prefix,'strict midpoint crossings',sum(sides.values()),dict(sides))
    for a,b in zip(picks[::2],picks[1::2],strict=True):
        assert a['case']==b['case'] and a['pick']=='A' and b['pick']=='B'
        x,y = F(a['width']),F(b['width'])
        assert x!=y and a['call']==b['call']==('A' if x>y else 'B')
    timing = read('times')
    for group in ('all','I','E'):
        rows = [r for r in timing if r.get('group','all')==group]
        if rows:
            assert len(rows)==101
            print(group, 'median us per pair',*[median(F(int(r[k]),1000*int(r['batch'])*int(r['pairs']))
                                                       for r in rows).__float__()
                                              for k in ('direct_ns','barrier_ns')])
