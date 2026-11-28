# Overlap between doubling chains guarantees lonely time

**November 28, 2026 · Proof candidate (HYPOTHESIS), pending independent mathematical review.** Vance directed the investigation toward structures beyond a consecutive core. Codex supplied the argument and exact verifier.

Fix one reference runner among 18 common-start runners on a unit track. Suppose its 17 distinct positive integer relative speed magnitudes form at most three disjoint chains. A chain of length $m$ has speeds $a,2a,\ldots,2^{m-1}a$ for an arbitrary positive integer $a$. After dividing by a common speed unit, rationally scaled copies follow by rescaling time. The measure of times in $[0,1]$ at which every relative distance is **strictly greater** than $1/18$ is at least $991/29952$ (about 3.31%). The good set contains open intervals. The bound allows the chains to interlace in any order.

The estimate concerns the designated reference. Changing the reference changes the relative speeds. Independent review of the argument and the priority of this particular duration estimate are open.

The [four-chain extension](FOUR_CHAINS.md) retains unequal lengths in each overlap, improves the three-chain guarantee to 8699/104832 and covers all four-chain partitions.

## Count the blocked times within one chain

Write $E_m=\{t\bmod 1:\min_{0\le j<m}\|2^j t\|\le1/18\}$ and $B_m=|E_m|$. For a chain of scale $a$, the bad set is the inverse image of $E_m$ under multiplication by $a$. This preserves its measure. All interval boundaries have measure zero.

Divide the circle into 18 equal half-open cells. The first and last cells are blocked at step zero, up to endpoints. Under doubling, cell $i$ maps evenly onto cells $2i$ and $2i+1$ modulo 18. Start with $N_1(i)=1$ on cells 1 through 16 and zero elsewhere. Then $N_{m+1}(i)=N_m(2i)+N_m(2i+1)$ on the safe starting cells and zero on the two others, with indices modulo 18. Thus $B_m=1-\sum_i N_m(i)/(18\cdot2^{m-1})$.

## A scale-independent lower bound for pair overlap

The table gives the minimum possible overlap of the blocked times of two length-$m$ chains with arbitrary positive integer scales. The last column gives a ratio attaining the minimum.

| Length $m$ | $B_m$ | Circular components of $E_m$ | Minimum overlap $I_m$ | Scale ratio |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1/9 | 1 | 1/153 | 1:17 |
| 2 | 1/6 | 2 | 1/78 | 2:13 |
| 3 | 2/9 | 4 | 1/36 | 4:11 |
| 4 | 5/18 | 8 | 23/468 | 2:13 |
| 5 | 1/3 | 16 | 97/1248 | 2:13 |
| 6 | 55/144 | 30 | 277/2496 | 2:13 |

Here is the reduction from unbounded scales to the finite certificate. Divide both scales by their gcd, which preserves the joint measure, and call the resulting coprime integers $a,b$. For $0<u<1$ write

$$H_s(u)=\#\{0\le j<s:(j+u)/s\in E_m\}.$$

Parametrize $t=(k+u)/(ab)$ with integer $0\le k<ab$. As $k$ varies, its residues mod $a$ and mod $b$ run once through every pair by the Chinese remainder theorem. The intersection measure is therefore $\int_0^1 H_a(u)H_b(u)\,du/(ab)$. Also $\int_0^1 H_a(u)\,du=aB_m$ by change of variables.

For a union of $P$ disjoint circular intervals, a shifted $b$-point grid has at least $b B_m-P$ hits almost everywhere. Indeed, an arc of length $L$ has at least $bL-1$ hits. If either scale is at least 401, the intersection measure is at least $B_m(B_m-P/401)$. In each row this exceeds the listed minimum.

For scales from 1 to 400 all endpoints of $E_m$ are multiples of $1/M$, where $M=18\cdot2^{m-1}$. Thus each $H_s(u)$ is constant in the interior of each of the $M$ cells. Counting the hits on those cells gives an exact dot product. A scale with $B_m\min H_s/s\ge I_m$ already certifies the result for every partner. After this reduction the six rows require 22, 27, 67, 144, 203 and 457 coprime pair checks respectively. A separately structured sweep merges intervals in physical time and confirms attainment at every stated ratio.

## Combine the chains

Sort the lengths $m_1\le\cdots\le m_h$. Count the longest chain's bad times first. Each other chain adds at most its own blocked measure minus its overlap with the longest chain. The two chains both contain initial segments of length $r_i=\min(m_i,6)$, so their overlap is at least $I_{r_i}$. A time blocked by the anchor and two other chains is counted three times by the initial sum and twice by the subtractions. More generally, the union lies in the anchor set together with the other sets minus the anchor. The strict good duration is at least

$$1-\sum_{i=1}^h B_{m_i}+\sum_{i=1}^{h-1}I_{r_i}.$$

The verifier enumerates integer partitions of 17, independent of the unbounded scales.

| Number of chains | Length partitions | Smallest guaranteed duration | Lengths for that bound |
| ---: | ---: | ---: | --- |
| 1 | 1 | 19751/73728 | 17 |
| 2 | 8 | 671/4992 | 8, 9 |
| 3 | 24 | 991/29952 | 3, 4, 10 |

These are minima of the estimate. For example, at lengths $(3,4,10)$ and scales $(3,5,7)$, direct interval union gives actual good duration $116341/483840$ (about 24.0%). The proof uniform in the scales guarantees 3.31%.

## Replay and limits

Run the standard-library verifier from the repository root.

```sh
python3 experiments/2026-11-28/doubling-chains/verify.py
```

The script also checks scales $(2,3,13)$ at lengths $(5,6,6)$ by direct interval union. A four-chain control of lengths $(3,3,3,8)$ has estimate $-5/96$ despite positive directly measured good duration $99613/443520$ at scales $(3,5,7,11)$. This identifies exactly where using only equally long prefixes loses information. The [follow-up calculation](FOUR_CHAINS.md) uses unequal chains to resolve all four-chain patterns.

Steinerberger (2010) studies globally lacunary speed lists. Perarnau and Serra (2016) study correlations between individual runners' blocked events. The present calculation applies a similar measure question to whole finite blocks with arbitrary interlacing. The earlier repository note treats an infinite dyadic core and one extra speed. The source comparison is preliminary. [Steinerberger](https://cs.uwaterloo.ca/journals/JIS/VOL13/Steinerberger/steinerberger2.pdf) · [Perarnau and Serra](https://doi.org/10.37236/5123) · [Earlier project note](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2d868ab19dba2f55f287ce522a661ec4e8b213f1/experiments/forced-overlap/DYADIC_EXTENSION.md)
