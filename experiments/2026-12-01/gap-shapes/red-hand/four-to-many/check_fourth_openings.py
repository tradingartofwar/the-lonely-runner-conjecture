"""Finite two-arc classification, uniform proof inequalities, exact physical replays."""
from fractions import Fraction as F
from math import ceil

from adaptive_returns import eta
from check_adaptive_additions import Clock, budgets, check, modulus_bound
from check_midpoint_folds import odd_divisor_max, sparse_column
from fourth_openings import (
    P, NARROW, WIDE, MIDDLE_LIMIT, SLOTS, RESERVE, SHORT_RATIOS,
    admissible_fourth, fourth_witness,
)
from midpoint_hole import _choose_fold, _context


def quick_rectangle(p,length,need,slope):
    """Produce disjoint circular sweeps inside the first interval."""
    for step in range(1,12):
        residue = step*slope%p
        stride = min(residue,p-residue)
        if not 0 < stride <= length:
            continue
        lap = (p+stride-1)//stride
        count = step*(length//(step*lap))*(length//stride)
        if count >= need:
            return True
    return False


def exact_rectangle(p,length,need,slope):
    """For zero slope an interval can miss. Otherwise inspect all cyclic point gaps."""
    if slope%p==0:
        return False
    values = sorted(i*slope%p for i in range(length))
    values.extend(v+p for v in values[:need])
    return all(values[i+need]-values[i]<=length for i in range(length))


def rectangles():
    for p,length,need in ((19,7,2),(31,9,2),(41,14,4)):
        for slope in range(p):
            smallest = min(sum((slope*i-start)%p<length for i in range(length))
                           for start in range(p))
            assert exact_rectangle(p,length,need,slope)==(smallest>=need)
            assert not quick_rectangle(p,length,need,slope) or smallest>=need
    undecided = [u for u in range(P) if not quick_rectangle(P,SLOTS,RESERVE,u)]
    fail = {u for u in undecided if not exact_rectangle(P,SLOTS,RESERVE,u)}
    assert len(undecided)==505 and fail==SHORT_RATIOS and len(fail)==55
    usable = sum(admissible_fourth(t) for t in range(2,P-1))
    assert usable==499918
    print(f'{P-len(undecided):,} slopes by direct sweep; {len(undecided)} remaining '
          f'slopes by exact cyclic gaps; {len(fail)} fail the two-arc test.')
    print(f'{usable:,} of {P-3:,} distinct fourth remainders pass all three observer tests.')


def bounds():
    p = P
    q = p*p
    candidates = NARROW+WIDE-p//2
    dcount,_ = odd_divisor_max(487000*4000)
    assert 2*(p//2+1)>WIDE and 5*p<12*(p//2+1)
    assert dcount==576 and candidates-22*dcount==MIDDLE_LIMIT
    for k in range(2,23):
        n = 1_000_000+k
        rho = F(1,n)
        assert k*ceil(2*p*rho)<RESERVE
        assert p*33*rho/32+2*rho < F(52,100)
        assert 2*k*rho*(1+33/(eta(k)-rho)) < 1
        margin = eta(k+6)-rho
        assert 2*k*rho*(1+33/margin) < 1
        assert 2*k*rho*(1+max(1/margin,F(100*p,4000))) < 1
        # Folded forbidden lengths: signed old-speed span times b*x/p, plus 2b/N.
        for diameter,bx,b in ((F(5*q,2),33*rho/64,k+1),
                              (2*(q+(k+1)*p),33*rho/64,NARROW),
                              (F(5*q,2),F(1,100*p),WIDE)):
            assert diameter*bx/p+2*b*rho <= F(89,100)
        for slow in range(k):
            cap = modulus_bound(2*p,slow)
            spare = eta(4+slow)/cap-rho
            assert spare>0 and 2*(k-1-slow)*(1+1/spare)<n
        inherited = budgets(p,n,k)
        assert all(v<n for v in inherited.values())
    print(f'{candidates:,} possible middle denominators; certified population {MIDDLE_LIMIT:,}.')


def replays():
    p = P
    q = p*p
    total = 0
    def trial(clock, extras, red, middle, step):
        nonlocal total
        t = fourth_witness(clock,extras,red,middle,step)
        result = check(clock,extras,red,time=t)
        total += 1
        return result

    # Every class spans the physical clock. The fourth group has 250,000 hands.
    labels = (0,1,p-1,400)
    cols = {s:sparse_column(s,250000) for s in labels}
    extras = (q,-p,F(q,2),F(1,2),-10**90,F(p,8),
              *(q+23+7*i for i in range(16)))
    clock = Clock(p,cols,22)
    for red in (0,1,p-1,400,cols[0][-1],*extras):
        trial(clock,extras,red,0,1)
    # A new red in the fourth class just beyond the hull, and translated negative speeds.
    shift = 13
    transformed = {(shift-label)%p:tuple(shift-s for s in reversed(col))
                   for label,col in cols.items()}
    clock = Clock(p,transformed,2)
    pair = (shift-400+p, shift+p)
    for red in (shift, shift-400, *pair):
        trial(clock,pair,red,shift,-1)
    # At the stated upper limit every narrow middle denominator is occupied.
    # Give the fourth class all p possible slots.
    others = 1_000_000-MIDDLE_LIMIT-p
    cols = {0:range(0,MIDDLE_LIMIT*p,p),1:sparse_column(1,others//2),
            p-1:sparse_column(p-1,others-others//2),400:range(400,q+400,p)}
    for k in (2,17,22):
        clock = Clock(p,cols,k)
        extras = tuple(i*q for i in range(1,k+1))
        w,col,slots = _context(clock,extras,0)
        b,wide = _choose_fold(col,slots,w,p,True,narrow_max=NARROW,wide_max=WIDE)
        assert (b,wide)==(MIDDLE_LIMIT,True)
        for red in (0,1,400,extras[0]):
            t,gap = trial(clock,extras,red,0,1)
            if k==22 and red==0:
                print(f'Full fourth class: b={b}, t={t}, closest distance {gap}.')
    print(f'Four-class family replay: {total} exact witnesses checked against every opponent.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    rectangles()
    bounds()
    replays()
