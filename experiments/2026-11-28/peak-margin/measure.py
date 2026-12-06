"""Regenerate three exact ledgers. Run from any directory with Python 3.10+."""
import csv
import gzip
import io
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from random import Random
from runpy import run_path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import exact_maximum, feasible_intervals

predict = run_path(str(BASE/'last-blocker/predict.py'))['predict']
old_panel = run_path(str(BASE/'missing-representations/handoff-test/replay.py'))['panel']
SEED = '90839ae24f78134416f4c71ee4f6d89db0ef0975'
EXAMPLES = {'seven-isolated': (0,1,7,9,11,12,15), 'seven-tight': tuple(range(7)),
            'eight-before': (0,1,4,5,6,7,11,13), 'eight-after': (0,1,3,5,6,7,11,13)}


def read(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def write(name, data):
    with (HERE/name).open('w',newline='') as stream:
        writer = csv.DictWriter(stream, data[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def unpack(text):
    return tuple(map(int,text.split()))


def packed(numbers):
    return ' '.join(map(str,numbers))


@cache
def grid(max_speed):
    # A local maximum either reverses a single slope at a half-lap, or joins
    # increasing slope u and decreasing slope -v at (u+v)t integral.
    times = sorted({F(a,q) for q in range(1,2*max_speed+1) for a in range(q//2+1)})
    scale = 1
    for t in times:
        scale = lcm(scale,t.denominator)
    curves = {v:[min(v*t.numerator%t.denominator,-v*t.numerator%t.denominator)
                 * (scale//t.denominator) for t in times] for v in range(1,max_speed+1)}
    return scale,curves


@cache
def maximum(speeds):
    scale,curves = grid(speeds[-1])
    value = F(max(map(min,zip(*(curves[v] for v in speeds)))),scale)
    peaks = feasible_intervals(speeds,value)
    # Physical lower AND upper certificate: any instant strictly above value
    # would have an entire neighborhood above it, by continuity.
    assert peaks and all(a==b for a,b in peaks)
    return value,tuple(a for a,b in peaks)


@cache
def search(speeds,n):
    pair = predict(speeds,n)
    if pair is None:
        return '', '', 'abstain'
    v,k = pair
    t = (k+F(1,n))/v
    p,q = t.as_integer_ratio()
    clear = all(n*min(w*p%q,-w*p%q)>=q for w in speeds)
    return f'{v}:{k}',t,'found' if clear else 'invalid'


def record(group,case,s,observer):
    relative = tuple(sorted({abs(v-observer) for v in s if v!=observer}))
    n = len(s)
    best,times = maximum(relative)
    pair,t,status = search(relative,n)
    return dict(group=group,case_id=case,n=n,speeds=packed(s),observer=observer,
                search=status,forecast_pair=pair,forecast_time=t,maximum=best,
                ratio=n*best,maximizing_times=packed(times))


def ordinary(n):
    forbidden = set(old_panel(n))
    rng = Random(int.from_bytes(sha256(f'margin-ordinary/{SEED}/{n}'.encode()).digest(),'big'))
    count = 0
    while count<32:
        s = tuple(sorted(rng.sample(range(1,2*n+4),n-1)))
        if gcd(*s)==1 and s not in forbidden:
            forbidden.add(s)
            count+=1
            yield f'o{n}-{count:02}',(0,*s)


def profile(group,case,s,roles,lineups):
    data = [record(group,case,s,v) for v in s]
    worst = min(r['ratio'] for r in data)
    bottleneck = [r for r in data if r['ratio']==worst]
    lineups.append(dict(group=group,case_id=case,n=len(s),speeds=packed(s),weakest_ratio=worst,
                        weakest_observers=packed(r['observer'] for r in bottleneck),
                        weakest_search=packed(r['search'] for r in bottleneck),
                        observers_found=sum(r['search']=='found' for r in data)))
    roles.extend(data)
    return data


def main():
    roles,lineups = [],[]
    hist = read(BASE/'missing-representations/handoff-test/last-blocker-inputs.csv')
    prior = read(BASE/'last-blocker/answers.csv')
    for row,truth in zip(hist,prior,strict=True):
        case = row['case_id']
        assert case==truth['case_id']
        s = (0,*unpack(row['moving_speeds']))
        data = profile('historical',case,s,roles,lineups)
        focal = data[0]
        assert focal['search']=={'first':'found','invalid':'invalid','abstained':'abstain'}[truth['score']]
        if focal['search']=='invalid':
            independent = exact_maximum(s[1:])
            assert independent.value==focal['maximum'] and packed(independent.times)==focal['maximizing_times']
    # Record all roles in the census as a supplemental expansion of the
    # registered zero-observer analysis. Fixed gzip metadata enables byte replay.
    census_rows = 0
    with (HERE/'bounded.csv.gz').open('wb') as raw, gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as gz, io.TextIOWrapper(gz) as text:
        writer = csv.DictWriter(text, roles[0], lineterminator='\n')
        writer.writeheader()
        for n in (7,8,9):
            for case,s in ordinary(n):
                profile('ordinary',case,s,roles,lineups)
            for rel in combinations(range(1,15),n-1):
                if gcd(*rel)!=1:
                    continue
                case = 'b'+'-'.join(map(str,rel))
                s = (0,*rel)
                data = [record('bounded',case,s,v) for v in s]
                writer.writerows(data)
                census_rows += n
                if data[0]['ratio']<=F(11,10):
                    profile('bound-selected',case,s,roles,lineups)
    for case,s in EXAMPLES.items():
        data = profile('illustration',case,s,roles,lineups)
        for r in data:
            v = r['observer']
            independent = exact_maximum({abs(w-v) for w in s if w!=v})
            assert independent.value==r['maximum'] and packed(independent.times)==r['maximizing_times']
    for v in (8,9):
        profile('paired-followup',f'seven-edit-{v}',(0,1,2,5,6,7,v),roles,lineups)
    write('observers.csv',roles)
    write('lineups.csv',lineups)
    print('Wrote',len(roles),'observer rows,',len(lineups),'lineup rows,',census_rows,'bounded observer rows')


if __name__=='__main__':
    main()
