# What happens when fifteen separate opportunities run out?

**Physical clock result.** All 17 hands get their own qualifying time if 14 of their distinct integer speeds lie in a common interval of length 26 and the other three are arbitrary distinct integers. All start together. The final ruler is 1/17 of a turn. The old selection can be any of the 20,058,300 fourteen-subsets of 0 through 26, or a common translate. The previous span was 24, covering 4,457,400 old selections. This is a computer-assisted result for a specified family, pending external review. [Previous proof](FOURTEEN_IN_A_SPAN.md)

The physical span and the magnitude limit below measure different things. In the mechanism tests, red is fixed and 14 opponent magnitudes are chosen from 1 through M. Two other relative magnitudes are specified. The question is what prevents the 14 choices from blocking all the times already safe for those two.

## An exact transition at 28 to 29

The 3,047 terminal pairs from our previous proof all retain a menu of 15 times through M=28. For each menu no one possible old magnitude blocks two times. One extra allowed magnitude changes this. For fixed opponents 1 and 68 and M=29, a menu with that property has **at most 14 times, even if all real times are available**. An explicit 14-time menu attains the bound.

Consider instead the 29 distinct rational times in the verifier. Both fixed hands are clear at every one, and every possible old magnitude spoils at most two. Fourteen actual hands can therefore spoil at most 28 of the times. At least one survives. This extends the counting idea from disjoint blocker sets to bounded overlap.

The upper bound on the first method can also be checked. Partition the half-period at every threshold crossing of an old or fixed magnitude, keeping equality endpoints. Between consecutive endpoints the blocker set is constant. Any allowed interior time can be moved to an adjacent endpoint with a blocker set contained in the original one. For this pair there is no empty blocker set. The only one-element sets are {15} and {16}. The label 1 can never be a blocker at a time already safe for 1. Fifteen disjoint sets would thus use both singletons and thirteen two-element sets to exhaust the 28 available labels. In the exact list of possible two-element sets, the thirteen high labels 17 through 29 can pair with only twelve low partners once the singletons are used. This rules out the required pairing. [Boundary check, endpoints and explicit time lists](packing_boundary.py)

## Overlap counts have a limit too

For the same fixed pair 1 and 68, the following checks keep the physical clock and target fixed while widening the possible old magnitudes.

| Available magnitudes | What the certificate establishes |
|---|---|
| 1–28 | Fifteen candidate instants, each possible old magnitude blocking at most one. |
| 1–29 | Twenty-nine candidate instants, each possible old magnitude blocking at most two. |
| 1–31 | A weighted list with total weight 85. Each old magnitude spoils at most 6, and 14×6=84. |
| 1–32 | The strict weighted counting test fails for every choice of times. Yet 14 actual magnitudes cannot cover a particular list of 38 times. |

For the last line, the verifier assigns integer weights between 0 and 5 to old magnitudes, of total weight 70. At every eligible real time the magnitudes blocking it have weight at least 5. For any probability weighting of eligible times, let Lᵥ be the weight of times spoiled by v. Then the scalar product of L with the old weights divided by 5 is at least 1. Those coefficients are in [0,1] and sum to 14, so the sum of the fourteen largest individual Lᵥ is at least 1. One cannot get the strict inequality needed by simply summing individual blocked weights. The same 14 magnitudes still have to cover all the candidate times jointly. A finite include-or-exclude calculation (or branching over the possible blockers of one missed time) verifies that no set of 14 does so. Fifteen can: magnitudes 2 through 16 together with the fixed 1 force the full 17-gon if they are all clear, and fixed 68 collides with red at those times.

An independently analyzed pair, 1 and 2, has analogous transitions at 31 and 33. There is also an upper bound independent of the pair: when all magnitudes 1 through 34 are possible, no 15 real instants can have pairwise disjoint blocker sets, even before restricting to instants safe for the fixed pair. This follows by giving the 34 speeds weights totaling 71; the blockers at every real time have weight at least 5. Fifteen disjoint sets would thus spend at least 75. At M=33 an explicit 15-time menu exists for the pair 38,45. These are obstructions to specific proof methods. [Independent disjoint and bounded-overlap controls](disjoint_limit.py) · [Weighted versus actual old hands, both pairs](fractional_limit.py)

## How span 26 was certified

1. We checked all selections of at most **14 magnitudes in 1–34 plus two unbounded opponents**. For an original observer, we separately checked at most **13 magnitudes in 1–26 plus three unbounded opponents**, absorbing the smallest into the first result if it is at most 34.
2. For each fixed prefix the checker groups rational time intervals by the set of possible old magnitudes that spoil the interval certificate. It asks whether the permitted number of old magnitudes can meet every usable blocker set. This integer question works with overlapping sets. On a certified interval of width W, r remaining opponents whose minimum exceeds 2r/((17−2r)W) cannot jointly crowd red throughout; for one opponent v the inclusive bound vW≥2/17 suffices. These estimates reduce each search to finitely many branches as in the previous proof.
3. For a newcomer red at w in [−8,34], the old relative magnitudes are at most 34. Reflect the other near cases about 13 and check 170 entire exterior intervals of 27 magnitudes. The previous distant-red method is rerun on all 27 old speeds as simultaneous constraints when |w−13|≥192. These branches cover every possible observer, both signs, and all three additions without an empirical speed ceiling.

Run **python span26_cover.py**. Its two bounded lemmas used 215 first magnitudes and 5,874 terminal pairs, then 184 first magnitudes, 5,311 fixed pairs and 3,470 terminal triples. A separate C++ replay uses denominators through 84, different widths and its own integer set search. It verifies the first lemma with 5,344 terminal pairs and the original-observer lemma from smallest magnitude 1 (without absorption) with 40,442 terminal triples. Compile **g++ -O3 -std=c++17 original_observer_audit.cpp -o audit** and run **./audit --span26**. [Python verifier](span26_cover.py) · [C++ bounded-lemma audit](original_observer_audit.cpp)

## A way to recognize openings directly

On a prime grid, two equally spaced empty ticks on opposite sides of red give an explicit time. This yields a full characterization of which observers qualify on that grid, a sharp lower bound on their number, and an all-observer construction with a million independently variable speeds subject to explicit residue restrictions. [Empty-tick criterion and proof](PRIME_GRID_HOLES.md) · [What prime 31 explains about the original 3,047 pairs](RESIDUE_PACKING.md)

The next structural question is how to certify the minimum number of *actual* old magnitudes needed to meet every opening when the simple counting certificates fail. The 38-time example provides a finite target for finding such a proof without a search over subsets.
