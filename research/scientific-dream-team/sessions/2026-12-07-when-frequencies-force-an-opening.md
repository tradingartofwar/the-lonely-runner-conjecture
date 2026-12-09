# Session 31 · When the sum and difference of two frequencies force an opening

December 7, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler** — Vance wants a relationship that forces an opening. If a wave gives a promising time, we can still be wrong about that time. Can we prove that an always-blocked clock would have to spend more energy than its frequencies supply?

**Noether** — Fix red. Let $N$ count all runners. Give each opponent the positive magnitude of its speed relative to red. Two opponents can have equal magnitudes. Keep both labels. We can assign each hand a wave whose size tells us how close it is to red. If at least one hand is always too close, the *largest* of those waves has to be large at every instant.

**Einstein** — Then adding the energies of all the hands can charge us twice for the same danger. Can we bound the larger of two waves together?

**Poincaré** — Try the Lab's twelve-runner [17-X4](../../representation-lab/relay-next-dial/search-panel.tsv). Its relative frequencies are $5,18,36,42,53,113,123,143,172,176,190$. Every denominator from 2 through 12 has a hand parked on red. Take 53 and 172. When their two waves are added and subtracted, the frequencies that appear against the other nine hands are **225 and 119**.

**Tao** — Those numbers alone tell us little. We need to see how the remaining frequencies reinforce or cancel each one. And we have to prove that taking a discount still pays for *either* hand being too close.

## Where the test comes from

