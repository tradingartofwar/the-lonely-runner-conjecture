"""Common-start examples, including an independent clipped-window union check."""
from fractions import Fraction as F
from math import ceil,floor
from four_rule import advance,predict
from margins import maximum
from score import feasible_intervals,forbidden_window,physical_blockers


def local_window(speeds,d,A,B):
    """Intersect closed safe sets by sweeping all open bands that reach [A,B]."""
    spans = []
    for v in speeds:
        for k in range(ceil(A*v-d),floor(B*v+d)+1):
            spans.append(((k-d)/v,(k+d)/v))
    frontier = A
    for left,right in sorted(spans):
        if left>=frontier:
            return frontier,min(left,B)
        frontier=max(frontier,right)
        if frontier>B:
            return None
    return frontier,B


def bridge():
    n,d = 8,F(1,8)
    A,B = F(409,888),F(415,888)
    assert 111*A==51+d and 111*B==52-d
    for v in (179,180):
        speeds = (1,3,5,111,114,121,v)
        reference = feasible_intervals(speeds,d)
        first = reference[0]
        assert first==forbidden_window(speeds,n)==(d,d)
        local = next((max(A,l),r) for l,r in reference if r>=A)
        assert local==forbidden_window(speeds,n,A)==local_window(speeds,d,A,F(1,2))
        step = advance(A,F(1,2),speeds[-4:],d,15)
        assert step.status=='found' and local[0]==step.time
        if v==180:
            assert local_window(speeds[-3:],d,A,B) is None
            assert step.jumps==((180,83),(121,56),(114,53),(180,84),(111,52))
            reflected=advance(1-B,F(1),speeds[-3:],d,7)
            assert tuple(v for v,_ in reflected.jumps)==(180,114,121,180)
            for t in (A,B):
                assert physical_blockers(speeds[-3:],n,t)
        else:
            assert step.time==A
        print('speed',v,'first',first,'after anchor',local,'peak',maximum(speeds)[0])


def sharp(n):
    d = F(1,n)
    m=n-1
    u,v=m,m*m-2
    w=m*v
    z=n*w
    h,j,q=d/u,d/v,d/w
    A=1-h-2*j-4*q
    T=2-A+d/z
    s=d/A
    scale=s.denominator
    speeds=tuple(int(scale*k*s) for k in range(1,n-4))+(scale*u,scale*v,scale*w,scale*z)
    assert len(speeds)==n-1 and tuple(sorted(set(speeds)))==speeds
    anchor=A/scale
    actual=T/scale
    # First slow speed blocks strictly before anchor. All slower speeds stay
    # between d and 1-d throughout the entire proposed chain.
    assert speeds[0]*anchor==d and speeds[-5]*actual<1-d
    step=advance(anchor,actual,speeds[-4:],d,15)
    expected=(z,w,z,v,z,w,z,u,z,w,z,v,z,w,z)
    assert step.time==actual and step.status=='found' and tuple(v//scale for v,k in step.jumps)==expected
    assert advance(anchor,actual,speeds[-4:],d,14).status=='cap'
    assert local_window(speeds,d,anchor,actual+1/(scale*F(z)))[0]==actual
    assert not physical_blockers(speeds,n,actual)
    if n==8:
        pair=predict(speeds,n)
        assert pair.max_jumps==15 and pair.pair==step.jumps[-1]
        K=speeds[-1]//speeds[0]
        H=F(K,4*(K+1))
        assert K%4==0 and F(1,4)-H==H/K
        assert feasible_intervals((1,2,3),H)[0]==(H,(1-H)/3)
        t=H/speeds[0]
        assert min(min(v*t%1,-v*t%1) for v in speeds)==H==F(5134,20537)
    if n<=10:
        print('sharp',n,'integer speeds',speeds,'first',actual,'last',step.jumps[-1])


def seven(M):
    assert M>=1513 and M%2==1
    d=F(1,7)
    speeds=(9,11,M,M+16,M+32,M+48)
    proposals=[]
    for v in speeds[2:-1]:
        k=ceil(F(v+8,56))
        proposals.append(((k+d)/(v+16),(v+16,k)))
    T=min(t for t,_ in proposals)
    assert F(1,56)<=T<F(1,54)
    step=advance(F(1,63),T,speeds[-4:],d,M)
    assert step.status=='found' and step.time==T and (T,step.jumps[-1]) in proposals
    assert len(step.jumps)>=ceil(F(M,144))
    assert local_window(speeds,d,F(1,63),F(1,54))[0]==T
    assert not physical_blockers(speeds,7,T)
    assert all(v%2==1 for v in speeds)
    if sum(speeds)<=20000:
        assert feasible_intervals(speeds,d)[0]==forbidden_window(speeds,7)
        assert forbidden_window(speeds,7)[0]==T
    print('seven',M,T,step.jumps[-1],'jumps',len(step.jumps))


if __name__=='__main__':
    bridge()
    for n in range(8,31):
        sharp(n)
    for M in (1513,1515,2001,4001,100001):
        seven(M)
