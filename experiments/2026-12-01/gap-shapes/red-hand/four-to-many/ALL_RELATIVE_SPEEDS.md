# All relative speeds in one clock

Vance's question is whether a hand ever has at least one clock division on both sides. A qualifying instant counts even if its duration is zero. We give a finite arithmetic condition under which a solved small-runner case supplies an opening for a marked hand on an arbitrarily large clock. Its contrapositive restricts the possible failures. We also characterize the isolated openings exactly for integer speeds. The transfer argument below is a research proof candidate pending external review. Neither the transfer nor the arithmetic tests decide the general conjecture.

## One object before choosing red

Take N hands with distinct real speeds, initially together on the unit circle. The signed difference table has entries Dᵢⱼ = vⱼ − vᵢ. Changing red from r to s subtracts Dᵣₛ from every entry of row r. Its additive identities are recorded by a single lattice

$$
\Lambda(v)=\{a\in\mathbb Z^N:\ \sum_j a_j=0,\quad \sum_j a_jv_j=0\}.
$$

For any fixed label r, deleting coefficient aᵣ gives exactly the integer relations among the signed speeds uⱼ = vⱼ − vᵣ, j ≠ r. The inverse map sets aᵣ equal to the negative sum of the other coefficients. For example, v₀+v₂=2v₁ is the same record (1,−2,1,0,…) whichever hand is red. Translation and common nonzero scaling of the speeds preserve the entire lattice.

There is also an exact form of the opening question that eliminates the continuous time variable. Write dⱼ=|uⱼ| and h=1/N. Choose one nonnegative integer lap kⱼ for each opponent. That opponent is safe throughout the closed time interval [(kⱼ+h)/dⱼ,(kⱼ+1−h)/dⱼ]. A witness exists exactly when one common choice of the laps satisfies

$$
N\,|d_l(2k_j+1)-d_j(2k_l+1)|\ \le\ (N-2)(d_j+d_l)\qquad\text{for every pair }j,l.
$$

Indeed these are the pairwise intersection conditions for intervals, obtained by comparing their centers and radii. Intervals on a line with pairwise intersections share a point. The largest left endpoint gives a witness. The non-strict sign keeps a single common endpoint. This equivalence applies to real as well as integer speeds. It leaves an integer feasibility problem, and does not assert that compatible laps always exist.

## How a solved small clock can certify a large one

Fix integers 2 ≤ M < N. Assume the ordinary conjecture is established through M total runners. Set m=N−1, δ=1/M−1/N, and choose any positive integer K satisfying

$$
(1-4\delta^2)^K < (2K+1)^{-m}. \tag{1}
$$

Such a K exists since the left side decays exponentially and the right side polynomially for fixed N and M. No speed enters its definition. For red r, select the members of Λ(v) for which |aⱼ| ≤ K at every label j ≠ r. Their rank is the dimension of their real linear span. There are only finitely many records since |aᵣ| ≤ mK automatically.

**Transfer.** If the selected records have rank at most M−2, red has an actual time with clearance **strictly greater than** 1/N. A common sufficient condition for every red is that the union of these finite lists over all labels has rank at most M−2. If a particular red never exceeds one division, its own list must contain at least M−1 independent records. The conclusion and the finite list both make sense for arbitrary real speeds with exact relations.

**Proof.** Drop coefficient aᵣ. Let E be the span of the resulting bounded integer vectors h with h·u=0. Put W=E perpendicular and let T be the image of W in the m-dimensional torus. W is rational, so T is a closed connected subtorus. It contains the real velocity direction u and has a nonconstant projection to each coordinate since every uⱼ is nonzero. Its codimension is s=rank E.

