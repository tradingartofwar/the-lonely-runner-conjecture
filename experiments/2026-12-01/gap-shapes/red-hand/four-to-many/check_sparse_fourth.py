"""Uniform four-class margins and all-opponent replays for dispersed sparse originals."""
from fractions import Fraction as F
from math import ceil
from types import SimpleNamespace

from adaptive_exterior import near_exterior
from adaptive_far import far_witness
from adaptive_returns import eta
from check_adaptive_additions import Clock, check, modulus_bound
from midpoint_hole import hole_witness
from reciprocal_witness import all_red_witness


P = 500_009
Q = P*P
MAX_SPARSE = 236


def uniform_bounds():
    assert 474-2*MAX_SPARSE == 2
    assert 119_151_400 - 2*40_000*MAX_SPARSE - 2*P*22 > 78_000_000
    survivors = []
    for k in range(2,23):
        n = 1_000_000+k
        rho = F(1,n)
        small_b = MAX_SPARSE+k+1
        charged = 3*ceil(F(33*Q,64*n)+2*P*small_b*rho)+k*ceil(2*P*rho)
        assert charged < P
        survivors.append(P-charged)
        for s in range(k):
            z = eta(4+s)/modulus_bound(2*P,s)-rho
            assert z>0 and 2*(k-1-s)*(1+1/z) < n
    print('Minimum rotations for small-class red:', min(survivors))


def split_column(label,size):
    left = size//2
    return tuple(label+i*P for i in (*range(left),*range(P-(size-left),P)))


def sample_time(clock,additions,red,small):
    """Use the small-class construction, or test a retained witness on this replay."""
    w = F(red)
    if 4*max(clock.low-w,w-clock.high,0)>=Q:
        return far_witness(clock,additions,w)
    if w.denominator!=1 or int(w)%P not in clock.columns:
        return near_exterior(clock,additions,w)
    if int(w)%P==small:
        return hole_witness(clock,additions,w)
    retained = SimpleNamespace(p=P,k=clock.k,n=clock.n,low=clock.low,high=clock.high,
                               columns={r:col for r,col in clock.columns.items() if r!=small})
    return all_red_witness(retained,additions,w)


def replay():
    # Labels -1,0,1,2; arbitrary fourth occupancy spread across [0,p^2).
    small = 2
    sparse = tuple(small+(i*(P-1)//(MAX_SPARSE-1))*P for i in range(MAX_SPARSE))
    kept = 1_000_000-MAX_SPARSE
    size = (kept-P)//2
    columns = {0:range(0,Q,P),1:split_column(1,size),
               P-1:split_column(P-1,kept-P-size),small:sparse}
    checks = 0
    for k in (2,22):
        additions = ((-P+small,F(1,97)) if k==2 else
                     (*(i*(-Q) for i in range(1,18)),-P,-P+small,F(P,2),F(1,97),-10**80))
        clock = Clock(P,columns,k)
        reds = (0,1,P-1,sparse[0],sparse[110],sparse[-1],*additions)
        for red in reds:
            t = sample_time(clock,additions,red,small)
            check(clock,additions,red,time=t)
            checks += 1
    print('All-opponent witnesses checked:', checks)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    uniform_bounds()
    replay()
