"""Freeze the old-opening masks and the two-original-slices peak forecasts."""
import csv
import json
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"stopping-test"))
from ranked import Work, build, restore


def distance(x):
    return min(x%1,-x%1)


@dataclass(frozen=True)
class Opening:
    time: Q
    label: tuple
    limiters: tuple


@dataclass(frozen=True)
class Core:
    speeds: tuple
    peak: Q
    openings: tuple
    period: int

    def mask(self, s):
        a,b = (distance(s*o.time)>=self.peak for o in self.openings)
        return {(True,True):"AB",(True,False):"A",(False,True):"B",(False,False):"-"}[a,b]


def inspect(base):
    columns = build(base,Work())
    if not columns:
        return None
    peak = columns[0][1]
    best = [k for k,d in columns if d==peak]
    if len(best)!=2:
        return None
    openings = []
    for k in best:
        t = max((j+peak)/v for v,j in zip(base,k))
        if t>Q(1,2):
            t = 1-t
            k = tuple(v-1-j for v,j in zip(base,k))
        opening = Opening(t,k,tuple(v for v in base if distance(v*t)==peak))
        openings.append(opening)
    openings.sort(key=lambda o:o.time)
    period = lcm(*(o.time.denominator for o in openings))
    return Core(base,peak,tuple(openings),period)


def all_patterns(c):
    if c is None:
        return False
    flags = set()
    for s in range(c.period):
        flags.add(c.mask(s))
        if len(flags)==4:
            return True
    return False


def select():
    headline = []
    small_draws = 0
    for maximum in range(6,19):
        for mid in combinations(range(2,maximum),4):
            small_draws += 1
            c = inspect((1,*mid,maximum))
            if c is None:
                continue
            a,b = c.openings
            if a.limiters==b.limiters or not all_patterns(c):
                continue
            if not headline:
                headline.append(c)
            elif a.time.denominator!=b.time.denominator:
                headline.append(c)
                break
        if len(headline)==2:
            break
    rng = Random(812201)
    fresh = []
    seen = set()
    for draws in range(1,20001):
        base = (1,*sorted(rng.sample(range(2,61),5)))
        if base[-1]<=18 or base in seen:
            continue
        seen.add(base)
        c = inspect(base)
        if c is None or c.openings[0].limiters==c.openings[1].limiters or not all_patterns(c):
            continue
        fresh.append(c)
        if len(fresh)==12:
            break
    return headline,fresh,small_draws,draws


def packed(items):
    return " ".join(map(str,items))


def write(name,rows):
    with (HERE/name).open("w",newline="") as f:
        w = csv.DictWriter(f,rows[0],lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def run():
    headline,fresh,small_count,draws = select()
    records,forecasts = [],[]
    for group,cores in (("headline",headline),("transfer",fresh)):
        for index,c in enumerate(cores,1):
            key = f"{group}-{index:02}"
            a,b = c.openings
            switch = next((s for s in range(1,max(c.speeds)+c.period+1)
                           if s not in c.speeds and s+1 not in c.speeds and
                           {c.mask(s),c.mask(s+1)}=={"A","B"}),None)
            records.append(dict(case=key,base=packed(c.speeds),peak=c.peak,period=c.period,
                                A=a.time,B=b.time,limiters_A=packed(a.limiters),limiters_B=packed(b.limiters),
                                label_A=packed(a.label),label_B=packed(b.label),first_switch=switch))
            for s in range(1,241 if group=="headline" else 121):
                if s in c.speeds:
                    continue
                pa,ja,_ = restore(c.speeds,(a.label,c.peak),s,Work())
                pb,jb,_ = restore(c.speeds,(b.label,c.peak),s,Work())
                mask = c.mask(s)
                assert (max(pa,pb)==c.peak)==(mask!="-")
                forecasts.append(dict(case=key,s=s,survives=mask,depth_A=pa,depth_B=pb,
                                      lap_A=ja,lap_B=jb,peak_forecast=max(pa,pb)))
    write("cores.csv",records)
    write("predictions.csv",forecasts)
    (HERE/"selection.json").write_text(json.dumps(dict(small_examined=small_count,random_draws=draws,
                      headline=len(headline),transfer=len(fresh),forecasts=len(forecasts)),indent=2)+"\n")
    print(records[:len(headline)],"random draws",draws,"forecasts",len(forecasts))


if __name__=="__main__":
    run()
