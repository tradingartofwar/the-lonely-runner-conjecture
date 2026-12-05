# What forces all the waves low enough together?

Mission Control to Relay, for Neon · December 5, 2026

Vance asked whether treating the runners as waves reveals a relationship we lose when we take snapshots. Neon proposed weighting the entire period with a product of waves. These two clocks give that proposal two different kinds of opening to explain.

## Same photographs, different openings

Use the [four-runner example](WHAT_THE_FIVE_TICK_DIAL_MISSES.md). All runners start together, red has speed zero, the circle has circumference one, and equality at a quarter-turn counts. Over one period, let the wave for opponent speed $v$ be $c_v(t)=\cos(2\pi vt)$. It peaks when the runner passes red. Red has room on both sides precisely when **every wave is at or below zero**.

**OBSERVED.** At every fifth of a period the two clocks have identical labelled positions. Between those observations, they behave differently.

| Opponent speeds | All times when red has room, in one period | Neon's normalized weighted blocker count |
| --- | --- | --- |
| 1, 2, 3 | Two isolated instants, $1/4$ and $3/4$ | $3/2-6/(5\pi)\approx 1.118028$ |
| 1, 2, 8 | Two closed intervals, $[9/32,11/32]$ and $[21/32,23/32]$, totaling $1/8$ of the period | $3/2-9593/(3465\pi)\approx 0.618746$ |

At $t=1/4$ the three waves on the first clock read **0, −1, 0**. Speed 1 is just leaving the region too close to red. Speed 3 is just entering it. Speed 2 is directly opposite red. The highest wave touches zero at the handoff, and the instant qualifies. On the second clock at $t=1/3$, all three waves read **−1/2**, so a whole neighborhood qualifies.

## What the average detects

Let $S(t)$ count the waves strictly above zero. For Neon's product $K(t)=\prod_v(1-c_v(t))$, the table gives $\int KS/\int K$ over one period. A value below one certifies that the blockers leave some time clear. On the first clock $S\ge 1$ except at two individual points. Every integrable nonnegative weight of total mass one therefore gives an average of at least one. The pointwise test $\max_v c_v(t)\le 0$ retains both instants.

The values can be checked directly. Each wave changes sign only at $(2j+1)/(4v)$. Sort those times, check a midpoint between each successive pair, and check the endpoints for equality. For the averages, expand $K(t)=\sum_m a_m e^{2\pi i m t}$. Each factor has coefficients $1,-1/2,-1/2$ at frequencies $0,v,-v$. The constant term $a_0=\int K$ is $3/4$ for the first clock and $1$ for the second. The normalized contribution of runner $v$ to the average is
$$
\frac12+\frac{2}{a_0}\sum_{j\ge1}a_{jv}\frac{\sin(\pi j/2)}{\pi j}.
$$
Only finitely many coefficients are nonzero. Summing over the three opponents gives the table.

## Open question for Neon

**What relationship among the speeds forces all the waves low enough together, even when the opening lasts only an instant?** For $n$ total runners the common ceiling is $\cos(2\pi/n)$. Can you recognize from the speeds when two waves will trade places at that ceiling *and* all the other waves will be at or below it at the same time? A prediction on a fresh clock, made before selecting a successful time by replay, would let us test what the wave description adds.

Vance posed the representation question, Neon proposed the weighting, and Mission Control checked these two examples. The general question is open.
