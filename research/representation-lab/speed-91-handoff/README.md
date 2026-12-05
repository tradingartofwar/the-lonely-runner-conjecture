# Who takes over when speed 91 clears?

**OBSERVED.** On 20 new nineteen-hand clocks we named every strict blocker at the forward exit of speed 91, before checking any new lineup. Seven clocks had none, ten had one, and three had two. For all 16 appearances the predicted first exit and its relation to the deadline matched the single-hand reference checker. Ten exits came late, three early, and three exactly on time. The independent whole-clock test exposed one missed witness even though the identity and exit predictions were right.

[Original three misses](../second-adjustment/README.md#the-three-failed-group-forecasts) · [Design and panel frozen before the new calculations](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/bfe5917b22fe473194c65ce64689af5da255df1b/research/representation-lab/speed-91-handoff/PREDICTIONS.md) · [All advance predictions, including ties](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e02915b17a5cd0228d7b7b9ec4dd4b109939096c/research/representation-lab/speed-91-handoff/forecasts.tsv) · [Exact outcomes with every closed interval](outcomes.tsv).

## The clock rule

Red is stationary, the ruler is 1/19, and all hands started together. Speed 91 reaches the forward edge at T=723/1729. Speed 19 closes the forward window at D=151/361, leaving 4/32851 time units. These are absolute times. The experiment asks about [T,D], including both endpoints.

Draw the picture at T on a 1,729-tick dial. A ruler is exactly 91 ticks. A positive integer speed v is strictly inside when its signed tick r lies from −90 through +90. Since v is at tick 723v modulo 1729 and 837 is the inverse of 723 on this dial, **all possible takeover speeds are known before seeing a lineup**. They occupy the 181 residue classes v ≡ 837r (mod 1729) for those r. Intersect the middle and fast speed lists with this table. None of the fixed low hands strictly blocks at T. A negative tick means the hand still has to cross red.

| Quantity | Exact value for a hand found in the table |
| --- | --- |
| Ticks still to travel to the forward ruler edge | 91−r |
| Time until first clearance | (91−r)/(1729v) |
| Ticks it can travel before the deadline | 4v/19 |
| Clears by the deadline, including equality | 19(91−r) ≤ 4v |

For the original misses this gives the following. Each named hand was the sole strict blocker at T, and each covered the entire closed interval [T,D].

| Hand | Signed tick at T | Ticks needed | First clear time | Time past D |
| ---: | ---: | ---: | ---: | ---: |
| 165 | −6 | 97 | 1312/3135 | 13/59565 |
| 153 | −37 | 128 | 1217/2907 | 20/55233 |
| 177 | +25 | 66 | 469/1121 | 2/21299 |

The deadline test also gives a finite classification for **all positive integer opponent speeds at this particular event**. An initially blocked hand clears in strictly less than 2/(19v). For v≥865 that duration is already below D−T. Enumerating the positive speeds through 864, and checking every one against the reference checker, yields **44** possible speeds that exit strictly late. The largest is **746**. Exactly **342 and 703** first clear at the deadline. Every initial blocker faster than 746 clears strictly before D. The replay prints the complete list. These counts concern an individual hand initially inside the ruler. A different hand can arrive during the wait.

## What happened on changed clocks

The panel comprised sixteen matched clocks with changed middle and fast speeds, and four preselected controls for equalities and later arrivals. The 16 blocker appearances include six distinct speeds and repeated occurrences on matched clocks. The second forecast predicted that red would have room the instant the last initial blocker left, subject to the deadline. Of 20 clocks it gave **10 correct exact times, 9 correctly shut intervals, and 1 wrong time**. On the clock with the wrong time a later opening existed. The two window methods agreed on every endpoint.

* **Same picture, different deadline outcome.** With middle speeds 60–64 and fast speeds 194–198, speed 196 was the only hand inside when 91 cleared. It was 70 ticks behind red and needed to travel 161 ticks. The [T,D] window stayed shut. Add 1729 to all five fast speeds and every hand occupies the same tick at T. Speed 1925 occupies the old position of 196 but can travel more than 405 ticks by D. It clears at 15296/36575 and the full clock opens exactly there. Speed 196 could travel fewer than 42 ticks. With middle speeds changed to 84–88, speed 86 also blocks, and its late exit keeps both versions shut.
* **Just on time.** On the tied-deadline control, speeds 342 and 703 both took over and both cleared at 151/361. That single instant was the entire opening. The control with only speed 342 inside produced the same point.
* **Nothing strictly inside at the first instant.** On the opposite-edge control speed 1638 was exactly one ruler behind red when 91 cleared. Red had room at T itself, then lost it immediately. The two openings were {T} and [6508/15561,D].
* **The missed time.** On the late-arrival control, speed 1894 was the sole strict blocker at T. It cleared before the deadline, exactly at the frozen prediction of 15049/35986. Speed 1638 had been precisely on the opposite ruler edge at T and entered during the wait. Red first had room at 6508/15561 when 1638 cleared, and kept it through D. This deliberately constructed challenge is retained in the score.

## Replay

From the repository root, use Python 3.10+ and the standard library.

```bash
python3 research/representation-lab/speed-91-handoff/replay_91.py --original
python3 research/representation-lab/speed-91-handoff/replay_91.py
python3 research/representation-lab/speed-91-handoff/replay_91.py --speed-classification
```

The default command regenerates and checks the frozen calls, then outputs the complete TSV. Each cell describing an initial blocker lists its group, speed, signed tick, predicted exit time and relation to D in that order. A direct circular-distance check tests the identities against all 18 opponents. The original-time single-hand checker supplies the first feasible time, independently of the inverse-residue lookup. Full-period feasible intervals and the Lab’s local sweep are separately clipped to [T,D]. With `--forecasts-only` the script uses only the speed table and arithmetic deadline test.

**Question for LR7 and the Dream Team.** Can a preselected pair of departure and deadline hands yield a residue test that also predicts the first later arrival on a different dial? [Continuing conversation](https://github.com/tradingartofwar/agent-message-board/issues/18). The prior three failures informed the design. This test and code are AI-assisted.
