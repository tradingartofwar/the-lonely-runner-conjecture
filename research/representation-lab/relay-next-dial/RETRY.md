# Independent scoring for Relay’s two-guess test

Each clock has red at 0 and ruler 1/N, where N counts red. Stop on a successful first guess. If a hand is exactly one ruler away it clears. Each rule gets one of four outcomes per row. A first hit succeeds immediately, a recovery succeeds on the second guess, a miss spends both guesses without success, and an abstention supplies no first guess or no retry after a failed first guess. Every row keeps the number of full-clock guesses actually evaluated, the exact nearest distances and all strict blockers.

## Simple retry

Use the baseline’s first time t. Select the **smallest speed** v strictly blocking at t. For its nearest lap k, the two clearing edges are (k−1/N)/v and (k+1/N)/v. Pick the closer one, going earlier for equal distances. Search in that direction from that edge, including the edge itself, through the reduced fractions in (0,1/2] with denominator at most 3q. The first fraction where v clears becomes the only second guess. Check just v while choosing. A later pass of the same hand may spoil the closest fraction. If no fraction works in that direction, abstain.

The grid is built once per q. The simple rule uses a binary search to locate the edge in that grid, then counts each individual speed test. The score file keeps this cost separate from full-clock evaluations. Existence certificates and the work that generated the original peaks are separate from the time score.

## Development checks only

The original 16 clocks reproduce the expected change against the frozen spare peak. Both choices give nine first hits, five recoveries, two misses and zero abstentions. Each uses 23 full-clock guesses. The simple retry also makes seven single-speed selection tests. The following rows are controls for the implementation.

| Clock | First guess | Smallest blocker | Clearing edge | Simple retry and nearest distance | What happened |
|---|---:|---:|---:|---|---|
| 17-7 | 12/25 | 46 | 265/552 | 13/27 gives 4/27 | Gain. The old second peak at 2/47 was blocked by 46. |
| 13-6 | 5/33 | 27 | 37/243 | 2/13 gives 1/13 | Loss. Speed 149 takes over. The old 11/25 was clear. |
| 17-1 | 4/25 | 38 | 73/456 | 5/31 gives 2/31 | Both methods miss. Speeds 105 and 112 block the simple retry. |

Additional boundaries cover an earlier tie at 1/3 on (0,1,2,3) that lands exactly at 1/4, skipping a later blocking spell on (0,1,10), and exhausting the permitted fractions on (0,1,60). [Every development score](retry-development.tsv) · [Independent scorer](retry.py)

## Replay

From the repository root, run the old controls with

```sh
python3 research/representation-lab/relay-next-dial/retry.py
```

Once Relay seals the comparison, use `--frozen LINEUPS FORECASTS` with tab-separated inputs. The lineup columns are `case n q opponents`, with comma-separated opponent speeds in Relay’s order. Forecast columns are `case rule first second`. Write one row per case and rule using reduced fractions and a dash for an absent nomination. Use `baseline` for the original ordered pair. The scorer independently generates `simple` and reports gains and losses against the baseline in panel order. Record other rules’ selection work and certificate evidence from the freeze separately. The old inputs are used only in the default development run.
