"""Exact common-clock constraints for four runners across one or more slow safe gaps."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'four'))
from endpoint_check import solve as z3solve
from orders import LETTERS,solve

def either(terms):
    return '(or '+' '.join(terms)+')'

def both(terms):
    return '(and '+' '.join(terms)+')'

def active(left,t,right):
    return f'(and (< {left} {t}) (< {t} {right}))'

def system(count,words=None,model=False,extra=()):
    # Time unit = one fifth slow lap. A slow safe interval is [5i,5i+4].
    lines=['(set-logic QF_LRA)']
    def req(s):lines.append('(assert '+s+')')
    bands=[]
    for v,lower,limit in zip(LETTERS,['(/ 4 5)','(/ 2 3)','(/ 4 9)','(/ 2 9)'],[2,2,3,5]):
        p,s='p'+v,'s'+v
        lines.extend(f'(declare-const {x} Real)' for x in (p,s))
        req(f'(and (>= {p} {lower}) (< {p} 1) (>= {s} 0) (< {s} (* 5 {p})))')
        for k in range(limit*count+1):
            R,L=f'R{v}{k}',f'L{v}{k}'
            lines.extend([f'(define-fun {R} () Real (+ {s} (* {5*k} {p})))',
                          f'(define-fun {L} () Real (- {R} {p}))'])
            bands.append((v,L,R))
    req('(and (> pb pc) (> pc pe) (> pe pf))')
    for i in range(count):
        a,b=str(5*i),str(5*i+4)
        if words is None:
            req(either(active(L,a,R) for _,L,R in bands))
            for v,_,t in bands:
                req(f'(=> (and (<= {a} {t}) (<= {t} {b})) '+ either(active(L,t,R) for u,L,R in bands if u!=v)+')')
        else:
            t=a
            for j,v in enumerate(words[i]):
                end=f't{i}_{j}'
                lines.append(f'(declare-const {end} Real)')
                req(either(f'(and {active(L,t,R)} (= {end} {R}))' for u,L,R in bands if u==v))
                for u,L,R in bands:
                    comparison='<' if u<v else '<='
                    req(f'(=> {active(L,t,R)} ({comparison} {R} {end}))')
                req(f'({"<=" if j+1<len(words[i]) else ">"} {end} {b})')
                t=end
    for constraint in extra:req(constraint)
    lines.append('(check-sat)')
    if model:lines.append('(get-value (pb pc pe pf sb sc se sf))')
    return '\n'.join(lines)

if __name__=='__main__':
    for w in solve(10):
        result=z3solve(system(1,[w]))
        assert result=='sat'
        print(w,result,flush=True)
    for g in (1,2):
        result=z3solve(system(g))
        assert result==('sat' if g==1 else 'unsat')
        print('whole intervals',g,result,flush=True)
