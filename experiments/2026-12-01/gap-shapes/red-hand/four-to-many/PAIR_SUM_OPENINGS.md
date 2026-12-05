# What forces one time to survive on a pair-sum grid?

An exact formula represents all integer relative speeds. Its difficulty is to prove that at least one of the candidate grids works for arbitrary speeds. This note tests what information we need to recognize a good grid. A six-hand example separates pairwise counts from the actual answer. A positive result uses missing speed residues to construct a time directly.

## The full question in one formula

Let the clock have circumference one and let $N$ count all hands, including red. All start together. For a designated red speed $w$ put $D_w=\{|v-w|:v\ne w\}$. Repeated magnitudes impose the same distance constraint, but $N$ still counts the original hands. Write $|z|_q=\min(z\bmod q,(-z)\bmod q)$. For at least two distinct positive magnitudes the exact best clearance in **average-gap rulers** is
$$
 R(w)=N\max_{\substack{d,e\in D_w\\d<e}}\ \max_{a\in\{0,\ldots,d+e-1\}}\ \frac{\min_{u\in D_w}|au|_{d+e}}{d+e}.
$$
One remaining magnitude $d$ gives $R(w)=N/2$ at $1/(2d)$. For the integer-speed formulation of the conjecture, the goal is $R(w)\ge1$ for every speed set and every choice of red. Different reds may use different times. The formula preserves equality and isolated instants.

