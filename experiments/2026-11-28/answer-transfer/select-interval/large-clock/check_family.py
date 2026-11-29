"""Exact finite checks accompanying the general two-band argument."""
from fractions import Fraction as F


def clearance_numerator(speeds, t):
    a, b = t.numerator, t.denominator
    return min(min((v * a) % b, (-v * a) % b) for v in speeds)


def verify(n):
    speeds = (2, *range(8, n + 1), *range(2*n - 1, 2*n + 4))
    if len(set(speeds)) != n - 1:
        raise ArithmeticError(("runner count", n))
    c, d = 2*n - 1, 2*n + 3
    start, end, peak = F(n+1, n*c), F(2*n-1, n*d), F(2, 2*n+5)
    # Direct phases check every opponent at both included endpoints and the peak.
    for time, expected in ((start, F(1,n)), (end, F(1,n)), (peak, F(4,2*n+5))):
        actual = F(clearance_numerator(speeds, time), time.denominator)
        if actual != expected:
            raise ArithmeticError((n, time, actual, expected))
    # All times before start are covered by the first two blocking intervals.
    gate = F(1, 2*n)
    if not F(n-1,n*c) < gate < start < peak < end:
        raise ArithmeticError(("phase order", n))
    return start, peak


if __name__ == "__main__":
    for n in range(9, 1001):
        first, peak = verify(n)
        if n in (9, 1000):
            print(f"N={n}: meeting 1/{2*n-1}, earliest {first}, local peak at {peak}")
    print("Checked all 992 sizes from 9 through 1,000.")
