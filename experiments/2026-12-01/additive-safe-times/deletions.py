"""Compare independent deletion choices and check the all-count construction."""
import csv
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import gcd
from random import Random
from sumsets import HERE, add, inspect, origin


def certified(row):
    return bool(row["first_mass"]) or not row["missed_speeds"]


def lineups():
    for n in range(4, 10):
        for speeds in combinations(range(1, 13), n-1):
            yield "box", n, speeds
    rng = Random(120117)
    for n in (5, 6, 7, 8, 9, 10, 17, 18):
        seen = set()
        while len(seen) < (12 if n <= 10 else 6):
            speeds = tuple(sorted(rng.sample(range(1, 65), n-1)))
            if speeds not in seen:
                seen.add(speeds)
                yield "fresh", n, speeds


def main():
    with (HERE/"census.csv").open() as stream:
        known = {(int(r["n"]), tuple(map(int, r["core"].split()))): certified(r)
                 for r in csv.DictReader(stream)}

    @lru_cache(maxsize=4096)
    def good(n, core):
        if (n,core) in known:
            return known[n,core]
        return certified(inspect(core, n, "fresh"))

    with (HERE/"deletions.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("panel", "n", "speeds", "universal_deletions"))
        for panel, n, speeds in lineups():
            choices = [v for i,v in enumerate(speeds) if good(n,speeds[:i]+speeds[i+1:])]
            writer.writerow((panel,n," ".join(map(str,speeds))," ".join(map(str,choices))))
    for q in range(2,121):
        units = [a for a in range(q) if gcd(a,q)==1]
        assert {(a+b)%q for a in units for b in units} == set(range(0,q,gcd(q,2)))
    for n in range(3,121):
        assert 2*Q(1,n*(n-2)) >= Q(2,n*(n-1))
        A = range(0,n,gcd(2,n))
        B = range(0,n-1,gcd(2,n-1))
        order = n*(n-1)
        assert {(a*(n-1)+b*n)%order for a in A for b in B} == set(range(0,order,2))
        if n<=30:
            p, pieces = origin(tuple(range(1,n-1)), n)
            combined=pieces
            for _ in range(5):
                combined=add(combined,pieces,p)
            assert combined==[(0,p)]


if __name__=="__main__":
    main()
