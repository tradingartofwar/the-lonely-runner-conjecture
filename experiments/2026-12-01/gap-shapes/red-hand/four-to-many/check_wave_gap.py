"""Exact checks for ARITHMETIC_GAP_FOR_WAVES.md. Python 3.10+, no dependencies."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd


# Opponents, coefficients of G in ascending order, exact score, and
# (limiting pair, lower endpoint of a width-0.000001 enclosure for T).
ROWS = (
    ((1, 2, 3, 4, 5, 7, 12), (1, 2, 2, 2, 2, 1),
     F(696109, 9111), (5, 12), 79324537),
    ((1, 4, 5, 6, 7, 11, 13), (4, 3, -2, -7, -2, 3, 4),
     F(2928239, 40079), (4, 13), 73700484),
    ((2, 6, 7, 8, 10, 13, 14), (5, 2, 6, 2, 2, -1, 1, 0, 0, 0, 1, -1, 2, 2, 6, 2, 5),
     F(3652896, 42155), (7, 10), 86970256),
)


def ticks(v, a, d):
    return tuple(min(a*w % d, -a*w % d) for w in v)


def raw(v):
    ds = {2*w for w in v} | {a+b for a,b in combinations(v, 2)}
    ds |= {abs(a-b) for a,b in combinations(v, 2) if a != b}
    return max(F((d-1)//(len(v)+1), d) for d in ds)


def levels(v):
    for a, b in combinations(v, 2):
        q = (a+b)//gcd(a, b)
        m = (q-1)//(len(v)+1)
        if m:
            yield a, b, q, m


def top_local(v):
    # Merge descending pair levels. In the examples only the top one
    # or two levels are needed. For large gcd, enumerating lifts can cost.
    import heapq
    heap = [(-F(m,q), a,b,q,m) for a,b,q,m in levels(v)]
    heapq.heapify(heap)
    while heap:
        neg, a,b,q,m = heapq.heappop(heap)
        g = gcd(a,b)
        base = pow(a//g, -1, q)*m % q
        for j in range(g):
            u = base+j*q
            if min(ticks(v,u,a+b)) >= g*m:
                return -neg, (a,b), F(u,a+b)
        if m > 1:
            heapq.heappush(heap, (-F(m-1,q), a,b,q,m-1))
    return F(0), None, None


def atan_inv(q):
    s = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(12))
    return s, s+F(1,25*q**25)


a0, a1 = atan_inv(5)
b0, b1 = atan_inv(239)
PI = (16*a0-4*b1, 16*a1-4*b0)  # Machin's formula


def cot_bounds(t):
    # Alternating Taylor bounds, decreasing cotangent on this interval.
    assert 0 < t < F(1,4)
    def partial(x, k, n):
        return sum((-1)**j*x**(2*j+k)/factorial(2*j+k) for j in range(n))
    x, y = (p*t for p in PI)
    return partial(y,0,8)/partial(y,1,9), partial(x,0,9)/partial(x,1,8)


def cube_root(x):
    lo, hi = 0, 10**12
    assert 0 < x < 1
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**3*x.denominator <= x.numerator*10**36:
            lo = m
        else:
            hi = m
    return F(lo,10**12), F(hi,10**12)


def cutoff(a,b,B):
    # Holder conjugate 4/3. Use outward bounds on the sum before inverting.
    x, y = F(a,a+b), F(b,a+b)
    l,h = cot_bounds(B)
    xl,xh = cube_root(x)
    yl,yh = cube_root(y)
    return l**4/(x*xh+y*yh)**3, h**4/(x*xl+y*yl)**3


def product(v, plus=None, p=2, start=(1,)):
    c = list(start)
    for w in v:
        sign = 1 if w == plus else -1
        for _ in range(p):
            d = c+[0]*w
            for j,x in enumerate(c):
                d[j+w] += sign*x
            c = d
    return c


def energy(c):
    return sum(x*x for x in c)


def score(v, G):
    return F(sum(energy(product(v,w,start=G)) for w in v),
             energy(product(v,start=G)))


def corr(c,k):
    return sum(x*y for x,y in zip(c,c[k:]))


def control_replay(v):
    # Autocorrelation of (1-z^4)^1024 from the binomial theorem.
    def calc(w):
        c = product(v, w, 8)
        return comb(2048,1024)*energy(c) + 2*sum(
            (-1)**j*comb(2048,1024+j)*corr(c,4*j)
            for j in range(1,min(1024,(len(c)-1)//4)+1))
    return F(sum(calc(w) for w in v), calc(None))


def no_shorter(v, degree, upper):
    # Sylvester's criterion for S-upper*D on degrees 0 through degree-1.
    # Integer, fraction-free elimination. Each pivot is a leading minor.
    P = product(v)
    Q = [product(v,w) for w in v]
    lags = [upper.denominator*sum(corr(c,k) for c in Q)
            - upper.numerator*corr(P,k) for k in range(degree)]
    A = [[lags[abs(i-j)] for i in range(degree)] for j in range(degree)]
    prev = 1
    for k in range(degree):
        pivot = A[k][k]
        assert pivot > 0
        for i in range(k+1,degree):
            for j in range(k+1,degree):
                x = A[i][j]*pivot-A[i][k]*A[k][j]
                assert x % prev == 0
                A[i][j] = x//prev
        prev = pivot


def cell_audit(v):
    """Optional independent reference, only for small test inputs."""
    zeros = sorted({F(j,x) for x in v for j in range(x+1)})
    best = F(0)
    for l,r in zip(zeros,zeros[1:]):
        c = (l+r)/2
        # At height h, all left time constraints must precede all right ones.
        h = min(F(x*(int(y*c)+1)-y*int(x*c),x+y) for x in v for y in v)
        if h < F(1,len(v)+1):
            best = max(best,h)
    return best


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so checks are enabled.")
    for i,(v,G,expected,pair,scaled) in enumerate(ROWS):
        B = max(F(m,q) for a,b,q,m in levels(v))
        assert raw(v) == B == top_local(v)[0] == F(2,17)
        L, U = F(scaled,10**6), F(scaled+1,10**6)
        bounds = {(a,b):cutoff(a,b,F(m,q)) for a,b,q,m in levels(v)}
        assert L < bounds[pair][0] <= bounds[pair][1] < U
        assert all(l > U for ab,(l,h) in bounds.items() if ab != pair)
        R = score(v,G)
        assert R == expected and cot_bounds(B)[1]**4 < R < L
        no_shorter(v,len(G)-1,U)
        print(v, 'B', B, 'pair', pair, 'degree', len(G)-1, 'R', R,
              'T in', (float(L),float(U)))
        if i < 2:
            assert min(ticks(v,1,8)) == 1
            r8 = control_replay(v)
            assert r8 < F(64,25)**16 < cot_bounds(B)[0]**16
            common = tuple((-1)**(j//4) if j%4 == 0 else 0 for j in range(61))
            assert cot_bounds(B)[1]**4 < score(v,common) < L
            print('  p=8 replay', float(r8), 'common p=2', score(v,common))
        else:
            assert min(ticks(v,1,8)) == 0 and min(ticks(v,4,15)) == 2
    A, C = ROWS[0][0], ROWS[1][0]
    assert ticks(A,3,17) == (3,6,8,5,2,4,2)
    assert ticks(C,8,17) == (8,2,6,3,5,3,2)
    assert ticks(C,6,17) == (6,7,4,2,8,2,7)
    near = (1,2,3,4,5,6,12)
    assert raw(near) == F(2,17) and ticks(near,3,17)[5] == 1
    assert top_local(near) == (F(1,9),(4,5),F(7,9))
    # Nontrivial lifts and a three-way active tie at the qualifying edge.
    assert top_local(tuple(2*w for w in A))[0] == F(2,17)
    assert ticks((1,3,5),1,4) == (1,1,1)
    import sys
    if '--audit' in sys.argv:
        n = 0
        for k in range(2,8):
            for v in combinations(range(1,13),k):
                assert cell_audit(v) == top_local(v)[0], v
                n += 1
        assert n == 3289
        print('Independent local-peak comparisons:', n)
    print('All exact comparisons passed.')


if __name__ == '__main__':
    main()
