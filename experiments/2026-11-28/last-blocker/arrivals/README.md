# Which initially clear runner will arrive before the opening?

**Finding.** Let the slower runners identify a time worth inspecting. Then calculate which lap the fastest runner is on when that time arrives. This can skip arbitrarily many fast laps during which a slower runner already prevents an opening. On a frozen panel of 288 lineups the method identified the globally first opening runner and its lap 287 times. It supplied a certificate for all 287, and its certificate withheld judgment on its one incorrect raw forecast. On a separate 96-lineup test with two nearly equal fast speeds, coverage fell to 83. Adding one more recorded passage recovered none of the 13 abstentions.

## The difference in a single pair

Take an observer at zero, threshold $1/7$, and five fixed moving speeds $2,5,8,14,15$. Those five first allow $[4/49,3/28]$. Speed 14 opens this interval on lap 1. What happens if a sixth moving speed is added?

| Added speed | Its phase when speed 14 clears | First opening, checked against the whole race |
|---:|---:|---|
| 89 | $13/49$ | The added runner is already clear. Speed 14 opens on lap 1 at $4/49$. |
| 369 | $6/49$ | It is one tick short of the required $7/49$. Speed 369 opens on lap 30 at $211/2583$. |

The original rule saw identical positions at all the endpoints it inspected in both lineups. The speeds differ by 280, and 280 times each endpoint of the slow triple's components is an integer. Speed 14 blocks the observer until $4/49$. Timing the fast runner at that **interior** instant distinguishes the races. Its earlier laps no longer need to be reconstructed. The [family argument](FAMILY.md) takes this exact example further: it identifies the first opening for *every* distinct positive integer speed added to those five, including the slow exception $v=1$ and the infinite class $v\equiv35\pmod{49}$ with isolated first witnesses. This was a post-trial derivation, separately checked for all 995 admissible $v\le1000$.

## How the bounded prediction works

All experiments fix one stationary observer, integer moving speeds, common start and equality at $d=1/n$. We keep the two slow-triple components and the maximum of 12 interval advances from the previous trial. On each such component $[L,R]$ every other speed $v$ has periodic open blockages $((k-d)/v,(k+d)/v)$. Its first passage whose exit is strictly after $L$ has label $k=\lfloor vL-d\rfloor+1$. A passage starting exactly at a candidate time leaves that instant safe.

* Recording **one passage per runner** gives a small set of open intervals. Their union rules out specific times. Its first remaining point is a forecast. Strict overlaps preserve a singleton between two blockages that only touch.
* **Deferring the fastest** records one passage for each intermediate speed and leaves out the fastest while forming potential gaps. For a closed gap $[A,B]$, if the fastest is clear at $A$, predict $A$. If it is blocked, calculate its meeting index there and its exit $E$. An exit inside $[A,B]$ gives the candidate. An exit beyond $B$ discards the gap. The budget allows two gap entries per slow-triple component; the fastest runner's lap count can be arbitrarily large.
* For each intermediate speed we also know the start of its **next** unrecorded blockage by adding one period, $1/v$, to the recorded entry. Let $H$ be the earliest of these next entries. A proposed time $t\le H$ is certified, including equality. All earlier times have an explicitly known blocker, and by $t$ every potentially active intermediate passage was recorded. This argument also works for the first method with every non-core speed included in the horizon. If the horizon runs out, a raw forecast can fail. A guarded rule abstains then.

The methods use different work budgets. The calendar versions sort at most one passage per represented runner per slow-triple component and do additional scalar timing on the fastest speed. The extra-snapshot comparator rechecks the entire field once beyond the old rule. The archived three-jump rule verifies times at up to four full-field snapshots. Scores below measure exact recovery under these budgets. We did not benchmark elapsed-time or bit complexity.

## What was known before we froze the rules

The 27 previously opened joint misses were development cases. Both new versions identified all incoming blocker/lap pairs on the 24 invalid original forecasts, found 20 certified first openings, and abstained on seven. The old rule found one first, gave 24 invalid times and abstained twice. One extra full-lineup snapshot gave five firsts, 17 invalid and five abstentions. The earlier three-jump rule had abstained on all 27 by panel selection.

For the prospective trial the rule was frozen at [1132d1c6](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/1132d1c60456a6755ae733c1a3d1a87de1a5a6f2). We used that SHA to draw the inputs, committed the speed/lap and incoming-blocker forecasts at [72acf5e8](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/72acf5e8917e74341ed8cd42999d0d73089e22ed), then opened the answers at [f69fbd98](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/f69fbd98defdda483e6f3aa17a13853ea1d392fd).

## Results on the 288 prospective lineups

Each column below contains 96 lineups, 32 each with 7, 8 and 9 total runners. The ordinary group was drawn from a larger speed range without testing the original rule. The other two columns are 96 **matched pairs**, selected to give a nontrivial original prediction with the fastest initially clear. The paired lineups have the same old prediction by construction. All 288 have maximum speed above the cap of the earlier 5,120-case three-jump comparison. These are three specified populations with different difficulty.

