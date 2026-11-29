# What transfers from a smaller race?

Research checkpoint, November 28, 2026. All runners start together on the unit circle. The calculations fix a reference runner, count it in the total and include equality. The doubling results use the specific consecutive-speed families in their respective notes. Mathematical derivations in this packet are AI-assisted proof candidates pending independent review. The exact finite experiments are OBSERVED in the domains stated. Publication priority and the universal Lonely Runner bound remain OPEN.

| Question | Result and evidence | Reproducible record |
|---|---|---|
| Which smaller answers are worth retaining? | In a family that doubles the second-fastest speed, the second-highest distinct local peak at nine becomes the highest at 1,000. Retain the times, peak heights and nearest runner labels. | [Four to 1,000](Lonely_Runner_Answers_Four_to_1000.md) |
| Does the same peak keep its rank? | On changing which speed is doubled, the predicted peak appeared in 21 of 21 eligible reserved cases, but was highest in 0 of the 11 eligible even sizes. The competing runner explains the change. | [Peak transfer test](Lonely_Runner_Peak_Transfer_Test.md) |
| What can a near miss predict? | For upper-half doublings the two-blocker formula and classification of two- and four-tick peaks have explicit arguments. The latter matched all 3,511 above-threshold peaks in 506 small lineups, counting reflected times once. | [Two blockers and four ticks](Lonely_Runner_Two_Blockers_and_Four_Ticks.md) |
| Which records reconstruct a full-race peak? | The labelled local peaks of four-runner subraces give a reconstruction criterion. Independently organized scans matched at all 547 peaks in six examples. After a runner is restored, a safe window can still contain a witness even when the smaller optimum itself fails. Window propagation passed 1,271,325 bounded cases, including scaled copies. Its general validity is open. | [How space opens](Lonely_Runner_How_Space_Opens.ipynb) · [Spacetime figure](Lonely_Runner_Spacetime.png) |
| What can a meeting schedule tell us? | Every pair of consecutive reference meetings bounds one local peak. Two suites have identical meeting times yet different maximum gaps. Meeting counts at reciprocal times recover the absolute relative speeds by Möbius inversion. Balancing adjacent meetings reached the threshold in 14,034 of 14,036 lineups. The two misses are preserved. | [Meeting schedules](Lonely_Runner_Meeting_Schedules.ipynb) |

The notebooks include code, figures and recorded output. Run all cells in Python 3 with IPython, NumPy, Matplotlib and a C++17 compiler on the path. The three Markdown notes include self-contained Python checks. Observers in the figure use a shared classical clock. All peak heights, witness tests and reported counts use exact arithmetic.

The next experiment starts with moving speeds (1,2,3,13) and (1,3,4,5,9). In each, a slower runner whose meeting is outside the interval defeats the adjacent-meeting forecast. The next question is whether that runner's time to clear can pick the correction, and what other lineups break the correction.

## Follow-up result

The [threshold correction](threshold-window/RESULT.md) resolves both saved misses. For the 256 held-out nine-runner lineups it recovers 484 additional passing intervals and names the two conflicting deadlines in each rejected interval. Both methods already found a witness in every held-out lineup. The remaining problem is to identify a qualifying interval without searching all of them.

The [speed-only selection test](select-interval/RESULT.md) finds a qualifying interval in 31,271 of 34,222 grid-obstructed lineups using the speeds alone. An independent full-period calculation also finds witnesses for all 2,951 misses. The report gives the fixed rule, exact examples, and a structured 1,000-runner witness.

The [prime-factor comparison archive](prime-comparison/README.md) preserves the three Möbius studies and the runner-transfer review, including their original frozen checks and failed forecasts.

The [earlier 18- and 19-runner findings and evidence](../RESEARCH_PACKET.md) include the moved-corner, prime-grid and two-newcomer tests. The [six family notebooks and doubling-chain arguments](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/7) are available in their original review.

The [follow-up on the missed lineups](select-interval/remaining/RESULT.md) identifies one nine-runner lineup that defeats the prime rule and every cell adjacent to a collision of denominator at most nine, including the start. Its first window opens after the meeting at 1/17.

The [larger-clock experiment](select-interval/large-clock/RESULT.md) selects the 1/17 meeting directly from the nine-runner speeds. It gives a first-witness formula for an explicit family through 1,000 runners and beyond, and compares a fixed three-jump budget on two fresh samples.
