# Which meeting makes room first?

The nine-runner lineup that defeated the previous rules had moving speeds 2, 8, 9, 17, 18, 19, 20 and 21. A rule using only the input speeds selects the meeting at **1/17** and predicts **10/153**, the first instant when the stationary runner has 1/9 lap of clearance. We used this lineup to design the rule. Its reappearance in the construction below is a calibration example.

The same rule found the exact first witness within three jumps in **4,800 of 5,120** fresh sampled lineups and **302 of 320** separate stress lineups. Every stress lineup was constructed to defeat the previous small-clock and prime-grid rules. These are bounded observations, all for a fixed reference. The family and transfer arguments below are AI-assisted proof candidates for independent review.

## Reading 1/17 from the speeds

Speed 2 first reaches 1/9 lap at time 1/18. Before that, speed 2 alone keeps the observer from being lonely. At that time speeds 17, 18 and 19 are the only runners too close. Each is near the completion of its first lap. Their forward exit times are 10/153, 10/162 and 10/171. Speed 17 leaves last. It blocks every moment from 1/18 up to 10/153. At 10/153 all eight moving runners clear the target, with speed 17 exactly on the boundary.

In any lineup, start when its slowest moving speed could first clear the target. Of the runners that are too close then, choose the one that will take longest to clear. Jump to its exit and check all runners there. A jump skips only times excluded by that one runner. Therefore every success is the globally first witness. The rule moves forward even when the meeting responsible lies behind the current time. [Derivation and four-runner countercheck](METHOD.md)

The interval description of blocked times has a standard precedent. Tao gives each speed's union of intervals around its meetings. For this experiment the forbidden intervals have open endpoints because equality is a successful witness. [Tao, January 2017](https://terrytao.wordpress.com/2017/01/10/some-remarks-on-the-lonely-runner-conjecture/)

## A nine-runner pattern that reaches 1,000

For every total count N≥9, take speeds 2, all integers from 8 through N, and five consecutive speeds from 2N−1 through 2N+3, with reference speed zero. At 1/(2N), exactly the speeds 2N−1, 2N and 2N+1 are too close. Their next exits all follow lap one, so the slowest of the three selects the meeting 1/(2N−1). Its exit is the first safe time for the whole lineup.

| Total runners | Selected meeting | Globally first safe time | Clearance there |
|---:|---:|---:|---:|
| 9 | 1/17 | 10/153 | 1/9 |
| 1,000 | 1/1999 | 1001/1999000 | 1/1000 |
| Any N≥9 in this family | 1/(2N−1) | (N+1)/(N(2N−1)) | 1/N |

The argument gives the complete first safe window and its later local peak. A modular test also determines exactly which other speeds preserve the first time when the minimum m and the speed Nm−1 are specified. Some permitted speeds can be arbitrarily large. The generalization depends on those conditions. Direct distance calculations at both window endpoints and the peak passed for all 992 counts from 9 through 1,000. [Family argument](FAMILY.md) · [Exact modular criterion](TRANSFER.md) · [Finite check](check_family.py)

## The two tests

The first protocol selected 1,024 new lineups each for N=7,8,9,10,11. Every denominator through N was a collision and each maximum exceeded the previous benchmark's upper bound. That condition still allowed the previous rules, which can move off a colliding clock, to succeed on 5,117 lineups. They abstained on three, and the jump rule recovered all three within two jumps. One example has moving speeds 10, 28, 33, 36, 55 and 65. From 1/70, the jumps selected the meetings 1/65 and then 1/55, giving the earliest witness 8/385. [Frozen protocol](PROTOCOL.md) · [Per-size results](results.json)

We designed the second test after seeing that there were only three previous abstentions. Each of its 320 new lineups included L=lcm(1,…,N) and pL, where p is the least prime above N. Both return at every small clock. The faster one returns again before the slower one can clear 1/N. Speed pL also blocks the prime grid. The remaining N−3 speeds were sampled. [Second protocol](two-synchronized/PROTOCOL.md) · [All 18 misses and their true first times](two-synchronized/results.json)

| Method | First sample, 5,120 | Structured sample, 320 |
|---|---:|---:|
| Earliest witness already at the starting time | 2,815 | 99 |
| Earliest witness within one jump | 3,813 | 249 |
| Earliest witness within two jumps | 4,455 | 287 |
| Earliest witness within three jumps | **4,800 (93.75%)** | **302 (94.375%)** |
| Earliest witness in first one / two cells tested | 3,389 / 3,872 | 121 / 209 |
| Time 2/(minimum + maximum speed) clears the target | 1,297 | 0 |
| Any of the three fixed methods gives a witness | 4,822 | 302 |

Jump counts are cumulative. The extreme-speed time can certify a later witness. Independent exact checking found a witness in every sampled lineup, including 175 in the first sample whose earliest feasible component was a singleton. The samples have different selection rules, and their percentages describe only the stated inputs.

**A four-jump miss.** In the structured sample, speeds 3, 39, 53, 69, 420 and 4,620 require more than the fixed three jumps. Starting from 1/21, the successive last-to-clear speeds are 420, 39, 53 and then 69. Their exits are 47/980, 5/91, 22/371 and 29/483. The fourth is the first qualifying time. This post-score trace explains one of the 18 recorded misses. The three-jump score above uses the original budget.

## Replay and verification

Run from this directory with Python 3.10 or later.

```sh
python replay.py
python audit.py
python check_family.py
python two-synchronized/replay_stress.py
python two-synchronized/audit_stress.py
```

The first audit independently regenerates the samples and checks every prediction against a full period, including threshold equality and meeting boundaries. The structured replay computes feasible windows for the free speeds and intersects them with periodic copies of the two-speed windows in the scaled time coordinate. A second implementation independently enumerates actual threshold-entry times of the two fast speeds inside windows of the slower speeds. It agreed on all 320 first witnesses, including six singleton windows. [Full-period audit results](audit_results.json) · [Stress audit results](two-synchronized/audit_results.json)

The next mathematical question is how to recognize a chain of overlapping blocked intervals from its speeds. That would let a predictor cross several obstructions at once. The two-band argument already identifies one sufficient set of conditions for such a chain. The general Lonely Runner Conjecture remains open.
