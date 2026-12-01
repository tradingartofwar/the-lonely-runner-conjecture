"""Closed safe intervals and exact sums on a circle, in integer coordinates."""
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, lcm
from pathlib import Path
import csv
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import feasible_intervals


def merge(intervals):
    result = []
    for left, right in sorted(intervals):
        if result and left <= result[-1][1]:
            result[-1] = result[-1][0], max(right, result[-1][1])
        else:
            result.append((left, right))
    return result


def add(left, right, period):
    pieces = []
    for a, b in left:
        for c, d in right:
            lo, hi = a + c, b + d
            if hi - lo >= period:
                return [(0, period)]
            q, start = divmod(lo, period)
            finish = hi - q*period
            if finish < period:
                pieces.append((start, finish))
            else:
                pieces.extend(((start, period), (0, finish-period)))
    return merge(pieces)


def antipode(intervals, period, speed):
    for a, b in intervals:
        # First odd numerator >= 2*speed*a/period.
        p = -((-2*speed*a)//period)
        if p % 2 == 0:
            p += 1
        if p*period <= 2*speed*b:
            return Q(p, 2*speed)
    return None


def origin(core, n):
    period = n*lcm(*core)
    raw = feasible_intervals(core, Q(1,n))
    return period, [(int(a*period), int(b*period)) for a,b in raw]


def width(intervals, period):
    best = max((b - a for a,b in intervals), default=0)
    if len(intervals)>1 and intervals[0][0]==0 and intervals[-1][1]==period:
        best = max(best, intervals[0][1] + period - intervals[-1][0])
    return best


def measures(intervals, period):
    return Q(sum(b-a for a,b in intervals),period)


def inspect(core, n, panel):
    period, safe = origin(core,n)
    sums = safe
    first_full = None
    first_mass = None
    for m in range(1, n//2+1):
        if m>1:
            sums = add(sums,safe,period)
        mass = measures(sums,period)
        if mass == 1 and first_full is None:
            first_full = m
        if mass*n >= 2*m and first_mass is None:
            first_mass = m
    longest = width(sums,period)
    cutoff = ceil(Q(period,longest)) if longest else None
    if cutoff is None:
        raise ValueError("Core safe times have no interval; finite exclusion unavailable")
    bad = [v for v in range(1,cutoff) if v not in core and antipode(sums,period,v) is None]
    return dict(panel=panel,n=n,core=" ".join(map(str,core)),core_measure=measures(safe,period),
                core_longest=Q(width(safe,period),period),m=n//2,sum_measure=mass,
                first_full=first_full or "",first_mass=first_mass or "",cutoff=cutoff,
                missed_speeds=" ".join(map(str,bad)))


def main():
    rows = []
    for n in range(4,10):
        rows.extend(inspect(c,n,"box") for c in combinations(range(1,13),n-2))
    for n in (17,18):
        for removed in range(1,n):
            core = tuple(v for v in range(1,n) if v!=removed)
            rows.append(inspect(core,n,"one-edit"))
    with (HERE/"census.csv").open("w",newline="") as out:
        writer=csv.DictWriter(out,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__=="__main__":
    main()
