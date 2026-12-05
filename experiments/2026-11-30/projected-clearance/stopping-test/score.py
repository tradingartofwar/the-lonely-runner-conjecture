"""Independent time-domain answers and checks of the local integer optimization."""
import csv
import sys
from fractions import Fraction as Q
from functools import cache
from math import floor
from pathlib import Path
from panel import panels
from forecast import write
from ranked import HERE, THRESHOLD, Work, build, restore

sys.path.insert(0,str(HERE.parents[3]))
from lonely_runner.checker import exact_maximum, feasible_intervals, circular_distance


def read(name):
    with (HERE/name).open() as stream:
        return list(csv.DictReader(stream))


def time_status(speeds):
    windows = feasible_intervals(speeds,THRESHOLD)
    if any(a<b for a,b in windows):
        return "EXCEEDS"
    return "EQUALS" if windows else "BELOW"


def lean_clock(speeds, goal):
    """Every positive maximum is at an opposite-slope tie or at an antipode."""
    denoms = sorted({a+b for i,a in enumerate(speeds) for b in speeds[i:]})
    probes = 0
    best_p,best_q = -1,1
    for q in denoms:
        for p in range(1,q//2+1):
            probes += 1
            val = q
            for s in speeds:
                residue = s*p%q
                val = min(val,residue,q-residue)
                if goal=="strict" and 8*val<q:
                    break
                if goal=="peak" and val*best_q<=best_p*q:
                    break
            if goal=="strict" and 8*val>q:
                return "EXCEEDS",probes
            # In strict mode a rejected time below the threshold can be
            # overestimated by early exit, but cannot register as equality.
            if val*best_q>best_p*q:
                best_p,best_q = val,q
    if goal=="strict":
        return ("EQUALS" if 8*best_p==best_q else "BELOW"),probes
    return Q(best_p,best_q),probes


def clock_depth(speeds, label):
    # Direct extrema of increasing and decreasing branches inside a lap pattern.
    latest = Q(1,2)
    for i,s in enumerate(speeds):
        for j,v in enumerate(speeds):
            latest = min(latest,Q(s*(label[j]+1)-v*label[i],s+v))
    return latest


@cache
def check_base(base):
    expected = set()
    for a,b in feasible_intervals(base,THRESHOLD):
        label = tuple(floor(s*(a+b)/2) for s in base)
        reflected = tuple(v-1-j for v,j in zip(base,label))
        expected.add(min(label,reflected))
    ranked = build(base,Work())
    assert set(k for k,_ in ranked)==expected
    assert all(value==clock_depth(base,k) for k,value in ranked)
    return ranked


def score():
    predictions = {r["case"]:r for r in read("predictions.csv")}
    races = panels()
    answers = {}
    audits = []
    for race in races:
        s = race.speeds
        maximum = exact_maximum(s)
        d = maximum.value
        t = maximum.times[0]
        assert feasible_intervals(s,d)==tuple((u,u) for u in maximum.times)
        assert min(circular_distance(v*t) for v in s)==d
        status = "EXCEEDS" if d>THRESHOLD else ("EQUALS" if d==THRESHOLD else "BELOW")
        assert time_status(s)==lean_clock(s,"strict")[0]==status
        assert lean_clock(s,"peak")[0]==d
        p = predictions[race.name]
        assert p["full_status"]==status and Q(p["full_peak"])==d
        for budget in ("one","four"):
            assert p[budget+"_status"] in (status,"UNRESOLVED")
            if p[budget+"_peak"]:
                assert Q(p[budget+"_peak"])==d
        assert int(p["four_work"])<=12000
        # Directly refute any missed whole lap in the two-neighbor rule by
        # scanning *every* legal restored label on every eligible base slice.
        columns = check_base(race.base)
        work = Work()
        added = race.added
        labels_checked = 0
        for k,c in columns:
            got,j,count = restore(race.base,(k,c),added,work)
            assert count<=2
            def at(lap):
                numerator_bounds = ((min(v*(lap+1)-added*h,added*(h+1)-v*lap),v+added)
                                    for v,h in zip(race.base,k))
                return min(c,*(Q(a,b) for a,b in numerator_bounds))
            assert at(j)==got==max(map(at,range(added)))
            labels_checked += added
        answers[race.name] = (d,t)
        audits.append(dict(case=race.name,panel=race.panel,status=status,peak=d,first_peak=t,
                           all_peak_times=" ".join(map(str,maximum.times)),
                           limiting_speeds=" ".join(str(v) for v in s if circular_distance(v*t)==d),
                           affine_candidates=maximum.candidate_count,all_laps_audited=labels_checked))
    write("exact-answers.csv",audits)
    scored = []
    for p in read("edit-predictions.csv"):
        key = p["pair"]
        a,ta = answers[key+"a"]
        b,tb = answers[key+"b"]
        direction = "tie" if a==b else ("a>b" if a>b else "b>a")
        assert p["call"] in (direction,"abstain")
        scored.append(dict(pair=key,panel=p["panel"],call=p["call"],actual=direction,
                           peak_a=a,peak_b=b,first_peak_a=ta,first_peak_b=tb))
    write("edit-scores.csv",scored)
    print("Full race and interval checks:",len(audits),"edit comparisons:",len(scored),
          "restored lap labels audited:",sum(r["all_laps_audited"] for r in audits))


if __name__=="__main__":
    score()
