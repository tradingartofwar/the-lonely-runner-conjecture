"""Compare two physical edits with witnesses, bounds, and one feasibility level."""
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
sys.path.insert(0,str(HERE.parents[4]))
from predict import circular_distance, core_peaks, earliest, feasible_intervals
from verify import relaxed_peak
from projection import depth


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write(path,rows):
    with path.open('w',newline='') as f:
        w = csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def order(a,b):
    return '+' if a>b else '-' if b>a else '='


def speeds(core,u,v,q,sign):
    return (*(q*w for w in core),q*u+1,q*v+sign)


@dataclass(frozen=True)
class Estimate:
    upper: Q
    fixed: Q
    local: Q
    witness: Q
    start: Q
    ideal_times: tuple
    cells: int

    @property
    def attained(self):
        return self.upper==self.fixed


@lru_cache(None)
def ideal(core,m):
    h,times = relaxed_peak(core,m)
    return h,tuple(times)


def estimate(core,u,v,q,sign):
    vs = speeds(core,u,v,q,sign)
    h,times = ideal(core,abs(u-sign*v))
    selections = []
    for t in times:
        trials = []
        for k in range(q):
            x = (t+k)/q
            d = min(circular_distance(w*x) for w in vs)
            trials.append((d,x))
        top = max(d for d,x in trials)
        selections.extend((d,x) for d,x in trials if d==top)
    fixed = max(d for d,x in selections)
    candidates = []
    for _,x in selections:
        laps = tuple(floor(w*x) for w in vs)
        peak = depth(vs,laps)
        y = max((k+peak)/w for k,w in zip(laps,vs))
        assert peak==min(circular_distance(w*y) for w in vs)
        candidates.append((peak,y*q,x*q))
    best,t,base_t = min(candidates,key=lambda row:(-row[0],row[1],row[2]))
    assert h-Q(1,2*q)<=fixed<=best<=h
    return Estimate(h,fixed,best,t,base_t,times,len(candidates))


def certify(a,b,la,lb,endpoint_info=True):
    if la>b.upper or (endpoint_info and la==b.upper and not b.attained):
        return '+'
    if lb>a.upper or (endpoint_info and lb==a.upper and not a.attained):
        return '-'
    if la==a.upper==lb==b.upper:
        return '='
    return '?'


def clip(a,b,w,h):
    for j in range(ceil(w*a+h-1),floor(w*b-h)+1):
        yield max(a,(j+h)/w),min(b,(j+1-h)/w)


def status(core_bands,u,v,q,sign,h):
    wu,wv = Q(q*u+1,q),Q(q*v+sign,q)
    result = 'below'
    for a,b in core_bands:
        for k in range(q):
            for l,r in clip(k+a,k+b,wu,h):
                for z,w in clip(l,r,wv,h):
                    assert z<=w
                    if z<w:
                        return 'above'
                    result = 'equal'
    return result


def compare(name,core,u,v,q,H):
    a,b = (estimate(core,u,v,q,sign) for sign in (1,-1))
    level = max(a.local,b.local)
    bands = feasible_intervals(core,level)
    sa,sb = (status(bands,u,v,q,sign,level) for sign in (1,-1))
    rank = {'below':0, 'equal':1, 'above':2}
    assert sa!='below' or sb!='below'
    final = ('?' if sa==sb=='above' else order(rank[sa],rank[sb]))
    result = dict(case=name,core=' '.join(map(str,core)),u=u,v=v,q=q,target=H,
                  ideal=order(a.upper,b.upper) if a.upper!=b.upper else '?',
                  uniform=certify(a,b,a.upper-Q(1,2*q),b.upper-Q(1,2*q),False),
                  fixed_call=certify(a,b,a.fixed,b.fixed),
                  local_call=certify(a,b,a.local,b.local),test_level=level,
                  plus_status=sa,minus_status=sb,level_call=final)
    for x,prefix in ((a,'p_'),(b,'m_')):
        result.update({prefix+k:v for k,v in dict(upper=x.upper,fixed=x.fixed,
                      local=x.local,start=x.start,witness=x.witness,
                      times=' '.join(map(str,x.ideal_times)),cells=x.cells).items()})
    return result


def generate():
    output = []
    for r in read(HERE.parent/'predictions.csv'):
        if not r['together'] and not r['opposite']:
            core = tuple(map(int,r['core'].split()))
            output.append(compare('archive-'+r['case'],core,int(r['u']),int(r['v']),int(r['q']),Q(r['target'])))
    rng = Random(98309)
    accepted = set()
    for draw in range(1,12001):
        picks = rng.sample(range(2,61),6)
        core = (1,*sorted(picks[:4]))
        if core in accepted or core[-1]<=40:
            continue
        u,v = picks[4:]
        h,times = core_peaks(core)
        if any(circular_distance(w*t)>=h for t in times for w in (u,v)):
            continue
        if any(earliest(h,times,u,v,q,sign) is not None for q in (7,31) for sign in (1,-1)):
            continue
        accepted.add(core)
        for q in (7,31):
            output.append(compare('fresh-'+str(len(accepted)),core,u,v,q,h))
        if len(accepted)==32:
            break
    write(HERE/'predictions.csv',output)
    print(len(accepted),'fresh cores in',draw,'draws;',len(output),'comparisons')


if __name__=='__main__':
    generate()
