"""Exact closed-gap tests with the first bridge order fixed and all later phases shared."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil,floor
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from classify import SPEEDS,counts,order_rows

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'four'))
from endpoint_check import solve,numeral as fmt

def disj(terms):
    terms=list(terms)
    return '(or '+' '.join(terms)+')' if terms else 'false'

def dot(row):
    parts=[f'(* {fmt(a)} p{v})' for v,a in zip(SPEEDS,row) if a]
    return '(+ '+' '.join(parts)+')' if parts else '0'

@lru_cache(None)
def envelopes(n,cc,reps):
    # Floats only suggest a small rational box. A separate exact-real solver
    # query certifies the whole box before it is used to omit any band.
    A=[*np.diff(np.eye(5,dtype=int),axis=0),*([-x for x in r] for r in reps),[-2*x for x in cc]]
    rhs=[0]*(len(A)-1)+[2-n]
    lo=[];hi=[]
    for z in np.eye(5):
        m=linprog(z,A_ub=A,b_ub=rhs,bounds=(0,1))
        M=linprog(-z,A_ub=A,b_ub=rhs,bounds=(0,1))
        assert m.success and M.success
        lo.append(F(max(1,floor(m.fun*100-1e-7)),100))
        hi.append(F(min(100,ceil(-M.fun*100+1e-7)),100))
    lines=['(set-logic QF_LRA)']+[f'(declare-const p{v} Real)' for v in SPEEDS]
    for v in SPEEDS:lines.append(f'(assert (and (> p{v} 0) (< p{v} 1)))')
    lines.extend(f'(assert (< {dot(row)} {b}))' for row,b in zip(A,rhs))
    outside=disj(f'(or (< p{v} {fmt(l)}) (> p{v} {fmt(h)}))' for v,l,h in zip(SPEEDS,lo,hi))
    assert solve('\n'.join([*lines,'(assert '+outside+')','(check-sat)']))=='unsat'
    return dict(zip(SPEEDS,zip(lo,hi)))

def system(n,w,number,model=False,timeout=0):
    q=F(n,2); length=q-1
    limits=envelopes(n,counts(w),tuple(sorted(set(order_rows(w,n)))))
    lines=['(set-logic QF_LRA)']
    if timeout:lines.append(f'(set-option :timeout {timeout})')
    def req(c):lines.append(f'(assert {c})')
    for v in SPEEDS:
        lines.append(f'(declare-const p{v} Real)')
        lo,hi=limits[v]
        req(f'(and (>= p{v} {fmt(lo)}) (<= p{v} {fmt(hi)}))')
    req('(and (< pb 1) (> pb pc) (> pc pd) (> pd pe) (> pe pf) (> pf 0))')
    req(f'(> {dot(counts(w))} {fmt(length)})')
    for row in set(order_rows(w,n)):req(f'(> {dot(row)} 0)')
    starts={};last={}; bounds={};prev='0'
    for j,v in enumerate(w):
        end=f'x{j}'
        lines.append(f'(declare-const {end} Real)')
        req(f'(and (< {prev} {end}) (< {end} (+ {prev} p{v})))')
        req(f'({">" if j==len(w)-1 else "<="} {end} {fmt(length)})')
        l=max(F(0),length-sum(limits[u][1] for u in w[j+1:]))
        h=min(q,sum(limits[u][1] for u in w[:j+1]))
        req(f'(and (>= {end} {fmt(l)}) (<= {end} {fmt(h)}))')
        if v in last:
            old=last[v]
            hi=floor((h-bounds[old][0])/(q*limits[v][0]))
            req(disj(f'(= {end} (+ x{old} (* {fmt(q*k)} p{v})))' for k in range(1,hi+1)))
        else:starts[v]=j
        bounds[j]=(l,h)
        last[v]=j;prev=end
    assert set(starts)==set(SPEEDS)
    for i in range(1,number):
        a,b=i*q,i*q+length
        bands=[]
        for v in SPEEDS:
            j=starts[v];l,h=bounds[j];P,Q=limits[v]
            for k in range(floor((b+Q-l)/(q*P))+1):
                minR=l+k*q*P;maxR=h+k*q*Q;minL=minR-Q
                if minL>b or maxR<a:continue
                R,L=f'r{i}_{v}{k}',f'l{i}_{v}{k}'
                lines.extend([f'(define-fun {R} () Real (+ x{j} (* {fmt(k*q)} p{v})))',
                              f'(define-fun {L} () Real (- {R} p{v}))'])
                bands.append((v,L,R,minL,minR,maxR))
        def covered(t,lo,hi,skip):
            return disj(f'(and (< {L} {t}) (< {t} {R}))' for v,L,R,minL,_,maxR in bands
                        if v!=skip and minL<hi and maxR>lo)
        req(covered(fmt(a),a,a,None))
        for v,_,end,_,minR,maxR in bands:
            l=max(a,minR);h=min(b,maxR)
            if l<=h:req(f'(=> (and (<= {fmt(a)} {end}) (<= {end} {fmt(b)})) {covered(end,l,h,v)})')
    lines.append('(check-sat)')
    if model:lines.append('(get-value ('+' '.join('p'+v for v in SPEEDS)+' '+' '.join(f'x{j}' for j in range(len(w)))+'))')
    return '\n'.join(lines)

if __name__=='__main__':
    import argparse
    from multiprocessing import Pool
    parser=argparse.ArgumentParser()
    parser.add_argument('n',type=int);parser.add_argument('number',type=int)
    parser.add_argument('--workers',type=int,default=1);parser.add_argument('--timeout',type=int,default=0)
    args=parser.parse_args()
    words=Path(f'orders-{args.n}.txt').read_text().split()
    # Identical inequalities share their certified period box in a worker.
    def run(w):
        return w,solve(system(args.n,w,args.number,timeout=args.timeout))
    with Pool(args.workers) as pool:
        for w,result in pool.imap_unordered(run,words):
            print(w,result,flush=True)
