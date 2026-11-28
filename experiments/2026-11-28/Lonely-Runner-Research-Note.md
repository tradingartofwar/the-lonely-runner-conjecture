# Lonely Runner research directions: two clocks and prime grids

**Team research note · November 28, 2026**

The note leads with a two-parameter proof candidate for all eighteen reference runners of a rectangular family. The Observatory numbers below come from reanalyzing opened data. The prime-grid reduction translates standard additive combinatorics into exact witness times. The two geometric arguments are proof candidates checked within the team. Independent mathematical review and a priority assessment remain open.

## An 18-runner family from two clock phases

**Proof candidate.** Take the eighteen speeds ip+jq for 0≤i≤5, 0≤j≤2, with p,q positive integers and all speeds distinct. Every runner has a time at which all seventeen opponents are at least 1/18 of a lap away. Normalize gcd(p,q)=1 by rescaling time. This includes the equality control 0,1,…,17 when p=1 and q=6.

Think of the speeds as three rows of six. The phases of the two generators are u=pt and v=qt modulo one. From position (r,s) in the rectangle the other phases are Δi·u+Δj·v, where Δi=i−r and Δj=j−s. Sign reversal of either target phase handles index reflection in the corresponding axis. We may therefore design targets for 0≤r≤2 and 0≤s≤1.

| Reference | Target (u,v) | Numerators against the other runners | Minimum clearance |
|---|---|---|---|
| (0,0) | (1/8,1/8) | i+j is between 1 and 7 | 1/8 |
| s=1 | (2/12,1/12) | 2Δi+Δj lies between −5 and 11 and cannot vanish, since Δj is −1, 0 or 1 | at least 1/12 |
| s=0 and r=1 or 2 | (3/13,−1/13) | 3Δi−Δj lies between −8 and 12 and cannot vanish, since Δj is 0, 1 or 2 | at least 1/13 |

**Why the real clocks get close enough.** The orbit of (pt,qt) on the two-dimensional torus is exactly the set of (u,v) with qu−pv an integer. To check the converse, change the real representatives by integers to make qu−pv zero; Bézout's identity permits this because p and q are coprime. For any target, let e be the signed displacement of qu−pv from its nearest integer. Correct u by −e/(p+q) and v by +e/(p+q). These changes put the point on the orbit and move each coordinate by at most 1/[2(p+q)]. Each relative phase changes by at most seven times that amount because |Δi|+|Δj|≤7. Thus p+q≥164 suffices: 1/13−7/328>1/18. This single inequality covers arbitrarily large speeds.

**Finite remainder.** There are 8,145 ordered coprime positive pairs with p+q<164 that yield eighteen distinct speeds. For all 146,610 choices of pair and reference, a rational time with denominator at most 49 passed the exact 1/18 clearance test against every opponent. The team checked this with both relative distances and sorted physical positions (the neighboring gap in each direction). The standalone verifier below reproduces the finite part.

**Why pursue it.** The proof turns finding times into designing a region in two phase coordinates where the runner has strictly more clearance than required. The size of the margin specifies precisely which parameters still require computation. A natural transfer test moves the corner (5,2) to (6,2), retaining eighteen distinct speeds and two clocks while breaking the rectangle's reflection symmetries. For each reference, exhibit a target with positive margin or report where the construction fails. Compare related results on dense arithmetic progressions before claiming novelty. [Pandey on structured speed sets](https://dml.cz/handle/10338.dmlcz/140683) · [Jain and Kravitz on two-dimensional subtori](https://arxiv.org/abs/2411.12684)

## 1. Read the empty positions on a prime clock

Use n for total runners. They start together on the unit circle, have distinct integer speeds, and equality at clearance 1/n counts. At a grid time a/p, the numerator of each relative position is its speed difference times a modulo p. Let n<p<2n be prime. Exactly three residues violate the target: 0, 1 and −1. The next possible distance, 2/p, exceeds 1/n.

