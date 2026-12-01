"""The full-period best clearance is a separate outcome from first-opening success."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from verify import read, write
from lonely_runner.checker import exact_maximum, feasible_intervals


def peak(rates):
    # At a peak the lower envelope turns from increasing to decreasing.
    # Opposite slopes from a,b meet when (a+b)t is integral; a=b covers an apex.
    best = F(0)
    first = None
    for den in sorted({a + b for a, b in combinations_with_replacement(rates, 2)}):
        for num in range(1, den//2 + 1):
            residues = [num*v % den for v in rates]
            nearest = min(min(x, den - x) for x in residues)
            if nearest*best.denominator < best.numerator*den:
                continue
            value, t = F(nearest, den), F(num, den)
            if value > best or first is None or t < first:
                best, first = value, t
    return best, first


def main():
    rows = read("scores.csv")
    checks = []
    for i, r in enumerate(rows):
        speeds = tuple(map(int, r["speeds"].split()))
        observer = int(r["observer"])
        rates = sorted({abs(v - observer) for v in speeds if v != observer})
        best, first = peak(rates)
        assert (first, first) in feasible_intervals(rates, best)
        # Possible peak denominators are at most 2*max(rates).
        step = F(1, (2*max(rates))**2)
        assert not feasible_intervals(rates, best + step)
        if i % 97 == 0:
            assert exact_maximum(rates).value == best
        checks.append(dict(panel=r["panel"], speeds=r["speeds"], observer=observer,
                           found_in_four=int(bool(r["budget_interval"])), first=r["first"],
                           threshold=F(1, len(speeds)), peak=best, first_peak=first,
                           multiple_of_threshold=len(speeds)*best))
    write("peak-scores.csv", checks)


if __name__ == "__main__":
    main()
