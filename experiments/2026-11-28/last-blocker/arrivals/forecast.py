"""Speed-only forecasts. No reference windows or exact answers are read."""
import csv
from fractions import Fraction as F
from pathlib import Path
import runpy
import sys
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
previous = runpy.run_path(str(HERE.parent / 'predict.py'))
components = previous['components']
archived_jumps = runpy.run_path(str(HERE.parents[1] / 'answer-transfer/select-interval/large-clock/replay.py'))['jumps']


class Band(NamedTuple):
    start: F
    end: F
    speed: int
    lap: int


def next_band(v, left, d):
    # First open blocked interval whose exit is strictly after left.
    k = (v * left - d) // 1 + 1
    return Band((k - d) / v, (k + d) / v, v, k)


def gaps(left, right, bands):
    """Closed components left by a finite list of open intervals, in order."""
    cursor = left
    for a, b, _, _ in sorted(bands):
        if b <= cursor:
            continue
        if a >= cursor:
            yield cursor, min(a, right)
            if a >= right:
                return
        cursor = b
        if cursor > right:
            return
    yield cursor, right


def exit_labels(speeds, time, d):
    return [(v, int(v*time-d)) for v in speeds if (v*time-d).denominator == 1]


def forecast(speeds, n, defer_fastest):
    d = F(1, n)
    core = speeds[:3]
    others = speeds[3:-1] if defer_fastest else speeds[3:]
    for left, right in components(core, d):
        bands = [next_band(v, left, d) for v in others]
        horizon = min((b.start + F(1, b.speed) for b in bands), default=F(2))
        for i, (a, b) in enumerate(gaps(left, right, bands)):
            if i == 2:
                return None, False
            # a is a core opening or an exit from a retained band.
            labels = exit_labels(core, a, d) + [(s.speed, s.lap) for s in bands if s.end == a]
            t = a
            if defer_fastest:
                fast = next_band(speeds[-1], a, d)
                if fast.start < a:
                    t = fast.end
                    labels = [(fast.speed, fast.lap)]
                else:
                    labels += exit_labels((fast.speed,), a, d)
                if t > b:
                    continue
            return min(labels), t <= horizon
    return None, False


def at_time(speeds, t, d):
    return [b for v in speeds if (b := next_band(v, t, d)).start < t]


def extra_snapshot(speeds, n):
    d = F(1, n)
    for left, right in components(speeds[:3], d):
        t = left
        for _ in range(2):
            blockers = at_time(speeds, t, d)
            if not blockers:
                return min(exit_labels(speeds, t, d))
            t = max(b.end for b in blockers)
            if t > right:
                break
        if t <= right:
            return min((b.speed, b.lap) for b in blockers if b.end == t)
    return None


def label(pair):
    return '' if pair is None else f'{pair[0]}:{pair[1]}'


def original_arrivals(speeds, n, pair):
    if pair is None:
        return '', ''
    d = F(1, n)
    t = (pair[1]+d) / pair[0]
    (left,) = [l for l,r in components(speeds[:3],d) if l <= t <= r]
    bands = [next_band(v, left, d) for v in speeds[3:]]
    flat = [(b.speed, b.lap) for b in bands if b.start < t < b.end]
    fast = next_band(speeds[-1], t, d)
    hybrid = [p for p in flat if p[0] != fast.speed]
    if fast.start < t:
        hybrid.append((fast.speed, fast.lap))
    return tuple(map(label,flat)), tuple(map(label,hybrid))


def predictions(row):
    n = int(row['n_total'])
    speeds = tuple(map(int,row['moving_speeds'].split()))
    assert tuple(sorted(set(speeds))) == speeds and len(speeds) == n-1
    old = previous['predict'](speeds,n)
    flat, flat_cert = forecast(speeds,n,False)
    hybrid, hybrid_cert = forecast(speeds,n,True)
    jump = archived_jumps(speeds,n)
    jump_pair = min(exit_labels(speeds,jump[1],F(1,n))) if jump else None
    blockers1, blockers2 = original_arrivals(speeds,n,old)
    return dict(case_id=row['case_id'],old=label(old),extra=label(extra_snapshot(speeds,n)),
                flat=label(flat),flat_cert=int(flat_cert),deferred=label(hybrid),
                deferred_cert=int(hybrid_cert),jump3=label(jump_pair),
                flat_arrivals=' '.join(blockers1),deferred_arrivals=' '.join(blockers2))


def main(path):
    with open(path,newline='') as stream:
        rows = [predictions(row) for row in csv.DictReader(stream)]
    writer = csv.DictWriter(sys.stdout,rows[0],lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


if __name__ == '__main__':
    main(sys.argv[1])
