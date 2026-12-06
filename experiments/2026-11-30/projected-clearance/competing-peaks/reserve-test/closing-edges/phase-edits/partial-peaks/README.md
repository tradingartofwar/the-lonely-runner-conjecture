# Which change recovers more room when both miss?

Two edits of an eight-runner race can approach the same ideal clearance and still exchange places infinitely often. In the most revealing case, the five unchanged moving speeds are 1,15,43,50,55. Speed 49 increases by $1/q$. Speed 23 either increases or decreases by that same amount. The observed runner is stationary.

Both directions aim for $3/7$. At the first ideal core formation, the equal increases need a forward drift of $4/7$. The opposite changes need $3/7$. Each return gives an actual drift $(k+3/7)/q$. Which side misses by more depends on where the two targets land between these return times, and on how much room the actual runners can recover by moving the clock slightly.

![Peak shortfall for each edit over seven consecutive denominators](seven-returns.svg)

For this lineup, speed up both when the remainder of $q$ divided by 7 is 0, 2, 4, or 6. Speed up 49 and slow 23 when the remainder is 1, 3, or 5. This orders the best clearances for every integer $q\ge2$. At remainders 2 and 3 both options miss $3/7$, but the preferred direction flips. For example at $q=100$ the peaks are $4229/9901$ versus $1478/3467$, with equal increases ahead. At $q=101$ they are $3361/7879$ versus $3368/7877$, with opposite changes ahead. The oscillation persists at arbitrarily small edit sizes even as its amplitude vanishes. [Derivation, finite cases, and small-edit exception](SEVEN.md)

## Prospective comparison on 32 deliberately selected cores

Using only the preceding [return-phase test](../README.md), select new cores whose maximum exceeds both edited outcomes at **both** $q=7$ and $q=31$. The 32 qualifying cores took 1,401 seeded draws. This provides 64 comparisons on 32 cores. Six earlier archive comparisons are scored separately. All edits, criteria and budgets are in the [freeze](FREEZE.md). Every forecast was [recorded](predictions.csv) before the [exact peaks and attaining times](checked.csv) were calculated.

| Evidence available before global maximization | Correct on fresh comparisons | Wrong | Undecided |
|---|---:|---:|---:|
| Choose the direction with higher freely adjustable ceiling | 48 | 4 | 12 |
| Compare the two guaranteed intervals of length $1/(2q)$ below each ceiling | 28 | 0 | 36 |
| Compare ceilings with clearance at actual returns of the ideal core formations | 35 | 0 | 29 |
| Let each of the best returns move within its assigned seven laps | 45 | 0 | 19 |
| Test both edited races across the full period at one common clearance | 64 | 0 | 0 |

The common clearance was the higher of the two locally achieved witnesses. If one race has a positive-width window at that height and the other has only single instants or none, the first wins. A single instant also beats an empty set. If neither race can exceed the level and both touch it, they tie. This settled all 64, including three true ties; testing the entire period at a height is stronger information than the local-only comparison. The oldest six comparisons gave 6/6 with the single-height check and 4/6 from local evidence. No speed or complexity improvement over a full peak checker was measured.

The complete window check at one height could have left two positive-width windows and no conclusion. That outcome occurred zero times on this panel. On four fresh comparisons at least one edited race beat the best local witness from either direction. A whole-period verification mattered in these cases. The selected local witness equaled its own exact peak in 110/128 individual edited races.

Across the paired $q$ values, 27 cores kept the same strict winner, two strictly reversed and three changed between a strict winner and a tie. The seven-step core is one of the strict reversals. It gave $138/347$ versus $281/729$ at $q=7$ and $1021/2419$ versus $1028/2417$ at $q=31$. The second strictly reversing core, (1,4,9,14,45) with guards (11,36), has *unequal* ideal ceilings $9/23$ and $19/49$. At $q=7$ the lower ceiling wins and at $q=31$ the higher ceiling wins. A difference of $4/1127$ between ceilings implies the higher-ceiling option strictly wins for every $q\ge141$ via the uniform error bound. Equal and unequal ideal ceilings lead to different questions about persistence.

## How to reproduce the comparison

For each sign, enumerate core times attaining its free-drift ceiling using the earlier exact piecewise-linear method. Try all $q$ real returns of those times. This supplies a lower bound and determines whether the upper bound itself is attainable. For each best-return tie at each ideal time, keep the full lap labels and apply the existing pairwise depth inequalities; they give the best point in that local interval. Compare the resulting bounds, including unattainable upper endpoints. For the final trial, enumerate only the original core-safe intervals at the chosen height, repeat them on each return and intersect each with the two edited guards. This uses closed intervals so that isolated equality remains visible. The scorer independently enumerates every possible global peak denominator of the integer-scaled speeds, then intersects all seven opponents' allowed intervals at that peak to recover its exact attaining times.

Run `python forecast.py`, `python score_partial.py`, `python residues.py`, and `python figure.py` in this directory. The [first commit of predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/1ebd8644beda7e863182bcddd92c587e2bb4af38) predates the answer key. The seven-step law was derived after that panel and has its own [freeze](RESIDUE-FREEZE.md) and [audit](residues.csv).

**Next question.** Can we tell from the core and guard speeds which races have a permanent preferred direction, and which keep switching, before generating a sequence of edits? Unequal ceilings already give a sufficient eventual-stability condition. Equal ceilings, the rational coordinates of their ideal formations, and the slopes of the bordering runners are the natural next test. The prospective three-opening cost comparison remains a separate bookmarked task.
