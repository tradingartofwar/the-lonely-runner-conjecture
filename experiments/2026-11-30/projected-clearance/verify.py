"""Compare projected lattice points with independent exact interval and peak checks."""
import csv
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from math import floor

from projection import HERE, THRESHOLD, TRAINING, depth, eligible, fresh, section

sys.path.insert(0,str(HERE.parents[2]))
from lonely_runner.checker import check, circular_distance, feasible_intervals


def levels_to_check(depths):
    edges = sorted({THRESHOLD, Q(1,2), *depths})
    return sorted(set(edges) | {(a+b)/2 for a,b in zip(edges,edges[1:])})


def check_race(speeds):
    points = dict(eligible(speeds))
    counts = Counter(points.values())
    # Reconstruct an integer label directly from each qualifying time interval.
    # Every speed stays in the same lap inside a component at positive clearance.
    for d in levels_to_check(counts):
        intervals = feasible_intervals(speeds,d)
        labels = [tuple(floor(s*(a+b)/2) for s in speeds) for a,b in intervals]
        assert len(set(labels))==len(labels)
        assert set(labels)=={k for k,limit in points.items() if limit>=d}
    result = check((0,*speeds),reference=0)
    best = Q(result["maximum"]["separation"])
    assert best==max(counts)
    maximizers = [Q(t) for t in result["maximum"]["times_original"]]
    contacts = [s for s in speeds if circular_distance(s*maximizers[0])==best]
    return points, dict(speeds=speeds, threshold_lattice_points=len(points),
                        strictly_interior=sum(d>THRESHOLD for d in points.values()),
                        lattice_depth_counts={str(d):counts[d] for d in sorted(counts)},
                        best=str(best), maximizing_times=list(map(str,maximizers)),
                        first_component=result["intervals_original"][0],
                        limiting_speeds_at_first_peak=contacts)


def rank_columns(speeds):
    """Post-test diagnosis: rank exact upper bounds with one coordinate removed."""
    common = (1,*speeds[2:])
    representatives = []
    for k,bound in eligible(common):
        reflection = tuple(v-1-j for v,j in zip(common,k,strict=True))
        if k<=reflection:
            representatives.append((k,bound))
    representatives.sort(key=lambda entry:(-entry[1],entry[0]))
    checked, best = [], Q(0)
    for k,bound in representatives:
        if best>=THRESHOLD and bound<=best:
            break
        labels = [(0,j,*k[1:]) for j in range(speeds[1])]
        winner = max(labels,key=lambda z:depth(speeds,z))
        attained = depth(speeds,winner)
        best = max(best,attained)
        checked.append(dict(base_label=k,upper_bound=str(bound),full_label=winner,
                            full_depth=str(attained),
                            threshold_section=[str(v) for v in section(speeds,k,THRESHOLD)]))
    return dict(eligible_base_columns_up_to_reflection=len(representatives),checked=checked,
                proved_peak=str(best) if best>=THRESHOLD else None)


def run():
    frozen = json.loads((HERE/"prediction.json").read_text())
    assert tuple(frozen["speeds"])==fresh()
    records, ledger = {}, []
    for name,speeds in zip(("speed_4","speed_3","fresh"),(*TRAINING,fresh()),strict=True):
        points, record = check_race(speeds)
        records[name] = record
        for k,d in sorted(points.items()):
            ledger.append(dict(race=name,label=" ".join(map(str,k)),depth=str(d)))
    with (HERE/"lattice-points.csv").open("w",newline="") as f:
        wr = csv.DictWriter(f,ledger[0],lineterminator="\n")
        wr.writeheader()
        wr.writerows(ledger)
    actual = "EXCEEDS" if Q(records["fresh"]["best"])>THRESHOLD else "EQUALS"
    records["transfer"] = dict(call=frozen["call"],actual=actual,matched=frozen["call"]==actual)
    records["after_check"] = rank_columns(fresh())
    assert records["after_check"]["proved_peak"]==records["fresh"]["best"]
    assert len(records["after_check"]["checked"])==2
    speeds = fresh()
    center = tuple((v-1)//2 for v in speeds)
    assert depth(speeds,(*center[:-1],center[-1]-1))==Q(13,53)
    remaining_tie = (0,7,8,8,11,26)
    assert depth((1,*speeds[2:]),remaining_tie)==Q(1,4)
    assert max(depth(speeds,(0,j,*remaining_tie[1:])) for j in range(speeds[1]))==Q(9,46)
    # Check the entire planar slice: each supposed extremal affine bound
    # dominates all competitors throughout if it dominates at both ends.
    base_label = (0,1,1,1,2,3)
    for speeds in TRAINING:
        b = speeds[1]
        for d in (THRESHOLD,Q(1,4)):
            assert section(speeds,base_label,d)==(b*(3+d)/13+d-1,b*(3-d)/11-d)
        assert depth((1,*speeds[2:]),base_label)==Q(1,4)
    (HERE/"answers.json").write_text(json.dumps(records,indent=2)+"\n")
    return records


if __name__=="__main__":
    results = run()
    for name in ("speed_4","speed_3","fresh"):
        r = results[name]
        print(name,r["threshold_lattice_points"],r["strictly_interior"],r["best"],r["maximizing_times"])
    print(results["transfer"],results["after_check"])
