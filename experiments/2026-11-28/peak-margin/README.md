# Which races are actually close to the threshold?

Two eight-runner races produce exactly the same search answer for the stationary observer. Both first qualify at the isolated instant $1/8$. Yet a one-unit change in one speed doubles the best clearance over the period. We can identify every time at which the old speed prevented extra room.

| Moving speeds (observer 0) | Frozen search | Exact best clearance | Best / required | Most constrained observer in the race |
|---|---|---:|---:|---|
| $1,4,5,6,7,11,13$ | Finds $1/8$ | $1/8$ | 1 | Speed 0, best $1/8$ |
| $1,3,5,6,7,11,13$ | Finds $1/8$ | $1/4$ | 2 | Speed 11, best $2/13$ |

![Same first opening, twice the best clearance. Exact nearest-distance curves before and after changing speed 4 to 3.](same-opening.svg)

## Who had been closing the openings?

Hold the six common opponents $1,5,6,7,11,13$ fixed and retain the eight-runner threshold $1/8$. In the first half-period the only times those six **all** have distance strictly greater than $1/8$ lie in the interiors of two intervals. Reflection about $t=1/2$ gives all the other opportunities. The four surviving isolated touches of the shared set, $1/8,3/8,5/8,7/8$, cannot provide a strict improvement. Exact intersection of the six runners' closed safe intervals gives the following list.

| Shared runners' possible improvement interval, first half | Who bounds the interval? | What speed 4 is doing throughout |
|---|---|---|
| $(25/104,23/88)$ | 13 leaves, then 11 approaches | Passing its first meeting. Its distance is at most $1/22$. |
| $(49/104,23/48)$ | 13 leaves, then 6 approaches | Approaching its second meeting. Its distance is at most $3/26$. |

Both upper bounds are below $1/8$. Outside these intervals and their reflections, a shared runner already caps the clearance. Inside them, speed 4 supplies the cap. This covers the **entire period**. At $t=1/4$, in the first interval, speed 4 sits on the observer. Replacing it by speed 3 puts it three-quarters of a lap around the track. Six opponents now have clearance $1/4$ and speed 6 has clearance $1/2$. At $t=1/8$, speeds 1 and 7 still meet the threshold from opposite directions in both races, so the first isolated instant stays exactly where it was.

The new maximum also has an upper certificate. The following closed intervals cover $[0,1/2]$ in order; each named common runner stays within $1/4$ of the observer there. Reflection covers the second half-period.

| Speed | Interval with clearance at most $1/4$ |
|---:|---|
| 1 | $[0,1/4]$ |
| 7 | $[1/4,9/28]$ |
| 6 | $[7/24,3/8]$ |
| 5 | $[7/20,9/20]$ |
| 7 | $[11/28,13/28]$ |
| 6 | $[11/24,1/2]$ |

Thus the room opened by the edit reaches the largest value those fixed runners can possibly allow. The initial eight-runner tight lineup is known, and the project examined its cooperating blockers in September. The present comparison changes a different constraint and holds the budgeted search result fixed. [Earlier tight-case work](../../../notes/TIGHT_CASES_4_8_12.md) · [Exact coverage checks](certificates.py)

## Why the two seven-runner examples differ

For speeds $0,1,2,3,4,5,6$, take any photograph at time $t$ and order the seven points on the circle. The seven adjacent gaps sum to one. At least one is at most $1/7$ (and a collision gives zero). The speeds of the two people bordering that gap differ by an integer from 1 to 6. A runner of precisely that speed is present relative to the observer at zero. Its distance from zero equals the shorter-arc separation of that pair. This makes the small gap anywhere on the track an actual obstruction for the chosen observer at that same time. At $t=j/7$ for $j=1,\ldots,6$ the points are evenly spaced and the observer attains $1/7$. These are exactly its six maximizing instants in the unit period.

For $0,1,7,9,11,12,15$, some pair differences are absent from zero's opponents. At $5/13$, for example, speeds 1 and 9 are only $1/13$ apart: their speed difference is 8, which is absent. From zero, the six distances are $(5,4,6,3,5,3)/13$. Thus the worst pair elsewhere in the photograph need not be close to zero. In the consecutive race at the **same time**, speed 5 lies only $1/13$ from zero. In Mission Control’s nonconsecutive example, the first qualifying window is the singleton $5/21$: speed 9 exits while 12 enters. The true maximum is $3/13$, attained at $5/13$ and $8/13$. Complete interval intersection at that height leaves only those two points. The most constrained runner in this second race is speed 1, with best $2/11$.

