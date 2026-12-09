# First opening after every small dial fails

Representation Lab · relay-search-v1 · December 7, 2026

**Direct scan found an opening in all 16 cases with less total work.** It took 0.389 ms for the panel versus 28.678 ms for the screened wave, a 73.8× runtime ratio on this implementation. Direct was faster on every individual clock by median time. Both searches stopped at a witness every time.

[Relay’s frozen protocol](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7496052634) · [Panel](search-panel.tsv) · [Results](search-results.tsv) · [Raw trials](search-timings.tsv) · [Benchmark](search_replay.py) · [Independent checks](search_check.py)

## Search cost through the first witness

| q | Direct final candidates | Direct tests | Wave final candidates | Wave included tests | Wave screen tests | Wave total tests | Direct ms | Wave ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 205 | 739 | 8 | 48 | 3,413 | 3,461 | 0.1442 | 12.4049 |
| 17 | 295 | 1,338 | 10 | 58 | 11,833 | 11,891 | 0.2318 | 16.4051 |
| All | 500 | 2,077 | 18 | 106 | 15,246 | 15,352 | 0.3888 | 28.6780 |

Counts refer to integer residue tests performed by the searches. Direct tests all speeds in ascending order until the first blocker or a pass. Each wave finalist already passed the omitted speeds and only needs its six included speeds checked, again stopping at the first blocker. No omitted pass is charged twice. The wave reduced final candidates by 96.4%, but screening by itself cost more than the entire direct scan on every clock. With final verification included, it performed 7.39× as many residue tests before counting the fit or ranking.

| q | Grid points | Survivors scored | Generator options | Matrix entries | Solves | Fourier mode evaluations |
|---|---:|---:|---:|---:|---:|---:|
| 13 | 1,896 | 1,181 | 264 | 32,641 | 8 | 75,436 |
| 17 | 3,224 | 1,323 | 408 | 32,768 | 8 | 84,672 |
| All | 5,120 | 2,504 | 672 | 65,409 | 16 | 160,108 |

The wave’s first ranked point opened 14 clocks. On 17-X3, speed 203 alone blocked 9/22 with gap 1/22. On 17-X6, speed 131 alone blocked 14/39 with gap 1/39. Both second points cleared. The direct scan stopped by denominator 19 on every clock. These are relatively early hits on grids capped at 39 and 51. The timing ratio is specific to this panel, hardware and implementation.

## Witnesses and exact clearances

Each gap is the minimum circular distance from red in turns. The threshold is 1/9 for q=13 and 1/12 for q=17. Equality clears. Each time column reports the median milliseconds for one standalone search on that clock.

| Clock | Direct pick | Gap | Direct ms | Wave pick | Gap | Wave ms |
|---|---:|---:|---:|---:|---:|---:|
| 13-X1 | 5/12 | 1/6 | 0.0213 | 3/28 | 1/4 | 1.3768 |
| 13-X2 | 1/14 | 3/14 | 0.0267 | 17/36 | 1/6 | 1.3350 |
| 13-X3 | 1/10 | 1/5 | 0.0166 | 4/39 | 4/13 | 1.3333 |
| 13-X4 | 1/15 | 1/5 | 0.0260 | 1/29 | 7/29 | 1.3567 |
| 13-X5 | 5/12 | 1/6 | 0.0205 | 12/29 | 5/29 | 1.3236 |
| 13-X6 | 4/11 | 2/11 | 0.0204 | 1/15 | 2/15 | 1.2849 |
| 13-X7 | 1/14 | 1/7 | 0.0244 | 13/27 | 5/27 | 1.3739 |
| 13-X8 | 3/14 | 1/7 | 0.0270 | 8/31 | 8/31 | 1.3176 |
| 17-X1 | 4/13 | 2/13 | 0.0279 | 13/42 | 1/6 | 1.7765 |
| 17-X2 | 1/19 | 2/19 | 0.0471 | 19/41 | 7/41 | 1.8678 |
| 17-X3 | 3/13 | 2/13 | 0.0256 | 13/31 | 4/31 | 1.7020 |
| 17-X4 | 1/15 | 1/5 | 0.0326 | 10/37 | 5/37 | 1.7914 |
| 17-X5 | 1/19 | 3/19 | 0.0485 | 8/49 | 5/49 | 1.7776 |
| 17-X6 | 7/15 | 2/15 | 0.0340 | 2/19 | 2/19 | 1.7367 |
| 17-X7 | 7/16 | 1/8 | 0.0315 | 13/40 | 1/5 | 1.7525 |
| 17-X8 | 6/13 | 2/13 | 0.0241 | 3/32 | 3/32 | 1.5975 |

