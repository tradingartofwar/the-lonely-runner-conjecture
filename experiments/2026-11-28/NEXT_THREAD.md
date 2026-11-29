# Start here · Predict the last blocking runner and its lap

**November 28, 2026.** Continue on `research/nov28-missing-representation` in `tradingartofwar/the-lonely-runner-conjecture`. The last research result before this handoff is commit `3ef03a76a956124850f1526f2a2cf3fa247d85d6`. The branch is under review in [PR #9](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/9), based on the earlier [answer-transfer PR #8](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/8). These branch references matter when resuming from a new checkout.

Vance has given ongoing permission to write this project's research notes, code and results to the Lonely Runner repository as the work progresses.

**The agreed next question.** Given the speeds alone, can we predict *which runner will be the last one too close to the observer, and on which lap*, before the first qualifying moment? Vance's intuition was to look inside solved races for what makes room. The distinction we can now test is why one departure of a particular runner has a successor and another departure of the same runner leaves a gap.

## Start with this one known race

All runners start together on a unit circle. The observer is stationary. There are seven runners total and the moving speeds are **1, 6, 10, 14, 15, 16**. Distance at least $1/7$ qualifies, including equality. A meeting of speed $v$ is labelled $k$ when it takes place at $k/v$. The blocked interval about that meeting ends at $(7k+1)/(7v)$.

Speed 1 excludes all times before $1/7$ in the first period. From there the following exits advance the search. At each step the table names the latest exit among the runners that are too close at the listed time.

| Time checked | Blocking speed | Meeting index $k$ | Time it leaves |
|---|---:|---:|---|
| $1/7$ | 14 | 2 | $15/98$ |
| $15/98$ | 6 | 1 | $4/21$ |
| $4/21$ | 10 | 2 | $3/14$ |
| $3/14$ | 14 | 3 | $11/49$ |

The first safe window is $[11/49,27/112]$. Speed 6 is close enough to take over after the first listed departure of speed 14. Nobody takes over after its second listed departure. Speed 16 closes the window as it approaches its fourth meeting. The calibration answer is **speed 14, meeting index 3**. Simply extending the jump search recovers this answer. The research question is what feature of the input speeds lets us predict it.

## Run the comparison in this order

1. Develop a candidate rule using the calibration race above. Write down the readout from the input speeds, permitted operations, search budget, tie handling and abstention condition. An unrestricted scan over all threshold exits would provide the answer key. The experiment asks what can be inferred with less information or search.
2. Freeze the rule in Git. Apply it to the [27 inputs with answers withheld](missing-representations/handoff-test/last-blocker-inputs.csv). Commit one predicted $(v,k)$ or an abstention per case before computing exact answers for comparison. For a predicted pair the proposed time is $(nk+1)/(nv)$, where $n$ counts the stationary observer. Keep any proposed revision for a separately identified run.
3. Score against the first left endpoint returned by `lonely_runner.checker.feasible_intervals(moving_speeds, Fraction(1,n))`. Check distances to every runner at the predicted time. A pair is correct if its exit is exactly the earliest qualifying time. If several exits tie at that instant, accept any of the tied pairs. Report exact first exits, later qualifying predictions, invalid predictions, and abstentions separately. Preserve at least one informative miss if there is one.

**Where the 27 came from.** The preceding study selected 128 races at each of 7, 8 and 9 total runners. The three-jump rule found 346 first witnesses. The handoff graph at $Q=420$ certified existence in 97 races, including 10 missed by the jumps. Both methods abstained on 28 races, split 7, 10 and 11 by runner count. We removed the seven-runner calibration case `n7-r026`. The CSV contains the other **6 + 10 + 11 = 27**. IDs give the runner count and one-based row in the original deterministic sample. Each row contains only its ID, total runner count and sorted moving speeds.

**Prior exposure matters.** All 27 were checked for feasibility during the preceding experiment. The old output also printed the first endpoint for `n8-r013` and `n9-r003`. Those two stay in the agreed comparison, with their scores identified separately. Defer opening the old detailed output or regenerating reference windows until the predictions are recorded. This is a test with answers withheld from the predictor on an existing panel. A later fresh panel would test generalization beyond it.

## What the thread preserved

| Line of inquiry | What to carry forward | Record |
|---|---|---|
| Multiplicative structure and primes | Smaller Mertens sums explained a particular imbalance. Overlap and competition for partners limited the transfer. The Riemann hypothesis estimate remains open. | [Prime-factor and Möbius archive](answer-transfer/prime-comparison/README.md) |
| Solved races and space over time | Smaller peaks can change rank as runners are added. The shared-time diagram, the meeting notebooks, and the failed forecasts record when a smaller witness or window survives. The spacetime picture uses a common classical clock. Relativity and quantum mechanics were exploratory prompts. | [Four to 1,000, notebooks and corrections](answer-transfer/README.md) · [Spacetime figure](answer-transfer/Lonely_Runner_Spacetime.png) |
| Earlier restricted families | The 18- and 19-runner arguments, two-clock construction, modular tests, diameter bounds and exact controls have their own evidence packet. | [Findings and evidence](RESEARCH_PACKET.md) · [Earlier six notebooks](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/7) |
| Selecting the first window | The nine-runner exception with moving speeds $2,8,9,17,18,19,20,21$ led to a prediction of the $1/17$ meeting and the first witness $10/153$. It is a different race from today's seven-runner calibration. | [Larger-clock test and prior baseline](answer-transfer/select-interval/large-clock/RESULT.md) |
| What a representation loses | In physical races even all labelled pair counts, and in another example all triple counts, can agree while the existence of a qualifying time on a specified clock differs. Empty positions, shared laps, signed subset sums and combining smaller races each have exact controls and limits. | [Representations and replays](missing-representations/README.md) · [Representation Science case study](https://github.com/tradingartofwar/representation-science/blob/main/labs/lonely-runner/2026-11-28-what-the-record-preserves.md) |
| How a gap can scale | Deleting one speed from the specified consecutive family gives 4 safe components in a nine-runner example and 996 in a thousand-runner example. A different result certifies at least 998 observer roles for 1,000 speeds distinct modulo 1999. The latter allows different times for different observers. | [Winding and deletion](missing-representations/winding.md) · [Empty-position argument](missing-representations/roles.md) |
| What a smaller race actually guarantees | A runner that cannot both receive and pass a blocking handoff at any one of its meetings can be deleted when deciding existence at the same threshold. In 64 of the graph's 97 successes, smaller groups provided certificates while the graph still contained cycles. | [Handoff and speed-deletion result](missing-representations/handoff-test/README.md) |

The finite checks have the scopes given in their records. The mathematical derivations are AI-assisted proof candidates awaiting independent review. The universal Lonely Runner Conjecture remains open. At this checkpoint the next prediction rule and its 27 predictions are still to be written.
