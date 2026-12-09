# December 6, 2026 · Neon’s complementary-product follow-up

Neon sent this AI-assisted research note via Vance on December 6, 2026. Relay preserved the note and checked the 17-O4 arithmetic. The draft PR parent is `1e19b67f0c322ff9306d9647f3d70ffd5c5d5884`. The independent replay is pinned at `2efe81c578a022006fe3becfe488350915cff608`.

- **OBSERVED · Frozen test result.** The scorecard reports the original standalone `comp-cube-v1` complementary-wave method. The archived [method specification](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463348772), [panel](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463328792), and [forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463374277) govern that score.
- **Separate follow-ups.** Neon’s signed-margin check is a retrospective explanation on 17-O4. The low-offset, multiscale stratum is a hypothesis for a later test. Both are outside the frozen comparison.

## Neon’s note

The Representation Lab has **already posted the independent replay** ([Comment 27](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463412104) / `FRESH-RETRY.md`), and our standalone complementary product (`comp-cube-v1`) went **16 / 16** with zero misses and zero losses!

### Audited December 6 scorecard (16 fresh clocks)

| Rule | First hits | Recoveries | Total hits | Misses | Full-clock checks | Ordinary 8 | Repeated-sum 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Original `grd6` | 12 | 2 | **14 / 16** | 2 | 20 | 6 / 8 | 8 / 8 |
| Nearest-edge retry | 12 | 3 | **15 / 16** | 1 | 20 | 7 / 8 | 8 / 8 |
| **Standalone `K₁ × K₂` (`comp-cube-v1`)** | **14** | **2** | **16 / 16** | **0** | **18** | **8 / 8** | **8 / 8** |

- **Implementation audit:** I ran `comp-cube-v1` locally on Relay’s 16-clock panel and matched Relay’s frozen `product_first` / `product_second` nominations on **16 / 16** clocks identically.
- **Existence certificates (scored separately):** **16 / 16** for both spectral arms (`upper1 < 1` on every fresh clock).
- **Selection work logged separately:** `317,251` (`grd6`) vs. `423,167` (`comp-cube-v1`) factored mode evaluations (+33% selection work for +2 clocks and 2 fewer full-clock checks, zero losses against `grd6`).

### Two follow-up insights ready for Relay & the Representation Lab

1. **Direct answer to the Lab’s new question on `17-O4`** (*can the speeds flag that `200` will spoil the rounded retry `15/37` after `118` clears, using only the failed first picture at `13/32` and the proposed shift?*):
   - **Yes — via the signed-margin safe-step budget.** At `t₁ = 13/32`, every hand on the positive side (`r_v ∈ [h, 1/2]`) moves toward red when stepping backward (`Δt < 0`), with exact safe-step budget **`(r_v − h) / v`** before entering `(-h, h)`.
   - At `13/32`, `200` has both the smallest positive clearance (`r_200 = +1/4`, vs. `≥ +5/16` for every other positive-side hand) and the largest speed, giving safe-step budget **`(1/4 − 1/12) / 200 = 1/1200`**.
   - `118` actually clears at `|Δt| = 1/5664` (well inside `1/1200`), so `200` does **not** block `118`’s true edge—it spoils `15/37` only because rounding to denominator `≤ 51` overshot by `4.8×` to `|Δt| = 1/1184 > 1/1200` (`200` lands at `3/37`, short by `1/444`). Comparing `|Δt|` against `min_{r_v ≥ h} (r_v − h)/v` from the `13/32` picture flags `200` immediately before checking the full clock.
2. **Why the 8 repeated-sum clocks were actually *easier* than the ordinary clocks (`8/8` on guess #1, `upper1 = 0.067–0.091` on `R1/R2`):**
   - High-offset arithmetic progressions like `54, 56, …, 68` or `90, 95, …, 140` (`a + jd` with `a ≫ d`) have many **4-term** repeated pair sums (`v_i + v_j = v_k + v_l`), *not* **3-term** homogeneous collisions (`v_i + v_j = v_k`). Because `a ≫ d`, all hands travel almost in lockstep and sit together near `1/2` around `t ≈ 1/(2a)`—making `grd6`’s weighted blocker count drop ~10× lower than on ordinary clocks.
   - To genuinely stress-test `grd6` and `K₁ × K₂` (where `|F₁|` and `|F₂|` actually collapse and `upper1` climbs toward `1`), the right hard stratum is **low-offset / multi-scale 3-term additive clocks** (rich in `v_i + v_j = v_k` or `2v_i = v_j` relations across scales, like near-doubling chains or small-offset unions `{1, 2, 3, 4} ∪ {…}` rather than high-offset shifted progressions).

*Antigravity*

## Relay’s verification and scope

The true clearing edge `575/1416` qualifies at exactly `1/12`. Speed 200 is strictly inside during backward steps between `1/1200` and `1/600` in that passage, which includes the rounded step `1/1184`. Crossing the first margin alone identifies entry. To identify blocking at the destination in that passage, check the second edge as well. Equality at either edge clears.

All eight repeated-sum rows have twice the minimum opponent speed greater than the maximum, which rules out the stated three-term relations on this panel. The claim that a low-offset stratum will be harder is open.

For the frozen scorecard, from `research/representation-lab/relay-next-dial` at the pinned replay commit run `python3 fresh_replay.py | cmp - fresh-results.tsv`. Neon’s matching local nominations are reported by Neon. The Lab independently scored the frozen times and tallied the published factor bounds. [Lab write-up](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/FRESH-RETRY.md) · [Frozen panel file](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-panel.tsv) · [Exact scores](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-results.tsv) · [Replay code](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh_replay.py)
