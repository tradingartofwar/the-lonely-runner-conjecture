"""Construct a long latest-exit sequence from two translated copies of a smaller one."""
from fractions import Fraction as F
from math import ceil,floor,lcm
from trial import advance


def exact_windows(speeds,d,left,right):
    """Intersect closed allowed sets, generating only arcs touching a surviving window."""
    windows=[(left,right)]
    for v in sorted(speeds):
        keep=[]
        for a,b in windows:
            for k in range(ceil(v*a+d-1),floor(v*b-d)+1):
                lo=max(a,(k+d)/v);hi=min(b,(k+1-d)/v)
                if lo<=hi:keep.append((lo,hi))
        windows=keep
    return windows


def build(n,k):
    if k<2 or n<k+2:raise ValueError('Need at least one slow guard')
    d=F(1,n);R=d
    tile_speeds=[F(1)]
    edges=(-R,R)
    for _ in range(k-2):
        period=lcm(*(v.denominator for v in tile_speeds))
        L=period*(floor(3*R/period)+1)
        s=d/(L-R)
        assert s<min(tile_speeds) and s*(L+R)<1-d
        edges=tuple(x-L for x in edges)+tuple(x+L for x in edges)
        R=L+R
        tile_speeds.insert(0,s)
    # At the outer right boundary all tile runners are clear, and each remains
    # clear for a positive interval to its right. No entry occurs at this edge.
    assert all(min(v*R%1,-v*R%1)>=d and (v*R+d).denominator!=1 for v in tile_speeds)
    after=min((floor(v*R+d)+1-d)/v-R for v in tile_speeds)
    room=min(after,min(b-a for a,b in zip(edges,edges[1:])))
    unit=lcm(*(x.denominator for x in edges))
    z=F(unit*max(1,floor(max(max(tile_speeds),d/room)/unit)+1))
    assert all((z*x).denominator==1 for x in edges)
    period=lcm(*(v.denominator for v in tile_speeds))
    C=period*(floor(R/period)+1)
    count=n-k-1
    while count*d*(C+R+d/z)>=(1-d)*(C-R) or count*d/(C-R)>=min(tile_speeds):
        C+=period
    guard=d/(C-R)
    rational=[i*guard for i in range(1,count+1)]+tile_speeds+[z]
    scale=lcm(*(v.denominator for v in rational))
    speeds=tuple(int(v*scale) for v in rational)
    return speeds,(C-R)/scale,(C+R+d/z)/scale,tuple((C+x)/scale for x in edges)


def verify(n,k):
    d=F(1,n)
    speeds,A,T,edges=build(n,k)
    fast=speeds[-k:]
    budget=2**k-1
    result=advance(A,T,fast,d,budget)
    assert (result.status,result.time,len(result.jumps))==('found',T,budget)
    assert advance(A,T,fast,d,budget-1).status=='cap'
    assert tuple((lap+d)/v for v,lap in result.jumps[1::2])==edges[1:]
    assert all(v==fast[-1] for v,lap in result.jumps[::2])
    assert speeds[0]*A==d and speeds[-k-1]*T<1-d
    assert exact_windows(speeds,d,A,T)==[(T,T)]
    print(n,k,len(result.jumps),'opening',T,'opener',result.jumps[-1])
    if (n,k)==(10,5):
        g=speeds[0]
        K=speeds[-1]//g
        H=F(K,5*(K+1))
        eps=F(1,5)-H
        assert K%5==0 and K*g==speeds[-1] and K*eps==H
        windows=exact_windows((1,2,3,4),H,F(0),F(1))
        assert all(any(F(j,5)-eps<=a<=b<=F(j,5)+eps for j in range(1,5)) for a,b in windows)
        assert min(min(v*H/g%1,-v*H/g%1) for v in speeds)==H
        print('integer speeds',speeds,'anchor',A,'peak',H,'attained',H/g)


if __name__=='__main__':
    for n,k in [(4,2),(6,3),(8,4),(10,5),(11,5),(12,5),(16,5),(12,6),(14,7)]:
        verify(n,k)
