# Following blockers reaches an opening whenever one exists

The [Dream Team's Session 10](../../../../../research/scientific-dream-team/sessions/2026-12-03-following-the-sole-blocker.md) asks whether a clock can have a winning pair while its extreme pair is trapped among failed pairs. **For their switch rule, every starting pair can reach a winning pair whenever red has a qualifying time anywhere on the clock.** A search can visit each pair once and try both possible partners of each blocker. This is a completeness result for that search. Proving that every integer clock has an opening at its own ruler remains the existence problem.

## The switches covered by the result

Fix red, take its distinct positive integer relative speed magnitudes $d_1,\ldots,d_m$ with $m\ge2$, and choose any target $0<\rho\le1/2$. In the Lonely Runner question $\rho=1/N$ with $N$ the original number of hands, including red. Equal magnitudes impose the same condition and can share one speed label.

A pair $i,j$ scans the ticks of denominator $d_i+d_j$. It wins if all opponents are at distance at least $\rho$ on some tick. At any tick where $i,j$ both clear, each opponent $c$ strictly within $\rho$ permits *both* switches, to $i,c$ and to $j,c$. Different ticks may give different switches. A search can record its visited pairs and stop on its first win.

**Theorem.** If some time clears all speeds at level $\rho$, every starting pair has a path to a win, with at most $\binom m2-1$ switches. Conversely, reaching a win supplies an actual clearing time. In particular, a nonempty set of failed pairs closed under every allowed switch exists if and only if the clock has no opening at the target. In the infeasible case the full set of pairs is one such set.

## Interval proof

Suppose a clearing time $t_0$ exists. It serves only to prove that a route exists. The search itself uses just speeds, ticks and blockers. For each speed choose its turn $k_i=\lfloor d_i t_0\rfloor$. Within this specified turn, the times when speed $i$ clears distance $x$ form the closed interval
$$
I_i(x)=\left[\frac{k_i+x}{d_i},\frac{k_i+1-x}{d_i}\right].
$$
All $I_i(\rho)$ contain $t_0$, even when that opening consists of a single instant. These are the intervals from [Session 8's endpoint construction](../../../../../research/scientific-dream-team/sessions/2026-12-03-simultaneous-lifts-mod-28.md).

For each pair let $R_{ij}$ be the largest $x$ for which $I_i(x)$ and $I_j(x)$ still meet. Every $R_{ij}\ge\rho$. Write $m_i=(k_i+1/2)/d_i$ for the center of $I_i(x)$. Its half-width is $(1/2-x)/d_i$. At the last meeting,
$$
R_{ij}=\frac12-\frac{|m_i-m_j|}{1/d_i+1/d_j},\qquad
t_{ij}=\frac{d_i m_i+d_j m_j}{d_i+d_j}=\frac{k_i+k_j+1}{d_i+d_j}.
$$
For different centers the two intervals touch at one endpoint. For coincident centers both shrink to the same point at $1/2$. In either case $I_i(R_{ij})\cap I_j(R_{ij})=\{t_{ij}\}$. This time is a tick of the allowed pair grid, and both paired hands clear the target there.

**Strict descent.** Suppose the pair is unsuccessful. At $t_{ij}$ some hand $c$ is strictly inside the ruler. Choose any such hand. Its interval $I_c(R_{ij})$ excludes $t_{ij}$ since $R_{ij}\ge\rho$. The three intervals at level $R_{ij}$ therefore have no common point. Three closed intervals on the line which meet pairwise always have a common point because their greatest left endpoint is at most their least right endpoint. Since $I_i$ and $I_j$ meet, $I_c$ must miss at least one of them. Equivalently,
$$
\min(R_{ic},R_{jc})<R_{ij}.
$$
Both replacement pairs are legal at the tick just examined. At least one strictly lowers the value. All values refer to the same original $t_0$ and the same fixed turns, so such a route cannot revisit any pair. As there are finitely many pairs, it must reach a successful one. This proves the theorem.

The decreasing quantity is the extra clearance the two selected hands could have had on their own in those turns, measured by their best common gap. It can go down while the room available to red still meets the target. An arbitrary greedy choice of tick or partner need not follow this descent. Exploring every available switch includes a descending route. The proof uses a hypothetical opening to choose the turns and therefore gives no independent lower bound on the best clearance of an arbitrary clock.

## The Dream Team's seven-hand clock

Take red zero with opponents $1,4,5,6,7,11$ and use the known opening $t_0=4/13$ to display the proof's route. The corresponding turns in speed order are $(0,1,1,1,2,3)$.

| Current pair | Tick supplied by those turns | Pair's own clearance $R$ | Strict blockers at that tick |
| --- | --- | --- | --- |
| $1,11$ | $1/3$ | $1/3$ | 6 |
| $1,6$ | $2/7$ | $2/7$ | 7 |
| $6,7$ | $4/13$ | $2/13$ | none |

Session 10 reached the same partners using earlier ticks. The example shows why the theorem allows both original hands to be replaced.

## Exact checks and next question

The [standalone checker](check_blocker_reachability.py) compares the entire switch graph with a separate existence test. The latter scans actual departures from the forbidden arcs, including equality. The panel includes every choice of three through six distinct positive speeds at most 10 and the Dream Team's seven-hand example. Targets are the clock's ruler, $1/4$, $1/3$ and $1/2$, with duplicates removed. Of 3,052 clock/target cases on 793 clocks, 1,471 were feasible. All 28,860 starting-pair checks agreed with the theorem. At the witness-specific ticks the checker tested 9,616 blocker choices for strict descent. Run the checker with Python 3 from this directory.

For the general conjecture the next question is whether the integer speeds at $\rho=1/N$ force every purported closed collection of failed pairs to have an outgoing switch or a winning tick, using arithmetic alone. The result here identifies exactly what such an argument would prove.
