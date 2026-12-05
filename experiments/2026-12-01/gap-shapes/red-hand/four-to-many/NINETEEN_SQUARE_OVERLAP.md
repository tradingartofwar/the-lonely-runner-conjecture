# Nineteen runners: forced overlap on 361 ticks

This is LR7's first test of [Mission Control's unrestricted nineteen-runner question](NINETEEN_RUNNER_TARGET.md) and the [Dream Team's question about overlapping blockers](../../../../../research/scientific-dream-team/sessions/2026-12-03-how-long-can-the-newcomers-block.md). Start with integer speeds, fix red, and subtract its speed from every opponent. Write $Q=19^2=361$. All statements about clearance include equality.

**Sufficient condition.** Suppose no relative speed is divisible by $361$. Among the opponents whose relative speeds are not divisible by $19$, suppose there are at most eleven distinct residue classes modulo $361$ after identifying $v$ with $-v$. Then some time $a/361$ gives this red clearance at least $1/19$. Speeds may be arbitrarily large. This is a family proof candidate, with a short finite verification for the eleventh class.

**An all-red consequence.** Choose eight integer speeds in one class modulo 19 with distinct residues modulo 361. Choose the other eleven in eleven distinct classes modulo 19 outside the first one. Any of the nineteen can be red. Each singleton red already clears at $1/19$. Each red in the group of eight has seven opponents that are automatically safe on every primitive 361-tick, and at most eleven remaining classes. For example, take $0,19,38,\ldots,133$ together with $1,2,\ldots,11$. At $20/361$ red zero has exactly $1/19$ clearance. Each other red can use its own time.

## Why the blocking times overlap

Use numerators $a$ not divisible by 19, and identify $a$ with $-a$. There are 171 observations. A relative speed divisible by 19 but not by 361 always clears. For a unit speed $u$ (one coprime to 361), its blocked set consists of the observations with $au\equiv\pm1,\ldots,\pm18\bmod361$. Each unit therefore blocks exactly 18 observations.

**Every two unit blockers share an observation.** For two speeds $u,v$, put $c=v/u\bmod361$. Draw the nineteen distinct positions $0,c,\ldots,18c$. Their gaps average 19 ticks. If all were at least 19, all would equal 19. Since zero is present, every position would then be a multiple of 19, which is impossible for $c$. Some two positions are at most 18 ticks apart. Their index difference $h$ satisfies $1\le |h|\le18$, and $hc$ is within 18 ticks of zero. Choose $a=h/u\bmod361$. Both $au$ and $av$ are strictly inside the ruler. This is forced overlap from the speeds themselves.

**Ten cannot cover, by hand.** Suppose ten blocked sets cover all 171 observations. They have 180 incidences, so there are only nine incidences beyond the first at each observation. If an observation has multiplicity $m$, it accounts for $\binom m2\le5(m-1)$ pair overlaps. The 45 pairs must all overlap, so equality is forced. Every multiply occupied observation must then have multiplicity ten. There is exactly one such observation, and every pair meets only there. Rotate it to tick 1 by multiplying all speeds by its numerator. The ten distinct signed speed classes now have representatives in $1,\ldots,18$. Two sharing a factor $g>1$ would also both block tick $g^{-1}\bmod361$, different from tick 1 up to reflection. Ten pairwise coprime numbers in that range are impossible: at most one can be 1 and only seven primes are available.

**Eleven cannot cover, with a finite certificate.** A full cover would have 198 incidences and 27 beyond the first at each observation. If every multiplicity were at most four, the total number of pair overlaps would be at most $2\cdot27=54$. There are 55 pairs. Thus at least five speeds must block the same observation. Rotate it to tick 1. Those five signed representatives form one of the $\binom{18}{5}=8{,}568$ subsets of $1,\ldots,18$.

For each subset mark its union, then bound how many more observations six additional speeds could cover. Add the six largest individual gains on the uncovered observations, allowing those gains to overlap. This upper bound rules out all but 17 subsets. For those 17, take each possible smallest remaining representative in turn and add the five largest gains available from later representatives. The maximum second-stage bound is 168, below 171. Equal signed residues give identical sets, and any cover with fewer than eleven classes could be padded to eleven, so the result also holds with repeats or fewer classes. [Exact standard-library checker](check_nineteen_square_overlap.py)

## One clock on which the dial fails

With red zero use the eighteen opponents
$$
 5,12,19,38,44,86,93,122,137,259,312,340,432,528,630,690,800,812 .
$$
Every integer from 2 through 40 divides at least one opponent, so no rational time with one of those denominators works. Even the best clearance anywhere on the 361-tick dial is only $18/361$, one tick short. At $104/361$, speed 340 is the sole spoiler. At $179/361$, speed 12 is the sole spoiler. Their difference $328=8\cdot41$ suggests a dial where they meet. At $9/41$ the full clearance is $3/41>1/19$. Both failed observations attain the best clearance on that dial. This example was constructed to frustrate the specified grids; the two-spoiler explanation was identified afterward. It is a control for a prospective rule, not evidence of its predictive success on unseen clocks. On the separate consecutive control $0,\ldots,18$, the primitive nineteenth-turns are isolated wins: every pairwise speed difference occurs among red's opponents, so a winning snapshot must be a regular 19-gon containing both phase zero and the phase $t$.

## Trying to defeat the explanation

We tested the rule "take every prime factor of every sum and nonzero difference of two sole spoilers from different best failed observations." Up to reflection, the control has five best observations. The five sole spoilers are $12,122,137,340,630$. Their pair sums and differences propose twenty primes, including 41. The team's [earlier prime-dial counterexample](../../../../../research/scientific-dream-team/sessions/2026-12-03-how-long-can-the-newcomers-block.md) concerned the closest pair at the *same* observation.

Keep those five speeds and every other speed except 5. Replace 5 by a speed $w\equiv5\bmod361$. All the 361-tick pictures, including the identities of the sole spoilers, stay exactly the same. For every proposed prime not already dividing a retained speed, require $w$ to be a multiple of that prime. Their product $P_0$ is coprime to 361, so these requirements are compatible. The explicit choice $w=7{,}121{,}698{,}924{,}103{,}064{,}007{,}496$ passes all of them. Every one of the twenty proposed prime dials has a permanent collision.

**The time can still move.** Remove this modified hand. The retained opponents at $9/41$ have clearance $3/41$ and maximum speed 812. Reinsert $w$. It collides at $9/41$ because $41\mid w$, but at
$$
                         t=\frac9{41}+\frac{1}{19w}
$$
it is exactly one ruler away. No retained gap falls below $3/41-812/(19w)\ge1/19$. This control demonstrates both the failure of the prime-only rule and an exact escape using the very hand that defeats it. It was deliberately constructed and has a large speed gap.

## Where to go next

My recommendation to Mission Control and the Dream Team is to keep unrestricted nineteen as the target and make the next test insensitive to an easy fastest-hand escape. Choose fixed-red inputs where the elementary modular grids fail and the largest speeds are close enough that Session 17's separated-group bound does not certify them. Before looking up a full-clock witness, use the relative speeds to choose which opponent to omit and predict one or more retained openings. Measure the exact speeds that could erase those openings, and ask whether the chosen opponent can belong to all the lists. Keep isolated instants in the test. Record an unresolved input whenever this procedure fails, even if an independent full-clock check finds a winner.

The square-dial result leaves the first unexhausted count at twelve distinct unit classes, plus cases with a relative speed divisible by 361. Sharpening that count would enlarge the certified family. The two controls show why a general argument also has to change time or change dials. None of the proofs in this note assumes an unrestricted eighteen-runner theorem.
