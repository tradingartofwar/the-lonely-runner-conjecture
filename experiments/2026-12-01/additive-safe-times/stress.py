"""Test every deletion in full small speed boxes, including common dilations.

The independent integer interval intersection reconstructs the original safe set.
Sumsets, measures, widths, and antipode checks use the census implementation.
The fixed-seed reference checks call inspect directly on representative cores.
"""
import csv
from itertools import combinations, product
from math import comb, gcd, lcm, prod
from random import Random

from sumsets import HERE, add, antipode, inspect, width


def intersect(first, second):
    result = []
    i = j = 0
    while i < len(first) and j < len(second):
        a, b = first[i]
        c, d = second[j]
        if max(a, c) <= min(b, d):
            result.append((max(a, c), min(b, d)))
        if b <= d:
            i += 1
        if d <= b:
            j += 1
    return result


def failed(core, n):
    period = n * lcm(*core)
    safe = [(0, period)]
    for speed in core:
        unit = period // (n * speed)
        intervals = [((i*n+1)*unit, (i*n+n-1)*unit) for i in range(speed)]
        safe = intersect(safe, intervals)
    sums = safe
    for m in range(1, n//2+1):
        if m > 1:
            sums = add(sums, safe, period)
        if n * sum(b-a for a, b in sums) >= 2*m*period:
            return False
    longest = width(sums, period)
    cutoff = (period + longest - 1) // longest
    return any(antipode(sums, period, w) is None
               for w in range(1, cutoff) if w not in core)


def run(n, bound):
    speeds = range(1, bound + 1)
    bad = {c for c in combinations(speeds, n-2) if failed(c, n)}
    rng = Random(1000*n + bound)
    for _ in range(20):
        c = tuple(sorted(rng.sample(speeds, n-2)))
        ref = inspect(c, n, "reference")
        assert (c in bad) == (not ref["first_mass"] and bool(ref["missed_speeds"]))
    # Every failed lineup has a failed face obtained by deleting its largest speed.
    failures = [c + (w,) for c in sorted(bad) for w in range(c[-1]+1, bound+1)
                if all(c[:i]+c[i+1:]+(w,) in bad for i in range(n-2))]
    primitive = [s for s in failures if gcd(*s)==1]
    for s in failures:
        for c in combinations(s, n-2):
            ref = inspect(c,n,"reference")
            assert not ref["first_mass"] and ref["missed_speeds"]
    return (n,bound,comb(bound,n-2),len(bad),comb(bound,n-1),len(failures),
            len(primitive)," | ".join(" ".join(map(str,s)) for s in failures))


def mixed(n):
    # Every proper subset shares a prime, while the full lineup is primitive.
    # Powers of two stress a different arithmetic feature of the antipode test.
    primes = (3, 5, 7) if n == 4 else (2, 3, 5, 7)
    base = [prod(primes)//p for p in primes]
    scalars = (1, 2, 4, 8) if n == 4 else (1, 2)
    lineups = {tuple(sorted(v*s for v,s in zip(base, scales)))
               for scales in product(scalars, repeat=n-1)}
    lineups = {s for s in lineups if len(set(s))==n-1 and gcd(*s)==1}
    cores = {c for s in lineups for c in combinations(s,n-2)}
    bad = {c for c in cores if failed(c,n)}
    failures = sorted(s for s in lineups if all(c in bad for c in combinations(s,n-2)))
    for s in failures:
        for c in combinations(s,n-2):
            ref = inspect(c,n,"reference")
            assert not ref["first_mass"] and ref["missed_speeds"]
    return (n,max(map(max,lineups)),len(cores),len(bad),len(lineups),
            len(failures),len(failures)," | ".join(" ".join(map(str,s)) for s in failures))


def main():
    with (HERE/"stress-results.csv").open("w",newline="") as stream:
        out=csv.writer(stream,lineterminator="\n")
        out.writerow(("panel","n","max_speed","cores","failed_cores","lineups","failed_lineups",
                      "primitive_failed_lineups","failures"))
        for n,b in ((4,64),(5,48),(6,20),(7,17),(8,16)):
            row=("box",)+run(n,b)
            out.writerow(row)
            stream.flush()
            print(row,flush=True)
        for n in (4,5):
            row=("mixed-prime",)+mixed(n)
            out.writerow(row)
            stream.flush()
            print(row,flush=True)


if __name__=="__main__":
    main()
