# Two blocked laps, followed by a forced opening

The relationship is the overlap between open intervals of time. A runner can keep the observer blocked only until its own exit. To cover two safe intervals of a slower runner, the same five physical clocks must supply both sequences of handoffs. Seeing which sequences can follow each other changed where we looked for an opening.

**Looking at it this way, we knew to try the third interval, because none of the four handoff orders that can start two covered intervals can immediately follow any of those four orders.** This is a computer-assisted result for six local opponents at clearance $1/12$. A second, order-free calculation checks the decisive three-interval exclusions. Independent mathematical review is pending.

## One race, seen both ways

Watch zero with guards $1,3,5,7,9$ and local speeds $414291,414361,414943,470263,579079,579765$. Let $a=414291$ and call the five faster speeds $b,c,d,e,f$ in increasing order. All the guards stay clear throughout the intervals shown.

| Safe interval of $a$ | On the track | By the times at which the blockers leave |
|---|---|---|
| Lap 223210 | Zero never qualifies. Speed 579079 is close at both ends. | $e,b,f,d,c,e$ covers the interval. This is one of the four orders that can be followed by another covered interval. |
| Lap 223211 | Zero again never qualifies. This time speed 579765 is close at both ends. | $f,b,d,e,c,f$ covers the interval. That order cannot start another pair of covered intervals. |
| Lap 223212 | Zero qualifies at the left endpoint, $2678545/4971492$. | Speed $a$ is exactly $1/12$ away. The five faster clocks leave this endpoint uncovered. The general test guarantees an opening somewhere on this lap. |

![Handoffs in two complete slow safe intervals](two-covered-gaps.svg)

Change just **579765 to 579767**. Both formerly covered intervals now contain openings. At the first new opening, $3748381/6957204$, the old speed was the only blocker, at distance $13403/2319068$. The new speed is exactly $1/12$ away, and every other runner is clear. Both races still open globally at $1/12$ and both attain clearance $1/2$ at time $1/2$. The handoff view locates the missing coverage. Computing a whole-period maximum remains a separate task. [Exact example ledger](examples.csv)

## What survived the frozen predictions

Count a jump when the procedure advances to the latest exit among the runners strictly blocking at the current time. A whole slow safe interval is covered only if the faster runners block every point of its **closed** interval, including both ends.

| Clearance | Maximum number of consecutive slow safe intervals the five faster runners can cover | Evidence |
|---|---:|---|
| $1/12$ | 2 | A common-start witness covers two. Of 550 orders passing the width tests, four can start two covered intervals, and none can start three. |
| $1/13$ | 1 | A common-start witness has local speeds $(3351,3369,3377,3385,5127,5135)$ and the six odd guards $1$ through $11$. Lap 1611 of speed 3351 is covered. All 18 candidate orders fail for two intervals. |
| $1/14$ | 0 | Every possible order fails a necessary width test. This exclusion extends to smaller clearances. |

The first two [frozen forecasts](FREEZE.md) failed. The proposed **63-jump upper bound survived**. If a connected stretch of blockage contains at most one block of the slowest runner, the earlier five-runner result allows $31+1+31=63$ jumps. Two blocks force speed ratios that allow at most 59 exits over the whole stretch. Three blocks impose stronger ratios and allow at most 32. Four would need three consecutive covered intervals. A common-start race really takes all 63 jumps at its global first opening, so the bound is sharp. Its best clearance divided by its requirement is $2M/(M+1)$, with $M=717102935456101764$, almost exactly two. [Proof and independent checks](PROOF.md)

## Frozen forecasts and full-period clearance

Each cell counts correct predictions of the **global first opening**, including the outgoing runner and its meeting index, among 32 fresh races for observer zero. The controls use the earlier five-speed rule or one jump with six local speeds. The “near” arm deliberately puts the six fast speeds close together. The ordinary arm draws all opponents from the same range.

| Total runners | Draw | Earlier five-speed rule | Six speeds, one jump | Six speeds, 63 jumps |
|---:|---|---:|---:|---:|
| 12 | Near | 30 | 27 | 32 |
| 12 | Ordinary | 32 | 25 | 32 |
| 13 | Near | 29 | 23 | 32 |
| 13 | Ordinary | 31 | 29 | 31 |
| 14 | Near | 28 | 23 | 32 |
| 14 | Ordinary | 32 | 27 | 32 |

The six-speed rule returned 191 correct predictions and one abstention. The largest local jump count on this panel was four. The ordinary 13-runner miss exhausted the method's separate limit of two candidate gaps. Its true first opening was $7/234$. Its best clearance was $58/209$, or $754/209$ times the requirement. The designed 63-jump example and this ordinary miss expose different costs of the search. [Frozen forecasts](predictions.csv) · [Exact answers and observer margins](answers.csv) · [Sampling protocol](TRIAL.md)

## Prior work and next checkpoint

Rifford uses interval coverings and chains to study how many slow-runner rounds one may have to wait. That gives established precedent for this representation. Here we track the jump count of one particular latest-exit algorithm from an arbitrary anchor, together with two successive later safe intervals in a common-start race. The literature check does not establish priority for the numerical bound. [Rifford, *On the time for a runner to get lonely*](https://arxiv.org/abs/2111.13688)

Resume with the 16 incompatible pairs in [relay.py](relay.py). Look for one inequality explaining why an order that can sustain a second covered interval cannot hand off to another such order. Seek a rule that can be tested at seven local speeds without enumerating the entire six-letter grammar. A seven-speed 127-jump lower example is already available. An upper bound at $1/14$ for seven local speeds remains open here.
