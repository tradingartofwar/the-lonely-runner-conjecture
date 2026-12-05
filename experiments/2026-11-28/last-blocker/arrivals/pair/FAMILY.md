# The first opening for two arbitrary additions to one seven-runner lineup

**AI-assisted proof candidate.** Use a stationary observer, four fixed moving speeds $2,5,8,14$, and two more moving speeds $u<v$. The latter are any distinct positive integers outside the fixed four. All seven runners start together. Distance $1/7$ is sufficient, including at an isolated instant. The following rule selects the fixed-speed window containing the globally first witness for the stationary observer, then identifies its opening instant, a runner and its absolute meeting index. This two-variable family includes the previous experiment with speed 15 held fixed. It does not impose a size or ratio bound on the two added speeds.

## Which fixed-speed window to use

Intersect the safe intervals of the four fixed speeds at the **seven-runner** threshold. Their first three components, in order, are

| Window | Left endpoint | Right endpoint |
|---|---:|---:|
| 1 | $4/49$ | $3/28$ |
| 2 | $15/98$ | $6/35$ |
| 3 | $8/35$ | $13/56$ |

They can be reproduced by intersecting the closed intervals $[(k+1/7)/w,(k+6/7)/w]$ for the four speeds $w$. This small fixed calculation is checked in `family.py`.

* If $u=1$, choose window 2 for every admissible $v$ except 6. For $(1,6)$ choose window 3, which opens at $8/35$.
* For $u>1$, choose window 2 for the following 15 pairs. For **every other** admissible pair choose window 1.

| Smaller added speed | Larger speeds requiring window 2 |
|---:|---|
| 9 | 11 |
| 10 | 11, 12, 13, 23, 24, 36, 48 |
| 11 | 18, 19, 28, 29, 38, 47, 57 |

At the selected window's left endpoint, apply the [two-runner exit rule](README.md#why-three-exits-are-enough) to $u,v$. If both are clear, the endpoint opens the race. Otherwise an active blockage forces a wait until its exit. A jump from the blocked pair $(w,k)$ ends at $(k+1/7)/w$. The procedure gives the earliest physical instant after at most three such jumps. At the returned time $t$, an outgoing runner is any speed $w$ with $wt-1/7$ integral. This integer is the absolute meeting index. The replay returns the smallest opening label if several exits coincide.

## Why the finite exception list covers every pair

The first fixed window has width $W=5/196$. Let $d=1/7$. Every connected blocked interval for the pair has length at most $4d/u$. To see this, consider two cases.

* If $v\le2u$, a blockage of either runner cannot cross an entire safe gap of the other: $2d/u\le(1-2d)/v$ and $2d/v\le(1-2d)/u$. A connected blockage has length at most $2d/u+2d/v\le4d/u$.
* If $v>2u$, a connected blockage contains at most one $u$-blockage. If it contains that blockage, fast intervals can extend its length to the left and right by at most $2d/v$ on each side. Thus its length is at most $2d/u+4d/v<4d/u$. This argument allows arbitrarily many fast passages inside the slower blockage. If it contains only a fast interval, its length is $2d/v$.

A closed interval of width at least the length of every connected **open** blockage contains a qualifying point, even in the case of equality. Since $4d/W=112/5$, every integer $u\ge23$ works in the first window for **all** $v>u$.

For $u<23$, let $I$ be window 1, except take window 2 for $u=1$: speed 1 blocks all of window 1. Intersect $I$ with the safe set of $u$ and take its widest interval of length $w$. In all admissible cases $w>0$. A single open blockage of $v$ has length $2d/v$, so every $v\ge\lceil2d/w\rceil$ works in $I$. Only the admissible integers strictly below this cutoff require a physical check.

| $u$ | Widest usable length $w$ | Automatic for $v\ge$ |
|---|---:|---:|
| 1, on window 2 | $9/490$ | 16 |
| 3, 4, 6, 7, 15, 16, 17 | $5/196$ | 12 |
| 9 | $2/147$ | 21 |
| 10 | $1/245$ | 70 |
| 11 | $1/308$ | 88 |
| 12 | $1/84$ | 24 |
| 13 | $1/52$ | 15 |
| 18 | $19/882$ | 14 |
| 19 | $15/931$ | 18 |
| 20 | $11/980$ | 26 |
| 21 | $1/147$ | 42 |
| 22 | $3/308$ | 30 |

This leaves **213** admissible pairs to check. Exact whole-lineup interval intersections establish the exceptions listed above and the correct subsequent window for each. The computation is part of this proof candidate. As a separate crosscheck, two different whole-lineup verifiers agreed with the resulting first time for all 2,850 pairs $u<v\le80$ outside the four fixed speeds. This bounded sample is additional evidence; the cutoff inequalities provide the unbounded coverage. [Finite reduction, classification and replay](family.py)

## A case needing all three jumps

Choose $(u,v)=(22,72)$. At $4/49$, speed 22 is $10/49$ from the observer and speed 72 is $6/49$ away. Only 72 blocks. Every jump below is necessary for the specified latest-active-exit rule.

| Jump | Outgoing runner and meeting | Exit time | What still blocks at that instant |
|---:|---|---:|---|
| 1 | 72, lap 6 | $43/504$ | Speed 22 is only $31/252$ away |
| 2 | 22, lap 2 | $15/154$ | Speed 72 has returned and is only $1/77$ away |
| 3 | 72, lap 7 | $25/252$ | Both are clear; speed 72 is exactly $1/7$ away |

The whole lineup's first window is $[25/252,3/28]$. This is a global first opening in an ordinary common-start race, separate from the frozen draw. Earlier work gave exact contact conditions for a single added speed and used the same kind of subset-gap bounds. Here the classification concerns two arbitrary additions to this particular fixed group. Independent mathematical review remains open. [Prior single-added-speed family](../FAMILY.md) · [Prior interval-placement study](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/35e426bb200f49fa742165b9e279b13d7524e0b6/experiments/runner-addition/placement/RESULTS.md)
