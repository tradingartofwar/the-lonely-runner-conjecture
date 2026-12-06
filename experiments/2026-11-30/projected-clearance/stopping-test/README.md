# When is it worth ranking the openings?

On 32 fresh ordinary eight-runner races, the ranked projection certified the exact full-period peak after **one to three full-dimensional slices**. Median work included building and ranking 35 possible slices. A direct integer clock search beat it on every one of those individual races. The geometry paid its setup cost back when multiple edited speeds reused the same six-runner calculation. In a post-test timing of 16 additions on each of 24 cores it beat all three clock implementations tested on all 24 cores.

The transferable relationship is specific. For one lap pattern of six opponents, there is an interval of allowed lap counts for the seventh opponent at the six-runner peak. If this interval contains a whole number, the new race keeps that peak. If every peak pattern misses every integer, the peak drops. This gives an edit prediction before a clock is recovered.

## A one-speed decision

The first of the 24 preregistered ordinary edit pairs had shared speeds $(1,39,49,55,89,97)$. Their ceiling is $1/2$. Adding 43 permits lap label 21 at that ceiling. Adding 44 would require the noninteger label $43/2$. The respective exact peaks are $1/2$ and $3/8$. In track terms all shared speeds are odd and speed 1 forces $t=1/2$ for an antipodal peak.

The second pair also shows what happens when the ceiling is below the antipode. The common speeds were **1, 25, 26, 29, 86, 96**. They reach $8/27$ in one lap pattern up to reflection. The frozen pre-time calculation gave the following results.

| Added speed | Allowed lap count at $8/27$ | Geometric prediction | Full-period peak | First peak time |
|---|---|---|---|---|
| 17 | $[13/3,128/27]$ | No integer fits; the peak falls | $32/121$ | $40/121$ |
| 18 | $[125/27,136/27]$ | Lap 5 fits; the peak survives | $8/27$ | $8/27$ |

![Allowed lap count at the common ceiling, with a mark at integer 5 in the second band.](edit.svg)

At $8/27$, speed 17 has gone five laps and another $1/27$, too close to zero. Speed 18 is $1/3$ away. The old limiting runners, 1 and 26, are still $8/27$ away on opposite sides. With speed 17 present a different pattern wins at $40/121$, bounded by speeds 25 and 96. The speed that erased the original peak is already $46/121$ away at the new peak. The same core gives a rule for all legal positive additions: the peak stays $8/27$ exactly when $8s\bmod27$ lies between 8 and 19 inclusive. Its only maximizing times are $8/27$ and $19/27$, related by reflection.

## Frozen transfer results

All races use speed zero as observer, a common start, seven distinct positive integer speeds including 1, and the original threshold $1/8$. The ordinary draws have maximum speed at least 61. The calibration is the previous missed prediction. The structured panel reuses six speeds from a known tight lineup. Calls for all 108 races and 36 edit directions were committed before any new full-race clock answers were calculated. [Frozen protocol](FREEZE.md) · [Immutable predictions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/ef0903e40e40e64331e495d03bdfeb5e3239e07b) · [Exact answers](exact-answers.csv)

| Panel | Races | Exact peak after one slice | Exact peak within four | Strict/equal status within four | Median ranked / lexicographic slices to certify peak |
|---|---:|---:|---:|---:|---:|
| Known tight controls | 3 | 0 | 3 | 3 | 2 / 2 |
| Prior miss | 1 | 0 | 1 | 1 | 2 / 7 |
| Ordinary draws | 32 | 13 | 32 | 32 | 2 / 12 |
| Two versions of 24 ordinary edit pairs | 48 | 26 | 46 | 48 | 1 / 11 |
| Two versions of 12 structured pairs | 24 | 24 | 24 | 24 | 1 / 2 |

In the 32 ordinary races the distribution of exact stopping positions was 13 first, 10 second, and 9 third. All had strict clearance. Each of the three tight controls was unresolved after the first inspection, and certified equal within the four-slice budget. Two edited races needed a fifth slice for their exact peaks, although strict improvement was already certified. No row exhausted the separate 12,000-test cap. The largest completed count was 2,127. The proof budget charges prior-coordinate range tests, pair depths, and restored-coordinate range tests. Median ordinary setup used 1,301 such tests plus 136 sort comparisons. Setup accounted for 98.3% of counted pair/range tests across the ordinary panel. Timings also include reflection, sorting, and allocation.

The test made a directional call if exactly one edited speed kept the highest shared ceiling, a tie call if both did, and abstained if neither did. Among 24 ordinary pairs it made **16 correct strict-direction calls**, two correct equal-peak calls and six abstentions. All six abstentions actually had unequal peaks. On the 12 structured pairs it called four strict directions and eight ties, all correct. These logically certified calls passed both predeclared targets on this panel. [Edit forecasts](edit-predictions.csv) · [Scored comparisons](edit-scores.csv)

## Why two candidate lap counts suffice on a slice

Fix the base speeds $v_i$, whole-lap labels $k_i$ and their ceiling $C$. For the added speed $s$, the exact section at height $C$ is $[A,B]$, using the pair inequalities of the [earlier projection study](../README.md). If an integer is inside, take it. Otherwise look at the two nearest integer labels, one on each side, clipped to $0,\ldots,s-1$. Here is why this small search is complete.

For a real trial label $j$, the depth is the minimum of $C$ and these affine bounds for each base speed:

