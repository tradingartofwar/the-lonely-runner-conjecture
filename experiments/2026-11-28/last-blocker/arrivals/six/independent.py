"""Test consecutive gaps from physical band endpoints, without prescribing any handoffs."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'four'))
from endpoint_check import solve,numeral

def check(n,count,lower,upper):
    q=F(n,2)
    code=['(set-logic QF_LRA)']
    def req(c):code.append(f'(assert {c})')
    bands=[]
    for v,low,high in zip('bcdef',lower,upper):
        P,Q=F(low,100),F(high,100)
        x,y=f'p{v}',f's{v}'
        code.extend([f'(declare-const {x} Real)',f'(declare-const {y} Real)'])
        req(f'(and (>= {x} {numeral(P)}) (<= {x} {numeral(Q)}) (>= {y} 0) (< {y} (* {numeral(q)} {x})))')
        for k in range(1+floor((count*q-1+Q)/(q*P))):
            R,L=f'R{v}{k}',f'L{v}{k}'
            code.extend([f'(define-fun {R} () Real (+ {y} (* {numeral(k*q)} {x})))',
                         f'(define-fun {L} () Real (- {R} {x}))'])
            bands.append((v,L,R,k*q*P-Q,k*q*P,(k+1)*q*Q))
    req('(and (< pb 1) (> pb pc) (> pc pd) (> pd pe) (> pe pf))')
    def cover(t,left,right,skip):
        active=[f'(and (< {l} {t}) (< {t} {r}))' for v,l,r,ml,mr,Mr in bands
                if v!=skip and ml<right and Mr>left]
        return '(or '+' '.join(active)+')' if active else 'false'
    for i in range(count):
        a=i*q;b=i*q+q-1
        req(cover(numeral(a),a,a,None))
        for v,_,t,_,mr,Mr in bands:
            lo=max(a,mr);hi=min(b,Mr)
            if lo<=hi:req(f'(=> (and (<= {numeral(a)} {t}) (<= {t} {numeral(b)})) {cover(t,lo,hi,v)})')
        # Redundant necessary point checks reduce Boolean branching.
        for j in range(1,12):
            p=a+(b-a)*j/12
            req(cover(numeral(p),p,p,None))
    return solve('\n'.join([*code,'(check-sat)']))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('case',choices=['12a','12b','13']);a=p.parse_args()
    n,m,lo,hi={'12a':(12,3,[95,92,85,66,57],[100,100,100,76,76]),
               '12b':(12,3,[89,85,78,66,49],[100,100,100,100,81]),
               '13':(13,2,[96,95,91,62,51],[100]*5)}[a.case]
    ans=check(n,m,lo,hi);print(a.case,ans,flush=True);assert ans=='unsat'
