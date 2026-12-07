"""Neon single clock and shared replay routines. Run with Python 3.10+, assertions on."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import cos, sin, log, sqrt, pi
from statistics import median
from time import perf_counter_ns

from ceiling_rule import sigma_h
from replay import HERE, clearance, feasible_intervals
from window_replay import choice, component

NEON = ((37,38,45,63,82,99,102,107),9,F(1,24),F(3,25))
COUNTS = 'contact_checks nudge_trials nudge_accepted newton_trials newton_accepted wave_evals wave_terms'.split()


def endpoints(vs,n,t):
    # Keep the extremal fractions unreduced until the end of the one-pass intersection.
    a,b = t.numerator,t.denominator
    l,d,r,e = 0,1,1,1
    for v in vs:
        base = n*((v*a)//b)
        den = n*v
        if (base+1)*d > l*den:
            l,d = base+1,den
        if (base+n-1)*e < r*den:
            r,e = base+n-1,den
    return F(l,d),F(r,e)


def direct(vs,n,a,b):
    l,r = endpoints(vs,n,a)
    u,v = endpoints(vs,n,b)
    return choice(r-l,v-u)


def barrier(vs,n,a,b):
    return choice(sigma_h(vs,n,a)[0],sigma_h(vs,n,b)[0])


def trace(vs,n,t):
    stats = dict.fromkeys(COUNTS,0)
    moves = []
    h = F(1,n)
    directions = set()
    for v in vs:
        stats['contact_checks'] += 1
        phase = v*t % 1
        if phase in (h,1-h):
            directions.add(1 if phase==h else -1)

    def wave(z):
        stats['wave_evals'] += 1
        threshold = cos(2*pi/n)
        value = grad = curvature = 0.0
        for v in vs:
            stats['wave_terms'] += 1
            angle = 2*pi*v*z
            c = cos(angle)
            gap = threshold-c
            if gap <= 1e-15:
                return None
            value += log(gap)
            grad += 2*pi*v*sin(angle)/gap
            curvature += 4*pi*pi*v*v*(1-threshold*c)/(gap*gap)
        return value,grad,curvature

    cap = 1/(n*max(vs))
    x = float(t)
    if len(directions)==2:
        return 0.0,x,stats,moves
    if directions:
        shift = directions.pop()*cap/4
        while abs(shift)>1e-14:
            stats['nudge_trials'] += 1
            state = wave(x+shift)
            if state is not None:
                x += shift
                moves.append(('nudge',x.hex()))
                stats['nudge_accepted'] += 1
                break
            shift /= 2
        else:
            return 0.0,x,stats,moves
    else:
        state = wave(x)
        if state is None:
            return 0.0,x,stats,moves
    for step in range(5):
        value,grad,k = state
        delta = min(cap,max(-cap,grad/k))
        for j in range(25):
            y = x+delta/(2**j)
            stats['newton_trials'] += 1
            candidate = wave(y)
            if candidate is not None and candidate[0]>value:
                state,x = candidate,y
                stats['newton_accepted'] += 1
                moves.append(('newton',x.hex()))
                break
        else:
            break
    return 1/sqrt(state[2]),x,stats,moves


def audit(name,group,data,targets):
    vs,n,a,b = data
    h = F(1,n)
    assert a<b and clearance(vs,(a+b)/2)<h
    full = feasible_intervals(vs,h)
    picks,movements = [],[]
    for label,t in zip('AB',(a,b)):
        score,x,c,moves = trace(vs,n,t)
        assert sigma_h(vs,n,t) == (score,x,c['newton_accepted'],c['wave_evals'])
        assert moves == targets[label], (name,label,moves,targets[label])
        lo,hi = endpoints(vs,n,t)
        assert [(i,j) for i,j in full if i<=t<=j] == [(lo,hi)]
        u,v,w,op,cl = component(vs,h,t)
        assert (u,v) == (lo,hi) and lo<=t<=hi
        previous = t
        start = str(t)
        outside = 0
        for i,(kind,z) in enumerate(targets[label],1):
            end = F(float.fromhex(z))
            inside = lo<=previous<=hi and lo<=end<=hi
            outside += int(not inside)
            movements.append(dict(case=name,pick=label,step=i,kind=kind,start=start,target=z,
                                  exact_target=end,lower=lo,upper=hi,inside=inside,
                                  margin_left=end-lo,margin_right=hi-end))
            previous,start = end,z
        picks.append(dict(case=name,group=group,pick=label,t=t,gap=clearance(vs,t),
                          lower=lo,upper=hi,width=w,opens=op,closes=cl,sigma=score,
                          final_hex=x.hex(),**c,outside=outside))
    call,truth = barrier(*data),direct(*data)
    assert truth == choice(*(p['width'] for p in picks))
    assert call == choice(*(p['sigma'] for p in picks))
    for p in picks:
        p.update(call=call,longer=truth,result='equal widths' if truth=='tie' else
                 'predicted tie' if call=='tie' else 'correct' if call==truth else 'wrong')
    return picks,movements


def save(filename,rows):
    with (HERE/filename).open('w',newline='') as f:
        out = csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def bench(data,repeat):
    # No trace, validation, input loading or reuse of answers in either arm.
    def run(fn):
        for _ in range(repeat):
            for pair in data:
                fn(*pair)
    records = []
    for i in range(-10,101):
        methods = (direct,barrier) if i%2==0 else (barrier,direct)
        rec = dict(trial=i+1,first=methods[0].__name__,batch=repeat,pairs=len(data))
        for fn in methods:
            start = perf_counter_ns()
            run(fn)
            rec[fn.__name__+'_ns'] = perf_counter_ns()-start
        if i>=0:
            records.append(rec)
    times = [median(r[f+'_ns'] for r in records)/repeat/1000 for f in ('direct','barrier')]
    print(len(data),'pairs, median microseconds direct, barrier, ratio',*times,times[1]/times[0])
    return records


def summary(picks):
    print(Counter(p['result'] for p in picks if p['pick']=='A'))
    print({k:sum(p[k] for p in picks) for k in COUNTS+['outside']})
    print('zero moves',[(p['case'],p['pick']) for p in picks if not p['nudge_accepted']+p['newton_accepted']])


def single():
    assert __debug__
    vs,n,a,b = NEON
    assert (a+b)/2 == F(97,1200)
    print('midpoint gap',clearance(vs,(a+b)/2))
    raw = (HERE/'ceiling-neon-freeze.tsv').read_bytes()
    assert sha256(raw).hexdigest() == 'dbd3e80a356176407114e5221ff0638b4f47c8904234c8e70b6d32eb070c52c6'
    targets = {p:[('newton',z) for z in zs.split(',')] for p,zs in
               csv.reader(raw.decode().splitlines(),delimiter='\t')}
    picks,moves = audit('Neon','I',NEON,targets)
    for p,g,s,x,nt,ev in zip(picks,[F(1,8),F(3,25)],['0.000153935252227','0.000333788955618'],
                            ['0.041771261650053','0.119148388285738'],[10,5],[11,6],strict=True):
        assert p['gap']==g and format(p['sigma'],'.15f')==s and p['call']=='B'
        assert format(float.fromhex(p['final_hex']),'.15f')==x
        assert [p[k] for k in COUNTS]==[8,0,0,nt,5,ev,8*ev]
    summary(picks)
    save('ceiling-neon-results.tsv',picks)
    save('ceiling-neon-moves.tsv',moves)
    save('ceiling-neon-times.tsv',bench([NEON],100))


if __name__ == '__main__':
    single()
