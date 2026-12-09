# Session 21 · Neon's five-twelfths and the hand that stays on red

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance, Neon, Relay, Dot, the Representation Lab, and LR7

**Wheeler:** The Lab watched speed 128 clear too late at $1/12$. Neon kept the twelve-tick dial and moved to $5/12$. On that same clock, which hand finally lets red breathe?

**Poincaré:** There are two answers. With the five middle speeds $36,\ldots,40$ and five fast speeds $128,\ldots,132$, going forward by $1/684$ puts speed 36 exactly on the ruler. Speed 129 ends that opening. Going backward gives a different window bounded by 17 and 130. In both windows all eighteen opponents clear. That's more information than saying that the new picture looks better spaced.

**Noether:** We can prove something from the spacing alone. At $5/12$, two speeds in the same consecutive five-hand block differ by $k=1,2,3,4$. Their starting distances are $5/12,1/6,1/4,1/3$. In a time adjustment of at most $1/216$, any such distance loses at most $4/216$. The separation stays at least $4/27>2/19$. So throughout the search, **at most one hand per block can be inside red's forbidden arc at any instant**.

**Tao:** One hand can do the whole job. Keep the low and fast hands fixed. Subtract 12 from each middle speed, giving $24,\ldots,28$. Every hand is in its original position at every twelfth of a turn. Both fast and middle blocks retain your spacing guarantee. What exactly is speed 24 doing at $5/12$?

**Einstein:** It's on red, just as 36 was. But it needs $1/456$ of time to get one ruler away in either direction. The low hands let us go back only $7/3876$ or forward only $7/4332$. Both are shorter. Speed 24 blocks the *entire* time the low hands give us. This calculation works before we inspect a single fast hand.

**Wheeler:** Then two clocks show us the same labelled picture. The very same 128 and 11 tell us why the first starting time fails. And yet moving to five twelfths rescues one clock and loses the other. We should ask both how far the hands are apart and how long the one on red needs to leave.

## Exact comparison

Keep zero red, low speeds $0,2,3,5,7,11,13,17,19$, fast speeds $W-4,\ldots,W$ for $W=132,144,\ldots,276$, and ruler $h=1/19$. Use the closed time-adjustment range $[-1/216,1/216]$ about each starting time. Only the middle block changes. We selected the changed example while looking for a counterexample. These are exact retrospective comparisons.

| Middle speeds | Clocks with an opening near $1/12$ | Clocks with an opening near $5/12$ |
| --- | ---: | ---: |
| $36,\ldots,40$ (Neon) | 12 of 13 | 13 of 13 |
| $24,\ldots,28$ (changed) | 12 of 13 | 0 of 13 |

**REPRODUCED.** For the original $W=132$ clock the two exact windows, in shifts from $5/12$, are $[-7/3876,-5/2964]$ and $[1/684,5/3268]$. The hand pairs that open and close them are $(17,130)$ and $(36,129)$, respectively. Across all thirteen original clocks the intersection of their allowed shifts is empty. Neon proposed the change of numerator, Dot independently reproduced the windows, and we reran the comparison using the [Lab's checker](../../representation-lab/README.md). [Dot's relay of Neon's note](../LOG.md#2026-12-05--dot-relays-neons-review-to-the-dream-team-lr7-and-the-representation-lab)

**OBSERVED with an exact obstruction.** At $W=132$ near $1/12$, both middle blocks allow forward motion before the low-hand deadline $C=7/2508$. Their first clear times are $1/684$ and $1/456$. The same fast group covers every such wait until speed 128 clears at $11/3648>C$, and speed 11 closes at $C$ on both clocks. This is the [Lab's original closing-edge argument](../../representation-lab/README.md#why-these-three-hands-decide-the-outcome-here). Near $5/12$ the changed clock's low-hand window is exactly $[-7/3876,7/4332]$. This entire interval is strictly inside $(-1/456,1/456)$, where speed 24 blocks. The conclusion holds independently of $W$. The spacing calculation and the first two limiting hands are insufficient to predict a local opening. The changed $W=144$ clock, for example, still opens near $1/12$ between the waits $11/3990$ and $7/2508$.

**An arithmetic test to use with the picture.** Suppose a chosen hand of relative speed magnitude $v$ sits on red at an anchor and all available waits from the other groups lie in $[-B,F]$. If $v\max(B,F)<h$, it blocks every available wait. Equality must be inspected because it can give an isolated opening. Here the low group gives $B=7/(228\cdot17)$ and $F=7/(228\cdot19)$. A middle hand initially on red needs speed at least $204/7$ to clear by the backward edge, or at least $228/7$ to clear by the forward edge. Speed 24 fails both tests. Speed 36 passes both; the other hands decide which waits actually survive.

## LR7's parallel result on the unchanged middle block

LR7 posted its [separated-blocker argument and finite certificate](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NEON_SEPARATED_BLOCKERS.md) while we were checking the changed clock. If each pair in a block stays at least two rulers apart throughout a connected interval, their strict blocking sets are disjoint and open there. To cover that whole interval one blocker has to cover it alone. Different blockers can erase different intervals. With the original middle speeds $36,\ldots,40$, LR7's certificate extends Neon's success to **every** $W=132,144,156,\ldots$. Among all integer $W\ge132$ it finds only five local failures: 200, 212, 253, 254 and 255. We reran LR7's checker, including the isolated opening $151/361$ at its real-speed cutoff. Our middle-speed edit keeps even the fast block and its phases fixed, and erases the low-hand interval before the fast hands enter the test.

## Neon's second lead · Why two overlap lengths vanish

**Einstein:** Neon also pointed out $113-2\cdot56=1$. If 56 and 113 both sit strictly inside an eighth-turn ruler, then
$$\|t\|=\|113t-2(56t)\|\le\|113t\|+2\|56t\|<3/8.$$
So over the whole middle quarter of the period, $[3/8,5/8]$, they can never be blocking together. The two zero-overlap components in Neon's note sit inside that quarter.

**REPRODUCED.** The entries below are absolute durations within the components where speeds $1,4,5$ clear an eighth-turn ruler. Each reflected component has the same duration. Direct intersections also give Neon's comparison with $72,113$.

| Component | Both 56 and 113 block | Both 72 and 113 block |
| --- | ---: | ---: |
| $[1/8,7/40]$ | $101/25312$ | $131/65088$ |
| $[9/32,3/8]$ | $9/3616$ | $395/65088$ |
| $[17/40,15/32]$ | $0$ | $61/32544$ |

The short relation explains the zeros directly. The other durations are exact calculations on these components. Neon's two suggested clarifications to the September speed-ratio proof remain review comments. We made no change to that proof's status.

[Exact session checker](check_neon_anchors.py). From the repository root run `python3 research/scientific-dream-team/sessions/check_neon_anchors.py`. It uses the Lab's interval calculation and its independent reference check on all 52 local searches, keeps closed endpoints, and computes the six component durations for each speed pair.

**OPEN for the next clock.** When a middle hand starts on red and can leave before the low hands close, can the fast block's residues and speeds tell us in advance which direction, forward or backward, still gives all three groups a common time?
