# What relationship do the runners represent?

For a chosen observer, each other runner rules out certain times and allows the rest. All of them must allow **the same instant**. What a runner is doing when we look tells us only part of that relationship. We also need to know when it will rule time out again, and when it will give time back.

**Looking at it this way, we knew to try the interval after all twelve initially clear runners had passed the observer once, because their latest return to safety came before their next approach, with room for the slowest blocker to leave.**

## One lineup, seen two ways

Take the stationary observer and the 15 positive speeds obtained by adding nonempty subsets of the four weights $(60,63,449,644)$. Every speed is distinct. The threshold is $1/16$. Start the inquiry at $1/3$ of a time unit after the common start. Write $h$ for additional time.

| What happens | On the track | On the common clock |
|---|---|---|
| At $1/3$ | Three movers are on the observer. Eight sit at $2/3$ of a lap and four at $1/3$. | The three colliders include speed 60. It needs $h=1/960$ to clear. That rules out every earlier offset. |
| First loss of clearance | Speed 767 reaches the edge of the forbidden arc at $h=1/2832$, then enters. | The interval in which the twelve stay continuously clear has ended. We can still calculate when the **last** of the twelve will return. |
| After the twelve have passed | Speed 449 is the last of them to return to safety, at $h=19/21552$. Speed 60 is still too close. | The next of the twelve to enter danger will be 1216, at $h=77/58368$. The slowest collider's exit lies strictly between those events. |
| At $1/3+1/960=107/320$ | Speed 60 is exactly $1/16$ from the observer and the other fourteen are clear. | The first common window **after this anchor** is $[107/320,6511/19456]$. The right endpoint also qualifies. |

![Track positions at one third, beside a timeline of all fifteen exclusions and their common opening.](return.svg)

The track shows who is beside whom. The clock shows that twelve departures from safety can be followed by twelve returns before the observer needs anybody to be clear. Grouping runners by their position at $1/3$ lets us get the interval from six speeds, the slowest and fastest in each group. That grouping makes individual positions, the order of people on the track and clearances for other observers harder to recover. We retained the full lineup for the physical check.

The time $107/320$ was known at the outset. The argument reconstructs a decision someone could have made from the weights and the anchor, before knowing that time. Its prospective test was on different inputs.

## What happened on new inputs

Before drawing either lineup we fixed the anchor, the lap occupied by each group, the algorithm, both draw recipes and the failure condition. The seed came from the subsequent Git commit containing the 27 speed-and-lap forecasts. We expected the structured draw to have a common return interval. An empty interval or a failed physical endpoint would defeat that prediction. The control used a different recipe without matching the calibration's speed ratios. Neither drawn tuple occurred among 330,707 distinct weight tuples in the pinned archive replay. [Frozen design](FREEZE.md)

| Four weights | Return prediction | Exact first window after $1/3$ |
|---|---|---|
| $(60,63,449,644)$, known | Opens at $107/320$, closes at $6511/19456$ | Same bounds |
| $(117,126,833,1172)$, fresh structured draw | Opens at $625/1872$, closes at $12015/35968$ | Same bounds. Speed 117 opens on lap 39. Speed 2248 closes. |
| $(39,97,225,460)$, fresh control | Abstain. The assigned intervals have no common time. | $[3681/10960,4415/13136]$. At the opening even runners that started at the same phase occupy different laps relative to the anchor. |

There is also a case where the calculation changes which instant we would try. With weights $(3,6,17,29)$, the slowest collider, speed 3, clears at $1/3+1/48$. Speed 17 is then only $1/48$ away. Its return at $97/272$ gives the first post-anchor witness, and speed 55 closes the window at $29/80$. This was a constructed comparison, outside the prospective score. It distinguishes asking “Does the slowest collider's exit work?” from asking “When will the last of these groups return?” at the same forward anchor. A different anchor might also work.

An exact calculation for the whole family $(m,m+3,7m+2,10m+2)$ gives speed $m$, lap $m/3$, as the opener after $1/3$, for every multiple of three $m\ge6$. These are primitive lineups with 16 runners and unbounded speeds. The claim concerns that observer and that anchor. [Calculation, scope and counterexample](REENTRY.md)

## What a faithful change of representation owes us

For velocities $s_i$ and observer $i$, the relationship is

$$\text{for each }i\quad\text{there is a }t_i\ge0\quad\text{such that for every }j\ne i,\quad \|(s_j-s_i)t_i\|\ge1/n.$$

Here $\|x\|$ is distance to the nearest integer. The fractional part of the relative displacement gives the position on the unit circle. Taking the nearer integer gives the shorter arc, including a runner just behind the observer. Mapping a qualifying clock instant back to track positions is simply $x_j=s_jt_i\pmod 1$. Each observer may have its own instant. Every opponent must be clear at that observer's one instant, and equality qualifies even if it lasts zero time.

We can change track size with units, shift the common origin, rotate the picture, reverse orientation or add the same velocity to everybody. Positive scaling of all velocities changes the time unit. We can make one runner stationary by subtracting its speed from all the others. For that observer only, taking absolute relative speeds preserves every distance. Opponents with equal magnitudes can share one distance constraint, but still count separately in $n$. Independent clocks or freely chosen starting positions would change the problem. The statement applies to real speeds. The period-one calculations, integer lap labels and modular grouping in these experiments use integer speeds. Rational speeds can be scaled with an explicit time conversion.

