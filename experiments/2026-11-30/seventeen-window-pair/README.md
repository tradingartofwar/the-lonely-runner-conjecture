# Two safe times for a 17-runner race

**A runner can be capable of spoiling any one safe window we choose, yet incapable of spoiling two particular times.** In the example below, the two instants require no knowledge of where the added runner started. Its speed and the elapsed time determine the relationship that matters.

A separate common-start result used two windows per observer to certify **each of 32 preselected new 16-runner cores with every distinct integer seventeenth speed, for all 17 choices of observer**. These are computer-assisted family proofs for review. The example with an arbitrary initial phase concerns observer zero. The all-observer family result assumes a common start.

## The decisive example

Start with all integer speeds from 0 through 18 except 7, 8 and 14. There are 16 runners. Watch zero. The core alone has 20 separate closed safe intervals at the target $d=1/17$, using the full unit period. Two core-safe clocks are $c_1=1/7$ and $c_2=3/14$. Distances to the nearest core opponent at these centers are $1/7$ and $1/14$, respectively.

| What we look at | What it tells us about adding speed 7 |
|---|---|
| A snapshot at either clock | By choosing its starting phase, the newcomer can be on top of zero in that snapshot. |
| Any single connected core-safe window | The longest has length $5/408$. A blocking visit by speed 7 lasts $2/119$, which is strictly longer. Every individual window could therefore be blocked throughout by a suitable starting phase. |
| Both clocks on one timeline | Their separation is $1/14$ of a period. Speed 7 moves exactly half a lap between them. For every starting phase, at least one distance from zero is at least $1/4$. That clock qualifies. |

