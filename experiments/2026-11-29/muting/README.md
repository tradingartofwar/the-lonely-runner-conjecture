# Which runners hide a better opening together?

**At every instant in one seven-runner race, at least three opponents are within one-third of a lap of zero.** Their identities change over the period. That explains why the full-period peak is unchanged after any of six single mutes or any of fifteen pair mutes, although one three-runner mute exposes a better opening. [Interactive Muting Lab](https://lonely-runner-muting-lab.senthein.chatgpt.site)

The original handoff-order investigation resumes at [preservation of the middle order](../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md). Muting is a separate experiment. All runners keep their original speeds, phases, identities and clock. An opponent is muted only in the nearest-distance measurement. The original threshold is fixed at the reciprocal of the original total runner count. Equality qualifies.

## Reproducing Mission Control's checks

With zero observing speeds $1,3,8,10$, the threshold stays at $1/5$ in every row.

| Muted | Exact full-period peak | All peak times in $[0,1]$ |
|---|---:|---|
| None | $4/11$ | $5/11,6/11$ |
| 1 | $4/11$ | $5/11,6/11$ |
| 10 | $4/11$ | $5/11,6/11$ |
| 1 and 10 | $5/11$ | $2/11,9/11$ |

At $2/11$ the four clockwise positions in speed order are $2/11,6/11,5/11,9/11$. Speeds 1 and 10 flank zero at distance $2/11$ and the other two are both $5/11$ away.

We enumerated every four-element subset of $1,\ldots,10$. In **44 of 210** lineups at least one pair met both conditions: each member separately left the original peak unchanged, and the pair raised it. The numbers of lineups with 0, 1, 2, 3, 4 and 5 such pairs were respectively 166, 24, 11, 2, 6 and 1. We reproduced the count both by directly comparing full-period maxima and by tracking sets of nearby opponents. [All 210 lineups](pair-sweep.csv)

## What happens in genuinely tight cases?

In the prior bounded census, **332 lineup–observer records** were exactly tight: 64 seven-runner, 140 eight-runner and 128 nine-runner records. Every one of their 2,388 individual opponent mutes raised the global peak. We also checked eight explicitly named comparisons, including both uneven eight-runner shapes and the consecutive 12- and 16-runner races. All 64 individual mutes raised the peak. The named set overlaps the census. The per-runner ledger keeps the original labels and the individual revised maxima. [Tight-case ledger](tight-panel.csv) · [Source census](../../2026-11-28/peak-margin/README.md) · [Earlier named cases](../../../notes/TIGHT_CASES_4_8_12.md)

There is a mathematical reason to expect minimum group size one here. If an $n$-runner race has peak $1/n$ for this observer and muting one opponent leaves it there, the surviving $n-1$ runners form an ordinary common-start race. That observer can never reach $1/(n-1)>1/n$. So even one neutral mute in an exactly tight lineup would give a smaller counterexample to Lonely Runner. This implication needs no assumption about the unsolved sizes. Where the smaller-runner theorem holds, the neutral mute is impossible. The smaller threshold is used only for this deduction; the experiment always measures against the original threshold. [The conjecture and the eight-runner theorem](https://arxiv.org/abs/2509.14111)

## The triple the single-runner tests conceal

Use moving speeds $1,2,4,5,7,8$ and watch zero. The original threshold is $1/7$ and the original peak is $1/3$, attained at $1/3$ and $2/3$. Every opponent is exactly $1/3$ away at those two times. Mute **1, 2, 4** together and the peak becomes **$5/13$**, attained exactly at $1/13$ and $12/13$. Here is the first peak.

| Speed | Status | Clockwise position | Shorter-arc distance from zero |
|---:|---|---:|---:|
| 0 | Observer | 0 | 0 |
| 1 | Muted | $1/13$ | $1/13$ |
| 2 | Muted | $2/13$ | $2/13$ |
| 4 | Muted | $4/13$ | $4/13$ |
| 5 | Active | $5/13$ | $5/13$ |
| 7 | Active | $7/13$ | $6/13$ |
| 8 | Active | $8/13$ | $5/13$ |

**Why all smaller mutes fail over the whole period.** On each *closed* interval below, all three listed runners stay within $1/3$ of zero. For each one the entire interval lies in a single visit $[(k-1/3)/v,(k+1/3)/v]$. Verify by checking the two endpoints. Reflection $t\mapsto1-t$ covers the other half. At least one of each listed trio survives any two mutes. The old peak times still give $1/3$, proving equality of the smaller-mute maxima. [Machine-checked cover](coverage.csv)

| Time interval | Three opponents capping clearance |
|---|---|
| $[0,1/12]$ | 1, 2, 4 |
| $[1/12,1/6]$ | 1, 2, 8 |
| $[1/6,4/15]$ | 1, 4, 5 |
| $[4/15,1/3]$ | 1, 4, 7 |
| $[1/3,5/12]$ | 2, 5, 8 |
| $[5/12,10/21]$ | 2, 4, 7 |
| $[10/21,1/2]$ | 2, 4, 8 |

For an upper bound after all three mutes, the surviving speeds $5,8,5,7,5,8$ respectively stay within $5/13$ on the six successive intervals with endpoints $0,1/13,9/52,18/65,31/91,31/65,1/2$. Reflect again. This upper bound and the positions at $1/13$ certify the new maximum. Another minimal triple, $2,4,8$, produces a different opening in the same race: at $1/2$ the three remaining odd speeds are all directly opposite zero. [Every nonempty survivor set](triple-subsets.csv)

## The relationship exposed by muting

Let $C$ be the original peak and $B(t)$ the set of opponents at distance **at most** $C$ at time $t$. A fixed mute set $M$ raises the peak precisely when $B(t)\subseteq M$ somewhere (with a survivor). If $C<1/2$, the smallest number needed is therefore $\min_t |B(t)|$. The inclusion-minimal groups are the inclusion-minimal sets $B(t)$. This distinguishes a triple with no effective proper subset from a race in which every possible pair mute fails.

The Python study partitions $[0,1/2]$ at the exact times $(k\pm C)/|v-v_0|$. It records the constant set in each open cell. A strict improvement persists in a neighborhood, so it always has an open-cell witness. The original peak calculation and the threshold display use closed sets and preserve isolated equality instants. For peak heights, the study calls the repository's independent piecewise-linear [exact checker](../../../lonely_runner/checker.py).

| Moving speeds chosen from 1 through 10 | Lineups checked | Some inclusion-minimal triple | Minimum anywhere equals three |
|---:|---:|---:|---:|
| 4 | 210 | 0 | 0 |
| 5 | 252 | 14 | 0 |
| 6 | 210 | 26 | 4 |

All four strongest six-speed cases in this box have original peak $1/3$. This is a bounded census. The first screen left open whether **six moving speeds can require three mutes while starting below $1/3$**. The nearby-runner count gives a narrower search range. Each of six nonzero integer speeds spends fraction $2C$ of a full period within $C$ of zero. If at least three are always there, and all six are there on a positive-length interval near the common start, the mean $12C$ is strictly greater than three. Thus $C>1/4$. If $C<1/3$, then at $t=1/3$ only multiples of three can count, so at least three speeds must be divisible by three. At $t=1/2$ at least three must be even. These necessary conditions focus the next search on $1/4<C<1/3$. [Exact discovery screen](triple-screen.csv)

The [follow-up proof and exhaustive six-speed census](below-third/README.md) settle this question. Below $1/3$, protecting the peak against any two mutes needs at least nine opponents. At $3/7$ in a nine-opponent example, six runners sit exactly $2/7$ from the observer. Double the clock and all six are $3/7$ away. The three different runners that now block the opening form an improving mute set of minimum size. The six- and nine-opponent presets let you replay that comparison.

The [three-instant comparison](below-third/trio-cover/README.md) changes speed 15 to 13 in the nine-opponent example. The two races have identical full-period peak heights and times. Only one can assign the task of covering the entire period to three separate trios. The display lets you switch that one speed while keeping the selected time and mutes.

## Using and checking the display

The display opens at the triple's first new peak. Tap a runner chip or track marker to mute or restore it. Tap a revised peak on the curve or select its fraction to see exact positions and distances. Muted runners remain visible in gray. The two strips show all original-threshold windows, including isolated instants as diamonds. The race menu includes the Mission Control pair and the sixteen-runner equality example. The empty active set is shown as undefined.

The browser uses all distance corners $k/(2v)$, crossings $k/(u+v)$ or $k/|u-v|$, and original-threshold crossings. Between consecutive events both clearance curves are affine. Arithmetic uses integers and reduced fractions for these small presets; conversion to floating point is for drawing. The Python comparison checks full peak lists and all closed threshold windows for 1,299 display states against the repository checker, including every mute combination for the paired six- and nine-opponent examples.

From this directory run `python study.py` and `python compare_viewer.py` (the latter requires Node). Open `viewer/index.html` for the offline display or use the hosted lab.
