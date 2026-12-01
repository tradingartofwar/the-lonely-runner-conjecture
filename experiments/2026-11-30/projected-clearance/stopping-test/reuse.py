"""Post-score batch timings for exact peaks on reusable ordinary six-speed cores."""
from fractions import Fraction as Q
from itertools import count, islice
from statistics import median
from time import perf_counter_ns

from forecast import write
from panel import panels
from ranked import THRESHOLD, Work, build, restore, depth, pair_depth
from score import lean_clock, feasible_intervals


def geometry_batch(base, additions):
    work = Work()
    columns = build(base,work)
    results = []
    for s in additions:
        best = Q(-1)
        for col in columns:
            if best>=THRESHOLD and col[1]<=best:
                break
            best = max(best,restore(base,col,s,work)[0])
        assert best>=THRESHOLD
        results.append(best)
    return results


def clock_batch(base, additions):
    # Reuse the six-runner peak AND every maximizing clock. If every peak is
    # blocked, fall back to the direct full-race peak calculation.
    best_p,best_q = -1,1
    maximizers = set()
    denoms = sorted({a+b for i,a in enumerate(base) for b in base[i:]})
    for q in denoms:
        for p in range(1,q//2+1):
            val = q
            for s in base:
                r = s*p%q
                val = min(val,r,q-r)
                if val*best_q<best_p*q:
                    break
            if val*best_q<best_p*q:
                continue
            if val*best_q>best_p*q:
                best_p,best_q = val,q
                maximizers.clear()
            maximizers.add(Q(p,q))
    level = Q(best_p,best_q)
    results = []
    for s in additions:
        if any(min(s*t%1,-s*t%1)>=level for t in maximizers):
            results.append(level)
        else:
            results.append(lean_clock(tuple(sorted((*base,s))),"peak")[0])
    return results


def direct_batch(base, additions):
    return [lean_clock(tuple(sorted((*base,s))),"peak")[0] for s in additions]


def interval_batch(base, additions):
    """Give a clock-based window search the same ranking and two-lap insight."""
    windows = []
    for a,b in feasible_intervals(base,THRESHOLD):
        mid = (a+b)/2
        if mid>Q(1,2):
            continue
        k = tuple(int(v*mid) for v in base)
        cap = depth(base,k)
        at = max((j+cap)/v for j,v in zip(k,base))
        windows.append((cap,at,k))
    windows.sort(key=lambda row:(-row[0],row[2]))
    results = []
    for s in additions:
        best = Q(-1)
        for cap,at,k in windows:
            if best>=THRESHOLD and cap<=best:
                break
            phase = (s*at)%1
            if min(phase,1-phase)>=cap:
                best = cap
                break
            # At the base maximum the newcomer is near meeting m. The
            # adjacent lap patterns are m-1 and m.
            m = int(s*at+Q(1,2))
            for j in (m-1,m):
                if 0<=j<s:
                    best = max(best,min(cap,*(pair_depth(v,h,s,j) for v,h in zip(base,k))))
        assert best>=THRESHOLD
        results.append(best)
    return results


def run():
    rows = []
    for index,r in enumerate(x for x in panels() if x.panel=="edits" and x.name.endswith("a")):
        eligible = list(islice((w for w in count(r.added) if w not in r.base),16))
        for size in (1,2,4,8,16):
            batch = eligible[:size]
            methods = [geometry_batch,clock_batch,direct_batch,interval_batch]
            answers = {}
            times = {fn.__name__:[] for fn in methods}
            for rep in range(5):
                shift = (rep+index)%len(methods)
                for fn in methods[shift:]+methods[:shift]:
                    start = perf_counter_ns()
                    values = fn(r.base,batch)
                    times[fn.__name__].append(perf_counter_ns()-start)
                    answers[fn.__name__] = values
            assert all(values==answers["geometry_batch"] for values in answers.values())
            rows.append(dict(core=r.name[:-1],size=size,
                             **{k:int(median(v)) for k,v in times.items()}))
    write("batch-ns.csv",rows)


if __name__=="__main__":
    run()
