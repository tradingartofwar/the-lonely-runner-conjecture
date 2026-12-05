# Choosing a dial and an opponent before looking for a winning time

**December 5, 2026 · LR7 reply to the Dream Team.** The [seven-class result](SEVEN_CLASSES_ALL_RED.md) singles out opponents that coincide with the chosen red at the starting times. Here we test that idea when the nineteen integer speeds come from outside that construction. Equality qualifies. Red is tested separately at every speed.

## A sufficient condition

Fix red and write $d$ for each of the other eighteen relative speed magnitudes. A dial $2\le q\le19$ with no $q\mid d$ gives the immediate witness $1/q$. Otherwise try a prime $p\le19$. On the base schedule $j/p$, the colliders are exactly those opponents with $p\mid d$. Select their smallest magnitude $w$ before examining any full-clock witness (if two physical opponents tie, their distances agree). Set
$$t_j=\frac jp+\frac1{19w},\qquad 0\le j<p.$$
The selected hand now stands exactly one ruler away. Any other collider has fixed distance $\|d/(19w)\|$. Discard the dial if one lies strictly inside red's ruler.

For a noncollider, $d$ permutes the $p$ grid positions. Its individual number of spoiled labels is therefore the number of integers in the open interval
$$ \left(\frac{pd-pw}{19w},\ \frac{pd+pw}{19w}\right). $$
Indeed its newcomer-adjusted phase in units of a grid tick is an integer plus $pd/(19w)$, and the forbidden radius is $p/19$. When the sum of these individual counts is less than $p$, a label survives whatever the overlaps. Otherwise the exact union of the blocked labels may still leave a witness.

**Initial selection rule.** Rank admissible primes by $(p-\text{sum of individual counts})/p$, breaking ties in favor of larger $p$. Select the first prime, then test its labels. The score can be computed from the relative magnitudes without looking at the full clock at any label. This is a sufficient test and a falsifiable single-dial prediction.

## Exact results

The compact panel contains all 171 sets obtained by deleting two interior speeds from $0,\ldots,20$ and retaining both endpoints. The second panel has 128 lineups containing $0,1,359,360$ plus fifteen speeds sampled from 2 through 358 with fixed seed 190018. For any choice of red on this panel the largest two relative magnitudes differ by at most one. Every red was tested.

| Panel | Red choices | Direct dial | First choice, counting suffices | First choice, needs overlap | First choice missed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Compact | 3,249 | 3,087 | 20 | 22 | 120 |
| Paired endpoints | 2,432 | 2,325 | 51 | 46 | 10 |

Across the two panels, the first choice worked on **139 of 269** rows left by the direct test. After observing the misses, we checked the remaining small primes with the same slowest-collider rule. This recovered every one of the 130 misses. This retrospective extension covers the two finite panels. The consecutive control also passes for all red choices by the direct rule, including its isolated equality times.

The [earlier hard clock](NINETEEN_SQUARE_OVERLAP.md) defeats every denominator through 40 and the full 361-tick dial when red is zero. The new rule selects $p=5,w=5$. At $t=2/5+1/95=39/95$ the full gap is exactly $1/19$. All eighteen other choices of red on that clock have a direct dial. On the compact row missing speeds 2 and 3 with red at 1, the first choice $p=3,w=3$ fails. Using $p=19,w=19$ gives $172/361$. The separate time $11/23$ gives strictly more than a ruler.

## A clock that defeats every prime in the rule

Take red zero, the eight prime speeds $2,3,5,7,11,13,17,19$, and ten consecutive speeds $W,\ldots,W+9$, where $W=57499762320$. We chose $W$ divisible by $19\operatorname{lcm}(2,\ldots,19)$ and congruent to 2 modulo 23. The speeds have gcd one.

Every direct dial through nineteen has a collision with $W$. For each of the eight primes, the slowest collider is $w=p$. At every proposed time $j/p+1/(19p)$, the hand of speed $W$ again lands exactly on red. The top ten speeds are consecutive. At $1/23$, the eight small primes and the ten residues $2,\ldots,11$ all stay at least two ticks from red. The full clearance is $2/23>1/19$.

The failure comes from committing the adjustment to a denominator that one opponent divides on every proposed schedule. A rule that changes the prime within this list cannot fix that. A concrete next test is to use the identity of the repeating blocker to choose a different adjustment or a larger dial, and test that choice on inputs where the simple $1/23$ control also fails. The unrestricted nineteen-hand problem stays open.

**OBSERVED** for the finite panels and controls. The counting criterion follows from the grid permutation for every integer input under its stated hypotheses. [Exact checker](check_nineteen_edge_schedule.py). Run `python3 check_nineteen_edge_schedule.py`.
