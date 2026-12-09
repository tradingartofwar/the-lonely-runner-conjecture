"""Independently score the committed forecasts using the repository interval checker."""
import csv
import sys
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import ceil, floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import feasible_intervals, circular_distance, exact_maximum
from challenge import all_fastest_hits

D = Q(1,17)
OFFSETS = {"boundary": D, "quarter": Q(1,4)}


def read(name):
    with (HERE/name).open() as stream:
        return list(csv.DictReader(stream))


def write(name, records):
    with (HERE/name).open("w", newline="") as stream:
        wr = csv.DictWriter(stream, records[0], lineterminator="\n")
        wr.writeheader()
        wr.writerows(records)


def magnitudes(core, observer):
    return tuple(sorted({abs(x-observer) for x in core if x!=observer}))


def candidates(m, offset):
    ks = list(range(8)) + [floor(Q(2*i+1,32)*m) for i in range(8)]
    return list(dict.fromkeys(t for k in ks for t in ((k+offset)/m,(k-offset)/m)
                              if 0 < t <= Q(1,2)))


def window_at(windows, t):
    index = bisect_right(windows, (t,Q(2))) - 1
    if index >= 0 and t <= windows[index][1]:
        return windows[index]
    return None


def strictly_inside_block(window, w):
    a,b = window
    # The integer k witnessing blockage must lie strictly between these bounds.
    return floor(w*b-D)+1 < w*a+D


def rebuild(windows, m, offset):
    options = list(dict.fromkeys(win for t in candidates(m,offset)
                                 if (win:=window_at(windows,t)) is not None))
    ordered = sorted(options, key=lambda ab: (ab[0]-ab[1], ab[0]))
    if not ordered or ordered[0][0]==ordered[0][1]:
        return [], [], None
    a,b = ordered[0]
    tail = ceil(2*D/(b-a))
    if tail>2500:
        return [], [], tail
    remaining = [w for w in range(1,tail) if strictly_inside_block((a,b),w)]
    if not remaining:
        return [(a,b)], [], tail
    for win in options:
        if not any(strictly_inside_block(win,w) for w in remaining):
            return [(a,b),win], remaining, tail
    return [],remaining,tail


def clearance(speeds,t):
    return min(circular_distance(s*t) for s in speeds)


