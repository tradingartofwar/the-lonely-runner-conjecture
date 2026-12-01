# Which relationship does a small change preserve?

Two guards can independently block the same opening. Moving both a little can expose it. The direction of the changes determines which relative positions they can occupy together. On this race, arbitrarily small edits in two different directions produce different limiting full-period peaks, even though their clearance curves become uniformly as close as desired on every fixed observation horizon.

## The same race, two directions

Keep the observer at 0 and fix opponents 1, 114, 116, 143 and 178. Their exact ceiling is $H=62/147$, reached at $143/294$ and $151/294$ in each unit of original time. Add the two guards 97 and 126. The original full race peaks at $17/49$. The [earlier subset audit](../HIDDEN-OPENING.md) showed that each guard independently vetoes the higher opening.

| Change to speeds 97 and 126 | Full-period peak | First time attaining that peak, original clock |
|---|---:|---:|
| None | $17/49$ | $20/49$ |
| Add $1/20$ to both | $62/147$ | $1613/294$ |
| Add $1/20$ to 97 and subtract $1/20$ from 126 | $182/489$ | $4180/489$ |

At $t=143/294$ the original guards are at $53/294$ and $84/294$. To reach the core ceiling both must be in the closed arc from $124/294$ to $170/294$. Count the extra forward shift of runner 97 in units of $1/294$ of a lap. Runner 97 allows shifts 71 through 117. If runner 126 also advances, it allows 40 through 86. Their common interval is [71,86]. If 126 falls behind by the same amount, it allows 208 through 254 modulo 294. There is no overlap with 97. Reflection gives the same impossibility at the other core peak. Here the direction decides whether an observer can ever see the five-runner core's best formation with both guards far enough away.

![Allowed shifts for both edit directions at the core formation](phase-shifts.svg)

With equal increases, the spacing between the guards stays fixed when the core returns. With opposite changes, the *sum* of their phases stays fixed on those returns. Equivalently, reflect the second runner across the observer and read their spacing in that picture. Reflection preserves distance to the observer. The safe arc has width $46/294$. In the first picture the guards' shortest separation at this formation is $31/294$ and in the reflected picture it is $137/294$.

For edits $1/q$, where $q$ is a positive integer, the forward drift on a return $t+k$ is $(t+k)/q$ modulo 1. The return shifts are equally spaced by $1/q$. For every $q\ge20$, that spacing is at most the width $15/294$ of the shared interval. The first time the same-direction race attains $H$ is therefore
$$
t_q=143/294+\left\lceil(71q-143)/294\right\rceil.
$$
All forward-branch qualifying times start in $[71q/294,86q/294]$ during the full $q$-unit period. The reflected formation needs a shift in $[208/294,223/294]$ and comes later. For $q=600$ the first time is $145+143/294$. The opposite edit never reaches $H$ even if its magnitude is allowed to vary arbitrarily while preserving the sum of the two speeds.

## How far apart the outcomes remain

Write $C(t)=\min_{v\in\{1,114,116,143,178\}}\|vt\|$, where the norm means distance to the nearest integer. At fixed original core time, suppose we could choose the common drift freely. When the difference between the two phase positions is fixed modulo 1, let $D$ be their shorter-arc separation. The best achievable minimum distance of the two from the observer is $(1-D)/2$. An allowed arc at height $h$ has length $1-2h$, so it can contain both exactly when that length is at least $D$. One optimal placement centers the shorter arc between the two runners at the antipode.

The freely adjustable upper bound for the full race is therefore
$$
U_m=\max_{0\le t\le1}\min\left(C(t),(1-\|mt\|)/2\right).
$$
Here $m=29$ for equal increases, and $m=223$ for opposite changes after reflection. The finite calculation uses exact affine segments over $[0,1/2]$. An independent interval check at the proposed height intersects core-safe intervals with $\|mt\|\le1-2h$ and recovers isolated points only. If any higher value existed, continuity would give a positive-width interval at the trial height.

| Relation preserved | $U_m$ | First-half core time at that upper bound |
|---|---:|---:|
| Phase difference, $m=29$ | $62/147$ | $143/294$ |
| Phase sum, $m=223$ | $195/509$ | $230/509$ |

These upper bounds are also the exact limits as $q$ tends to infinity through integers. On the $q$ returns of an optimal core phase, some drift is within $1/(2q)$ of an optimal freely chosen drift. Each guard's distance changes by at most that amount, and the core positions agree exactly. Thus the edited peak lies between $U_m-1/(2q)$ and $U_m$. On every fixed horizon $[0,T]$, however, each edited clearance curve differs from the unedited one by at most $T/q$. The reasoning uses two different time horizons. Watching more closely over a fixed duration cannot substitute for waiting for enough relative phase change. This comparison concerns the stationary observer and full-period best clearance. Both edited races clear the original threshold of $1/8$.

## Frozen transfer test

For 32 new, distinct five-opponent cores, select two integer guards which each individually fall short at every time of the core's peak. The program drew these 32 qualifying cores in 81 attempts. At each core peak intersect the guards' two closed arcs of allowable drift, then test whether any of the $q$ discrete return shifts belongs to their intersection by rounding its bounds. This predicts existence and the first time, including isolated contacts. Results for both signs were recorded before checking either edited full period.

| Change size | Only equal increases reach the core peak | Only opposite changes reach it | Both reach it | Neither reaches it |
|---|---:|---:|---:|---:|
| $1/7$ | 8 | 7 | 14 | 3 |
| $1/31$ | 6 | 5 | 18 | 3 |

All 128 yes/no calls and all 90 positive first-time predictions agreed with the independent full-period interval checker. At $q=7$ there are 43 positive sign calls and at $q=31$ there are 47. The rows reuse the same 32 cores and guard pairs. These counts describe selected veto cases. The criterion itself is an exact reformulation at the prescribed core height, and other attainable heights can require other configurations. For example, core (1,6,9,25,32) with guards (24,33) reaches its core ceiling $10/31$ only with the opposite changes at both edit sizes. At $q=31$ it first does so at $105/31$. The unedited guards are on opposite sides of the observer at core time $12/31$.

## Sources and return point

Taking phase shifts while holding a common-speed core fixed has precedents in the Lonely Runner literature, including the [pre-jump method of Fan and Sun](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p38/pdf). The [subtorus treatment of Lonely Runner spectra by Kravitz](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/structure-of-lonely-runner-spectra/6C8CF8635B7AD8470B1A0104914BA041) gives broader context. We make no priority claim for the elementary phase geometry. The worked comparison tests what can be forecast by choosing which phase relation an edit preserves. A real experimental parallel comes from Dijk and Czeisler, who imposed a [28-hour rest–activity cycle](https://pubmed.ncbi.nlm.nih.gov/7751928/) to distinguish circadian timing and the influence of preceding sleep and wakefulness.

Run `python predict.py`, `python verify.py`, then `python figure.py` in this directory. [Freeze](FREEZE.md) · [Forecasts](predictions.csv) · [Full-period checks](checked.csv). Separate research return points are the prospective [multi-opening cost comparison](../README.md) and the question of how to predict *partial* gains when neither edit reaches the core ceiling. For the latter, the table gives three fresh examples at each edit size and $U_m$ gives a first upper bound.
