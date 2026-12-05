# Every red hand through 1,000

At every size from 2 to 1,000 we checked speed 1 first as a designated observer and verified all other choices of observer. Time is in hours and speeds are integer turns per hour from a common start. There are 999 sizes and 500,499 (size, hand) choices per panel. Equality qualifies. A witness specifies an actual time; a reported witness need not be the first or best time.

| Selected clocks | Sizes with a speed-1 witness | Qualifying observer choices | At 1,000 hands |
| --- | ---: | ---: | --- |
| Consecutive speeds $1,\ldots,n$ | 999/999 | 500,499/500,499 | All hands at $1/1000$ hour |
| Change the last speed from $n$ to $n+1$ | 999/999 | 500,499/500,499 | Three times cover all hands |
| One seeded irregular draw per count | 999/999 | 500,499/500,499 | Eighteen times cover all hands |
| Last speed $1+\operatorname{lcm}(1,\ldots,n)$ | 999/999 | 500,499/500,499 | Speed 1 fails at every rational with reduced denominator at most 1,000; three adapted times cover the clock |

Panels serve different purposes and may share a lineup. [Protocol recorded before the run](DESIGN.md) · [Counts and irregular witness times for every size](sizes.csv) · [Each of the 4,000 observer witnesses at size 1,000](hands-1000.csv) · [Generator](run.py) · [Independent replay](verify.py)

## One snapshot can answer many choices of red hand

At any specified time, sort all hands by their positions around the circle. Mark every hand with at least one average division of empty space on **both** sides. A hand that shares its position with another fails. Every marked hand has a valid time regardless of which observer we choose afterward. Across several snapshots, take the union of their marked labels. Different labels can get different witnesses.

There is a second way to move the mark. For a red hand of speed $r$, subtract $r$ from every speed. The red hand stays fixed and every original pairwise gap is unchanged. Consequently a proof for one arbitrarily designated stationary observer and **every** list of relative rates already proves the all-observer version. Testing one specified hand in one lineup is a weaker claim. Both operations work for real constant speeds. The modular tests below use integers.

For the edited 1,000-hand clock, the following is one explicit assignment. The clearances in the table are the smaller of the two adjacent gaps.

| Which hand is red? | Time (hours) | Clearance in 1/1000-turn divisions |
| --- | ---: | ---: |
| Speed 1 | $1/999$ | $1000/999$ |
| Speeds 2 through 999 | $1/1000$ | 1 |
| Speed 1,001 | $1/1002$ | $1000/501$ |

A hand can qualify at multiple listed times. The individual CSV assigns the first qualifying snapshot in the replay order, which starts at $1/999$ for this family. The table chooses the simplest common time for all middle hands.

## Three times suffice for any integer replacement of the fastest hand

Take $n\ge3$, with speeds $1,\ldots,n-1,w$ for any integer $w\ge n$. No speed ceiling is imposed. Put $m=n-1$ and let $r$ be the unique label in $\{1,\ldots,m\}$ congruent to $w$ modulo $m$. Write $w=r+km$, where $k\ge1$.

1. At $1/m$ the first $m$ hands fill an $m$-division clock and the new hand sits on $r$. Every hand except $r,w$ qualifies.
2. At $t=k/(km+1)$ the hand $r$ qualifies. The original $m$ hands appear in speed order with consecutive gaps $t$ and one wraparound gap $1-(m-1)t\ge t$. The new hand has gained $(w-r)t=k-t$ turns on $r$ and is exactly $t$ behind it. Since $t\ge1/(m+1)=1/n$ and $t<1/2$, all the gaps that matter meet the requirement.
3. Seen from $w$, the absolute relative speeds are all integers from $l=w-n+1$ to $h=w-1$. At $1/(l+h)=1/(2w-n)$ all their phases, taking the common direction toward the rear, lie between $l/(l+h)$ and $1-l/(l+h)$. Both endpoint distances are at least $1/n$, since $nl-(l+h)=(n-2)(w-n)\ge0$.

For $n=2$ the two hands are opposite at $1/[2(w-1)]$. This proves the every-observer statement in the table's structured panels at arbitrary size. The proof also applies after any common rotation rate or any positive common scale of the speeds, with the time adjusted for the scale. The second time is related to the known consecutive-core calculation in [Kravitz, Theorem 3.1](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf). The [previous red-hand study](../README.md) already had the all-observer assignment for $w=n+1$. The present test covers every size numerically and supplies one three-time rule for all $w\ge n$.