Put the speeds on a p-position clock by reducing them modulo p. Let C be its empty positions. Suppose a chosen runner r has no other speed at its residue. **A witness exists on this grid exactly when two empty positions lie at r−h and r+h for some nonzero h.** Set a to the multiplicative inverse of h modulo p. No opponent can then land one tick on either side of r at time a/p. Conversely a successful numerator supplies exactly such a pair, using its inverse. A collision at r makes the grid unusable for that runner. Collisions elsewhere can leave extra empty positions.

**Collision case.** When p=2n−1 and any two speeds share a residue, there are at least n empty positions. For any r, the sets C and 2r−C have more than p elements between them, so they intersect. For a singleton runner the intersection supplies two distinct empty positions symmetric about r. Thus the only failures in this case are exactly the runners whose own residue is shared.

**Counting consequence.** If all n speeds have distinct residues, the runner residues that fail are exactly the elements outside (C+C)/2. Every empty position is itself in that sumset by repetition. The Cauchy–Davenport theorem gives at most 2n−p+1 failing runners. When p=2n−1 this is at most two. There is also a direct characterization of equality:

* Relative to r there are n−1 pairs of opposite nonzero residues. A grid failure requires one opponent in each pair. If two opponents occupy the same pair, some other pair is empty and its inverse gives a witness.
* Let A be the occupied set. Failure at r means its reflection 2r−A equals the complement of A together with r. If both r and s fail, these two reflected sets differ by exactly one removal and one addition. They are translates by the nonzero step 2(s−r). Along the cycle generated by this step the set has exactly one exit and one entrance. It forms a single consecutive block. Translating and reflecting back shows A is a modular arithmetic progression.
* Conversely, in a progression of length n each endpoint sees one opponent in each opposite pair. Every interior runner sees two immediate neighbors in one pair and gets a witness.
* If A is centrally symmetric, failures occur in reflected pairs. A runner at the center has two reflected opponents in one pair and succeeds. Consequently every centrally symmetric nonprogression with distinct residues gives a grid witness to **every runner**. The times can differ.

For n=19 the prime is 37. Translating the symmetry center to zero leaves 48,620 possible symmetric sets: select 9 from the 18 opposite pairs and include zero. A direct exact computation examined all 923,780 choices of set and reference. Exactly 36 failed, the two endpoints of each of 18 progressions. Thus this is a sufficient condition for infinitely many integer lineups obtained by independently lifting residues modulo 37. Arbitrary integer lineups can have collisions or an exceptional reference. A finite menu of denominators also has a built-in limitation: a relative speed divisible by every denominator collides at every tested time.

The all-set count also follows by counting, without enumerating all sets. Up to translation there are binom(37,19)/37 = 477,638,700 distinct-residue sets. A specified failure at zero chooses one member from each of 18 opposite pairs. Hence the sum of failed roles over translation classes is 2^18. Of the classes, 18 progressions have two failures, 262,108 others have one, and 477,376,574 have none. These are counts of residue sets, not probabilities for a physical-speed generator.

**Connection to earlier work.** The project's prime-lift notes already identify the complete signed residue obstruction for a single reference when p=2n−1. The empty-position view tracks all reference runners at once. Equivalently, at p=2n−1 a successful runner r is the midpoint of two distinct occupied positions as well as of two empty ones. The classical restricted-sumset theorem of Dias da Silva and Hamidoune gives a second proof of the two-failure bound. [Existing project note](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/proof-survivors/README.md) · [Restricted-sumset background](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r100/pdf)

## 2. What happened to the 44 Observatory abstentions

The archived ordinary panel contains 44 distinct lineups on which both frozen rules abstained for the stationary runner. Each lineup consists of the sixteen subset sums, including zero, of four weights. On these opened cases the team tested every reference runner against every opponent using exact integer arithmetic.

| Grids | Roles with a witness out of 704 | Interpretation |
|---|---:|---|
| 17, 19, 23, 29, 31 | 654 | All 44 stationary runners; all 16 roles in 26 lineups |
| 961 alone | 700 | Four roles succeed only on the small-prime side of this comparison |
| Combined | 704 | All 50 roles missed by the five primes recovered |

