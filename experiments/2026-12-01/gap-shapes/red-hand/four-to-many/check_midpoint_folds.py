"""Check the uniform fold estimates and replay real clocks using exact rational inputs."""
from fractions import Fraction as F
from math import ceil, prod

from adaptive_returns import eta
from check_adaptive_additions import Clock, check
from midpoint_hole import (
    MAX_MULTIPLE, NARROW_MAX, WIDE_MAX, _choose_fold, _context,
    hole_witness, wide_witness,
)


P = 500_009
Q = P * P
ORIGINALS = 1_000_000
MIDPOINT_LIMIT = 464_324


def odd_divisor_max(limit):
    """Visit minimal odd representatives of all possible divisor-count patterns."""
    odds = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    assert prod(odds) > limit

    def search(index, current, last_exponent, divisors):
        best = (divisors, -current)
        for exponent in range(1, last_exponent + 1):
            current *= odds[index]
            if current > limit:
                break
            best = max(best, search(index + 1, current, exponent, divisors * (exponent+1)))
        return best

    count, negative_value = search(0, 1, limit.bit_length(), 1)
    return count, -negative_value


def uniform_bounds():
    assert prod((2,3,5,7,11,13,17)) > WIDE_MAX
    assert NARROW_MAX < (P+1)//2 <= WIDE_MAX < P
    assert WIDE_MAX < 2*((P+1)//2) and 5*P < 12*((P+1)//2)
    count_b = NARROW_MAX + WIDE_MAX - P//2
    max_divisors, example = odd_divisor_max(WIDE_MAX*MAX_MULTIPLE)
    assert max_divisors == 576
    assert count_b-22*max_divisors == MIDPOINT_LIMIT
    worst_losses = [F(0), F(0)]
    min_survivors = [P]*3
    for k in range(2,23):
        n = ORIGINALS+k
        rho = F(1,n)
        max_h = F(5*P,4)
        margin = eta(k+6)-rho
        loss_narrow = 2*k*rho*(1+33/margin)
        loss_wide = 2*k*rho*(1+max(1/margin,F(100*P,MAX_MULTIPLE)))
        for mode, loss in enumerate((loss_narrow,loss_wide)):
            assert loss < 1
            worst_losses[mode] = max(worst_losses[mode],loss)
        # Clearing original entries that start at a nonzero multiple of 1/b.
        assert 1-max_h*F(33,64*n) >= NARROW_MAX*rho
        assert 1-max_h*F(1,100*P) >= WIDE_MAX*rho
        assert max_h*F(33,64*n) <= 1-rho
        rotating = k*ceil(2*P*rho)
        cases = (
            (F(5*Q,2), F(33,64*n), k+1),
            (2*(Q+(k+1)*P), F(33,64*n), NARROW_MAX),
            (F(5*Q,2), F(1,100*P), WIDE_MAX),
        )
        for i,(diameter,bx,b) in enumerate(cases):
            survivors = P-ceil(diameter*bx+2*P*b*rho)-rotating
            assert survivors > 0
            min_survivors[i] = min(min_survivors[i],survivors)
    print(f'{count_b:,} candidate denominators; maximum odd divisor count {max_divisors} at {example:,}.')
    print('Offset loss upper bounds:', *(f'{float(x):.6f}' for x in worst_losses))
    print('Minimum guaranteed rotations across all k:', *min_survivors)


def sparse_column(label, count):
    left = count//2
    slots = (*range(left), *range(P-(count-left),P))
    return tuple(label+i*P for i in slots)


def million_replay():
    from midpoint_hole import midpoint_clock_witness
    p,k = P,22
    q = Q
    checked = 0

    def run(clock, additions, red, t):
        nonlocal checked
        out = check(clock, additions, red, time=t)
        checked += 1
        return out

    def roles(clock, additions, reds):
        for red in reds:
            run(clock,additions,red,midpoint_clock_witness(clock,additions,red))

    # The two old time menus can both fail on this clock.
    thin = Clock(p,{0:range(0,2*p,p),1:range(1,1+499999*p,p),
                    p-1:range(p-1,p-1+499999*p,p)},k)
    aliases = tuple(q*i for i in range(1,k+1))
    explicit = F(p-1,46*p)
    _,gap = run(thin,aliases,0,explicit)
    assert gap == explicit and gap*thin.n > 21_739
    roles(thin,aliases,(0,p,1,*aliases))
    run(thin,aliases,0,hole_witness(thin,aliases,0,b=NARROW_MAX))
    run(thin,aliases,0,wide_witness(thin,aliases,0,b=WIDE_MAX))
    print(f'Failed-grid example: t={explicit}, clearance={gap}, {float(gap*thin.n):.6f} rulers.')

    # Midpoint size at the proved limit. With red 0 every narrow b is occupied.
    center = range(0,MIDPOINT_LIMIT*p,p)
    side_size = (ORIGINALS-len(center))//2
    heavy = Clock(p,{0:center,1:sparse_column(1,side_size),
                     p-1:sparse_column(p-1,side_size)},k)
    # Near middle, new-class and far red; fractional, rotating and huge differences.
    extras = (-p,F(1,2),q,2*q,p*F(1,2**20),-10**80,
              *(q+17+13*i for i in range(16)))
    red,col,slots = _context(heavy,extras,0)
    b,wide = _choose_fold(col,slots,red,p,True)
    assert (b,wide) == (MIDPOINT_LIMIT,True)
    roles(heavy,extras,(0,center[-1],heavy.columns[1][0],*extras))
    print(f'Limit-size middle group: first available b={b} (wide).')

    balanced = Clock(p,{s:sparse_column(s,count) for s,count in
                         ((0,333334),(31,333333),(p-31,333333))},k)
    mix = tuple(p*F(1,2**j) for j in range(1,22))+(10**82+F(1,97),)
    roles(balanced,mix,(0,balanced.columns[0][-1],31,mix[0],mix[-1]))
    # The same formulation at the lower end of the k range.
    small_k = Clock(p,balanced.columns,2)
    pair = (F(p,2),-p)
    roles(small_k,pair,(0,pair[0],pair[1]))
    print(f'Fold and inherited-role replay: {checked} witnesses, each checked against all opponents.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    uniform_bounds()
    million_replay()