A representation sufficient for deciding existence may discard the identity of the opener or the order of events. The last-blocker experiment additionally requires a common time origin, the forward order of instants, a map to the runner labels and their meeting indices. Here lap $k$ means the meeting at $k/v$ from the common start, followed by the exit at $(k+1/n)/v$. Lap labels in the re-entry calculation are counted locally from $1/3$ until translated back.

## What three researchers noticed independently

Three researchers received the problem statement and the same open question in separate conversations, without a list of representations or access to each other's answers. Two chose neighboring gaps. The overlap in their answers is part of the record.

| Researcher's completion of “What I think we are really studying is …” | Small example | What stood out first |
|---|---|---|
| “… how several periodic exclusions, all driven by one clock, can cover nearly every instant while leaving a moment when a chosen runner is safe.” | Speeds $(1,2,3,4)$, watch 1. At $t=1/4$ its three distances are $1/4,1/2,1/4$. | Speed 2 blocks just before and speed 4 just after. Their handoff leaves one instant. |
| “… how the empty arcs immediately ahead of and behind each moving point grow and shrink together.” | For $(0,1,3)$ at $t=1/6$, speed 3 has neighboring gaps $1/3$ and $1/2$. At $1/3$, speeds 0 and 3 coincide and leave gaps $1/3$ and $2/3$ around speed 1. | A collision elsewhere can make room for the observer. |
| “… the largest empty arc a moving runner can keep centered on itself.” | Follow speed 1 in $(0,1,3)$. Its clearance is $\min(\|t\|,\|2t\|)$, which on $[0,1/2]$ rises as $t$ to $1/3$, then falls as $1-2t$. Reflection gives the other half. | At its best moment both opponents coincide on one side. A maximum can look quite asymmetric on the track. |

We used periodic exclusions for the experiment because they offered a falsifiable decision about when to resume looking. The spatial interpretations expose different information. In particular, for one instant both adjacent gaps suffice to read a runner's clearance, whereas predicting which people will be its neighbors at a later instant requires their motion.

## A second assumption encouraged by the race picture

For speeds $0,1,\ldots,15$, the stationary observer's clearance implies all 16 positions are mutually separated by $1/16$, because every nonzero speed difference has magnitude 1 through 15. They must fill a regular 16-gon. Thus $t=a/16$ with $a$ coprime to 16, yielding exactly eight isolated instants per period. Duration erases them.

A different mistake is to look for **one photograph in which everyone is lonely**. Consider $(0,1,2,4)$. Speeds 0, 1, 2 and 4 have respective witnesses $1/3,1/2,1/3,1/6$. Their minimum distances there are $1/3,1/2,1/3,1/3$, all strictly greater than $1/4$. Those witnesses even persist on short intervals. Yet no photograph can show all four lonely. Four circular gaps of at least $1/4$ would have to be four quarters. With speed 0 at zero, speed 1 must then occupy a quarter mark, which forces $4t$ to be an integer and puts speed 4 back on top of speed 0. The error is exchanging “for each runner, choose a time” for “choose a time for every runner.” It persists even when every individual witness has positive duration.

## What the last-blocker trial contributes

The forecast derived from the seven-runner example kept two windows for the three slowest runners. On the 27 saved lineups it found **one exact first opening, zero later qualifying times, 24 invalid times and two abstentions**. All 24 invalid forecasts missed one runner that had been clear at the inspected start. The challenger found two lineups giving identical wrapped positions at all four inspected endpoints and different first openings. Their difference is an extra turn inside one interval. [All scores, the seven-runner derivation and the challenger](FORECAST.md) · [27-row ledger](answers.csv)

The [next frozen trial](arrivals/README.md) follows the missed runner's next passage and tests it on fresh lineups. It includes the one prediction the new rule could not certify and a separate two-fast-runner stress test.

## What was already known

Bohman, Holzman and Kleitman used subsets of speeds, open blocking intervals, closed gaps and ordered threshold crossings in their six-runner argument. Perarnau and Serra describe the spatial picture through isolation in a graph of moving arcs. The team's interpretations have clear antecedents. [Six Lonely Runners, 2001, §2, Lemma 4 and Corollary 5](https://doi.org/10.37236/1602) · [Correlation Among Runners, 2016, §3, Observation 17](https://doi.org/10.37236/5123)

This repository had already taken extrema on assigned laps to recover a whole window, and the Observatory had already recovered $107/320$ by testing residue-class membership at a proposed instant. Here we measured a particular three-speed forecast, tested a specified forward return interval on fresh inputs, and recorded lineups that distinguish the answers each summary can supply. The interval principle and the known instant have prior records. [Two speed bands](../answer-transfer/select-interval/large-clock/FAMILY.md) · [Archived membership test](../evidence/pinned-source/observatory/escape_trial/reentry_membership.py) · [Physical endpoint diagnostic](../evidence/pinned-source/observatory/escape_trial/continuation.py)

**Evidence.** The panel and the controls are finite exact computations. A separately written verifier merges *open forbidden intervals* and evaluates individual modular distances. The main checker intersects *closed allowed intervals*. Their answers agree. The family argument is an AI-assisted proof candidate awaiting independent mathematical review. The failed forecast and the control abstention limit what we can infer about arbitrary lineups.

## Replay from the repository root

```sh
D=experiments/2026-11-28/last-blocker
python "$D/predict.py" "$D/../missing-representations/handoff-test/last-blocker-inputs.csv" | diff - "$D/predictions.csv"
python "$D/score.py" | diff - "$D/answers.csv"
python "$D/independent.py"
python "$D/reentry.py"
python "$D/check_prior.py"
python -m unittest discover -s tests
```