$$\frac{v_i(j+1)-s k_i}{v_i+s},\qquad \frac{s(k_i+1)-v_i j}{v_i+s}.$$

The minimum is concave in $j$. It reaches $C$ exactly on $[A,B]$, which is nonempty over the reals since the base attains its own ceiling. To the left depth cannot decrease as we move toward that interval; to the right it cannot increase as we move away. The two closest legal integers therefore suffice, independent of the added speed. We independently audited all **98,053** legal restored lap labels on all eligible base reflection classes in the panel.

The ranked search stops for an exact value once its best witnessed depth is at least $1/8$ and every remaining ceiling is at most that depth. A certificate of equality requires a threshold witness and the matching upper bound. A strict decision can stop on the first greater depth. Uninspected base patterns below $1/8$ cannot change these conclusions. At the budget limit any outstanding question is recorded as unresolved. When timing the lexicographic comparator we gave it the same two-label optimization and pruning by the largest remaining ceiling.

## Total cost

Median milliseconds per individual race, including setup from scratch. The repository interval checker answers strict/equal by testing for a positive-width interval. Its affine-crossing checker returns an exact peak and all its times. For a like-for-like peak-value benchmark the lean clock checker tests times with denominators $a+b$, including $2a$, and works with integer residues. At a positive maximum, an increasing and a decreasing branch meet, or a single runner reaches its antipode. These clocks suffice for both comparisons. [Per-race measurements](timings-ns.csv) · [Environment](timing-environment.json)

| Panel | Ranked strict | Interval strict | Lean clock strict | Ranked peak | Lean clock peak | Repo crossing peak |
|---|---:|---:|---:|---:|---:|---:|
| Known tight | 0.153 | 0.218 | 0.056 | 0.166 | 0.053 | 6.352 |
| Prior miss | 0.800 | 1.251 | 0.011 | 0.806 | 0.339 | 69.398 |
| Ordinary | 1.191 | 1.864 | 0.014 | 1.187 | 0.410 | 117.780 |
| Ordinary edits | 0.913 | 1.673 | 0.015 | 0.929 | 0.397 | 115.176 |
| Structured edits | 0.110 | 0.566 | 0.011 | 0.108 | 0.174 | 53.803 |

Five rotating repetitions per method and race, except the slower repository affine-crossing checker timed once. In the ordinary peak comparison ranking brought the median from 1.329 ms (lexicographic) to 1.187 ms. The median for building the ranking alone was 1.168 ms. Sorting was useful for finding the decisive pattern, but the frozen condition for moving to 17 on single-race speed grounds failed for both tasks.

**Post-test reuse comparison.** On each of the 24 ordinary edit cores, take the first $m$ legal speeds at or above its original added speed. Each timed batch starts from scratch; setup can be reused only within that batch. All four methods compute all $m$ exact peaks. The direct clock repeats its denominator search. A second clock method caches all maximizing times of the base and falls back to a full peak calculation when all are blocked. A third gets base windows from the repository interval checker and uses the same ranking, stopping, and two-neighbor insight in the time representation. Median milliseconds per **whole batch**:

| Additions per core | Ranked geometry | Direct clock | Cached base peak clocks | Ranked clock windows | Cores where geometry beat all three |
|---|---:|---:|---:|---:|---:|
| 1 | 0.989 | 0.384 | 0.476 | 2.657 | 0/24 |
| 2 | 0.966 | 0.760 | 0.711 | 2.748 | 2/24 |
| 4 | 1.100 | 1.553 | 1.348 | 2.849 | 17/24 |
| 8 | 1.284 | 3.247 | 2.512 | 2.849 | 23/24 |
| 16 | 1.716 | 6.388 | 4.859 | 3.196 | 24/24 |

These are Python implementation measurements on these cores. Repetition within a process reduces timing noise but does not establish a universal break-even point. This batch experiment followed the frozen single-race test and reused its cores. [Batch data](batch-ns.csv) · [Implementations](reuse.py)

## What the structured races suggested

For the shared six speeds $(1,2,3,4,5,7)$ we derived the exact peak for *every* legal positive integer addition. An addition not divisible by six keeps $1/6$. Speeds 6 and 12 give exactly $1/8$. For $s=6k\ge18$ the maximum is $k/(6k+5)$. A collision at the old optimum forces a move. Going forward loses old clearance at rate 5; going back loses it at rate 7. The wider side specifies the time as well as the new peak. This is a post-test deduction. The proof below explains its relation to Kravitz's published fast-runner formulas. [Proof and witnesses](FAMILY.md) · [294 finite cross-checks](family_check.py)

**Next research decision.** Keep the direct clock method for isolated speed questions. For research on edits, reuse one core and ask which small collection of its ceiling patterns controls all replacements. First test whether the structured core's exact all-speed classification transfers to a core with two distinct competing peak patterns. The preceding [17-runner research](../../boundary-clocks/README.md) remains bookmarked.

## Reproduction

Run forecast.py before score.py. Run benchmark.py, then reuse.py, in a quiet environment for timings. family_check.py checks the post-test family independently. figure.py regenerates the plotted vector figure. Comparisons of times, including isolated equalities, use exact rational arithmetic. All conclusions here concern the stationary observer in common-start races of the specified type. [Search](ranked.py) · [Independent clock checker and audit](score.py) · [Per-race forecast ledger](predictions.csv)
