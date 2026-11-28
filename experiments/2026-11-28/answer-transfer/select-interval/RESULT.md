# Can the speeds select a qualifying interval?

**Yes, in 31,271 of 34,222 lineups in the frozen benchmark (91.38%).** Every rational clock with reduced denominator at most the number of runners was a collision in every lineup. The selectors used only the speeds to propose a witness. A separate whole-period calculation confirmed that a qualifying interval existed in all 34,222 lineups, including all 2,951 abstentions. These are exact bounded observations for a stationary reference. The runner count includes that reference.

| Total runners | Eligible | Reciprocal baseline | Prime rule | Additional at a collision with denominator N | Additional at denominator N−1 | Still missed |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 1,586 | 218 | 1,051 | 348 | 19 | 168 |
| 8 | 5,702 | 1,177 | 3,335 | 870 | 885 | 612 |
| 9 | 26,934 | 2,429 | 9,919 | 12,926 | 1,918 | 2,171 |
| **Total** | **34,222** | **3,824** | **14,305** | **14,144** | **2,822** | **2,951** |

The reciprocal column is a subset of the prime-rule column. The three prediction columns after the baseline are disjoint. The full data include the independent success count for each rule as well. Eligible speeds were distinct positive integers with gcd one and maximum between 2N+1 and 2N+3 inclusive. Every denominator from 2 to N divided a moving speed. The protocol fixed the lineups, rule order, numerator choices and checks before scoring. The comparison only measures the chance of selecting *one* qualifying meeting interval in this specific finite set. [Protocol](PROTOCOL.md) · [Results and first examples](results.json)

## A collision points to the answer

With eight runners at speeds 0, 1, 2, 3, 5, 8, 14 and 18, runner 14 meets runner zero at time 1/7. It takes runner 14 exactly 1/112 of a time unit to move 1/8 lap away. At time 17/112 the other six moving runners are all farther away. The interval between meetings is (1/7, 1/6). The fixed prime clock and all primitive eighth-denominator starting collisions had already failed. The seventh-denominator collision identifies this interval and the exact wait.

In general, at a collision on a reduced clock of denominator at most N, every runner that is elsewhere already has at least 1/N lap of clearance. The slowest of the runners at the meeting sets the earliest possible opening time. The other speeds tell whether one of them returns too soon. That comparison is necessary and sufficient for the interval immediately after the meeting. [Derivation](METHOD.md)

For a structured 1,000-runner example, take speeds 0 through 998 and 999,000. Every denominator through 1,000 leads to a collision. At time 1/1,000 the fast runner meets zero and the others occupy ticks 1 through 998. Wait 1/999,000,000. Each of those other runners advances less than one tick, while the fast runner advances exactly one tick. The resulting time 999001/999000000 gives clearance exactly 1/1,000. This is a witness for that lineup.

## What the rules missed

The lexicographically first miss at each size still has a margin strictly above the target. The repository's exact maximum and closed-interval methods independently agree on its peak.

| Total runners | Moving speeds | Earliest global maximizing time | Maximum clearance |
|---:|---|---:|---:|
| 7 | 1, 3, 7, 11, 12, 15 | 3/13 | 3/13 |
| 8 | 1, 2, 3, 5, 7, 8, 18 | 3/13 | 2/13 |
| 9 | 1, 2, 3, 5, 8, 9, 18, 21 | 3/19 | 3/19 |

The prime rule chooses an unoccupied signed speed residue. Its direct-clock comparison on a separate bounded domain, including ten- and eleven-runner lineups, is available with a numerator-by-numerator crosscheck. Additional derivations cover the half-turn collision and a modular condition necessary for threshold-tight lineups. They are AI-assisted proof candidates for independent review. [Separate prime comparison](prime-baseline/README.md) · [Further derivations](FURTHER.md)

## Reproduction

From this directory, with Python 3.10 or later, run:

```sh
python replay.py
python audit.py
```

The replay writes the deterministic results.json and verifies each returned time by rational distances and ordered meeting lists. The audit separately constructs every possible time at which a runner first reaches 1/N in a lap. Every nonempty feasible window starts at such a time, including singleton windows. It evaluates the distances on those times and on the prime ticks, then uses exact interval endpoints to decide which specified cells contain a passing time. The two calculations agree on all counts above. The general conjecture remains open. The publication records these bounded observations and the local arguments for review.

The [follow-up on the 2,951 abstentions](remaining/RESULT.md) recovered 2,938 at other prespecified denominators and 12 more in a subsequent check at the start. The remaining nine-runner example gives a precise limit to every collision clock in that range.
