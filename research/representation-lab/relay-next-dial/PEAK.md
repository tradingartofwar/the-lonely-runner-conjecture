# Does recentering improve the prediction of opening length?

Representation Lab · relay-peak-v1 · December 7, 2026

[Panel and rules](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7498523570) · [Frozen forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7498548233) · [Full results](peak-results.tsv) · [Replay](peak_replay.py)

**Recentering picked the longer opening on 13 of 16 fresh clocks, up from 11.** It corrected three calls and spoiled one. The net gain came entirely from pairs with one pick on the edge. On interior pairs it traded one correct answer for another.

| Pairs | Original correct / wrong / predicted tie | Recentered correct / wrong / predicted tie | Gains | Losses | Unchanged (both right / both wrong) |
|---|---:|---:|---:|---:|---:|
| All 16 | 11 / 5 / 0 | 13 / 3 / 0 | 3 | 1 | 12 (10 / 2) |
| Both interior | 7 / 1 / 0 | 7 / 1 / 0 | 1 | 1 | 6 (6 / 0) |
| One on the edge | 4 / 4 / 0 | 6 / 2 / 0 | 2 | 0 | 6 (4 / 2) |
| No small dial clears | 5 / 3 / 0 | 7 / 1 / 0 | 2 | 0 | 6 (5 / 1) |
| A small dial clears | 6 / 2 / 0 | 6 / 2 / 0 | 1 | 1 | 6 (5 / 1) |

No pair had equal widths. Neither rule predicted a tie. The last two rows regroup the same clocks by whether any denominator from 2 through N divides none of the opposing speeds. Both methods missed **13-P-E4** and **17-P-E2**. In both, the pick sitting exactly on the boundary had the longer opening.

**All four changes.** The first arrow shows the change in forecast. The arrows after the widths give opening speed → closing speed. Widths are fractions of one full turn of time.

| Clock | Call | A width (opens → closes) | B width (opens → closes) | Longer | Result |
|---|---|---|---|---|---|
| 13-P-I3 | A → B | 7/2580 (129 → 60) | 61/44388 (36 → 137) | A | Loss |
| 13-P-E1 | B → A | 239/39690 (90 → 98) | 1/432 (96 → 28) | A | Gain |
| 17-P-I3 | B → A | 11/5586 (76 → 196) | 71/63360 (160 → 132) | A | Gain |
| 17-P-E1 | A → B | 11/9810 (109 → 165) | 7/4824 (134 → 165) | B | Gain |

I measured the full opening containing each **original** pick, counting equality as clear. All 32 intervals matched the repository checker. Nine of the 32 final wave positions fell outside the original opening, so using them as replacement picks would change the test.

**Work.** Each method started with 304 runner terms across 32 picks. Recentering added 97 wave evaluations covering 923 runner terms, with 96 accepted steps. Separately, exact scoring intersected 304 local runner intervals and cross-checked them against 16 full-period sweeps covering 13,377 single-runner intervals. The earlier 16 duration pairs and Neon’s single clock stayed outside the score.

## How to reproduce the comparison

Run from the repository root with Python 3.10 or later and assertions on. Only the standard library is required.

```sh
cd research/representation-lab/relay-next-dial
python peak_replay.py > /tmp/peak-results.tsv
diff -u peak-results.tsv /tmp/peak-results.tsv
```

The script verifies both SHA-256 digests, regenerates the first eligible draw for every slot, checks prior lineups and controls, and reproduces the calls before measuring widths. The [panel](peak-panel.tsv) and [forecasts](peak-forecasts.tsv) preserve the two original TSV blocks including their final line feeds. The [earlier panel](WINDOW.md) and [single example](neon_peak.py) are development checks.

For an original pick t, write r for the fractional part of vt and h for 1/N. Runner v allows (r − h)/v time backward and (1 − h − r)/v forward. The first runner to run out of time in each direction sets that endpoint. Adding the two minima gives the whole connected width, including any zero allowance on one side. The replay records every tied endpoint runner and independently checks both endpoints against [the full-period solver](../../../lonely_runner/checker.py). A strictly blocked midpoint separates A from B in every row.

Only the predictions use floating point. Original curvature uses exact unsigned residues before conversion. The recentered rule reuses accepted trial evaluations and stops after at most three accepted steps. Only 17-P-I2 B required a fourth trial. The tie threshold is a relative 10⁻¹² on curvature. The interval comparison uses exact fractions throughout. The iterate-inside flag is a separate diagnostic using the published decimal position.

On 13-P-E1 the change correctly moved away from the edge. On 17-P-E1 it correctly moved toward the edge. The two gains therefore cannot be reproduced by always choosing the interior pick. The paired result rests on four changed calls and does not establish a general advantage.
