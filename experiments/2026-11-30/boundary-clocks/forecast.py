"""Frozen meeting-based search. This module never opens a full-period answer."""
import csv
from fractions import Fraction as Q
from functools import cache
from math import ceil, floor, gcd
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
D = Q(1, 17)
HALF = Q(1, 2)
OFFSETS = {"boundary": D, "quarter": Q(1, 4)}
HARD = (0, 11, 19, 23, 25, 29, 31, 32, 34, 48, 52, 54, 60, 63, 66, 84)


def panels():
    yield "cal-hard", HARD
    yield "cal-consecutive", tuple(range(16))
    seen = {HARD, tuple(range(16))}
    for group, seed in (("ordinary", 170341), ("divisors", 170342)):
        rng = Random(seed)
        count = 0
        while count < 24:
            if group == "ordinary":
                values = rng.sample(range(1, 193), 15)
            else:
                values = [s * rng.randint(1, 192 // s) for s in HARD[1:]]
            core = (0, *sorted(values))
            if len(set(core)) < 16 or core in seen or gcd(*core) != 1 or core[-1] <= 96:
                continue
            seen.add(core)
            count += 1
            yield f"{group}-{count:02}", core


def relative(core, observer):
    return tuple(sorted({abs(s - observer) for s in core if s != observer}))


@cache
def clocks(maximum, offset):
    meetings = [*range(8), *((2*j+1)*maximum//32 for j in range(8))]
    proposals = ((k + signed) / maximum for k in meetings for signed in (offset, -offset))
    return tuple(dict.fromkeys(t for t in proposals if 0 < t <= HALF))


def passes(speeds, t):
    p, q = t.as_integer_ratio()
    for s in speeds:
        residue = s * p % q
        if 17 * min(residue, q - residue) < q:
            return False
    return True


def first(speeds, offset):
    return next((t for t in clocks(speeds[-1], offset) if passes(speeds, t)), None)


def component(speeds, t):
    laps = [(s, floor(s*t)) for s in speeds]
    return (max((k+D)/s for s, k in laps), min((k+1-D)/s for s, k in laps))


def blankets(window, w):
    left, right = window
    center_phase = w * (left + right) / 2 % 1
    return min(center_phase, 1-center_phase) + w*(right-left)/2 < D


def menu(speeds, offset):
    windows = dict.fromkeys(component(speeds, t) for t in clocks(speeds[-1], offset)
                            if passes(speeds, t))
    if not windows:
        return (), (), None
    leader = max(windows, key=lambda x: (x[1]-x[0], -x[0]))
    width = leader[1] - leader[0]
    if not width:
        return (), (), None
    tail = ceil(2*D/width)
    if tail > 2500:
        return (), (), tail
    exceptions = tuple(w for w in range(1, tail) if blankets(leader, w))
    if not exceptions:
        return (leader,), (), tail
    for other in windows:
        if all(not blankets(other, w) for w in exceptions):
            return (leader, other), exceptions, tail
    return (), exceptions, tail


def near(core):
    maximum = core[-1]
    return [w for w in range(floor(-Q(maximum, 15))+1, ceil(Q(16*maximum, 15))) if w not in core]


def write(name, rows):
    with (HERE/name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def pack(values):
    return " ".join(map(str, values))


def run():
    families, roles, newcomers, stationary = [], [], [], []
    for case, core in panels():
        w = next(s for s in range(1, core[-1]+2) if s not in core)
        ds = relative((*core, w), 0)
        single = dict(case=case, added=w)
        for method, offset in OFFSETS.items():
            successes = 0
            for v in core:
                selected, residual, tail = menu(relative(core, v), offset)
                successes += bool(selected)
                roles.append(dict(case=case, method=method, observer=v, windows=pack(
                    f"{a},{b}" for a,b in selected), exceptions=pack(residual), tail=tail))
            times = [first(relative(core, v), offset) for v in near(core)]
            new_successes = sum(t is not None for t in times)
            newcomers.append(dict(case=case, method=method,
                                  times_in_increasing_legal_speed_order=pack(
                                      "-" if t is None else t for t in times)))
            families.append(dict(case=case, core=pack(core), method=method, old=successes,
                                 new=new_successes, near=len(near(core)),
                                 complete=int(successes==16 and new_successes==len(near(core)))))
            single[method] = first(ds, offset)
        single["grid34"] = next((Q(a,q) for q in range(2,35) for a in range(1,q//2+1)
                                 if gcd(a,q)==1 and passes(ds,Q(a,q))), None)
        stationary.append(single)
    write("families.csv", families)
    write("old-roles.csv", roles)
    write("new-roles.csv", newcomers)
    write("stationary.csv", stationary)


if __name__ == "__main__":
    run()
