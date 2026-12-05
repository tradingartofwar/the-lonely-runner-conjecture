# Three opponents are always close. Can they belong to three fixed teams?

**Sometimes they cannot. Changing one speed in the previous example preserves the original peak, both of its maximizing times, and the need for three mutes. It destroys the only partition into teams that each cover the entire race.** The reason can be checked from the identities of the close runners at three exact instants.

The observer remains at zero. All runners start together, with distinct positive integer opponent speeds, on one common clock $t\in[0,1]$. The original loneliness threshold in both ten-runner races is $1/10$. The separate quantity $C$ is the maximum clearance over the full period. A runner is called close here if its shorter-arc distance is **at most $C$**. A team covers the period if it always has at least one close member. Mutes affect only the clearance measurement.

## The same race with speed 15 changed to 13

The common eight speeds are $1,3,4,6,10,18,24,25$. Both races attain $C=2/7$ at exactly $3/7$ and $4/7$. All nine single mutes and all 36 pair mutes preserve the peak in each race.

| Ninth speed | Teams covering the period | One smallest improving mute | Revised peak and all its times |
|---:|---|---|---|
| 15 | One partition: $(1,3,4)$, $(6,18,24)$, $(10,15,25)$ | $1,6,15$ | $3/7$ at $1/7,6/7$ |
| 13 | No partition | $1,6,13$ | $3/7$ at $1/7,6/7$ |

At $8/23$, speed 15 was $5/23$ from the observer. Its replacement, speed 13, is $11/23$ away. Its former teammates, 10 and 25, are $11/23$ and $7/23$ away, both farther than $2/7$. The replacement leaves that team with nobody close. Three other runners still cover the instant. To rule out *every* possible rearrangement, use the following table.

| Time | All speeds within $2/7$ in the speed-13 race | Consequence for three putative covering teams |
|---|---|---|
| $8/23$ | $3,6,18$ | These three must belong to different teams. |
| $5/14$ | $3,6,25$ | With 3 and 6 already on different teams, 25 must belong to the team of 18. |
| $7/16$ | $4,18,25$ | Here 18 and 25 must belong to different teams. |

The last two requirements contradict each other. This argument even allows teams of unequal size. To check the table by hand, multiply each speed by the numerator of the time, reduce modulo its denominator $q$, and take the smaller of the residue and its complement to $q$. At the three times the close residue distances are respectively $(1,2,6)/23$, $(1,2,1)/14$ and $(4,2,1)/16$ in the displayed speed order. The other six distances exceed $2/7$ in each row.

