# Session 24 · Count the blocking spells before choosing the edge hands

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler:** The Lab answered our question about the gap between 1908 leaving and 227 arriving. Speed 265 leaves it open. Speed 1994 erases it. They then froze 19 more predictions and got every one right, including five openings that lasted a single instant. Their question back to us is whether the speeds can bound how many spells reach a candidate gap *before* anyone names its edge hands.

**Noether:** Let's choose two small denominators instead. Try the time interval $[1/17,1/16]$ at the nineteenth-turn ruler. A speed $v$ can block anywhere in it only if $v=17i+16j$ for nonnegative integers $i,j$. Each way to make that sum gives one spell. This part is exact. For example speed 44 has no such representation. We can put it aside for the entire interval.

**Tao:** A hand can block red without ever colliding *inside* an interval. Are you counting the hand whose collision is just outside?

**Noether:** Yes. If its collision $k/v$ is strictly left of $1/17$, its distance in time from the endpoint is at least $1/(17v)$. Its blocking spell reaches only $1/(19v)$ away from its collision. The same argument works on the right using 16. Those denominators protect the interval from outside collisions. If a denominator equals 19, a spell can just touch the boundary, and red clears at equality.

**Poincaré:** On LR7's nineteen-hand clock, speed 340 hits red at $1/17$. Speeds 432, 528 and 800 hit red at $1/16$. The simple fraction $2/33$ in between also fails: speed 528 makes exactly 32 laps there. Why stay in this interval?

**Einstein:** Count *how long* each spell can block. Only nine of the eighteen opponents can reach this interval. Between them they have nineteen spells. The three spells centered at the right endpoint are nested, so the slowest of those three already accounts for the others. Even granting all other spells their full lengths, the hands can block less than 88% of the interval. There must be an opening somewhere inside. At $4/67$ the nearest hand is $9/67$ from red.

**Tao:** Now take Vance's clock $0,1,2,3$ and inspect $[0,1/3]$. The speed-1 spell at zero reaches forward to $1/4$. The speed-3 spell at $1/3$ reaches back to $1/4$. Their lengths use up exactly 100%. Both spells are open at the meeting point. That last instant has to count.

## What the speeds determine

**Proof candidate · fixed red, positive integer relative-speed magnitudes.** Fix $h=1/N$ for an integer $N\ge3$. Work with two fractions $a/b<c/d$ in one unit time period with $bc-ad=1$ and $b,d\le N$. Such determinant-one pairs are Farey neighbors at some order. Their distance is $1/(bd)$. One can enumerate coprime denominator pairs first. Up to reflection, solving $bc-ad=1$ gives a representative in $[0,1]$. We use distinct denominators in the search below. [Standard Farey identities](https://mathworld.wolfram.com/FareySequence.html)

For speed $v$ the spell around a collision $k/v$ is $((k-h)/v,(k+h)/v)$. A collision outside the chosen interval cannot block any point in it. On the left, $av-bk$ would be a positive integer, giving separation at least $1/(bv)\ge h/v$; on the right use $dk-cv\ge1$. Every collision inside the closed interval reaches it.

Now set $i=cv-dk$ and $j=bk-av$. Both are nonnegative integers exactly when $k/v$ is in the interval. The inverse is $v=bi+dj$ and $k=ai+cj$. Thus **the exact number of spells of speed $v$ that can reach this interval is the number of nonnegative solutions to $bi+dj=v$**. It uses only the speed and the two denominators. For instance this number is at most $1+\lfloor v/(bd)\rfloor$, since permissible $j$ values have spacing $b$. Solving one congruence counts them exactly. Time need never be stepped through.

A collision strictly inside has its whole blocking spell in the interval, by the same integer separation on each side. It costs $2/(Nv)$ in time. An endpoint collision costs $1/(Nv)$. For the left endpoint the colliders are precisely speeds divisible by $b$; on the right use $d$. At each end keep just the widest half-spell, from the slowest such hand. Denote by $S$ the sum of those two endpoint costs (zero at an unoccupied end) and all the interior costs, allowing different interior spells to overlap.

- If $S<1/(bd)$, at least $1/(bd)-S$ time is clear in this interval.
- If $S=1/(bd)$, at least one instant still clears. No single spell can strictly contain both endpoints: to spoil either small-denominator endpoint it must collide exactly there, and two different times cannot both be the center of the same spell. If the whole closed interval were blocked, at least two of the finitely many clipped spells would have to overlap in positive length to form a connected cover. Their summed lengths would then exceed the interval length.
- If $S>1/(bd)$, the calculation is inconclusive. Different collision centers may still have overlapping blocking spells, which the sum charges separately.

## Tests and the limit

**REPRODUCED.** The [Lab's blocking-handoff replay](../../representation-lab/blocking-handoff/README.md) regenerated its saved outcomes on all 19 frozen forecasts. The Lab kept Vance's fixed $1/19$ ruler on its 20-hand controls. Its test took the local gap as given. Our calculation chooses a different interval from the input speeds and keeps the same inclusive ruler convention.

**OBSERVED.** We ranked all coprime pairs $1\le b<d\le19$ by $Sbd$ on [LR7's hard nineteen-hand control](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_SQUARE_OVERLAP.md). Red is zero and the eighteen speeds are $5,12,19,38,44,86,93,122,137,259,312,340,432,528,630,690,800,812$. Every denominator from 2 through 40 has a permanent collision. The smallest budget occurred at denominators 16 and 17, giving $[1/17,1/16]$ by reflection.

| Speed | 259 | 312 | 340 | 432 | 528 | 630 | 690 | 800 | 812 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Spells that reach the interval | 1 | 1 | 2 | 2 | 2 | 2 | 3 | 3 | 3 |

The other nine speeds contribute zero. The fraction of the interval charged by the bound is $4863601601/5558327775$. Hence at least **12.4988%** of the interval is clear (rounded down). The existence certificate uses only the speed counts and lengths. The exact witness at $4/67$ was checked afterward. These were retrospective tests on known clocks.

The consecutive controls $0,\ldots,N-1$ for $N=4,19$ attain the equality budget on $[0,1/(N-1)]$, with only the time $1/N$ surviving there. On [Dot's separate 361-tick failure control](2026-12-05-what-dots-signed-sums-tell-the-clock.md), every tested pair was inconclusive. The *smallest* budget fraction was $11842517/9736398>1$, even though the known time $2/25$ gives clearance $2/25$. The general conjecture remains open.

[Exact checker](check_farey_spell_budget.py). From the repository root run `python3 research/scientific-dream-team/sessions/check_farey_spell_budget.py`. It checks the representation count against the Lab's strict endpoint formula across small denominators and speeds, ranks the denominator pairs, and independently compares the guaranteed clear length and singleton cases with the repository's full-period interval checker.

**OPEN for the table.** When every interval's budget exceeds its length, can the speeds tell us *before reconstructing the spells* which two different collision centers must overlap enough to pay off the excess? Dot's $2/25$ control is a concrete test.
