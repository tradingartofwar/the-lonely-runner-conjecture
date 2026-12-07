"""Independent numerical nominations and rigorous rational factor certificates."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import cos, pi, prod, ceil
import numpy as np
from barrier_replay import RULES, frozen
from retry import HERE, clocks, score, grid
from fresh_replay import factor


def atan_interval(q):
    # Alternating arctan(1/q), 20 terms and first omitted term.
    lo = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(20))
    return lo, lo + F(1, 41*q**41)


a,b = atan_interval(5)
u,v = atan_interval(239)
P = F(314159265358979323846, 10**20)
assert P < 16*a-4*v < 16*b-4*u < P+F(1,10**20)


@lru_cache(None)
def sine(n, k):
    # Approximate sin(2 pi k/n) with error < 10^-18, using |sin'| <= 1.
    r = (k+n//2) % n - n//2
    x = P*2*r/n
    term = total = x
    for i in range(1,21):
        term *= -x*x/((2*i)*(2*i+1))
        total += term
    assert abs(term*x*x/(42*43)) + F(1,10**20) < F(1,10**18)
    return total


def bounds(c, modes, coeff):
    # For difference d>0 only speeds v dividing d contribute, with
    # Fourier coefficient sin(2 pi (d/v)/N)/(pi (d/v)).
    norm = sum(x*x for x in coeff)
    terms = Counter()
    for i,f in enumerate(modes):
        for j in range(i):
            d = f-modes[j]
            for speed in c.speeds:
                k,r = divmod(d,speed)
                if not r:
                    terms[k % c.n] += F(2*coeff[i]*coeff[j], k*norm)
    diag = F(2*len(c.speeds), c.n)
    center = diag + sum(t*sine(c.n,k) for k,t in terms.items())/P
    # |sin/pi - approx/P| <= 10^-18/P + |pi-P|/(pi P) < 10^-18.
    error = sum(map(abs,terms.values())) * F(1,10**18)
    return center-error,center+error


def fit(c, generators, times):
    modes = {0}
    for v in generators:
        modes |= {x+v for x in modes}
    f = np.array(sorted(modes))
    d = f[:,None]-f[None,:]
    matrix = sum(np.where(d%v == 0, (2/c.n)*np.sinc(2*d/(v*c.n)), 0.) for v in c.speeds)
    vec = np.linalg.eigh(matrix)[1][:,0]
    coeff = np.rint(1024*vec/max(abs(vec))).astype(int)
    values = abs(np.exp(2j*np.pi*np.outer(times,f)) @ coeff)**2 / (coeff @ coeff)
    return values, bounds(c, f.tolist(), coeff.tolist())


def peaks(ticks, values):
    rank = lambda i: (-values[i], ticks[i].denominator, ticks[i].numerator)
    indices = range(len(ticks))
    high = [i for i in indices if values[i] >= max(values[max(0,i-1):i+2])]
    order = sorted(high, key=rank) + sorted(set(indices)-set(high), key=rank)
    return [ticks[i] for i in order[:2]]


def calculate(c,fits,ticks):
    times = np.array(list(map(float,ticks)))
    (first,b1),(second,b2) = [fit(c,f[0],times) for f in fits]
    omitted = sorted(set(c.speeds)-set(fits[0][0]))
    barrier = [prod(1-cos(2*pi*((v*t.numerator % t.denominator)/t.denominator))
                    for v in omitted) for t in ticks]
    return (first, first*second, first*barrier), (b1,b2)


def main():
    for label,file,t,gap in [('13-L3','additive','8/17','3/17'),('17-O1','fresh','4/29','3/29')]:
        c = next(x for x in clocks(HERE/(file+'-panel.tsv')) if x.case==label)
        rem = set(c.speeds)
        ticks = grid(c.q)
        values,_ = calculate(c,[factor(rem),factor(rem)],ticks)
        assert peaks(ticks,values[2])[0] == F(t)
        assert score(c,'barrier',F(t),None)['gap1'] == F(gap)
    for c,g,r,fits,ticks in frozen():
        values,intervals = calculate(c,fits,ticks)
        for j,(lo,hi) in enumerate(intervals,1):
            assert (hi < 1 and r[f'cert{j}']=='1') or (lo >= 1 and r[f'cert{j}']=='0')
            upper = F(r[f'upper{j}'])
            assert hi <= upper, (c.case,j,float(hi),upper)
            if ceil(lo*100000) != upper*100000:
                print(c.case,j,'conservative bound',float(hi),upper)
        for name,weights in zip(RULES,values,strict=True):
            eligible = intervals[0][1]<1 or (name=='product' and intervals[1][1]<1)
            picks = peaks(ticks,weights) if eligible and max(weights)>0 else []
            frozen_picks = [F(r[name+'_'+i]) for i in ('first','second') if r[name+'_'+i]!='-']
            assert picks == frozen_picks, (c.case,name,picks,frozen_picks)
        print(c.case,'rankings and both bounds verified')


if __name__ == '__main__':
    main()
