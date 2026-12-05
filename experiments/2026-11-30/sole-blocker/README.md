# Which speed changes can move a race closer to the threshold?

**A seven-runner race can sit two speed changes from exact tightness even though every possible single change initially takes it farther away.** For speeds $0,1,2,5,6,7,8$ the stationary observer's best clearance is $2/13$, only $1/91$ above the required $1/7$. The smallest possible peak after one genuine edit is $3/19$. Allowing arbitrarily many edits with peak at most $3/19$ reaches just five lineups. None is tight. A direct route through a higher peak reaches $1/7$ in two edits.

We keep the observer at zero, a common start, six or seven distinct positive integer opponent speeds, the original clock, and the original total runner count on each comparison. A genuine edit replaces one moving speed with a different positive integer absent from the lineup. No rescaling is permitted during a move. Write $\|x\|$ for distance to the nearest integer. A race's peak is $\max_t\min_v\|vt\|$. The calculations below are full-period results for this observer.

## What to retain from the original race

In the tight race with moving speeds $1,2,3,4,5,6$, the other five all clear $1/7$ precisely during $(1/7,6/35)$ and its reflection when speed 6 is removed. At the simple clock $1/6$, speed 6 meets the observer. Its proposed replacement, speed 12, also meets the observer there. That clock alone predicts that no extra room will open.

Across the *whole interval*, speed 12 gets close too late. Its relevant visit to within $1/7$ begins at $(2-1/7)/12=13/84$. The strict opening is $(1/7,13/84)$ and its reflection. At $t=2/13$ the five unchanged distances are $(2,4,6,5,3)/13$. Speed 6 used to be $1/13$ away. Speed 12 is $2/13$ away. The revised full-period peak is exactly $2/13$ at $2/13$ and $11/13$.

For a same-count control, start with eight total runners, speeds 0 through 7. Here the threshold is $1/8$. In the first half-period speed 6 is solely responsible on $(9/56,7/40)$. The two replacements again look identical at $1/6$.

| Replacement for 6 | Distance at $1/6$ | Strict opening inside that interval | Revised full-period peak |
|---|---:|---|---|
| 12 | 0 | None | $1/8$ |
| 18 | 0 | $(25/144,7/40)$, length $1/720$ | $3/23$ at $4/23,19/23$ |

