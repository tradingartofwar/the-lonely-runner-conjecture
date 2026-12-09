# Forecasting the runner and the lap that open the first window

**Result.** On the 27 saved lineups the frozen rule found one first exit, gave 24 invalid predictions and abstained twice. Every invalid prediction had exactly one blocker. In all 24 cases that runner was clear at the start of the projected interval. For these selected cases, failing to see the next arrival was the dominant error.

## What the seven-runner case taught the rule

All runners start together. Take the observer at zero, positive integer moving speeds, and the inclusive threshold $d=1/n$ for the original runner count. Keep only the three slowest speeds when forming the first two candidate intervals. For the calibration those speeds are 1, 6 and 10. Removing the other speeds at this stage leaves the threshold at 1/7.

| What the three slow runners allow | What the remaining runners do | Forecast decision |
|---|---|---|
| Exactly $1/7$ | Speed 14 is blocked on lap 2, until $15/98$ | Discard the singleton |
| $[3/14,2/7]$ | Only 14 is blocked at the left end, now on lap 3 | Predict $(14,3)$ at $11/49$ |

Verification puts the actual first window at $[11/49,27/112]$. The two appearances of 14 have different implications because their exits fall differently relative to the windows left by the three slow speeds.

In general let $[L,R]$ be an inspected component. Each runner blocked at $L$ remains blocked until its next exit. The latest such exit $E$ gives a lower bound on the time of any witness in that component. If $E>R$, discard the whole component. Otherwise predict $E$, with the smallest speed breaking a tie. If all runners are clear at $L$, predict the smallest speed whose exit opens there. We look at most twice and allow at most 12 individual lap advances in the slow triple. We deliberately do not look at $E$ before issuing the prediction. Every earlier time has been ruled out whenever a forecast is issued, so a qualifying forecast from this rule must be first. The zero in the “later” column follows from this construction.

## Frozen record and exposure

The researcher proposing the rule saw only the seven-runner calibration and did not have the 27 inputs. The design choice to omit the final successor check was made before reading those inputs. The challenger used separate constructed examples and did not revise the rule. No historical exact panel output was consulted while freezing or recording the forecasts. Feasibility of these 27 lineups was known from an earlier study. Two exact endpoints had also been printed in that study. The other 25 form the less-exposed subgroup. All 27 are previous joint misses of the three-jump and handoff-graph methods. These counts cannot estimate accuracy on ordinary draws.

| Stage | Immutable record |
|---|---|
| Starting handoff | [188ad16b](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/188ad16bec01eb00ddb2b80bfc0434696b4b674c) |
| Rule, budgets, proposed test and falsifier | [32119429](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/32119429f027563728a259b291f56d49c6608758) |
| 27 forecasts, including abstentions | [daf52ca0](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/daf52ca04172807d56e8103794b35f2e44e7d74d) |
| Opened answers, physical distances and tie scoring | [9b1b40ad](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/9b1b40addccbaa1f9b95fec5c7f64ebd293f6f2b) |

| Total runners | Inputs | Exact first | Later qualifying | Invalid | Abstained |
|---:|---:|---:|---:|---:|---:|
| 7 | 6 | 1 | 0 | 5 | 0 |
| 8 | 10 | 0 | 0 | 10 | 0 |
| 9 | 11 | 0 | 0 | 9 | 2 |
| **All** | **27** | **1** | **0** | **24** | **2** |

The sole success, `n7-r103`, was speed 15 on lap 3, at $22/105$. Its window ended at $27/119$. The two previously printed cases both missed. In `n8-r013` we chose speed 18 on lap 3 at $25/144$. Speed 11 was only $13/144$ away. Speed 18 actually opened the first window one lap later at $11/48$. In `n9-r003` we chose $(21,3)$ at $4/27$. Speed 20 was only $1/27$ away. The actual pair was $(18,3)$ at $14/81$. The remaining 25 therefore gave one first, zero later, 22 invalid and two abstentions. All 27 actual openings had one outgoing runner. The comparison would have accepted any outgoing runner tied at the earliest time.

In `n7-r029`, the missed arrival is visible even in the input snapshot if its direction is retained. At $1/7$, speed 6 sits at phase $6/7$, exactly at the threshold and moving toward zero. By the predicted exit of speed 7 at $8/49$, speed 6 is only $1/49$ away. The actual first exit is speed 6, lap 2, at $5/14$. Simply recording “clear” erased which way that runner was crossing.

## The challenger's two indistinguishable records

Compare $(0,2,3,10,13,18,22)$ with $(0,2,3,10,13,18,92)$. These are different speed lists with identical positions for corresponding runners at **all four** endpoints of the first two slow-core intervals. The changed speeds differ by 70 and 70 times each endpoint is an integer.

| Slow-core component | Only blocker at its start | Decision shared by both lineups |
|---|---:|---|
| $[1/14,3/35]$ | 13 | Its exit at $8/91$ exceeds the right endpoint |
| $[4/35,13/70]$ | 18 | Predict lap 2 exit at $5/42$ |

With speed 22, the true first window is $[5/42,10/77]$. With speed 92, it is $[39/322,83/644]$ and speed 92 opens it on lap 11. At the forecast $5/42$ the two substituted runners have clearances $8/21$ and $1/21$. Speed 92 crosses an open blocked interval $(19/161,39/322)$ within the second projected window. Exact positions at its endpoints do not record the extra turn through the observer. The original speed input does contain that information. A separate verifier reconstructed both first windows by merging open forbidden intervals on an integer grid containing every boundary.

[Complete scored ledger, with the exact first window, pairs and all forecast distances](answers.csv) · [Independent verifier](independent.py) · [Representation findings and replay commands](README.md)