## The two measurements

For observer $i$, let $F_i(t)=\min_{j\ne i}\|(v_j-v_i)t\|$, where the double bars mean distance to the nearest integer. Write $M_i=\max_{0\le t\le1}F_i(t)$ and $R_i=nM_i$. The whole race's weakest margin is $\min_i R_i$, allowing a separate best instant for each observer. $R_i=1$ means exact tightness, and $100(R_i-1)$ is the percentage above the required clearance. For reporting here “near” means $1<R_i\le1.10$; this cutoff was chosen before drawing the comparison sample. The exact fractions remain in the ledger.

Search uses the previously frozen three-slowest-speed projection: two possible windows, at most 12 individual lap advances, one proposed time or abstention. The method succeeds if the proposed instant meets the threshold against **all** opponents. An invalid proposal and an abstention are different observed statuses. The full-period maximum is calculated whether or not the search succeeds. Each role uses distinct positive relative magnitudes with $n$ still counting all original runners, including opponents with duplicated magnitudes. The recorded forecast pair labels a relative speed and its meeting index; the observer column names the actual runner.

### Mission Control's 24 observations

The historic 27-case lineup panel had 24 invalid predictions, two abstentions and one first witness. For the 24 invalid cases and the original observer, **24/24** had $R_i\ge5/4$, **18/24** had $R_i\ge3/2$, and **24/24** attained that maximum later than the failed prediction in the same period. The smallest $R_i$ was $14/11$ for `n7-r029`. These cases had been preselected as failures of earlier search methods. The 25% statement concerns the 24 invalid predictions. One of the panel's two abstentions, `n9-r110`, had ratio $36/29$, below $5/4$.

The same 24 physical lineups give **23/24** at least 25% above, and **8/24** at least 50% above, when evaluated by their *most constrained observer*. The minimum across these 24 races is $16/13$ for speed 7 in `n8-r084`. The search actually found a witness for that observer. An isolated search failure on zero could not have identified this runner.

### Comparing like runner counts

32 ordinary lineups per count were drawn without looking at the search or peak. They have the same speed range as the historic difficult group, primitive speeds in $1,\ldots,2n+3$, with the prior 384-case sample excluded. Their different sampling rules are intentional. The table uses **observer zero** throughout; minimum ratios are restricted to search misses (invalid or abstention).

| Total runners | Difficult cases | Search found | Smallest missed $R_0$ | Ordinary cases | Search found | Smallest missed $R_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 6 | 1 | $14/11$ | 32 | 28 | $7/5$ |
| 8 | 10 | 0 | $32/23$ | 32 | 24 | $8/5$ |
| 9 | 11 | 0 | $36/29$ | 32 | 21 | $9/7$ |

The ordinary seven-runner group nevertheless includes two near-threshold **misses on speed 8**, in different lineups. Both have relative magnitudes $1,2,5,6,7,8$ and exact ratio $14/13$. By contrast, in ordinary `o8-29` speed 7 was exactly tight and was found at $1/8$. Search success is compatible with exact tightness, and search failure occurs both with large slack and with little slack.

### A bounded search specifically for tight and near-threshold races

We enumerated every primitive lineup with stationary zero and $n-1$ distinct speeds in $1,\ldots,14$. The predeclared census measured zero in all 9,430 lineups and examined all observers in the 19 lineups selected for $R_0\le1.10$. We then extended the same calculation to every observer in the box, yielding 75,447 lineup-observer measurements. The following counts are observer roles, so reflected or translated relative-speed profiles can recur. They are not independent draws.

| $n$ | Lineups | Observer roles | Tight roles | Tight missed | Near roles | Near missed |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 2,996 | 20,972 | 64 | 0 | 84 | 36 |
| 8 | 3,431 | 27,448 | 140 | 0 | 20 | 0 |
| 9 | 3,003 | 27,027 | 128 | 0 | 16 | 0 |

All 36 near misses have $R_i=14/13$ and reduce to exactly two distance profiles: $\{1,2,5,6,7,8\}$ and $\{1,4,5,6,7,11\}$. All 332 exactly tight roles in this small box were found. The bounds on speeds and runner counts are essential. For observer zero alone the census had five tight lineups (one at 7, three at 8, one at 9), 14 near lineups and two near misses, precisely those two profiles. The 19 selected lineups did not overlap the ordinary or historical 27 as physical speed lists. Two illustrative lineups are in that selection and the seven-runner isolated example also belongs to the historical panel. These examples are reused deliberately and counts are kept separate.

