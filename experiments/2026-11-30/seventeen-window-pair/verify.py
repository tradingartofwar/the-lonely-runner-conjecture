"""Verify predictions independently by intersecting exact closed feasible intervals."""
import csv
import sys
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import ceil, floor, gcd, lcm
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from lonely_runner.checker import circular_distance, feasible_intervals, exact_maximum

D=Q(1,17)
GRIDS={q:[Q(a,q) for a in range(1,q//2+1) if gcd(a,q)==1] for q in range(2,35)}


def rows(f):
    with (HERE/f).open() as stream:
        return list(csv.DictReader(stream))


def nums(s):
    return tuple(map(int,s.split()))


def diffs(core,v):
    return tuple(sorted({abs(s-v) for s in core if s!=v}))


def safe(speeds,t):
    return min(circular_distance(v*t) for v in speeds)>=D


@cache
def windows(speeds):
    return feasible_intervals(speeds,D)


@cache
def grid_windows(speeds,limit):
    intervals=windows(speeds)
    options=[]
    for q in range(2,limit+1):
        for t in GRIDS[q]:
            for a,b in intervals:
                if a<=t<=b:
                    options.append((q,t,min(t-a,b-t)))
                    break
    return options


@cache
def small(speeds):
    options=grid_windows(speeds,17)
    best={}
    for q,c,h in options:
        if q not in best or h>best[q][1]:
            best[q]=(c,h)
    for q,(c,h) in best.items():
        if q*h>=D:
            return ((c,h),)
    for a,b in combinations(best,2):
        if lcm(a,b)*max(best[a][1],best[b][1])>=D:
            return best[a],best[b]
    return ()


def blocked(c,h,w):
    # A whole closed interval lies strictly inside the open visit to integer k.
    k=floor(w*(c+h)-D)+1
    return k < w*(c-h)+D


def test_witness(core,v,w,t):
    assert safe(tuple(s-v for s in (*core,w) if s!=v),t),(v,w,t)


def exact_named():
    named=rows("witness-predictions.csv")
    focus=tuple(v for v in range(19) if v not in (7,8,14))
    for w,t in ((7,Q(3,14)),(8,Q(1,7)),(14,Q(5,34)),(28,Q(69,476))):
        named.append(dict(core=" ".join(map(str,focus)),observer=0,added=w,predicted_time=str(t)))
    hard=(0,11,19,23,25,29,31,32,34,48,52,54,60,63,66,84)
    assert not grid_windows(diffs(hard,0),34)
    named.append(dict(core=" ".join(map(str,hard)),observer=0,added=1,predicted_time="abstain"))
    named.append(dict(core=" ".join(map(str,(*range(15),16))),observer=16,added=33,predicted_time="abstain"))
    result=[]
    for row in named:
        core=nums(row["core"])
        v,w=int(row["observer"]),int(row["added"])
        ds=diffs((*core,w),v)
        ws=windows(ds)
        assert ws
        frozen=row["predicted_time"]
        t=Q(frozen) if frozen!="abstain" else ws[0][0]
        assert any(a<=t<=b for a,b in ws)
        test_witness(core,v,w,t)
        result.append(dict(observer=v,added=w,core=row["core"],forecast=frozen,
                           verified_time=t,clearance=min(circular_distance(u*t) for u in ds),
                           first_qualifying_time=ws[0][0],components=len(ws)))
    with (HERE/"checked-witnesses.csv").open("w",newline="") as stream:
        wr=csv.DictWriter(stream,fieldnames=result[0],lineterminator="\n")
        wr.writeheader()
        wr.writerows(result)
    best=exact_maximum(diffs((*focus,14),0))
    assert safe(diffs((*focus,14),0),Q(5,34))
    print("Focus all-grid miss: peak",best.value,"first window",windows(diffs((*focus,14),0))[0])
    assert all(any(s%q==0 for s in (*focus[1:],14)) for q in range(2,18))
    m=[(Q(1,7),Q(2,357)),(Q(3,14),Q(1,714))]
    assert all(7*h<D for _,h in m) and circular_distance(7*(m[1][0]-m[0][0]))==Q(1,2)
    assert blocked(*m[0],7) and blocked(*m[1],14)
    # Robustness to the added runner's starting phase, with core phases fixed.
    components=windows(diffs(focus,0))
    assert len(components)==20
    assert max(b-a for a,b in components)==Q(5,408)<2*D/7
    assert (Q(43,102),Q(59,136)) in components
    assert 11*m[0][1]>=D
    for w in range(2,11):
        assert circular_distance(w*(m[1][0]-m[0][0]))>=2*D
    theta=Q(5,28)
    for c,h in m:
        assert circular_distance(theta-c)+h<D  # W=-1, opposite center phases.
    for w,t in [(5,Q(18,85)),(19,Q(1,12))]:
        transfer=(0,2,3,17,22,25,30,31,34,39,40,53,56,63,68,83)
        assert any(a<=t<=b for a,b in windows(diffs((*transfer,w),0)))
    assert circular_distance(5*Q(18,85))==D
    # Check all 48 allowed speeds together; then every 15-subset inherits both certificates.
    pool=[s for s in range(1,89) if 0<(j:=min(s%7,-s%7)) and s<=34*j-14]
    assert len(pool)==48
    assert any(a<=Q(1,7)-D/14<=Q(1,7)+D/14<=b for a,b in windows(tuple(pool)))
    assert safe(pool,Q(3,14))
    print("Wider-menu challenge",result[-2])


def near(core):
    # All integers strictly between the analytic bounds, except used speeds.
    d=core[-1]
    return [w for w in range(floor(-Q(d,15))+1,ceil(Q(16*d,15))) if w not in core]


@cache
def new_clock(core,w):
    ws=windows(diffs(core,w))
    return next((c for clocks in GRIDS.values() for c in clocks if any(a<=c<=b for a,b in ws)),None)


def verify_panels():
    totals=Counter()
    for row in rows("panels.csv"):
        s=nums(row["core"])
        menus=[small(diffs(s,v)) for v in s]
        codes="".join("ASP"[len(m)] for m in menus)
        assert codes==row["core_roles"]
        misses=[w for w in near(s) if new_clock(s,w) is None] if all(menus) else []
        assert bool(int(row["all_observers"]))==(all(menus) and not misses)
        totals[row["panel"]]+=int(row["all_observers"])
    focus=tuple(v for v in range(19) if v not in (7,8,14))
    for row in rows("focus-core-roles.csv"):
        m=small(diffs(focus,int(row["observer"])))
        assert tuple(x for x,h in m)==tuple(map(Q,row["anchors"].split()))
        assert tuple(h for x,h in m)==tuple(map(Q,row["radii"].split()))
    for row in rows("focus-added-role.csv"):
        w=int(row["observer"])
        assert new_clock(focus,w)==Q(row["predicted_time"])
    print("Panel verified",totals,flush=True)


def verify_repair():
    roles={}
    all_cores=rows("repair-cores.csv")
    for row in rows("repair-menus.csv"):
        s,v=nums(row["core"]),int(row["observer"])
        ds=diffs(s,v)
        candidates=grid_windows(ds,34)
        _,c,h=max(candidates,key=lambda m:(m[2],-m[1]))
        tail=ceil(D/h)
        assert tail==int(row["tail"]) and tail<=2500
        residual=tuple(w for w in range(1,tail) if blocked(c,h,w))
        assert residual==nums(row["residual"])
        pair=[(c,h)]
        if residual:
            second=next(((q,k) for _,q,k in candidates if all(not blocked(q,k,w) for w in residual)),None)
            pair=pair+[second] if second is not None else []
        assert tuple(q for q,k in pair)==tuple(map(Q,row["anchors"].split()))
        assert tuple(k for q,k in pair)==tuple(map(Q,row["radii"].split()))
        assert (row["original"],row["revised"])==("ASP"[len(small(ds))],"ASP"[len(pair)])
        roles[s,v]=row["original"],row["revised"]
    tested={}
    for r in rows("repair-added.csv"):
        core,w=nums(r["core"]),int(r["new_observer"])
        t=new_clock(core,w)
        assert (str(t) if t is not None else "")==r["time"]
        tested[core,w]=t
    for row in all_cores:
        s=nums(row["core"])
        assert all((s,w) in tested for w in near(s))
        codes=["".join(roles[s,v][i] for v in s) for i in range(2)]
        assert codes==[row["original"],row["revised"]]
        for code,field in zip(codes,("all_old","all_new")):
            assert bool(int(row[field]))==("A" not in code and all(tested[s,w] is not None for w in near(s)))
    print("Verified",len(roles),"repair menus and",len(tested),"added-observer forecasts.",flush=True)


if __name__=="__main__":
    exact_named()
    verify_repair()
    verify_panels()
