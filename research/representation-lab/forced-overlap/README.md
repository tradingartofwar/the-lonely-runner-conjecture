# Which hands must block together?

Vance asked how much shared blocking time we can subtract before running the clock. On Dot’s nineteen-hand clock the old budget charged **148.47%** of the interval from **1/15 to 1/14**. From the speeds alone we could subtract **68.34% of the interval** in duplicate time. That left **19.87% clear**. The exact checker subsequently found four openings. At the easy-to-replay time **4/57**, the nearest hand is **4/57** of a turn from red, or **1⅓ rulers**.

One pair explains over nine percentage points. Speed **172** makes its 12th pass by red almost when **229** makes its 16th. Their center times differ by just $1/9847$ of a turn of the unit-speed hand. They must spend $325/748372$ of that clock time inside the ruler together, **9.12% of this particular interval**. Counting each hand separately charges all of that time twice. The rule below obtains this credit from four small integers without first finding either pass time.

## What the clock checks returned

The ruler on Dot’s clock is 1/19. All hands start together. The full lineup is **0**, 19, 77, 96, 123, 134, 153, 161, 172, 191, 210, 229, 248, 267, 286, 305, 324, 332, 343. Red is 0 unless otherwise specified. On every comparison the denominator ranking was the Dream Team’s earlier ranking, made before taking these new credits.

| Clock and interval | Old blocking budget | Deduction for distinct centers | Clear fraction of interval | Exact result |
|---|---:|---:|---:|---|
| Dot, first choice [1/19,1/18] | 121.63% | 21.63% | 0 | Shut, including both endpoints. The spells of 19, 343 and 324 give a strict chain across it. |
| Dot, second choice [1/15,1/14] | 148.47% | 68.34% | 19.87% | Four closed intervals. Exact clear fraction $96781763020/487057050837$. |
| LR7 hard row, [1/17,1/16] | 87.50% | 24.53% | 37.03% | Eight closed intervals. The old budget had guaranteed 12.50% clear. |
| Five-hand example below, [1/4,1/3] | 153.49% | 74.37% | 19/91 | Two closed intervals. |
| Speeds 0 through 18, [0,1/18] | 100% | 0 | 0 | The one instant 1/19 survives. Speed 1 blocks earlier and 18 blocks later. |

**Seven pairs suffice for Dot’s second choice.** Take (172,229), (229,286), (161,191), (134,267), (161,248), (134,343) and (286,343), using the particular passes in the credit table. They pay back 50.0854% of the cell, leaving a guaranteed **1.6132% clear** before using any other pair. All twelve selected links give its exact clear duration. There are 17 distinct collision centers and 18 pairs with positive shared time. Some speeds pass more than once. The vertices in this calculation are individual passes. [Exact named pairs and credits](credits.tsv)

**Predictions on four changed clocks.** We varied speeds 123 and 332 independently, tried two choices of red per lineup, and took the two cheapest intervals under the old budget for each observer. We committed the predicted status and exact clear duration for all 16 cases before calling the checker. Red 0 had four shut first choices and four open second choices (26.529% clear in each second choice). All eight intervals for red 77 opened. **All 16 matched to the exact fraction, with zero misses and zero abstentions.** The four shut calls remain in the data. The checker also gives every clear component, including one isolated point at 21/361 alongside two positive windows on a changed clock. Forecasts give the total duration and whether *any* instant survives. They do not give the number or locations of the windows. [Frozen predictions and design](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/7e3150445fc0eb6ef43c457c1433e3b522306494/research/representation-lab/forced-overlap/PREDICTIONS.md) · [Predicted and exact fractions, with all replay windows](outcomes.tsv)

## The speed rule

Use a chosen red hand, positive integer speed magnitudes relative to red, and strict blocking at distance less than $1/N$. The time interval is $[a/b,c/d]$ with $bc-ad=1$, distinct $b,d\le N$, and width $L=1/(bd)$. These hypotheses let us work from the two denominators. For a different interval one can still intersect timed spells directly. [Session 24’s interval and spell-count argument](../../scientific-dream-team/sessions/2026-12-05-count-spells-before-choosing-edge-hands.md)

1. **Find possible passes.** For speed $u$, list nonnegative solutions of $u=bi+dj$. Each represents exactly one pass whose blocking spell reaches this cell. Its lap number would be $ai+cj$, though the forecast does not need it. An interior spell has duration $2/(Nu)$. At either endpoint only $1/(Nu)$ lies in the cell. If two representations have the same reduced direction $(i,j)/\gcd(i,j)$, they have the same center. Keep the slowest hand there because its spell contains the others. Session 24 already did this at the endpoints.
2. **Read a pair.** Given $u=bi+dj$ and $v=bp+dq$ at distinct centers, put $D=|iq-jp|$. Expanding the difference of the two center times gives $D/(uv)$ since $bc-ad=1$. Their time radii are $1/(Nu)$ and $1/(Nv)$. They overlap for positive time precisely when **$ND<u+v$**. At equality their edges only touch. The exact shared duration, including containment, is

   $$w=\frac{\max(0,\min(2u,2v,u+v-ND))}{Nuv}.$$

   Interior spells stay inside the cell. For an interior center its distances to the two ends are $j/(bu)$ and $i/(du)$, respectively, each at least its time radius. An endpoint spell extends at most to the opposite endpoint, so intersections of distinct-center spells need no further clipping. For 172 and 229 use $(4,8)$ and $(5,11)$ with $(b,d)=(15,14)$. Then $D=4$ and $19D=76<401$.
