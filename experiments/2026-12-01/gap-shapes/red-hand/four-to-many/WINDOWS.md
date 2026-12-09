# Can we carry an old opening into a larger clock?

Fix red at speed zero and let the full clock have n hands. Delete one opponent r. Call a time an old witness if all remaining opponents clear 1/(n−1). When that requirement relaxes to 1/n, every such witness belongs to a closed interval of acceptable times. A singleton counts as an interval. We compare two claims.

1. For some deletion, an old witness itself qualifies for the full clock.
2. For some deletion, the **same connected interval** of relaxed times contains an old witness and a full-clock witness. One can move continuously between the two while every retained opponent stays clear at 1/n.

The first claim fails for every consecutive clock (0,1,…,n−1), n≥3. Every full witness is k/n with gcd(k,n)=1. Indeed, pairwise differences of positions are among the red-hand relative positions up to sign. If red is clear, all n points are pairwise at least 1/n apart and must form a regular grid. Red then has two neighbors at exactly 1/n. Deleting any one opponent leaves at least one too close for the old threshold.

**An exact family law for the second claim.** In the same consecutive clock, a deletion r works exactly when gcd(r,n)=1. A nonunit r can never be one of the two boundary neighbors at any full witness: their speeds multiplied by k are congruent to ±1 modulo n. Leaving both neighbors keeps that time isolated in the relaxed core because one blocks immediately before it and the other immediately after it. Thus its component has no old witness. For a unit r choose k with kr≡−1 mod n. At t=k/n remove r; the sole remaining nearest neighbor, speed s=n−r, is 1/n clockwise from red. Advance time by 1/[n(n−1)s]. Its distance reaches the old threshold. Every other retained phase starts between 2/n and 1−2/n. If s≥2, its forward displacement is at most 1/(2n), within the margin (n−2)/[n(n−1)] to the upper old boundary. If s=1, the largest retained speed is n−2; its displacement is at most that exact margin. All retained phases stay in the relaxed safe arc throughout the move. Reversing the move gives the claimed path. This proof constructs a smaller-clock seed and a full opening for all n in this family.

**A specific deletion can fail even after relaxation.** For red 0 and speeds 1,3,4,5,9, deleting the fastest gives stronger seeds [11/25,9/20] and its time reflection. Their relaxed components are [13/30,11/24] and its reflection. The only full openings are 1/6 and 5/6; neither lies in those components. Exactly two deletions, of 1 or 5, succeed under the second rule. For another example with positive-duration openings, take red 0 and speeds 1,3,4,5. Delete speed 1. The stronger seed on the first half-period is [1/12,3/20], its relaxed component [1/15,4/25], and the full opening [11/25,9/20]; reflect for the second half-period.

**A direct-transfer failure with positive slack.** For red 0 and speeds 1,5,6,11,16,17, the full peak is 5/33 at 10/33 and 23/33, strictly above 1/7. Here are all full-clock qualifying components up to 1/2; reflect them about 1/2 for the rest. In each row both listed speeds remain strictly within 1/6 of red throughout. For the two intervals, maxima of the two distances are respectively (17/112,12/77) and (19/119,9/56).

| Full qualifying interval or instant | Two opponents below old threshold |
| --- | --- |
| {1/7} | 1, 6 |
| [29/112,20/77] | 11, 16 |
| {2/7} | 11, 17 |
| [36/119,17/56] | 16, 17 |
| {3/7} | 5, 16 |

Hence deletion of any one opponent cannot supply a direct old witness. Yet **every** deletion works for the connected-component test. For example, deleting 6 puts the stronger old witness 1/6 and the full opening 1/7 in the same relaxed component [1/7,20/119].

**Small reproducible census.** The script uses exact closed feasible intervals. For each n we included all primitive sets of n−1 distinct positive integer relative speeds chosen from 1 through 12. In the table, a failure means every possible deletion failed that rule. The positive-slack example is checked separately.

| Total hands | Lineups | Direct-reuse failures | Connected-component failures |
| ---: | ---: | ---: | ---: |
| 3 | 45 | 1 | 0 |
| 4 | 196 | 1 | 0 |
| 5 | 479 | 2 | 0 |
| 6 | 786 | 2 | 0 |
| 7 | 923 | 1 | 0 |
| 8 | 792 | 2 | 0 |

**A published tight clock outside that panel.** Goddyn and Wong list a 14-hand clock with red 0 and moving speeds 1 through 11, 13, and 24. No deletion reuses an old opening unchanged. Exactly six deletions allow the time to move as proposed: 1, 3, 5, 9, 11 and 13. Remove speed 13. At 1/13 hour every retained hand clears 1/13, while the removed hand lands exactly on red. Slide the clock back to 1/14 hour. Throughout that move speeds 1 through 11 stay between 1/14 and 11/13 clockwise, and speed 24 stays between 5/7 and 11/13 clockwise. All stay at least 1/14 from red. On reaching 1/14 hour, speed 13 lands exactly 1/14 counterclockwise from red. The checker verifies both endpoints and the entire connecting interval. [Goddyn and Wong, Table of tight vectors, T5](https://www.sfu.ca/~goddyn/Papers/063tight_lonely_runner.pdf#page=2)

A universal component result has not been proved. One way to defeat it would be a threshold-tight lineup in which every full opening has at least two entering and two leaving boundary blockers. Deleting any one opponent would leave that time isolated at the relaxed threshold, too low to be an old seed. More generally a failure can have positive-length relaxed components that never reach the stronger threshold. Either possibility remains a target for the challenger.
