"""Independent time-domain scoring of already committed geometric forecasts."""
import csv
import sys
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[4]))
from lonely_runner.checker import circular_distance, feasible_intervals
D = Q(1,8)


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


def write(name,rows):
    with (HERE/name).open("w",newline="") as f:
        writer = csv.DictWriter(f,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def nums(s):
    return tuple(map(int,s.split()))


def packed(seq):
    return " ".join(map(str,seq))


def label(base,t):
    k = tuple(floor(v*t) for v in base)
    return min(k,tuple(v-1-j for v,j in zip(base,k)))


def exact_peak(speeds):
    # At a positive maximum opposing slopes meet, or one runner is at an
    # antipode. Both give a denominator dividing a+b, allowing a=b.
    best,den = 0,1
    denominators = sorted({v+w for i,v in enumerate(speeds) for w in speeds[i:]})
    for q in denominators:
        for p in range(1,q//2+1):
            least = q
            for v in speeds:
                r = p*v%q
                least = min(least,r,q-r)
                if least*den<=best*q:
                    break
            if least*den>best*q:
                best,den = least,q
    return Q(best,den)


def min_cover(edges):
    reduced = {frozenset(e) for e in edges}
    reduced = tuple(sorted((e for e in reduced if not any(t<e for t in reduced)),
                           key=lambda e:(len(e),tuple(sorted(e)))))
    @lru_cache(None)
    def search(todo):
        if not todo:
            return ()
        best = None
        for i in sorted(todo[0]):
            chosen = (i,*search(tuple(e for e in todo if i not in e)))
            if best is None or (len(chosen),chosen)<(len(best),best):
                best = chosen
        return best
    return tuple(sorted(search(reduced)))


def score():
    cores,patterns,calls = read("cores.csv"),read("patterns.csv"),read("predictions.csv")
    checked,summary = [],[]
    for c in cores:
        name,base = c["case"],nums(c["base"])
        cols = [p for p in patterns if p["case"]==name]
        P = {nums(p["label"]):int(p["pattern"]) for p in cols}
        base_windows = feasible_intervals(base,D)
        base_patterns = {label(base,(a+b)/2) for a,b in base_windows}
        assert base_patterns==set(P)
        top = Q(c["ceiling"])
        assert exact_peak(base)==top
        R = Q(c["R"])
        # Independent threshold sweep: use the whole core-safe set and identify
        # intervals by their lap patterns, rather than recomputing pair bounds.
        bands = {}
        for a,b in feasible_intervals(base,R):
            if (a+b)/2>Q(1,2):
                continue
            i = P[label(base,(a+b)/2)]
            if i in (0,1):
                bands[i] = (a,b)
            else:
                assert a==b
        cutoff = ceil(2*R/max(b-a for a,b in bands.values()))
        assert cutoff==int(c["tail"]) and len(bands)==2
        def blanket(s,a,b):
            return circular_distance(s*(a+b)/2)+s*(b-a)/2<R
        E = [s for s in range(1,cutoff) if s not in base and
             all(blanket(s,a,b) for a,b in bands.values())]
        assert tuple(E)==nums(c["E"])
        group = [r for r in calls if r["case"]==name]
        assert [int(r["s"]) for r in group]==E
        greedy,baseline = nums(c["greedy"]),nums(c["baseline"])
        edges,forced,unique = [],set(),set()
        for r in group:
            s = int(r["s"])
            ds = (*base,s)
            peak = exact_peak(ds)
            windows = feasible_intervals(ds,peak)
            assert peak>=D and windows and all(a==b for a,b in windows)
            times = [a for a,b in windows if a<=Q(1,2)]
            winners = {P[label(base,t)] for t in times}
            need = winners.isdisjoint((0,1))
            if need:
                edges.append(winners)
            if need and len(winners)==1:
                unique.update(winners)
            if r["forced"]:
                i = int(r["forced"])
                assert winners=={i}
                forced.add(i)
            data = dict(case=name,s=s,peak=peak,first_time=times[0],winners=packed(sorted(winners)),
                        needs_reserve=int(need),forced=r["forced"])
            for k in (1,2,3):
                for method,order in (("ranked",baseline),("greedy",greedy)):
                    data[method+str(k)] = int(bool(winners&{0,1,*order[:k]}))
            checked.append(data)
        oracle = min_cover(edges)
        assert all(set(oracle)&e for e in edges)
        stats = dict(case=name,exceptions=len(E),need=len(edges),necessary=packed(sorted(unique)),
                     certified=packed(sorted(forced)),oracle=packed(oracle))
        for k in (1,2,3):
            for method,order in (("ranked",baseline),("greedy",greedy)):
                stats[method+str(k)] = sum(bool(set(order[:k])&e) for e in edges)
        summary.append(stats)
    write("checked.csv",checked)
    write("summary.csv",summary)
    fresh = [r for r in summary if r["case"].startswith("fresh")]
    print("Exceptional/need",sum(r["exceptions"] for r in fresh),sum(r["need"] for r in fresh))
    for k in (1,2,3):
        print("Budget",k,[(m,sum(r[m+str(k)] for r in fresh),
              sum(r[m+str(k)]==r["need"] for r in fresh)) for m in ("ranked","greedy")])
    print("Certified/indispensable",sum(len(nums(r["certified"])) for r in fresh),
          sum(len(nums(r["necessary"])) for r in fresh))


if __name__=="__main__":
    score()
