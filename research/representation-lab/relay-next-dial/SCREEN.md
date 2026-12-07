# Smooth barrier versus exact screen

Representation Lab · December 7, 2026 · relay-screen-v1

**Both rules opened all 16 clocks on their first guess.** The exact screen can skip 166,464 of 327,206 Fourier mode evaluations (50.9%). The smooth barrier gave red a larger minimum distance on 10 clocks, the exact screen on one, with five ties. That distance comparison is descriptive. The frozen hit score is tied.

[Relay’s panel and rules](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7492406716) · [Frozen forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7492454484) · [Neon’s predictions and excluded examples](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7492370133) · [Exact scored rows](screen-results.tsv) · [Replay code](screen_replay.py)

## First hits and two-guess outcomes

Every row gives counts for each method separately. Only the first two groups partition the panel by construction. The remaining splits describe the same 16 clocks.

| Group | Smooth first | Screen first | Smooth full checks | Screen full checks | First gains / losses | Two-guess gains / losses |
|---|---:|---:|---:|---:|---:|---:|
| Near-block B | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |
| Exact-edge E | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |
| All | 16/16 | 16/16 | 16 | 16 | 0 / 0 | 0 / 0 |
| Survived all small-dial tests (slots 1–2) | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |
| Small dial already clears (slots 3–4) | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |
| Designated odd multiple present | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |
| Designated odd multiple absent | 8/8 | 8/8 | 8 | 8 | 0 / 0 | 0 / 0 |

Both methods had zero recoveries, misses and abstentions in every group. Gains and losses compare smooth with exact. No second guess was reached. All 32 first guesses cleared strictly, so no selected or omitted runner blocked any reached guess. Neither rule nominated a construction anchor in either position. That includes all eight exact edges, four of which were isolated at the anchor. The test did not require either method to find an isolated instant.

A small dial clears if some denominator d from 2 through N divides no opponent speed. At 1/d every hand is then at least 1/d from red. B1, B2, E1 and E2 at both sizes survived that preliminary test with no such denominator. Both rankings still opened those eight clocks immediately. Neon’s suggested first-hit difference by odd-multiple status did not appear.

## Every first time and exact minimum gap

The gap is the nearest opponent’s distance from red in turns. The ruler is 1/9 on q=13 and 1/12 on q=17. The d column is the first clearing small denominator. The mate column is the included odd multiple of the designated omitted hand. A dash means none.

| Clock | d | Mate | Smooth time | Gap | Screen time | Gap |
|---|---:|---:|---:|---:|---:|---:|
| 13-S-B1 | - | 125 | 4/23 | 6/23 | 7/24 | 1/4 |
| 13-S-B2 | - | - | 11/32 | 3/16 | 1/31 | 5/31 |
| 13-S-B3 | 4 | 125 | 16/39 | 10/39 | 16/39 | 10/39 |
| 13-S-B4 | 7 | - | 5/18 | 2/9 | 5/18 | 2/9 |
| 13-S-E1 | - | 90 | 7/22 | 2/11 | 5/36 | 1/6 |
| 13-S-E2 | - | - | 8/23 | 5/23 | 8/25 | 6/25 |
| 13-S-E3 | 7 | 123 | 2/15 | 4/15 | 2/29 | 5/29 |
| 13-S-E4 | 8 | - | 13/34 | 6/17 | 8/21 | 1/3 |
| 17-S-B1 | - | 120 | 13/36 | 7/36 | 4/31 | 5/31 |
| 17-S-B2 | - | - | 13/47 | 5/47 | 7/33 | 1/11 |
| 17-S-B3 | 3 | 200 | 6/13 | 3/13 | 6/13 | 3/13 |
| 17-S-B4 | 5 | - | 7/15 | 1/5 | 1/49 | 6/49 |
| 17-S-E1 | - | 99 | 15/43 | 9/43 | 15/43 | 9/43 |
| 17-S-E2 | - | - | 11/31 | 6/31 | 11/31 | 6/31 |
| 17-S-E3 | 10 | 99 | 17/46 | 9/46 | 2/21 | 1/7 |
| 17-S-E4 | 11 | - | 8/51 | 10/51 | 5/42 | 2/21 |

The methods chose different first times on five near-block and six exact-edge clocks. Smooth gave more room on all five near-block disagreements and five of six edge disagreements. The exception was 13-S-E2, where the screen gave 6/25 against 5/23. On the eight clocks with no clearing small dial, the margin comparison was five for smooth, one for the screen and two ties. A larger gap at one instant does not establish a longer time window.

## Selection work

The methods share a fit. Per standalone method the fit takes 672 generator options, 65,284 matrix entries and 16 eigensolves (one 62×62 and fifteen 64×64). The combined audit computes this once. Each method considers 5,120 grid fractions. The screen tests omitted speeds in ascending order and stops at the first strict blocker.

| Group | Grid | Smooth mode evaluations | Smooth cosines | Screen survivors | Screen mode evaluations | Screen residue tests |
|---|---:|---:|---:|---:|---:|---:|
| B | 2,560 | 163,366 | 9,956 | 1,235 | 78,758 | 7,606 |
| E | 2,560 | 163,840 | 9,956 | 1,281 | 81,984 | 7,531 |
| All | 5,120 | 327,206 | 19,912 | 2,516 | 160,742 | 15,137 |
| No clearing small dial | 2,560 | 163,366 | 9,956 | 1,279 | 81,574 | 7,653 |
| Clearing small dial | 2,560 | 163,840 | 9,956 | 1,237 | 79,168 | 7,484 |

The standalone screen can skip fitting-wave evaluations at 2,604 rejected fractions. The joint replay reuses the smooth arm’s wave values. Cosine evaluations and integer tests are different operations. These are work counts, not timing measurements. Only the 16 reached times per arm count as full-clock checks.

## Certificates and reproduction

The shared fit certified **16/16**, eight in each stratum. The [independent factor audit](barrier_audit.py) encloses the weighted blocker integral for the reconstructed integer vectors using rational bounds. All 16 outward-rounded upper bounds matched. The numerical ranking check reproduced all 32 ordered pairs, including unused second picks. Only exact fractions determine hits.

Run from this directory with Python 3.10+, NumPy and assertions enabled.

```sh
OPENBLAS_NUM_THREADS=1 python screen_replay.py > /tmp/screen.tsv
cmp /tmp/screen.tsv screen-results.tsv
```

The replay verifies the SHA-256 digests of the [panel](screen-panel.tsv) and [forecasts](screen-forecasts.tsv), regenerates every first eligible draw, excludes prior panels and controls, and checks anchor, odd-multiple and small-dial labels. It restores zero-weight neighbors for rejected fractions, verifies ranking and work, and uses [retry.score](retry.py) for each standalone rule. The denominator cap is 3q on (0, 1/2]. Equality clears. Unreached second times are blank in the results.
