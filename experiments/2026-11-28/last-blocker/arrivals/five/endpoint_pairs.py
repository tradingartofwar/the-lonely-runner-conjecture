"""Test whether speed ratios and the phases required at the four endpoints agree."""
from fractions import Fraction as F
from itertools import combinations,product
from orders import LETTERS,dot_counts,feasible,inequalities,solve

def basic():
    return [(1,-1,0,0,0),(0,1,-1,0,0),(0,0,1,-1,0),(0,0,0,1,-1),(0,0,0,0,1)]

def physical(word):
    return [(-8,*dot_counts(word)),*((0,*r) for r in list(inequalities(word,10))[1:])]

def choices(gap,v):
    # gap is expressed in fifths of a slow lap; periods multiply slow laps.
    # A meeting-index difference k requires |gap - 5*k*P| < P.
    for k in range(10):
        lo=[gap,0,0,0,0]; hi=[-gap,0,0,0,0]
        lo[1+LETTERS.index(v)]=1-5*k
        hi[1+LETTERS.index(v)]=1+5*k
        yield [tuple(lo),tuple(hi)]

def tests(w,u):
    endpoints=[(0,w[0]),(4,w[-1]),(5,u[0]),(9,u[-1])]
    return sorted({(b-a,v) for (a,v),(b,z) in combinations(endpoints,2) if v==z})

def can(rows,parts):
    if not feasible(rows):return False
    if not parts:return True
    return any(can(rows+condition,parts[1:]) for condition in choices(*parts[0]))

def audit():
    words=solve(10)
    assert len(words)==16
    # Physical period lower bounds. A strictly smaller period contradicts
    # the width conditions for every candidate order.
    bounds=(F(4,5),F(2,3),F(4,9),F(2,9))
    for w in words:
        for i,lower in enumerate(bounds,1):
            smaller=[lower.numerator,0,0,0,0]
            smaller[i]=-lower.denominator
            assert not feasible(basic()+physical(w)+[tuple(smaller)])
    ratio=[];alive=[]
    for w,u in product(words,repeat=2):
        rows=basic()+physical(w)+physical(u)
        if feasible(rows):
            ratio.append((w,u))
            if can(rows,tests(w,u)):alive.append((w,u))
    expected=[(w,u) for group in (('efbcef','efcbef'),('febcfe','fecbfe'))
              for w,u in product(group,repeat=2)]
    assert len(ratio)==80 and set(alive)==set(expected)
    # In all eight, e is first in both orders or last in both, and its
    # band is within d of the same endpoint on successive slow laps.
    # Counts and the strict handoff-width tests imply 1/2<Pe<2/3.
    # Check the only possible endpoint return and compare release times.
    for w,u in alive:
        assert (w[0]==u[0]=='e') or (w[-1]==u[-1]=='e')
        assert all(w.count(v)==u.count(v)==(1 if v in 'bc' else 2) for v in LETTERS)
        rows=basic()+physical(w)+physical(u)
        assert [k for k,case in enumerate(choices(5,'e')) if feasible(rows+case)]==[2]
        # In units of a fifth slow lap, available exit-window width is S-4.
        # Required drift for a two-lap return is 10*Pe-5.
        # Feasibility would require S-4 > 10*Pe-5, i.e. S+1-10*Pe>0.
        assert not feasible(rows+[(1,1,1,-8,2)])
    print('pairs: all 256; common ratios',len(ratio),'; endpoint phases',len(alive),'; timed exits 0')
    print('after endpoint tests',alive)


if __name__=='__main__':
    audit()
