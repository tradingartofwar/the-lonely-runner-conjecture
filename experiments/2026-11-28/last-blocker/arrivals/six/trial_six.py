"""Fixed-budget first-opening search and deterministic, separately sampled test panels."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from random import Random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'five'))
from trial import advance,components,emit,exit_labels,five,gaps,label,next_band,rows

def six(speeds,n,cap=63):
    if n<12 or len(speeds)!=n-1 or tuple(sorted(set(speeds)))!=speeds or speeds[0]<=0:
        raise ValueError('Expected n>=12 and increasing distinct positive speeds')
    core,middle,fast=speeds[:3],speeds[3:-6],speeds[-6:]
    d=F(1,n)
    longest=0
    for left,right in components(core,d):
        bands=[next_band(v,left,d) for v in middle]
        horizon=min((b.start+F(1,b.speed) for b in bands),default=F(2))
        for i,(a,b) in enumerate(gaps(left,right,bands)):
            if i==2:return None,'gap budget',longest
            step=advance(a,b,fast,d,cap)
            longest=max(longest,len(step.jumps))
            if step.status=='covered':continue
            if step.status=='cap':return None,'jump budget',longest
            if step.time>horizon:return None,'middle return',longest
            exits=exit_labels((*core,*fast),step.time,d)
            exits.extend((s.speed,s.lap) for s in bands if s.end==step.time)
            return min(exits),'first',longest
    return None,'core budget',longest

def draw(seed):
    if len(seed)!=40 or any(v not in '0123456789abcdef' for v in seed):raise ValueError('Expected commit SHA')
    seen={r['moving_speeds'] for f in ['five/panel.csv','four/panel.csv','triple/panel.csv','pair/panel.csv','panel.csv','stress-inputs.csv'] for r in rows(HERE.parent/f)}
    for n in (12,13,14):
        for arm in ('near','ordinary'):
            rng=Random(int.from_bytes(sha256(f'six/{seed}/{n}/{arm}'.encode()).digest(),'big'))
            case=0
            while case<32:
                if arm=='ordinary':
                    speeds=sorted(rng.sample(range(1,15*n+1),n-1))
                else:
                    guards=sorted(rng.sample(range(1,3*n+1),n-7))
                    if gcd(*guards)!=1:continue
                    fast=[rng.randint(100*n,130*n)]
                    for _ in range(5):fast.append(fast[-1]+rng.randint(1,2*n))
                    speeds=guards+fast
                spec=' '.join(map(str,speeds))
                if gcd(*speeds)!=1 or spec in seen:continue
                seen.add(spec);case+=1
                yield dict(case_id=f'{arm}-{n}-{case:02}',arm=arm,n_total=n,moving_speeds=spec)

def forecasts():
    for r in rows(HERE/'panel.csv'):
        speeds=tuple(map(int,r['moving_speeds'].split()))
        n=int(r['n_total'])
        full,reason,jumps=six(speeds,n)
        yield dict(case_id=r['case_id'],five=label(five(speeds,n)[0]),one=label(six(speeds,n,1)[0]),
                   six=label(full),reason=reason,max_jumps=jumps)

if __name__=='__main__':
    emit(draw(sys.argv[2]) if sys.argv[1]=='draw' else forecasts())
