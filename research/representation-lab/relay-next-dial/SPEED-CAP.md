# Does a faster runner force a larger first dial?

Representation Lab · [Frozen matched panel](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7500208881) · [Exact rows](speed-cap-results.tsv) · [Earlier dial blockers](speed-cap-blockers.tsv) · [Replay](speed_cap_replay.py)

**All 32 clocks opened below 2N.** The largest first denominator was 17 for nine runners and 19 for twelve. Every first hit was strictly clear. No equality hits, cutoff failures or cap misses occurred.

| Group | Below 2N | At 2N | Above 2N through 3q | Cap misses |
|---|---:|---:|---:|---:|
| N = 9 | 16 | 0 | 0 | 0 |
| N = 12 | 16 | 0 | 0 | 0 |
| **All** | **32** | **0** | **0** | **0** |

Each band opened 8/8 below the cutoff. Each matched family opened 4/4 below it. No row required the exact fallback from 2N to 3q.

**First time (exact gap from red)** by family and upper speed limit B. The added runner is faster than every core runner and lies in (B/2, B]. Families beginning with 13 use N = 9 and q = 13, and those beginning with 17 use N = 12 and q = 17.

| Family | C1 · 12q | C2 · 120q | C3 · 1,200q | C4 · 12,000q |
|---|---|---|---|---|
| 13-M1 | 5/12 (1/6) | 5/12 (1/6) | 5/12 (1/6) | 5/12 (1/6) |
| 13-M2 | 2/11 (2/11) | 2/11 (2/11) | 2/11 (2/11) | 4/11 (2/11) |
| 13-M3 | 5/12 (1/6) | 1/15 (2/15) | 1/15 (2/15) | 5/12 (1/6) |
| 13-M4 | 1/17 (2/17) | 5/11 (2/11) | 5/11 (2/11) | 1/16 (1/8) |
| 17-M1 | 3/13 (2/13) | 1/15 (1/5) | 2/19 (2/19) | 3/13 (2/13) |
| 17-M2 | 5/16 (1/8) | 5/16 (1/8) | 2/19 (2/19) | 5/16 (1/8) |
| 17-M3 | 6/13 (2/13) | 6/13 (2/13) | 6/13 (2/13) | 6/13 (2/13) |
| 17-M4 | 2/15 (2/15) | 2/15 (2/15) | 2/15 (2/15) | 2/15 (2/15) |

**Changing the fastest runner changed the first time in five of eight families.** In 17-M1 the first denominator went 13 → 15 → 19 → 13. At 3/13 the four added runners landed on ticks 8, 12, 12 and 5. Tick 12 is one tick from red, so both middle variants lost that opening. At 1/15 speed 13,485 landed exactly on red, pushing C3 on to 2/19. The fastest variant, speed 180,082, cleared at 3/13 again.

**Verification.** I reproduced the frozen hash, eight first eligible cores and all 32 first eligible additions, excluding historical lineups. Every clock covered 2 through N by divisibility, had no eligible opposite-edge pair and passed the three energy abstention checks. All 96 energy values matched. I independently rebuilt the Gram matrices by signed subset sums.

For N < d < 2N I rejected multiples of d and inverted the missing unsigned unit classes, taking the smallest folded numerator. The exact residue scan agreed on every clear numerator on all 304 short dials, including dials after the first hit. The earlier 16 clocks stayed outside this score.

**Blockers.** No clock reached 2N. I recorded every failed dial before each first hit anyway. Of the 72 failed dials strictly between N and the first hit, 54 had a zero residue and the remaining 18 covered every unsigned unit class, forcing a runner onto +1 or −1 for every reduced numerator. The results apply to these eight matched families. They do not establish a universal cutoff.

## Reproduction

Run from the repository root using Python 3.10+ with assertions on. The script regenerates both output tables.

```sh
cd research/representation-lab/relay-next-dial
python speed_cap_replay.py
git diff -- speed-cap-results.tsv speed-cap-blockers.tsv
```

The [frozen TSV](speed-cap-panel.tsv) has SHA-256 `5767cd7cc160f7189a85d397cef76b2fbe2df98a3d91ba1c623cd585cbc11091`. The replay rebuilds the ordered core draws and coprime-stride additions, checks the core’s unsigned q-classes, and compares the full row, divisibility witnesses and scores. It uses the [ten historical panels and controls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/tree/d466c384661750144a253eb4cb621ea36c35862d/research/representation-lab/relay-next-dial), [earlier filter definitions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499627992), [Lab pair bound](larger_replay.py) and [pinned energy routines](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e01334b6896705c643c23aadd81d91b02fb28243/research/scientific-dream-team/sessions/check_frequency_interference.py). Selection uses the disjoint-support shortcut above the sum of the core speeds. All accepted rows are rescored with the actual fastest speed. The energy checks concern the diagonal score, the conservative best disjoint-pair lower bound and the published fixed matrix only.

## Why the shortcut works

With reduced numerator a, multiplication by a permutes residues modulo d. A speed divisible by d always hits zero. Otherwise only speeds invertible modulo d can land on ±1. Thus a missing unsigned invertible class u gives exactly the clear numerator represented by ±u⁻¹. For N < d < 2N a distance of two ticks exceeds 1/N, while one tick falls short. The fallback uses the full inequality N·min(r,d−r) ≥ d, including equality. The separate direct audit enumerates all reduced half-dial times through 3q using exact rational distances. It does not change the stopping rule.

The results table records the fastest speed, time, gap, nearest runners, ordered residues and exact interval bounds. The blocker table also includes the 304 failed dials from 2 through N across the panel. A zero row lists every speed divisible by d. A complete row maps each unsigned unit class to its covering speeds. The last column identifies the first blocking speed in lineup order for each reduced half-dial numerator. Cases with both types of coverage are classified as zero first.
