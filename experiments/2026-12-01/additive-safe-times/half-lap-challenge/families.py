"""Verify the opposite-shift inclusion and the distinct-summands family."""
from fractions import Fraction as Q
from verify import cells_at_threshold, phases, norm
from challenge import HERE
from scale_check import twice
from lonely_runner.checker import exact_maximum


def main():
    for a,b in ((1,4),(3,12),(3,4),(5,7),(8,13),(6,24)):
        p,old=twice((a,b),4)
        for c in (8*b,8*b+1,12*b):
            q,new=twice((a,b,c),5)
            assert all(any(x*p<=l*q and r*q<=y*p for x,y in new) for l,r in old)
    for a in range(5,102,2):
        b=a+2
        core=(a,b,a+b)
        safe=cells_at_threshold(core)
        doubled=phases(safe,2)
        assert all(not x<=Q(1,2)<=y for x,y in doubled)
        same=max(norm(z) for piece in doubled for z in piece)
        assert same<=Q(2,5) and (same==Q(2,5))==(a%5 in (1,2))
        s=Q(1,2*(a+b))
        t=Q(1,2)-s
        assert all(any(x<=z<=y for x,y in safe) for z in (s,t))
        assert (a*t)%1==b*s and (b*t)%1==a*s
        assert (a+b)*s==Q(1,2) and ((a+b)*t)%1==Q(1,2)
        if a==5:
            assert same==Q(13,35) and norm(Q(22,35))==same
            peak=exact_maximum((1,5,7,12))
            assert peak.value==Q(6,19) and Q(9,19) in peak.times
    e=Q(1,73)
    assert (Q(3,5)+e)**2*(Q(3,5)-5*e)==Q(9734144,48627125)>Q(1,5)
    print("18 interval inclusions, 49 family members, small-case peak and Fourier constant checked")


if __name__=="__main__":
    main()