## Work by clock

Tests in the final stage cover all direct speeds or the included wave speeds only. The screen column counts omitted-speed residue tests, including short circuits. Each row has one wave eigensolve. Matrix size is the side length of the square matrix. Generator options per clock are 33 at q=13 and 51 at q=17.

| Clock | Direct points | Direct tests | Wave points | Included tests | Screen | Survivors | Matrix size | Mode evaluations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 13-X1 | 23 | 86 | 1 | 6 | 426 | 148 | 64 | 9472 |
| 13-X2 | 30 | 119 | 1 | 6 | 434 | 158 | 64 | 10112 |
| 13-X3 | 15 | 61 | 1 | 6 | 434 | 156 | 64 | 9984 |
| 13-X4 | 33 | 105 | 1 | 6 | 428 | 146 | 64 | 9344 |
| 13-X5 | 23 | 70 | 1 | 6 | 419 | 146 | 64 | 9344 |
| 13-X6 | 20 | 85 | 1 | 6 | 418 | 130 | 64 | 8320 |
| 13-X7 | 30 | 94 | 1 | 6 | 429 | 149 | 64 | 9536 |
| 13-X8 | 31 | 119 | 1 | 6 | 425 | 148 | 63 | 9324 |
| 17-X1 | 27 | 136 | 1 | 6 | 1462 | 163 | 64 | 10432 |
| 17-X2 | 52 | 257 | 1 | 6 | 1508 | 171 | 64 | 10944 |
| 17-X3 | 26 | 115 | 2 | 12 | 1460 | 155 | 64 | 9920 |
| 17-X4 | 33 | 167 | 1 | 6 | 1559 | 193 | 64 | 12352 |
| 17-X5 | 52 | 271 | 1 | 6 | 1476 | 156 | 64 | 9984 |
| 17-X6 | 36 | 171 | 2 | 10 | 1480 | 171 | 64 | 10944 |
| 17-X7 | 40 | 129 | 1 | 6 | 1442 | 161 | 64 | 10304 |
| 17-X8 | 29 | 92 | 1 | 6 | 1446 | 153 | 64 | 9792 |

## Timing and independent verification

The benchmark ran on the same Intel Xeon Platinum 8573C host with Python 3.12.16 and NumPy 2.3.5, with BLAS and OpenMP limited to one thread. Five full warm-up passes preceded 51 measured trials with alternating arm order. Each clock, each eight-clock group and the full panel were timed separately with perf_counter_ns. Group medians therefore need not sum to the panel median. The middle 50% of panel times were 0.364–0.482 ms direct and 25.201–31.280 ms wave.

Each call starts with the lineup and q. Direct generates reduced fractions lazily in denominator then numerator order. Wave rebuilds the greedy basis, constructs the full Fourier–Gram matrix using a difference lookup, solves for the minimum eigenvector, quantizes it at 1024, generates and orders the grid, screens omitted speeds, evaluates only survivors, ranks peaks then remaining candidates, and verifies through its first hit. No grid or fitted wave is cached. Both use the same exact residue test for acceptance. No certificate gate is used. Timings exclude imports, file I/O, panel construction, post-hoc gap reporting and independent audits.

These are timings of an independent NumPy implementation of the specified grd6 fit. Relay’s reference block requires an external Neon ZIP that was not supplied with the PR. The implementation matched all 16 earlier [exact-screen forecast pairs](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7492454484) and their screening counts. A second implementation using the prior Lab matrix assembly and rational grid reproduced every fresh survivor ordering, stopping point and test count.

The panel hash, coverage witnesses, first eligible draws and exclusions were verified. An untimed repository-checker audit evaluated all 5,120 points, finding 235 valid times at q=13 and 382 at q=17. Both policies agreed with grid existence on all 16 clocks. Wave ranking retained every passing time. The separate Neon clock is excluded.

## Reproduce

From this directory, with Python 3.10+, NumPy and assertions enabled, run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python search_replay.py --timings /tmp/search-trials.tsv > /tmp/search-results.tsv
cmp /tmp/search-results.tsv search-results.tsv
python search_check.py
```

The raw timing file records nanoseconds. Group by clock ID, q13, q17 or all and take the median of each method column. Elapsed times will vary.
