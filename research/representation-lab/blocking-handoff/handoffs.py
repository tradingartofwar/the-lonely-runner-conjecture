"""Predict a handoff chain inside a known gap and independently check the full clock."""
import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from io import StringIO
from itertools import combinations, product
from math import ceil, floor
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T, D = F(723, 1729), F(151, 361)
A, B = F(15163, 36252), F(1804, 4313)
H = F(1, 19)
BASE = (0, 2, 3, 5, 91, 11, 13, 19, 29, 60, 61, 62, 63, 227, 1638, 1894, 1908)
EXITS = (2740, 397, 15318)
ENTRIES = (7672, 7146, 851)
sys.path.insert(0, str(HERE.parents[2]))


@dataclass(frozen=True)
class Spell:
    speed: int
    lap: int
    entry: F
    exit: F

    def contains(self, t):
        return self.entry < t < self.exit

    def label(self):
        return f"{self.speed}@{self.lap}"


def reachers(speeds, a, b):
    """Keep exactly those open spells that strictly block some point of [a,b]."""
    if a > b:
        raise ValueError("Reversed gap")
    found = []
    for v in speeds:
        if v <= 0:
            raise ValueError("Use positive speeds relative to stationary red")
        for k in range(floor(v*a-H)+1, ceil(v*b+H)):
            found.append(Spell(v, k, (k-H)/v, (k+H)/v))
    return sorted(found, key=lambda x: (x.entry, x.exit, x.speed))


def predict(speeds, a=A, b=B):
    spells = reachers(speeds, a, b)
    frontier = a
    chain = []
    while frontier <= b:
        active = [s for s in spells if s.contains(frontier)]
        if not active:
            return "open", frontier, chain, spells
        best = max(active, key=lambda s: (s.exit, -s.speed, -s.lap))
        chain.append(best)
        frontier = best.exit
    return "one hand" if len(chain) == 1 else "multiple hands", None, chain, spells


def relations(spells, a=A, b=B):
    """Show all overlap/contact relations between the reachable spells within the gap."""
    edges = []
    for x, y in combinations(spells, 2):
        lo, hi = max(x.entry, y.entry, a), min(x.exit, y.exit, b)
        if lo < hi or (lo == hi and x.contains(lo) and y.contains(lo)):
            left = "[" if x.contains(lo) and y.contains(lo) else "("
            right = "]" if x.contains(hi) and y.contains(hi) else ")"
            edges.append(f"{x.label()} & {y.label()} overlap {left}{lo},{hi}{right}")
        elif x.exit == y.entry and a <= x.exit <= b:
            bridges = [s.label() for s in spells if s.contains(x.exit)]
            edges.append(f"{x.label()} & {y.label()} touch {x.exit}; inside={','.join(bridges) or 'none'}")
    return " | ".join(edges) or "-"


def calibration():
    return [("supplied-265", (64, 120, 265)), ("supplied-1994", (64, 120, 1994))]


def panel():
    rows = []
    for (i, left), (j, right) in product(enumerate(EXITS), enumerate(ENTRIES)):
        rows.append(("exit-"+"EML"[i]+"_entry-"+"EML"[j], (left, right, 120)))
    rows.extend([("touch-strict-third", (397, 7146, 37715)), ("touch-edge-third", (397, 7146, 7940))])
    for bits in product((0, 1), repeat=3):
        speeds = tuple(v+1729*k for v, k in zip((265, 397, 7146), bits))
        rows.append(("lift-"+"".join(map(str, bits)), speeds))
    assert len(set(tuple(sorted(vs)) for _, vs in rows)) == 19
    return rows


def call(name, speeds):
    assert len(set(BASE+tuple(speeds))) == 20
    category, first, chain, spells = predict(speeds)
    return dict(case=name, slots=",".join(map(str, speeds)), prediction=category,
                first=str(first) if first is not None else "-",
                chain=" > ".join(s.label() for s in chain) or "-",
                spells=" | ".join(f"{s.label()} ({s.entry},{s.exit})" for s in spells) or "-",
                overlap_or_touch=relations(spells))


def tsv(rows):
    out = StringIO()
    writer = csv.DictWriter(out, list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


@cache
def single_hand_safe(v, a, b):
    """Reference checker in original time, repeated only across laps touching the query."""
    from lonely_runner.checker import check
    ref = check((0, v), threshold=H, compute_maximum=False)
    period = F(ref["period_original"])
    pieces = [(F(x), F(y)) for x, y in ref["intervals_original"]]
    times = []
    for lap in range(floor(a/period), floor(b/period)+1):
        for x, y in pieces:
            lo, hi = max(a, lap*period+x), min(b, lap*period+y)
            if lo <= hi:
                times.append((lo, hi))
    return tuple(times)


def reference(speeds, a, b):
    from lonely_runner.checker import _intersect
    allowed = ((a, b),)
    for v in speeds:
        if v:
            allowed = _intersect(allowed, single_hand_safe(v, a, b))
    return allowed


def verify(name, speeds, row):
    from lonely_runner.checker import feasible_intervals, MAX_INTERVALS
    whole = BASE+tuple(speeds)
    allowed = reference(whole, T, D)
    method = "lifted reference"
    if sum(whole) <= MAX_INTERVALS:
        raw = feasible_intervals(whole[1:], H)
        clipped = tuple((max(a,T), min(b,D)) for a,b in raw if a <= D and b >= T)
        assert allowed == clipped
        method += " + full period"
    assert all(A <= a <= b <= B for a, b in allowed)
    # Independent category and minimum number of distinct hands needed.
    actual = "open"
    needed = 0
    if not allowed:
        for size in (1, 2, 3):
            if any(not reference(subset, A, B) for subset in combinations(speeds, size)):
                needed = size
                break
        assert needed
        actual = "one hand" if needed == 1 else "multiple hands"
    correct = actual == row["prediction"] and (not allowed or str(allowed[0][0]) == row["first"])
    return dict(**row, actual=actual, min_cover_hands=needed or "-",
                exact_windows=" ".join(f"[{a},{b}]" for a,b in allowed) or "empty",
                verdict="hit" if correct else "miss", check=method)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--forecasts-only", action="store_true")
    modes.add_argument("--supplied", action="store_true", help="replay the two 20-hand controls")
    modes.add_argument("--inspect", nargs=3, type=int, metavar=("S1", "S2", "S3"),
                       help="show local evidence for three distinct replacement speeds")
    args = parser.parse_args()
    if args.inspect:
        speeds = tuple(args.inspect)
        if any(v <= 0 for v in speeds) or len(set(BASE+speeds)) != 20:
            parser.error("Supply three distinct positive speeds outside the fixed clock.")
        print(tsv([call("custom", speeds)]), end="")
        return
    cases = calibration() if args.supplied else panel()
    rows = [call(name, vs) for name, vs in cases]
    if args.forecasts_only:
        print(tsv(rows), end="")
        return
    if not args.supplied:
        assert tsv(rows) == (HERE/"predictions.tsv").read_text(), "Freeze differs"
    assert reference(BASE, T, D) == ((A, B),)
    results = [verify(name, vs, row) for (name, vs), row in zip(cases, rows)]
    print(tsv(results), end="")


if __name__ == "__main__":
    main()
