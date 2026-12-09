# Five fast runners: what has to happen between the two ends of a lap

**Looking at it this way, we knew to check when a runner had to leave the observer, because being close at both ends still left time uncovered in the middle.** At clearance $1/10$, four faster runners can keep zero blocked throughout one safe interval of a fifth, slower runner. They cannot cover that runner's very next safe interval as well. Which fast runner guards the ends can change from one lap to the next.

## A race where both endpoint pictures look blocked

Use speeds $(0,1,2,4,5,324,325,338,410,479)$ and watch zero. Here “lap 104” denotes the safe interval following speed 324's meeting numbered 104. The four slower-moving opponents stay clear across both intervals shown.

| Speed 324's safe interval | Who blocks at the two endpoints? | What happens inside? |
|---|---|---|
| Lap 104, from $347/1080$ through $1049/3240$ | 479 at both ends | The order 479, 410, 338, 325, 479 covers every instant. |
| Lap 105, from $1051/3240$ through $353/1080$ | 410 at both ends | A full opening starts at $1331/4100$. Speed 410 leaves on lap 133 at exactly $1/10$. The opening lasts through $1099/3380$. |

![Two successive slow gaps. Both endpoints are blocked on both laps, but the second lap contains clear intervals.](two-laps.svg)

Now change **479 to 478**. Speed 324's entire first displayed interval had been blocked. Its left endpoint $347/1080$ now qualifies immediately. Both races still have the same global first window, $[341/3380,329/3250]$, the same full-period peak, $89/331$, and the same earliest maximizing time, $211/662$. This edit isolates the effect of changing a local handoff while holding those two global measurements fixed. [Exact examples and observer margins](examples.csv)

A separate race, $(0,1,2,3,4,167,169,170,244,357)$, refuted our frozen prediction that the fastest runner would always have to cover both ends. Speed **244** guards both ends here. The six handoffs are 244, 357, 170, 169, 357, 244. The faster runner has a different essential job in the middle.

## What the handoff order predicts

The finite calculation started with 1,805 possible orders. At $1/10$ exactly **16** can cover a whole slow safe interval. We produced a common-start integer-speed example for every one. At $1/11$ none can. The fastest two runners always supply the endpoints at $1/10$. Either can supply both, or they can supply one each.

Two successive bridges would require one of $16^2=256$ ordered pairs. Keeping the same four speed ratios on both laps leaves **80** pairs. Checking the named runners against a shared clock at all four endpoints leaves **eight candidates**. In all eight, the second-fastest runner has the same job on both laps. The little time left over after the other passages are accounted for gives that runner a narrow window in which to exit. Its actual exit shifts farther from one lap to the next than the entire width of that window. This rules out all eight, including changes of order. A separate solver working directly with physical open intervals agrees. [Proof, inequalities and independent checks](PROOF.md)

**Sharp search bound, awaiting independent mathematical review.** Five local constraints need at most **31 jumps** to the latest exit of a currently blocking runner at any cutoff at or below $1/10$. A ten-runner race uses all 31 at its actual first opening, although its observer later gets almost twice the required clearance. At $1/9$ a family with best clearance $1/2$ takes arbitrarily many jumps. The largest checked example used 506. The [construction](sharp.py) also explains how to manufacture long tests for any larger group: take two synchronized copies of a verified smaller pattern, put one slower blockage exactly between them, then make a final runner cover the otherwise clear junctions. This gives verified examples needing 63 jumps for six local runners and 127 for seven. The [six-speed follow-up](../six/README.md) now gives a matching 63-jump upper bound at $1/12$. The seven-speed upper bound remains open.

## Check on fresh lineups

All 192 forecasts were recorded before scoring. The near-speed and ordinary arms were sampled separately, without looking at their outcomes. A hit means the fixed-budget rule got the global first time, its outgoing runner, and the meeting index for observer zero. Each row covers 32 fresh races.

| Draw | Total runners | Previous four-fast search | Five fast, one jump | Five fast, up to 31 jumps |
|---|---:|---:|---:|---:|
| Five nearby fast speeds | 10 | 28 | 19 | 32 |
| | 11 | 25 | 23 | 32 |
| | 12 | 28 | 25 | 32 |
| Ordinary | 10 | 32 | 30 | 32 |
| | 11 | 31 | 28 | 32 |
| | 12 | 32 | 26 | 32 |

The new rule gained 15 firsts in the nearby-speed group and one in ordinary draws, scoring **192/192** against **176/192** for the previous rule and **151/192** for one jump. All 16 recovered observers had more than 2.5 times the required clearance. No fresh lineup used more than four jumps inside one gap. The deliberately constructed 31-jump example tests a different part of the claim. Both verification methods agreed on every first window, and each search result is paired with the exact full-period maximum in the [fresh ledger](answers.csv).

[Structural predictions frozen](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/91fb004033a939aaef6239cdd9834d0dc1319f4f) · [Trial frozen](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/c25808c0575030e27b2ebd843acabf72e7209d59) · [Inputs and sealed predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/24e9d0ebf9e7a932947d24d29492e46c29e5d72a) · [Opened answers](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/066351b33210ec75bff681bd6f4da47b3c601064)

## Where to resume

At $1/12$ with six local constraints, the construction already forces 63 jumps. Test whether five faster runners can cover two successive safe intervals of the slowest. Generating the orders mechanically gives 3,263,441 candidates before length tests. Start by rejecting impossible prefixes with the repeated-passage inequalities. For survivors, keep release-time windows as well as endpoint phases, and actively seek a two-lap counterexample. A 63-jump lower example by itself gives no upper bound.

## Reproduction

Use Python 3.10 or later from this directory. Only the independent phase query needs Z3 (executable or shared library). The primary inequalities, witness checks, and full-period scores use rational or integer arithmetic.

```sh
python orders.py
python endpoint_pairs.py
python phase.py
python examples.py | diff - examples.csv
python sharp.py
python threshold.py
python trial.py draw c25808c0575030e27b2ebd843acabf72e7209d59 | diff - panel.csv
python trial.py predict | diff - predictions.csv
python score_trial.py | diff - answers.csv
python draw.py
```
