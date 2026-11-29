"""Frozen four-fast rule and the preceding three-fast control."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TRIPLE = HERE.parent/'triple'
sys.path.insert(0,str(TRIPLE))
from predict import Forecast, advance, components, emit, exit_labels, gaps, label, next_band, predict as prior


def predict(speeds,n,cap=15):
    if n<8 or len(speeds)!=n-1 or tuple(sorted(set(speeds)))!=speeds or speeds[0]<=0:
        raise ValueError('Expected n>=8 and n-1 increasing positive speeds')
    d = F(1,n)
    core,middle,fast = speeds[:3],speeds[3:-4],speeds[-4:]
    longest = 0
    for left,right in components(core,d):
        bands = [next_band(v,left,d) for v in middle]
        horizon = min((band.start+F(1,band.speed) for band in bands),default=F(2))
        for i,(start,end) in enumerate(gaps(left,right,bands)):
            if i==2:
                return Forecast(None,'gap budget',longest,())
            result = advance(start,end,fast,d,cap)
            longest = max(longest,len(result.jumps))
            if result.status=='covered':
                continue
            if result.status=='cap':
                if cap==15:
                    raise AssertionError('Fifteen-jump candidate failed')
                return Forecast(None,'local budget',longest,())
            if result.time>horizon:
                return Forecast(None,'middle return',longest,())
            outgoing = exit_labels((*core,*fast),result.time,d)
            outgoing += [(b.speed,b.lap) for b in bands if b.end==result.time]
            return Forecast(min(outgoing),'first',longest,result.jumps)
    return Forecast(None,'core budget',longest,())


def forecasts(path):
    with open(path,newline='') as stream:
        for row in csv.DictReader(stream):
            speeds = tuple(map(int,row['moving_speeds'].split()))
            n = int(row['n_total'])
            previous,one,full = prior(speeds,n),predict(speeds,n,1),predict(speeds,n)
            yield dict(case_id=row['case_id'],three=label(previous.pair),one=label(one.pair),
                       four=label(full.pair),reason=full.reason,max_jumps=full.max_jumps,
                       path=' '.join(map(label,full.winning_path)))


if __name__=='__main__':
    emit(forecasts(sys.argv[1]))
