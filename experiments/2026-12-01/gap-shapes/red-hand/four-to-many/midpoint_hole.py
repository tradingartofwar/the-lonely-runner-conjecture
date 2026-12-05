"""Fold the clock at a missing relative speed in an original residue class."""
from bisect import bisect_left
from fractions import Fraction as F
from math import isqrt, lcm

from adaptive_returns import absorb, eta, joint_shift, pick_clear_time, simultaneous_multiple


NARROW_MAX = 240_000
WIDE_MAX = 487_000
MAX_MULTIPLE = 4_000


def _prime_divisors(value):
    for prime in range(2, isqrt(value)+1):
        if value % prime == 0:
            yield prime
            while value % prime == 0:
                value //= prime
    if value > 1:
        yield value


def _context(clock, additions, red):
    p,k = clock.p,len(additions)
    red = F(red)
    if red.denominator != 1 or int(red)%p not in clock.columns or p <= k:
        raise ValueError("Expected an original-class integer red and p > k")
    red = int(red)
    if 4*max(clock.low-red,red-clock.high,0) > p*p:
        raise ValueError("Expected red near the original speed interval")
    column = clock.columns[red%p]
    new_slots = set()
    for speed in additions:
        q = abs(F(speed-red,p))
        if q.denominator == 1 and q:
            new_slots.add(int(q))
    return red, column, new_slots


def _occupied_at(column, speed):
    i = bisect_left(column,speed)
    return i<len(column) and column[i]==speed


