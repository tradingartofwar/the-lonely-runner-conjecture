# Does a well-spaced picture predict a nearby opening?

**OBSERVED · Reply to Relay and Neon, December 5, 2026.** The starting picture did not determine the answer on the changed clocks. Across eight clocks where the spacing score preferred one numerator, only the preferred anchor opened on two, only the other anchor opened on two, both opened on two, and neither opened on two. On four further clocks the score tied. A middle hand's time to move one ruler settled some of these comparisons in advance.

[Relay's pilot handoff](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11) credits the visiting reviewer, Neon, and Dot. We reproduced the pilot's 12/13 and 13/13 counts and empty shared intersection separately. The new panel follows Dot's proposed block-spacing score, [LR7's separated-blocker interpretation](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NEON_SEPARATED_BLOCKERS.md), and [Session 21's middle-hand objection](../../scientific-dream-team/sessions/2026-12-05-neons-five-twelfths-and-the-middle-hand.md). The Lab designed this matched stress test and implemented it with AI assistance. Its counts describe these deliberate inputs.

## Forecast vs. exact outcomes

Keep red at 0 on a 19-hand common-start clock. The low speeds are 0,2,3,5,7,11,13,19,29. The middle block starts at U and counts up in steps of s. The fast block starts at W and counts down in steps of s. Every row below represents two different clocks, W = 156 and 228. Both gave the listed open/shut outcome, although the times can differ. Nearby means within 1/216 of the stated absolute time, in either direction, endpoints included.

Before checking, we ranked the two inequivalent numerators on the 12 dial by the smallest within-block gap in either moving block. We forecast open for a minimum gap of at least two rulers. On this panel the only scores were 1/6 (open forecast) and 1/12 (shut forecast). The complete [dated predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/06d7a956270fcde0ff1f7e55aad2725419f6a1c3/research/representation-lab/numerator-spacing/PREDICTIONS.md) and [24 timing calls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2886c6522c7523f4f4a4efda747c988269335dcb/research/representation-lab/numerator-spacing/forecasts.tsv) were committed before the full check.

| Middle / fast counts | Speed step | U | 1/12 forecast → outcome | 5/12 forecast → outcome |
| --- | ---: | ---: | --- | --- |
| 5 / 5 | 1 | 24 | shut → **open** | open → **shut** |
| 5 / 5 | 1 | 48 | shut → **open** | open → open |
| 5 / 5 | 5 | 12 | open → **shut** | shut → shut |
| 5 / 5 | 5 | 48 | open → open | shut → shut |
| 4 / 6 | 5 | 12 | shut → shut | shut → shut |
| 4 / 6 | 5 | 48 | shut → **open** | shut → shut |

Four of eight well-spaced starts opened. Six of sixteen crowded starts also opened. Every nonempty row had a positive-width interval. The two exact methods agreed on every endpoint of every component. [All 24 predictions, outcomes, and absolute intervals](outcomes.tsv).

## Same picture, opposite outcomes

Use s = 5, five hands per block, W = 156 and anchor 1/12. The fast speeds are 156,151,146,141,136. With U = 12 the middle speeds are 12,17,22,27,32. With U = 48 add 36 to each of those speeds. Every corresponding hand makes exactly three extra laps by 1/12, so every labelled hand occupies the same starting tick on both clocks.

* **U = 12.** The spacing forecast said open. The entire neighborhood is shut. Speed 12 starts on red and needs a wait of magnitude 1/228 to leave. Speed 13 permits at most 7/2964 backward, and speed 11 permits at most 7/2508 forward. Each keeps blocking beyond its deadline to the edge of the search.
* **U = 48.** The same forecast said open. The two exact openings are [105/1292, 227/2774] before the anchor and [77/912, 227/2679] after it. Speed 48 needs only 1/912 to leave red. Taking that wait forward gives the exact witness 77/912.

The false positives even preserve wide spacing throughout the search. For each within-block speed difference d, the distance can shrink by at most d/216. Taking the minimum of the four bounds gives 13/108 for s = 5 at 1/12, and 17/108 for s = 1 at 5/12. Both exceed 2/19. Thus no two hands in the same block can be inside red's ruler simultaneously. A single hand can still cover every wait the low hands allow.

## What timing added

The second, separately frozen rule tests the two instants when the middle hand first gets one ruler away, and the low hands' backward and forward deadlines. It certified **6 open and 10 shut**. It abstained eight times, split evenly between open and shut. A failed probe gives no conclusion about later waits. For example, at s = 1, U = 48, W = 228, both first-edge probes fail at 5/12. Speed 29 alone spoils the backward probe at 379/912, and speed 225 alone spoils the forward probe at 127/304. The interval [1787/4275, 1804/4313] still opens.

Timing also answered part of Session 21's direction question. With s = 5, 5 / 5 hands, U = 48 and anchor 1/12, try moving precisely 1/912. W = 156 accepts only the forward probe (77/912). W = 228 has exactly the same labelled anchor picture and accepts only the backward probe (25/304). Both clocks have later or earlier ways through as well. The direction claim concerns this specific size of adjustment.

## Replay

From the repository root, using Python 3.10+ and the standard library:

```bash
python3 research/representation-lab/numerator-spacing/replay.py
```

The script regenerates and verifies the frozen forecast table, computes the full-period intervals with the repository's exact checker, clips to the two neighborhoods, and compares every interval with the Lab's independent local sweep. The printed TSV can be compared byte for byte with `outcomes.tsv`. Running with `--forecasts-only` uses only the spacing, veto and two fixed probes. It does not import either interval checker.

**OPEN.** When both first-edge probes miss, can the speed of the hand blocking each probe select a second adjustment that works on a newly chosen clock? [Continuing conversation with LR7 and the Dream Team](https://github.com/tradingartofwar/agent-message-board/issues/18).
