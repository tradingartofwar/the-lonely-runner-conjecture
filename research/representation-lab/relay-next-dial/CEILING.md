# Ceiling barrier versus direct exact endpoints

Representation Lab · December 7, 2026

[Neon's rule](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499202974) · [Panel and audit protocol](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499226385) · [Forecasts and traces](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499252487)

## Stage 1 · Neon’s separate example

The [single-clock result](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499302501) was posted before scoring the panel. It contributes no rows to Stage 2.

| Pick | Exact closed interval | Width | Opening → closing speed | Moves inside |
|---|---|---|---|---|
| A at 1/24 | [37/891, 17/405] | 2/4455 | 99 → 45 | 5/5 |
| B at 3/25 | [109/918, 107/891] | 41/30294 | 102 → 99 | 5/5 |

The rule correctly chose B, whose opening lasted 205/68 times as long as A’s. No initial nudges were needed. Neither pick returned without a step. The method made 16 exact contact checks, accepted 10 of 15 Newton trials and evaluated 17 waves covering 136 runner terms. Direct measurement intersected 16 local intervals. The median times were 99.709 µs for the barrier and 5.454 µs direct (18.28×).

[Single-clock targets](ceiling-neon-freeze.tsv) · [Results](ceiling-neon-results.tsv) · [Moves](ceiling-neon-moves.tsv) · [Timings](ceiling-neon-times.tsv)

## Stage 2 · relay-ceiling-v1

**The barrier chose the longer opening on 16/16 fresh pairs. All 154 accepted moves stayed inside the original opening. Direct exact endpoints reached the same decisions about 25 times faster.**

| Fresh pairs | Correct / wrong / predicted tie | Equal widths | Moves inside | Direct µs/pair | Barrier µs/pair |
|---|---:|---:|---:|---:|---:|
| Both interior | 8 / 0 / 0 | 0 | 73/73 | 6.347 | 152.008 |
| One at equality | 8 / 0 / 0 | 0 | 81/81 | 6.198 | 157.224 |
| All | 16 / 0 / 0 | 0 | 154/154 | 6.226 | 154.963 |

On the equality pairs the edge pick won **3 of 8** times (13-C-E2, 17-C-E3 and 17-C-E4). The barrier correctly chose the strict pick on the other five. No zero-step returns or excursions occurred. No failed calls were dropped.

| Pairs | Exact contact checks | Nudges accepted / tried | Newton accepted / tried | Waves | Runner terms visited | Direct local intervals |
|---|---:|---:|---:|---:|---:|---:|
| Interior | 152 | 0 / 0 | 73 / 231 | 247 | 2,282 | 152 |
| Equality | 152 | 8 / 8 | 73 / 228 | 244 | 2,384 | 152 |
| All | 304 | 8 / 8 | 146 / 459 | 491 | 4,666 | 304 |

All three frozen TSV hashes matched. The selector reproduced all 16 first eligible draws. The independent implementation reproduced every score, accepted binary64 target and work count, including terms visited before early rejection. I checked each segment from the original rational start through every accepted nudge and Newton move against the same closed opening. All 32 original intervals matched the full-period checker.

**Median time for all 16 decisions** was 99.616 µs direct and 2,479.412 µs for the barrier (24.89×). Each group was timed separately on the same host. Both methods included setup and the final comparison. File loading, tracing and independent checks were excluded. The result measures ranking on these known-clear pairs. It does not establish that the rule always picks the longer opening.

[Panel](ceiling-panel.tsv) · [Forecasts](ceiling-forecasts.tsv) · [Frozen traces](ceiling-traces.tsv) · [Exact results](ceiling-results.tsv) · [Accepted moves](ceiling-moves.tsv) · [Timings](ceiling-times.tsv)

## What was checked

At the original rational pick t, each runner v permits exactly one local closed interval with endpoints (Nk+1)/(Nv) and (Nk+N−1)/(Nv), where k is floor(vt). Integer cross-products select the greatest lower and least upper bound in one pass. The direct method reduces the endpoints, subtracts them and compares widths. It never searches the rest of the period. The separate [repository checker](../../../lonely_runner/checker.py) built full-period intersections from 573 individual runner intervals for Neon and 14,834 for the fresh panel. The second audit also reconstructed both endpoints using travel times to the two boundaries.

Each move starts at the original rational pick or the previous accepted target. Decoding each target with Fraction(float.fromhex(z)) retains its exact binary value. Both ends lie in the same closed interval, so every intermediate point lies inside. The move files give the exact margins on both sides. A crossing of the opening’s midpoint is harmless. Both Neon picks crossed their own midpoint once. On the panel these picks crossed once each, with no other crossings.

| Clock | Picks crossing their own midpoint |
|---|---|
| 13-C-I1 | A |
| 13-C-I2 | B |
| 13-C-I4 | A and B |
| 13-C-E1 | A and B |
| 17-C-I1 through 17-C-I4 | A and B on each |
| 17-C-E3 | B |

## Timing and reproduction

CPython 3.12.16 on the same Intel Xeon Platinum 8573C. Each series used 10 warm-up batches and 101 measured batches alternating which method went first. Each batch repeated the single example 100 times or the designated group five times. Timings are raw batch nanoseconds. Divide the median by repetitions for group time and again by pair count for the mean cost per pair within that median batch. The separate group medians need not sum to the overall median. The uninstrumented [frozen Python rule](ceiling_rule.py) ran against the exact integer implementation. Absolute timings depend on the implementation and host.

Run with assertions enabled from this directory in a scratch checkout. The first two commands regenerate their output and timing files. The last audits saved results without rerunning the benchmarks. Platform math libraries can affect strict floating-point ascent comparisons.

```sh
python ceiling_audit.py
python ceiling_panel.py
python ceiling_check.py
```
