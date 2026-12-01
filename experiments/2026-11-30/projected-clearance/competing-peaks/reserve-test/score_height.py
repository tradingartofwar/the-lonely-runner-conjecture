"""Check both rounds at the exact peak, including isolated equality contacts."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor
import numpy as np
from score import D, circular_distance, feasible_intervals, label, nums
from score import packed, read, write


@lru_cache(maxsize=32768)
def old_windows(base,d):
    return feasible_intervals(base,d)


def height_peak(base,s):
    # For each possible opposite-slope tie denominator, evaluate the distances
    # at every numerator using integer residues. Products here are < 2**31.
    ds = (*base,s)
    p,q = 0,1
    for b in {v+w for i,v in enumerate(ds) for w in ds[i:]}:
        a = np.arange(1,b//2+1,dtype=np.int64)
        if len(a)==0:
            continue
        d = a*ds[0]%b
        d = np.minimum(d,b-d)
        for v in ds[1:]:
            residue = a*v%b
            d = np.minimum(d,np.minimum(residue,b-residue))
        numerator = int(d.max())
        if numerator*q>p*b:
            p,q = numerator,b
    return Q(p,q)


def at_height(base,s,d):
    # A seven-runner interval intersects added lap j iff j lies between
    # s*a+d-1 and s*b-d. Enumerate only those laps, including equal endpoints.
    result = []
    for a,b in old_windows(base,d):
        for j in range(ceil(s*a+d-1),floor(s*b-d)+1):
            l,u = max(a,(j+d)/s),min(b,(j+1-d)/s)
            assert l<=u
            result.append((l,u))
    return result


def score_height():
    initial = {(r["case"], int(r["s"])):r for r in read("checked.csv")}
    all_calls = read("height-predictions.csv")
    cs = read("cores.csv")+read("height-cores.csv")
    ps = read("patterns.csv")+read("height-patterns.csv")
    summary,checked = [],[]
    for c in cs:
        name = c["case"]
        base = nums(c["base"])
        patterns = [p for p in ps if p["case"]==name]
        index = {nums(p["label"]):int(p["pattern"]) for p in patterns}
        assert set(index)=={label(base,(a+b)/2) for a,b in old_windows(base,D)}
        R = Q(c["R"])
        top_bands = [(a,b) for a,b in old_windows(base,R) if (a+b)/2<=Q(1,2)
                     and index[label(base,(a+b)/2)]<2]
        assert len(top_bands)==2
        assert all(a==b or index[label(base,(a+b)/2)]<2 for a,b in old_windows(base,R))
        cutoff = ceil(2*R/max(b-a for a,b in top_bands))
        assert cutoff==int(c["tail"])
        # Independent distance-to-nearest-meeting version of the danger set.
        E = [s for s in range(1,cutoff) if s not in base and
             all(circular_distance(s*(a+b)/2)+s*(b-a)/2<R for a,b in top_bands)]
        assert tuple(E)==nums(c["E"])
        group = [r for r in all_calls if r["case"]==name]
        assert [int(r["s"]) for r in group]==E
        necessary,coarse,fine = set(),set(),set()
        for call in group:
            s = int(call["s"])
            peak = height_peak(base,s)
            windows = at_height(base,s,peak)
            assert peak>=D and windows and all(a==b for a,b in windows)
            times = [a for a,b in windows if a<=Q(1,2)]
            winners = {index[label(base,t)] for t in times}
            if len(winners)==1 and min(winners)>=2:
                necessary.update(winners)
            if call["coarse"]:
                assert winners=={int(call["coarse"])}
                coarse.update(winners)
            if call["exact_height"]:
                assert winners=={int(call["exact_height"])}
                fine.update(winners)
            if (name,s) in initial:
                ref = initial[(name,s)]
                assert (peak,winners,call["coarse"])==(Q(ref["peak"]),set(nums(ref["winners"])),ref["forced"])
            # Directly audit the closed competitor intervals at the forecast
            # height for every attempted certificate, including abstentions.
            d = Q(call["height"])
            i = int(call["candidate"])
            t0 = Q(patterns[i]["clock"])
            assert min(circular_distance(v*t0) for v in (*base,s))==d
            if i>=2 and d>D:
                viable = {index[label(base,(a+b)/2)] for a,b in at_height(base,s,d)}
                assert i in viable and viable-{i}==set(nums(call["surviving_rivals"]))
            checked.append(dict(case=name,s=s,peak=peak,first_time=times[0],
                                winners=packed(sorted(winners)),coarse=call["coarse"],
                                exact_height=call["exact_height"]))
        assert coarse<=fine<=necessary
        summary.append(dict(case=name,exceptions=len(E),necessary=packed(sorted(necessary)),
                            coarse=packed(sorted(coarse)),exact_height=packed(sorted(fine))))
        print(name,len(E),len(necessary),len(coarse),len(fine),flush=True)
    write("height-checked.csv",checked)
    write("height-summary.csv",summary)


if __name__=="__main__":
    score_height()
