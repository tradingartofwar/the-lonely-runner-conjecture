# The first opening shared by two fast runners

**Looking at it this way, we knew to inspect both fast runners when the slower runners first left room, because a fast runner can complete many laps while one slower blockage already rules out every instant.** From that opening, two fast runners need at most three jumps to find their first joint clearance, whatever their previous lap counts. For comparable speeds, two jumps suffice. A separate condition certifies that the middle-speed runners are still clear.

On 192 fresh common-start lineups with two fast runners, this found the globally first opening, its runner and its lap in **192/192**. The preceding certified rule found 161/192. On a separate 96-case group with **three** fast runners it returned **85/96**, the same as its predecessor. Both exact verifiers agreed on the first windows in all 288 races. The rate is a finite result on these distributions. The pair-only bound and the restricted seven-runner family below are AI-assisted proof candidates.

## What the missing handoff looks like

In the fresh eight-runner case $(0,3,7,8,17,23,818,834)$, the fixed cutoff is $1/8$. The five slower moving speeds first allow the interval $[9/184,7/136]$. Either fast runner could already have completed dozens of laps by that opening. Here is what actually matters.

| Instant | Speed 818's clearance | Speed 834's clearance | Consequence |
|---|---:|---:|---|
| $9/184$ | $1/92$ | $19/92$ | Only 818 blocks. Move to its lap-40 exit. |
| $321/6544$ | $1/8$ | $295/3272$ | 818 has cleared. Speed 834 is now too close on lap 41. |
| $329/6672$ | $1121/3336$ | $1/8$ | The first opening. Speed 834 is exactly at threshold. |

The full physical window ends at $327/6544$. The prior certified rule and a control stopping after one paired jump both abstained here. The second jump was dictated by the runner that had been clear at the first instant. [Predictions](predictions.csv) · [Exact first windows and outgoing laps](answers.csv)

## Why three exits are enough

Fix cutoff $d=1/n$ with $n\ge4$, speeds $0<u<v$, and an externally supplied closed time interval $[A,B]$. The two runners' blocked intervals about successive meetings are open. For a speed $w$ each has length $2d/w$, and the closed safe gap to the next one has length $(1-2d)/w$. At a time $t$ when there are active blockers, jump to the latest exit of those blockers. Every intervening instant is physically ruled out by the runner with that exit. If the exit exceeds $B$, the entire remaining interval is covered. At an exact threshold the runner is clear.

Since $2d/v\le(1-2d)/u$, one fast blockage cannot bridge the entire safe gap between two slow blockages. For a connected component of the pair's blocked set to contain two slow blockages it would have to cover that closed gap using the fast runner alone. That would require one of its disjoint open blockages to cover the gap, which the length inequality forbids. Thus each connected component contains at most one slow blockage.

If the anchor lies in a fast blockage, its exit either clears the pair or lies inside the unique slow blockage. From the slow blockage's exit, at most one more fast blockage can be active; at that fast exit a further slow blockage would contradict the component argument. Starting with the slow runner or with both blocked takes no more steps. This proves the **three-jump** bound. If $2v\le(n-2)u$, then $2d/u\le(1-2d)/v$ as well. Each component contains at most one blockage of each speed and **two jumps** suffice. Equality in either length comparison is allowed because a touching point of two open blockages is available. This proof concerns two constraints on a given interval. Other runners determine whether that interval can be used in the whole race.

A corresponding local time and lap can be calculated in rational arithmetic using the first blocked interval of speed $w$ with exit after $t$. Its lap is $k=\lfloor wt-d\rfloor+1$ and its interval is $((k-d)/w,(k+d)/w)$. The [pair-only audit](audit.py) compared the bounded procedure at 59,419 exact threshold events and midpoints over all pairs $1\le u<v\le18$ at five cutoffs. It preserved isolated equality and reproduced all direct interval answers. The three-jump allowance was genuinely used.

![Two rows of overlapping blocked intervals show speed 72, then speed 22, then speed 72 again before the first shared opening.](three-exits.svg)

