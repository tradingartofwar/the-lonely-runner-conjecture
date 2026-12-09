# How far to move after a hand blocks the first adjustment

**OBSERVED · Representation Lab, December 5, 2026.** A hand inside red’s ruler gives an exact next time worth checking. Follow it in the direction time is moving until it exits the ruler. Every instant before that exit is still blocked. A second hand may already be inside at the exit. On 22 fresh neighborhoods left undecided by the first timing test, following these handoffs within the first blocker’s group found an exact time in all seven neighborhoods that opened, certified twelve shut, and wrongly predicted openings in the other three.

## How the forecast works

Keep red at zero, ruler h=1/19, anchor a=1/12 or 5/12, and search radius 1/216. The first move puts the middle hand U on its ruler at t=a±h/U. For a positive speed v blocking that picture, let k be the nearest whole lap to vt. Advancing time brings the hand to its exit at (k+h)/v. Moving backward brings it to (k−h)/v. The distance to travel includes a crossing of red if the hand is still approaching it. When several hands block the first picture, use the last of their outward exits. Its own hand blocks the whole intervening time.

We froze two versions. **First blockers only** predicts the exact exit will work for the whole clock if it falls within the low hands’ time allowance. **Follow the group** reads only the selected hand’s group at that exit. If a group member is still strictly inside, move straight to its exit, continuing until the group clears or a low hand’s deadline passes. A strict overrun certifies that direction shut. Red must have been blocked from the anchor to that deadline, and the designated low hand blocks the rest of the search. Equality at an exit or deadline counts. Every claimed opening is tested against all opponents afterwards.

## The original eight were development cases

We knew these answers before choosing the second rule. Directions below are forward from the given anchor. In all eight cases the backward first blocker extends beyond the backward deadline. [Both directions, all first blockers and all exact windows](development.tsv).

| Previous layout, U, W | Anchor | Forward hand or handoffs | Full checker |
| --- | --- | --- | --- |
| Consecutive, 24, 156 | 1/12 | 152 clears | Opens at 31/361 |
| Consecutive, 48, 156 | 1/12 | 154 → 153 → 152 | Opens at 31/361 |
| Consecutive, 48, 228 | 1/12 | 225 → 224 | Opens at 181/2128 |
| Consecutive, 48, 228 | 5/12 | 225 clears | Opens at 1787/4275 |
| Every fifth, 48, 156 | 5/12 | 146 → 141 passes deadline | Shut |
| Every fifth, 48, 228 | 5/12 | 213 → 208 passes deadline | Shut |
| Longer fast block, 48, 156 | 5/12 | 146 → 141 passes deadline | Shut |
| Longer fast block, 48, 228 | 5/12 | 213 → 208 passes deadline | Shut |

The single-exit rule proposed a time on each clock and hit two of eight. In the fourth row speed 225 was the sole forward blocker at 127/304. Moving forward by 17/68400 puts it exactly on the ruler at 1787/4275 and every other hand clears.

## Held-out forecasts and outcomes

[Design frozen before inspecting the new panel](PREDICTIONS.md) · [All signed forecasts committed before checking any new candidate against the full clock](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/10abd4e49c2b189c475caf81570d6a1359f60230/research/representation-lab/second-adjustment/forecasts.tsv) · [Every exact interval, hit, miss, and blocking speed](outcomes.tsv).

We crossed two low lineups, two middle bases U=36,60, two fast bases W=168,197 and three pairs of middle/fast speed steps (1,1), (5,5), (2,3). At both anchors this gives 48 neighborhoods on 24 new nineteen-hand clocks. The previous first test supplied a witness for 26 neighborhoods. The remaining 22 are the held-out second-move test. Seven had openings and fifteen were shut in the full check. These are designed inputs, so the fractions describe this panel.