The pair-sum reduction is classical. At a maximum below half a turn the minimum of the triangular distance functions needs an active rising slope and an active falling slope. Equal distances then put those opponents at opposite phases in the positive-magnitude representation, giving $(d+e)t\in\mathbb Z$. At a maximum of half a turn all magnitudes lie at a half turn and any pair works. Rescaling time removes a common speed factor. See Noah Kravitz, [Barely lonely runners and very lonely runners, Proposition 2.1](https://doi.org/10.5070/C61055383). Earlier work in this repository provided [time shifts for dispersed groups](TWO_PRIME_OPENINGS.md).

## The same missing-label rule for every grid

Reduce a candidate time to $a/q$ with $q>1$ and $\gcd(a,q)=1$. Put $h=\lfloor(q-1)/N\rfloor$. There is a qualifying time of reduced denominator $q$ **if and only if** the red speed $w$ is alone in its residue class and some step $x$ coprime to $q$ leaves all the following speed labels empty modulo $q$:
$$
 w-x,\ w+x,\ w-2x,\ w+2x,\ \ldots,\ w-hx,\ w+hx .
$$
The winning numerator is the inverse of $x$ modulo $q$. Multiplying all labels by that numerator puts every forbidden tick strictly less than one ruler from red in correspondence with one of those empty labels; a coincident red tick is handled separately. This proof applies to composite and prime $q$, and to every choice of red. If $h=0$, the test only asks whether red occupies its tick alone.

Taken together with the pair-sum formula, the conjecture for integer speeds asks whether each red has such a pattern on **some divisor of some physical pair sum** (using $2d$ in the single-magnitude case). This equivalence still requires an existence proof. In particular, it can require a composite denominator. For speeds $0,1,\ldots,N-1$ and red zero, one ruler from red for every $jt$ also gives one ruler between every pair $it,jt$, since $|i-j|$ is another speed difference from zero. All $N$ circular gaps must therefore equal $1/N$. It follows that $t$ has reduced denominator exactly $N$, and conversely every such time works. For composite $N$ no prime grid, of any size, can supply that time.

## Six hands show exactly what pair counts lose

Use red zero, $N=6$ and $q=19=1+18$. Mirror numerators $a$ and $19-a$ have the same clearance, so work on the nine choices $1,\ldots,9$. At $a/19$ an opponent blocks red when its distance is at most three ticks. Four ticks suffice since $19/6$ lies between three and four.

| Opponent | Signed numerator choices it blocks |
|---|---|
| 1 or 18 | 1, 2, 3 |
| 4 | 4, 5, 9 |
| 5 | 4, 7, 8 |
| 7 in clock A | 3, 5, 8 |
| 9 in clock B | 2, 4, 6 |

The four common opponents block $1,2,3,4,5,7,8,9$, leaving just 6. Adding 7 leaves 6 available; adding 9 takes it. With 7, the smallest gap at $6/19$ is $4/19$. With 9 the whole 19-grid fails, yet the actual pair $1+9=10$ gives a gap of $1/5$ at $3/10$.

Match speed 7 in A to speed 9 in B, keeping the four common opponents matched to themselves. Each labelled hand has the same blocker count in both clocks. Every labelled pair of hands has the same intersection count, including the two generating hands 1 and 18. After grouping those identical blockers, the four set sizes total 12 and the six pair intersections total 4 in each clock. The triple intersection is empty in A. In B the speeds 4, 5 and 9 all block numerator 4. The two union sizes are therefore $12-4=8$ and $12-4+1=9$. This disproves any exact decision rule for a fixed such grid based only on the individual and labelled pairwise **counts**. Locations of the overlaps retain more information. Pairwise counts can still give sufficient conditions.

## A missing-pattern formula on any odd prime grid

Choose an odd prime $p$ and a red hand. If $p\mid d$ for an opponent, that hand coincides with red at every $a/p$. Otherwise let $G$ be the $(p-1)/2$ nonzero residue classes with opposite signs identified. Write $S=\{[d]:d\in D_w\}\subseteq G$, and $h=\lfloor(p-1)/N\rfloor$. For every nonzero numerator $a$ put $x=[a^{-1}]$.

**Exact test.** The time $a/p$ clears red if and only if $x,2x,\ldots,hx$ all lie outside $S$. Indeed the forbidden nonzero ticks are $\pm1,\ldots,\pm h$ and multiplication by $a^{-1}$ takes their classes to that list. When $h=0$ every nonzero numerator succeeds. A signed survivor gives two actual times per period. A prime grid supplies times of its own and also tests reduced times of any physical pair sum divisible by $p$.

Let $g=(p-1)/2$, $C_{ij}=\#\{x:ix,jx\in S\}$ and $T=\#\{x:x,2x,3x\in S\}$. Here $x$ ranges over $G$. Counting the complement gives the following exact numbers of signed survivors.

| Number of forbidden distances $h$ | Signed survivors |
|---|---|
| 1 | $g-\lvert S\rvert$ |
| 2 | $g-2\lvert S\rvert+C_{12}$ |
| 3 | $g-3\lvert S\rvert+C_{12}+C_{13}+C_{23}-T$ |

Each map $x\mapsto ix$ used here permutes $G$. The $h=3$ row explains why tracking a triple is enough on the 19-grid of the two clocks. In general there are $h$ forbidden distances, so this bounded-order simplification depends on the ratio $p/N$.

Two immediate sufficient conditions illustrate how to use the test.

* If $p=2N-1$ is itself the sum of two distinct opponent magnitudes and no magnitude is divisible by $p$, the generating pair occupies one signed class. There are $N-1$ hands opposing red and $N-1$ available signed classes. At least one class is missing and its inverse supplies a time.
* For $h=2$, doubling permutes $G$ in cycles of length $L$, the least positive exponent with $2^L\equiv\pm1\pmod p$. A failed grid forces $S$ to meet every edge $\{x,2x\}$ in every cycle. At least $(g/L)\lceil L/2\rceil$ occupied classes are necessary. For $N=12$ take $D=\{1,2,3,4,5,6,7,8,23,24,25\}$. The physical grid $p=6+25=31$ has three cycles of length five. There are eight occupied classes and closure requires nine. At $7/31$ red's nearest gap is $3/31>1/12$.

## More than a million hands with a formula for every red

On a prime grid $N<p\le2N$ reserve a set of empty speed labels $B$ such that every residue is a sum of two elements of $B$. Choose any $N$ different labels outside $B$ and any integer speed with each chosen label. For each red label $w$, write $2w=b+c$ with $b,c\in B$. Since $w$ is occupied, $b\ne c$. At $a/p$, where $a(b-w)\equiv1\pmod p$, the two neighboring ticks of red would come from labels $b,c$. Both ticks are empty. Distinct labels ensure that no hand sits on red, so red has at least $2/p\ge1/N$ on each side. This single formula covers every designated hand and every independent lift of the chosen labels.

For $p=2{,}000{,}003$ and $N=1{,}000{,}002$, choose $b=1415$ and reserve the labels $0,\ldots,b-1$ and the positive multiples of $b$ below $p$. Quotient and remainder express every residue as a sum of reserved labels. Only 2,828 labels are reserved. Any 1,000,002 of the remaining 1,997,175 can be chosen, and each physical speed can then change by any multiple of $p$. The result imposes a residue restriction even though there is no bound on the speed spread. The detailed proof and independent checks appear in [Half-prime grids](HALF_PRIME_PAIRS.md).

## Why a bounded list of grids cannot suffice

Fix $N\ge3$ and any integer cutoff $K\ge1$. Take red zero and $D=\{1,\ldots,N-2,L\}$, with $L>\max(K,N-2)$ a multiple of $N-1$ and every integer through $K$. The speed $L$ coincides with red at all rational times of reduced denominator at most $K$. Yet on the physical grid $q=L+1$ use
$$
 t=\frac{L/(N-1)}{L+1}.
$$
The first $N-2$ differences have phases between $t$ and $1-t$ because $(N-1)t<1$. Also $Lt\equiv-t\pmod1$. The nearest clearance is exactly $t\ge1/N$. This is the family in Kravitz's Theorem 3.1, which also proves optimality. Its role here is to show why a fixed denominator cutoff independent of the speed magnitudes misses qualifying times even at fixed $N$.

## Certificates, tests and the next question

* [Composite pair grids](COMPOSITE_PAIR_GRIDS.md) gives exact counts through $q=2N$, a family where every choice on one physical grid disappears, and a residue construction that identifies a winning pair for each red.
* [Half-prime grids](HALF_PRIME_PAIRS.md) analyzes how many red hands can fail on the same grid and gives explicit witnesses for reserved labels.
* [Fixed-red panel and adversarial checks](PAIR_SUM_PANEL.md) compares bounds across all physical pair sums and their reduced denominators. Pairwise spanning-tree bounds have published precedent in Lonely Runner research. See [Perarnau and Serra, Lemma 13](https://arxiv.org/abs/1407.3381).
* Run `python3 check_pair_sum_openings.py` for the examples and the prime formula, including every subset of signed labels for the small primes in the script. The linked studies include separate reproduction commands.

We tested the first local rule suggested by the six-hand example. With eight hands put red at zero and take the other speeds $1,2,3,5,7,8,18$. The entire grid $25=7+18$ closes. After merging the identical blockers 7 and 18, its only triple overlap up to sign is $1,2,3$ at numerator 1. Every pair sum involving any one of these three also closes. The winning sums are 13, 15, 23 and 26, all made from two other opponents. For instance $5+8=13$ gives a nearest gap of $2/13$ at $3/13$.

The unresolved implication concerns *different* grids. We need a restriction that the whole speed set carries from a closed grid to another pair's grid. A concrete next test is to start with the full list of occupied and missing labels on a closed grid, including groups of two that never block together, and test which of those relations survive reduction to divisors of other pair sums. The eight-hand clock and the composite harmonic clocks give controls that a proposed transfer rule must handle.
