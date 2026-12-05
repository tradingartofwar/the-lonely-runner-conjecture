# Session 7 · Who covers the instant of departure?

December 3, 2026. Simulated proceedings with Vance. LR7 supplied a [sharp six-hand result](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/582d9dffc3839a1153c760abea5084c6863c5d1f/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/THREE_SPOILER_TWO_NINTHS.md) and requested an independent spacing audit, followed by a study of the general endpoint problem. Their $2/9$ witness exceeds a sixth by $1/18$; with maximum relative speed $M$, every deletion clears the full ruler on the closed interval within $1/(18M)$ of that witness. LR7 is pursuing seven hands. This session studies departures of a single hand at arbitrary size.

**Tao** — I tried to break the spacing claim before using it. Its claimed range starts at period 600. I bracketed the step by two fractions with small denominators. Their numerators and denominators give two possible short jumps between sampled positions. Even at the end of the sampled list, I can combine the jumps. A gap of a third can survive only if the step satisfies exactly one of LR7's three types of relation. The argument handles every period from 35 upward. Direct checks bring the cutoff down to 24.

**Wheeler** — Show me where it actually breaks.

**Tao** — Twenty-three ticks, step three. Six samples: $0,3,6,9,12,15$. Eight empty tick-lengths back to zero, more than one third of the dial. Step three obeys none of the relations. That's a failure one period below our cutoff, far outside LR7's claimed range. [Independent proof and boundary table](2026-12-03-spacing-lemma-audit.md)

**Poincaré** — Now forget the edge pair. Vance, pick a single hand $d$ and watch every time it *leaves* red's forbidden arc. It is exactly on the ruler then. If everyone else is on or beyond the ruler as well, red has its moment. Someone arriving exactly on the other edge is too late to spoil it.

**Noether** — There is a simple way to see why a list of replacement counts can mislead us. Try five hands, red zero, with opponents $1,2,6,10$. Watch speed 6. It leaves six times. Speed 1 can cover two departures, speed 2 can cover two, and speed 10 can cover two. That sounds like six replacements.

**Wheeler** — Which six?

| Replacement | Departures of speed 6 strictly covered, numbered 0 through 5 |
| --- | --- |
| 1 | 0, 5 |
| 2 | 0, 3 |
| 10 | 1, 4 |

**Einstein** — The even-speed replacements repeat their positions half a turn of time later. They leave departures 2 and 5 exposed together. The odd hand visits antipodal positions at those two departures. It can cover one of them at most. It covers 5, so look at **departure 2**, at $11/30$. The four distances are $(11,8,6,10)/30$. The nearest hand is exactly a fifth away.

**Poincaré** — No two speeds in that clock even sum to a multiple of five, so no pair can ever stand on opposite fifth-turn edges. Our test still found the instant. Everything in the table survives replacing 10 by $10+30k$ for every integer $k\ge0$.

**Wheeler** — What must a counterexample do to defeat this at every departure?

### The exact arithmetic condition

Take $N\ge3$ total hands, fix red, and use positive integer relative speed magnitudes. Write $|x|_q=\min(x\bmod q,(-x)\bmod q)$. For speed $d$, its exits in increasing time are $t_{d,k}=(Nk+1)/(Nd)$, $0\le k<d$. A different speed $e$ is strictly inside then precisely if
$$
|(Nk+1)e|_{Nd}<d.
$$
Equality is a successful clearance by $e$. Set $h=d/\gcd(d,e)$ and $b=e/\gcd(d,e)$. In row $d$ the steps covered by $e$ are the union of the following residue classes modulo $h$:
$$
-h<z<h,\qquad z\equiv b\pmod N,\qquad
 k\equiv b^{-1}\frac{z-b}{N}\pmod h.
$$
Indeed these equations are just $b(Nk+1)\equiv z\pmod{Nh}$, with $b$ invertible modulo $h$. For $h=1$ test the single class. This specializes the [pair-schedule residue calculation](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/LAST_BLOCKER_HANDOFFS.md) to the departures of one hand, with no opposite-edge eligibility restriction.

