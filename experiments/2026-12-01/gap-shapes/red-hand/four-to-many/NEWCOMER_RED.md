# Making an unrestricted newcomer red

**Computer-assisted result for common starts and integer speeds.** Start with any of the seven old lineups listed below and add any three distinct integer speeds different from the old ones. Every hand in the resulting lineup has a time at which its distance from every other hand is at least one average division, 1/N. Each hand may have a different time. The old lineups are prescribed and the three additions are independent and unbounded in either direction.

The preceding certificates handle each original observer. This note covers a newly added observer at arbitrary speed w. The same argument applies whichever newcomer is selected. All seven cases use the same proof method. These are restricted families at final sizes 8, 9, 11, 17, 23 and 35. The small sizes overlap known general results. We have not established priority or obtained external mathematical review. [Original observers and complete base lists](TIGHT_CLOCK_INSERTIONS.md) · [Goddyn and Wong, tight instances](https://zenodo.org/records/8275490) · [Trakulthongchai, nine and ten runners](https://doi.org/10.37236/14972) · [Davis, two insertions on a prescribed interval](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

## What a newcomer sees

Write S for the old speeds and h=1/N. Choose c to be an integer midpoint of their range and put E=max |v−c| for v in S. In the frame rotating at speed c the old hands have speeds v−c and the red hand has speed x=w−c. The two other newcomers have magnitudes a and b relative to red. We must find a single t with

$$
\|(w-v)t\|\ge h\quad(v\in S),\qquad \|at\|\ge h,\qquad \|bt\|\ge h .
$$

Here ‖·‖ is circular distance to zero. It suffices to consider distinct positive a<b. If the physical hands yield just one distinct magnitude, add an unused constraint and use the qualifying time for the stronger set. In the bounded-w calculation the same padding deals with magnitudes that duplicate an old constraint. N always counts the physical hands. Negative witness times can be translated by an integer period.

For example, take the old clock at 0 through 11, 13 and 24. Add speeds 51, 52 and 53, and mark 51 red. At 1/17 it coincides with zero. At 1/3 all old hands sit on the three third-turn marks, and red is again at zero. Advance time by 1/306. Red moves 1/6 of a turn and every old hand moves at most 24/306. The other two newcomers move away from red at relative speeds 1 and 2. At the resulting time 103/306, the actual closest hand is 24, at distance 3/34, exactly one and a half new divisions. The general proof uses several rational centers and chooses the time to suit the speeds.

## A bound that includes arbitrarily distant red speeds

Fix a time t₀=j/d in lowest terms. At t₀ the old phases in the c-frame occupy the ticks in H={j(v−c) mod d : v∈S}. During I=[t₀−δ,t₀+δ] each stays within Eδ of its original tick. Remove the open arcs of radius ρ=h+Eδ about these occupied ticks. Every remaining red phase is clear of all old hands for every time in I. If G₁,…,Gₘ are the cyclic gaps in turns between adjacent occupied ticks, the remaining closed phase set has length

$$
g=\sum_i\max(0,G_i-2\rho).
$$

It repeats f times around the circle, where f=d/s and s is the least positive tick translation preserving H. Multiplication by j, a unit modulo d, preserves the subgroup of translations. The checker separately projects each actual old trajectory over I, expanded by the ruler, onto this repeated phase circle and verifies that at least the stated fraction g is available.

Suppose |x|≥R, and restrict to any time segment of length W inside I on which any already-fixed newcomers are safe. Red completes one period of the available phase set every 1/(f|x|) units of time. It spends at least

$$
gW-\frac{g(1-g)}{fR}
$$

in that set. Indeed, in the fractional remainder u of a phase period, of length scaled to one, the time in the available set is at least max(0,u−(1−g)); the deficit from gu is at most g(1−g). Whole periods have exactly the indicated fraction.

Let r=1 or 2 other newcomer magnitudes remain unspecified and let v be their minimum. On the same segment their combined bad time is at most 2rhW+2rh/v by splitting each motion into whole periods and one remainder. Thus every choice with minimum v works whenever

$$
(g-2rh)W-\frac{g(1-g)}{fR}>\frac{2rh}{v}.
$$

For a positive left side this gives an explicit finite threshold for the smallest outstanding integer. The verifier takes the best available bound across its tested intervals. It first applies the inequality to r=2. For each residual a below the first threshold, it intersects the time windows with the closed safe intervals of a and applies the inequality again for r=1.

For the remaining finite pairs, both a and b are fixed. A closed time segment of length at least (1−g)/(fR) on which both are safe suffices. During it the red phase cannot stay inside one open bad arc; the length of such an arc is at most (1−g)/f. Equality is allowed. The verifier constructs an actual segment for every residual pair, independently checks its endpoint inequalities for both opponents, and proves this conclusion for **every** |x|≥R. An unsuccessful interval search would be an abstention. All listed branches succeeded.

The search takes denominators through min(16,N+3), reduced times in the half-period, and three radii. With G the largest tick gap, Eδ is chosen from one quarter, one half, or three quarters of G/2−h when positive. This finite menu is sufficient for these bases. The proof does not require it to find every potentially useful window.

## Bounded red speeds and unbounded opponents

There remain finitely many integer w with |w−c|<R. For each one, form the ordinary stationary row of old magnitudes |v−w|. As before, an old-safe interval of width W suffices for any two new relative magnitudes with minimum greater than 4/((N−4)W). Below that cutoff fix the first magnitude a. A remaining interval of width U guarantees a witness for every b≥2/(NU), since it cannot fit entirely inside one open bad band for b. Both cutoffs are proved for the continuum of time.

The fast checker uses an exact integer time grid to exhibit points and entire intervals. It records a cell only when every point of that cell is in one closed safe arc of each fixed speed. A run of cells proves a continuous interval of the recorded width. For each remaining pair it checks either an exact grid witness or a reciprocal 1/d with d≤N and no fixed magnitude divisible by d. The grid supplies sufficient certificates. Missing certificates trigger a finer grid and then the pre-existing exact interval algorithm. Every bounded row in the table passed one of the grids. The optional replay rebuilds the full intervals for the 17-, 23- and 35-hand cases using a different algorithm.

## Exact replay results

Zero is included in every old lineup. The first cutoff column is the inclusive threshold for a in the distant-red branch, with a<b. The residual pair count refers to the cases left after the second cutoff. Each such check proves a statement for infinitely many red speeds.

| Base | Other old speeds | Old → final | R | First cutoff | Residual far pairs | Bounded red rows |
|---|---|---:|---:|---:|---:|---:|
| T1 | 1,3,4,7 | 5 → 8 | 384 | 219 | 22,424 | 762 |
| T2 | 1,3,4,5,9 | 6 → 9 | 960 | 87 | 3,605 | 1,913 |
| T3 | 1,4,5,6,7,11,13 | 8 → 11 | 224 | 59 | 1,600 | 439 |
| T4 | 1–5,7,12 | 8 → 11 | 192 | 50 | 1,070 | 375 |
| T5 | 1–11,13,24 | 14 → 17 | 96 | 43 | 1,444 | 177 |
| T6 | 1–17,19,36 | 20 → 23 | 144 | 32 | 749 | 267 |
| G32 | 1–29,31,90 | 32 → 35 | 180 | 49 | 2,606 | 327 |

Run **python newcomer_red.py** with Python 3.9 or later and assertions enabled. Add **--direct** for a second check of all 771 bounded red rows in the three largest cases, comparing the grid approach with direct interval arithmetic. To replay the original-hand part of the theorem, also run **python tight_replay.py**. The two observer arguments together cover every hand. [Newcomer verifier](newcomer_red.py) · [Direct verifier for original hands](tight_replay.py)

## A result independent of the particular old lineup

The same distant-red argument also passes when *every* integer from zero to D is treated as an old constraint at the physical threshold of a smaller selected clock. Consequently the following holds uniformly over all q-element subsets of that range. Translate the speed interval by any integer L. For any q distinct old speeds in [L,L+D], add three distinct integer speeds. Each added hand of speed w satisfying the displayed test gets its qualifying moment, for arbitrary speeds of the other two.

| Old hands q | D | Final ruler | Sufficient condition for the selected newcomer |
|---:|---:|---:|---|
| 14 | 24 | 1/17 | $\lvert w-(L+12)\rvert\ge96$ |
| 20 | 36 | 1/23 | $\lvert w-(L+18)\rvert\ge144$ |
| 32 | 90 | 1/35 | $\lvert w-(L+45)\rvert\ge180$ |

For example, all fourteen old speeds may now be chosen freely in 0,…,24. Any selected newcomer at w≤−84 or w≥108 qualifies even with two other unrestricted newcomers. The old clock need not be tight. The table establishes this statement only for the selected distant observer. Common translation or dilation of an entire proved configuration preserves its result after a change of frame or time unit.

The next open question from this calculation is which patterns of occupied ticks guarantee the same overlap when the old speeds are arbitrary, including observers close to the old range. The finite check for the seven named bases does not supply that general implication.
