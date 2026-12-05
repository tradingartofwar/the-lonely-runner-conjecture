# How soon can the runner that closed one interval return?

A blocking runner has a deadline and a travel time. The other runners can reach only so far into the next interval before handing off. The runner that closed the last interval must complete a lap before it can supply another exit. Comparing those two times gives a short proof that explains all 16 failures in the [six-speed experiment](../README.md).

**Looking at it this way, we knew to try the fifth handoff in the seven-speed race, because the runner that closed the first interval could not get back for any of the first four.** The named fifth-position prediction worked. Only one of the 120 proposed orders was physically possible. We also found a construction attaining the earliest permitted return for every group size from six onward.

## The same fourteen-runner race, seen two ways

Watch zero. The six slow guards are $1,3,5,7,9,11$. The slowest of the seven local runners has speed $913835$. In increasing order the six faster speeds are $913943,915801,1022231,1023021,1216949,1218101$, labeled $B,C,D_1,D_2,H,G$. The guards stay clear over the two intervals.

| Safe interval of speed 913835 | On the track | Sequence of runners whose exits advance time |
|---|---|---|
| Lap 446341 | Zero stays blocked. $H$ is close at both ends. | $H,B,G,D_1,D_2,C,H$ |
| Lap 446342 | Zero stays blocked again. Now $G$ is close at both ends. | $G,B,D_1,D_2,H,C,G$. The first lap's closer returns fifth. |
| Lap 446343 | Zero first clears at $6248803/12793690$. | The slow runner is exactly $1/14$ away at the left endpoint. |

![The two closed gaps and one full return of the runner H](return.svg)

The whole race first opens at $1/14$. A fixed search with a budget of 127 local jumps, starting at the first guard's qualifying time, finds it immediately. Its full-period best is $1/2$ at time $1/2$. Thus two completely blocked later intervals coexist with seven times the required best clearance. All quantities refer to the same observer. [Exact race verification](integer_races.py)

## From one inequality to a prospective test

In units where the slow lap lasts $q$, a faster runner of width $P<1$ blocks for $P$ time units once every $qP$. If it closed one interval and supplies exit $j$ on the next, it must satisfy $j>(q-1)P$. When the first sequence has $q$ exits, its closer appears at both ends, and every other faster runner appears once, this implies $j\ge q-2$. In the six-speed work the four possible starting orders all demand the old closer first or third when another such order follows. It cannot return before fourth. That single comparison eliminates all 16 pairs. [Hand proof and scope](PROOF.md)

At seven local speeds, fix the first order and place $G$ at both ends of the next one. Permute all the other runners in between. The predictions were [sealed before testing](predictions.csv). Each row refers to 24 specified orders, with arbitrary physical phases and shared speeds on both laps.

| Return position for $H$ | Frozen prediction | Orders physically possible |
|---:|---|---:|
| Second | Excluded | 0 / 24 |
| Third | Excluded | 0 / 24 |
| Fourth | Excluded | 0 / 24 |
| Fifth | At least one, with one order named in advance | 1 / 24, the named order |
| Sixth | Undecided | 0 / 24 |

The necessary position test is deliberately incomplete. For example swapping $C$ and $D_2$ in the successful second order keeps $H$ fifth but would require $C$ to return fourth. Its own period makes that impossible. The [post-test hand proof](PROOF.md) forces the entire order and agrees with the [120 exact shared-clock results](answers.csv). These are designed comparisons between orders, not a sample of ordinary races.

## What transfers

For every integer $q\ge6$, at cutoff $1/(2q)$ there is a common-start integer-speed race with $q$ local opponents in which the return occurs at exactly $q-2$. On the next lap the middle runners have to cover a copy of the same time interval shifted by a known amount. Giving them that return period lets them do their job twice. A small, explicit speed change separates all their speeds while preserving strict overlaps at every handoff. Every race in the construction attains clearance $1/2$ for zero. This is a proof candidate for a particular family and a sharp return-position bound. [Construction and proof](FAMILY.md) · [Integer examples at 6, 7, 8, 9, 16, 32 and 64 local speeds](integer-family.csv)

A [separate frozen challenge](MIDDLE_FREEZE.md) kept the two end runners and $B,C$ in their constructed slots, then tried to reorder the middle. At eight local speeds, the identity order was the sole survivor among six permutations. At nine, it was the sole survivor among 24. These exact tests reject 28 changed orders. The general necessity of preserving the middle order is open. So is the seven-local-speed 127-jump upper bound. [Middle-order ledger](middle.csv)

**Next checkpoint.** Seek a proof or a counterexample to preservation of the middle order when the exterior slots have been fixed. A first displacement must bring a later middle runner forward across at least one earlier runner. Compare the physical return separation with the widths before and after the displacement. Then test any criterion on different exterior orders.

Rifford studied interval coverings and chains in bounding the number of slow-runner rounds until loneliness. That published framework is relevant prior work. We make no priority claim for using coverings or for the general numerical bound in this report. Independent mathematical review of the proof candidates is pending. [Rifford, *On the time for a runner to get lonely*](https://arxiv.org/abs/2111.13688)

## Reproduce

From this directory, with Python 3.10 or later and Z3 (executable or shared library) for the two solver comparisons. The family and integer witnesses use exact fractions. Matplotlib is only required for the figure.

```sh
python forecast.py | diff - predictions.csv
python clocks.py | diff - answers.csv
python middle.py | diff - middle.csv
python family.py | diff - family.csv
python integer_races.py | diff - integer-family.csv
python integer_races.py example
python draw.py
```
