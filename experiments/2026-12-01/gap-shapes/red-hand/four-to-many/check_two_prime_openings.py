"""Check uniform inequalities and all physical opponents on selected full-size witnesses."""
from fractions import Fraction as F
from math import ceil

from adaptive_returns import eta
from check_adaptive_additions import Clock, budgets, check, modulus_bound
from midpoint_hole import _choose_fold, _context
from two_prime_openings import (
    P, SMALL, MAX_MULTIPLE, CASES, primes, near_zero_row,
    large_class_witness, group_witness,
)


def uniform_bounds():
    p = P
    remaining_small = []
    for g,(lo,hi,boxes,hmin) in CASES.items():
        choices = primes(g)
        assert len(choices)>7*22 and all(p<b for b in choices)
        assert 22**22*MAX_MULTIPLE*hi*p < lo**8
        assert boxes**(g-1) < p
        least = lo
        worst_ext = 0
        for k in range(2,23):
            n = 1_000_000+k
            rho = F(1,n)
            y = F(1,5000*p)
            assert F((p-1)//boxes,p)+F(1,4000) < 1-hi*rho
            assert F(5*p,4)<lo and 1-F(1,4000)>=hi*rho
            assert F(1,p)-F(1,4000*lo) >= rho
            assert 2*k*rho*(1+1/(MAX_MULTIPLE*y)) < 1 and hi<n
            left = choices[0]-(1_000_000-hmin)-1-2*k
            assert left>0
            least = min(least,left)
            for s in range(k):
                spare = eta(g+s)/modulus_bound(2*p,s)-rho
                assert spare>0
                loss = 2*(k-1-s)*(1+1/spare)
                assert loss<n
                worst_ext = max(worst_ext,loss)
            inherited = budgets(p,n,k)
            for key in ('grid and return sizes','fractional starting clearance',
                        'far grid spacing','far starting clearance',
                        'middle interval loss','far interval loss'):
                assert inherited[key] < n
            if g==4:
                b = SMALL+k+1
                remain = p-3*ceil(F(33*p*p,64*n)+2*p*b*rho)-k*ceil(2*p*rho)
                assert remain>0
                remaining_small.append(remain)
                margin = eta(k+6)-rho
                assert 2*k*rho*(1+33/margin)<1
                assert 1-F(5*p,4)*F(33,64*n)>=b*rho
        print(f'{g} classes: {len(choices)} primes, at least {least} final choices, '
              f'exterior loss below {ceil(worst_ext)}.')
    print(f'Small-class branch: at least {min(remaining_small)} rotations.')


def spread(p, labels, sizes):
    """Each non-singleton group occupies both physical ends, with a large internal hole."""
    cols = {}
    for idx,(label,size) in enumerate(zip(labels,sizes)):
        split = max(1,(idx+1)*size//(len(labels)+1))
        cols[label] = tuple(label+p*i for i in range(split)) + tuple(
            label+p*i for i in range(p-(size-split),p))
    return cols


def replay():
    p = P
    q = p*p
    count = 0
    def verify(clock, additions, red, t=None):
        nonlocal count
        if t is None:
            t = group_witness(clock,additions,red)
        _,gap = check(clock,additions,red,time=t)
        count += 1
        return gap

    # Both edges, every original class, and every newcomer in the balanced AP4.
    ap = (0,p-1,1,2)
    cols = spread(p,ap,[250000]*4)
    clock = Clock(p,cols,22)
    b0 = primes(4)[0]
    additions = (q,-p,F(p,2),F(1,3),F(1,29),-10**70+F(1,97),
                 *(p*b for b in primes(4)[:16]))
    assert len(additions)==22
    for red in (0,cols[0][-1],p-1,1,2,*additions):
        verify(clock,additions,red)

    # An exact row count on the target four large, dispersed consecutive classes.
    aliases = tuple(i*q for i in range(1,23))
    time,details = large_class_witness(clock,aliases,0)
    gap = verify(clock,aliases,0,time)
    assert details==(970027,483237,7,450018)
    print(f'Balanced AP4: b,j,i,survivors={details}, t={time}, rulers={gap*clock.n}.')
    # These 22 rational additions jointly screen out the first 66 candidate primes.
    band = primes(4)
    forced = tuple(F(band[i]*band[i+1]*band[i+2],8) for i in range(0,66,3))
    time,details = large_class_witness(clock,forced,0)
    assert details[0]==band[66]
    verify(clock,forced,0,time)
    print(f'Prime-selection stress: first 66 candidates eliminated, used {band[66]}.')
    new_red = -(p//4)*p
    extras = (new_red,*[i*q for i in range(1,22)])
    verify(clock,extras,new_red)

    # The earlier full-grid eraser, on exactly the previously used speeds.
    old_clock = Clock(p,{0:range(-249994*p,249995*p,p),1:[1],p-1:[-1],
                         2:range(2-(p//2)*p,2+(p//2+1)*p,p)},22)
    time,indices = large_class_witness(old_clock,aliases,0)
    gap = verify(old_clock,aliases,0,time)
    print(f'Former grid eraser: indices {indices}, t={time}, nearest={gap}, '
          f'rulers={gap*old_clock.n}.')

    # Small-to-large threshold, arbitrary nonconsecutive labels, a fast b-divisible
    # invariant, and an original opponent whose relative speed is a multiple of b.
    labels = (0,b0%p,74077,100081)
    for h in (SMALL,SMALL+1):
        sizes = (h,400000,300000,300000-h)
        cols = spread(p,labels,sizes)
        clock = Clock(p,cols,22)
        assert b0 in cols[b0%p]
        assert near_zero_row([labels[i] for i in (1,2,3)],CASES[4][2])!=0
        extras = (b0*p*MAX_MULTIPLE*10, b0*p*10**33+F(1,53),
                  *[F(1,2**i) for i in range(1,21)])
        for red in (0,*labels[1:],extras[0],extras[1]):
            verify(clock,extras,red)

    # Force the small-class denominator near the uniform cutoff at H=36000.
    cols = spread(p,ap,(SMALL,350000,350000,300000-SMALL))
    cols[0] = range(0,SMALL*p,p)
    clock = Clock(p,cols,22)
    extras = tuple((SMALL+i)*p for i in range(22))
    w,column,occupied = _context(clock,extras,0)
    assert _choose_fold(column,occupied,w,p,False)==(SMALL+22,False)
    verify(clock,extras,0)

    # Give one class all its slots; reflect and translate all speeds.
    full = {0:range(0,q,p),1:range(1,249992*p+1,p),
            2:range(2,249998*p+2,p),p-1:[-1]}
    # The old span is <q with one empty terminal region.
    assert sum(map(len,full.values()))==1_000_000
    mirror = {(17-c)%p:tuple(17-v for v in reversed(col)) for c,col in full.items()}
    clock = Clock(p,mirror,2)
    extras = (17+q,17+q*10**9)
    for red in (17,mirror[17][0],18,*extras):
        verify(clock,extras,red)

    # Arbitrary, highly synchronized labels in five, six, and seven classes.
    for g in (5,6,7):
        sizes = [1_000_000//g+(i<1_000_000%g) for i in range(g)]
        labels = tuple((i*16379+91)%p for i in range(g))
        cols = spread(p,labels,sizes)
        clock = Clock(p,cols,22)
        extras = tuple((i+7)*q for i in range(22))
        for red in (*labels,cols[labels[1]][-1],extras[0]):
            verify(clock,extras,red)
    print(f'{count} full-size witnesses checked against every opponent.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    uniform_bounds()
    replay()
