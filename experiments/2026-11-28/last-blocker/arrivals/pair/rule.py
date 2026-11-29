"""Bounded first-opening forecasts with two runners deferred until a core gap."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from forecast import components, exit_labels, forecast, gaps, label, next_band


class Local(NamedTuple):
    status: str
    time: F
    jumps: tuple


def pair_gap(a, b, pair, d, cap):
    """Cover time until both are clear, the gap ends, or the budget expires."""
    t = a
    jumps = []
    while True:
        active = [band for v in pair if (band := next_band(v, t, d)).start < t]
        if not active:
            return Local('found', t, tuple(jumps))
        last = min(active, key=lambda band: (-band.end, band.speed))
        if last.end > b:
            return Local('covered', last.end, tuple(jumps))
        if len(jumps) == cap:
            return Local('cap', t, tuple(jumps))
        jumps.append((last.speed, last.lap))
        t = last.end


class Forecast(NamedTuple):
    pair: tuple | None
    reason: str
    calls: int
    max_jumps: int
    winning_path: tuple


def predict(speeds, n, single_jump=False):
    d = F(1, n)
    core, middle, pair = speeds[:3], speeds[3:-2], speeds[-2:]
    u, v = pair
    theorem_cap = 2 if 2*v <= (n-2)*u else 3
    cap = 1 if single_jump else theorem_cap
    calls = longest = 0
    for left, right in components(core, d):
        bands = [next_band(w, left, d) for w in middle]
        horizon = min((c.start + F(1, c.speed) for c in bands), default=F(2))
        for i, (a,b) in enumerate(gaps(left, right, bands)):
            if i == 2:
                return Forecast(None, 'gap budget', calls, longest, ())
            result = pair_gap(a, b, pair, d, cap)
            calls += 1
            longest = max(longest, len(result.jumps))
            if result.status == 'covered':
                continue
            if result.status == 'cap':
                if not single_jump:
                    raise AssertionError('Two-runner bound exceeded')
                return Forecast(None, 'pair budget', calls, longest, ())
            if result.time > horizon:
                return Forecast(None, 'middle return', calls, longest, ())
            t = result.time
            labels = exit_labels((*core, *pair), t, d)
            labels += [(c.speed, c.lap) for c in bands if c.end == t]
            return Forecast(min(labels), 'first', calls, longest, result.jumps)
    return Forecast(None, 'core budget', calls, longest, ())


def forecasts(path):
    with open(path, newline='') as stream:
        for row in csv.DictReader(stream):
            n = int(row['n_total'])
            speeds = tuple(map(int, row['moving_speeds'].split()))
            assert len(speeds) == n-1 and speeds == tuple(sorted(set(speeds)))
            old, cert = forecast(speeds, n, True)
            one = predict(speeds, n, True)
            full = predict(speeds, n)
            yield dict(case_id=row['case_id'], previous=label(old if cert else None),
                       one=label(one.pair), one_status=one.reason, full=label(full.pair),
                       full_status=full.reason, gap_calls=full.calls, max_jumps=full.max_jumps,
                       opening_path=' '.join(map(label,full.winning_path)))


if __name__ == '__main__':
    from stress import emit
    emit(forecasts(sys.argv[1]))