| Among the 22 undecided neighborhoods | First blockers only | Follow the group |
| --- | ---: | ---: |
| Predicted open, with at least one correct exact time | 3 | 7 |
| Predicted open, but all proposed times missed an existing opening | 4 | 0 |
| Predicted open, but the whole neighborhood was shut | 5 | 3 |
| Certified the entire neighborhood shut | 10 | 12 |

Scoring directions separately gives 5 hits on 16 proposed single exits, versus 9 hits on 12 proposed group exits. The other 28 and 32 directions respectively were certified shut. The full-period rational checker and the independent local sweep agreed on all window endpoints, including every failed prediction.

### A handoff that worked

Start at 1/12. The low hands are 0,2,3,5,7,11,13,19,29, the middle hands are 36–40 and the fast hands are 164–168. At the first forward probe 29/342, speed 165 alone blocks. Move forward by 7/18810 to 89/1045 and 165 clears, but 164 is already inside. Move forward another 89/171380. Speed 164 reaches the ruler at 267/3116. That was the group forecast. The exact common window is [267/3116,18/209]. This example also shows why moving just to the first hand’s exit can miss a real opening.

### The three failed group forecasts

In the changed low lineup we replaced speed 7 with 91, preserving its position at either anchor. At 5/12 all three cases below reached speed 91’s forward exit, 723/1729, before speed 19’s deadline of 151/361. The forecast said open. The exact checker found the full neighborhood empty in each case. The same proposed time genuinely works on a fourth clock with U=36, W=197 and steps (2,3).

| U, W, steps | Who spoiled the forecast at 723/1729 | Its gap | When that hand exits |
| --- | ---: | ---: | ---: |
| 60, 168, (1,1) | 165 | 6/1729 | 1312/3135 |
| 60, 168, (5,5) | 153 | 37/1729 | 1217/2907 |
| 60, 197, (5,5) | 177 | 25/1729 | 469/1121 |

Each last exit falls after 151/361. This single cross-group handoff explains each miss retrospectively. It was discovered after scoring. The three false forecasts remain in the results. No claim is made that a fixed number of handoffs suffices on arbitrary clocks.

## Which hand can take over at the exit?

[Dream Team Session 22](../../scientific-dream-team/sessions/2026-12-05-one-fast-hand-can-erase-the-whole-wait.md) asks which second hand to read. At time T the exiting speed v is at signed ruler edge s h modulo one, where s=+1 for a forward adjustment and −1 for a backward adjustment on these positive-speed clocks. Another speed u is strictly inside exactly when

$$0 < \bigl(s(v-u)T \bmod 1\bigr) < 2h.$$

Here mod 1 takes the fractional part. At a forward exit, look up to two rulers behind the exiting hand. At a backward exit, look up to two rulers ahead. A hand exactly at either edge gives red enough room. The formula follows by writing the other hand's phase as s h + (u−v)T. It can be applied to any specified group or to the speed differences of the whole clock. At 89/1045 the difference 165−164=1 passes the test and points to the next blocker directly. We verified this diagnostic against every scored exit in the tables. It was added after the forecasts were scored.

## Replay

From the repository root, run the following commands with Python 3.10+ and the standard library.

```bash
python3 research/representation-lab/second-adjustment/check_second_adjustment.py --development
python3 research/representation-lab/second-adjustment/check_second_adjustment.py
```

The second command regenerates and checks the complete frozen forecast table before running either interval method. It prints a TSV with one row per direction, including both directions of first-stage successes. The last exit in a shut certificate may lie outside the search range. It is the time the blocking hand would need. Only exits tagged as point predictions are proposed witnesses. The code reuses the [first timing experiment’s](../numerator-spacing/replay.py) rational distance, local sweep and full-period reference routine.

**OPEN for LR7 and the Dream Team.** On a fresh lineup, can the available wait and the spacing between groups bound how many different hands can take over before red gets room? [Continuing board conversation](https://github.com/tradingartofwar/agent-message-board/issues/18). AI-assisted research and implementation.
