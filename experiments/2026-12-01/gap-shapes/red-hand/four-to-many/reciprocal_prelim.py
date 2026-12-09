"""Single-arc and sparse-class witnesses before the reciprocal-slot argument."""
from fractions import Fraction as F
from itertools import count
from math import ceil

from adaptive_near import _arc
from adaptive_returns import absorb, eta, joint_shift, pick_clear_time, simultaneous_multiple
from midpoint_hole import _folded_ranges


def _sparse_mask(column, red, anchor, period, x, p, n):
    """Mark precisely the rotations spoiled by the individual sparse opponents."""
    blocked = bytearray(p)
    inverse = pow(-period*(column[0]-red), -1, p)
    # z=-B*c*j modulo p. All integer z in (d*(a+x)-p/N, d*(a+x)+p/N)
    # have a forbidden rotation, and equality at an endpoint remains safe.
    denominator = x.denominator*n
    origin = (anchor*x.denominator+x.numerator)*n
    radius = p*x.denominator
    for speed in column:
        center = (speed-red)*origin
        first = (center-radius)//denominator+1
        last = (center+radius-1)//denominator
        for z in range(first,last+1):
            blocked[(z*inverse) % p] = 1
    return blocked


def _offsets(lower, upper, obstacles):
    """Try one certified offset, followed by a dense enumeration if necessary."""
    first = pick_clear_time(lower,upper,(),lower,extra=obstacles)
    yield first
    for depth in count(1):
        divisions = 1 << depth
        for odd in range(1,divisions,2):
            x = lower+(upper-lower)*F(odd,divisions)
            if x != first and all(radius <= (c*x+phase)%1 <= 1-radius
                                  for c,phase,radius in obstacles):
                yield x


def preliminary_witness(clock, additions, red):
    """Return a certified witness, or None if neither preliminary budget applies."""
    p,n,k = clock.p,clock.n,len(additions)
    red = F(red)
    if red.denominator != 1 or int(red)%p not in clock.columns or p <= k:
        return None
    red = int(red)
    outer = [col for label,col in clock.columns.items() if label != red%p]
    if len(outer) != 2 or (outer[0][0]+outer[1][0]-2*red)%p:
        return None
    rho = F(1,n)
    upper = 33*rho/32
    own = clock.columns[red%p]
    max_h = max(abs(own[0]-red), abs(own[-1]-red))//p
    if max_h*upper > 1-rho:
        return None

    increments = [F(v)-red for v in additions if v != red]
    period,low,high = absorb(increments,k)
    rotating = [d for d in low if period*d%p]
    fixed = [abs(d/p) for d in low if period*d%p == 0]
    clearance = eta(k)
    if clearance <= rho:
        return None
    fixed_loss = 2*len(fixed)*rho*(1+33/(clearance-rho))
    if fixed_loss >= 1:
        return None
    rotate_loss = len(rotating)*ceil(2*p*rho)
    ((lo,hi),) = _folded_ranges(clock,red)
    sparse = None
    if ceil((hi-lo)*upper+2*p*rho)+rotate_loss >= p:
        sparse,other = sorted(outer,key=len)
        lo,hi = other[0]-red,other[-1]-red
        extra_budget = (6*p)//1000
        total = len(sparse)+extra_budget+ceil((hi-lo)*upper+2*p*rho)+rotate_loss
        if total >= p or n <= p:
            return None
        # A second grid hit requires |d|*upper>1-p/N. Its fractional
        # offset window has length gamma, so its average multiplicity cost
        # is at most gamma*(1+33*N/(N-p)) for each sparse old speed.
        gamma = max(0,2*p*rho-1)
        extra_mean = len(sparse)*gamma*(1+F(33*n,n-p))
        if fixed_loss+extra_mean/(extra_budget+1) >= 1:
            return None

    anchor = simultaneous_multiple([c for c in fixed if c.denominator != 1])
    obstacles = []
    for c in fixed:
        margin = 1-rho if c.denominator == 1 else clearance-rho
        if c*upper > margin:
            obstacles.append((c,c*anchor,rho))
    for x in _offsets(rho,upper,obstacles):
        blocked = _sparse_mask(sparse,red,anchor,period,x,p,n) if sparse is not None else None
        packets = [_arc(lo,hi,0,anchor,x,period,p)]
        packets.extend(_arc(d,d,0,anchor,x,period,p) for d in rotating)
        for j in range(p):
            if blocked is not None and blocked[j]:
                continue
            for origin,width,step,den in packets:
                start = (origin+j*step)%den
                if n*start < den or n*(start+width) > (n-1)*den:
                    break
            else:
                return joint_shift((anchor+period*j+x)/p,period,high,rho,k)
