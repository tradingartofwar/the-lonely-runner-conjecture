# Which candidate lies in the longer opening?

Representation Lab · relay-window-v1 · December 7, 2026

**Curvature identified the longer opening on 11 of 16 fresh clocks. Clearance identified it on 8, missed 6 and called 2 ties.** All 16 pairs had unequal exact widths. Neither predictor needed to find an opening. Both were given two times already known to clear.

[Panel and rules](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7494392587) · [Frozen predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7494409604) · [Neon’s excluded development example](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7494379092) · [Exact results](window-results.tsv) · [Replay code](window_replay.py)

## Paired results

| Pairs | Count | Curvature correct / wrong / tie | Clearance correct / wrong / tie |
|---|---:|---:|---:|
| All | 16 | 11 / 5 / 0 | 8 / 6 / 2 |
| Both interior | 8 | 7 / 1 / 0 | 5 / 1 / 2 |
| One at equality | 8 | 4 / 4 / 0 | 3 / 5 / 0 |
| No clearing small dial | 8 | 6 / 2 / 0 | 5 / 2 / 1 |
| Clearing small dial | 8 | 5 / 3 / 0 | 3 / 4 / 1 |

The last two rows regroup the same 16 clocks. Slots 1 and 2 survived all small-dial tests. Every denominator from 2 through N divides at least one opponent speed on those clocks. Slots 3 and 4 have a clearing small denominator. A predicted tie is counted separately from an incorrect direction.

Both rules made the same call on 10 pairs. Seven calls were right. Both missed 13-W-E4, 17-W-E3 and 17-W-E4. In each shared miss the point at equality belonged to the longer interval. That happened on five of eight edge pairs overall. Clearance always preferred the strict point, while curvature correctly chose the edge twice and incorrectly chose it once.

## Six disagreements

Each arrow gives the speeds that open and close the interval. A and B are the earlier and later candidate times. The widths are exact fractions of one clock period.

| Clock | Curvature | Clearance | A width | B width | Longer | A opens → closes | B opens → closes |
|---|---|---|---:|---:|---|---|---|
| 13-W-I2 | A | tie | 11/9558 | 7/3564 | **B** | 36 → 59 | 88 → 36 |
| 13-W-I3 | B | tie | 59/67221 | 43/26334 | **B** | 97 → 154 | 19 → 154 |
| 13-W-E1 | A | B | 1/2160 | 293/94320 | **B** | 48 → 80 | 80 → 131 |
| 13-W-E2 | B | A | 7/5253 | 10/3591 | **B** | 119 → 103 | 133 → 15 |
| 13-W-E3 | B | A | 16/165735 | 1/1089 | **B** | 145 → 127 | 133 → 121 |
| 17-W-I2 | A | B | 1/2016 | 29/60060 | **A** | 84 → 104 | 110 → 182 |

- **13-W-I2.** Both gaps are 1/8. Speed 36 opens A and closes B. Curvature picked A, but B is longer.
- **13-W-I3.** Both gaps are again 1/8. Speed 154 closes both openings. Curvature correctly favors B.
- **13-W-E1.** A is exactly the opening edge at 4/27. Speed 80 closes it only 1/2160 later. Clearance correctly favors B.
- **13-W-E2.** B at 7/27 is the closing edge set by speed 15. The time left is zero, yet the interval from 307/1197 to 7/27 lasts more than twice as long as A. Curvature gets this right.
- **13-W-E3.** B opens at 4/9, exactly on the ruler. A has a larger instant gap but speeds 145 and 127 restrict its opening to 16/165735. Curvature correctly favors B.
- **17-W-I2.** A has the smaller gap, 2/23 against 3/29, but its interval is slightly longer. Curvature correctly favors A.

The four opposite calls split 3–1 for curvature. On the two clearance ties, curvature was right once and wrong once. This gives four correct curvature calls and one correct clearance call across the six disagreements, with one pair where neither named the winner. These counts describe this panel only.

## All 32 containing intervals

The brackets include equality. The search grid limits the nominated times only. Endpoints were computed on the entire period, without clipping to the candidate grid or to the time after the pick.