| Rule | Ordinary firsts | Paired base firsts | Extra-lap partner firsts | Total first | Later qualifying | Invalid | Abstain |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original two-window predictor | 81 | 47 | 41 | 169 | 0 | 119 | 0 |
| One extra full-lineup snapshot | 90 | 83 | 87 | 260 | 0 | 28 | 0 |
| One passage per runner, raw | 95 | 87 | 75 | 257 | 0 | 31 | 0 |
| One passage per runner, certified only | 95 | 71 | 16 | 182 | 0 | 0 | 106 |
| Defer the fastest, raw | 95 | 96 | 96 | 287 | 0 | 1 | 0 |
| **Defer the fastest, certified only** | **95** | **96** | **96** | **287** | **0** | **0** | **1** |
| Archived three-jump rule, verified | 90 | 90 | 92 | 272 | 0 | 0 | 16 |

All three predeclared improvement comparisons held. Deferring the fastest beat the original in both paired groups and the one-passage version in the extra-lap group. It certified 15 cases beyond the archived three-jump successes and recovered all 272 of that rule's hits. The actual first instant changed between partners in 47 of the 96 pairs. Every issued time is preceded by an explicit obstruction, so a qualifying forecast must be first.

At the original method's 119 invalid times, the one-passage records identified the *whole* incoming blocker list, with laps, in 89 cases (15/15 ordinary, 46/49 base, 28/55 extra-lap). Resolving the fastest runner's lap directly at the original proposed instant gave 119/119 (15, 49, 55). This diagnostic explicitly evaluates that one runner there; the other labels come from the earlier passage records. Identifying who invalidates an old forecast and identifying who opens the eventual first window are separate outcomes. [Inputs](panel.csv) · [Frozen forecasts](predictions.csv) · [Scores, physical blockers and first windows](answers.csv)

## The sole miss and a separate test that failed to transfer

The ordinary miss had moving speeds $(2,23,24,33,40,70,126,127)$ and cutoff $1/9$. The raw forecast chose speed 33, lap 2, at $19/297$. Speed 126 was actually $2/33$ from the observer. The stored passage for 126 ended after its seventh meeting. Its eighth blockage was $(71/1134,73/1134)$ and contained the forecast. The certificate expired at the *left* end of that exact interval. Adding it retrospectively moved the predicted opening to its right end, $73/1134$, with speed 126 on lap 8. The next unrecorded entry was $22/315$, late enough to certify the correction. This observation leaves the frozen score unchanged.

We then froze a repair: when a candidate exceeds the horizon, record exactly one more passage for the runner whose unrecorded entry comes first. Compare it with the unmodified certified rule on a separate draw containing two fast speeds $v,v+j$ with $100n<v\le130n$ and $1\le j\le2n$. Their shared slow speeds were chosen without checking forecast outcomes. We predicted at least one extra certified first. [Second freeze eb6164b0](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/eb6164b0ba1efd5ecdb66511b1dd5b4c8d7a1cff) · [Sealed forecasts 184e85e1](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/184e85e160736b2c34920926c83383b905884a8b) · [Opened answers c799618a](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/c799618a5393d320b13debbc43a01c10180d21a5)

| Total runners | Cases | Original certificates | Extra passages tried | Certificates with the repair | Still abstained |
|---:|---:|---:|---:|---:|---:|
| 7 | 32 | 28 | 4 | 28 | 4 |
| 8 | 32 | 28 | 4 | 28 | 4 |
| 9 | 32 | 27 | 5 | 27 | 5 |
| **Total** | **96** | **83** | **13** | **83** | **13** |

The incremental forecast failed. In `s7-05`, the smaller speeds $(3,4,12,19)$ first allow $8/133$. The repair recorded lap 41 of speed 823. At the actual opening that runner is already on lap 49 with phase $67/133$; speed 828 is also clear with phase $107/133$. The raw original candidate is physically correct in this case. The chronological list stopped too early to certify it. This example makes a concrete question for future work: what can the two fast speeds, considered together at the smaller runners' opening, say about the earliest gap they both allow?

The [follow-up two-runner trial](pair/README.md) tests that question directly. It includes a local three-jump bound, an explicit pair attaining the bound, the first-window classification for two free speeds, and a separate three-fast-runner control.

## Reproduction, provenance and scope

The primary checker intersects complete closed safe intervals. A separately structured verifier merges open forbidden intervals on an integer scale that contains every endpoint. They agree on both ends of the first window for all 384 prospective lineups. The primary score also re-evaluates proposed instants through integer remainders. The family is a separate AI-assisted proof candidate. The general conjecture, arbitrary observers of these lineups, and publication priority are outside these results.

Past work by Bohman, Holzman and Kleitman compares gaps left by a subset with the blocking capacity of the remaining runners. This repository's October study gives the precise placement criterion for one added speed, and the November baseline already uses bounded jumps to find first witnesses. The contribution here is the frozen comparison, an input-specific first-exit classification, and the negative follow-up under a two-fast-runner distribution. [Six Lonely Runners, §2](https://doi.org/10.37236/1602) · [October placement result](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/35e426bb200f49fa742165b9e279b13d7524e0b6/experiments/runner-addition/placement/RESULTS.md) · [Prior three-jump rule](../../answer-transfer/select-interval/large-clock/METHOD.md)

From this directory, using Python 3.10 or later:

```sh
python panel.py 1132d1c60456a6755ae733c1a3d1a87de1a5a6f2 | diff - panel.csv
python forecast.py panel.csv | diff - predictions.csv
python score.py | diff - answers.csv
python stress.py draw eb6164b0ba1efd5ecdb66511b1dd5b4c8d7a1cff | diff - stress-inputs.csv
python stress.py predict stress-inputs.csv | diff - stress-predictions.csv
python stress.py check | diff - stress-answers.csv
python summary.py
python family.py
```