For weights (46,80,459,647), time 9/19 gives stationary clearance 2/19 across all fifteen moving speeds. Denominator 31 alone covered 35 of the 44 stationary runners. In each of the nine remaining cases, some nonempty subset sum was divisible by 31. The five primes and the lift were selected during exploration. The 704 roles come from 44 related sets of speeds. An independent implementation checked the numbers; generalization requires unopened cases.

**Structural detail for four weights.** If none of the fifteen nonempty subset sums is zero modulo 31, the stationary runner can fail that grid only for a common nonzero multiple of the weights (1,2,4,8), in any order; those tuples do fail. To see this, failure forces the nonempty sums to represent all fifteen opposite pairs once. Write S for all subset sums, including zero, and W for the sum of the weights. Complementing subsets gives −S=S−W. Therefore S and S−W cover the clock and intersect only at zero. W is nonzero. In units of W the indicators at 0 and 1 are both one and thereafter alternate. Equivalently S in units of −2W equals {0,…,15}. Each rescaled weight lies between 1 and 15; adding it to a partial sum at most 15 cannot wrap modulo 31. All sixteen ordinary integer subset sums must therefore be distinct and cover 0 through 15. In increasing order the first weight must be 1 and each next weight must equal the first integer not yet covered. This forces 1,2,4,8. Exhaustion of the 46,376 unordered four-weight residue multisets, including zero and repetition, found 17,876 with a nonempty zero sum, 28,470 successful others, and exactly 30 scaled binary exceptions.

