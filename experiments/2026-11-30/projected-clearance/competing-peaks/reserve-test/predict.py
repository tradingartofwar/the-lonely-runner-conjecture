"""Choose reserve lap patterns without solving any edited race."""
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from forecast import inspect, all_patterns, distance, build, Work

D = Q(1,8)
CONTROLS = ((1,2,5,6,7,8),(1,2,6,7,9,10))


def pack(values):
    return " ".join(map(str,values))


def write(name,rows):
    with (HERE/name).open("w",newline="") as f:
        writer = csv.DictWriter(f,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


@dataclass(frozen=True)
class Pattern:
    label: tuple
    height: Q
    time: Q
    grid: tuple


def band(base,label,d):
    return (max((k+d)/v for k,v in zip(label,base)),
            min((k+1-d)/v for k,v in zip(label,base)))


def fits(interval,s,d):
    # Some integer lap j satisfies sa+d-1 <= j <= sb-d.
    a,b = interval
    return ceil(s*a+d-1)<=floor(s*b-d)


def construct(base):
    columns = build(base,Work())
    assert len(columns)>=3
    R = columns[2][1]
    intervals = [band(base,k,R) for k,h in columns[:2]]
    cutoff = ceil(2*R/max(b-a for a,b in intervals))
    danger = [s for s in range(1,cutoff) if s not in base and
              not any(fits(window,s,R) for window in intervals)]
    patterns = []
    for label,height in columns:
        t = band(base,label,height)[0]
        grid = []
        for j in range(9):
            d = D+j*(height-D)/8
            grid.append((d,band(base,label,d)))
        patterns.append(Pattern(label,height,t,tuple(grid)))
    return patterns,R,cutoff,danger


def selected():
    result = [(f"control-{i}",b,construct(b)) for i,b in enumerate(CONTROLS,1)]
    rng = Random(813401)
    seen = set()
    for count in range(1,30001):
        b = (1,*sorted(rng.sample(range(2,91),5)))
        if b[-1]<=60 or b in seen:
            continue
        seen.add(b)
        core = inspect(b)
        if core is None or core.openings[0].limiters==core.openings[1].limiters or not all_patterns(core):
            continue
        data = construct(b)
        if data[1]<=D or not data[3]:
            continue
        result.append((f"fresh-{len(result)-1:02}",b,data))
        if len(result)==18:
            break
    return result,count


def upper(p,s):
    last = D
    for d,window in p.grid:
        if not fits(window,s,d):
            return d
        last = d
    return last


def forecasts():
    summary,labels,forecasts = [],[],[]
    cases,draws = selected()
    print(len(cases),"cores from",draws,"random draws",flush=True)
    for name,base,(patterns,R,cutoff,danger) in cases:
        fixed = [[min(p.height,distance(s*p.time)) for s in danger] for p in patterns]
        current = [max(a,b) for a,b in zip(fixed[0],fixed[1])]
        greedy = []
        available = list(range(2,len(patterns)))
        for _ in range(min(3,len(available))):
            # Columns already sort by ceiling, then lexicographic label.
            def gain(i):
                return sum((max(Q(0),x-y) for x,y in zip(fixed[i],current)),Q(0))
            best = max(available,key=gain)
            available.remove(best)
            greedy.append(best)
            current = list(map(max,fixed[best],current))
        summary.append(dict(case=name,base=pack(base),ceiling=patterns[0].height,R=R,tail=cutoff,
                            E=pack(danger),patterns=len(patterns),greedy=pack(greedy),
                            baseline=pack(range(2,min(len(patterns),5))),draws=draws))
        for i,p in enumerate(patterns):
            labels.append(dict(case=name,pattern=i,label=pack(p.label),height=p.height,clock=p.time))
        for j,s in enumerate(danger):
            uppers = [upper(p,s) for p in patterns]
            lower = [f[j] for f in fixed]
            i = max(range(len(patterns)),key=lambda q: lower[q])
            ceiling = max(h for q,h in enumerate(uppers) if q!=i)
            forced = i if i>=2 and lower[i]>max(ceiling,D) else None
            forecasts.append(dict(case=name,s=s,best_old_clock_pattern=i,lower=lower[i],
                                  other_upper=ceiling,forced=forced))
    write("cores.csv",summary)
    write("patterns.csv",labels)
    write("predictions.csv",forecasts)


if __name__=="__main__":
    forecasts()