## Irregular clocks and what a finite list can establish

At a reduced fraction $p/q$ with $q\le n$, distinct occupied dial marks are at least $1/q\ge1/n$ apart. A speed qualifies exactly when its residue modulo $q$ is unique among the speeds. Multiplication by $p$ permutes the marks. Thus one can mark all qualifying observers without a separate search per hand.

The irregular generator fixed speed 1 and sampled the remaining $n-1$ speeds without replacement from 2 through $16n^2$, using the recorded per-size seeds. Testing short denominators covered all observers in 977 of 999 clocks. It missed 37 individual labels on the other 22, including the designated speed 1 in three clocks. Extending the rational grid through denominator $3n$ covered 36 of the 37. In the five-hand clock $(1,212,244,334,340)$ the remaining speed 244 qualified at $1/160$ by exact interval intersection. All 999 selected irregular clocks therefore ended with a witness for every observer.

At size 1,000 the times $1/1000,1/999,\ldots,1/983$ suffice for the irregular draw. The first snapshot certifies 383 hands and the second adds 208 more. Speed 1 qualifies at $1/997$. Eighteen is a sufficient count for this search; minimality was not tested.

These rational witnesses also certify infinitely many irregular lineups directly. Let $D$ be the least common multiple of the denominators in a certificate. Independently change each speed $v_i$ to $v_i+k_iD$ with integer $k_i$, keeping the speeds distinct. Every hand occupies the identical position in every recorded snapshot. For the irregular 1,000-hand clock, $D=\operatorname{lcm}(983,\ldots,1000)$. This proves the same every-observer result for all such independent changes. More generally it suffices, for each observer, to find any $q\le n$ at which its residue is unique. That short-denominator criterion need not cover every clock.

The separate stress panel illustrates the obstruction. At every $p/q$ with $q\le n$, the hand of speed $1+\operatorname{lcm}(1,\ldots,n)$ sits on speed 1. The three adapted times above still certify every hand. More generally **no finite menu of times chosen independently of the speeds can guarantee even one designated observer across unbounded integer lineups**. For prescribed rational times take a common multiple of all denominators as the relative speed (or any sufficiently large multiple). Even real-valued snapshots cannot fix this: partition the $d$-dimensional unit cube into $n^d$ equal boxes, where $d$ is the number of prescribed instants $t_j$. For $k=0,\ldots,n^d$ form the phase vectors $(\{kn t_j\})_j$. Two lie in the same half-open box, so the positive integer difference speed $u=n|k-k'|\ge n$ satisfies $\|u t_j\|<1/n$ at every nominated instant. Use speed $1+u$ against red speed 1 in the structured family. The conjecture holds for this constructed lineup by the proof above, but that menu misses the designated hand every time. This is the elementary simultaneous-approximation pigeonhole argument.

## Verification and status of the general problem

The independent verifier counted opponents inside open exclusion arcs to replay every size. It separately compared every stored 1,000-hand witness to all 999 opponents with modular integer arithmetic and checked both directional gaps. The three-time construction was also tested for $2\le n\le30$ and $n\le w\le6n$ (2,349 lineups). These are experiments on specified speeds. A general proof would need to find suitable times for every allowed set of relative rates.

As of December 1, 2026, Allikvere's arXiv v2 reports the 14- and 15-runner cases. Public records also report a 16-runner proof and a 17-runner result conditional on 16. A more recent project announces a computer-assisted proof through 18 total runners, and provides a manuscript, code and a certificate archive. The authors distinguish the smaller cases checked directly in the Lean kernel from the larger cases relying on computation and certificates. We confirmed the existence and scope of the announcement and its repository; we did not independently audit that proof or verify peer review. [14 and 15 on arXiv](https://arxiv.org/abs/2609.02604v2) · [16-runner deposit](https://doi.org/10.5281/zenodo.23304361) · [17-runner deposit](https://doi.org/10.5281/zenodo.23552885) · [18-runner repository](https://github.com/silverdavi/lonely-runner) · [certificate archive](https://doi.org/10.5281/zenodo.24641893)

The next mathematical target is an observer that shares its residue with someone at every short denominator. Determine which collisions force an adjusted time that frees the observer while preserving its other clearances. The separate [two-time geometry project](../../../additive-safe-times/half-lap-challenge/TRIANGLES.md) remains bookmarked.
