"""Frozen small-clock certificates for adding any integer speed to a 16-runner core."""
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
D = F(1, 17)


def distance(x):
    y = x % 1
    return min(y, 1-y)


@dataclass(frozen=True)
class Anchor:
    time: F
    radius: F


@cache
def radii(speed, q):
    # Expressions share a denominator. Multiplication by a permutes nonzero residues.
    return tuple(F(17*min(a*speed % q, -a*speed % q)-q, 17*q*speed)
                 for a in range(1, q//2+1) if gcd(a, q) == 1)


@cache
def anchors(speeds):
    result = []
    for q in range(2, 18):
        if any(s % q == 0 for s in speeds):
            continue
        nums = [a for a in range(1, q//2+1) if gcd(a, q) == 1]
        heights = [min(row) for row in zip(*(radii(s, q) for s in speeds))]
        i = heights.index(max(heights))
        result.append(Anchor(F(nums[i], q), heights[i]))
    return tuple(result)


def relative(core, observer):
    return tuple(sorted({abs(v-observer) for v in core if v != observer}))


@cache
def choose(speeds):
    options = anchors(speeds)
    for c in options:
        if c.time.denominator*c.radius >= D:
            return (c,)
    for a, b in combinations(options, 2):
        if lcm(a.time.denominator, b.time.denominator)*max(a.radius,b.radius) >= D:
            return (a,b)
    return ()


def witness(menu, w):
    for c in menu:
        if distance(w*c.time) >= D:
            return c.time
    broad = max(menu, key=lambda c:c.radius)
    return broad.time + D/w


def added_observer(core, w):
    diameter = core[-1]
    if w >= F(16*diameter, 15) or w <= -F(diameter, 15):
        return F(1, abs(2*w-diameter))
    for q in range(2, 35):
        for a in range(1, q//2+1):
            if gcd(a,q)==1 and all(17*min((s-w)*a % q, (w-s)*a % q) >= q for s in core):
                return F(a,q)
    return None


def panels():
    # Sorted by (diameter, core). Wide draws are without repetition.
    for d in range(15,19):
        for interior in combinations(range(1,d),14):
            core=(0,*interior,d)
            yield "calibration" if d==15 else "dense", core
    rng=Random(170230)
    samples=set()
    while len(samples)<64:
        samples.add((0,*sorted(rng.sample(range(1,65),15))))
    for core in sorted(samples, key=lambda s:(s[-1],s)):
        yield "wide", core


def near_additions(core):
    d=core[-1]
    return [w for w in range(-d,2*d+1) if -d < 15*w < 16*d and w not in core]


def write(name, rows):
    with (HERE/name).open("w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def packed(items):
    return " ".join(map(str,items))


def run():
    rows, roles, named = [], Counter(), []
    first = set()
    for panel, core in panels():
        menus=[choose(relative(core,v)) for v in core]
        codes="".join("ASP"[len(menu)] for menu in menus)
        near=near_additions(core)
        missing=[w for w in near if added_observer(core,w) is None] if all(menus) else []
        rows.append(dict(panel=panel,core=packed(core),core_roles=codes,all_observers=int(all(menus) and not missing),
                         added_role_misses=packed(missing) if all(menus) else "unscored"))
        for v,menu,code in zip(core,menus,codes):
            roles[panel,code]+=1
            key=(panel,code)
            if key in first:
                continue
            first.add(key)
            if not menu:
                named.append(dict(panel=panel,kind=code,core=packed(core),observer=v,anchors="",radii="",
                                  added=core[-1]+1,predicted_time="abstain"))
                continue
            common=lcm(*(c.time.denominator for c in menu))
            for w in sorted({common, *(c.time.denominator for c in menu), 3*common}):
                if v+w in core:
                    continue
                named.append(dict(panel=panel,kind=code,core=packed(core),observer=v,
                                  anchors=packed(c.time for c in menu),radii=packed(c.radius for c in menu),
                                  added=v+w,predicted_time=witness(menu,w)))
    write("panels.csv",rows)
    write("witness-predictions.csv",named)
    print("Role counts", dict(sorted(roles.items())))
    print("All-observer families",Counter(r["panel"] for r in rows if r["all_observers"]))
    for r in named:
        print(*r.values())


if __name__=="__main__":
    run()
