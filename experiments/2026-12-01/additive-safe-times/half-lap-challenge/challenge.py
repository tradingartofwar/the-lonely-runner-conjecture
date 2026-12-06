"""Look for a small diameter of the added runner's phases at core-safe times."""
import csv
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
from random import Random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(1,str(HERE.parent))
from scale_check import twice
from sumsets import antipode, width


def panel_cases():
    for n in combinations(range(1,65),3):
        if gcd(*n)==1:
            yield "old-box" if n[-1]<=48 else "new-shell", n
    for n in combinations(range(1,102,2),3):
        if n[-1]>64 and gcd(*n)==1:
            yield "odd-stress", n
    structured = set()
    for b in range(33,181):
        structured.update(((1,b,2*b-1),(1,b,2*b+1),(b-1,b,b+1),
                           (b,2*b-1,3*b-1),(b,2*b+1,3*b+1)))
    for n in sorted(structured):
        yield "structured", n
    rng=Random(120154)
    drawn=set()
    while len(drawn)<120:
        n=tuple(sorted(rng.sample(range(1,351),3)))
        if n[-1]>101 and gcd(*n)==1:
            drawn.add(n)
    for n in sorted(drawn):
        yield "ordinary", n


def distance(x,period):
    phase=x%period
    return min(phase,period-phase)


def all_exceptions(core):
    period, sums = twice(core,5)
    longest=width(sums,period)
    if not longest:
        raise ArithmeticError("The large-speed bound requires a positive-width interval.")
    cutoff=(period+longest-1)//longest
    for w in range(1,cutoff):
        if w in core or antipode(sums,period,w) is not None:
            continue
        # An interval lacking a half-turn attains its maximum at an endpoint.
        best=max(distance(w*t,period) for interval in sums for t in interval)
        yield w,Q(best,period)


def save(name,rows,columns):
    with (HERE/name).open("w",newline="") as out:
        writer=csv.DictWriter(out,columns,lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    stats={}
    exceptional=[]
    for panel,core in panel_cases():
        r=stats.setdefault(panel,dict(panel=panel,cores=0,below_half_cases=0,
                                      below_target=0,equality=0,minimum=Q(1,2),worst=""))
        r["cores"]+=1
        for w,val in all_exceptions(core):
            case=" ".join(map(str,core))
            exceptional.append(dict(panel=panel,core=case,added=w,diameter=val))
            r["below_half_cases"]+=1
            r["below_target"]+=val<Q(2,5)
            r["equality"]+=val==Q(2,5)
            if val<r["minimum"]:
                r["minimum"]=val
                r["worst"]=f"{case} + {w}"
    save("panel-scores.csv",stats.values(),next(iter(stats.values())).keys())
    save("below-half.csv",exceptional,("panel","core","added","diameter"))
    for row in stats.values():
        print(row)


if __name__=="__main__":
    main()
