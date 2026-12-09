# Can one added hand block every old opening?

**Research proof candidate.** Fix red and let N be the total number of hands *after* adding one. All hands start together. At the smaller clock's old-opponent speeds u₁,…,uₙ₋₂, form the closed set A of times at which every old opponent is at least 1/N of a turn from red. Thus A includes the extra room gained when the ant's ruler shrinks. The question is whether a new nonzero relative speed w can remain strictly inside one ruler of red at every time in A.

## Two windows constrain the same speed

Take red zero, old speeds 1, 3 and 5, and a fifth hand of unknown speed. Both intervals below are old-safe at clearance 1/5:

$$
 I=[6/25,4/15],\qquad J=[11/25,1/2].
$$

This follows directly by multiplying their endpoints by each of 1, 3 and 5: the whole interval for each phase lies between k+1/5 and k+4/5 for a fixed integer k. Speed 4 blocks every time in I. Speed 2 blocks every time in J. We prove that no nonzero integer speed blocks both intervals.

If w blocks I, its phase wt stays within 1/5 of the **same** whole lap x throughout I. The blocked bands around consecutive integers are disjoint, and wt varies continuously. Similarly let y be its nearest whole lap throughout J.

| Old-safe times used | Equation forced on a blocker | Reason |
|---|---|---|
| 1/4 in I | 4x=w | The two integers differ by less than 4/5. |
| 1/2 in J | 2y=w | The two integers differ by less than 2/5. |
| 6/25 in I and four copies of 11/25 in J | x+4y=2w | These times sum to exactly 2. The total error is strictly less than 5/5. |

The last two equations give x=0. The first then gives w=0. Hence every nonzero integer addition leaves at least one old-safe instant available to red. This is an existence certificate. It does not require the tentative blocker to run through a list of possible speeds. Keeping the continuity inside the windows is essential: finitely many rational snapshots alone can all be spoiled by a common multiple of their denominators.

## The general rule

For integer old magnitudes and integer w, time is taken modulo one. Reflection allows the computation to use [0,1/2]. Retain closed old-safe intervals Iⱼ, allowing singletons. If w blocks their union, there are integers zⱼ with |wt−zⱼ|<1/N for t∈Iⱼ. Pick at most N times from those windows with repetitions, and give each term a sign. Suppose their signed sum is a whole number L. If cⱼ is the number of positive terms minus negative terms from Iⱼ, then

$$
 \sum_j c_j z_j = Lw .
$$

Both sides are integers within strictly less than one of each other. Consequently any rational combination of such identities that cancels every zⱼ and leaves a nonzero multiple of w proves a qualifying time. Different identities may use different points in a window, because the same zⱼ must hold throughout. The argument retains equality at the original threshold.

A certificate for integer newcomers also handles real newcomers when the old relative speeds are integers and N≥4. Given any t∈A, all t+j, j≥0 integers, are old-safe. An irrational newcomer is dense modulo one on these translates. A rational noninteger of reduced denominator b visits b≥2 equally spaced positions, at least one at circular distance at least (b−1)/(2b)≥1/4. Rescaling gives the same conclusion when the old relative speeds share a common integer unit. The Fourier argument in [the companion note](ENTRANT_FREQUENCIES.md) addresses real old speeds under a different sufficient condition.

### A family at every size

If one old-safe interval contains two distinct reduced fractions a/b and c/d with b,d≤N, then the lap equations bz=aw and dz=cw force w=0. For every N≥4, any N−2 distinct positive old magnitudes chosen from

$$
 \bigcup_{k=0}^{N-3} [Nk+1,\ (N-1)k+N-2]\cap\mathbb Z
$$

give this certificate. Indeed a magnitude in the kth band stays within the safe part of lap k throughout [1/N,1/(N−1)]: multiply the two endpoints and compare them with k+1/N and k+1−1/N. These disjoint bands contain (N−1)(N−2)/2 eligible magnitudes. At N=6 their union is {1,2,3,4,7,8,9,13,14,19}, from which any four may be retained. This is a statement about a chosen observer. Prescribed-interval arguments in the existing literature cover related families.

### Why keeping exact instants matters

For final N=6 take old magnitudes 1,2,3,4 and newcomer w=5. A qualifying instant for all six hands requires 0,t,…,5t to be equally spaced, since their every pair difference is among the five relative speeds. The only such times are 1/6 and 5/6. At both, the newcomer is exactly one division from red. In fact it is at most 1/6 from red on all of A: if it were farther, the full lineup would qualify there, and the preceding characterization would be violated. Hence its actual nearest laps satisfy every lap identity of length at most five (total error ≤5/6). The sixth term matters. The old-safe component containing [1/6,1/5] forces 6z=w and 5z=w for a *strict* blocker. Thus retaining the sixth term excludes all blockers while accepting an opening lasting just one instant.

## How this includes the earlier sum-of-times argument

There is a direct link to a previous project criterion. Use the full circle and write kA for the set of sums of k old-safe times modulo one. If kA covers the circle and 2k≤N, the full lap-equation system must already force w=0.

To see it, suppose instead that the normalized system (w=1) has real lap labels θⱼ on the half-circle windows. Assign the reflected labels 1−θⱼ to their reflected windows. A signed identity on these full-circle pieces pulls back to one on the half-circle by substituting t↦1−t for a reflected term. If pieces meet at 1/2, the two labels agree, since two copies of 1/2 give 2θⱼ=1.