In the illustrated seven-runner race the four fixed speeds are $2,5,8,14$ and the added pair is $(22,72)$. The first fixed window opens at $4/49$. The outgoing labels are $(72,6)$, then $(22,2)$, then $(72,7)$. The first full witness is $25/252$. This demonstrates sharpness in an actual race for the latest-active-exit procedure. [Every step and its clearance](FAMILY.md#a-case-needing-all-three-jumps)

## Whole-lineup test

The operator only inspected the first two components for the three slowest speeds and up to two candidate gaps per component, with the previous limit of 12 core lap advances. Each intermediate speed supplied its first relevant open blockage. Its next unrecorded entry gives a time beyond which this partial record may omit a blocker. A pair answer at or before the earliest such entry is certified. A later proposal triggers abstention. Earlier discarded times have known physical blockers. The winner can be a slow, intermediate or fast speed; all tied outgoing runners qualify. The verifier also accepts a first component consisting of one point.

We used all 96 cases from the previous two-fast stress test for development. The previous rule returned 83 firsts. Solving the pair at the slower opening recovered **all 13 abstentions**, giving 96 firsts. A one-jump pair control scored 93. The new panel and outgoing predictions were generated and committed before opening the answers. The near and wide groups are matched by all speeds except the fastest, so the 192 observations represent 96 pairs. No outcome-based selection was used. All methods return certified forecasts or abstain.

| Fresh group | Total runners | Cases | Previous one-fast rule | Pair with one jump | Bounded pair rule |
|---|---:|---:|---:|---:|---:|
| Near speeds | 7 | 32 | 27 | 29 | 32 |
| Near speeds | 8 | 32 | 30 | 28 | 32 |
| Near speeds | 9 | 32 | 23 | 29 | 32 |
| **Near total** | | **96** | **80** | **86** | **96** |
| Wide ratio | 7 | 32 | 27 | 31 | 32 |
| Wide ratio | 8 | 32 | 30 | 31 | 32 |
| Wide ratio | 9 | 32 | 24 | 31 | 32 |
| **Wide total** | | **96** | **81** | **93** | **96** |
| Three fast | 7 | 32 | 32 | 32 | 32 |
| Three fast | 8 | 32 | 28 | 28 | 28 |
| Three fast | 9 | 32 | 25 | 25 | 25 |
| **Three-fast total** | | **96** | **85** | **85** | **85** |

The bounded pair recovered 31 additional firsts across the primary groups. The one-jump pair control abstained in 13 primary cases where the full pair succeeded. All 277 full forecasts across the three groups were exact first exits; 11 abstained, zero invalid, zero later. No main-panel lineup needed a third jump. The sharp example and the local bounded audit establish a different claim from the panel counts.

The near and wide distributions have a second-fastest speed in $(100n,130n]$ and slower speeds at most $3n$. The last speed is slightly faster in the near group and between four and nine times that second-fastest speed in the wide group. The separate boundary group has three successive large speeds. The test used the commit SHA as the random seed, enforced disjointness from the preceding 288-case and 96-case panels, and kept the full draw including abstentions. [Freeze 7fcab4ce](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/7fcab4cefbd73fb0d6fad89ba9cf2065295c032c) · [Sealed forecasts 278ccaec](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/278ccaec19ead2ed12dbd22e2f651e2b0d9a846f) · [Opened answers 0c08dd23](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/0c08dd23239014a3ea7e12a8effa8dfd66476511)

## The third runner and the next decision

Every one of the 11 abstentions arose because an intermediate runner could return before the proposed time. In `third-8-13` the moving speeds are $3,10,18,24,805,821,828$. The candidate $3/64$ is already safe for speeds 821 and 828, with distances $31/64$ and $3/16$. Speed 805's next unrecorded entry is $279/6440$, earlier than $3/64$. The rule therefore abstained. The exact window opens at $3/64$ with speed 24, lap 1. It was the incomplete record of speed 805 that kept us from certifying this correct candidate. The remaining research question is whether three recurring fast constraints admit a comparably small, provable bound when evaluated together at a slower opening. Success on these two-runner groups gives no three-runner bound.

## A classification with two free speeds

For the four-speed group $2,5,8,14$, we can now select the first useful fixed window for **every pair of distinct positive integer additions**. Apart from speed 1 and fifteen listed pairs, it is the first fixed window. Speed 1 always forces a later window and the pair $(1,6)$ requires the third. A width inequality reduces the unbounded question to 213 exact pairs, and a whole-lineup crosscheck covers all 2,850 admissible pairs up to 80. This is a post-trial restricted-family proof candidate. [Classification, boundary cases and verification](FAMILY.md)

Bohman, Holzman and Kleitman's six-runner proof already used the fact that a faster blockage cannot bridge two slower blockages. This repository also has a specialized oracle for synchronized fast opponents and a contact criterion for one added speed. The research here applies that geometry to a bounded *earliest-exit* readout for arbitrary positive pairs in a supplied gap, tests it prospectively, and gives an explicit two-variable family. No claim of priority is made. [Six Lonely Runners, §2, Lemma 4 and Corollary 5](https://doi.org/10.37236/1602) · [Synchronized-pair oracle](../../../answer-transfer/select-interval/large-clock/two-synchronized/PROTOCOL.md) · [Previous runner-addition work](../FAMILY.md)

## Reproduction

From this directory in the repository, with Python 3.10 or later:

```sh
python sample.py 7fcab4cefbd73fb0d6fad89ba9cf2065295c032c | diff - panel.csv
python rule.py panel.csv | diff - predictions.csv
python verify.py | diff - answers.csv
python summary.py
python audit.py
python family.py
python draw.py
```

The main exact checker intersects closed allowed intervals. The independent computation merges open forbidden intervals. In the fresh-panel verifier, each opening and closing endpoint is also checked directly against every speed with integer remainders. Inputs, component caps, tie rules and failure conditions are recorded in the [frozen design](FREEZE.md).

The [three-runner follow-up](../triple/README.md) recovers the eleven former abstentions and gives a sharp bound on the number of jumps, including the cutoff at which a uniform bound fails.
