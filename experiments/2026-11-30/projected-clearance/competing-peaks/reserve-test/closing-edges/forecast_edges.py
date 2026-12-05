"""One-height and two-height calls. This program does not score edited races."""
import csv
import sys
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from predict import D, Work, band, build, distance, pack


@dataclass(frozen=True)
class CorePattern:
    laps: tuple
    ceiling: Q
    time: Q


def core_patterns(base):
    result = []
    for laps, ceiling in build(base, Work()):
        time = band(base, laps, ceiling)[0]
        result.append(CorePattern(laps, ceiling, time))
    return result


@dataclass(frozen=True)
class Interval:
    owner: int
    lap: int
    left: Q
    right: Q


def windows(base, patterns, addition, d, owners=None):
    result = []
    for i in range(len(patterns)) if owners is None else owners:
        p = patterns[i]
        if p.ceiling < d:
            continue
        a, b = band(base, p.laps, d)
        for j in range(ceil(addition*a+d-1), floor(addition*b-d)+1):
            left = max(a, (j+d)/addition)
            right = min(b, (j+1-d)/addition)
            assert left <= right
            result.append(Interval(i, j, left, right))
    return result


def positive(rows):
    return sorted({r.owner for r in rows if r.left < r.right})


def decision(rows):
    owners = positive(rows)
    if len(owners) == 1:
        return owners
    if not owners:
        return sorted({r.owner for r in rows})
    return []


def start(base, patterns, addition):
    d = max(D, max(min(p.ceiling, distance(addition*p.time)) for p in patterns))
    return d, windows(base, patterns, addition, d)


def edges(base, patterns, addition, d, r):
    speeds = (*base, addition)
    p = patterns[r.owner]
    laps = (*p.laps, r.lap)
    u = min(v for v,k in zip(speeds, laps) if (k+d)/v == r.left)
    w = min(v for v,k in zip(speeds, laps) if (k+1-d)/v == r.right)
    width = r.right-r.left
    contact = d + width/(Q(1,u)+Q(1,w))
    return dict(owner=r.owner, lap=r.lap, left=r.left, right=r.right,
                width=width, left_speed=u, right_speed=w, contact=contact,
                upper=min(contact,p.ceiling))


def predict(group, number, base, patterns, addition, start_data):
    d, first = start_data
    owners = positive(first)
    row = dict(group=group, number=number, base=pack(base), addition=addition,
               d=d, positive=pack(owners), start_call=pack(decision(first)),
               widest='', midpoint='', midpoint_call='', trial='', edge_call='')
    details = []
    if len(owners) == 2:
        by_owner = defaultdict(list)
        for r in first:
            if r.left == r.right:
                continue
            e = edges(base, patterns, addition, d, r)
            details.append(dict(group=group, number=number, **e))
            by_owner[r.owner].append(e)

        def bounds(key):
            return {i:max(e[key] for e in by_owner[i]) for i in owners}

        widths = bounds('width')
        widest = [i for i in owners if widths[i] == max(widths.values())]
        if len(widest) == 1:
            row['widest'] = pack(widest)
        mid = (d+max(patterns[i].ceiling for i in owners))/2
        trial = min(bounds('upper').values())
        assert min(mid,trial) > d
        row.update(midpoint=mid, midpoint_call=pack(decision(windows(base,patterns,addition,mid,owners))),
                   trial=trial, edge_call=pack(decision(windows(base,patterns,addition,trial,owners))))
    return row, details


def write(name, rows):
    with (HERE/name).open('w',newline='') as f:
        writer = csv.DictWriter(f, rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def generate():
    seeds, edits = Random(813403), Random(813404)
    used = set()
    rows, details = [], []
    challenge = 0
    while len(used)<1000 and (challenge<40 or len(used)<40):
        base = (1,*sorted(seeds.sample(range(2,161),5)))
        if base[-1] <= 120 or base in used:
            continue
        used.add(base)
        order = [s for s in range(2,181) if s not in base]
        edits.shuffle(order)
        patterns = core_patterns(base)
        for rank,s in enumerate(order):
            initial = start(base,patterns,s)
            groups = []
            if len(used)<=40 and rank==0:
                groups.append(('ordinary',len(used)))
            qualifies = len(positive(initial[1]))==2
            if qualifies and challenge<40:
                challenge += 1
                groups.append(('challenge',challenge))
            for group,number in groups:
                row,more = predict(group,number,base,patterns,s,initial)
                rows.append(row)
                details.extend(more)
            if qualifies or challenge==40:
                break
    write('predictions.csv',rows)
    write('edges.csv',details)
    print(f'{len(used)} eligible cores, {challenge} challenge rows, {len(rows)} total rows')


if __name__ == '__main__':
    generate()
