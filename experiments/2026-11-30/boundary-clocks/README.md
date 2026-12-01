# A runner can erase an opening without marking either end

Watch zero in a common-start 17-runner race. Keep the 15 moving speeds **1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 17, 18**. Give the last runner speed 19, then change it to 20. The threshold stays at $1/17$.

| Full-period observation | Add 19 | Add 20 |
|---|---:|---:|
| Number of closed qualifying components | 20 | 20 |
| Best clearance | $2/25$ | $2/25$ |
| All times of best clearance in one period | $11/25,\ 14/25$ | $11/25,\ 14/25$ |
| Clearance at $13/29$ | $2/29$, qualifies | $1/29$, blocked |
| Is $[137/306,\ 84/187]$ still available? | Entire window | None of the window |

![Two local clearance curves on the same axes, with the lost interval shaded.](clearance.svg)

The other 15 opponents create this short interval. Speed 18 opens it and speed 11 closes it. At $13/29$, both are $2/29$ from the observer, and every other core opponent is at least that far away. Speed 19 is $14/29$ away. Speed 20 is $1/29$ away. Its visit near its ninth meeting lasts from $38/85$ to $77/170$, an open interval strictly containing the entire closed window. It also erases the reflected copy. Speed 20 is strictly farther than $1/17$ throughout every surviving component. Checking any number of its threshold crossings can never find a qualifying time in this race.

The two summary counts agree for different reasons. With speed 20, twenty of the original 22 windows survive intact. With speed 19, 16 survive intact and the final race has 20 components in total. An observer who records just the peak, its time and the number of openings cannot tell whether they can use $13/29$.

## Which speeds can do this?

For this window, **the only positive integer speeds that erase it are 9, 20, 29 and 58**. A blocked visit by speed $w$ lasts $2/(17w)$. The window has length $5/3366$, so every $w\ge80$ leaves at least one qualifying instant within it. Below 80, any speed capable of erasing it must block the interior time $13/29$. That requires $13w\equiv0,\pm1\bmod29$, leaving only $9,20,29,38,49,58,67,78$. For a window $[a,b]$, complete blockage is equivalent to an integer lying strictly between $wb-1/17$ and $wa+1/17$. Applying the two endpoints leaves the four claimed speeds. Strict inequalities preserve exact threshold contacts.

For the same core, the only maximizers of its $2/25$ peak are $11/25$ and $14/25$. A new runner has equal distance at those reflected times. The original peak therefore survives exactly when $11w$ modulo 25 is outside $\{0,1,24\}$, equivalently $w\bmod25\notin\{0,9,16\}$. This classifies every legal integer addition for observer zero. Of the four speeds that erase the short window, **20, 29 and 58 preserve the peak**. Speed 9 lowers it to $1/15$. Negative speeds give the same distances as their magnitudes. [Exact edit checks](edits.py)

## What the frozen search predicted

The previous short-clock rule had no source on the speed-84 calibration core because every denominator through 34 divides a moving speed. Its known first opening for added speed 1, $103/1428$, is speed 84 leaving the neighborhood of its sixth meeting. This motivated selecting one runner to propose times. At each of at most 16 meetings of the largest relative speed $M$, try $(k\pm1/17)/M$. A matched method uses $(k\pm1/4)/M$ at the same meetings, giving both methods a ceiling of 32 proposals. For the single-race comparison the generated speed is the smallest positive speed missing from the core, and the observer is always zero. The rational grid control tried all 180 reduced clocks through denominator 34 in the first half-period. [Frozen protocol](FREEZE.md) · [Pre-verification predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/840f0b4b0a6009383c8b833f68f5e5fd08609545) · [Exact times and peaks](exact-stationary.csv)

| Panel | Cores | Fastest threshold crossings | Quarter-lap control | Denominators through 34 |
|---|---:|---:|---:|---:|
| Known speed-84 challenge | 1 | 1 | 1 | 0 |
| Consecutive calibration | 1 | 1 | 0 | 1 |
| Fresh ordinary draws | 24 | 21 | 23 | 24 |
| Fresh draws deliberately blocking denominators 2–34 | 24 | 15 | 19 | 0 |

On the calibration, the predicted $103/1428$ coincides with the exact first instant, at equality. The quarter-lap control predicted $113/336$, a valid later instant. On the stress panel the boundary rule missed its frozen target of 18/24. The nine missed races had exact peaks from $24/163$ to $5/21$, all more than twice the threshold. The control scored higher on both fresh panels. These samples do not establish a population success rate.

