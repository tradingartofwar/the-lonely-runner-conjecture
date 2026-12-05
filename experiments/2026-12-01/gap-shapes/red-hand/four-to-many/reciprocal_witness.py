"""Exact rational witness on the two-dimensional midpoint grid."""
from fractions import Fraction as F
from bisect import bisect_left
from math import ceil

from adaptive_returns import absorb, joint_shift, pick_clear_time, simultaneous_multiple
from midpoint_hole import _choose_fold, _context, _solve, midpoint_clock_witness


def signed_slots(clock, red, c):
    """Bit h permits every opposing speed in that slot to move away from red."""
    p = clock.p
    q = p*p
    pos = bytearray([255])*((p+7)//8)
    neg = pos.copy()
    masks = tuple(255 ^ (1 << bit) for bit in range(8))
    for label,column in clock.columns.items():
        if label == red%p:
            continue
        sign = 1 if (label-red)%p == c else -1
        for v in column:
            f = sign*(v-red)
            h = ((f-c)//p)%p
            byte,bit = h//8,h%8
            if 1000*f < 161*q:
                pos[byte] &= masks[bit]
            if 1000*f > -161*q:
                neg[byte] &= masks[bit]
    full = (1 << p)-1
    return int.from_bytes(pos,'little') & full, int.from_bytes(neg,'little') & full


def _clear(value, ruler):
    r = value%1
    return ruler <= r <= 1-ruler


def _own_critical_ok(column,red,p,u,U,y,ruler):
    # With |h|<=5p/4 every noncritical base tick is at least two ticks
    # from zero; even its largest possible drift leaves more than one ruler.
    lo,hi = (column[0]-red)//p,(column[-1]-red)//p
    for residue in (0,u,-u):
        h = lo+(residue-lo)%p
        while h <= hi:
            if h and not _clear(F(h,p)*(U+y),ruler):
                speed = red+h*p
                i = bisect_left(column,speed)
                if i<len(column) and column[i] == speed:
                    return False
            h += p
    return True


def reciprocal_witness(clock, additions, red):
    """Try all admissible paired slots. Guaranteed in the residual theorem regime."""
    red,column,_ = _context(clock,additions,red)
    p,n,k = clock.p,clock.n,len(additions)
    q = p*p
    ruler = F(1,n)
    labels = [(s-red)%p for s in clock.columns if s != red%p]
    if len(labels)!=2 or sum(labels)!=p:
        raise ValueError('Expected a modular midpoint observer')
    c = min(labels)
    positive,negative = signed_slots(clock,red,c)
    if not positive or not negative:
        raise ValueError('No signed pair of slots available')
    deltas = tuple(F(v-red) for v in additions if v != red)
    period,low,high = absorb(deltas,k)
    fixed = [abs(d)/q for d in low if (period*d)%q == 0]
    first_digit = [d for d in low if (period*d)%p==0 and (period*d)%q]
    second_digit = [d for d in low if (period*d)%p]
    anchor = simultaneous_multiple([d for d in fixed if d.denominator != 1])
    y = pick_clear_time(ruler,65*ruler/64,(),ruler,
                        extra=[(d,d*anchor,ruler) for d in fixed])
    inverse_c = pow(c,-1,p)
    inverse_period = pow(period,-1,p)
    inverse_step = inverse_c*inverse_period % p
    mask = (1 << p)-1
    for remainder in range(ceil(F(42*p,100)), 58*p//100+1):
        U = remainder*inverse_c % p
        u = pow(U,-1,p)
        if 1000*min(u,p-u) < 16*p:
            continue
        if not _own_critical_ok(column,red,p,u,U,y,ruler):
            continue
        alpha = (U-anchor)*inverse_period % p
        start = anchor+period*alpha
        base = (start+y)/q
        if any(not _clear(d*base,ruler) for d in first_digit):
            continue
        # Rotate the negative mask so its bit h-u moves to bit h.
        pairs = positive & (((negative << u) & mask) | (negative >> (p-u)))
        while pairs:
            bit = pairs & -pairs
            h = bit.bit_length()-1
            j = ((remainder-(c+p*h)*start)//p)*inverse_step % p
            t = base+F(period*j,p)
            if all(_clear(d*t,ruler) for d in second_digit):
                return joint_shift(t,period,high,ruler,k)
            pairs ^= bit
    raise ValueError('No reciprocal-grid witness found')


def all_red_witness(clock, additions, red):
    """Cover every red in the three-class family via the applicable certificate."""
    from reciprocal_prelim import preliminary_witness

    p = clock.p
    if (p!=500009 or not 2<=clock.k<=22 or clock.n!=1000000+clock.k
            or len(clock.columns)!=3):
        raise ValueError('Expected the three-class million-original-hand parameters')
    w = F(red)
    if (4*max(clock.low-w,w-clock.high,0)>=p*p or w.denominator!=1
            or w%p not in clock.columns or (sum(clock.columns)-3*w)%p):
        return midpoint_clock_witness(clock,additions,w)
    w,column,slots = _context(clock,additions,w)
    try:
        b,wide = _choose_fold(column,slots,w,p,True)
    except ValueError:
        pass
    else:
        return _solve(clock,additions,w,b,wide,column)
    t = preliminary_witness(clock,additions,w)
    if t is not None:
        return t
    return reciprocal_witness(clock,additions,w)
