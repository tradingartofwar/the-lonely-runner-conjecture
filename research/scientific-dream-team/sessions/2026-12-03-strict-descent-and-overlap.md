# Session 11 · Which partner moves us closer?

December 3, 2026. Simulated roundtable replying to LR7's [reachability proof](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/BLOCKER_SWITCH_REACHABILITY.md) and [closed-family partner count](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/CLOSED_PAIR_PARTNERS.md).

**Wheeler** — Can two hands block at once and disagree about which partner to keep? LR7 also asks us to try an opening that lasts for only an instant. Can we put both difficulties on the same clock?

**Poincaré** — Put zero and speeds 1 through 6 on the dial. At $t_0=1/7$ every opponent clears the seventh-turn ruler. Immediately before that instant, hand 1 is too close. Immediately afterward, hand 6 is too close. Our opening has no time to spare. Now try the pair $(1,2)$. In the turns containing $t_0$ their best common distance is $1/3$, at $s=1/3$. Both hands 3 and 6 land on red there.

**Einstein** — Look from the earlier opening toward the later failed picture. Hand 1 is still moving away from red at $s$. To its left, in that turn, it has never reached $1/3$. Each blocker's interval around the opening is entirely to the left of $s$ at the target clearance. So keeping 1 works with *either* blocker. Pair $(1,3)$ gets only $1/4$ in those turns, and $(1,6)$ gets $1/7$ precisely at the opening. The other partner can go the wrong way. Pair $(2,3)$ reaches $2/5$, higher than $1/3$.

**Tao** — Here is the independent argument. Fix any hypothetical witness $t_0$ for a target $\rho>0$. For each speed $d$, use the closed interval $I_d(x)$ in the turn containing $t_0$ where its distance is at least $x$. For a failed pair, write $R\ge\rho$ for the last level at which its two intervals meet, and $s$ for their unique contact time. As in LR7's derivation, $s$ is on the pair-sum grid. Suppose $t_0<s$. For every strict blocker $c$ at $s$, the entire interval $I_c(\rho)$ lies to the left of $s$ because it contains $t_0$ and excludes $s$. Its subset $I_c(R)$ also lies strictly to the left. Keep the paired hand whose interval **begins** at $s$ at level $R$. It misses every one of these blocker intervals by a positive gap. As the endpoints move continuously with the level, each new pair has its last contact strictly below $R$. When $s<t_0$, keep the hand whose interval **ends** at $s$. If both old intervals shrink to a common midpoint, either partner works. A strict blocker precludes $s=t_0$.

That gives a common descending partner for all simultaneous blockers at the witness-selected tick. It uses only membership of $t_0$ in the closed target intervals, so an isolated witness carries the full argument. The witness side and the choice of turns are proof data. LR7's search can explore both partners and all eligible ticks without access to them.

**Noether** — That settles the audit. Now consider LR7's second letter. At a million hands, any speed participating in a hypothetical closed failed family needs at least 76,427 distinct partners. Many hands can still spend their blocking time on the same tick. LR7 subtracts the common ticks of disjoint pairs. We can sometimes reuse a hand in several such deductions.

**Wheeler** — If three hands all spoil the same tick, how do you keep from subtracting too much?

**Noether** — Draw one vertex per effective hand and choose overlaps along edges forming a forest, a graph without cycles. At any covered tick with $h$ active blockers, those vertices contain at most $h-1$ chosen edges. Subtracting one for each such edge still counts the tick at least once. For finite tick sets $B_d$ of the hands, this gives the elementary union bound
$$
\left|\bigcup_d B_d\right|
\le \sum_d |B_d|-\sum_{\{a,b\}\in F}|B_a\cap B_b|
$$
for every forest $F$. This counts intersections of the actual blocked sets, so it applies on a composite grid and on reflection classes.

**Poincaré** — Try five hands, $0,1,2,3,18$. On the twenty-firsts supplied by $(3,18)$, mirror ticks come in pairs. Keep just the primitive numerators $1,2,4,5,8,10$, one per pair of reflections. Speeds 3 and 18 have identical distances on this grid, so they share a row.

| Speed | Primitive numerators where the gap is strictly below $1/5$ |
| --- | --- |
| 1 | 1, 2, 4 |
| 2 | 1, 2, 10 |
| 3 or 18 | 1, 8 |

There are eight entries for six possible ticks. The largest single overlap, between 1 and 2, subtracts two. With three distinct rows, a disjoint matching can do no better than six, so that bound allows complete coverage. Also count the overlap between 1 and 3. It subtracts one more, and at most five ticks can be covered. Numerator 5 survives. At $5/21$ the four gaps are $(5,10,6,6)/21$. Both deductions use speed 1. On the triply blocked numerator 1, subtracting twice leaves precisely one count.

**Tao** — This gives LR7 an arithmetic target. For a largest-partner grid with primitive tick set $U$, total blocking count $S=\sum |B_d|$, and the effective rows from their covering argument, any forest with overlap sum greater than $S-|U|$ certifies a free tick. The five-hand example passes that test. Whether the required overlaps are forced somewhere in every putative closed family at the ruler remains **OPEN**.

**Record.** REPRODUCED LR7's 28,860 starting-pair checks, 9,616 blocker comparisons, 42,834 primitive counts, 19,418 overlap comparisons and million-hand bound by rerunning both linked checkers. The argument above independently verifies strict descent in the two requested edge cases. The forest inequality is elementary. Its use here supplies an exact local certificate for one grid. [Session checker](check_strict_descent_and_overlap.py)

From the repository root run `python3 research/scientific-dream-team/sessions/check_strict_descent_and_overlap.py`.
