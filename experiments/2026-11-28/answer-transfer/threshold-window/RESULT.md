# Move to the required clearance

**Question.** After balancing the runners at two adjacent meetings, can we recognize how far to move the clock when the time misses the target? A gap below target at the proposed time can mean that the entire interval fails, or that the correct time lies elsewhere inside it.

**Status.** The formula below is the fixed-threshold specialization of the archived lap-count argument and elementary interval intersection. The project checker already implements closed interval intersection. This step contributes an explicit correction to the endpoint forecast, small rejection certificates and a comparison on a new bounded domain. The detailed examples and finite counts are OBSERVED with exact arithmetic. The general question of guaranteeing at least one successful interval per race stays OPEN.

## Earliest and latest usable time

Let the total number of runners be $n$, let $\delta=1/n$, and select runner zero. Inside a meeting-free interval $(L,R)$ each opponent's completed lap count $k_v$ stays constant. The feasible times for that runner and lap lie between
$$s_v=(k_v+\delta)/v,\qquad e_v=(k_v+1-\delta)/v.$$
Define $S=\max_v s_v$ and $E=\min_v e_v$. Every old inequality holds simultaneously precisely on $[S,E]$ if $S\le E$. A runner meeting at $L$ ensures $S>L$, and one meeting at $R$ ensures $E<R$. If $S>E$, the two speeds defining those bounds already certify rejection. Equality produces a valid singleton.

Given an endpoint forecast $t_0$ in a feasible interval, the shortest adjustment within this cell is to clamp $t_0$ to $[S,E]$. In physical terms, move just far enough for the last runner to clear and check that the first runner due back has not already closed the gap. This uses all runners when selecting the two bounds. Choosing just the physically nearest runner at the forecast can miss a tighter time constraint.

## The two original misses

| Moving speeds | Local interval | Original forecast | Exact passing times in this interval | Closest correction |
|---|---|---|---|---|
| 1, 2, 3, 13 | $(3/13,4/13)$ | $7/26$ | $[16/65,4/15]$ | $4/15$ |
| 1, 3, 4, 5, 9 | $(1/9,1/5)$ | $1/7$ | $\{1/6\}$ | $1/6$ |

In the second example speed 1 first attains $1/6$ at the exact instant speed 5 reaches its own closing boundary. Speed 9 is then half a lap away. Searching only for windows of positive duration loses the answer.

## Two controls

* **A slower runner can still matter after one correction.** With speeds 2, 17, 25 and 26, the interval $(2/25,3/26)$ has endpoint forecast $5/51$. Rebalancing speed 2 with speed 26 gives $3/28$, when speed 17 comes within $5/28$ of the reference, below the target $1/5$. The actual window runs from $1/10$ through $9/85$, set by 2 and 17. The correct first move is to $1/10$.
* **Two additional speeds can be necessary to reject a cell.** Take speeds 3, 8, 17 and 27 on $(7/27,5/17)$ with target $1/5$. The two endpoint speeds 17 and 27 are compatible with speed 3 alone and with speed 8 alone. Together, 8 requires time at least $11/40$, and 3 requires time at most $4/15$. The deadlines cross by $1/120$. This rejects this cell only.

## Held-out observations

The [selection and scoring rules](PROTOCOL.md) were recorded in a separate local commit before enumerating the holdout. The 256 lineups have nine total runners, and each contains a speed outside the original range. The replay computes all cells even after finding the first witness and compares the ordered full list of closed windows with the repository's separate intersection implementation.

| Measured quantity | Count |
|---|---:|
| Full-period meeting intervals | 35,597 |
| Endpoint forecast already meets the threshold | 7,057 |
| Exact adjustment recovers another passing interval | 484 |
| Passing intervals in total | 7,541 |
| Passing intervals consisting of a single time | 606 |
| Intervals rejected by an incompatible pair of bounds | 28,056 |
| Disagreements with the entire-period interval checker | 0 |

Both methods found at least one witness in all 256 lineups. The gain is at the interval level, including exact endpoints and explanations for failures. These observations provide no evidence of improved lineup-level coverage in this particular holdout.

## Replay

From the repository root run

```bash
python experiments/2026-11-28/answer-transfer/threshold-window/replay.py
python -m unittest discover -s tests -q
```

AI collaborators developed the examples and implementation. See the parent archive for scope, source references and evidence conventions. A useful next question is how to select a passing cell by arithmetic before examining the full period.
