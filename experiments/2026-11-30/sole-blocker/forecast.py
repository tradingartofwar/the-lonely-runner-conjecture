"""Predict the effect of a replacement using only the old race and one new speed."""
import csv
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = (
    ("seven", (1, 2, 3, 4, 5, 6), Q(1, 7)),
    ("eight", (1, 2, 3, 4, 5, 6, 7), Q(1, 8)),
    ("eight-12", (1, 2, 3, 4, 5, 7, 12), Q(1, 8)),
    ("eight-13", (1, 4, 5, 6, 7, 11, 13), Q(1, 8)),
    ("near-seven", (1, 2, 5, 6, 7, 8), Q(2, 13)),
)


def distance(w, t):
    residue = w*t % 1
    return min(residue, 1-residue)


def duties(speeds, removed, c):
    keep = tuple(v for v in speeds if v != removed)
    edges = {Q(0), Q(1)}
    for v in keep:
        for k in range(v+1):
            for t in ((k-c)/v, (k+c)/v):
                if 0 < t < 1:
                    edges.add(t)
    edges = sorted(edges)
    result = []
    for a, b in zip(edges, edges[1:]):
        mid = (a+b)/2
        if all(distance(v, mid) > c for v in keep):
            result.append((a, b))
    return result


def simplest_interior(a, b):
    # The midpoint itself bounds the search denominator.
    for q in range(1, ((a+b)/2).denominator+1):
        p = floor(a*q)+1
        if p < b*q:
            return Q(p, q)
    raise AssertionError("midpoint missing")


def covers_all(w, windows, c):
    return all(ceil(w*b-c) <= floor(w*a+c) for a, b in windows)


def openings(w, windows, c):
    result = []
    for a, b in windows:
        for k in range(floor(w*a), ceil(w*b)):
            left = max(a, (k+c)/w)
            right = min(b, (k+1-c)/w)
            if left < right:
                result.append((left, right))
    return result


def write_rows(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def pack(numbers):
    return " ".join(map(str, numbers))


def run():
    intervals, forecasts, catalog = [], [], []
    for name, speeds, c in CASES:
        for old in speeds:
            windows = duties(speeds, old, c)
            for a, b in windows:
                intervals.append(dict(case=name, removed=old, left=a, right=b))
            cutoff = probe = None
            exceptions = []
            if windows:
                a, b = max(windows, key=lambda ab: ab[1]-ab[0])
                cutoff = floor(2*c/(b-a))
                probe = simplest_interior(a, b)
                exceptions = [v for v in range(1, cutoff+1) if v not in set(speeds)-{old}
                              and covers_all(v, windows, c)]
                assert old in exceptions
            catalog.append(dict(case=name, removed=old, old_peak=c, probe=probe, width_bound=cutoff,
                                no_increase=pack(exceptions) if windows else "all admissible",
                                sole_duration=sum((b-a for a, b in windows), Q(0))))
            edits = {v: "panel" for v in range(1, 25) if v not in speeds}
            if windows:
                edits.update({v: "exception" for v in exceptions if v > 24 and v != old})
                beyond = max(25, cutoff+1)
                while beyond in speeds:
                    beyond += 1
                edits[beyond] = "beyond"
            for v, panel in sorted(edits.items()):
                gain = not covers_all(v, windows, c)
                first = next(iter(openings(v, windows, c)), None)
                assert bool(first) == gain
                forecasts.append(dict(case=name, removed=old, added=v, panel=panel,
                                      one_clock=int(probe is not None and distance(v, probe)>c),
                                      whole_interval=int(gain), first_left=first[0] if first else "",
                                      first_right=first[1] if first else ""))
    write_rows(HERE/"sole-intervals.csv", intervals)
    write_rows(HERE/"exceptions.csv", catalog)
    write_rows(HERE/"predictions.csv", forecasts)
    print(len(intervals), "original intervals;", len(forecasts), "forecasts")


if __name__ == "__main__":
    run()
