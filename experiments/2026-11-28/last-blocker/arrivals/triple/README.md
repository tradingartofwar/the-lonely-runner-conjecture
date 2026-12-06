# Three fast runners after the slower runners leave room

Three runners can pass a blockage between them while their whole formation moves around the track. The gaps *within* that formation tell us when an opening becomes physically possible. Its position relative to the chosen observer tells us who can use it.

**Looking at it this way, we knew to skip the next several thousand lap checks, because we could see that no gap between the three fast runners was wide enough to hold the observer.** For the five-runner family below, restoring the group's rotation then predicts the first qualifying instant, the runner who releases it, and its lap in one calculation.

## The same race in two pictures

Watch zero in $(0,3,601,611,621)$. It needs $1/5$ of a lap on either side. Speed 3 first leaves enough room at $1/15$. It stays clear throughout the example.

| Time | What the runners do | What the three gaps tell us |
|---|---|---|
| $1/15$ | Speed 601 is $1/15$ from zero. Following that runner leads to another blocker. | The three fast points divide the circle into exact thirds. Even moving the observer elsewhere could give at most $1/6$ clearance. |
| $7/100$ | Speed 601 is $7/100$ from zero. | The three gaps are $2/5,3/10,3/10$. A gap of the required width exists for the first time since $1/15$. Its position still excludes zero. |
| $221/3105$ | Speed 621 exits its lap-44 blockage, exactly $1/5$ from zero. Every other runner is clear. | The wide gap has reached the actual observer. Its two bordering speeds are 601 and 621. This is the first qualifying time in the race. |
| $1/2$ | Every moving runner is directly opposite zero. | The full-period optimum is $1/2$, exactly $5/2$ times what was required. |

