"""Prospective comparison of the preceding rule and the five-runner readout."""
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from random import Random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'four'))
from four_rule import advance,components,emit,exit_labels,gaps,label,next_band,predict as four


def five(speeds,n,cap=31):
    if n<10 or len(speeds)!=n-1 or tuple(sorted(set(speeds)))!=speeds or speeds[0]<=0:
        raise ValueError('Require n>=10 and n-1 increasing positive speeds')
    core,middle,fast=speeds[:3],speeds[3:-5],speeds[-5:]
    d=F(1,n)
    longest=0
    for left,right in components(core,d):
        bands=[next_band(v,left,d) for v in middle]
        horizon=min((b.start+F(1,b.speed) for b in bands),default=F(2))
        for j,(a,b) in enumerate(gaps(left,right,bands)):
            if j==2:return None,'gap budget',longest
            step=advance(a,b,fast,d,cap)
            longest=max(longest,len(step.jumps))
            if step.status=='covered':continue
            if step.status=='cap':
                if cap==31:raise AssertionError('31-jump claim failed')
                return None,'jump budget',longest
            if step.time>horizon:return None,'middle return',longest
            exits=exit_labels((*core,*fast),step.time,d)
            exits.extend((s.speed,s.lap) for s in bands if s.end==step.time)
            return min(exits),'first',longest
    return None,'core budget',longest


def rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))


def draw(seed):
    if len(seed)!=40 or any(c not in '0123456789abcdef' for c in seed):raise ValueError('Expected freeze SHA')
    seen={r['moving_speeds'] for p in ['four/panel.csv','triple/panel.csv','pair/panel.csv','panel.csv','stress-inputs.csv']
          for r in rows(HERE.parent/p)}
    for n in (10,11,12):
        for arm in ('near','ordinary'):
            rng=Random(int.from_bytes(sha256(f'five/{seed}/{n}/{arm}'.encode()).digest(),'big'))
            count=0
            while count<32:
                if arm=='ordinary':
                    speeds=sorted(rng.sample(range(1,15*n+1),n-1))
                else:
                    small=sorted(rng.sample(range(1,3*n+1),n-6))
                    if gcd(*small)!=1:continue
                    fast=[rng.randrange(100*n,130*n+1)]
                    for _ in range(4):fast.append(fast[-1]+rng.randint(1,2*n))
                    speeds=small+fast
                spec=' '.join(map(str,speeds))
                if gcd(*speeds)!=1 or spec in seen:continue
                seen.add(spec)
                count+=1
                yield dict(case_id=f'{arm}-{n}-{count:02}',arm=arm,n_total=n,moving_speeds=spec)


def forecasts():
    for r in rows(HERE/'panel.csv'):
        speeds=tuple(map(int,r['moving_speeds'].split()))
        n=int(r['n_total'])
        full,reason,longest=five(speeds,n)
        yield dict(case_id=r['case_id'],four=label(four(speeds,n).pair),
                   one=label(five(speeds,n,1)[0]),five=label(full),reason=reason,max_jumps=longest)


if __name__=='__main__':
    emit(draw(sys.argv[2]) if sys.argv[1]=='draw' else forecasts())
