"""Common-start integer witnesses with direct open-block and closed-arc verification."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from examples_six import merged_first
from sharp import exact_windows
from trial_six import advance,emit
from family import clocks

def words_at(q,local,A):
    d=F(1,2*q);a=local['a'];others={v:name for name,v in local.items() if name!='a'}
    words=[]
    for i in (0,1):
        left=A+F(i,a);right=left+(1-2*d)/a
        run=advance(left,right+F(1,a),tuple(sorted(others)),d,2*q+2)
        path=[]
        for speed,lap in run.jumps:
            path.append(others[speed])
            if (lap+d)/speed>right:break
        words.append(path)
    return tuple(words)

def certify(q,local,A,words):
    d=F(1,2*q);a=local['a']
    guards=tuple(range(1,2*q-2,2))
    speeds=guards+tuple(local.values())
    assert len(speeds)==2*q-1 and list(speeds)==sorted(set(speeds))
    assert (a*A-d).denominator==1
    assert words_at(q,local,A)==words
    for i in (0,1):
        left=A+F(i,a);right=left+(1-2*d)/a
        assert all(exact_windows([g],d,left,right)==[(left,right)] for g in guards)
        assert exact_windows(speeds,d,left,right)==[] and merged_first(speeds,d,left,right) is None
    assert all(v%2 for v in speeds)
    return speeds

def lift(q):
    p,x,words=clocks(q);d=F(1,2*q)
    # Increasing Q refines both the initial phases and the normalized periods.
    m=100*q**5
    while True:
        Q=2*q*(2*m+1)
        u=Q//2-(1 if (Q//2)%2==0 else 2)
        inv=pow(u,-1,Q);A=F(u,Q)
        a=Q*Q+(inv*(Q//(2*q)))%Q
        actual={'a':a}
        for v in p:
            phi=(d-x[v]/(q*p[v]))%1
            residue=(2*round((Q*phi-1)/2)+1)*inv%Q
            actual[v]=residue+Q*round((a/p[v]-residue)/Q)
        if list(actual.values())==sorted(set(actual.values())) and words_at(q,actual,A)==words:
            certify(q,actual,A,words)
            return actual,A
        m*=2

def example(q,local,A):
    d=F(1,2*q);a=local['a'];_,_,words=clocks(q)
    speeds=certify(q,local,A,words)
    # Speed 1 rules out earlier times; the other odd guards stay clear here.
    guards=speeds[:-q]
    right=min((1-d)/v for v in guards)
    hit=advance(d,right,tuple(local.values()),d,127)
    assert hit.status=='found'
    assert exact_windows(speeds,d,d,hit.time)==[(hit.time,hit.time)]
    assert merged_first(speeds,d,d,hit.time)==hit.time
    print('global first',hit.time,'jumps',len(hit.jumps),'peak',F(1,2),'at',F(1,2))
    for i in range(3):
        left=A+F(i,a);right=left+(1-2*d)/a
        win=exact_windows(speeds,d,left,right)
        t=win[0][0] if win else None
        assert merged_first(speeds,d,left,right)==t
        print('slow lap',floor(a*left),'first local window',win[:1])
    return speeds

if __name__=='__main__':
    if sys.argv[1:]==['example']:
        local=dict(zip(['a','B','C','D1','D2','H','G'],[913835,913943,915801,1022231,1023021,1216949,1218101]))
        example(7,local,(446341+F(1,14))/local['a'])
    else:
        def sample():
            for q in (6,7,8,9,16,32,64):
                local,A=lift(q)
                yield dict(local_speeds=q,cutoff=F(1,2*q),first_gap_start=A,
                           slow_lap=floor(local['a']*A),odd_guards=f'1..{2*q-3}',
                           local_integer_speeds=' '.join(map(str,local.values())),peak=F(1,2),peak_time=F(1,2))
        emit(sample())