![Three snapshots of speeds 601, 611 and 621 and the observer's two-sided clearance requirement.](five-runner-gaps.svg)

The same argument works for $(0,3,M,M+10,M+20)$ for every odd $M\ge181$. From the actual slow opening at $1/15$, any search that goes to the latest exit of the runners presently blocking requires at least $\lceil M/120\rceil$ jumps. Holding the speed differences fixed preserves how quickly the gaps change even as the formation revolves much faster. All members of this family attain clearance $1/2$. [Derivation and exact formula](PROOFS.md#a-five-runner-first-time-directly-from-the-gaps)

| $M$ | Jumps observed | First time from the formula | Outgoing speed, lap |
|---:|---:|---:|---|
| 181 | 3 | $71/1005$ | 201, 14 |
| 601 | 9 | $221/3105$ | 621, 44 |
| 6,001 | 63 | $2111/30105$ | 6,021, 422 |
| 1,000,001 | 10,003 | $350011/5000105$ | 1,000,021, 70,002 |

**What the gap picture hides.** Changing $M=601$ to $M=603$ gives *identical circular gaps at every time*. The latter race first clears at $221/3115$ on speed 623, lap 44. The former first clears at $221/3105$. Thus the gaps alone suffice to rule out time intervals, but they lose the common rotation needed to recover a specific observer's answer. The formula retains that missing information through a single integer condition. Both first windows were checked by intersection of allowed intervals and by merging open blocked intervals. [Family checks](families.py)

## Where a finite jump cap does exist

At cutoff $d=1/n$ with $n\ge6$, three distinct positive speeds need **at most seven** latest-exit jumps from any supplied starting time to reach their first shared opening or certify the supplied gap has ended. In one continuous stretch of blockage the slowest of the three can supply at most one blocking interval. The other two can cause at most three jumps before it and three after it. The bound drops to five or three under stated ratio conditions. Each upper bound concerns the three-runner calculation inside one gap. Slower runners can still end that gap or return in a later one.

Seven is attained for every integer $n\ge6$ in an explicit race starting together. For the seven-runner instance $(0,6,7,8,34,204,1428)$ the slower group first clears at $1/42$. The seven successive exit labels are **1428/34, 204/5, 1428/36, 34/1, 1428/48, 204/7, 1428/50** (speed/lap). The first full window is $[117/3332,89/2499]$. Its observer eventually attains $18/43$, almost three times the required $1/7$. The symbolic bound and sharpness construction are AI-assisted proof candidates awaiting independent mathematical review. The two-speed interval-width estimate has a published antecedent at $d=1/6$. [Proofs, exact cutoffs, prior work](PROOFS.md) · [Physical checks for 6 through 12 runners](families.py)

## Frozen first-opening trial

The 96 earlier three-fast controls were used in development. The preceding two-fast procedure found 85 first openings, the three-fast one-jump control found 87, and the full three-fast method found 96. Each of the 11 previously unresolved labels now matches its recorded exact answer.

A separate panel contained 32 draws per group and runner count shown below. The same fixed budgets applied to every group. The seed was the freeze commit. Draws excluded the preceding three panels and did not depend on outcomes. A success here means the forecast identified the global first opening for observer zero, the runner, and the lap. No issued label identified a later or invalid instant.

| Group | $n$ | Cases | Previous two-fast search | Three fast, one jump | Three fast, bounded jumps |
|---|---:|---:|---:|---:|---:|
| Nearby fast speeds | 7 | 32 | 32 | 24 | 32 |
| | 8 | 32 | 28 | 29 | 32 |
| | 9 | 32 | 26 | 31 | 32 |
| Widely spaced fast speeds | 7 | 32 | 32 | 30 | 32 |
| | 8 | 32 | 32 | 29 | 32 |
| | 9 | 32 | 32 | 26 | 32 |
| Ordinary draws | 7 | 32 | 32 | 28 | 32 |
| | 8 | 32 | 32 | 31 | 32 |
| | 9 | 32 | 32 | 31 | 32 |
| Four fast speeds | 8 | 32 | 32 | 31 | 32 |
| | 9 | 32 | 31 | 28 | 31 |

The nearby-speed prediction succeeded, adding ten first openings (86 to 96). The predicted improvement on the widely spaced group **failed**. Both rules found all 96. The full rule beat its one-jump control on both primary groups (96 vs. 84 and 96 vs. 85). Across all groups the old, one-jump, and full rules issued 341, 318 and 351 exact firsts out of 352. No fresh trial needed more than three jumps inside any supplied gap. The constructed seven-jump race tests a case the draws never reached.

The sole full-rule abstention was the nine-runner race $(0,1,2,6,9,1015,1022,1024,1027)$. Its fourth-fastest speed 1015 had an unrecorded next entry at $205/1827$, before the proposed time $10/81$. The rule abstained even though that proposal was right. The true first window starts at $10/81$. The observer's exact best is $85/341$ at $171/682$ and its reflection, giving **$765/341$ times the required clearance**. None of the 352 stationary-observer ratios lay within 10% of the threshold. The previous margin study records tight and near-threshold cases separately. [Search and exact peak side by side for all 352](margins.csv) · [Earlier near-threshold census and one-speed changes](../../../peak-margin/README.md)

## Verification and handoff

Both a closed safe-interval intersection and a separate open-block merger returned the same first windows for all 352 cases. A direct residue check confirmed the ends of every first window and each issued label. Independently of the forecasts, the peak calculation checks half-lap corners and ascending/descending crossings, then intersects the full-period allowed intervals at the calculated height. A nonempty finite set of isolated attaining times certifies the upper bound by continuity. A further local audit checked 87,252 rational anchors across five cutoffs, including exact boundary times. These computations corroborate the formulas on their stated finite domains.

[Rule and predictions of gain, frozen before the draw](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/202a63799827108bdddc6d0f88f64d53a76b17c1) · [352 inputs and forecasts, before scoring](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/346c7baf163725c9d05981818e4e9542867cd864) · [Opened answers](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/71371e4c87e315bbedb0b07e284e1e9b65aeb0be)

**Resume with four fast runners.** Start with the nine-runner abstention above. Ask whether four runners at cutoff $1/8$ can cover one entire safe interval of their slowest member by relaying among the other three. Resolving the width of that three-runner coverage would determine whether the seven-jump reasoning extends. Keep reporting full-period margin alongside any budgeted-search failures.

From this directory, with Python 3.10 or later, regenerate and compare the evidence.

```sh
python sample.py 202a63799827108bdddc6d0f88f64d53a76b17c1 | diff - panel.csv
python predict.py panel.csv | diff - predictions.csv
python verify.py | diff - answers.csv
python margins.py | diff - margins.csv
python summary.py
python audit.py
python families.py
python draw.py
```

The [four-runner follow-up](../four/README.md) closes the parked question. A full slow gap can be covered at $1/8$, the same coverage cannot recur one lap later, and the four-fast search has a sharp ceiling of fifteen jumps.
