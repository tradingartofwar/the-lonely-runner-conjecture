"""Time-domain scoring of committed predictions, with all equality contacts."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor
from forecast_edges import HERE, core_patterns, pack, write
from score import circular_distance, exact_peak, feasible_intervals, label, nums


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


@lru_cache(None)
def index_for(base):
    return {p.laps:i for i,p in enumerate(core_patterns(base))}


@lru_cache(None)
def contacts(base,s,d):
    index = index_for(base)
    return [(index[label(base,(l+r)/2)],l,r) for l,r in feasible_intervals((*base,s),d)]


def verify_trial(base,s,d):
    windows = contacts(base,s,d)
    pos = sorted({i for i,l,r in windows if l<r})
    touch = sorted({i for i,l,r in windows})
    return pos, pos if len(pos)==1 else ([] if pos else touch)


def cell_peak(vs,l,r):
    # The complete candidate times restricted to one closed interval.
    candidates = {l,r}
    for q in {v+w for i,v in enumerate(vs) for w in vs[i:]}:
        for a in range(ceil(q*l),floor(q*r)+1):
            candidates.add(Q(a,q))
    depths = {t:min(circular_distance(v*t) for v in vs) for t in candidates}
    t = min(depths,key=lambda z:(-depths[z],z))
    return depths[t],t


def score():
    control = (1,34,57,72,96,100)
    assert verify_trial(control,63,Q(19,73))==([1,2],[])
    assert verify_trial(control,63,Q(43,163))==([2],[2])
    assert exact_peak((*control,63))==Q(4,15)
    assert (2,Q(37,135),Q(37,135)) in contacts(control,63,Q(4,15))
    ledger = read('predictions.csv')
    checked,parts = [], []
    edge_data = defaultdict(list)
    for e in read('edges.csv'):
        edge_data[(e['group'],e['number'])].append(e)
    for row in ledger:
        key = (row['group'],row['number'])
        base,s = nums(row['base']),int(row['addition'])
        vs = (*base,s)
        peak = exact_peak(vs)
        windows = contacts(base,s,peak)
        assert windows and all(l==r for _,l,r in windows)
        winners = {i for i,_,_ in windows}
        times = sorted({l for _,l,_ in windows})
        for t in times:
            assert min(circular_distance(v*t) for v in vs)==peak
        pos,call = verify_trial(base,s,Q(row['d']))
        assert (pack(pos),pack(call))==(row['positive'],row['start_call'])
        for d,field in [('midpoint','midpoint_call'),('trial','edge_call')]:
            if row[d]:
                assert pack(verify_trial(base,s,Q(row[d]))[1])==row[field]
        for field in ('start_call','midpoint_call','edge_call'):
            if row[field]:
                assert set(nums(row[field]))==winners
        checked.append(dict(group=key[0],number=key[1],base=row['base'],addition=s,
                            peak=peak,times=pack(times),winners=pack(sorted(winners))))
        for e in edge_data[key]:
            l,r = Q(e['left']),Q(e['right'])
            local,t = cell_peak(vs,l,r)
            assert local <= Q(e['upper'])
            parts.append(dict(group=key[0],number=key[1],owner=e['owner'],lap=e['lap'],
                              peak=local,time=t,limiters=pack(v for v in vs if circular_distance(v*t)==local),
                              below_edge_bound=int(local<Q(e['contact'])),
                              below_capped_bound=int(local<Q(e['upper']))))
    write('checked.csv',checked)
    write('checked-edges.csv',parts)
    for group in ('ordinary','challenge'):
        pairs = [(r,c) for r,c in zip(ledger,checked) if r['group']==group]
        counts = Counter()
        for r,c in pairs:
            counts['total'] += 1
            counts['start_'+str(len(nums(r['positive'])))] += 1
            counts['start_certified'] += bool(r['start_call'])
            counts['start_tie'] += len(nums(r['start_call']))>1
            counts['after_edges'] += bool(r['start_call'] or r['edge_call'])
            if r['trial']:
                for method in ('widest','midpoint_call','edge_call'):
                    state = 'abstain' if not r[method] else 'correct' if r[method]==c['winners'] else 'wrong'
                    counts[method+'_'+state] += 1
        print(group,dict(counts))
    cases = [{(r['base'],r['addition']) for r in ledger if r['group']==g} for g in ('ordinary','challenge')]
    print('Overlapping races:',len(set.intersection(*cases)))


if __name__=='__main__':
    score()
