"""Exact finite remainder for both two-coordinate families."""
from fractions import Fraction
from math import gcd
from challenge import distance
from scale_check import twice
from sumsets import antipode, measures, width


def finite_bounds(family, required_area):
    stats = dict(cores=0, above_by_measure=0, direct_speed_trials=0)
    result = []
    for b in range(2, 90):
        for a in range(1, b):
            if gcd(a, b) != 1:
                continue
            core = (a, b, a+b) if family == "sum" else (b-a, b, b+a)
            period, sums = twice(core, 5)
            stats["cores"] += 1
            if measures(sums, period) > required_area:
                stats["above_by_measure"] += 1
                continue
            span = width(sums, period)
            assert span > 0
            for w in range(1, (period+span-1)//span):
                stats["direct_speed_trials"] += 1
                if antipode(sums, period, w) is None:
                    peak = max(distance(w*t, period) for piece in sums for t in piece)
                    result.append((core, w, Fraction(peak, period)))
    return stats, result


if __name__ == "__main__":
    for family, required_area in (("sum", Fraction(9, 10)),
                                  ("progression", Fraction(9, 10)),
                                  ("progression", Fraction(14, 15))):
        stats, cases = finite_bounds(family, required_area)
        print(family, required_area, stats, flush=True)
        for core, speed, value in cases:
            print(" ", core, speed, value, "retained" if speed in core else "distinct")