**A control that defeats the entire menu.** Literal weights (1,2,4,8) give physical speeds 0 through 15. At a stationary witness the sixteen points 0,t,…,15t are pairwise separated by at least 1/16 because every nonzero difference has magnitude from 1 through 15. Their spacings must all equal 1/16, so t has reduced denominator 16. Every denominator in the tested menu is odd. The exact time 1/16 works. This distinguishes a missing grid time from a missing lonely time. [Sealed source data and audit](https://github.com/tradingartofwar/the-lonely-runner-conjecture/tree/043bdb0ad78d143deb96da83e395148edbcf0194/observatory/escape_trial/ordinary_adoption)

## 3. A separate 18-runner proof candidate

Fix any sixteen distinct integer speeds in [0,M] including 0 and M. Add integers y>x≥4M and put d=y−x. For **each of the two newcomers**, the team's argument extends the sufficient diameter bound in the repository from 420 to **4,830**. The sixteen original reference roles need their own arguments.

For either newcomer R and 2M/23≤d≤8M/3, take the closed time interval

$$I=[1/(18d),\min(17/(18d),8/(9M))].$$

Its length is the smaller of 8/(9d) and 8/(9M)−1/(18d), each at least 1/(4M). Since R≥4M, some t in I has Rt equal to 17/18 modulo 1. At that time each old speed s has st between 0 and 8/9, hence the newcomer's separation from it is at least 1/18. The choice of I also puts dt between 1/18 and 17/18. Equality is allowed at either endpoint.

For d>8M/3, the existing paper's positive-duration estimate applies. For d<2M/23 and M≤4,830, the positive integer d is below 420. Some q from 2 to 7 does not divide d, so the repository's balanced-time argument covers this case since d<M. Together the ranges exhaust all positive gaps. The algebra was reviewed separately within the team. One direct check at M=4,830, x=19,320, y=19,740 attained minimum 1/18 for each newcomer, even against every integer old speed from 0 through M. Beyond the diameter bound the specific obstruction left by these arguments is a gap divisible by 420 with d<2M/23. [Existing diameter-420 proof and duration bound](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/NEWCOMER_DIAMETER_420.md)

## 4. Which work to pursue

First try the one-corner transfer above. In parallel consider these three narrower questions.

1. **Prime-grid track.** For 19 runners, start with the single reference left over by a nonprogression on the 37-grid. Freeze a witness rule on integer lifts that keep the same residues. Give a challenger the lifts, including adversarial choices; first test a single variable lift and then two. Success is a derivation covering an unbounded family or an exact counterexample to the proposed rule. Include the literal progression as an equality control. Where residues collide, record that obstruction separately. Zhang's tight one-entry modifications provide published comparison cases. [Zhang preprint, v3](https://arxiv.org/abs/2608.13599v3)
2. **Prediction track.** Freeze the five small primes and a 961 fallback; hold back a fresh seed and a separate adversarial panel. Compare to fixed 4 and adaptive on identical inputs. Score all references, record time to produce and verify each witness, and retain every miss. A finer denominator tries more times. Its incremental recovery and work per recovered case both matter.
3. **Interval track.** Independently review the diameter-4,830 derivation. Attack the first uncovered regime d=420 and M>4,830, varying the reference speed as well as M. The existing 19-runner manuscript already treats a particular sixteen-speed core with three arbitrary additions; extending uniform results across cores is a different objective. [Existing three-addition candidate](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/NINETEEN_THREE_ADDITIONS.md)

**Literature position.** Allikvere's September preprint covers 14 and 15 total runners. October deposits claim 16 (Allikvere) and 17 conditional on 16 (Toner); the team did not audit those certificates. For a longer-term alternative to grids, Jain and Kravitz give an explicit finite approach to spectra of one-dimensional orbits within a fixed two-dimensional subtorus. It is relevant when two exact relations among the four weights restrict their phases to such a surface. [14 and 15](https://arxiv.org/abs/2609.02604v2) · [16 deposit](https://doi.org/10.5281/zenodo.23304361) · [17 deposit](https://doi.org/10.5281/zenodo.23552885) · [Relative Lonely Runner spectra](https://arxiv.org/abs/2411.12684)

## Replay the 44-case result with standard Python

Save the code block as replay.py and run it with the path to results.json from the pinned ordinary_adoption directory. The input fingerprint matches the original independent audit. The calculation directly checks all relative speeds and includes equality.


```python
import hashlib
import json
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "21697895ec974f938451372ccfdcd9cb8d0536ca34b5bf121d49233669c9bfe2"
weights = [tuple(row["weights"]) for row in json.loads(raw)["eligible"] if not any(row["safe"])]
assert len(set(weights)) == len(weights) == 44

def witness(distances, denominator):
    for a in range(1, denominator // 2 + 1):
        residues = [(a * d) % denominator for d in distances]
        if all(16 * min(x, denominator - x) >= denominator for x in residues):
            return a
    return None

small_count = lift_count = union_count = stationary_small = 0
for ws in weights:
    speeds = [0]
    for w in ws:
        speeds += [v + w for v in speeds]
    assert len(set(speeds)) == 16
    for r in speeds:
        distances = [abs(v-r) for v in speeds if v != r]
        small = any(witness(distances, p) for p in (17, 19, 23, 29, 31))
        lifted = witness(distances, 961) is not None
        small_count += small
        lift_count += lifted
        union_count += small or lifted
        stationary_small += r == 0 and small
print(small_count, lift_count, union_count, stationary_small)
assert (small_count, lift_count, union_count, stationary_small) == (654, 700, 704, 44)
```

## Replay the 18-runner finite remainder

Run the following with standard Python 3. It requires no input files. For each runner, each bit represents a candidate time numerator; a surviving bit must also pass the explicit distance check.

```python
from functools import lru_cache
from math import gcd

@lru_cache(None)
def safe_mask(gap, den):
    return sum(1 << a for a in range(1, den//2+1)
               if 18 * min(a*gap % den, -a*gap % den) >= den)

pairs = roles = largest = 0
for p in range(1, 164):
    for q in range(1, 164-p):
        if gcd(p, q) != 1:
            continue
        speeds = {i*p+j*q for i in range(6) for j in range(3)}
        if len(speeds) != 18:
            continue
        pairs += 1
        for r in speeds:
            for den in range(2, 50):
                mask = (1 << (den//2+1)) - 2
                for v in speeds - {r}:
                    mask &= safe_mask(abs(v-r) % den, den)
                    if not mask:
                        break
                if mask:
                    a = (mask & -mask).bit_length()-1
                    assert all(18*min((a*(v-r))%den, (-a*(v-r))%den) >= den
                               for v in speeds if v != r)
                    largest = max(largest, den)
                    roles += 1
                    break
            else:
                raise AssertionError((p,q,r))
print(pairs,roles,largest)
assert (pairs, roles, largest) == (8145,146610,49)
```
