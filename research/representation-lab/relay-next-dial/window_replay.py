"""relay-window-v1 independent replay. Python 3.10+ with assertions enabled."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import floor, fsum, gcd, isclose, pi, sin, sqrt
import sys

from replay import HERE, clearance, clocks, read_tsv
from retry import grid
from lonely_runner.checker import feasible_intervals

PANEL = HERE / "window-panel.tsv"
CALLS = HERE / "window-predictions.tsv"
METHODS = ("curvature", "clearance")


def distances(vs, t):
    a, b = t.numerator, t.denominator
    return [F(min(v*a % b, -v*a % b), b) for v in vs]


def draw(q, n, group, slot, k, excluded):
    seed = f"relay-window-v1/{q}/{group}/{slot}/{k}"

    def rank(kind, x):
        return sha256(f"{seed}/{kind}/{x}".encode()).digest(), x

    pool = sorted((v for v in range(1, 12*q+1) if v % q), key=lambda v: rank("speed", v))
    reps = {}
    for v in pool:
        reps.setdefault(min(v % q, -v % q), v)
    chosen = list(reps.values())
    chosen += [v for v in pool if v not in chosen][:n-1-len(chosen)]
    vs = tuple(sorted(chosen))
    if gcd(*vs) != 1 or vs in excluded or vs == tuple(range(1, n)):
        return
    small = next((d for d in range(2, n+1) if all(v % d for v in vs)), None)
    if bool(small) != (slot >= 3):
        return
    h = F(1, n)
    strict, edge = [], []
    for t in sorted(grid(q), key=lambda t: rank("point", t)):
        ds = distances(vs, t)
        if min(ds) > h:
            strict.append(t)
        elif min(ds) == h and ds.count(h) == 1:
            edge.append(t)
    pairs = combinations(strict, 2) if group == 'I' else product(edge, strict)
    for x, y in pairs:
        if clearance(vs, (x+y)/2) < h:
            return vs, min(x,y), max(x,y), str(small or '-')


def choice(x, y):
    return 'A' if x > y else 'B' if x < y else 'tie'


def predict(vs, times):
    ds = [distances(vs, t) for t in times]
    s = [fsum(v*v / (2*sin(pi*float(d))**2) for v,d in zip(vs, row, strict=True))
         for row in ds]
    curvature = 'tie' if abs(s[0]-s[1]) <= 1e-12*max(s) else choice(s[1],s[0])
    return ds, [1/(2*pi*sqrt(x)) for x in s], curvature, choice(*map(min, ds))


def verify_freeze():
    assert sha256(PANEL.read_bytes()).hexdigest() == '67c301a6dfdbd8706c826d1c3227ee3fea5ef860168a8ad8ad2a3347412542d0'
    assert sha256(CALLS.read_bytes()).hexdigest() == '03f5ae7e0a7d418fb4039b76a138b7401ea94acc6900fee2023a956319d68e8b'
    old = {tuple(sorted(c.speeds)) for f in ('panel','controls','fresh-panel','additive-panel',
           'barrier-panel','screen-panel') for c in clocks(HERE/(f+'.tsv'))}
    old.update([(4,20,21,24,28,30,35), (4,14,19,24,46,75,79,89), (1,2,10)])
    order = [(q,n,g,i) for q,n in [(13,9),(17,12)] for g in 'IE' for i in range(1,5)]
    for c,p,r,(q,n,g,i) in zip(clocks(PANEL),read_tsv(PANEL),read_tsv(CALLS),order,strict=True):
        assert (c.q,c.n,p['stratum']) == (q,n,g) and c.case == r['case'] == f'{q}-W-{g}{i}'
        a,b = F(p['A']), F(p['B'])
        for k in range(int(p['draw'])+1):
            candidate = draw(q,n,g,i,k,old)
            if candidate is not None:
                break
        assert k == int(p['draw']) and candidate == (c.speeds,a,b,p['small_dial']), (c.case,k,candidate)
        old.add(c.speeds)
        h = F(1,n)
        assert F(p['blocked_midpoint']) == (a+b)/2 and clearance(c.speeds,(a+b)/2) < h
        ds,sigmas,curv,gap = predict(c.speeds,(a,b))
        for label,d,s in zip("AB",ds,sigmas,strict=True):
            assert min(d) == F(r['gap_'+label]) >= h and d.count(h) == int(p['contacts_'+label])
            assert isclose(s,float(r['sigma_'+label]),rel_tol=1e-13,abs_tol=6e-19)
        assert (curv,gap) == (r['curvature_choice'],r['clearance_choice'])
        yield c,p,r


def component(vs, h, t):
    # Each hand permits exactly one closed segment around this clear time.
    left, right = {}, {}
    for v in vs:
        lap = floor(v*t)
        left[v],right[v] = (lap+h)/v,(lap+1-h)/v
    lo,hi = max(left.values()),min(right.values())
    assert lo <= t <= hi
    def active(bounds, endpoint):
        return ','.join(str(v) for v in vs if bounds[v] == endpoint)
    return lo, hi, hi-lo, active(left,lo), active(right,hi)


def controls():
    vs = (1,2,10)
    for a,b in [(F(1,4),F(3,8)),(F(5,19),F(11,30))]:
        assert predict(vs,(a,b))[2] == 'A'
        assert component(vs,F(1,4),a)[:3] == (F(1,4),F(11,40),F(1,40))
        assert component(vs,F(1,4),b)[:3] == (F(13,40),F(3,8),F(1,20))
    assert component((1,2,3),F(1,4),F(1,4))[2] == 0


def replay(c,p,r):
    h = F(1,c.n)
    all_intervals = feasible_intervals(c.speeds,h)
    row = dict(case=c.case, group=p['stratum'], small_dial=p['small_dial'], ruler=h)
    for label in 'AB':
        t = F(p[label])
        lo,hi,w,opening,closing = component(c.speeds,h,t)
        assert [(x,y) for x,y in all_intervals if x<=t<=y] == [(lo,hi)]
        for field,value in zip(('time','gap','left','right','width','opens','closes'),
                               (t,r['gap_'+label],lo,hi,w,opening,closing),strict=True):
            row[field+'_'+label] = value
    assert row['right_A'] < F(p['blocked_midpoint']) < row['left_B']
    winner = row['winner'] = choice(row['width_A'],row['width_B'])
    for method in METHODS:
        call = row[method] = r[method+'_choice']
        row[method+'_result'] = ('equal width' if winner=='tie' else 'predicted tie' if call=='tie'
                                  else 'correct' if call==winner else 'wrong')
    return row


def main():
    data = list(verify_freeze())
    controls()
    rows = [replay(*item) for item in data]
    out = csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    for name,test in [('all',lambda x: True), ('I',lambda x:x['group']=='I'),
                      ('E',lambda x:x['group']=='E'), ('no small dial',lambda x:x['small_dial']=='-'),
                      ('small dial',lambda x:x['small_dial']!='-'),
                      ('agree',lambda x:x['curvature']==x['clearance']),
                      ('differ',lambda x:x['curvature']!=x['clearance'])]:
        group = [x for x in rows if test(x)]
        print(name, *(Counter(x[m+'_result'] for x in group) for m in METHODS),file=sys.stderr)
    print('Candidate times',2*len(rows),'runner terms per method',sum(2*len(c.speeds) for c,_,_ in data),
          'checker single-hand intervals',sum(sum(c.speeds) for c,_,_ in data),file=sys.stderr)


if __name__ == '__main__':
    main()
