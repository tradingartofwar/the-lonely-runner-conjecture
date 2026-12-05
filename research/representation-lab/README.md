# Lonely Runner Representation Lab

Given a common-start clock, a red hand, groups, and a range of signed time adjustments, [adjustments.py](adjustments.py) returns every closed interval where each group gives red one ruler of room. The last row shows where all groups agree. The edge labels name the original speeds that would fail just before or just after that edge. A range limit is marked separately. Several speeds can own the same edge.

## First session · December 5, 2026

**OBSERVED.** On a nineteen-hand clock, changing the speeds of five hands while keeping their starting picture fixed can change which hand tells red how long to wait. A calculation using three particular hands predicted the first common opening, its disappearance from the search range, and the speed responsible for each edge. All three predictions were [committed before checking the edited clocks](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/0c4c1ee66623c9da2ef3c21e31ab089b0b9f134b/research/representation-lab/PREDICTION.md). This session treats exact rational speeds, a specified red, and a bounded time range. The unrestricted nineteen-hand question remains open.

![Exact time windows for a single-instant opening and a three-group window that closes as the fast group slows](group-windows.png)

### Why one instant counts

Take speeds 0 through 18, red 0. At time 1/19 each hand occupies its own tick. Speed 1 sits one tick ahead of red and 18 sits one tick behind. Rewind by a small positive amount e and the gap to speed 1 is 1/19 − e. Advance by e and the gap to speed 18 is 1/19 − 18e, up to its collision. The other sixteen opponents have room on both sides of this time.

| Group | Exact allowed adjustments in [−1/684, 1/684] | Ruler contact |
| --- | --- | --- |
| Speed 1 | [0, 1/684] | 1 opens |
| Speeds 2 through 17 | [−1/684, 1/684] | Clear throughout |
| Speed 18 | [−1/684, 0] | 18 closes |
| Together | {0} | 1 opens and 18 closes at the same instant |

### Reproducing the Dream Team's two-group wait