In the Muting Lab select **9 opponents · speed 13**. Tap the three witness times. **Replace 13 with 15** keeps the selected clock and corresponding mutes so both races can be examined at exactly the same instant. [Interactive display](https://lonely-runner-muting-lab.senthein.chatgpt.site/?race=exchange) · [Exact peak times and covering trios](witnesses.csv)

## Exhaustive test and a stronger counterexample

Before the search we specified the speed bound, positive control, counterexample selection, and when to extend the bound. We checked all $\binom{25}{9}=2{,}042{,}975$ lineups. Of those, 344 have $C<1/3$ and require exactly three mutes. Scaled copies count individually. This is a complete finite box, with no estimate of prevalence outside it. [Frozen protocol](FREEZE.md) · [Ledger of all 344 qualifying lineups](lineups-25.csv)

| Original peak | Qualifying lineups | Split into three covering trios | No such split |
|---|---:|---:|---:|
| $1/4$ | 109 | 2 | 107 |
| $2/7$ | 235 | 3 | 232 |
| **Total** | **344** | **5** | **339** |

The smallest counterexample by maximum speed and then lexicographic order is $(1,2,3,5,6,7,9,10,11)$. Its peak is $1/4$. Its only covering trios are $(1,2,3)$ and $(3,6,9)$, which share speed 3. At $1/2$, muting the three even speeds $2,6,10$ leaves all six odd speeds exactly opposite zero and gives peak $1/2$. Four instants also give a grouping contradiction by hand. The only close triples at $1/15,1/7,1/3,1/2$ are respectively $(1,2,3),(1,6,7),(3,6,9),(2,6,10)$. The last three rows would require 6 to belong to a different team from each of 1, 2 and 3, who already occupy all three teams.

Eleven qualifying lineups have **no covering trio at all**. The smallest is $(1,2,6,9,10,11,15,17,19)$. Every moment has at least three opponents within $1/4$ of zero. For each of the 84 candidate trios there is a moment when all three are farther than $1/4$. Here again the three even speeds can be muted together to reach $1/2$ at $1/2$.

The frozen smallest counterexample has no one-speed neighbor in the box which has the same peak, requires three mutes and admits a partition. Across the box there are 34 partitioned/unpartitioned pairs with those properties and eight shared speeds. The smallest speed displacement is 2. The featured $15\mapsto13$ comparison is one of four achieving that minimum and uses the previous study's positive control.

## Why the whole-period checks are exact

For bounded speeds through $B$, reflection and the piecewise-linear distance curves give a complete set of possible maximizers: reduced fractions in $[0,1/2]$ of denominator at most $2B$. Every nonempty surviving lineup has a maximum on that grid. An improvement is strict, so testing each survivor set's maximum also catches every improvement between grid times. The closed interval method separately preserves equality even at isolated instants.

The main search uses the [preceding peak-doubling proof](../README.md). Any qualifying original peak must put precisely three runners on each contact side at distance $C$ and the other three farther than $C$. At twice that time the other three must be within $C$. Generating these patterns leaves 40,276 distinct lineup–height candidates. For each we check that at every grid instant at least three runners are within $C$. This suffices: a failure anywhere would let at least seven particular survivors achieve a maximum above $C$ somewhere on the grid. At the doubled instant the other three can be muted to give a strict improvement. For each qualifier we score every one of the 84 trios and all 280 distinct partitions.

A second pass loops over **all 2,042,975** nine-speed lineups with no peak-pattern filter. It compares each original maximum to those of its seven- and six-opponent survivor sets, stopping once a strict improvement is found at the tested size. Checking all seven-survivor possibilities when needed also covers all single mutes by monotonicity. This pass reproduces the entire 344-row ledger, including independently computing every qualifying lineup's trio inventory by closed interval intersection. It shares the exact grid implementation with the first pass. For the four named lineups the repository's separate affine-crossing checker additionally verifies every original peak, all singles and pairs, the specified improving triple, and every three-runner subrace. The [coverage certificates](coverage.csv) exhibit at least three particular speeds within $C$ on each closed subinterval for these four cases. Reflection gives the other half-period. The browser model matches the checker on 1,299 display states.

Run `python search.py 25` and `python audit.py` in this directory. Run `python compare_viewer.py` from the muting directory for the display check. [Candidate generator](search.py) · [Full enumeration and affine/interval checks](audit.py)

## What transfers to the threshold question

The distinction between multiple coverage and partition into individual covers is established in the literature, including applications to sensor scheduling. Here each speed contributes its actual union of closed time intervals; runner identity persists across every visit. The three-instant argument is a short obstruction for these exact arithmetic races. We make no claim of priority. [Pach, Pálvölgyi and Tóth, *Survey on Decompositions of Multiple Coverings*](https://cims.nyu.edu/~pach/publications/decompositionsurvey021212.pdf)

There is also a direct reason to stop expanding the three-mute census when the aim is to understand races close to the conjecture's limit. Write $B(t)$ for the number of the $m$ opponents at distance at most the original peak $C$. Each speed spends exactly $2C$ of the period that close, so the mean of $B$ is $2mC$. If three mutes are necessary, $B\ge3$ everywhere. All opponents are close on an interval near the common start. Thus for nine opponents $18C>3$, or **$C>1/6$**, already more than two thirds above the original $1/10$ threshold.

For a tight race, the same count gives something to look for instead. With $m$ opponents and $C=1/(m+1)$, at least one is always within $C$. If exactly one is that close for a fraction $P_1$ of the period, then $2mC\ge P_1+2(1-P_1)$, hence **$P_1\ge 2/(m+1)$**. Those are periods when a particular runner single-handedly prevents a strict improvement. For speeds zero through six, the exact fraction is $127/210$, compared with the guaranteed $2/7$; the verifier obtains it by splitting at all rational threshold crossings. Isolated equality instants still count as solutions of the original problem and are retained in the peak and feasibility calculations.

**Research decision.** Fixed trios explain one construction. They cannot be a necessary criterion in the general search. Keep the identities of close runners across time and use those to examine single-blocker intervals in near-threshold matched races. The distinct [middle-order investigation](../../../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md) remains bookmarked.


The [November 30 continuation](../../../../2026-11-30/sole-blocker/README.md) applies those intervals to five tight and near-tight baselines, certifies all allowed single-speed replacements at a prescribed peak, and finds a five-lineup component separated from exact tightness.