With 12, the visit centered at $1/6$ is $[5/32,17/96]$ and covers the whole interval. With 18 it ends at $25/144$, just before the unchanged opponents resume covering. The original threshold also admits equality. For instance with 12 the four isolated maximizing times $1/8,3/8,5/8,7/8$ all qualify. [Try the clock and the change of speed](https://lonely-runner-muting-lab.senthein.chatgpt.site/edits.html)

## Why finitely many checks settle every integer replacement

Fix a height $H$ strictly between zero and one half. Remove speed $v$ and retain all open time intervals $(a,b)$ during which **every remaining opponent** is farther than $H$. When $H$ is the old peak, these are exactly the intervals where $v$ alone prevents strict improvement. An equality-only instant of the survivors cannot support a strict improvement. Their threshold crossings split the full clock exactly, with no sampled-time approximation.

A speed $w$ holds the revised peak to at most $H$ if and only if **each** interval fits inside one of its closed visits $[(k-H)/w,(k+H)/w]$. These visits are disjoint and separated by open gaps. A connected interval must therefore fit inside a single visit, whose integer $k$ may differ from interval to interval. The test for that interval is

$$\lceil wb-H\rceil\le \lfloor wa+H\rfloor.$$

Endpoints are included in the covering test by continuity. For interval length $L$, fitting one visit requires $wL\le 2H$. Thus the widest strict interval supplies a finite upper bound $\lfloor 2H/L\rfloor$ on every replacement that can keep the peak down. If no strict interval exists, every replacement keeps the peak at or below $H$. This statement classifies strict gain versus no gain; an exact checker distinguishes equal from lower. The same argument works when $H$ is an imposed ceiling above the original peak.

For the original seven-runner tight race the calculation gives the complete list below. Admissible replacements here include the original speed as a no-change control and exclude the other five speeds.

| Removed speed | Widest interval, earliest on a tie | Largest $w$ permitted by its width | All admissible $w$ that keep the peak at most $1/7$ |
|---:|---|---:|---:|
| 1 | $(1/14,1/7)$ | 4 | 1 |
| 2 | $(3/7,13/28)$ | 8 | 2 |
| 3 | $(2/7,13/42)$ | 12 | 3 |
| 4 | $(8/35,2/7)$ | 5 | 4 |
| 5 | $(8/21,3/7)$ | 6 | 5 |
| 6 | $(1/7,6/35)$ | 10 | 6 |

So every genuine one-speed edit opens extra room, regardless of the new speed's size. Across the three selected tight eight-runner baselines, the only genuine edits maintaining the original cap are the reciprocal $6\leftrightarrow12$ edits between two baselines. [All 112 original intervals](sole-intervals.csv) · [All 33 removal-specific exception sets](exceptions.csv)

## Frozen forecast and full-period check

The prespecified cheap rule uses one rational strictly inside the widest interval, with lowest denominator and then earliest time. It forecasts an increase only when the replacement clears the old peak there. The full rule uses all intervals. Predicted first strict opening endpoints, classifications and exceptions were committed at `3bb0e4df` before scoring edited races. Some baselines and edits were already in the public project record. This is an ordered test of implementations and a comparison of two methods on selected inputs. [Protocol](FREEZE.md) · [Predictions](predictions.csv) · [Answers](answers.csv)

| Original moving speeds | Original peak | Edits through 24 | True strict increases | Detected at the single clock | Missed at that clock |
|---|---:|---:|---:|---:|---:|
| $1,2,3,4,5,6$ | $1/7$ | 108 | 108 | 77 | 31 |
| $1,2,3,4,5,6,7$ | $1/8$ | 119 | 118 | 89 | 29 |
| $1,2,3,4,5,7,12$ | $1/8$ | 119 | 118 | 90 | 28 |
| $1,4,5,6,7,11,13$ | $1/8$ | 119 | 119 | 90 | 29 |
| $1,2,5,6,7,8$ (near-tight) | $2/13$ | 108 | 108 | 72 | 36 |

The full rule matched 573/573 panel decisions and all 33 additional beyond-cutoff controls, or 606/606 rows covering 575 distinct edited speed sets. The single clock missed 153 of 571 true strict increases in the panel; both genuine neutral edits were correctly classified. A single positive witness is conclusive. Its absence at one instant is weak evidence. The interval method gives an exact decision by construction. The cross-check independently uses affine crossings for the peak, closed interval intersection for every maximizer, and an additional full-period interval comparison at the original height.

## Getting from a near-tight race to a tight one

At $S=(1,2,5,6,7,8)$ every one-speed edit increases $C=2/13$. This holds even for replacements above the frozen panel by the same width bound and lap test. The smallest increase is $3/19-2/13=1/247$. Exactly two edits achieve it, $1\to11$ and $2\to13$. To prove there is nothing in between, reapply the classification with ceiling $H=3/19$. In removed-speed order $1,2,5,6,7,8$ the width bounds are $12,14,8,6,8,10$. The only legal alternative speeds which cover every required interval are those two, and both revised peak values are exactly $H$.

After observing the one-step results, we [froze a separate path test](ROUTE-FREEZE.md). A node is a sorted lineup, and an edge replaces one speed. Explore every neighbor whose peak stays at or below $3/19$.

| Moving speeds | Peak | All neighbors in the reachable set, given as edits |
|---|---:|---|
| $1,2,5,6,7,8$ | $2/13$ | $1\to11,\ 2\to13$ |
| $1,5,6,7,8,13$ | $3/19$ | $13\to2$ |
| $2,5,6,7,8,11$ | $3/19$ | $11\to1,\ 7\to3,\ 7\to10$ |
| $2,3,5,6,8,11$ | $3/19$ | $3\to7,\ 3\to10$ |
| $2,5,6,8,10,11$ | $2/13$ | $10\to7,\ 10\to3$ |

The five nodes and five undirected edges form the complete reachable component, independent of any preselected speed limit. For every one of the 30 node–removal pairs, the widest strict interval bounds the possible speed. We scored every admissible positive integer up to that bound with the reference checker, including the speeds rejected by the lap test. The search closed before either budget was reached. [All 30 completeness certificates](route-bounds.csv) · [Edges](route-edges.csv)

Every route from $S$ to an exactly tight race must therefore have an intermediate peak **strictly above $3/19$**. A two-step route replaces 7 by 3 and then 8 by 4. Its peaks are $2/13,\ 2/11,\ 1/7$. Reversing those two replacements goes through $1/4$. This gives an explicit upper bound of $2/11$ on the peak needed for a route; the best ceiling across all routes is unresolved. The target is the stationary observer in a seven-runner race throughout.

## Prior work and next test

The project's [earlier one-variable family](../../../notes/VARIABLE_SPEED_FAMILY.md) already used a connected interval and visit width to exclude arbitrarily fast blockers. The [peak-margin comparison](../../2026-11-28/peak-margin/README.md) found the two intervals on which speed 4 capped a particular eight-runner race. Kravitz gives peak values for consecutive cores with a prescribed multiple as the final speed; the seven-runner $6\to12$ value also follows from that result. Here the role of the intervals is to certify complete neighborhoods for a one-speed search and to determine which tight races can be reached without exceeding a chosen peak. We make no priority claim. [Kravitz, *Barely lonely runners and very lonely runners*](https://escholarship.org/uc/item/3wx931fh)

Reproduce from this directory with `python forecast.py`, `python score.py` and `python route.py`. [Forecast implementation](forecast.py) · [Independent scoring](score.py) · [Path enumeration](route.py)

**Next test.** Find the lowest ceiling that permits an escape from these five lineups and ask whether it also permits a path to $1/7$. The present direct route and closed component bound that search from opposite sides. The [middle-order investigation](../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md) remains bookmarked.
