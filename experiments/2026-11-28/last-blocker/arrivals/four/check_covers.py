"""Exact certificates for all branches of the finite bridge tests.

SciPy suggests multipliers. A branch is discarded only after checking an
integer infeasibility certificate against its original weak/strict rows.
"""
from fractions import Fraction
from functools import lru_cache
from math import lcm
import numpy as np
from scipy.optimize import linprog

ZERO = (0,)*7
P = tuple(tuple(int(j==i) for j in range(7)) for i in range(3))
S = tuple(tuple(int(j==i+3) for j in range(7)) for i in range(3))


def constant(t):
    return (0,0,0,0,0,0,t)


def plus(x,y,k=1):
    return tuple(a+k*b for a,b in zip(x,y))


def times(k,x):
    return tuple(k*i for i in x)


def row(x,y,strict=False):
    # x-y <= 0, or x-y < 0 when strict.
    return plus(x,y,-1),strict


def certificate(rows,weights):
    """A positive sum with zero variable coefficients must respect the signs."""
    selected = [(r,Fraction(float(w)).limit_denominator(10**7))
                for r,w in zip(rows,weights) if w>1e-11]
    if not selected:
        return False
    scale = lcm(*(w.denominator for _,w in selected))
    total = ZERO
    strict = False
    for (coeff,flag),weight in selected:
        if weight<=0:
            continue
        total = plus(total,coeff,int(weight*scale))
        strict |= flag
    return total[:6]==ZERO[:6] and (total[6]>0 or (total[6]==0 and strict))


def excluded(rows):
    # Unit shifts here affect which certificate the solver proposes. The
    # exact checker above is the only authority for discarding a branch.
    A = np.asarray([(*c[:6],-1) for c,_ in rows],dtype=float)
    rhs = np.asarray([-c[6]-(1e-4 if strict else 0) for c,strict in rows])
    res = linprog([0]*6+[1],A_ub=A,b_ub=rhs,bounds=[(None,None)]*7,method='highs')
    if not res.success:
        raise ArithmeticError(res.message)
    return res.fun>=-1e-9 and certificate(rows,-res.ineqlin.marginals)


def verify(n,count,test):
    b,c,e = P
    base = [row(e,c),row(c,b),row(b,constant(1))]
    # Independently bounded regime from the width argument.
    base += [row(constant(1),times(2,c)),row(constant(1),times(4,e))]
    if test=='c-fast':
        base.append(row(times(4,c),constant(3)))
    elif test=='e-fast':
        base.append(row(times(7,e),constant(4)))
    elif test=='two':
        # The first two tests have already excluded the other ratios.
        base += [row(constant(3),times(4,c)),row(constant(4),times(7,e))]
    bands = []
    for j,(p,s) in enumerate(zip(P,S)):
        base += [row(ZERO,s),row(s,times(n,p))]
        limit = 2 if j<2 or test=='two' else 4
        for k in range(limit*count+1):
            right = plus(s,p,n*k)
            bands.append((j,k,plus(right,p,-2),right))

    rejected = 0
    @lru_cache(maxsize=100000)
    def viable(rows):
        nonlocal rejected
        if excluded(rows):
            rejected+=1
            return False
        return True

    def cover(gap,t,previous,history,rows):
        end = constant((gap+1)*n-1)
        for j,k,left,right in bands:
            if previous==j or (j,k) in history:
                continue
            active = rows+(row(left,t,True),row(t,right,True))
            if not viable(active):
                continue
            finished = active+(row(end,right,True),)
            if viable(finished):
                if gap+1==count:
                    raise ArithmeticError(f'Unexcluded cover {history+((j,k),)}')
                cover(gap+1,constant((gap+1)*n+1),None,(),finished)
            unfinished = active+(row(right,end),)
            if viable(unfinished):
                cover(gap,right,j,history+((j,k),),unfinished)

    cover(0,constant(1),None,(),tuple(base))
    print(f'n={n} gaps={count} test={test} certified infeasible nodes={rejected}',flush=True)


if __name__=='__main__':
    verify(8,1,'c-fast')
    verify(8,1,'e-fast')
    verify(8,2,'two')
    verify(9,1,'all')
