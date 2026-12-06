"""Physical checks of the paired period-wide covering arguments."""
from fractions import Fraction as F
from measure import feasible_intervals, maximum, record


def check_coverage(core, d, old, expected):
    safe = feasible_intervals(core,d)
    half = [(a,b) for a,b in safe if a<F(1,2) and a<b]
    assert half == expected
    assert all((1-b,1-a) in safe for a,b in half)
    for a,b in half:
        k = int(old*(a+b)/2+F(1,2))
        assert max(abs(old*a-k),abs(old*b-k))<=d
        print(core,'can improve on',a,b,'covered by speed',old,'meeting',k)
    return safe


def main():
    c8=(1,5,6,7,11,13)
    check_coverage(c8,F(1,8),4,[(F(25,104),F(23,88)),(F(49,104),F(23,48))])
    c7=(1,2,5,6,7)
    check_coverage(c7,F(2,13),8,[(F(3,13),F(24,91)),(F(14,39),F(24,65))])
    # These closed intervals where one common runner has distance <=1/4
    # overlap and cover [0,1/2]. Their reflections cover the rest.
    frontier=F(0)
    for w,k in ((1,0),(7,2),(6,2),(5,2),(7,3),(6,3)):
        a,b=(k-F(1,4))/w,(k+F(1,4))/w
        assert a<=frontier<b
        frontier=b
    assert frontier>=F(1,2)
    for core,old,new,old_m in ((c7,8,9,F(2,13)),(c8,4,3,F(1,8))):
        s=tuple(sorted((0,*core,old))); t=tuple(sorted((0,*core,new)))
        x,y=[record('proof','',s0,0) for s0 in (s,t)]
        assert x['forecast_time']==y['forecast_time'] and x['search']==y['search']
        assert (x['maximum'],y['maximum'])==(old_m,F(1,4))
        assert all(min(w%4,-w%4)>=1 for w in (*core,new))
        print('one-speed edit',old,new,'search',x['search'],x['forecast_time'],'maxima',old_m,F(1,4))
    s=(1,7,9,11,12,15)
    assert feasible_intervals(s,F(1,7))[0]==(F(5,21),F(5,21))
    assert maximum(s)==(F(3,13),(F(5,13),F(8,13)))
    assert maximum(tuple(range(1,7)))==(F(1,7),tuple(F(j,7) for j in range(1,7)))
    for v in (3,4):
        assert feasible_intervals(tuple(sorted((*c8,v))),F(1,8))[0]==(F(1,8),F(1,8))


if __name__=='__main__':
    main()
