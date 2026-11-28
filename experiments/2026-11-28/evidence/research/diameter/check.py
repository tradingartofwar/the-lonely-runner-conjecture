"""Exact checks for the two-newcomer certificate and its eighth-grid control."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random

DELTA = F(1, 18)


def distance(value):
    return min(value % 1, (-value) % 1)


def half_round_up(value):
    return floor(value + F(1, 2))


def middle_time(m, d, r):
    return (ceil(F(r, 18*d)-F(17, 18)) + F(17, 18))/r


def balanced_time(m, d, r):
    q = next(q for q in range(2, 8) if d % q)
    return F(1, q) + F(1, q*(2*r-m))


def cluster_time(m, d, r):
    coarse = F(half_round_up(F(m, 2*d)), m)
    return (floor(r*coarse)+F(1, 2))/r


def certificate(m, d, r, h):
    if 3*d > 8*m:
        assert F(5, 2*m)-F(7, r)-F(2, d) > 0
        return 'duration', None
    if 23*d >= 2*m:
        t = middle_time(m, d, r)
        assert F(1, 18*d) <= t <= min(F(17, 18*d), F(8, 9*m))
        return 'middle', t
    if d % 420:
        return 'balanced', balanced_time(m, d, r)
    if d % 840 == 420 and r >= 5*m:
        return 'eighth', F(1,8)+F(1,8*(2*r-m))
    t = middle_time(m, d, r)
    if F(1,18*d) <= t <= min(F(17,18*d), F(8,9*m)):
        return 'exact_middle', t
    if 2*h <= d:
        return 'cluster', cluster_time(m, d, r)
    return 'uncovered', None


def main():
    rng = Random(20261128)
    counts = dict.fromkeys(('balanced', 'middle', 'duration', 'eighth', 'exact_middle', 'cluster', 'uncovered'), 0)
    # Exact substitution on boundary, transition, huge, and mixed-scale cases.
    for m in [15, 70, 105, 157, 158, 314, 315, 419, 420, 4829, 4830, 4831,
              5000, 5016, 5017, 6728, 10000, 20001, 1000000, 10**30+16]:
        h = min(210, m//2)
        candidates = sorted(set(range(h+1)) | set(range(m-h, m+1)))
        p_core = {0, m, *rng.sample(candidates[1:-1], 14)}
        for d in set([1, 7, 420, 840, 1260, 420*100, 2*m//23, ceil(F(2*m,23)), 2*m//23+1,
                      8*m//3, 8*m//3+1, 17*m]):
            if d <= 0:
                continue
            for x in (4*m, 4*m+1, 5*m-1, 5*m, 67*m):
                for r in (x, x+d):
                    branch, t = certificate(m, d, r, h)
                    counts[branch] += 1
                    assert branch != 'uncovered'
                    if t is not None:
                        assert min(distance(v*t) for v in {d, *(r-p for p in p_core)}) >= DELTA
                        if branch == 'cluster':
                            assert all(distance((r-p)*t) >= DELTA for p in candidates)
    print('Finite arithmetic controls:', counts)
    for r in (19324,19744):
        t = middle_time(4831,420,r)
        assert r*t%1 == F(17,18) and 4831*t <= F(8,9) and DELTA <= 420*t <= 1-DELTA
        print(f'M=4831, d=420, R={r}: arbitrary-core witness {t}')
    r=22261; m=5017; d=420
    assert certificate(m,d,r,1000)[0] == 'uncovered'
    for r in range(4*5016,5*5016+1):
        t=middle_time(5016,420,r)
        assert F(1,18*420)<=t<=min(F(17,18*420),F(8,9*5016))
    # The eight-residue control. Bounds for the full neighborhoods are analytic.
    m = 6728
    d = 420
    p_core = sorted({*range(8), *(m-j for j in range(8))})
    for r in (4*m, 4*m+d):
        t = cluster_time(m, d, r)
        clearance = min(distance(v*t) for v in {d, *(r-p for p in p_core)})
        assert clearance >= DELTA
        print(f'M={m}, d={d}, R={r}: t={t}, minimum={clearance}')
    r = 4*m
    for a, j in product(range(1, 9, 2), range(-100, 101)):
        s = F(j,101*3528)
        t = F(a,8)+s
        assert min(distance((r-p)*t) for p in p_core) <= F(3,56) + 7*abs(s) < DELTA
    print('804 strict odd-eighth neighborhood controls passed.')


if __name__ == '__main__':
    main()
