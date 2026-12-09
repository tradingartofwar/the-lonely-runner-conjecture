"""Fresh two-fast-runner control. Subcommands draw, predict, and check."""
import csv
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

from forecast import components, exit_labels, forecast, gaps, label, next_band
from panel import draws

HERE = Path(__file__).resolve().parent


def emit(rows):
    rows = iter(rows)
    first = next(rows)
    writer = csv.DictWriter(sys.stdout,first,lineterminator='\n')
    writer.writeheader()
    writer.writerow(first)
    writer.writerows(rows)


def panel(seed):
    if len(seed)!=40 or any(c not in '0123456789abcdef' for c in seed):
        raise ValueError('Expected the repair freeze SHA')
    for n in (7,8,9):
        rng = draws(seed,'two-fast-repair',n)
        seen = set()
        for attempt in range(100000):
            slow = tuple(sorted(rng.sample(range(1,3*n+1),n-3)))
            v = rng.randint(100*n+1,130*n)
            speeds = (*slow,v,v+rng.randint(1,2*n))
            if gcd(*slow)!=1 or speeds in seen:
                continue
            seen.add(speeds)
            yield dict(case_id=f's{n}-{len(seen):02}',draw_number=attempt+1,n_total=n,
                       moving_speeds=' '.join(map(str,speeds)))
            if len(seen)==32:
                break
        else:
            raise RuntimeError('Draw cap')


def repair(speeds,n):
    pair, certain = forecast(speeds,n,True)
    guarded = pair if certain else None
    if pair is None or certain:
        return guarded,guarded,None
    d = F(1,n)
    t = (pair[1]+d)/pair[0]
    (bounds,) = [(l,r) for l,r in components(speeds[:3],d) if l<=t<=r]
    left,right = bounds
    latest = [next_band(v,left,d) for v in speeds[3:-1]]
    # One more passage, chosen by earliest unrecorded entry, ties by speed.
    threat = min(latest,key=lambda b:(b.start+F(1,b.speed),b.speed))
    extra = next_band(threat.speed,threat.end,d)
    all_bands = latest+[extra]
    horizon = min(b.start+F(1,b.speed) for b in all_bands if b!=threat)
    for i,(a,b) in enumerate(gaps(left,right,all_bands)):
        if i==2:
            break
        fast = next_band(speeds[-1],a,d)
        if fast.start<a:
            candidate = fast.end
            opener = (fast.speed,fast.lap)
        else:
            candidate = a
            options = exit_labels((*speeds[:3],fast.speed),a,d)
            options += [(s.speed,s.lap) for s in all_bands if s.end==a]
            opener = min(options)
        if candidate<=b:
            return guarded,opener if candidate<=horizon else None,(extra.speed,extra.lap)
    return guarded,None,(extra.speed,extra.lap)


def predictions(path):
    with open(path,newline='') as stream:
        for row in csv.DictReader(stream):
            speeds = tuple(map(int,row['moving_speeds'].split()))
            guard,fixed,extra = repair(speeds,int(row['n_total']))
            yield dict(case_id=row['case_id'],guard=label(guard),repair=label(fixed),extra=label(extra))


def checks():
    from score import feasible_intervals, forbidden_window, rows
    inputs = rows(HERE/'stress-inputs.csv')
    forecasts = rows(HERE/'stress-predictions.csv')
    assert len(inputs)==len(forecasts)==96
    assert len({r['case_id'] for r in inputs})==96
    for row,pred in zip(inputs,forecasts):
        assert row['case_id']==pred['case_id']
        n = int(row['n_total'])
        speeds = tuple(map(int,row['moving_speeds'].split()))
        first,end = feasible_intervals(speeds,F(1,n))[0]
        assert (first,end)==forbidden_window(speeds,n)
        openers = exit_labels(speeds,first,F(1,n))
        for method in ('guard','repair'):
            if pred[method]:
                assert pred[method] in [label(x) for x in openers]
        yield dict(case_id=row['case_id'],first=first,end=end,exits=' '.join(map(label,openers)),
                   guard='first' if pred['guard'] else 'abstain',
                   repair='first' if pred['repair'] else 'abstain')


if __name__=='__main__':
    if sys.argv[1]=='draw':
        emit(panel(sys.argv[2]))
    elif sys.argv[1]=='predict':
        emit(predictions(sys.argv[2]))
    elif sys.argv[1]=='check':
        emit(checks())
    else:
        raise SystemExit('Expected draw, predict, or check')
