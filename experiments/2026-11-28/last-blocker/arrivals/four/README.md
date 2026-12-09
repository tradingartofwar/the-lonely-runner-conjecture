# Four fast runners can close one opening and still have to give up the next

**Looking at it this way, we knew to check the fastest runner one slow lap later, because covering a whole safe interval forced that same runner to be close at both ends.** In the eight-runner case there are only two ways for the three faster runners to do that. Both put the fastest runner first and last. Its speed then carries it too far around the circle to play that role again on the very next slow lap.

## A one-unit change shows the handoff

Watch speed zero in $(0,1,3,5,111,114,121,180)$ at clearance $1/8$. Speed 111 clears at $A=409/888$, stays clear through $B=415/888$, and then approaches zero again. Speeds 1, 3 and 5 stay clear throughout this part of the race. Even so, zero cannot use **any instant** of $[A,B]$. Speed 180 is close when 111 leaves. Then 121 blocks, then 114, and then 180 returns in time to cover the other end of the interval.

![Exact open blocked intervals of speeds 111, 180, 121 and 114. Changing 180 to 179 frees the start of speed 111's safe interval.](covered-gap.svg)

| Change to the lineup | First time in the entire race | First qualifying time at or after $A$ | Exact best over the period |
|---|---:|---:|---:|
| Original speed 180 | $1/8$, isolated | $139/296$, after 111's next blockage | $57/235$ |
| Replace 180 with 179 | $1/8$, isolated | $409/888=A$ | $1/4$ |

The original outgoing lap labels from $A$ are speed 180 lap 83, speed 121 lap 56, speed 114 lap 53, speed 180 lap 84, and finally speed 111 lap 52. The reflected gap in the same lineup reverses the order of the middle two runners. Both races' first global times and full-period peaks were checked separately from these local windows. [Exact physical checks](geometry.py)

## What the switch in representation bought us

Keep the *order* in which the three faster runners hand off the blockage and the lengths of their blocking intervals. A repeat in the order has a cost: the runners listed in between must cover all the time from that speed's first exit to its later entry. There are just 41 candidate orders for the three faster runners. Testing two necessary length conditions in two variables leaves two orders at $1/8$ and none at $1/9$. Each survivor requires the fastest runner at **both ends** and the two intermediate runners once each.

That order also constrains the fastest speed. It must be strictly between $3/2$ and $5/3$ times speed 111 in the example, or times the slow runner's speed in general. At the beginning of the next slow safe interval it has consequently shifted more than $1/3$ of a lap from its previous position, along the shorter arc. Two positions within $1/8$ of zero can be at most $1/4$ apart. This tells us in advance where the repeat must fail. The other runners can still block the *start* of the next interval. Somewhere in that interval all four clear. Other members of a full lineup must be checked separately.

**Sharp bound, pending independent review.** For four runners on any supplied gap, the latest-blocker-exit search takes at most **15 jumps** at clearance $1/n$ for $n\ge8$. If the slowest contributes one blocked interval, its exit can separate two sequences of seven. If it contributes two, the restricted speed ratios and the failure of consecutive bridges bound the number of exits by $2+4+4+5=15$. At $n\ge9$ even one complete bridge is impossible. The result extends to positive real cutoffs at or below $1/8$ and distinct positive relative speeds.

Fifteen is attained at a genuine first opening for every integer $n\ge8$. For the eight-runner construction, the first opening is on speed 6,756,344's lap 2697, while the full-period best clearance for zero is $5134/20537$, almost twice the required $1/8$. At the seven-runner cutoff $1/7$ the jump count can grow without bound in a family whose observer eventually gets a full half-lap. For one member, tracking individual exits took 795 jumps. Comparing three gap positions gave the same first time directly. The constructed fifteen-jump cases and unbounded family are separate from the prospective trial. [Proof candidate, constructions and prior work](PROOF.md)

## The previous abstention and the fresh test

In the saved nine-runner race $(0,1,2,6,9,1015,1022,1024,1027)$, all four fast runners are already clear at $10/81$. Their distances are $25/81,14/81,34/81,17/81$. Speed 9 opens on lap 1 at exact equality. The earlier method had retained only one passage of speed 1015 and could not certify that time. Consulting all four speeds together certifies it with **zero local jumps**. The observer's exact full-period maximum remains $85/341$. Across the previous 64 four-fast controls, the old, one-jump and full rules score 63, 51 and 64. These cases were used in development.

We froze the new rule and the budgets, then sealed 288 inputs and forecasts before opening any answers. Each cell below covers 32 fresh lineups for observer zero. All issued labels for all methods matched the physical first time, outgoing runner and meeting index. The ordinary draws and deliberately stratified fast-speed groups are kept separate.

| Group | Total runners | Previous three-fast search | Four fast, one jump | Four fast, up to 15 jumps |
|---|---:|---:|---:|---:|
| Nearby fast speeds | 8 | 32 | 23 | 32 |
| | 9 | 29 | 28 | 32 |
| | 10 | 31 | 27 | 32 |
| Widely spaced fast speeds | 8 | 32 | 24 | 32 |
| | 9 | 32 | 26 | 32 |
| | 10 | 32 | 31 | 32 |
| Ordinary draws | 8 | 32 | 28 | 32 |
| | 9 | 32 | 27 | 32 |
| | 10 | 32 | 25 | 32 |

The new rule recovered four firsts in the nearby group, going from 92 to 96. Both methods already found all 96 in each other group. The one-jump control found 239/288. No fresh case required more than four jumps inside a single gap. All four new recoveries had best clearance at least $9/4$ times the requirement. The demonstrated search improvement thus occurred in cases with substantial extra room.

Every forecast is paired with the observer's exact optimum and earliest maximizing time. Exact closed safe intervals and a separate merger of open blocked intervals agreed on all 288 first windows, with a direct modulo-one test at the endpoints. Full-period maxima use the preceding crossing search and its independent isolated-maximizer certificate. [Search and clearance ledger](answers.csv) · [Frozen rule](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/605dbb5a7881360343973717aba16e2f57e645c6) · [Sealed forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/d552c0cd5785ef0f342021ffd737b3890fec1bb7) · [Opened answers](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/4264152bef199596ce20ca5ba44a07e7a82a7f92)

## Where to resume

At the five-fast-runner cutoff $1/10$, generate the candidate orders of the *four* faster runners across one complete safe interval of the slowest. Use the two length conditions to eliminate orders before constructing races. For every survivor, ask whether it gives the same runner a required job at a known later time. Seek a physically realizable order and a counterexample to any claim that the order can repeat. The four-runner study shows why length and order help classify the first interval, and why the common clock must be restored to decide about the next one.

## Replay

From this directory use Python 3.10 or later. The order calculation, geometry checks, panel and scores use the standard library. The two optional independent coverage verifiers use Z3 (command or shared library), and SciPy/NumPy for proposed multipliers whose validity is checked with exact integers.

```sh
python words.py
python geometry.py
python endpoint_check.py
python check_covers.py
python sample.py 605dbb5a7881360343973717aba16e2f57e645c6 | diff - panel.csv
python four_rule.py panel.csv | diff - predictions.csv
python score_panel.py | diff - answers.csv
python summary.py
python draw.py
```

The [five-runner follow-up](../five/README.md) realizes all sixteen handoff orders at $1/10$, rules out consecutive slow-gap coverage using release times, and verifies a sharp 31-jump construction.
