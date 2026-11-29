from fractions import Fraction
from math import gcd

base = set(range(18)) | {19}

def clearance(lineup, r, t):
    return min(min(((s-r)*t) % 1, ((r-s)*t) % 1) for s in lineup if s!=r)

def grid_witnesses(lineup, r, q):
    return [Fraction(k,q) for k in range(1,q) if gcd(k,q)==1 and clearance(lineup,r,Fraction(k,q))>=Fraction(1,19)]

challenger = (base-{9,19}) | {342,722}
for q in [*range(1,20),37]:
    assert not grid_witnesses(challenger,0,q)
assert clearance(challenger,0,Fraction(3,28))==Fraction(1,14)
equality = (base-{19}) | {-18}
assert clearance(equality,0,Fraction(1,19))==Fraction(1,19)
for lineup in [base,challenger,equality]:
    for r in lineup:
        assert bool(grid_witnesses(lineup,r,37)) == (r!=0)
print("All named test cases and all 57 roles on the 37-grid passed.")
