"""Verify the integer races by intersecting safe arcs and, separately, merging strict blocking arcs."""
from fractions import Fraction as F
from math import ceil,floor
from trial_six import advance,emit,six
from sharp import build,exact_windows
from score import physical_blockers

BASE12=(1,3,5,7,9,414291,414361,414943,470263,579079,579765)
EDIT12=(*BASE12[:-1],579767)
BASE13=(1,3,5,7,9,11,3351,3369,3377,3385,5127,5135)

def merged_first(speeds,d,left,right):
    blocks=sorted(((k-d)/v,(k+d)/v) for v in speeds for k in range(ceil(v*left-d),floor(v*right+d)+1))
    t=left
    for a,b in blocks:
        if a>=t:break
        t=max(t,b)
        if t>right:return None
    return t

def gaps_for(speeds,lap):
    n=len(speeds)+1;d=F(1,n);a=speeds[-6]
    for k in range(lap,lap+3):
        A,B=(k+d)/a,(k+1-d)/a
        assert all(exact_windows([v],d,A,B)==[(A,B)] for v in speeds[:-6])
        windows=exact_windows(speeds,d,A,B)
        t=windows[0][0] if windows else None
        assert merged_first(speeds,d,A,B)==t
        if t is not None:assert not physical_blockers(speeds,n,t)
        # A right limit of B+1/a ensures the final passage is recorded.
        scan=advance(A,B+F(1,a),speeds[-5:],d,63)
        handoffs=[]
        for v,j in scan.jumps:
            handoffs.append((v,j))
            if (j+d)/v>B:break
        if t is None:assert handoffs and (handoffs[-1][1]+d)/handoffs[-1][0]>B
        yield k,A,B,windows,handoffs

def examples():
    for name,s,k,expected in [('double',BASE12,223210,[False,False,True]),
                              ('two-unit-edit',EDIT12,223210,[True,True,True]),
                              ('thirteenth',BASE13,1611,[False,True,True])]:
        n=len(s)+1;d=F(1,n)
        first,why,num=six(s,n)
        assert first is not None and why=='first' and s[0]==1
        v,j=first;global_first=(j+d)/v
        assert exact_windows(s,d,d,global_first)==[(global_first,global_first)]
        assert merged_first(s,d,d,global_first)==global_first
        assert all(v%2 for v in s)  # All meet the universal 1/2 upper bound at t=1/2.
        for ok,(lap,A,B,win,path) in zip(expected,gaps_for(s,k),strict=True):
            assert bool(win)==ok
            yield dict(case=name,n=n,speeds=' '.join(map(str,(0,*s))),observer=0,lap=lap,A=A,B=B,
                       first_local=win[0][0] if win else '',end_first_local=win[0][1] if win else '',
                       handoffs=' '.join(f'{v}:{j}' for v,j in path),budgeted_global_first=global_first,
                       global_max_jumps=num,peak=F(1,2),peak_time=F(1,2))
    t=F(3748381,6957204)
    assert [v for v in BASE12 if min(v*t%1,-v*t%1)<F(1,12)]==[579765]
    assert min(579767*t%1,-579767*t%1)==F(1,12)

def sharp_peak():
    s,A,T,_=build(12,6);d=F(1,12);g=s[0];M=s[-1]//g
    assert s[-1]==M*g and tuple(s[:5])==tuple(g*i for i in range(1,6)) and M%6==0
    c=F(M,6*(M+1))
    # In units of the first guard's lap, these six opponents alone cap clearance.
    assert exact_windows((1,2,3,4,5,M),c,F(0),F(1))==[(c,c),(1-c,1-c)]
    assert all(min(v*c/g%1,-v*c/g%1)>=c for v in s)
    # Verify both globally, including the slower runners, up to the first exit T.
    assert g*A==d and exact_windows(s,d,A,T)==[(T,T)]
    assert advance(A,T,s[-6:],d,62).status=='cap'
    hit=advance(A,T,s[-6:],d,63)
    assert (hit.status,hit.time,len(hit.jumps))==('found',T,63)
    return M,c,c/g,T

if __name__=='__main__':
    import sys
    if sys.argv[1:] == ['sharp']:print(*sharp_peak())
    else:emit(examples())
