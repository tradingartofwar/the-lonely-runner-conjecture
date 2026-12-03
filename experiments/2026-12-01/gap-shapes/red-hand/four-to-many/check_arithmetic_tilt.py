"""Construct rational witness times and verify them against all actual speeds."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from random import Random


def determinants(values):
    k = len(values)-1
    span = values[-1]-values[0]
    return k*(values[1]-values[0])-span, k*(values[-1]-values[-2])-span


def order_for_tilt(speeds):
    ordered = sorted(speeds)
    trial = ordered.copy()
    trial[0], trial[1] = trial[1], trial[0]
    trial[-1], trial[-2] = trial[-2], trial[-1]
    span = ordered[-1]-ordered[0]
    result = trial if min(map(abs, determinants(trial)))*2 >= span else ordered
    assert min(map(abs, determinants(result)))*2 >= span
    return result


def target(m, red):
    n = len(m)
    k = n-1
    if 0 < red < k:
        furthest = max(red, k-red)
        return F(0), F(1, furthest+1)
    a = ([v-m[0] for v in m] if red == 0 else [m[-1]-v for v in reversed(m)])
    det = k*a[1]-a[-1]
    ux, uy = F(n, det), F(-a[1]-a[-1], det)
    largest = max(abs(v*ux + j*uy) for j,v in enumerate(a))
    eps = 1/(n*(largest+1))
    return (eps*ux) % 1, (F(1,n) + eps*uy) % 1


def check_lineup(m, numerator, denominator):
    n = len(m)
    k = n-1
    eta = F(numerator, denominator)
    assert eta.denominator == denominator and 2*denominator > k*n*(6*n+1)
    speeds = [v+i*eta for i,v in enumerate(m)]
    assert len(set(speeds)) == n
    def norm(value):
        return min(value % 1, -value % 1)
    for r in range(n):
        x, y = target(m, r)
        ideal = min(norm((m[i]-m[r])*x+(i-r)*y) for i in range(n) if i != r)
        assert ideal >= F(1,n) + F(1,n*(6*n+1))
        nearest = round(denominator*(y-eta*x))
        shift = nearest*pow(numerator, -1, denominator) % denominator
        t = x+shift
        if not t:
            t += denominator
        actual = min(norm((v-speeds[r])*t) for i,v in enumerate(speeds) if i != r)
        assert actual >= ideal-F(k, 2*denominator) and actual > F(1,n)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    cases = observers = 0
    def run(raw):
        nonlocal cases, observers
        m = order_for_tilt(raw)
        n = len(m)
        q = (n-1)*n*(6*n+1)//2+1
        for p in (1, -1, 2*q+1):
            assert gcd(p,q) == 1
            check_lineup(m, p, q)
            cases += 1
            observers += n
    for n in range(4, 9):
        for raw in combinations(range(-3, 7), n):
            run(raw)
    rng = Random(123456)
    for n in (9, 16, 31):
        for _ in range(4):
            run([rng.randrange(-10**30, 10**30) for _ in range(n)])
        run([*range(n-1), 10**90])
        run([-10**90, *range(n-1)])
    print(f"{cases:,} rational tilts, {observers:,} red hands checked directly.")


if __name__ == "__main__":
    main()