The order of choices matters. We pick a single window first, then ask whether it works for every starting phase. The defeating phase may differ between windows. The same phase has to govern both clocks when they are used together. For a concrete check of the maximum length, one longest component is $[43/102,59/136]$. Its reflection is another. The exact interval checker establishes the upper bound over all 20 components. [Try changing just the newcomer's starting position](two-clocks.html) · [Verifier](verify.py)

## A common-start rule fixed before checking answers

For an old observer $v$, subtract its speed from the other 15 core speeds and take the absolute values $s$. Repetitions represent identical distance curves. The newcomer has relative speed magnitude $w=|W-v|>0$. At a candidate clock $c$ the symmetric interval of radius

$$h(c)=\min_s\frac{\|sc\|-d}{s}$$

is core-safe when $h(c)\ge0$. This follows because the distance curve of speed $s$ changes by at most $s$ times the time displacement. It gives the actual distance to the nearer boundary of the core-safe component. Zero radius still permits equality at the center.

For reduced $c=a/q$, $q\le17$, the added runner can block the center only if $q$ divides $w$. For two such clocks of denominators $q,r$, simultaneous blockage therefore requires $\operatorname{lcm}(q,r)\mid w$. At the center with larger safe radius, the newcomer then sits at zero relative phase. Wait $1/(17w)$ and it reaches exactly $1/17$. If $\operatorname{lcm}(q,r)\max(h_1,h_2)\ge1/17$, that instant stays inside the core-safe interval. This proves a certificate for **every** integer addition. A single center also works if $qh\ge d$. The grid, ranking, ties and abstention rule were frozen before the witness ledger. [Freeze](FREEZE.md) · [First predictions at 548504a6](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/548504a69a3df1739b261e1a82418c220946e392) · [Rule](predict.py)

For the decisive core at zero, the two selected radii are $2/357$ at $1/7$ and $1/714$ at $3/14$. Common-start speed 7 can block the entire first window. Speed 14 can block the entire second. Those two particular windows genuinely need each other for the all-speed claim.

| Added speed magnitude | A time certified for observer zero |
|---|---|
| $7\nmid w$ | $1/7$ |
| $7\mid w$ and $14\nmid w$ | $3/14$, with the newcomer half a lap away |
| $14\mid w$ | $1/7+1/(17w)$, with the newcomer at exact equality |

With speed 14 added, the positive speeds are $1,\ldots,18$ except 7 and 8. Every denominator $2,\ldots,17$ divides a moving speed: 14 covers 7 and 16 covers 8. Every reduced clock on that entire grid has a collision. The last row nevertheless predicts $5/34$ from the speeds alone. The full-race checker measures exactly $1/17$ there. The full-period peak is $1/13$.

**How much starting-position information can be removed?** For this core and observer zero the two windows even handle every *positive* legal newcomer with an arbitrary initial phase. At magnitude $w\ge11$ the first window is at least as wide as a blocking visit. For $2\le w\le10$ the separation of the center phases is $\|w/14\|\ge1/7>2/17$. Two positions within the open forbidden arc cannot be that far apart. Positive speed 1 already belongs to the core. This is a post-prediction strengthening. For signed insertion $W=-1$ with phase $5/28$, both windows can be blocked. In contrast, the common-start proof covers negative additions by relative speed magnitude.

**A symbolic extension for observer zero.** Take any 15 distinct positive speeds satisfying $j=\min(s\bmod7,(-s)\bmod7)>0$ and $s\le34j-14$. There are 48 eligible speeds, up to 88. At $1/7$ each has distance $j/7$ with enough margin to stay safe out to radius $1/238$. At $3/14$ none collides and all are at least $1/14$ away. The same three-row rule applies to any such core and every legal common-start addition. This gives $\binom{48}{15}$ labeled-by-speed selections with one specified observer. The checker intersected the constraints for all 48 simultaneously. The 17-observer claims below use separate certificates for each role.

## What transferred, and where the first rule failed

Each reported all-observer result uses one or two fixed windows for **each** of the original observers. The newcomer needs its own argument. If the core spans $[0,M]$ and $W\ge16M/15$, take $t=1/(2W-M)$. Its distances to the ends of the core are symmetric about the antipode, and its closest distance is $(W-M)/(2W-M)\ge1/17$. Reflection gives the counterpart for $W\le-M/15$. The finitely many legal integer additions between those bounds are checked separately for the new observer. All clocks, including equality instants, use the original period.

| First test | Cores | Original roles certified by one window | Additional roles certified by a pair | Original roles unresolved | All additions, all 17 observers |
|---|---:|---:|---:|---:|---:|
| Consecutive calibration | 1 | 14 | 2 | 0 | 1 |
| Remaining dense cores, minimum 0 and maximum at most 18 | 815 | 8,562 | 2,844 | 1,634 | 10 |
| Separate wide draws, speeds through 64 | 64 | 123 | 789 | 112 | 16 |

The dense panel contains all 136 cores through maximum 17 from the previous November 24 panel including calibration. All ten dense all-role successes outside calibration have maximum 18. The earlier 17-runner study already used full intervals and short clocks. Its core P has no usable clock of denominator at most 17 for observer zero. Our first rule abstains there. The first dense abstention is also instructive: for core $(0,1,\ldots,14,16)$ and observer 16 the only usable denominator is 17, with zero radius. Adding speed 33 defeats that grid, but the exact first qualifying time is $1/34$. [Panel ledger](panels.csv) · [Predicted witnesses](witness-predictions.csv) · [Full-race checks](checked-witnesses.csv)

## A second frozen test on 32 new cores

We gave the rule a second window with a specific job. Search core-safe centers through denominator 34. Fix the widest symmetric window $[c-h,c+h]$, using the earliest center to break a tie. It handles every newcomer with $w\ge\lceil d/h\rceil$. Below that bound, the exact list of speeds capable of blocking the **whole** window is defined by $\|wc\|+wh<d$. This follows because an entire connected closed interval can be strictly blocked only by a single open near-zero visit. Seek one second window that lets every speed on that list escape. Return an abstention if no such window occurs. When an escape needs a displacement, move just far enough to reach equality in the direction away from the closest meeting. The centers depend only on the core and observer. [Second freeze](RESIDUAL-FREEZE.md) · [Predictions at 1ad800dc](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/1ad800dc552c0f5c12494fcc41a7922230fd38d2) · [Implementation](residual.py)

| Fixed core, observer zero | First window, center and radius | Only speeds that can block it throughout | A second time that works for all those speeds |
|---|---|---|---|
| Previous challenge P | $7/27\ \pm 4/3213$ | 4 and 27 | $3/22$ |
| First fresh core, $(0,2,3,17,22,25,30,31,34,39,40,53,56,63,68,83)$ | $4/19\ \pm 32/17119$ | 19 | $1/12$ |

On P, speeds 4 and 27 are $5/11$ and $7/22$ away at $3/22$. On the fresh core, speed 19 collides at $4/19$ but sits $5/12$ away at $1/12$. Speed 5 illustrates a different case: it blocks the *center* $4/19$ yet cannot cover the interval. Moving to $18/85$ gives exact equality $1/17$ for speed 5. These are predictions of a valid instant, not necessarily of the first or best one.

Across the 32 new cores the original rule certified all 17 roles for every addition in **2** families. The second rule did so in **32**. Of the 512 original-observer menus in the second run, 121 needed only the selected leader and 391 used two windows. For the previously known P the corresponding counts were 4 and 12. All 32 fresh cores have maxima from 76 to 96 and differ from the November 24 dense, sparse, and challenge palettes and its two explicit controls. Different observers can have different times. These are 32 fixed cores with an unbounded added speed each. The separate 64-core panel and the 32 fresh draws are selected tests, not claims about the frequency of success on integer cores generally. [Cores and outcomes](repair-cores.csv) · [All window menus and exception lists](repair-menus.csv) · [Added-observer witnesses](repair-added.csv)

**A counterexample to the wider search rule.** Use core $(0,11,19,23,25,29,31,32,34,48,52,54,60,63,66,84)$. Every denominator through 34 divides a core speed. The rule has no candidate center for zero, even before adding anyone. With speed 1 added, the checker finds the first qualifying time $103/1428$ at exact equality. Its denominator is $17\cdot84$ because speed 84 supplies that threshold exit. This control was constructed after specifying the rule. It identifies what the successful panel concealed: fixed-denominator clocks can omit every usable core window. The next test should generate candidate times from the speeds that bound those windows.

## Evidence and continuity

The verifier reconstructs core windows by closed interval intersection in the repository checker. It then reads the distance to the nearer endpoint to rederive symmetric radii, rebuilds both selection rules and checks integer containment in open blocking visits. Across P and the fresh transfer panel it verified 528 original-observer menus and 2,847 finite added-observer witnesses. The unbounded tails follow from the inequalities above. It separately checks signed physical distances at named predictions, the maximum and equality example, and the width of every component in the unknown-phase example. A separate agent rederived the decisive pair, the $W=-1$ limitation, the 20-component width bound, and P's two exceptional speeds independently. Formal or external mathematical review remains open. Reproduction, from this directory: run `python predict.py`, `python focus.py`, `python residual.py`, then `python verify.py`. [Verifier](verify.py) · [All roles of the displayed core](focus-core-roles.csv) · [Its finite added-observer cases](focus-added-role.csv)

The [October center-width result](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/research/runner-addition-2026-10-17/experiments/runner-addition/center-width/RESULTS.md) already treats rational-centered safe intervals. The [October two-source study](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/research/runner-addition-2026-10-17/experiments/runner-addition/primes-two-source/ARGUMENT.md) already covers exceptions to one interval with a second source. The [November 24 paper and 17-runner results](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/b693d00938d0f320eab9c8c0349c08e8bb8b10cb/experiments/forced-overlap/SEVENTEEN_RESULTS.md) already cover every positive addition to P at all roles, including the far-added-observer argument. Our P result is a shorter representation for a known family. The present contribution is the explicit small-clock divisibility test, its two-window phase comparison and limitation, and the registered transfer to distinct 17-runner families. Phase shifts and rational time tests have precedents in the [Lonely Runner literature](https://arxiv.org/abs/1912.06034). No priority claim is made.

The [five-lineup edit map](../sole-blocker/README.md) and the [middle-order checkpoint](../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md) remain parked. Resume the 17-runner thread at the denominator-34 counterexample and the $103/1428$ exit.
