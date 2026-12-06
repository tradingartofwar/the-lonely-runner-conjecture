"""Verify a frozen second-move forecast against both repository interval methods."""
import argparse
import csv
from fractions import Fraction as F
from itertools import product
from math import floor
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "numerator-spacing"
sys.path.insert(0, str(PREVIOUS))
from replay import H, LOW, R, cases as previous_cases, distance, exact_windows, tsv


def held_out():
    for movable, u, w, (p, q), a in product(
        (7, 91), (36, 60), (168, 197), ((1, 1), (5, 5), (2, 3)), (1, 5)
    ):
        groups = {"low": tuple(movable if v == 7 else v for v in LOW),
                  "middle": tuple(u + p*j for j in range(5)),
                  "fast": tuple(w - q*j for j in range(5))}
        yield f"L{movable}_M{u}x{p}_F{w}x{q}", u, F(a, 12), groups


def development():
    with (PREVIOUS / "outcomes.tsv").open() as stream:
        old = list(csv.DictReader(stream, delimiter="\t"))
    for row, (name, u, w, anchor, groups) in zip(old, previous_cases(), strict=True):
        assert (row["layout"], int(row["U"]), int(row["W"]), F(row["anchor"])) == (name, u, w, anchor)
        if row["timing"] == "undecided":
            yield f"{name}_M{u}_F{w}", u, anchor, groups


def blocked(speeds, t):
    return [v for v in speeds if v and distance(v*t) < H]


def last_release(blockers, t, sign):
    def release(v):
        lap = floor(v*t + F(1, 2))
        return (lap + sign*H)/v

    v = max(blockers, key=lambda speed: (sign*release(speed), -speed))
    end = release(v)
    assert sign*(end-t) > 0 and distance(v*end) == H
    return end, v


def predict(key, u, anchor, groups):
    speeds = tuple(v for group in groups.values() for v in group)
    assert len(set(speeds)) == len(speeds) == 19 and u*anchor % 1 == 0
    back, forward = (13, 11) if anchor == F(1, 12) else (29, 19)
    tick = F(1, 12)
    assert back*anchor % 1 == tick and forward*anchor % 1 == 1-tick
    assert max(back, forward)*R < tick+H
    wait = H/u
    assert wait <= R
    sides = []
    for sign, deadline_hand in ((-1, back), (1, forward)):
        t = anchor + sign*wait
        cap = min(R, (tick-H)/deadline_hand)
        sides.append((sign, t, cap, blocked(speeds, t)))
    screen = "undecided"
    if any(not bs for _, _, _, bs in sides):
        screen = "first-open"
    elif all(wait > cap for _, _, cap, _ in sides):
        screen = "first-shut"

    rows = []
    for sign, t, cap, blockers in sides:
        deadline = anchor + sign*cap
        row = dict(clock=key, anchor=anchor, screen=screen, direction=sign, first=t,
                   first_blockers=",".join(map(str, blockers)) or "-", deadline=deadline,
                   group="-", single_exit="-", single_call="-", path="-", group_exit="-", group_call="-")
        if screen == "undecided":
            end, v = last_release(blockers, t, sign)
            name = next(name for name, speeds in groups.items() if v in speeds)
            row.update(group=name, single_exit=end,
                       single_call="point" if sign*(end-deadline) <= 0 else "shut")
            path = [v]
            while sign*(end-deadline) <= 0:
                pending = blocked(groups[name], end)
                if not pending:
                    break
                end, v = last_release(pending, end, sign)
                path.append(v)
            row.update(path=",".join(map(str, path)), group_exit=end,
                       group_call="point" if sign*(end-deadline) <= 0 else "shut")
        rows.append(row)
    return rows


def verify(case, calls):
    _, _, anchor, groups = case
    spans = exact_windows(groups, anchor)
    speeds = tuple(v for group in groups.values() for v in group)
    intervals = " ".join(f"[{a},{b}]" for a, b in spans) or "empty"
    results = []
    for row in calls:
        side = row["direction"]
        directional = [(a, b) for a, b in spans if (a <= anchor if side < 0 else b >= anchor)]
        result = dict(row, exact_side="open" if directional else "shut", all_intervals=intervals)
        if row["screen"] != "undecided":
            assert bool(spans) == (row["screen"] == "first-open")
            assert (row["first_blockers"] == "-") == any(a <= row["first"] <= b for a, b in spans)
        for name in ("single", "group"):
            call = row[name+"_call"]
            assessment, spoilers = "-", []
            if call == "point":
                t = row[name+"_exit"]
                spoilers = blocked(speeds, t)
                # After scoring, audit the handoff from the exiting hand's ruler contact.
                path = row["path"].split(",")
                owner = int(path[0] if name == "single" else path[-1])
                assert (owner*t) % 1 == (side*H) % 1
                behind = [v for v in speeds if v and 0 < (side*(owner-v)*t) % 1 < 2*H]
                assert behind == spoilers
                passed = any(a <= t <= b for a, b in spans)
                assert passed == (not spoilers)
                assessment = "hit" if passed else "miss"
            elif call == "shut":
                assert not directional, "A shut certificate skipped an opening"
                assessment = "certified shut"
            result[name+"_result"] = assessment
            result[name+"_spoilers"] = ",".join(map(str, spoilers)) or "-"
        results.append(result)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forecasts-only", action="store_true")
    parser.add_argument("--development", action="store_true", help="replay the original eight")
    args = parser.parse_args()
    panel = list(development() if args.development else held_out())
    calls = [predict(*case) for case in panel]
    frozen = tsv([row for pair in calls for row in pair])
    if args.forecasts_only:
        print(frozen, end="")
        return
    if not args.development:
        assert frozen == (HERE / "forecasts.tsv").read_text(), "Forecasts differ from the freeze"
    print(tsv([r for case, pair in zip(panel, calls) for r in verify(case, pair)]), end="")


if __name__ == "__main__":
    main()
