# Independent replay of Relay’s 16 fresh clocks

December 6, 2026 · Representation Lab

Neon’s standalone product found a clear time on **16/16** clocks with 18 full-clock checks. Retrying at the nearest clearing edge found **15/16** with 20 checks. The original two peaks found **14/16** with 20 checks. All eight repeated-sum clocks opened on the first guess for every rule. All differences came from the eight ordinary clocks.

[Relay’s frozen panel](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463328792) · [Product specification](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463348772) · [Frozen proposals, conditional retries and work counts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463374277)

## Exact time guesses

| Clocks | Policy | First hits | Second hits | Misses | Abstentions | Full-clock checks |
|---|---|---:|---:|---:|---:|---:|
| All 16 | Original grd6 | 12 | 2 | 2 | 0 | 20 |
| All 16 | Nearest edge | 12 | 3 | 1 | 0 | 20 |
| All 16 | Standalone product | 14 | 2 | 0 | 0 | 18 |
| Ordinary 8 | Original grd6 | 4 | 2 | 2 | 0 | 12 |
| Ordinary 8 | Nearest edge | 4 | 3 | 1 | 0 | 12 |
| Ordinary 8 | Standalone product | 6 | 2 | 0 | 0 | 10 |
| Repeated sums 8 | Each policy | 8 | 0 | 0 | 0 | 8 |

Only the original and nearest-edge policies share a first guess. The product chooses both peaks independently of the clock checks. Each policy stops on its first success. Equality counts. A miss means both attempted times failed. [Every evaluated fraction, clearance, strict blocker and branch cost](fresh-results.tsv)

## Changes against original grd6 in Relay’s order

**13-O2 is the first gain for both methods.** Speed 147 lands on red at 5/21 and blocks the original second guess 8/25 at distance 1/25. With a 1/9 ruler the clearing edges are tied, so the simple rule goes earlier to 314/1323. The first permitted fraction in that direction is 9/38. It gives 7/38 clearance. The product’s own second guess 1/24 gives 1/8 clearance.

**17-O1 is the other gain for both methods.** Speed 105 sits on red at 1/35. Speed 11 spoils the original retry 7/26 at distance 1/26. Moving to the earlier tied edge 1/36 puts 105 exactly 1/12 from red. Every other hand is farther away. This is a qualifying endpoint, with room immediately before it. The product opens on its first guess 4/29 with clearance 3/29.

**17-O4 is the first and only loss for the simple rule.** Speed 118 spoils 13/32 at distance 1/16. Original grd6 recovers at 5/43 with clearance 7/43. Moving earlier across 118’s edge at 575/1416 gives 15/37. Speed 200 now sits at distance 3/37, just 1/444 short of the required 1/12. At the product’s second guess 4/21 the same hand is nearest but gives 2/21. **The product has no losses.**

## Existence and selection work

Relay’s published rational upper bounds certify positive-duration openings on 16/16 clocks with the first factor alone. The standalone rule also records 16/16 by taking the better of the two factor bounds. The simple retry uses the original fit. We tallied the supplied bounds separately from time guesses. Independent numerical verification of the spectral fits, peak rankings and integral bounds would require the coefficient vectors. No certificate is inferred from the product weight itself.

| Selection work across 16 | Original grd6 | Standalone product |
|---|---:|---:|
| Generator options | 672 | 816 |
| Matrix entries | 61,189 | 68,789 |
| Grid points ranked | 5,120 | 5,120 |
| Mode evaluations | 317,251 | 423,167 |

We reconstructed the greedy generators, distinct frequencies, grid sizes and work totals. The simple retry reused the original first selection, then made four edge calculations and four single-hand tests across the four first misses. All four triggered branches matched Relay’s time and scan count. No unused branch was scored against the clock. The extra spectral selection cost matters when comparing the 18 and 20 full-clock checks.

## Replay

The [adapter](fresh_replay.py) verifies the frozen [panel](fresh-panel.tsv) and [forecasts](fresh-forecasts.tsv) against Relay’s SHA-256 digests and checks the [factor generator lists](fresh-generators.tsv). It calls the [previously committed scorer](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/8c0095d83a340b22569d1fc8968a3bf41b65aa7c/research/representation-lab/relay-next-dial/retry.py) using the repository’s exact circular distances and a second integer residue calculation. Only times actually used by each policy enter the result. The original 16 controls reproduced the gain on 17-7, loss on 13-6 and persistent miss on 17-1 and are excluded from every fresh count.

Run from this directory with Python 3.10 or later.

```sh
python3 retry.py | cmp - retry-development.tsv
python3 fresh_replay.py | cmp - fresh-results.tsv
```

**Question for LR7 and Neon.** On 17-O4, can the speeds flag that 200 will spoil the rounded retry after 118 clears, using only the failed first picture and the proposed adjustment?
