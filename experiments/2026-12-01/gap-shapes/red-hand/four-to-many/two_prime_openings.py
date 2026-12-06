"""Exact witnesses for the four-class million-original-hand theorem."""
from array import array
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, floor, isqrt

from adaptive_exterior import near_exterior
from adaptive_far import far_witness
from adaptive_returns import absorb, joint_shift, pick_clear_time
from midpoint_hole import hole_witness


P = 500_009
SMALL = 36_000
MAX_MULTIPLE = 400_000
# Lower and upper prime bounds, boxes per axis, and minimum large-class population.
CASES = {
    4: (970_000, 975_000, 51, 36_000),
    5: (955_100, 960_000, 26, 45_000),
    6: (916_100, 921_000, 13, 84_000),
    7: (871_100, 874_000, 8, 129_000),
}


@lru_cache(None)
def primes(groups):
    low,high,_,_ = CASES[groups]
    return tuple(b for b in range(low+1,high,2)
                 if all(b%d for d in range(3,isqrt(b)+1,2)))


@lru_cache(maxsize=3)
def _inverses(b):
    """Field inverses modulo the prime b, shared across all speeds in a witness."""
    inverse = array('I',[0])*b
    inverse[1] = 1
    for r in range(2,b):
        inverse[r] = b-(b//r)*inverse[b%r]%b
    return inverse


def near_zero_row(steps, boxes):
    """Find a nonzero row where all opposing labels return near zero together."""
    radius = (P-1)//boxes
    normalize = pow(steps[0],-1,P)
    # Changing sign preserves the test, so it suffices to try positive first ticks.
    for first in range(1,radius+1):
        u = first*normalize%P
        if all(min(r,P-r)<=radius for r in (u*c%P for c in steps[1:])):
            return u
    raise ArithmeticError('Simultaneous return not found')


def large_class_witness(clock, additions, red):
    """Construct a rational witness and return the prime, row, chosen lift, and certified lift count."""
    p, n, k = clock.p, clock.n, len(additions)
    red = F(red)
    if red.denominator != 1 or int(red) % p not in clock.columns:
        raise ValueError("Expected an integer red hand in an original residue class")
    red = int(red)
    if 4 * max(clock.low-red, red-clock.high, 0) > p*p:
        raise ValueError("Expected a red hand near the original speed interval")
    groups = len(clock.columns)
    _,bmax,boxes,hmin = CASES[groups]
    if len(clock.columns[red%p])<hmin:
        raise ValueError('The population is below the large-class bound')
    ruler = F(1,n)
    upper = F(1,5000*p)
    deltas = [F(v)-red for v in additions if v!=red]
    period,low,high = absorb(deltas,k)
    # A low difference divisible by the selected prime can then be cleared
    # by moving the offset, even if varying the final index does not move it.
    modest = [abs(d.numerator) for d in low if abs(d)<=MAX_MULTIPLE*bmax*p]
    b = next(b for b in primes(groups) if all(v%b for v in modest))
    other = [(label,column) for label,column in clock.columns.items() if label!=red%p]
    u = near_zero_row([(label-red)%p for label,_ in other],boxes)
    j = (u-1)*pow(period*b,-1,p)%p
    row = 1+period*b*j
    fixed = [abs(d)/(b*p) for d in low if period*d%b==0]
    y = pick_clear_time(F(0),upper,(),ruler,extra=[(s,s*row,ruler) for s in fixed])
    scaled = (row+y)/p

    # In units of 1/b, an old hand can cover only the nearest integer on this row.
    inverse = _inverses(b)
    inv_period = pow(period,-1,b)
    bad = bytearray(b)
    bad[-pow(period*p,-1,b)%b] = 1
    num,den = scaled.as_integer_ratio()
    for _,column in other:
        for v in column:
            d = v-red
            if d%b:
                raw = d*num
                nearest = (2*raw+den)//(2*den)
                if abs(raw-nearest*den)*n < b*den:
                    bad[-nearest*inverse[d%b]*inv_period%b] = 1
    for d in low:
        step = int(period*d)%b
        if step:
            baseline = d*scaled
            for h in range(floor(baseline-b*ruler)+1,ceil(baseline+b*ruler)):
                bad[-h*inverse[step]%b] = 1
    i = bad.index(0)
    t = joint_shift((scaled+period*i)/b,period,high,ruler,k)
    return t,(b,j,i,bad.count(0))


def group_witness(clock, additions, red):
    """Dispatch all red observers for the four-class theorem and its tabulated extensions."""
    g = len(clock.columns)
    if (clock.p!=P or g not in CASES or not 2<=clock.k<=22
            or len(additions)!=clock.k or clock.n!=1_000_000+clock.k):
        raise ValueError('Expected one of the million-original-hand parameter sets')
    if g!=4 and min(map(len,clock.columns.values()))<CASES[g][3]:
        raise ValueError('This clock is outside the tabulated population bounds')
    w = F(red)
    if 4*max(clock.low-w,w-clock.high,0) >= P*P:
        return far_witness(clock,additions,w)
    if w.denominator!=1 or int(w)%P not in clock.columns:
        return near_exterior(clock,additions,w)
    w = int(w)
    if g==4 and len(clock.columns[w%P]) <= SMALL:
        return hole_witness(clock,additions,w)
    return large_class_witness(clock,additions,w)[0]
