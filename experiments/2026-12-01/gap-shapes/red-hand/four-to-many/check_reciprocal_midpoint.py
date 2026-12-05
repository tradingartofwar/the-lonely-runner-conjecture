"""Exact budgets, finite-grid identities, and all-opponent replays for three arbitrary classes."""
from fractions import Fraction as F
from math import ceil, floor

from adaptive_returns import eta
from check_adaptive_additions import Clock, check
from check_midpoint_folds import MIDPOINT_LIMIT, sparse_column
from midpoint_hole import _choose_fold, _context
from reciprocal_prelim import preliminary_witness
from reciprocal_witness import all_red_witness, reciprocal_witness


def budgets():
    p = 500009
    q = p*p
    s = p//5
    mass = 8*p//100
    cutoff = ceil(F(16*p,1000))
    assert 708*708 > p
    assert mass < (p-1)//2
    # At r0/p near 1/2, the translated triangle has all its positive support
    # inside [.42,.58], also when the midpoint of the integer grid is rounded.
    assert (p-1)//2-mass+1 >= F(42*p,100)
    assert (p-1)//2+mass-1 <= F(58*p,100)
    triangle_length = 2*cutoff+1
    pair_count = ceil(s*(F(mass*(s-2*triangle_length),p)-6*708))
    assert pair_count > 2*22*p
    side_max = 1_000_000-(MIDPOINT_LIMIT+1)-(floor(F(476*p,1000))+1)
    # On the short physical side there are <(.040+.161)*p + 1
    # possible indices of either one residue in its unfavorable speed range.
    friendly = p-side_max-(floor(F(201*p,1000))+1)
    assert friendly >= s
    fixed_limits,sparse_limits = [],[]
    for k in range(2,23):
        n = 1_000_000+k
        rho = F(1,n)
        e = eta(k)
        assert 44*rho*(1+33/(eta(22)-rho)) < F(374,1000)
        assert 44*rho*(1+65/(eta(22)-rho)) < F(737,1000)
        fixed_loss = 2*k*rho*(1+33/(e-rho))
        extra = (6*p)//1000
        sparse_max = floor(F(476*p,1000))
        gamma = max(0,2*p*rho-1)
        sparse_loss = sparse_max*gamma*(1+F(33*n,n-p))/(extra+1)
        assert fixed_loss+sparse_loss < 1
        xmax = 33*rho/32
        assert F(5*p,4)*xmax <= 1-rho
        assert ceil(2*F(96,100)*q*xmax+2*p*rho)+k*ceil(2*p*rho) < p
        assert sparse_max+extra+ceil(q*xmax+2*p*rho)+k*ceil(2*p*rho) < p
        ylo,yhi = rho,65*rho/64
        invariant_loss = 2*k*rho*(1+65/(e-rho))
        assert invariant_loss < 1
        assert k*ceil(2*p*rho)*p < pair_count
        # Every own-column frequency matching +/-1 ticks is <=.984p;
        # a value exceeding p could match only if the inverse were <=23.
        assert F(16*p,1000) > k+1
        assert 1-F(984*p,1000)*yhi >= p*rho
        assert p*ylo >= p*rho and p*yhi < p-p*rho
        assert 2-(p+k+1)*yhi >= p*rho
        assert F(42,100)+F(161,1000)*p*ylo >= p*rho
        assert F(142,100)-(1+F(k+1,p))*p*yhi >= p*rho
        assert F(58,100)+(1+F(k+1,p))*p*yhi <= p-p*rho
        fixed_limits.append(invariant_loss)
        sparse_limits.append(fixed_loss+sparse_loss)
    print(f'At least {friendly:,} eligible slots in each sign; '
          f'at least {pair_count:,} eligible grid pairs before rotating additions.')
    print(f'Maximum excluded fractions (rounded): simple {float(max(sparse_limits)):.6f}, '
          f'reciprocal {float(max(fixed_limits)):.6f}.')


def check_slots():
    count = 0
    for p in (17,31,43):
        B,anchor = 6,37
        for c in range(1,p):
            inverse_step = pow(B*c,-1,p)
            for alpha in range(p):
                start = anchor+B*alpha
                if start%p == 0:
                    continue
                u = pow(start,-1,p)
                r = c*start%p
                seen = set()
                for h in range(p):
                    j = ((r-(c+p*h)*start)//p)*inverse_step%p
                    T = start+B*p*j
                    assert (c+p*h)*T%(p*p) == r
                    assert (c+p*((h-u)%p))*T%(p*p) == p*p+r-p
                    seen.add(j)
                    count += 1
                assert len(seen)==p
    print(f'Paired-slot algebra: {count:,} exact identities, including all nonzero labels.')


def million_replay():
    p = 500009
    q = p*p
    c = 125088
    left = (1_000_000-p)//2
    hard_cols = {0:range(0,q,p),c:sparse_column(c,left),
                 p-c:sparse_column(p-c,1_000_000-p-left)}
    checked = 0

    def run(clock,extras,red,witness):
        nonlocal checked
        time = witness(clock,extras,red)
        assert time is not None
        _,gap = check(clock,extras,red,time=time)
        checked += 1
        return time,gap

    for k in range(2,23):
        clock = Clock(p,hard_cols,k)
        # q erases the old backup grid; p*N erases the narrow alternate band.
        extras = (q,p*clock.n,*[q*i for i in range(3,k+1)])
        w,col,slots = _context(clock,extras,0)
        try:
            _choose_fold(col,slots,w,p,True)
        except ValueError:
            pass
        else:
            raise AssertionError('The full central column should erase every missing slot')
        assert preliminary_witness(clock,extras,0) is None
        t,gap = run(clock,extras,0,all_red_witness)
        if k == 22:
            print(f'Double-blocker full middle: time {t}, nearest {gap}, N={clock.n}.')
            for red in (q,hard_cols[0][-1],c):
                run(clock,extras,red,reciprocal_witness if red%p==0 else all_red_witness)

    clock = Clock(p,hard_cols,22)
    extras = (q,p*clock.n,-p,F(q,2),F(q,3),F(5*q,6),q*10**50,F(p,2),
              F(2*p,3),F(1,3),F(1,2),F(1,6),q+2,*[F(1,d) for d in
               (29,31,37,41,43,47,53,59,61)])
    assert len(extras)==22
    for red in (0, *extras):
        run(clock,extras,red,all_red_witness)
    # Exercise both preliminary constructions with a full central class.
    small = 180000
    easy = Clock(p,{0:hard_cols[0],c:sparse_column(c,small),
                    p-c:sparse_column(p-c,1_000_000-p-small)},2)
    pair = (q,p*easy.n)
    run(easy,pair,0,preliminary_witness)
    run(easy,pair,p*(p//2),preliminary_witness)
    signed = {(-label+7)%p: tuple(7-v for v in reversed(col))
              for label,col in hard_cols.items()}
    shifted = Clock(p,signed,22)
    run(shifted,tuple(7-v for v in extras),7,all_red_witness)
    print(f'Reciprocal and preliminary replay: {checked} witnesses checked against every opponent.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    budgets()
    check_slots()
    million_replay()
