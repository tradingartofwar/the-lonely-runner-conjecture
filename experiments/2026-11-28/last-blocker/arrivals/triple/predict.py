"""Frozen three-runner predictor. No exact windows are consulted."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
PAIR = HERE.parent / 'pair'
sys.path.insert(0, str(PAIR))
from rule import components, exit_labels, forecast, gaps, label, next_band, pair_gap, predict as pair_predict
from stress import emit

# The earlier loop is generic: inspect active open intervals, then advance
# to the furthest exit. It accepts any number of speeds and an explicit cap.
advance = pair_gap


def jump_bound(speeds, n):
    a, b, c = speeds
    if n < 6 or not 0 < a < b < c:
        raise ValueError('The bound requires n >= 6 and three increasing positive speeds')
    if 4*c <= (n-2)*a:
        return 3
    if 4*b <= (n-2)*a or 2*c <= (n-2)*b:
        return 5
    return 7


class Forecast(NamedTuple):
    pair: tuple | None
    reason: str
    max_jumps: int
    winning_path: tuple


def predict(speeds, n, short=False):
    if n < 7 or len(speeds) != n-1 or tuple(sorted(set(speeds))) != speeds:
        raise ValueError('Expected n >= 7 and n-1 distinct increasing moving speeds')
    d = F(1,n)
    core, middle, fast = speeds[:3], speeds[3:-3], speeds[-3:]
    cap = 1 if short else jump_bound(fast,n)
    longest = 0
    for left,right in components(core,d):
        bands = [next_band(v,left,d) for v in middle]
        horizon = min((b.start + F(1,b.speed) for b in bands),default=F(2))
        for i,(a,b) in enumerate(gaps(left,right,bands)):
            if i == 2:
                return Forecast(None,'gap budget',longest,())
            step = advance(a,b,fast,d,cap)
            longest = max(longest,len(step.jumps))
            if step.status == 'covered':
                continue
            if step.status == 'cap':
                if not short:
                    raise AssertionError('Claimed three-runner bound exceeded')
                return Forecast(None,'local budget',longest,())
            if step.time > horizon:
                return Forecast(None,'middle return',longest,())
            labels = exit_labels((*core,*fast),step.time,d)
            labels += [(s.speed,s.lap) for s in bands if s.end == step.time]
            return Forecast(min(labels),'first',longest,step.jumps)
    return Forecast(None,'core budget',longest,())


def forecasts(path):
    with open(path,newline='') as stream:
        for row in csv.DictReader(stream):
            n = int(row['n_total'])
            speeds = tuple(map(int,row['moving_speeds'].split()))
            prior = pair_predict(speeds,n)
            one = predict(speeds,n,True)
            full = predict(speeds,n)
            yield dict(case_id=row['case_id'],previous=label(prior.pair),one=label(one.pair),
                       triple=label(full.pair),reason=full.reason,bound=jump_bound(speeds[-3:],n),
                       max_jumps=full.max_jumps,opening_path=' '.join(map(label,full.winning_path)))


if __name__ == '__main__':
    emit(forecasts(sys.argv[1]))
