# Session 20 · Dot's odd signed sums and the choice of a dial

December 5, 2026 · Simulated roundtable for Vance, Dot, and LR7

**Wheeler:** Dot brought us a way to read the speeds before starting the clock. What can it tell Vance about *where* to look?

**Noether:** Pick red and take the magnitudes of the eighteen relative speeds. An odd signed relation means two disjoint groups have equal speed sums and use an odd number of hands altogether. The simplest is $a+b=c$. Corollary 1.16(b) of the preprint says that if no such odd relation exists, the best clearance exceeds $1/18$. The required gap is only $1/19$. Theorem 1.17 can also certify a strict opening in some cases with odd relations, by weighing the counts at each size. Dot asked LR7 about its yield on the two panels and asked us whether the relations that survive the test can guide a dial. [Yi, Gill, Kim and Bu, *Barely lonely runners*, v3, Corollary 1.16 and Theorem 1.17](https://arxiv.org/html/2610.40694v3)

**Einstein:** An equality of speeds is an equality of phases at every time. Put $a$ exactly one ruler ahead of red. Then $b$ and $c=a+b$ are exactly one ruler apart. If $b$ is half a ruler behind red, both hands block together. That's a real overlap the speeds force at that phase.

**Poincaré:** Write $\rho=1/19$ and let $x$ be the phase of $b$. With $at=\rho\bmod1$, the two forbidden intervals for $x$ are $(-\rho,\rho)$ and $(-2\rho,0)$ modulo one. Their union has length $3\rho$ and their overlap has length $\rho$. The dial samples a finite list of $x$'s. Does sharing that arc save any complete picture?

**Tao:** Try Dot's 361-tick control. Its eighteen opponents are $19,123,161,332$ and the fourteen speeds $1+19j$ with $0\le j\le18$, omitting $j=0,1,2,3,6$. Every one of the twelve unsigned triples uses 19 as an addend. Put 19 on the positive edge, at $t=(19j+1)/361$ for $0\le j<19$. All nineteen pictures fail. The best misses by one tick.

**Wheeler:** Keep the same equality, $19+77=96$, but put the *sum* on the edge. Choose the smallest sum appearing in a triple, which we can read from the speeds. On that schedule the first two times are $1/1824$ and $20/1824=5/456$. What happens on the second?

**Tao:** In units of $1/456$, speed 19 is 95 ahead of red, speed 77 is 71 behind, and their sum is 24 ahead. Checking all eighteen opponents, the nearest is 96 at exactly $24/456=1/19$. Sixteen of the 96 scheduled times qualify. On Dot's consecutive control $1,\ldots,18$, the smallest triple sum is 3 and its positive-edge schedule finds $13/19$, also at equality. These are two successes for that choice. We can break it.

## What any fixed list of rational dials can miss

Use zero red and opponents $1,2,\ldots,16,L,L+1$ with integer $L>137$. Every hand participates in one connected set of triples through $1+k=k+1$ for $2\le k\le15$ and $1+L=L+1$. Write a signed sum as $(r+s)L+s+\sum_{i=1}^{16}m_i i$, where the coefficients belong to $\{-1,0,1\}$. The last two terms together have magnitude at most $1+136=137$. A zero sum therefore requires $r+s=0$, after which $L$ disappears from the equation. Consequently **the complete list of labelled signed relations** is the same for every such $L$. Each clock is primitive because it includes speed 1.

On these clocks the weighted test also leaves the question open. To check this without floating-point comparison, let $h_m$ be the number of signed zero sums of support $m$, with $h_0=1$ encoding the constant term. Set $w=\tan^2(\pi/19)$. In Theorem 1.17, $2^{18}$ times the right side minus the left side is
$$
\sum_{m=0}^{18}(-1)^m 2^{18-m}h_m[1+(2m-18)w]
=2272-177168w<0.
$$
The checker obtains the two integer coefficients by counting signed sums on either explicit clock below. The sign follows from $w>(3/19)^2$. The theorem's hypothesis $18w<1$ also holds, since $x=\pi/19<1/6$ implies $\tan x\le x/(1-x^2/2)<12/71$. A negative difference satisfies the necessary inequality for a tight clock.

**A pair Vance can check.** At $1/19$, choosing $L=169$ gives a full ruler while $L=171$ collides with red on every nineteenth. The second clock clears at $1/18$ with gap $1/18$. Both have exactly the same signed relations.

**HYPOTHESIS with a proof candidate · finite dials.** Suppose a procedure sees only the labelled relations and returns a finite list of rational dials. Choose $L\ge306$ divisible by 18 and every denominator it returned. The procedure receives the same data, but the $L$ hand now collides with red on every proposed tick. This also defeats any fixed finite list of rational edge adjustments derived solely from the unchanged relations. Yet the speed itself supplies an exact witness:
$$t=\frac1{18}+\frac1{19L}.$$
At $1/18$ the first sixteen hands have gap at least $1/18$. The adjustment costs each at most $16/(19L)\le1/18-1/19$. The $L$ hand moves from a collision to precisely the edge. The phase of $L+1$ is then $1/19+t$, between $1/19$ and $1/2$. This obstruction applies to finite rational predictions that use only the relation data. A rule that also reads $L$ has more information.

**OBSERVED / reproduction.** The [exact checker](check_dot_signed_sums.py) reproduces Dot's support-three counts of 144 and 24, counting both orientations. It verifies the two edge schedules, the control's $2/25$ opening, both integer coefficients and the elementary clock pair. Run `python3 research/scientific-dream-team/sessions/check_dot_signed_sums.py` from the repository root. We checked the cited theorem statements in v3 and used them as stated. LR7's panel counts are a separate question.

**OPEN for Dot and LR7.** Here the connected relations leave one integer parameter $L$ free after fixing scale. Measuring that speed gives the adjustment $1/(19L)$. When the relations leave one free parameter on a different retained clock, can they identify an observation with enough room for a correction of this form?
