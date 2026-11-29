"""Full-period muting experiments. All comparisons use the original observer, clock and threshold."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from pathlib import Path
import csv
import gzip
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
from lonely_runner.checker import circular_distance,exact_maximum,feasible_intervals

@cache
def peak(relative):
    return exact_maximum(relative)

def measured(s,obs,mute=()):
    active=tuple(sorted({abs(v-obs) for v in s if v!=obs and v not in mute}))
    if not active:raise ValueError('At least one opponent must remain')
    return peak(active)

def minimal_groups(s,obs,c):
    """On each open cell, list every opponent at or below the full-race peak."""
    moving=[v for v in s if v!=obs]
    pts={F(),F(1,2)}
    for v in moving:
        speed=abs(v-obs)
        for k in range(speed//2+2):
            for sign in (-1,1):
                t=(k+sign*c)/speed
                if 0<t<F(1,2):pts.add(t)
    edges=sorted(pts);sets=set()
    for a,b in zip(edges,edges[1:]):
        t=(a+b)/2
        blockers=frozenset(v for v in moving if circular_distance((v-obs)*t)<=c)
        if len(blockers)<len(moving):sets.add(blockers)
    return sorted((tuple(sorted(m)) for m in sets if not any(o<m for o in sets)),key=lambda z:(len(z),z))

def packed(s):return ' '.join(map(str,s))
def write(name,rows):
    with (HERE/name).open('w',newline='') as f:
        rows=iter(rows);first=next(rows)
        w=csv.DictWriter(f,fieldnames=first,lineterminator='\n')
        w.writeheader();w.writerow(first);w.writerows(rows)

def seed_case():
    s=(0,1,3,8,10);t=F(2,11)
    assert [circular_distance(v*t) for v in s]==[0,F(2,11),F(5,11),F(5,11),F(2,11)]
    for m,expected in [((),F(4,11)),((1,),F(4,11)),((10,),F(4,11)),((1,10),F(5,11))]:
        assert measured(s,0,m).value==expected
    assert t in measured(s,0,(1,10)).times

def pairs_panel():
    for moving in combinations(range(1,11),4):
        s=(0,*moving);c=measured(s,0).value
        neutral=[v for v in moving if measured(s,0,(v,)).value==c]
        pairs=[p for p in combinations(neutral,2) if measured(s,0,p).value>c]
        assert pairs==[p for p in minimal_groups(s,0,c) if len(p)==2]
        yield dict(moving=packed(moving),peak=c,neutral_singles=packed(neutral),
                   pair_count=len(pairs),pairs=' | '.join(map(packed,pairs)))

def tight_cases():
    bounded=ROOT/'experiments/2026-11-28/peak-margin/bounded.csv.gz'
    with gzip.open(bounded,'rt') as f:
        for row in csv.DictReader(f):
            if F(row['maximum'])==F(1,int(row['n'])):
                yield 'bounded',row['case_id'],tuple(map(int,row['speeds'].split())),int(row['observer'])
    for n in (4,7,8,9,12,16):
        yield 'named',f'consecutive-{n}',tuple(range(n)),0
    for name,moving in [('replace-6-by-12',(1,2,3,4,5,7,12)),('uneven-eight',(1,4,5,6,7,11,13))]:
        yield 'named',name,(0,*moving),0

def tight_panel():
    for source,name,s,obs in tight_cases():
        c=F(1,len(s));assert measured(s,obs).value==c
        opponents=[v for v in s if v!=obs]
        singles=[measured(s,obs,(v,)).value for v in opponents]
        gs=minimal_groups(s,obs,c)
        assert gs==[(v,) for v in opponents] and min(singles)>c
        yield dict(source=source,case=name,speeds=packed(s),observer=obs,original_threshold=c,
                   minimum_group_size=1,smallest_groups=' | '.join(map(packed,gs)),
                   peaks_after_single_mutes=packed(singles))

def certificates(s,c):
    moving=s[1:];edges={F(),F(1,2)}
    for v in moving:
        for k in range(v+1):
            for side in (-c,c):
                t=(k+side)/v
                if 0<t<F(1,2):edges.add(t)
    edges=sorted(edges)
    sets=[{v for v in moving if circular_distance(v*(a+b)/2)<=c} for a,b in zip(edges,edges[1:])]
    i=0
    while i<len(sets):
        group=sets[i];j=i+1
        while j<len(sets) and len(group&sets[j])>=3:
            group=group&sets[j];j+=1
        chosen=sorted(group)[:3];a,b=edges[i],edges[j]
        assert len(chosen)==3
        for v in chosen:
            # The entire closed interval fits in one visit to an integer.
            k=round(v*(a+b)/2)
            assert max(abs(v*a-k),abs(v*b-k))<=c
        yield dict(start=a,end=b,covering_speeds=packed(chosen))
        i=j

def triple_case():
    s=(0,1,2,4,5,7,8);c=F(1,3)
    assert measured(s,0).value==c
    for k in (1,2):
        for m in combinations(s[1:],k):assert measured(s,0,m).value==c
    m=(1,2,4);best=measured(s,0,m)
    assert best.value==F(5,13) and F(1,13) in best.times
    assert feasible_intervals((5,7,8),best.value)==tuple((t,t) for t in best.times)
    assert [circular_distance(F(v,13)) for v in s]==[F(k,13) for k in (0,1,2,4,5,6,5)]
    write('coverage.csv',certificates(s,c))
    for k in range(len(s)-1):
        for muted in combinations(s[1:],k):
            p=measured(s,0,muted)
            yield dict(muted=packed(muted),peak=p.value,peak_times=packed(p.times))

def screen():
    for k in (4,5,6):
        for moving in combinations(range(1,11),k):
            s=(0,*moving);c=measured(s,0).value;gs=minimal_groups(s,0,c)
            yield dict(moving=packed(moving),peak=c,least_muted=min(map(len,gs),default=''),
                       minimal_triples=' | '.join(packed(z) for z in gs if len(z)==3))

if __name__=='__main__':
    seed_case()
    panel=list(pairs_panel());assert Counter(x['pair_count'] for x in panel)=={0:166,1:24,2:11,3:2,4:6,5:1}
    write('pair-sweep.csv',panel)
    write('tight-panel.csv',tight_panel())
    write('triple-screen.csv',screen())
    write('triple-subsets.csv',triple_case())