For the stronger family question, each successful proposal for an old observer identifies one full core-safe component by intersecting the individual safe arcs that contain it. The widest such component handles all large relative additions. A second is sought for the finite exceptions. For the newcomer, as in the preceding study, an analytic argument handles all speeds $W$ outside $-H/15<W<16H/15$ for a core spanning $[0,H]$. Each legal integer inside that band must have a forecast at its own observer. Different observers use different times. One complete family requires all 16 old roles and every new role to pass.

| Panel | Method | Old roles with all-additions certificate | Finite new roles with a witness | Complete families |
|---|---|---:|---:|---:|
| Ordinary | Threshold crossing | 299/384 | 4,481/4,583 | 0/24 |
| Ordinary | Quarter lap | 333/384 | 4,506/4,583 | 0/24 |
| Divisor stress | Threshold crossing | 291/384 | 4,495/4,619 | 0/24 |
| Divisor stress | Quarter lap | 328/384 | 4,541/4,619 | 0/24 |

The second frozen target, at least one complete stress family, also failed. The budgeted threshold rule does certify all additions and roles for the consecutive calibration core. On the speed-84 calibration it certifies the stationary role for **every** integer addition using two windows, $[1/187,4/357]$ and $[103/1428,67/918]$. Only relative speeds 1 through 5 can block the entire first window, and the second works for all five. The method abstains for old observer 63 and for newcomer 67. The 32-family result in the preceding report used a different rule and a different panel. [Family totals](families.csv) · [Old-role windows and exceptions](old-roles.csv) · [Finite new-role predictions](new-roles.csv)

## How often can every crossing of the fastest runner miss?

The frozen challenge examined every stationary race with zero and 16 of the positive integer speeds 1 through 20. Trying all threshold crossings of the fastest runner over an entire period removes the budget limit.

| What the fastest runner does at threshold | Races out of 4,845 |
|---|---:|
| Reaches the threshold at some qualifying instant | 4,352 |
| Never does, and muting it restores no windows | 373 |
| Never does, and muting it restores two complete windows | 120 |

The 493 misses were independently recovered from the endpoints of the full feasible set. The first miss in lexicographic order has speeds $1,\ldots,14,17,18$ facing zero. Its first window is $[18/289,8/119]$, bounded by speeds 17 and 14. All 14 windows already existed with speed 18 muted. We then split the misses by the effect of muting, a follow-up analysis. The first race in which a pair of windows disappears is the displayed speed-20 case. Its speed-19 neighbor was selected afterward to explain the mechanism. [All 493 cases](dense-misses.csv)

The distinction holds beyond this box. On any connected window of the remaining runners, the designated runner's distance to zero is continuous. If it never equals the threshold at a qualifying instant, it stays strictly on one side of the threshold throughout that window. Thus each old component either survives intact or disappears entirely, including isolated instants. Once absence of threshold contact is established, checking one interior point (the point itself for a singleton) decides its fate.

**Next decision.** Choose sources using which relative speeds can actually reach the clearance boundary while others are safe. For a proposed source speed $s$, all its positive-side exits are $(17k+1)/(17s)$, $k=0,\ldots,s-1$. An opponent $u$ masks exactly those residues $k$ for which $u(17k+1)$ modulo $17s$ has distance less than $s$ from zero modulo $17s$. Reflection covers the other sign. The next test should ask whether a small subset of opponents can discard unproductive sources and select useful ones within a common work budget, including the cost of screening.

## Verification and continuity

The [forecast](forecast.py) was committed with all predictions before the [exact verifier](verify.py) ran. The verifier reconstructs windows by full-period closed interval intersection, checks 1,600 old-role decisions and 18,562 finite new-role forecasts across the two methods, and includes exact full-period peaks for every single-race test. All finite new-role abstentions were separately verified to have an opening. The maximum check tests possible opposite-slope contacts and antipodes, then verifies that the feasible set at the computed maximum consists only of isolated points. The decisive core and speed-20 peaks were additionally checked against the repository method for all affine crossings. The [dense diagnostic](challenge.py) and independent interval pass agree on every lineup. The four-edit classification and modular peak test are post-test findings. Run forecast.py, verify.py, and edits.py with Python from this directory. The figure can be regenerated with python figure.py clearance.svg.

The project already used threshold exits in its [November 28 handoff](../../2026-11-28/NEXT_THREAD.md), interval coverage in the [muting study](../../2026-11-29/muting/README.md), and finite exception lists in the [two-window test](../seventeen-window-pair/README.md). Closed sets of allowable times also appear in [*Flows, View Obstructions, and the Lonely Runner*](https://www.sciencedirect.com/science/article/pii/S0095895697917706). The contribution here is the controlled test, the exact split in the dense census, and the one-speed comparison with its complete list of erasing speeds. The earlier five-lineup edit map remains [bookmarked](../sole-blocker/README.md).