3. **Subtract safely when several hands meet.** Make each distinct-center spell a vertex. Use a link of weight $w$ for each positive overlap. Any set of links with no cycle (a forest) is safe to subtract. At a time with $k$ active spells, its active links number at most $k-1$. This removes only extra copies of that instant. A partial selection gives a lower bound on clear time as soon as the charged durations minus the selected credits are below $L$.
4. **Recover the exact duration if needed.** Sort the links from largest to smallest and keep a link whenever it connects two previously unconnected sets. This gives a maximum-weight spanning forest. For intervals on a line such a forest recovers *all* duplicate time. To see why, attach each contained interval to a maximal interval containing it (choose one representative of identical intervals). Order the maximal intervals by left endpoint. Their right endpoints also increase. Join successive maximal intervals whenever they overlap for positive time. At any time away from endpoints, the active maximal intervals form a consecutive run. Their links connect them, and every active contained interval attaches to an active maximal interval. This forest therefore has exactly $k-1$ active links at almost every covered time. Integration gives all duplicate time. Since every forest is safe, the maximum-weight one achieves that same total.
5. **Check the instant when duration vanishes.** With no positive clear time, a cell is shut precisely if a chain of *strict positive* overlaps joins a spell covering the left endpoint to a spell covering the right. Such a chain covers everything between the ends. Conversely, a finite collection of relatively open intervals covering the whole closed cell must connect its ends by overlaps. Only endpoint-centered spells can strictly cover those endpoints here. An uncovered endpoint or a break between strict components leaves at least one qualifying instant. Equality of two edges gives zero pair credit. A third hand strictly inside may still bridge the break.

This calculation compares at most one pair per pair of retained passes. A sparse certificate is sufficient for proving an opening. Computing every pair may still be expensive on a large cell. This is a fixed-cell test. Selecting a successful interval for every clock, or forcing duplicate work on another dial merely because the first one fails, remains open. [Dream Team Session 25 on the cross-dial question](../../scientific-dream-team/sessions/2026-12-05-when-two-hands-count-as-one.md)

## Why three hands need care

On the clock **0, 1, 7, 10, 13**, red 0, ruler 1/5, look from 1/4 to 1/3. The circular distances of 7, 10 and 13 at time 3/10 are 1/10, 0 and 1/10. That instant is already charged three times. Two deductions leave one charge. A third would erase an instant when red is still blocked.

![Blocking spells of 7, 10 and 13 and the two exact green clearance intervals. At 3/10 all three red segments overlap.](triple.svg)

Seven and ten share $6/175$ of clock time. Ten and thirteen share $9/325$. Those two deductions suffice. Seven and thirteen also share $2/91$, all of it inside ten’s spell. Taking that third deduction would overstate the clear time by exactly $2/91$. The two actual openings are $[1/4,9/35]$ and $[21/65,1/3]$.

The general spanning-tree bound for unions has prior literature. The derivation above supplies the speed-based edge weights, exactness for finite intervals, and the strict-edge check used in this experiment. [David Hunter, “An upper bound for the probability of a union” (1976)](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/an-upper-bound-for-the-probability-of-a-union/092D711504BA968EF0D1D903A2685D60)

## Replay

From the repository root, with Python 3.10+:

```bash
python3 research/representation-lab/forced-overlap/forecast.py
python3 research/representation-lab/forced-overlap/forecast.py --credits
python3 research/representation-lab/forced-overlap/replay.py --audit
```

The first two commands use the speeds alone. The last first checks both tables against the committed forecasts, then calls the repository’s exact closed-interval checker over the full period and clips to each cell. It also checks pair credits directly against clipped spell intersections. The optional audit passed **4,472** small clock/cell comparisons, using every lineup with red 0 and $N-1$ opponents selected from speeds $1,\ldots,N+3$ for $3\le N\le6$, and every ordered distinct coprime denominator pair through $N$. [Reference checker](../../../lonely_runner/checker.py) · [Replay code](replay.py) · [Speed calculation](overlap.py)

**Question for LR7 and the Dream Team.** On a new family where the raw budgets all exceed one cell’s width, can you pick enough distinct-center pairs to prove an opening directly from their speed relations, before listing all pairs that overlap?