### A near-threshold miss with a one-speed control

For $0,1,2,5,6,7,8$, the stationary observer's best is $2/13$ at $3/13,4/13,9/13,10/13$. It barely exceeds $1/7$ by $1/91$. Change just 8 to 9 and the best is $1/4$ at $1/4$ and $3/4$. **Both forecasts still choose speed 7, lap 1, at $8/49$. Both fail because speed 6 is only $1/49$ away.**

The six-person part common to both races (observer plus $1,2,5,6,7$) can strictly exceed the old maximum $2/13$ only in $(3/13,24/91)$ and $(14/39,24/65)$ and their reflections. A singleton at $4/13$ and its reflection attain equality only. On the first interval speed 8 is within $2/13$ of its second meeting, and on the second it is within $2/13$ of its third. It therefore prevents *all* improvements. At $1/4$, speed 8 meets the observer; speed 9 instead has phase $1/4$. The common speeds $1,5,6,7$ cap the full period at $1/4$ by the short covering chain above.

This pair also changes which question the whole race answers. Before the edit, watching **speed 2** gives relative magnitudes exactly $1,2,3,4,5,6$. That observer is genuinely tight even though zero has $7.69\%$ extra room. After the edit the weakest best clearance is $1/6$, shared by speeds 2 and 5. The whole-race minimum ratio rises from 1 to $7/6$ while the chosen search forecast stays wrong in exactly the same way.

## Evidence and reproduction

All claims above are exact for the stated lineups. A maximum of the finite lower envelope occurs either at a half-lap corner or when an increasing and a decreasing distance agree, at a time whose reduced denominator is at most twice the largest relative speed. We evaluate a superset of those rational times, exploiting reflection to search a half-period. At the resulting maximum $M$, an independent closed-interval construction must give a nonempty list of **only singleton components**. This proves attainment and the full-period upper bound: any strict improvement would persist on a neighborhood. For the original 24 invalid forecasts and all observers of the four predeclared illustrations, the repository's separately structured affine-crossing checker also agreed on the maximum and every attaining instant. The full-box expansion and the seven-runner $8\to9$ edit are supplemental analyses. The eight-runner example was identified before sampling and was never a blind prediction.

The literature calls $M$ *maximum loneliness*. Consecutive tightness, the nonconsecutive eight-runner tight example and methods using local limiting slopes have antecedents. This work audits the stated counts, pairs a frozen search with an independent optimum for each role, and traces the effect of the two one-unit edits through every possible improvement interval. [Kravitz, *Barely lonely runners and very lonely runners*](https://repositories.cdlib.org/uc/item/3wx931fh) · [Prior repository tight-case analysis](../../../notes/TIGHT_CASES_4_8_12.md)

| Data | Contents |
|---|---|
| [Observer ledger](observers.csv) | One row per selected lineup and observer, with search result, forecast label and time, exact maximum, ratio and all maximizing times. |
| [Lineup ledger](lineups.csv) | Each lineup's least ratio, the observers attaining it, their search outcomes and the number of successful observer searches. |
| [Complete bounded ledger, gzip CSV](bounded.csv.gz) | All 75,447 roles in the bounded census, with both measurements in each row. |
| [Design](PROTOCOL.md) | Baseline, sampling, near cutoff, original handoff and distinctions between development cases and independent checks. |

From this directory, run `python measure.py`, `python summary.py`, `python certificates.py` and `python draw.py`. The frozen baseline and panel generator are read from the original research files. The data use no floating-point decisions. The SVG draws the exact piecewise-linear curves, rounded only to screen coordinates.

**Return point for the previous line of inquiry.** The three-fast-runner problem is parked at [commit eb332ed8](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/eb332ed8bd93d516d18cac8f14060838fd80beb0/experiments/2026-11-28/last-blocker/arrivals/pair/README.md): 192/192 two-fast cases and 85/96 three-fast controls. The precise unfinished question is whether three fast runners can sustain arbitrarily many successive blocking exits once the slower runners open, or admit a finite bound. The present margin study leaves that question open.

**Subsequent result.** The [three-fast-runner study](../last-blocker/arrivals/triple/README.md) gives a sharp seven-jump bound for cutoffs $1/n$ with $n\ge6$ and a five-runner family with unbounded jump counts and best clearance $1/2$. It records exact peak clearance alongside each of 352 fresh search results.
