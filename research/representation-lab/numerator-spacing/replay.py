"""Reproduce the spacing forecasts, then check all 24 neighborhoods."""
import argparse
import csv
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
LOW = (0, 2, 3, 5, 7, 11, 13, 19, 29)
H, R = F(1, 19), F(1, 216)
LAYOUTS = (
    ("consecutive", 5, 1, (24, 48)),
    ("every-fifth", 5, 5, (12, 48)),
    ("longer-fast", 4, 5, (12, 48)),
)


def distance(x):
    phase = x % 1
    return min(phase, 1 - phase)


def cases():
    for layout, middle_count, step, middle_bases in LAYOUTS:
        for u, w, a in product(middle_bases, (156, 228), (1, 5)):
            groups = {"low": LOW, "middle": tuple(u + j*step for j in range(middle_count)),
                      "fast": tuple(w - j*step for j in range(10-middle_count))}
            yield layout, u, w, F(a, 12), groups


def forecast(layout, u, w, anchor, groups):
    clock = [v for group in groups.values() for v in group]
    assert len(set(clock)) == len(clock) == 19
    score = min(distance((v-z)*anchor) for name in ("middle", "fast")
                for v, z in combinations(groups[name], 2))
    assert score == F(1, 6) or score == F(1, 12)
    wait = H/u
    probes = []
    for direction in (-1, 1):
        t = anchor + direction*wait
        if wait <= R and all(distance(v*t) >= H for v in clock if v != 0):
            probes.append(t)
    backward, forward = (13, 11) if anchor == F(1, 12) else (29, 19)
    tick = F(1, 12)
    assert (backward*anchor) % 1 == tick and (forward*anchor) % 1 == 1-tick
    assert max(backward, forward)*R < tick + H
    shut = wait > max((tick-H)/backward, (tick-H)/forward)
    assert not (shut and probes)
    timing = "open" if probes else "shut" if shut else "undecided"
    return dict(layout=layout, U=u, W=w, anchor=anchor, spacing=score,
                forecast="open" if score >= 2*H else "shut", timing=timing,
                witness_times=",".join(map(str, probes)) or "-")


def exact_windows(groups, anchor):
    # Import the local sweep and the whole-period reference only after the forecast stage.
    sys.path.insert(0, str(HERE.parent))
    from adjustments import adjustments
    from lonely_runner.checker import feasible_intervals
    opponents = [v for group in groups.values() for v in group if v]
    full_period = feasible_intervals(opponents, H)
    local = [(max(a, anchor-R), min(b, anchor+R)) for a, b in full_period
             if max(a, anchor-R) <= min(b, anchor+R)]
    _, common = adjustments(groups, 0, anchor, -R, R)
    assert local == [(anchor+x.left, anchor+x.right) for x in common]
    return local


def tsv(rows):
    out = StringIO()
    writer = csv.DictWriter(out, list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def replay(forecasts_only):
    panel = list(cases())
    forecasts = [forecast(*case) for case in panel]
    calls = tsv(forecasts)
    if forecasts_only:
        return calls
    assert calls == (HERE / "forecasts.tsv").read_text(), "Forecasts differ from the freeze"
    results = []
    for (_, _, _, anchor, groups), predicted in zip(panel, forecasts):
        windows = exact_windows(groups, anchor)
        outcome = "open" if windows else "shut"
        timing = predicted["timing"]
        if timing != "undecided":
            assert timing == outcome
        if predicted["witness_times"] != "-":
            for point in predicted["witness_times"].split(","):
                assert any(a <= F(point) <= b for a, b in windows)
        intervals = " ".join(f"[{a},{b}]" for a, b in windows) or "empty"
        results.append(dict(**predicted, outcome=outcome, windows=intervals))
    return tsv(results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forecasts-only", action="store_true", help="use only the frozen rules")
    args = parser.parse_args()
    print(replay(args.forecasts_only), end="")