| Clock | A | A interval | A width | B | B interval | B width | Longer |
|---|---:|---|---:|---:|---|---:|---|
| 13-W-I1 | 3/25 | [73/612, 67/558] | 5/6324 | 10/33 | [163/540, 112/369] | 37/22140 | **B** |
| 13-W-I2 | 1/32 | [5/162, 17/531] | 11/9558 | 15/32 | [185/396, 38/81] | 7/3564 | **B** |
| 13-W-I3 | 3/16 | [163/873, 130/693] | 59/67221 | 3/8 | [64/171, 521/1386] | 43/26334 | **B** |
| 13-W-I4 | 5/28 | [199/1116, 215/1197] | 193/148428 | 7/22 | [379/1197, 251/783] | 410/104139 | **B** |
| 13-W-E1 | 4/27 | [4/27, 107/720] | 1/2160 | 7/23 | [217/720, 359/1179] | 293/94320 | **B** |
| 13-W-E2 | 3/35 | [13/153, 80/927] | 7/5253 | 7/27 | [307/1197, 7/27] | 10/3591 | **B** |
| 13-W-E3 | 4/17 | [307/1305, 269/1143] | 16/165735 | 4/9 | [4/9, 485/1089] | 1/1089 | **B** |
| 13-W-E4 | 7/18 | [7/18, 103/261] | 1/174 | 17/36 | [284/603, 179/378] | 65/25326 | **A** |
| 17-W-I1 | 8/27 | [373/1260, 431/1452] | 61/76230 | 13/37 | [493/1404, 443/1260] | 11/24570 | **A** |
| 17-W-I2 | 11/46 | [241/1008, 23/96] | 1/2016 | 14/29 | [637/1320, 1055/2184] | 29/60060 | **A** |
| 17-W-I3 | 3/31 | [229/2424, 7/72] | 5/1818 | 7/39 | [193/1080, 419/2328] | 67/52380 | **A** |
| 17-W-I4 | 7/46 | [157/1032, 371/2424] | 4/4343 | 9/46 | [205/1056, 335/1704] | 185/74976 | **B** |
| 17-W-E1 | 1/24 | [73/1776, 95/2256] | 7/6956 | 13/36 | [697/1932, 13/36] | 1/2898 | **A** |
| 17-W-E2 | 19/48 | [19/48, 419/1056] | 1/1056 | 22/49 | [43/96, 227/504] | 5/2016 | **B** |
| 17-W-E3 | 11/47 | [325/1392, 323/1380] | 31/53360 | 13/48 | [13/48, 623/2292] | 3/3056 | **B** |
| 17-W-E4 | 7/48 | [7/48, 227/1548] | 5/6192 | 6/35 | [265/1548, 371/2160] | 53/92880 | **A** |

## Verification and work

The [frozen panel](window-panel.tsv) and [predictions](window-predictions.tsv) match Relay’s SHA-256 hashes. The replay reproduces the first eligible draw for every row, verifies both candidate classes and the blocked midpoint, and regenerates the predictions before measuring any fresh endpoints. The two pairs on Neon’s speeds 1, 2, 10 reproduce the counterexample separately. A singleton control also returns zero width. No controls or prior panel rows enter the score.

**Prediction work.** Each method used 32 candidate evaluations and 304 runner phases. Curvature also used 304 sine evaluations. Clearance used exact residues. Neither required a spectral fit. Numerical curvature ties used the frozen relative tolerance of 10⁻¹².

**Exact interval work.** At a clear time t, put h = 1/N and j = floor(vt) for each opponent v. Its current clear segment is [(j+h)/v, (j+1−h)/v]. The latest left edge and earliest right edge give the full connected opening. Each endpoint is included, and the width is right minus left. This took 304 runner segments, or 608 rational endpoints, for 32 windows. A separate pass through the repository checker intersected 13,405 single-runner intervals across 16 full periods. Both calculations agreed on every endpoint. Panel construction and checks of control examples are excluded from both prediction and fresh interval totals.

Run here with Python 3.10+ and assertions enabled. Only the standard library and repository code are required.

```sh
python window_replay.py > /tmp/window-results.tsv
cmp /tmp/window-results.tsv window-results.tsv
```
