# Low-offset clocks and shifted controls

Representation Lab · December 6, 2026 · relay-additive-v1

Original grd6 opened every clock on its first guess. That leaves **zero opportunities to compare retry choices**. The standalone product lost one low clock and tied on the shifted controls. All differences occurred in the 13-dial pairs.

[Panel](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463676453) · [Forecasts and work](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463692673) · [Scoring rules](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463374277) · [Product specification](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463348772) · [Exact rows](additive-results.tsv)

## Time guesses

| Clocks | Method | First | Recovered | Miss | Abstain | Full checks | One-speed scans |
|---|---|---:|---:|---:|---:|---:|---:|
| Low | Original | 8 | 0 | 0 | 0 | 8 | 0 |
| Low | Edge | 8 | 0 | 0 | 0 | 8 | 0 |
| Low | Product | 6 | 1 | 1 | 0 | 10 | 0 |
| Shifted | Original | 8 | 0 | 0 | 0 | 8 | 0 |
| Shifted | Edge | 8 | 0 | 0 | 0 | 8 | 0 |
| Shifted | Product | 8 | 0 | 0 | 0 | 8 | 0 |
| All | Original | 16 | 0 | 0 | 0 | 16 | 0 |
| All | Edge | 16 | 0 | 0 | 0 | 16 | 0 |
| All | Product | 14 | 1 | 1 | 0 | 18 | 0 |

## Matched pairs in frozen order

The edge rule had no gains or losses. The product had no gains. Its first and only loss was **13-L3**. The ruler is 1/9. Original and edge chose 9/19 with clearance 3/19 and no blockers. At 1/20 speed 18 alone left 1/10, short by 1/90. At 3/37 speed 11 alone left 4/37, short by 1/333. On 13-S3 every method opened at 1/35 with clearance 9/35.

On **13-L4** speed 17 alone left 4/37 at the product’s 15/37. Its retry at 1/14 gave 1/7. Original and edge already had 4/29 at 2/29. On 13-S4 all three opened at 12/25 with clearance 6/25. On pairs 13-1, 13-2 and 17-1 through 17-4 all methods opened both clocks on guess one. The shift preserves labelled positions at q-ticks but changes the positions between them. This comparison cannot isolate the effect of additive relations.

## Selection and existence

| Clocks | Fit | Options | Matrix entries | Grid scores | Mode evaluations | Reported certificates |
|---|---|---:|---:|---:|---:|---:|
| Low | Original, shared by edge | 336 | 20,143 | 2,560 | 130,751 | 8/8 |
| Low | Product | 408 | 22,829 | 2,560 | 175,649 | 8/8 |
| Shifted | Original, shared by edge | 336 | 30,907 | 2,560 | 159,455 | 8/8 |
| Shifted | Product | 408 | 34,703 | 2,560 | 212,413 | 8/8 |
| All | Original, shared by edge | 672 | 51,050 | 5,120 | 290,206 | 16/16 |
| All | Product | 816 | 57,532 | 5,120 | 388,062 | 16/16 |

The frozen rational upper bounds pass the below-one test on every row, including 13-L3. This checks the reported certificate decisions only. We did not regenerate the interval proofs. Edge adds no independent certificate. Work counts describe selection before checking guesses.

## Replay

Run from this directory with Python 3.10+ and assertions enabled.

```sh
python retry.py > /dev/null
python additive_replay.py > /tmp/additive.tsv
cmp /tmp/additive.tsv additive-results.tsv
OPENBLAS_NUM_THREADS=1 python additive_rank.py
```

The first command checks the historical controls only. [Exact replay](additive_replay.py) checks both source hashes, fresh lineups, shifts, sum counts, factor sizes, grids, branch keys and work. It uses [retry.py](retry.py) and the repository checker, with equality clear. Blank second guesses were never reached. The [numerical ranking check](additive_rank.py) requires NumPy. An independent dense eigensolve with quantized weights reproduced all 32 ordered pairs, including unused nominations, without checking unused clearances. Only exact fractions determine hits.
