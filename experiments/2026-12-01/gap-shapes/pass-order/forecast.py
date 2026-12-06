"""Bounded first-opening predictions in original track time."""
import csv
from fractions import Fraction as F
from math import floor
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73)


def save(filename, rows):
    with (HERE / filename).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def pack(values):
    return " ".join(map(str, values))


def panels():
    rng = Random(41027)
    for name, size, pool in (("ordinary", 16, range(1, 49)), ("primes", 8, PRIMES)):
        for n in range(4, 9):
            seen = set()
            while len(seen) < size:
                speeds = (0, *sorted(rng.sample(pool, n - 1)))
                if speeds not in seen:
                    seen.add(speeds)
                    yield name, speeds
    for n in range(4, 11):
        for m in (n, 2*n):
            yield "split", (0, 1, m + 1, *(j*m for j in range(2, n - 1)))


def make_interval(relative, start):
    """Each phase is rate*t - lap on the open interval to the next meeting."""
    end = min(F(floor(abs(r)*start) + 1, abs(r)) for r in relative.values())
    mid = (start + end)/2
    tracks = {v: (r, floor(r*mid)) for v, r in relative.items()}
    return end, tracks


def overlap(tracks, start, end, threshold):
    for rate, lap in tracks.values():
        bounds = sorted(((lap + threshold)/rate, (lap + 1 - threshold)/rate))
        start = max(start, bounds[0])
        end = min(end, bounds[1])
    return (start, end) if start <= end else None


def directions(tracks, t):
    phases = {v: r*t - lap for v, (r, lap) in tracks.items()}
    low, high = min(phases.values()), max(phases.values())
    return (pack(v for v, p in phases.items() if p == low),
            pack(v for v, p in phases.items() if p == high))


def predict(speeds, observer):
    relative = {v: v - observer for v in speeds if v != observer}
    threshold = F(1, len(speeds))
    t0 = threshold / min(map(abs, relative.values()))
    row = dict(speeds=pack(speeds), observer=observer, start=t0,
               local_time="", local_cw="", local_ccw="", interval="", time="",
               cw="", ccw="", singleton="")
    start = t0
    for index in range(1, 5):
        end, tracks = make_interval(relative, start)
        if index == 1:
            order = sorted(tracks, key=lambda v: (relative[v]*start - tracks[v][1], relative[v]))
            cw, ccw = order[0], order[-1]
            selected = {v: tracks[v] for v in (cw, ccw)}
            guess = overlap(selected, start, end, threshold)
            if guess:
                row.update(local_time=guess[0], local_cw=cw, local_ccw=ccw)
        result = overlap(tracks, start, end, threshold)
        if result:
            t, last = result
            cw, ccw = directions(tracks, t)
            row.update(interval=index, time=t, cw=cw, ccw=ccw, singleton=int(t == last))
            break
        start = end
    return row


def main():
    calls = [dict(panel=panel, **predict(speeds, v))
             for panel, speeds in panels() for v in speeds]
    save("calls.csv", calls)
    twins = []
    for k in (1, 2, 3, 5, 14, 27, 53):
        for c in (24*k + 5, 24*k + 7):
            low = c == 24*k + 5
            twins.append(dict(k=k, C=c, horizon=F(k, 24*k - 2),
                              word=" ".join(["0 6 13"]*(k - 1) + ["0 6"]),
                              time=F(4*k + 1, 4*c) if low else F(1, 24),
                              cw=c if low else 6, ccw=13))
    save("challenger-calls.csv", twins)


if __name__ == "__main__":
    main()
