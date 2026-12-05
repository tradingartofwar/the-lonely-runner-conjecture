"""Certificates for every label, retaining equality and using exact integer phases."""
import csv
import sys
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4]))
from lonely_runner.checker import ComputationLimitError, feasible_intervals


def gaps_at(speeds, time):
    """Read both adjacent empty arcs from one shared dial, in average-gap units."""
    p, q = time.numerator, time.denominator
    n = len(speeds)
    dial = sorted(((p*v) % q, v) for v in speeds)
    gaps = {}
    for i, (x, v) in enumerate(dial):
        before = dial[i-1][0]
        after = dial[(i+1) % n][0]
        if x == before or x == after:
            gaps[v] = (0, 0)
        else:
            gaps[v] = (n*((after-x) % q), n*((x-before) % q))
    return gaps, q


def irregular_speeds(n):
    return (1, *sorted(Random(202612010000+n).sample(range(2,16*n*n+1),n-1)))


def structured_times(n, fastest):
    if n == 2:
        return (Q(1,2*(fastest-1)),)
    m = n-1
    r = (fastest-1) % m + 1
    k = (fastest-r)//m
    return (Q(1,m), Q(k,k*m+1), Q(1,2*fastest-n))


def irregular_times(speeds):
    n = len(speeds)
    missing = set(speeds)
    times = []
    def record(time, passed):
        newly = missing.intersection(passed)
        if newly:
            times.append(time)
            missing.difference_update(newly)

    for q in range(n,1,-1):
        freq = [0]*q
        for v in speeds:
            freq[v % q] += 1
        record(Q(1,q), [v for v in missing if freq[v % q]==1])
        if not missing:
            break
    first_missing = len(missing)
    first_red_missing = 1 in missing

    for q in range(n+1,3*n+1):
        if not missing:
            break
        for p in range(1,q//2+1):
            if gcd(p,q)>1:
                continue
            time = Q(p,q)
            gaps, den = gaps_at(speeds,time)
            record(time,[v for v in missing if min(gaps[v])>=den])
            if not missing:
                break
    second_missing = len(missing)
    for red in sorted(missing.copy()):
        if red not in missing:
            continue
        try:
            intervals = feasible_intervals([abs(v-red) for v in speeds if v!=red],Q(1,n))
        except ComputationLimitError:
            continue
        if intervals:
            time = intervals[0][0]
            gaps, den = gaps_at(speeds,time)
            record(time,[v for v in missing if min(gaps[v])>=den])
    return times, first_missing, first_red_missing, second_missing


def replay(speeds, times):
    witnesses = {}
    for time in dict.fromkeys(times):
        gaps, q = gaps_at(speeds,time)
        for v, (right, left) in gaps.items():
            if v not in witnesses and min(right,left)>=q:
                witnesses[v] = (time, Q(right,q), Q(left,q))
    return witnesses


def main():
    multiple = 1
    totals = {name:0 for name in ("regular","edited","irregular","stress")}
    short_miss = red_miss = long_miss = short_clocks = 0
    with (HERE/"sizes.csv").open("w",newline="") as size_stream, (HERE/"hands-1000.csv").open("w",newline="") as mark_stream:
        sizes = csv.writer(size_stream, lineterminator="\n")
        sizes.writerow(("n","regular_marks","edited_marks","stress_marks","irregular_marks",
                        "irregular_short_misses","irregular_short_red_miss","irregular_extended_misses",
                        "irregular_witness_times"))
        marks = csv.writer(mark_stream, lineterminator="\n")
        marks.writerow(("panel","speed","witness_hours","clockwise_divisions","counterclockwise_divisions"))
        for n in range(2,1001):
            multiple = lcm(multiple,n)
            old = tuple(range(1,n))
            drawn = irregular_speeds(n)
            ts, first, first_red, second = irregular_times(drawn)
            short_miss += first
            red_miss += first_red
            long_miss += second
            short_clocks += first==0
            counts = {}
            for name,speeds,times in (
                    ("regular",(*old,n),(Q(1,n),)),
                    ("edited",(*old,n+1),structured_times(n,n+1)),
                    ("stress",(*old,1+multiple),structured_times(n,1+multiple)),
                    ("irregular",drawn,ts)):
                found = replay(speeds,times)
                if name!="irregular":
                    assert len(found)==n and 1 in found
                counts[name] = len(found)
                totals[name] += len(found)
                if n==1000:
                    marks.writerows((name,v,*found[v]) for v in sorted(found))
            sizes.writerow((n,counts["regular"],counts["edited"],counts["stress"],counts["irregular"],
                            first,int(first_red),second," ".join(map(str,ts))))
    print("qualified observer-count pairs",totals)
    print("short-grid irregular clocks fully covered",short_clocks,
          "missed labels",short_miss,"missed red",red_miss,"extended misses",long_miss)


if __name__=="__main__":
    main()