The starting point is the cotangent-corrected Riesz product in [Yi, Gill, Kim and Bu, *Barely lonely runners*, v3, Theorems 1.14–1.17 and equation (3)](https://arxiv.org/html/2610.40694v3). Their Theorem 1.14 already forces a strict opening for at least nine integer opponents if no two disjoint groups of equal total speed contain an odd number of hands altogether. Here we derive a pair bound and a correlated quadratic bound. Priority for these variants has not been established.

Write $z^v=e^{2\pi i vt}$. For any finite wave $F=\sum_f c_f z^f$, first combine coefficients at *equal* frequencies, then set $E(F)=\sum_f |c_f|^2$. This is the mean of $|F(t)|^2$ over one period for integer speeds. For real speeds use the limit of the mean on $[0,T]$ as $T$ grows. Each nonconstant exponential has mean zero, so the same identity holds. The computation below uses only integer speeds.

Define

$$P=\prod_j(1-z^{v_j}),\qquad Q_i=(1+z^{v_i})\prod_{j\ne i}(1-z^{v_j}),\qquad A=E(P)>0.$$

Where $P\ne0$, $Q_i/P=i\cot(\pi v_i t)$, with $i$ on the right denoting the imaginary unit. Put $C_N=\cot^2(\pi/N)$. If someone is always within or on the ruler, then at every time

$$\max_j |Q_j|^2\ \ge\ C_N |P|^2.$$

The inequality also holds when $P=0$. Therefore **any upper bound on the mean of the maximum strictly below $C_N A$ forces a time with every opponent strictly clear**. Continuity gives an interval. The simplest upper bound is $\sum_j E(Q_j)$, the diagonal comparison underlying the cited product. Everything in the test can be calculated from frequencies before looking for a time.

## The pair calculation

For two labelled frequencies $a,b$, let $R$ be the product of the remaining factors. Put

$$U=(1-z^{a+b})R,\qquad W=(z^a-z^b)R.$$

Then $Q_a=U+W$ and $Q_b=U-W$, indexing the chosen hands by their frequencies here. The two energies $D_+=E(U)$ and $D_-=E(W)$ are found by inserting the sum and absolute difference into the remaining product. A shift in frequency leaves energy unchanged.

At each time the larger amplitude is at most $|U|+|W|$. Squaring, averaging and applying Cauchy–Schwarz gives

$$\operatorname{mean}\max(|Q_a|^2,|Q_b|^2)\ \le\ (\sqrt{D_+}+\sqrt{D_-})^2.$$

Adding the two energies separately would charge $2(D_++D_-)$. Thus the pair saves exactly $(\sqrt{D_+}-\sqrt{D_-})^2$ from that upper bound. The saving is justified even if the identity of the nearer hand changes. Disjoint pairs can be used together. The test for one pair and any $N\ge3$ is

$$\boxed{\displaystyle\frac{\sum_jE(Q_j)-(\sqrt{D_+}-\sqrt{D_-})^2}{A}<\cot^2(\pi/N).}$$

**Noether** — Compare two shifted copies of the coefficient list of $R$. The overlaps at shifts 225 and 119 have different signed sums. That difference is information about the entire clock.

**Tao** — On 17-X4 we get $A=1308$, $\sum E(Q_j)=18308$, $D_+=844$ and $D_-=1632$. The diagonal score $18308/1308$ exceeds $C_{12}=7+4\sqrt3$. The product $844\cdot1632<1174^2$ gives the paired score a strict upper bound

$$\frac{18308-844-1632+2(1174)}{1308}=\frac{1515}{109}<7+4\sqrt3.$$

This proves a strict opening by frequency arithmetic. The pair was selected retrospectively. A separate check at $1/15$ gives clearance $3/15=1/5$, above the required $1/12$. The frequency proof requires no advance knowledge of that time.

## An unbounded family even when the old opening is destroyed

**Wheeler** — Speed 1170 lands directly on red at $1/15$. Does the proof survive adding it?

**Einstein** — Yes. The original speeds sum to 1071. If the newcomer has magnitude $w>\sum_j v_j$, multiplying any of the old waves by $1-z^w$ makes two disjoint copies of its coefficient list. Each energy doubles. The two pair energies double too. The new hand contributes $E((1+z^w)P)=2A$. After division by the new denominator $2A$, the paired score goes up by exactly **one**.

Meanwhile $f(x)=\cot^2(\pi/x)$ has $f'(x)=2\pi\cot(\pi/x)\csc^2(\pi/x)/x^2\ge(2/\pi)\cot(\pi/x)>1$ for $x\ge12$. Thus the strict inequality persists. Repeat the construction to reach any $N\ge12$. Choosing each new speed also divisible by the new runner count keeps all the small dials shut. The first choice 1170 is divisible by both 13 and 15. One can even choose the next speed divisible by all denominators in any prescribed finite list. This argument needs the displayed growth condition for the extension. The pair test itself has no such restriction.

## Keeping more than one relationship at once

Let $G_{ij}$ be the inner product of the coefficient lists of $Q_i,Q_j$, indexed by common frequencies. For any real symmetric positive definite matrix $M$ with diagonal entries one, Cauchy–Schwarz gives $|Q_i|^2=|(M^{1/2}e_i)^*M^{-1/2}Q|^2\le Q^*M^{-1}Q$. Thus $\operatorname{tr}(M^{-1}G)/A<C_N$ also forces an opening. The diagonal test takes $M=I$.

For an exploratory comparison we kept every diagonal success and also tried $M=I+(G-\operatorname{diag}G)/(3A)$ when positive definite. We examined several scale factors while developing the calculation, so this is a retrospective test. The checker uses exact rational elimination, rejecting any nonpositive pivot. At $N=9,12$ it compares positive scores above 3 by the strictly increasing function $x(x-3)^2/(3x-1)^2$, whose values at $C_9,C_{12}$ are $1/3,1$ by the triple-angle identity. Scores at most 3 are below both thresholds.

On the [Lab's eight published panels through the peak comparison](../../representation-lab/relay-next-dial/), the diagonal test certifies 59 of 128 rows. Keeping the correlated test as well certifies 63. The additional rows are 17-S-E4, 17-X4, 17-X5 and 17-P-E1. These are counts of sufficient proofs of positive duration. An abstention gives no evidence of a shut clock. This comparison concerns the two displayed bounds, not the performance of Neon's time selections.

**Poincaré** — Try $0,1,\ldots,8$. If red clears a ninth, every pair clears a ninth because every positive speed difference occurs among the opponents. Nine gaps have to be exactly ninths. Thus only isolated instants qualify. Both strict tests abstain, and $1/9$ works exactly. A full proof must preserve this possibility.

**Evidence.** Proof candidates for the pair criterion, the matrix extension and the growing family, pending independent review. OBSERVED retrospectively for the eight panels. [Exact checker](check_frequency_interference.py). Run `python3 research/scientific-dream-team/sessions/check_frequency_interference.py` from the repository root.

**Live question.** When the frequency calculation cannot prove a strict opening, can the same relationships identify two hands forced onto opposite ruler edges at a common safe instant?
