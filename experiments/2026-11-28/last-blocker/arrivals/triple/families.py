"""Check both sharpness families with the physical first-window verifiers."""
from fractions import Fraction as F
from math import ceil
from predict import advance
from score import feasible_intervals, forbidden_window, physical_blockers


def sharp(n):
    d = F(1,n)
    m = n-1
    u = m*m-2
    v = m*u
    w = n*v
    triple = (u,v,w)
    speeds = (*range(m,2*n-5),*triple)
    assert len(speeds)==n-1
    A = F(1,n*m)
    C,h,j,e = F(1,u),d/u,d/v,d/w
    assert A==C-h-2*j
    times = (A+e,C-h,C-h+e,C+h,C+h+e,C+h+2*j,C+h+2*j+e)
    path = ((w,u),(v,n-2),(w,u+2),(u,1),(w,n*n-1),(v,n),(w,n*n+1))
    assert tuple((k+d)/s for s,k in path)==times
    T = times[-1]
    found = advance(A,T,triple,d,7)
    assert (found.status,found.time,found.jumps)==('found',T,path)
    assert advance(A,T-e/2,triple,d,7).status=='covered'
    assert advance(A,T,triple,d,6).status=='cap'
    exact = feasible_intervals(speeds,d)[0]
    assert exact==forbidden_window(speeds,n) and exact[0]==T
    assert not physical_blockers(speeds,n,T)
    print('sharp',n,'speeds',speeds,'first window',*exact,'jumps',len(path))


def long_chain(M, verbose):
    d = F(1,5)
    assert M >= 181 and M%2==1
    fast = (M,M+10,M+20)
    speeds = (3,*fast)
    k = ceil(F(7*M+20,100))
    T = (k+1+d)/(M+20)
    assert F(7,100) <= T < F(3,40)
    assert M*T+d <= k <= (M+20)*T-1-d
    assert not physical_blockers(speeds,5,T)
    assert not physical_blockers(speeds,2,F(1,2))  # threshold 1/2
    found = advance(F(1,15),T,fast,d,M)
    assert found.status=='found' and found.time==T
    assert found.jumps[-1]==(M+20,k+1)
    minimum_jumps = ceil(F(M,120))
    assert len(found.jumps) >= minimum_jumps
    if sum(speeds)<=20000:
        exact = feasible_intervals(speeds,d)[0]
        assert exact==forbidden_window(speeds,5) and exact[0]==T
    if verbose:
        print('unbounded',M,'opener',found.jumps[-1],'first',T,
              'jumps',len(found.jumps),'guaranteed at least',minimum_jumps)


if __name__=='__main__':
    for n in range(6,13):
        sharp(n)
    from margins import maximum
    assert maximum((6,7,8,34,204,1428))==(F(18,43),F(52,731),2)
    for M in range(181,502,2):
        long_chain(M,M==181)
    for M in (601,603,1201,3001,6001,100001,1000001):
        long_chain(M,True)