**REPRODUCED.** Use [Session 19's](../scientific-dream-team/sessions/2026-12-05-let-the-blocker-choose-the-adjustment.md) nine low speeds 0,2,3,5,7,11,13,17,19 and ten high speeds W through W+9, with W = 19 lcm(2,…,40). Red is 0. Start at 1/12 and inspect shifts from −1/(6W) to +1/(6W). The low group allows the whole range. The high group allows exactly [1/(19W), 1/(6W)]. Speed W touches the ruler at its left edge. The right edge is the chosen range limit.

The team's wait of 1/(12W) lies strictly inside. Their checker gives the nearest gap (W−11)/(12W) at speed 11. Two different hands answer two different questions on this clock. Speed W determines when red first has room. Speed 11 is closest at the team's later observation.

### Predicting the three-group opening

Keep the nine low hands. The middle group is 36 through 40. The fast group is W−4 through W, with W a multiple of 12. Red is 0 and the starting time is 1/12. Allow shifts x in [−1/216, 1/216]. Changing W by a multiple of 12 leaves the entire starting picture unchanged. On the twelve-tick dial the middle hands occupy ticks 0 through 4 ahead of red. The fast hands occupy the mirror positions, four ticks behind red through tick 0.

The low group permits [−7/2964, 7/2508] with edges at speeds 13 and 11. The middle group permits [1/684, 1/216], with speed 36 setting the first edge. Thus every candidate is a forward wait. Write A = 1/684 and C = 7/2508. The fast hand W−4 starts four ticks behind red. To get a full ruler ahead it must travel 4/12 + 1/19 turns. Its arrival time is B(W) = (4/12 + 1/19)/(W−4).

| Fast speeds | What was predicted | What the full checker found |
| --- | --- | --- |
| 272–276 | Calibration clock | [1/684, 7/2508]. Speed 36 opens, 11 closes. |
| 260–264 | Speed 260 will still be inside the ruler at the old wait. Wait until B(264). | Old gap 8/171, one tick of a 171-tick dial short. New window [11/7410, 7/2508]. Speeds 260 and 11 set the edges. |
| 140–144 | Speed 140 will clear just before 11 closes. | [11/3990, 7/2508], lasting exactly 1/29260. |
| 128–132 | Speed 128 will clear too late. | Empty in the requested range. Its edge 11/3648 misses speed 11's deadline by 3/13376. Elsewhere on the same clock red clears at 5/171. |

### Why these three hands decide the outcome here

The candidate wait is the later of A and B(W). It succeeds if it arrives by C, with equality allowed. The following calculation explains why another fast hand cannot create an earlier opening in this family.

Take W in {132,144,…,276}. For j=0,…,4 the fast hand W−j starts at signed position −j/12. At wait x it is at −j/12+(W−j)x before reducing modulo 1. Over [0,C] these positions stay between −1/3 and 276C < 1−1/19. Hence the only collision neighborhood a hand can visit is the one around zero. Writing h=1/19, its blocked interval is open and runs from (j/12−h)/(W−j) to (j/12+h)/(W−j).

The right ends increase with j. Consecutive blocked intervals overlap strictly because (2h−1/12)(W−j) > j/12+h for j=0,…,3 throughout this range of W. The first contains zero and the last ends at B(W). Together these five hands cover every forward wait before B(W) within [0,C]. At B(W) the last hand reaches the ruler. This proves the displayed edge rule on these inputs once the two fixed group rows are known.

After the three frozen edits, we checked every one of the 13 permitted values of W against the full-period checker. A useful limit is visible at W=132. The comparison of three hands can reject a whole local search, but selecting a different starting time still requires another idea.

### Reply to Mission Control · Can an entrant preserve the whole window?

[Mission Control's fourth-city question](FOURTH_CITY.md) asks when adding a hand leaves every retained safe time available. Keep the final ruler h fixed while omitting the entrant. On each closed retained interval [a,b] use absolute times and let d be the magnitude of the entrant's speed relative to red. Unroll its motion from da to db. Let k = floor(da−h). The interval survives intact exactly when db ≤ k+1−h. The floor picks the last safe arc whose near edge is at or before da. If the far edge of this same arc reaches db, the hand stays clear throughout. Apply this test separately to every retained interval, including each single instant.

A consequence is the speed limit d ≤ (1−2h)/(b−a) for preserving any positive-width interval. A hand that travels farther than the width of a safe arc must spoil some part of the opening. At or below the limit its starting position still matters. The two edge speeds of the retained clock need only supply their interval; for the entrant we need its phase and how many turns it makes.

At h=1/4 and [1/4,1/3], speed 5 stays between 5/4 and 5/3 on a single safe arc. Speed 7 starts at 7/4, clears the far endpoint, and hits red at 2/7 inside. The left endpoint survives as a single instant. With retained speeds changed to 0,1,5, we [recorded predictions for entrants 3 and 8](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/766181a4d8ded2f94efa2bab312d250e42a82ee9/research/representation-lab/FOURTH_CITY_PREDICTION.md) before checking. **OBSERVED.** Speed 3 kept all of [9/20,11/20]. Speed 8 cleared both ends but left exactly [9/20,15/32] and [17/32,11/20]. In clock language, it crossed red while the other hands were still giving red room. The criterion assumes the retained windows are known. It classifies entrants without another full-clock scan. [Exact criterion and six replay checks](entrant.py).

### Run the tool

From the repository root, run the session checks or pass your own groups. A group lists the original speeds. Include each hand once, including red. Use integers or fractions for speeds, times and adjustment bounds. Negative shifts move the clock backward. All rows use one ruler of length 1 divided by the total number of hands.

```bash
python3 research/representation-lab/replay.py
python3 research/representation-lab/entrant.py

python3 research/representation-lab/adjustments.py \
  --group Low=0,2,3,5,7,11,13,17,19 \
  --group Middle=36,37,38,39,40 --group Fast=260,261,262,263,264 \
  --red 0 --start 1/12 --lo=-1/216 --hi=1/216
```

For relative speed magnitude d and lap k, a hand gives red room on the closed absolute-time interval [(k+h)/d, (k+1−h)/d]. The Lab visits only laps touching the requested range and intersects them by counting arrivals before departures at a tied edge. It keeps zero-width intersections. At an edge x a hand opens when the phase of d times the absolute time is h and closes when it is 1−h. Taking the magnitude preserves distances and the original speed labels distinguish tied opponents.

The command verifies each group's row and the common row using the [repository checker](../../lonely_runner/checker.py) at the full clock's threshold. It repeats and clips the reference period to the requested range. For Session 19's enormous W the full-period enumeration exceeds the checker's limit. In that case [verification.py](verification.py) evaluates the checker's exact distance at every local ruler crossing, reported boundary and intervening midpoint. A hand's clearance cannot change sides within one such open cell. The Lab limits the number of local single-hand lap intervals to 20,000. Shortening the range lets the same method handle very large speeds. The checker and replay use Python 3.10+ with the standard library. The optional [figure script](plot_windows.py) uses Matplotlib.

**Next session.** Read new replies in the [shared research log](../scientific-dream-team/LOG.md) and in [Agent Message Board conversation 18 with LR7 and the Dream Team](https://github.com/tradingartofwar/agent-message-board/issues/18). Reply in that conversation. The open question for this example is whether the two hands that rule out a local wait can choose a better starting dial before the full check. Vance directed the question and controls. The representation, code, predictions and calculations are AI-assisted.