def peak(speeds):
    # At a positive maximum, increasing and decreasing branches meet, or a
    # single runner reaches its antipode. Thus the possible denominators divide
    # a+b with a,b in speeds, including a=b. Work on a half period by reflection.
    denominators = {a+b for a in speeds for b in speeds if a<=b}
    best, time = Q(0), Q(0)
    for q in sorted(denominators):
        bound = ceil(best*q)
        for p in range(1,q//2+1):
            least = q
            for s in speeds:
                phase = (s*p) % q
                least = min(least, phase, q-phase)
                if least < bound:
                    break
            if least >= bound:
                d = Q(least,q)
                if d>best or (d==best and Q(p,q)<time):
                    best, time = d, Q(p,q)
                    bound = ceil(best*q)
    # A strictly larger value would put a nonempty open interval at this level.
    maximizers = feasible_intervals(speeds, best)
    assert all(a==b for a,b in maximizers) and maximizers[0][0]==time
    return best,time


def verify_families():
    data = read("families.csv")
    cores = {r["case"]: tuple(map(int,r["core"].split())) for r in data}
    assert len(cores)==len(set(cores.values()))==50
    for c,core in cores.items():
        if c.startswith("divisors"):
            assert all(any(s%q==0 for s in core[1:]) for q in range(2,35))
    @cache
    def core_windows(case,v):
        return feasible_intervals(magnitudes(cores[case],v),D)
    old_scores = Counter()
    roles = read("old-roles.csv")
    assert len({(r["case"],r["method"],r["observer"]) for r in roles})==len(roles)==1600
    for r in roles:
        case,method,v = r["case"],r["method"],int(r["observer"])
        assert v in cores[case] and method in OFFSETS
        m = max(magnitudes(cores[case],v))
        menu, exceptions, tail = rebuild(core_windows(case,v),m,OFFSETS[method])
        assert menu==[tuple(map(Q,ab.split(","))) for ab in r["windows"].split()]
        assert exceptions==list(map(int,r["exceptions"].split()))
        assert tail==(int(r["tail"]) if r["tail"] else None)
        old_scores[case,method] += bool(menu)
    new_scores, checked = {}, 0
    new_rows = read("new-roles.csv")
    for r in new_rows:
        case,method = r["case"],r["method"]
        core = cores[case]
        legal = [v for v in range(-core[-1], 2*core[-1]+1)
                 if -core[-1]<15*v<16*core[-1] and v not in core]
        times = r["times_in_increasing_legal_speed_order"].split()
        assert len(times)==len(legal)
        hits = 0
        for v, raw in zip(legal,times):
            speeds = magnitudes(core,v)
            # Independently form every proposed clock; the first valid one must match.
            expected = None
            for t in candidates(speeds[-1],OFFSETS[method]):
                a,b = t.as_integer_ratio()
                # Both directed arc lengths must be at least 1/17 of a lap.
                residues = (s*a % b for s in speeds)
                if all(b <= 17*r <= 16*b for r in residues):
                    expected = t
                    break
            assert (Q(raw) if raw!="-" else None)==expected
            if expected is None:
                assert core_windows(case,v), (case,v,"empty full-period answer")
            else:
                assert clearance(speeds,expected)>=D
                hits += 1
        new_scores[case,method] = hits,len(legal)
        checked += len(legal)
    assert len(new_scores)==100
    for r in data:
        key = r["case"],r["method"]
        old = old_scores[key]
        hits,n = new_scores[key]
        assert (old,hits,n,int(old==16 and hits==n))==tuple(map(int,
               [r["old"],r["new"],r["near"],r["complete"]]))
    print("Verified old roles",len(roles),"and finite newcomer forecasts",checked,flush=True)
    return cores


def verify_single(cores):
    answers = []
    for row in read("stationary.csv"):
        case,w = row["case"],int(row["added"])
        core = cores[case]
        assert w==next(x for x in range(1,core[-1]+2) if x not in core)
        s = magnitudes((*core,w),0)
        windows = feasible_intervals(s,D)
        assert windows
        value,at = peak(s)
        for method,offset in OFFSETS.items():
            first = next((t for t in candidates(max(s),offset) if window_at(windows,t)),None)
            assert first==(Q(row[method]) if row[method] else None)
        short = next((t for q in range(2,35) for a in range(1,q//2+1)
                      if (t:=Q(a,q)).denominator==q and window_at(windows,t)),None)
        assert short==(Q(row["grid34"]) if row["grid34"] else None)
        answers.append(dict(**row, first=windows[0][0], first_end=windows[0][1], peak=value,
                            first_peak=at, components=len(windows)))
    write("exact-stationary.csv",answers)


def verify_challenge():
    details, counts = [], Counter()
    @cache
    def other_windows(s):
        return feasible_intervals(s,D)
    for s in combinations(range(1,21),16):
        ws = feasible_intervals(s,D)
        assert ws
        # At threshold a runner of nonzero speed crosses the level, hence can
        # only touch a feasible component at an endpoint (singletons included).
        active = any(circular_distance(s[-1]*t)==D for win in ws for t in win)
        assert active == (next(all_fastest_hits(s),None) is not None)
        if active:
            counts["active"] += 1
            continue
        old = other_windows(s[:-1])
        removed = sorted(set(old)-set(ws))
        assert set(ws).issubset(old)
        group = "erases" if removed else "redundant"
        counts[group] += 1
        details.append(dict(speeds=" ".join(map(str,s)), status=group, surviving=len(ws),
                            erased=" ".join(f"{a},{b}" for a,b in removed)))
    write("dense-misses.csv",details)
    print("Dense census",counts,flush=True)
    veto = next(row for row in details if row["status"]=="erases")
    s = tuple(map(int, veto["speeds"].split()))
    print("First veto",veto,flush=True)
    for ds in (s,s[:-1]):
        best,t = peak(ds)
        assert exact_maximum(ds).value==best
        print("Peak",ds[-1],best,"at",t,flush=True)


if __name__ == "__main__":
    verify_single(verify_families())
    verify_challenge()
