"""Identify blockers by speed residue and check the frozen forecasts."""
import argparse
import csv
from fractions import Fraction as F
from functools import cache
from io import StringIO
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T, D, H = F(723, 1729), F(151, 361), F(1, 19)
LOW = (0, 2, 3, 5, 91, 11, 13, 19, 29)
TICKS = {(837*r) % 1729: r for r in range(-90, 91)}
assert len(TICKS) == 181 and 723*837 % 1729 == 1
assert D-T == F(4, 32851) and H*T.denominator == 91


def panel():
    for u, w, step, lift in product((60, 84), (174, 198), (1, 5), (0, 1729)):
        fast = tuple(w-j*step+lift for j in range(5))
        yield f"M{u}_W{w}_s{step}_lift{lift}", dict(low=LOW, middle=tuple(range(u, u+5)), fast=fast)
    for name, fast in (
        ("one-deadline", (120, 132, 144, 156, 342)),
        ("tied-deadline", (120, 132, 144, 342, 703)),
        ("opposite-edge", (120, 132, 144, 156, 1638)),
        ("late-arrival", (120, 132, 144, 1638, 1894)),
    ):
        yield name, dict(low=LOW, middle=tuple(range(60, 65)), fast=fast)


def forecast_one(v):
    r = TICKS.get(v % 1729)
    if r is None:
        return None
    remaining_ticks = 91-r
    required, available = 19*remaining_ticks, 4*v
    relation = "before" if required < available else "at" if required == available else "after"
    return r, T + F(remaining_ticks, 1729*v), relation


def forecast(name, groups):
    assert len({v for block in groups.values() for v in block}) == 19
    matches = []
    for group in ("middle", "fast"):
        for v in sorted(groups[group]):
            item = forecast_one(v)
            if item is not None:
                matches.append((group, v, *item))
    latest = max((end for _, _, _, end, _ in matches), default=T)
    entries = " ".join(f"{g}:{v}:{tick}:{end}:{rel}" for g, v, tick, end, rel in matches)
    row = dict(clock=name, initial_group_speed_tick_exit_deadline=entries or "none",
               clock_prediction="shut" if latest > D else "open",
               predicted_time=latest if latest <= D else "-")
    return matches, row


def tabulate(rows):
    buf = StringIO()
    writer = csv.DictWriter(buf, list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


@cache
def first_clear(v):
    """Lift the reference checker's one-hand safe interval to the lap containing T."""
    from lonely_runner.checker import check
    ref = check((0, v), threshold=H, compute_maximum=False)
    period = F(ref["period_original"])
    left, right = (F(x) for x in ref["intervals_original"][0])
    start = (T//period)*period
    if start+right < T:
        start += period
    return max(T, start+left)


def verify(groups, matches, row):
    from adjustments import adjustments
    from lonely_runner.checker import circular_distance, feasible_intervals
    opponents = [v for vs in groups.values() for v in vs if v]
    actual = sorted(v for v in opponents if circular_distance(v*T) < H)
    assert actual == sorted(v for _, v, _, _, _ in matches)
    for _, v, tick, end, relation in matches:
        reference = first_clear(v)
        assert reference == end and tick == ((v*T+F(1, 2)) % 1-F(1, 2))*1729
        assert relation == ("before" if reference < D else "at" if reference == D else "after")

    full_period = feasible_intervals(opponents, H)
    spans = [(max(a, T), min(b, D)) for a, b in full_period if a <= D and b >= T]
    _, local = adjustments(groups, 0, T, 0, D-T)
    assert spans == [(T+win.left, T+win.right) for win in local]
    spoilers = []
    if row["clock_prediction"] == "shut":
        assert not spans
        result = "certified shut"
    else:
        t = row["predicted_time"]
        spoilers = [v for v in opponents if circular_distance(v*t) < H]
        assert (not spoilers) == any(a <= t <= b for a, b in spans)
        result = "miss" if spoilers else "hit"
    return dict(**row, clock_result=result, spoilers=",".join(map(str, spoilers)) or "-",
                exact_windows=" ".join(f"[{a},{b}]" for a, b in spans) or "empty")


def speed_classification():
    """Above this bound a hand traverses two rulers within the remaining time."""
    limit = (2*H)//(D-T)
    assert limit == 864
    buckets = {"at": [], "after": []}
    for v in range(1, limit+1):
        item = forecast_one(v)
        end = first_clear(v)
        assert (item is not None) == (end > T)
        if item is not None:
            assert end == item[1]
            if end >= D:
                buckets[item[2]].append(v)
    for relation, speeds in buckets.items():
        print(f"{relation} deadline ({len(speeds)}):", ", ".join(map(str, speeds)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--forecasts-only", action="store_true")
    modes.add_argument("--speed-classification", action="store_true")
    modes.add_argument("--original", action="store_true", help="replay the three known misses")
    args = parser.parse_args()
    clocks = list(panel())
    calls = [forecast(name, groups) for name, groups in clocks]
    frozen = tabulate([row for _, row in calls])
    if args.forecasts_only:
        print(frozen, end="")
        return
    assert frozen == (HERE / "forecasts.tsv").read_text(), "Changed predictions"
    sys.path[:0] = [str(HERE.parent), str(HERE.parents[2])]
    if args.original:
        for w, step in ((168, 1), (168, 5), (197, 5)):
            groups = {"low": LOW, "middle": tuple(60+j*step for j in range(5)),
                      "fast": tuple(w-j*step for j in range(5))}
            matches, predicted = forecast(f"old_W{w}_s{step}", groups)
            result = verify(groups, matches, predicted)
            print(result["clock"], result["initial_group_speed_tick_exit_deadline"], result["exact_windows"])
        return
    if args.speed_classification:
        speed_classification()
    else:
        results = [verify(groups, matches, row) for (_, groups), (matches, row) in zip(clocks, calls)]
        print(tabulate(results), end="")


if __name__ == "__main__":
    main()
