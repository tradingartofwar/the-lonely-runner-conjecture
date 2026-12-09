"""Can a two-gap starting order itself follow a two-gap starting order?"""
from itertools import product
from math import floor
from audit import BOTH
from classify import counts,order_rows
from consecutive import envelopes,disj,solve,system

def adjacent(w,u):
    # Replace the free second gap by a prescribed strict covering chain.
    base=system(12,w,1).removesuffix('(check-sat)')
    code=[base]
    lower=envelopes(12,counts(w),tuple(sorted(set(order_rows(w,12)))))
    prev='6'
    for j,v in enumerate(u):
        t=f'y{j}';x=f'x{w.index(v)}';minp=lower[v][0]
        code.append(f'(declare-const {t} Real)')
        code.append(f'(assert (and (< {prev} {t}) (< {t} (+ {prev} p{v}))))')
        code.append(f'(assert ({">" if j==len(u)-1 else "<="} {t} 11))')
        # The first selected exit x is between 0 and 6 and every y is below 12.
        code.append('(assert '+disj(f'(= {t} (+ {x} (* {6*k} p{v})))' for k in range(floor(2/minp)+1))+')')
        prev=t
    return solve('\n'.join([*code,'(check-sat)']))

if __name__=='__main__':
    for w,u in product(sorted(BOTH),repeat=2):
        ans=adjacent(w,u)
        print(w,u,ans)
        assert ans=='unsat'