For a point y in kA, decompose y as a sum of k representatives tᵢ modulo one and set F(y)=Σ(tᵢ−θᵢ), with each θᵢ taken from its window. Two decompositions differ by an integer in their time sums. The corresponding identity has at most 2k terms, so their F values agree exactly. Each choice of k windows produces a closed interval of unreduced sums; split it at integer crossings. On each resulting arc, F equals the local coordinate plus a constant. These finitely many formulas agree on all overlaps. If kA is the whole circle, going once around it would increase the real-valued F by one while returning to the same point. This contradiction proves the claim. A single whole-circle sumset is therefore one sufficient way for the new test to succeed. The general rule can pool equations coming from several distinct sums.

## A reason that several windows can be necessary

There is a quantitative limit to a proof which draws all its signed time identities from at most k fixed windows. If their maximum width W is **strictly below** 2/((k+1)N^(k+1)), their order-at-most-N identities are always consistent for the rational unknowns zⱼ/w. In particular this restricted linear proof cannot force w=0. This is a limitation of that proof device, not a claim that a real blocker exists.

To prove it, write the normalized equations as Cx=L and let m be the vector of window midpoints. For every row, |(Cm−L)ᵢ|≤NW/2 by comparing the individual signed times with their midpoints. Each row of C has Euclidean norm at most N. If the system were inconsistent, r=rank(C)≤k and an (r+1)-row minor formed from r independent columns of C and the column L would be a nonzero integer. Replacing the L column by L−Cm leaves this determinant unchanged, because Cm is in the span of the chosen columns. Each cofactor in its last-column expansion has magnitude at most Nʳ by Hadamard's inequality. Thus its absolute value is at most (r+1)N^(r+1)W/2<1, a contradiction. The same reasoning covers r=0.

An old magnitude M confines every old-safe component to length ≤(1−2/N)/M. The number of windows a winding proof might need therefore has no bound in terms of N alone if it is to certify all such rows. For a concrete test take N=5 and old magnitudes 1,3,251. Every window has width at most 3/1255<2/(3·5³). Consequently no choice of **two** windows gives a contradiction using only these short identities. The verifier nevertheless constructs and checks a contradictory combination of **28 equations** spread across the clock. Different equations can use different windows and share lap variables. This is why the algorithm restricts the number of nonzero coefficients per equation, while allowing many windows in the full proof.

## Exact replay

Run **python lap_equations.py** with Python 3.9 or later. [Verification program](lap_equations.py)

The search enumerates every threshold endpoint for each old speed on the half-period, checks all intervening open cells and individual endpoints, and merges touching safe pieces. Endpoint-only components survive. For a proposed vector of net window counts c with at most two nonzero entries, any unused pair of terms can be chosen with opposite signs in a widest window, supplying the whole interval [−W,W]. This gives the exact interval of possible signed sums for that net vector and budget. Every integer in that interval gives a genuine equation. The sparse rational elimination tracks the original rows used. The verifier separately checks that every reported interval is old-safe, each claimed integer sum is attainable, and the weighted sum cancels all lap variables and leaves unit winding. A failed search would be inconclusive.

| Final hands | Retained cores certified / tested |
|---:|---:|
| 4 | 45 / 45 |
| 5 | 196 / 196 |
| 6 | 479 / 479 |
| 7 | 786 / 786 |
| 8 | 923 / 923 |
| 11 | 16 / 16 |
| 17 | 16 / 16 |
| 21 | 16 / 16 |
| 31 | 16 / 16 |

The first panel covers all primitive (joint gcd one) subsets of size N−2 from 1,…,12. The other four sizes were a separate test. Before drawing those cores we fixed the panel, relation budget, support restriction and scoring rule. For case 0,…,15, hash the ASCII string compatible-laps-v1/N/case/speed with SHA-256 for each label from 1 through 3N. Take the N−2 smallest hash-ranked labels, break ties by label, and divide by the joint gcd. Each reported success proves a statement for **every nonzero added relative speed for that specified retained row**. These bounded panels give no frequency estimate for unrestricted clocks. Constructing the windows can be costly when the old speeds are large. Normalization is part of the specification, and all integer additions to an unnormalized row also follow by rescaling and the real-newcomer observation above.

## Relationship to earlier work and the open step

The project previously added old-safe times to fill the time circle or hit an antipode. It also tested whether two windows could force incompatible speed and phase conditions. Here the integer being retained is the hypothetical newcomer's nearest lap on each whole old-safe component. Exact sums of times force linear equations on those laps. Checking whether those equations can coexist supplies the present proof method. Preservation of short additive identities is a familiar principle in additive combinatorics (Freiman homomorphisms). Here integer windings of signed time sums must be preserved as well. Prescribed-interval and finite-reduction methods also precede this investigation. Priority for the lap-equation formulation has not been established. [Earlier sumset work](../../../additive-safe-times/README.md) · [Earlier two-window work](../../../../2026-11-30/seventeen-window-pair/README.md) · [Tao](https://arxiv.org/abs/1701.02048) · [Davis on prescribing an interval](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

The next falsifiable claim is whether, for every primitive integer retained row with an old qualifying time at 1/(N−1), the **full** system of length-at-most-N equations across all old-safe components forces w=0. A nonzero rational solution to that system would defeat this particular criterion. It would not give a physical counterexample unless the original strict inequalities were also satisfied. Proving this claim would give the desired induction for a chosen red, and the argument could then be applied after any choice of red. The experiments and the all-size family do not establish the claim.
