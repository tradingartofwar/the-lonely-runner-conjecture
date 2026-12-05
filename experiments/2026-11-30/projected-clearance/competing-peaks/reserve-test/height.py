"""At a demonstrated height, can any other fixed lap pattern still work?"""
from fractions import Fraction as Q
from random import Random
from predict import (CONTROLS, D, all_patterns, band, construct, distance, fits,
                     inspect, pack, upper, write)


def new_panel():
    rng = Random(813402)
    result = []
    seen = set()
    for count in range(1,30001):
        base = (1,*sorted(rng.sample(range(2,121),5)))
        if base[-1]<=90 or base in seen:
            continue
        seen.add(base)
        core = inspect(base)
        if core is None or core.openings[0].limiters==core.openings[1].limiters or not all_patterns(core):
            continue
        data = construct(base)
        if data[1]<=D or not data[3]:
            continue
        result.append((f"height-{len(result)+1:02}",base,data))
        if len(result)==16:
            break
    return result,count


def predict_height():
    from score import read,nums
    prior = [(c["case"],nums(c["base"]),construct(nums(c["base"]))) for c in read("cores.csv")]
    fresh,draws = new_panel()
    print(len(fresh),"new cores from",draws,"draws",flush=True)
    cores,labels,calls = [],[],[]
    for name,base,(patterns,R,tail,E) in prior+fresh:
        if name.startswith("height"):
            cores.append(dict(case=name,base=pack(base),ceiling=patterns[0].height,R=R,
                              tail=tail,E=pack(E),draws=draws))
            for i,p in enumerate(patterns):
                labels.append(dict(case=name,pattern=i,label=pack(p.label),
                                   height=p.height,clock=p.time))
        for s in E:
            lower = [min(p.height,distance(s*p.time)) for p in patterns]
            i = max(range(len(patterns)),key=lower.__getitem__)
            d = lower[i]
            opponents = [q for q,p in enumerate(patterns) if q!=i and p.height>=d]
            coarse,fine = None,None
            rivals = []
            if i>=2 and d>D:
                if all(upper(patterns[q],s)<d for q in opponents):
                    coarse = i
                for q in opponents:
                    if fits(band(base,patterns[q].label,d),s,d):
                        rivals.append(q)
                if not rivals:
                    fine = i
            assert coarse is None or coarse==fine
            calls.append(dict(case=name,s=s,candidate=i,height=d,coarse=coarse,
                              exact_height=fine,surviving_rivals=pack(rivals)))
    write("height-cores.csv",cores)
    write("height-patterns.csv",labels)
    write("height-predictions.csv",calls)


if __name__=="__main__":
    predict_height()