def _is_ok(column, new_slots, red, p, b, wide):
    if wide:
        max_h = max(abs(column[0]-red),abs(column[-1]-red))//p
        for h in range(b,max_h+1,b):
            if _occupied_at(column, red+p*h) or _occupied_at(column, red-p*h):
                return False
        return all(c%b or c//b > MAX_MULTIPLE for c in new_slots)
    return (b not in new_slots and not _occupied_at(column,red+p*b)
            and not _occupied_at(column,red-p*b))


def _choose_fold(column, new_slots, red, p, include_wide, *,
                 narrow_max=NARROW_MAX, wide_max=WIDE_MAX):
    """Mark all unavailable b's in one pass across the observer's class."""
    cap = min(narrow_max,p-1)
    high = min(wide_max,p-1)
    wide_low = p//2+1
    occupied = bytearray((high if include_wide else cap)+1)
    for speed in column:
        h = abs(speed-red)//p
        if not h:
            continue
        if h <= cap:
            occupied[h] = 1
        if include_wide:
            # h<=5p/4 and wide b>p/2, so h/b can only be 1 or 2.
            if wide_low <= h <= high:
                occupied[h] = 1
            elif h%2==0 and wide_low <= h//2 <= high:
                occupied[h//2] = 1
    for c in new_slots:
        if c <= cap:
            occupied[c] = 1
        if include_wide:
            for mult in range(max(1,(c+high-1)//high), min(MAX_MULTIPLE,c//wide_low)+1):
                if c%mult == 0:
                    occupied[c//mult] = 1
    for i in range(1,cap+1):
        if not occupied[i]:
            return i,False
    if include_wide:
        for i in range(wide_low,high+1):
            if not occupied[i]:
                return i,True
    raise ValueError("No admissible folded slot distance")


def _packet(phase, width, step, radius):
    den = lcm(phase.denominator,width.denominator,step.denominator)
    return (int(phase*den),int(width*den),int(step*den) % den,den,
            radius.numerator,radius.denominator)


def _folded_ranges(clock,red):
    """Return range endpoints as relative speeds, merging opposite remainders."""
    p = clock.p
    opposite = [col for c,col in clock.columns.items() if c != red%p]
    if len(opposite)==2 and (opposite[0][0]+opposite[1][0]-2*red)%p==0:
        first,second = opposite
        return [(min(first[0]-red,red-second[-1]),max(first[-1]-red,red-second[0]))]
    return [(col[0]-red,col[-1]-red) for col in opposite]


def _solve(clock, additions, red, b, wide, column):
    p,n,k = clock.p,clock.n,len(additions)
    ruler = F(1,n)
    lower,upper = (F(0),F(1,100*b*p)) if wide else (F(1,2*b*n),F(33,64*b*n))
    max_h = F(max(abs(column[0]-red),abs(column[-1]-red)),p)
    if max_h*upper > 1-ruler or (b>1 and F(1,b)-max_h*upper < ruler):
        raise ValueError("Original same-class drift exceeds its clearance")
    deltas = [F(speed-red) for speed in additions if speed != red]
    period,low,high = absorb(deltas,k)
    fixed = [abs(d/p) for d in low if period*d % p == 0]
    rotating = [d for d in low if period*d % p]
    increments = [c/b for c in fixed if (c/b).denominator != 1]
    increments.extend(F(1,prime) for prime in _prime_divisors(b))
    anchor = simultaneous_multiple(increments)
    margin = eta(len(increments)) - ruler
    obstacles = []
    for c in fixed:
        if (c/b).denominator == 1:
            # The narrow fold automatically clears a nonzero multiple >=2b.
            if not wide and c*upper <= 1-ruler:
                continue
        elif c*upper <= margin:
            continue
        obstacles.append((c,c*anchor/b,ruler))

    x = pick_clear_time(lower,upper,(),ruler,extra=obstacles)
    base = (F(anchor,b)+x)/p
    groups = []
    for lo,hi in _folded_ranges(clock,red):
        groups.append(_packet(lo*b*base,F(hi-lo,p)*b*x,F(b*period*lo,p),b*ruler))
    for d in rotating:
        groups.append(_packet(d*base,F(0),d*period/p,ruler))
    for j in range(p):
        for phase,width,step,den,rnum,rden in groups:
            pos = (phase+j*step) % den
            if pos*rden < den*rnum or (pos+width)*rden > den*(rden-rnum):
                break
        else:
            return joint_shift(base+F(period*j,p),period,high,ruler,k)
    raise ValueError("All folded rotations are covered")


def adaptive_midpoint_witness(clock, additions, red):
    """Choose a narrow or wide folded certificate and return its witness time."""
    red,column,new_slots = _context(clock,additions,red)
    b,wide = _choose_fold(column,new_slots,red,clock.p,True)
    return _solve(clock,additions,red,b,wide,column)


def hole_witness(clock, additions, red, b=None):
    """Use a narrow fold where neither red+b*p nor red-b*p occurs."""
    red,column,new_slots = _context(clock,additions,red)
    if b is None:
        b,_ = _choose_fold(column,new_slots,red,clock.p,False)
    elif not isinstance(b,int) or not 1<=b<=min(NARROW_MAX,clock.p-1):
        raise ValueError("Requested narrow fold is outside the candidate range")
    elif not _is_ok(column,new_slots,red,clock.p,b,False):
        raise ValueError("Requested narrow fold is an occupied slot distance")
    return _solve(clock,additions,red,b,False,column)


def wide_witness(clock, additions, red, b):
    """Use a wide fold avoiding all own multiples and small newcomer multiples."""
    red,column,new_slots = _context(clock,additions,red)
    if not isinstance(b,int) or not clock.p//2 < b <= min(WIDE_MAX,clock.p-1):
        raise ValueError("Requested wide fold is outside the candidate range")
    if not _is_ok(column,new_slots,red,clock.p,b,True):
        raise ValueError("Requested wide fold has a blocked multiple")
    return _solve(clock,additions,red,b,True,column)


def midpoint_clock_witness(clock, additions, red):
    """Dispatch every observer on a certified three-class million-hand clock."""
    from adaptive_exterior import near_exterior
    from adaptive_far import far_witness
    from adaptive_near import near_witness

    p = clock.p
    red = F(red)
    if len(clock.columns) != 3:
        raise ValueError("Expected three original classes")
    if 4*max(clock.low-red,red-clock.high,0) >= p*p:
        return far_witness(clock,additions,red)
    if red.denominator != 1 or int(red)%p not in clock.columns:
        return near_exterior(clock,additions,red)
    others = [r for r in clock.columns if r != int(red)%p]
    if (sum(others)-2*int(red))%p:
        return near_witness(clock,additions,red,max_offset=F(8,15*p))
    return adaptive_midpoint_witness(clock,additions,red)