By Giri and Kravitz, Lemma 3.3, the worst possible maximum clearance among such subtori of codimension s equals the corresponding worst maximum for a one-dimensional subtorus in s+1 coordinates. Their distance from the all-half point is 1/2 minus the clearance. A one-dimensional proper subtorus has an integer direction with all entries nonzero. Signs and repeated magnitudes do not affect the distances. The small-runner result for at most s+2 ≤ M total hands therefore supplies x∈T with every coordinate at distance at least 1/M from zero. This uses compactness of T to attain the bound. [Giri and Kravitz, Lemma 3.3](https://doi.org/10.1017/S0305004125101497) · [Rosenfeld, eight runners](https://arxiv.org/abs/2509.14111) · [Trakulthongchai, nine and ten runners](https://arxiv.org/abs/2511.22427)

To transfer x back to the original clock, use the trigonometric polynomial

$$
P(t)=\prod_{j\ne r}\cos^{2K}\bigl(\pi(tu_j-x_j)\bigr).
$$

The unshifted univariate factor has nonnegative Fourier coefficients supported on the integers from −K to K. They sum to 1 and the middle binomial coefficient is largest, so the constant coefficient is at least 1/(2K+1). In the long-time mean of P, a frequency h survives exactly when h·u=0. Every surviving h is in E. Thus h·x=0 modulo one, since x belongs to the image of W, and its phase factor is 1. Every surviving coefficient is nonnegative, giving mean P ≥ (2K+1)⁻ᵐ from the zero frequency alone. This averaging works for real speeds by integrating each of the finitely many exponentials over [0,T₀] and sending T₀ to infinity.

If red never exceeded 1/N, at each time some coordinate of tu would be at circular distance at least δ from the corresponding coordinate of x. Its unpowered cosine squared is at most cos²(πδ) ≤ 1−4δ², using sin(πδ) ≥ 2δ for 0 ≤ δ ≤ 1/2. The other factors are bounded by 1. Thus P(t) ≤ (1−4δ²)ᴷ at every time, contradicting (1). This proves the transfer. It refines the averaging step in the project's [four-to-1,000 bounded-relations argument](RELATIONS.md) and states it for any solved size and red label.

**Million-hand consequence.** Take M=10, N=1,000,000 and K=2³⁰. Then δ>3/32 and 1−4δ²<31/32. Since (32/31)³²>2, the left side of (1) is less than 2 raised to −33,554,432. The right side exceeds 2 raised to −31,999,968 since 2K+1<2³². Thus an observer who never exceeds one division must participate in a clock with at least nine independent balanced identities in its finite list. Individual identities can have coefficient zero at the red label. Checking such ranks on arbitrary million-hand data can be expensive. This is a necessary structural condition for tightness or failure, not a claim that a particular input has been searched.

For an explicit nonempty class with rank eight, consider N ≥ 11 and speeds 0,…,9, B, B²,…,B^(N−10), where B>45(N−1)K and K≥2 satisfies (1) with M=10. Every coefficient of any record in the union is at most C=(N−1)K in absolute value. The contribution from speeds 0,…,9 has magnitude at most 45C. Reduction modulo B forces that contribution to vanish. Repeated division by B then forces each tail coefficient to vanish. The core's balanced relation space has rank eight, attained by its eight independent adjacent second differences (1,−2,1). This verifies the sufficient condition for every label at every size in this example.

## A shorter identity and an exact test for isolated instants

For integer speeds, a complementary theorem of Beck and Everett gives an additional restriction. If red's maximum is at most 1/N, some balanced identity has **odd aᵣ** and sum of |aⱼ| over j≠r at most 2N+1. Apply their Theorem 1(a) to the distinct positive magnitudes of this row. With m′ ≥ 2 distinct magnitudes, its maximum is at most 1/N ≤ 1/(m′+1), so an odd relation of length at most 2m′+3 suffices. Restore the signs of the differences and use one representative for each magnitude. Parity is preserved and choosing aᵣ balances the relation. If m′=1 the single magnitude reaches 1/2. Absence of such an odd identity proves a strict opening for N≥3. Its presence is inconclusive. [Beck and Everett, Theorem 1(a)](https://arxiv.org/abs/2609.06259)

For a distinct kind of certificate suppose N≥3 and let u,v now be two distinct **positive absolute** magnitudes in the red row. With g=gcd(u,v), the pair can touch the two opposite boundary phases together if and only if

$$
N\mid (u+v)/g.
$$

When it divides, let b be the inverse of u/g modulo N. The candidate times in one unit period, together with their negatives modulo one, are

$$
t=(b+Nj)/(Ng),\qquad 0\le j<g.
$$

Indeed ut≡1/N and vt≡−1/N modulo one imply Ng t is integral by Bézout. Writing c=Ng t gives (u/g)c≡1 and (v/g)c≡−1 modulo N. These force N|(u+v)/g. Conversely, under that divisibility u/g is coprime to N because u/g and v/g are coprime. The displayed times solve both congruences.

**Checking all other opponents at those times yields exactly the isolated qualifying instants.** A folded phase at 1/N is entering its safe arc and a folded phase at −1/N is leaving. With both present and every other constraint safe, the moment qualifies and its two immediate sides fail. Conversely, at an isolated qualifying time, continuity leaves all the strictly clear opponents safe nearby. At least one boundary constraint must cut off the left side and another must cut off the right. Their folded phases have the opposite values above. Repeated magnitudes give identical constraints and cannot supply these two roles. Related maximum-time pair formulas appear in [Kravitz, Proposition 2.1](https://escholarship.org/uc/item/3wx931fh).

## The five-hand clock answers three different questions

For consecutive speeds 0,…,N−1 and red r, the distinct magnitudes are exactly 1,…,m with m=max(r,N−1−r). The maximum is 1/(m+1). The m+1 points 0,t,…,mt include a pair at distance at most 1/(m+1), and time 1/(m+1) attains the bound. In the opposite-boundary test, u+v<2N hence g=1 and u+v=N are necessary. Thus the isolated times are exactly those a/N with gcd(a,N)=1 whose inverse modulo N, chosen between 1 and N−1, lies in [N−m,m]. All other opponents are safe on these grids. For N=5 this gives the following full classification in one period.

| Red speed | Isolated qualifying times | Example strictly above one division |
|---|---|---|
| 0 or 4 | 1/5, 2/5, 3/5, 4/5 | Maximum equals 1/5 |
| 1 or 3 | 2/5, 3/5 | 1/4 gives clearance 1/4 |
| 2 | None | 1/3 gives clearance 1/3 |

An isolated witness can coexist with an open interval elsewhere. For N=16 and red zero the same formula gives exactly the eight odd sixteenths and zero total duration.

## Exact audit and remaining question

Run [all_rows.py](all_rows.py) with Python 3.9 or later. The panel takes every clock with 0 and three through six additional distinct speeds from 1,…,10. It uses all red labels. The odd-relation test computes attainable signed sums at odd lengths through 2N+1. Cancellation preserves parity, and conversely an odd coefficient sum expands into an odd number of signed steps. Independently, a full sweep tests every threshold boundary and a midpoint of each intervening interval. It uses exact fractions and retains singletons. These counts evaluate the odd-relation and isolated-time tests, not the rank theorem.

| Observation | Count |
|---|---:|
| Clocks | 792 |
| Red choices | 4,512 |
| Strict opening certified by absence of a short odd identity | 150 |
| At least one isolated opening, with full agreement on the set of times | 2,050 |
| Both tests give a certificate | 90 |
| Neither test gives a certificate | 2,402 |
| Red choices whose only qualifying times are isolated | 116 |

All 2,402 rows left unresolved by the two tests had a strict opening in the independent sweep. The panel is deliberately dense and exhausts only the stated range. The closed-form isolated-time expression for consecutive clocks is also checked for every red at sizes 3 through 30. The replay checks one 12-hand instance of the rank-eight construction by direct rational witnesses for all its labels.

The remaining problem can be posed for an arbitrary integer clock. Given a red row with many independent short balanced identities, one of them odd at red, and no qualifying opposite-boundary contact, what forces a common choice of lap intervals with overlapping interiors? A counterexample would have to reach this case. A strict-overlap theorem for it would finish the argument. Merely counting identities, or proving that two individual lap intervals can be matched after making fresh lap choices for each pair, does not supply that common choice.
