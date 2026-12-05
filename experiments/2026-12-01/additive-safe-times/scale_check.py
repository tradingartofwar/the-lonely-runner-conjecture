"""Check the four-runner formula and compare two five-runner sumset targets."""
import csv
from itertools import combinations
from math import gcd, lcm
from stress import intersect
from sumsets import HERE, add, antipode, origin, width, Q, feasible_intervals


def twice(core, n):
    period = n*lcm(*core)
    safe = [(0,period)]
    for v in core:
        unit = period//(n*v)
        windows = [((n*i+1)*unit,(n*i+n-1)*unit) for i in range(v)]
        safe = intersect(safe,windows)
    return period, add(safe,safe,period)


def hits_sharp(pieces, period, v, n, m):
    # The lifted phase interval must contain a point of [j+m/n,j+1-m/n].
    den = n*period
    for a,b in pieces:
        lower = n*v*a-(n-m)*period
        upper = n*v*b-m*period
        if -((-lower)//den) <= upper//den:
            return True
    return False


def test_four():
    mismatches = 0
    pairs = 0
    exact_misses = 0
    for a,b in combinations(range(1,97),2):
        period,sums = twice((a,b),4)
        step = width(sums,period)
        cutoff = (period+step-1)//step
        found = {w for w in range(1,cutoff) if antipode(sums,period,w) is None}
        d = gcd(a,b)
        predicted = {w for w in range(1,d+1) if d%w==0 and (d//w)%2==1
                     and a==d and (b//d)%4==0}
        mismatches += int(found != predicted)
        exact_misses += len(found)
        pairs += 1
    assert mismatches==0
    return pairs,exact_misses


def test_five():
    exceptions = []
    cores = old_failed = sharp_failed = pair_count = 0
    for core in combinations(range(1,49),3):
        if gcd(*core)>1:
            continue
        cores += 1
        period,sums = twice(core,5)
        longest = width(sums,period)
        cutoff = (period+longest-1)//longest
        old = [w for w in range(1,cutoff) if w not in core and antipode(sums,period,w) is None]
        if not old:
            continue
        old_failed += 1
        new = [w for w in old if not hits_sharp(sums,period,w,5,2)]
        sharp_failed += bool(new)
        pair_count += len(new)
        for w in old:
            exceptions.append((" ".join(map(str,core)),w,int(w not in new)))
    with (HERE/"five-scale-exceptions.csv").open("w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("primitive_core","missed_half_lap_speed","reaches_two_fifths"))
        writer.writerows(exceptions)
    return cores,old_failed,sharp_failed,pair_count


if __name__=="__main__":
    for n,core in ((4,(3,12)),(4,(7,28)),(4,(5,17)),(5,(1,3,5))):
        p,old = origin(core,n)
        assert twice(core,n)==(p,add(old,old,p))
    assert any(a<=Q(11,20)<=b for a,b in feasible_intervals((1,3,4,5),Q(1,5)))
    print("four-runner pairs and predicted misses",test_four(),flush=True)
    print("five-runner cores, half-lap failures, sharp failures and sharp missed speeds",
          test_five(),flush=True)
