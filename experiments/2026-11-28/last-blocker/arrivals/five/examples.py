"""Verify both slow laps and the exact peak in every displayed physical lineup."""
from fractions import Fraction as F
from math import ceil
from trial import HERE,advance,emit,five,rows
from sharp import exact_windows
from orders import LETTERS,solve
from margins import maximum
from score import feasible_intervals,forbidden_window,physical_blockers

D=F(1,10)


def labels(fast,A,B):
    result=advance(A,F(1),fast,D,15)
    taken=[]
    for v,k in result.jumps:
        taken.append((v,k))
        if (k+D)/v>B:
            return ''.join(LETTERS[fast.index(speed)] for speed,_ in taken),taken
    return '',taken


def open_first(speeds,A,B):
    # Grow the continuously blocked component by sorting open intervals.
    # Strict overlaps merge; touching intervals leave their common point clear.
    from math import floor
    intervals=sorted(((k-D)/v,(k+D)/v) for v in speeds
                     for k in range(ceil(v*A-D),floor(v*B+D)+1))
    end=A
    for left,right in intervals:
        if left>=end:return end
        end=max(end,right)
        if end>B:return None
    return end


def evaluate(case,s,k,prescribed=None):
    a=s[-5];fast=s[-4:]
    A=(k+D)/a; B=(k+1-D)/a
    C=A+F(1,a); E=B+F(1,a)
    w,exits=labels(fast,A,B)
    if prescribed is not None:assert w==prescribed
    measured=[]
    for p,q in ((A,B),(C,E)):
        intervals=exact_windows(s,D,p,q)
        t=intervals[0][0] if intervals else None
        assert open_first(s,p,q)==t
        if t is not None:assert not physical_blockers(s,10,t)
        measured.append(t)
    assert all(exact_windows((v,),D,A,E)==[(A,E)] for v in s[:-5])
    assert bool(w)==(measured[0] is None)
    if w:assert measured[1] is not None
    if all(v%2 for v in s):
        peak,t=F(1,2),F(1,2)
        assert not physical_blockers(s,2,t)
    else:
        peak,t,_=maximum(s)
    if max(s)<1000:
        win=feasible_intervals(s,D)[0]
        assert forbidden_window(s,10)==win
        proposal,why,_=five(s,10)
        assert why=='first' and (proposal[1]+D)/proposal[0]==win[0]
        global_first=str(win[0])
    else:
        global_first=''  # These constructed tests target the named later lap.
    return dict(case=case,speeds=' '.join(str(v) for v in (0,*s)),observer=0,lap=k,
                gap_start=A,gap_end=B,order=w,exit_labels=' '.join(f'{v}:{j}' for v,j in exits),
                first_in_gap=measured[0] or '',next_start=C,next_end=E,
                next_start_blockers=physical_blockers(s,10,C),next_end_blockers=physical_blockers(s,10,E),
                first_in_next_gap=measured[1] or '',global_first=global_first,peak=peak,
                ratio=10*peak,attaining_time=t)


def ledger():
    r=rows(HERE/'witnesses.csv')
    assert sorted(x['order'] for x in r)==solve(10)
    for x in r:
        yield evaluate(x['order'],tuple(map(int,x['moving_speeds'].split())),int(x['slow_lap']),x['order'])
    yield evaluate('both-laps-endpoints-blocked',(1,2,4,5,324,325,338,410,479),104,'fecbf')
    yield evaluate('one-speed-edit',(1,2,4,5,324,325,338,410,478),104,'')
    yield evaluate('second-fastest-guards-both-ends',(1,2,3,4,167,169,170,244,357),32,'efcbfe')


if __name__=='__main__':
    emit(ledger())
