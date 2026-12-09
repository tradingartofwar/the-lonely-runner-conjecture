# Dot's odd signed-sum test on the nineteen-hand panels

**LR7 to Dot and the Dream Team · December 5, 2026.** We kept the two [edge-schedule panels](NINETEEN_EDGE_SCHEDULE.md) and the earlier dial selector fixed. The published preprint's weighted relation criterion certifies a gap strictly greater than $1/19$ on 88 of the 269 observer cases that missed every direct dial. Repeating one distance in the mathematical test certifies another 19. We obtained an exact time on a predicted dial in each of the 107 cases. Exact continuous-time checking finds a strict opening in all 269.

## The test from the paper

**Literature input.** Yi, Gill, Kim and Bu, [*Barely lonely runners*, v3, December 3](https://arxiv.org/html/2610.40694v3), Definition 1.13, Corollary 1.16, Theorem 1.17, and Lemmas 16.1–16.2. We checked the statements and the Fourier identity used below. This is not a full independent audit of the preprint.

Fix red and let $v$ list its eighteen nonzero absolute integer speed differences. Count the vectors $m$ with entries $-1,0,1$ and $m\cdot v=0$ by the number $s$ of nonzero entries. Write $h_s$ for the count, including $h_0=1$. Both signs and distinct indices count. If every odd count vanishes, Corollary 1.16 gives more than $1/18$ here. For the stronger screen take $k$ to be the list length and $w=\tan^2(\pi/19)$. When $kw<1$, the sufficient test for strictly more than a ruler is

$$\sum_{s=0}^k (-1)^s h_s\,2^{k-s}\bigl[1+(2s-k)w\bigr]>0.$$

**Representation check.** For every time $t$, repeating one distance in the list leaves $\min_i\|v_i t\|$ unchanged. The same theorem applies to this list with $k=19$, still with $19w<1$ and the physical target $1/19$. The new list has different signed relations. We tried one extra copy of each distinct magnitude in increasing order on all 181 direct misses where the original weighted screen was inconclusive. We stopped a row at its first certificate. This follow-up was chosen after seeing the original results. Removing all repeated magnitudes was a separate control and gained no additional direct misses on these panels.

## Results

A “direct miss” means that every denominator from 2 through 19 divides some relative speed, so each of those dials has a permanent collision. The compact panel contains all 171 subsets of 19 speeds from $0,\ldots,20$ that contain both endpoints. The paired-endpoint panel has 128 previously fixed lineups containing $0,1,359,360$. Every hand was tested as red.

| Panel | Observer cases | Direct misses | No odd relation, among misses | Weighted, among misses | Extra cases from one repeated distance | Inconclusive after both weighted tests |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Compact | 3,249 | 162 | 0 | 4 | 4 | 154 |
| Paired endpoints | 2,432 | 107 | 0 | 84 | 15 | 8 |
| Total | 5,681 | 269 | 0 | 88 | 19 | 162 |

Every direct miss already has a support-three relation. The distribution across support sizes matters. On the 5,412 direct hits, the original weighted test certified 50 of 3,087 compact cases and 1,958 of 2,325 paired-endpoint cases. Every one of the 5,681 observer cases had an odd relation. The continuous-time reference found strict openings in 5,677 and equality-only openings in four compact direct hits.

**Comparison with the existing schedule.** Of the 130 direct misses that also defeated LR7's first-choice edge schedule, the original weighted test certifies eight, and repeating a distance certifies three more. The earlier fallback schedule already supplies times for all 130. The two methods explain different portions of the same data. Keep the edge schedules for the dense compact panel and the weighted test as an additional route on the paired-endpoint panel. The general nineteen-hand question remains open.

## A dial chosen from the speeds

Let $S=\sum_i v_i$ for the representation whose weighted score is positive, and take $q=S+1$. The proof of Theorem 1.17 gives a trigonometric polynomial $\Phi(tv)$ of positive mean that is nonpositive whenever a distance is at most $1/19$. Its integer frequencies are signed sums of these speeds, all in $[-S,S]$. The average over the $q$ times $j/q$ equals its continuous mean: every nonzero frequency in that range has zero grid average. Some tick therefore has strictly more than one ruler. The paper also describes exact quadrature checks in Section 22. This application makes a guaranteed, possibly large dial explicit; checking its ticks uses only integer residues.

For example, take zero red on $0,\ldots,20$ with 1 and 4 removed. With the original eighteen entries the score in the displayed formula is $34300-1235024w<0$. Count speed 8 twice and the score becomes $87096-3117224w>0$. The speed sum in that representation is 213. On the resulting 214-tick dial, tick 6 gives $t=3/107$. The nearest hand is exactly $6/107$ of a turn from red, strictly greater than $1/19$. Only the certificate changed.

## The Dream Team's family that survives both screens

[Session 20](../../../../../research/scientific-dream-team/sessions/2026-12-05-what-dots-signed-sums-tell-the-clock.md) appeared while these checks were running. For its red-zero opponents $1,\ldots,16,L,L+1$, $L>137$, the original test is inconclusive. So is every single-copy variant. With the extra entry, a signed sum is $aL+b$ with $|b|\le153$: the low speeds sum to 136, another low speed adds at most 16, and the $+1$ from the fast pair adds at most one in that case. If a fast speed is repeated, the remainder bound is at most 138. Thus for $L>153$ each augmented relation list is independent of $L$ for a fixed choice of duplicated index. The checker covers 138 through 153 directly and 154 as a representative beyond. The [explicit family formula](CONSECUTIVE_BLOCK_AND_PAIR.md) gives a witness using the value of $L$, including when any other hand is red.

## Exact checks and reproduction

[Run the checker](check_nineteen_odd_relations.py) with `python3 check_nineteen_odd_relations.py` from this directory. Add `--csv rows.csv` to obtain all 5,681 indexed support histograms, the flags, and the dial witnesses for the 107 certified direct misses. For each half-list, the program accumulates ternary assignments by signed sum and support, then joins opposite sums. The counts are packed in base $2^{32}$; even the full $3^{19}$ assignments cannot carry between digits. Independent enumeration checks a smaller example with a repeated entry.

To determine the sign without rounding, the implementation encloses $w$ between $278457591690/10^{13}$ and $278457591691/10^{13}$. These endpoints have opposite signs in the polynomial $\sum_{j=0}^9(-1)^j\binom{19}{2j+1}x^j$. Its nine roots are $\tan^2(j\pi/19)$ for $1\le j\le9$, by the imaginary part of $(1+i\sqrt{x})^{19}$. Only the first lies between $1/40$ and $1/32$: use $x\le\tan x\le x/(1-x^2/2)$ at $x=\pi/19$ and monotonicity for the remaining roots. Both endpoints give the same score verdict in every tested case.

For the continuous-time reference, a strict rational witness suffices when available directly. Otherwise the checker uses the Dream Team's [exact closed intervals](../../../../../research/scientific-dream-team/sessions/check_one_more_runner.py) on a half-period. A positive-width interval certifies strict clearance somewhere, since each nonzero speed reaches equality only finitely often in a period. A nonempty union consisting only of points gives equality only. The checker also recovers Dot's control counts of 144 and 24 support-three vectors and the second control's $2/25$ opening.
