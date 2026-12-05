"""All-role witnesses for a symmetric triple and a tested fourth remainder."""
from fractions import Fraction as F
from math import gcd

from adaptive_exterior import near_exterior
from adaptive_far import far_witness
from adaptive_near import near_witness
from midpoint_hole import _choose_fold, _context, _solve


P = 500_009
NARROW = 185_000
WIDE = 430_000
MIDDLE_LIMIT = 352_324
SLOTS = 11*P//100
RESERVE = 45

# The exact two-arc test in check_fourth_openings.py gives these exceptional slopes.
SHORT_RATIOS = {0} | {
    sign*a*pow(b,-1,P) % P
    for a in range(1,9) for b in range(1,10-a) if gcd(a,b)==1
    for sign in (-1,1)
}


def admissible_fourth(tau):
    return all((tau+delta)%P not in SHORT_RATIOS for delta in (-1,0,1))


def fourth_witness(clock, additions, red, middle_label, step):
    """Use the selected triple middle, middle ± step on a certified four-class clock."""
    p = clock.p
    if p!=P or not 2<=len(additions)<=22 or clock.n!=1_000_000+len(additions):
        raise ValueError('Expected the million-original-hand parameters')
    middle = middle_label%p
    step %= p
    triple = {middle,(middle-step)%p,(middle+step)%p}
    if not step or len(clock.columns)!=4 or not triple<=clock.columns.keys():
        raise ValueError('Expected a symmetric triple and one other class')
    fourth, = clock.columns.keys()-triple
    tau = (fourth-middle)*pow(step,-1,p)%p
    if not admissible_fourth(tau) or len(clock.columns[middle])>MIDDLE_LIMIT:
        raise ValueError('Fourth remainder or middle population outside this certificate')
    red = F(red)
    if 4*max(clock.low-red,red-clock.high,0)>=p*p:
        return far_witness(clock,additions,red)
    if red.denominator!=1 or int(red)%p not in clock.columns:
        return near_exterior(clock,additions,red)
    if int(red)%p!=middle:
        return near_witness(clock,additions,red,max_offset=F(33,32*clock.n))
    red,col,slots = _context(clock,additions,red)
    b,wide = _choose_fold(col,slots,red,p,True,narrow_max=NARROW,wide_max=WIDE)
    return _solve(clock,additions,red,b,wide,col)