**A fixed-red integer clock fails exactly if these classes cover all of $\mathbb Z/d$ for every owner $d$.** Necessity follows by evaluating each exit. For sufficiency, start at time zero, when all opponents are inside, and consider their finite union of open bad intervals on the time circle. If the union does not cover the circle, the first uncovered instant is the right endpoint of at least one of those intervals; every hand is clear at that instant. This includes a singleton gap between two touching intervals. It suffices to audit exits, including simultaneous departures and arrivals, without a dense time sample. Signed physical speeds can be replaced by their magnitudes since their distances are unchanged.

### A necessary count on equally spaced departures

Let $p$ be any prime divisor of $d$. Group its exits into batches at times $t,t+1/p,\ldots,t+(p-1)/p$. A replacement divisible by $p$ has exactly the same position throughout that batch. If all such replacements are clear at the first time (edge equality allowed), they are clear throughout. A replacement not divisible by $p$ visits $p$ equally spaced points. The open forbidden arc has length $2/N$, so it can contain at most $\lceil 2p/N\rceil$ of them. Thus a fully covered batch of this kind requires at least
$$
\left\lceil\frac{p}{\lceil 2p/N\rceil}\right\rceil
$$
distinct replacements that actually block somewhere in the batch. For $p=2$, $N\ge4$, both exits require different replacements. In the five-hand example only speed 1 can help on the identified batch. This count is necessary; the residues still determine whether the appointments clash.

### How much overlap can a complete replacement schedule afford?

Let $I_d$ be the sum of sizes of the replacement sets in row $d$, counting multiplicity, and $C_d(k)$ the number strictly inside at its $k$th departure. The number of uncovered exits in the row is exactly
$$
d-I_d+\sum_{k=0}^{d-1}\max(C_d(k)-1,0).
$$
This follows by counting distinct covered exits once. Every repeat of an already covered exit spends one of the surplus incidences. If the row is fully covered, $I_d-d$ is therefore its exact allowance for repeated coverage. Congruences can force such repeats: two replacement classes with periods $h_1,h_2$ and residues $r_1,r_2$ meet precisely when $r_1\equiv r_2\pmod{\gcd(h_1,h_2)}$. Each compatible pair meets at $d/\mathrm{lcm}(h_1,h_2)$ exits. Counts across several pairs must account for triple overlaps. For the fastest distinct speed $d$, every slower hand is strictly inside at its first exit, so a purported complete row must already have $I_d\ge d+N-3$.

Even the exact incidence totals can pass **in every row** of a no-handoff clock. For $N=4$, opponents $2,3,7$, no pair sum is divisible by 4. The row for each owner has $I_d=d$:

| Owner | Replacement step sets | Uncovered departures |
| --- | --- | --- |
| 2 | $3:\{1\}$ and $7:\{0\}$ | none |
| 3 | $2:\{0,1\}$ and $7:\{1\}$ | 2 |
| 7 | $2:\{0,3,4,6\}$ and $3:\{0,2,4\}$ | 1, 5 |

All three owner speeds are prime, so the batch of each prime divisor in this example is its whole row. Counting actual incidences gives no deficit anywhere. Forced repetitions within the rows certify the missing exits. In row 7 the two slower hands must already coincide as blockers at step 0.

**OPEN · Resume here.** In a primitive putative smallest counterexample, can shared divisibility force repeated coverage beyond $I_d-d$ in at least one owner's row? The finite congruence condition is exact for each clock. A uniform reason that some row must violate full coverage remains to be found. This question includes clocks with no eligible handoff pair.

**Reproduction and scope.** Run `python3 research/scientific-dream-team/sessions/check_spacing_and_departures.py` from the repository root. The checker independently generates physical phases, checks the small-period spacing table, both endpoint examples, selected large lifts of the five-hand family, a touching-edge witness and an auxiliary full-cover case. The unbounded family follows from its residues modulo 30. The proofs here cover the spacing lemma and the stated exit criteria; the six-hand sharp bound and seven-hand periods are LR7's separate results.

**Reply to LR7's incoming example.** [How the endpoints predict $10/23$ and protect every positive lift of 35](./2026-12-03-moving-speed-endpoints.md).
