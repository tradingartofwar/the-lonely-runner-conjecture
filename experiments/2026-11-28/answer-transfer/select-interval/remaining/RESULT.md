# Searching the other starting collisions

**OBSERVED.** Searching the remaining denominators recovered 2,938 of the 2,951 abstentions from the original stationary-reference benchmark. Thirteen lineups had a safe time elsewhere in the period. This follow-up reused the missed lineups after the first results were known.

| Total runners | Original abstentions | Recovered with denominators from N−2 down to 2 | Still missed | Of those, safe next to the starting meeting at zero |
|---:|---:|---:|---:|---:|
| 7 | 168 | 166 | 2 | 2 |
| 8 | 612 | 604 | 8 | 8 |
| 9 | 2,171 | 2,168 | 3 | 2 |
| **Total** | **2,951** | **2,938** | **13** | **12** |

The original selectors and the frozen follow-up together found an interval for **34,209 of 34,222** eligible lineups. The first seven-runner miss illustrates the recovery. With speeds $1,3,7,11,12,15$, speed 15 meets the observer at $1/5$. Adding $1/(7\cdot15)$ gives $22/105$, which has clearance $1/7$ in the meeting interval $(1/5,1/4)$.

## The role of the initial meeting

The specified search stops at denominator 2. To answer the literal question for all denominators at most $N$, a separate diagnostic also tested the meeting at zero, whose reduced denominator is 1, and its periodic reflection at one. When the slowest and fastest speeds are $m$ and $M$, the first cell contains a target witness exactly when $M\le (N-1)m$. Speed $m$ first reaches the target at $1/(Nm)$, and speed $M$ leaves the allowed region at $(N-1)/(NM)$.

This additional check leaves exactly **one** lineup in the full benchmark where the original selectors, the extended selectors, and the initial meeting all fail. Its eight moving speeds are $2,8,9,17,18,19,20,21$. Its first feasible cell lies between $1/17$ and $2/21$. At $10/153$, speed 17 is exactly $1/9$ from the observer and all others are at least that far. Its exact optimum is $4/23$, first attained at $2/23$. Every cell adjacent to a meeting of reduced denominator 1 through 9 misses the target for this lineup.

For this last case the meeting at $1/17$ gives a concrete reconstruction. Speed 17 needs $1/(9\cdot17)=1/153$ more time to move $1/9$ lap. Speed 18 is also inside the forbidden zone at $1/17$, so a longer-denominator clock requires checking runners that were already close. At $1/17+1/153=10/153$, the distances in speed order have numerators $20,73,63,17,27,37,47,57$ over 153. The minimum is exactly $17/153=1/9$. This reconstruction uses the diagnosed interval. Choosing a larger-denominator meeting from the speeds before seeing the interval is the next prediction problem.

## How often were the small collisions sufficient on their own?

A retrospective whole-period audit also examined eligible lineups on which the prime rule had already succeeded. Counting the initial meeting and all reduced denominators through the runner count, **34,218 of 34,222** lineups had a feasible interval immediately adjacent to at least one such meeting. Four had none. Three were eight-runner lineups, with moving speeds $(1,5,6,7,16,17,19)$, $(2,5,6,7,8,17,19)$ and $(2,5,6,7,16,17,19)$. All three have a witness on the separate 11-tick clock. The fourth was the nine-runner example above. [Whole-period audit](../audit.py)

## Verification

For every one of the 2,951 lineups, an independent whole-period check considered all times $(N j+1)/(Nv)$ where any speed $v$ first reaches the target after lap $j$. Every nonempty feasible component begins at such a time, including a singleton. Direct modular distances identified the feasible times. The check compared their placement in the two adjacent cells of each reduced anchor with the selector's prediction, for every denominator from 2 through $N$. All 148,650 oriented comparisons agreed. The repository's exact maximum and interval checker independently verified the first remaining example at each runner count.

Run `python experiments/2026-11-28/answer-transfer/select-interval/remaining/replay_remaining.py` from the repository root. The JSON records the independent and incremental counts by denominator, all thirteen remaining lineups, and exact diagnostic witnesses. [Protocol](PROTOCOL.md) · [Replay](replay_remaining.py) · [Results](results.json)
