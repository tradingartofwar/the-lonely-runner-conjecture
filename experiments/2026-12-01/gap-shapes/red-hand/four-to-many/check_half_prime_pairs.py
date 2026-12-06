"""Exact checks for diagonal pairs of holes and a one-sided insertion window."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def clearance(speeds, red, time):
    return min(min(value % 1, (-value) % 1)
               for speed in speeds if speed != red
               for value in [(speed - red) * time])


def raw_grid(p, speeds, red):
    n = len(speeds)
    return {a for a in range(1, p)
            if all(n * min((a*(v-red)) % p, (-a*(v-red)) % p) >= p
                   for v in speeds if v != red)}


def hole_grid(p, speeds, red):
    if any(v != red and (v-red) % p == 0 for v in speeds):
        return set()
    labels = {v % p for v in speeds}
    return {pow(x, -1, p) for x in range(1, p)
            if (red+x) % p not in labels and (red-x) % p not in labels}


def census():
    total = 0
    for p in (3, 5, 7, 11, 13):
        n = (p+1)//2
        hist = [0, 0, 0]
        for A in combinations(range(p), n):
            failed = []
            for w in A:
                good = raw_grid(p, A, w)
                assert good == hole_grid(p, A, w)
                if not good:
                    failed.append(w)
            assert len(failed) <= 2
            if len(failed) == 2:
                x,y = failed
                assert {(x-2*i*(y-x)) % p for i in range(n)} == set(A)
            hist[len(failed)] += 1
        pairs = comb(p, 2)
        incidence = p*2**(n-1)
        assert hist == [comb(p,n)-incidence+pairs, incidence-2*pairs, pairs]
        total += sum(hist)
        print(f'p={p}, N={n}, residue sets with 0/1/2 failed reds: {hist}')
    # Cover arbitrary independent lifting and a singleton red with other collisions.
    for p, speeds in ((11, (-22,1,12,24,38,74)), (7,(0,1,6,7)), (7,(0,1,6,2,3))):
        for w in speeds:
            assert raw_grid(p, speeds, w) == hole_grid(p, speeds, w)
    assert not raw_grid(7, (0,1,6,2,3), 0)
    assert clearance((0,1,6,2,3), 0, F(1,5)) == F(1,5)
    print(f'{total} residue sets checked by independent physical-grid arithmetic.')



def pair_crossings():
    count = 0
    for p in (5, 7, 11):
        n = (p+1)//2
        for choices in combinations(range(1, 2*p), n-1):
            if len({min(v%p,(-v)%p) for v in choices} - {0}) != n-1:
                continue
            M = max(choices)
            a = pow(M,-1,p)
            e = next(v for v in choices if (v*a)%p in (2,p-2))
            speeds = (0,*choices)
            if a*e%p == p-2:
                m, remainder = divmod(a*(M+e)+1,p)
                assert remainder == 0
                t = F(m,M+e)
                assert clearance(speeds,0,t) == F(2*M+e,p*(M+e))
                assert (clearance(speeds,0,t)>=F(1,n)) == (M >= (n-1)*e)
            else:
                t = F(a,p)+(F(1,n)-F(1,p))/M
                assert clearance(speeds,0,t) == F(1,n)
            count += 1
    assert clearance((0,2,8,10),0,F(13,18)) == F(2,9)
    assert clearance((0,2,8,10),0,F(1,6)) == F(1,3)
    print(f'{count} physical pair moves checked exactly.')


def base_holes(p):
    b = isqrt(p-1)+1
    return b, set(range(b)) | set(range(b, p, b))


def base_numerator(p, b, red):
    high, low = divmod((2*red) % p, b)
    high *= b
    assert (low + high - 2*red) % p == 0 and low != high
    return pow((low-red) % p, -1, p)


def million_replay():
    p, n = 2_000_003, 1_000_002
    assert prime(p)
    b, holes = base_holes(p)
    labels = []
    for v in range(p):
        if v not in holes:
            labels.append(v)
            if len(labels) == n:
                break
    assert (b, len(holes), len(labels)) == (1415, 2828, n)
    for red in labels:
        a = base_numerator(p, b, red)
        step = pow(a,-1,p)
        assert (red-step)%p in holes and (red+step)%p in holes
    scale = 10**52
    def raw_speed(i, z):
        return z+p*((i%1009-504)*scale + i*i)
    for index in (0, n//3, n//2, n-1):
        label = labels[index]
        red = raw_speed(index, label)
        a = base_numerator(p, b, red)
        nearest = p
        for i,z in enumerate(labels):
            if i != index:
                tick = a*(raw_speed(i,z)-red) % p
                nearest = min(nearest,tick,p-tick)
        assert nearest*n >= p
    print(f'{n:,} exact modular red certificates verified, with four direct full-clock replays.')


def core_window(core, red, p):
    n = len(core)+1
    assert n >= 3 and p == 2*n-1 and prime(p)
    assert len({v%p for v in core}) == len(core)
    differences = [abs(v-red) for v in core if v!=red]
    slots = [[] for _ in range(n)]
    def shell(d):
        return min(d%p,(-d)%p)
    for d in differences:
        slots[shell(d)].append(d)
    r = next(r for r in range(1,n) if not slots[r] and len(slots[shell(2*r)])<=1)
    a = pow(r,-1,p)
    sign = 1
    for d in slots[shell(2*r)]:
        sign = 1 if d*a%p == 2 else -1
    start = 1+F(a,p)
    stop = start+sign*(F(3,p)-F(1,n))/max(differences)
    return min(start,stop), max(start,stop)


def insertion_replay():
    count = 0
    for p in (5,7,11):
        n = (p+1)//2
        for labels in combinations(range(p),n-1):
            core = [v+p*((v%3)-1) for v in labels]
            W = max(core)-min(core)
            A = F(2*p*W,n+1)
            for newcomer in (max(core)+A, min(core)-A-F(1,37)):
                speeds = [*core,newcomer]
                for red in core:
                    lo,hi = core_window(core,red,p)
                    d = abs(newcomer-red)
                    rho = F(1,n)
                    val = d*lo
                    t = lo if min(val%1,(-val)%1)>=rho else ((val+rho)//1+rho)/d
                    assert lo<=t<=hi and clearance(speeds,red,t)>=rho
                    count += 1
                gap = min(abs(newcomer-v) for v in core)
                t = 1/(2*gap+W)
                assert clearance(speeds,newcomer,t)>=F(1,n)
                count += 1
    print(f'{count} exact old-red and added-red insertion witnesses.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    census()
    pair_crossings()
    insertion_replay()
    million_replay()
