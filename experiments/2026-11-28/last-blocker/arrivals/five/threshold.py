"""Below ten total runners the same five-fast search can take arbitrarily many jumps."""
from fractions import Fraction as F
from math import ceil
from trial import advance
from sharp import exact_windows
from score import feasible_intervals,forbidden_window,physical_blockers


def check(M):
    assert M>=1531 and M%2==1
    d=F(1,9)
    s=(11,13,15,M,M+20,M+40,M+60,M+80)
    A=F(1,99)
    candidates=[]
    for v in s[-5:-1]:
        k=ceil(F(v+10,90))
        candidates.append(((k+d)/(v+20),(v+20,k)))
    T=min(t for t,_ in candidates)
    assert F(1,90)<=T<F(1,85)
    result=advance(A,T,s[-5:],d,M)
    assert result.status=='found' and (T,result.jumps[-1]) in candidates
    assert len(result.jumps)>=ceil(F(M,220))
    assert exact_windows(s,d,A,T)==[(T,T)] and not physical_blockers(s,9,T)
    assert all(v%2==1 for v in s)
    if sum(s)<=20000:
        win=feasible_intervals(s,d)[0]
        assert win==forbidden_window(s,9) and win[0]==T
    print(M,T,result.jumps[-1],len(result.jumps))


if __name__=='__main__':
    for M in (1531,1601,3001,10001,100001):check(M)
