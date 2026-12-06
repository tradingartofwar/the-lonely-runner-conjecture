"""Frozen follow-up. Repair only speeds that can blanket a single core-only window."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, gcd
from random import Random
from predict import Anchor, D, added_observer, choose, distance, near_additions, packed, radii, relative, write

P = (0,11,13,16,17,20,28,38,39,42,43,52,56,60,63,70)


def draws():
    yield "previous P",P
    rng=Random(170234)
    seen=set()
    while len(seen)<32:
        s=(0,*sorted(rng.sample(range(1,97),15)))
        if s not in seen:
            seen.add(s)
            yield "fresh",s


def repair(speeds):
    options=[]
    for q in range(2,35):
        nums=[a for a in range(1,q//2+1) if gcd(a,q)==1]
        hs=map(min,zip(*(radii(s,q) for s in speeds)))
        options.extend(Anchor(F(a,q),h) for a,h in zip(nums,hs) if h>=0)
    leader=max(options,key=lambda a:(a.radius,-a.time),default=None)
    if leader is None or leader.radius<=0:
        return (),[],None
    tail=ceil(D/leader.radius)
    if tail>2500:
        return (),[],tail
    def fits(w, a):
        return distance(w*a.time)+w*a.radius < D
    exceptions=[w for w in range(1,tail) if fits(w,leader)]
    if not exceptions:
        return (leader,),exceptions,tail
    for a in options:
        if all(not fits(w,a) for w in exceptions):
            return (leader,a),exceptions,tail
    return (),exceptions,tail


def repair_time(menu,w):
    for a in menu:
        z=w*a.time%1
        d=min(z,1-z)
        if d>=D:
            return a.time
        step=(D-d)/w
        if step<=a.radius:
            return a.time+step if z<=F(1,2) else a.time-step
    raise ValueError("menu does not cover this speed")


def run():
    rows, cores, finite=[],[],[]
    for panel,core in draws():
        codes=[]
        for v in core:
            s=relative(core,v)
            menu,exceptions,tail=repair(s)
            codes.append("ASP"[len(menu)])
            rows.append(dict(panel=panel,core=packed(core),observer=v,original="ASP"[len(choose(s))],
                             revised=codes[-1],anchors=packed(c.time for c in menu),
                             radii=packed(c.radius for c in menu),tail=tail,residual=packed(exceptions)))
        misses=[]
        for w in near_additions(core):
            t=added_observer(core,w)
            if t is None:
                misses.append(w)
            finite.append(dict(panel=panel,core=packed(core),new_observer=w,time=t))
        oldcodes="".join("ASP"[len(choose(relative(core,v)))] for v in core)
        cores.append(dict(panel=panel,core=packed(core),original=oldcodes,revised="".join(codes),
                          new_role_misses=packed(misses),all_old=int("A" not in oldcodes and not misses),
                          all_new=int("A" not in codes and not misses)))
    write("repair-menus.csv",rows)
    write("repair-cores.csv",cores)
    write("repair-added.csv",finite)
    for panel in ("previous P","fresh"):
        print(panel,[(k,Counter(r[k] for r in rows if r["panel"]==panel)) for k in ("original","revised")],
              [(k,sum(r[k] for r in cores if r["panel"]==panel)) for k in ("all_old","all_new")])
    print("P at zero:",rows[0])
    print("first all-role fresh core",next((r for r in cores if r["panel"]=="fresh" and r["all_new"]),None))


if __name__=="__main__":
    run()
