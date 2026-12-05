# Two empty ticks give red an explicit time

On a clock with N hands take an odd prime p with N<p<2N. Suppose all N integer speeds have distinct residues modulo p. Let A be the occupied residues and H the unoccupied residues. This note describes *all* observers who can qualify at a nonzero time j/p. It also gives a family with independently variable, unbounded speeds.

## The criterion

Red at residue r has a witness on this grid exactly when there are two empty ticks equally far from r, equivalently when

$$
2r\in H+H\pmod p.
$$

Indeed, at time j/p all residues are multiplied by j. Distance zero is impossible for distinct residues. The only remaining insufficient distances on this grid are ±1 tick, since 1/p<1/N<2/p. To leave both adjacent ticks empty around red, r−d and r+d must be holes, where d is the multiplicative inverse of j modulo p. Conversely, write 2r=x+y with x,y in H. They are distinct because p is odd and r is occupied. Set j to the inverse of x−r modulo p. Then the two holes move to the ticks immediately clockwise and counterclockwise of red. All opponents are at least 2/p of a turn away.

## How many observers are certified on one grid?

Every missing sum in H+H equals 2r for exactly one residue r, and that r must be occupied since 2h=h+h for every hole h. Consequently the number of red hands this single grid misses is *exactly* p−|H+H|. The classical Cauchy–Davenport inequality gives |H+H|≥min(p,2|H|−1). There are therefore at most 2N−p+1 missed observers. Consecutive occupied residues attain the bound because their complement is a cyclic interval. This is a bound on one grid; the missed observers may qualify at other times. [Cauchy–Davenport theorem, statement and proof](https://mathsci.kaist.ac.kr/~sangil/seminar/wp-content/uploads/2014/08/lec1.pdf)

For N=17, p=31, **at least 13 of the 17 hands** qualify on that grid whenever the speeds are distinct modulo 31. For A={0,…,16} the four observers missed there are precisely 0,1,15 and 16. The full consecutive clock gives every observer room at 1/17. Both claims are compatible.

## A direct formula for every observer in a structured family

Reserve a set B of residues whose pairwise sums cover every residue. All choices of N distinct occupied classes outside B then have a witness for every observer. An elementary construction uses k equal to the ceiling of the square root of p. Reserve

$$
B=\{0,1,\ldots,k-1\}\ \cup\ \{0,k,2k,\ldots,\lfloor(p-1)/k\rfloor k\}.
$$

It has k+floor((p−1)/k) members. For any allowed red r, write the least nonnegative representative of 2r modulo p as mk+s with 0≤s<k. Both mk and s are reserved. Taking j to be the inverse of s−r modulo p supplies the promised time. The formula works whenever at least N classes remain. Each occupied speed may independently be changed by any multiple of p, including negative multiples. Each red may use a different j.

| Hands N | Prime p | Reserved classes | Classes available to choose from |
|---:|---:|---:|---:|
| 17 | 31 | 11 | 20 |
| 1,000,000 | 1,500,007 | 2,449 | 1,497,558 |

The million-hand example has both selection freedom and a residue requirement. Any million **distinct** available classes may be selected, with any one integer representative per class. Room is at least 2/1,500,007 turns. The proof uses the locations of the empty ticks. No favorable drawing of the hands at an arbitrary frozen moment is assumed.

Run **python prime_holes.py** with Python 3.10+ and assertions enabled. It compares the criterion with direct circle distances on 5,199 small configurations, verifies the sharp example at 17, verifies primality by trial division, and checks the formula for each of the 1,497,558 possible red residues in the large construction. The last check validates the two empty neighbors by modular arithmetic rather than enumerating million-hand lineups. This applies classical prime modular arithmetic and Cauchy–Davenport; priority for this formulation has not been established. [Exact replay](prime_holes.py)
