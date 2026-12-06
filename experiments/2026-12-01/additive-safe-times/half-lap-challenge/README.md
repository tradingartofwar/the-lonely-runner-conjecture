# When a good opening disappears on doubling

**Follow-up.** The [two-family proof](TRIANGLES.md) establishes the sharp two-time score for every retained sum triple and every retained three-term arithmetic progression, with arbitrary distinct positive integer additions.

The proposed two-time rule survived. Its single-time shortcut fails on an infinite family, including an easy five-runner race. A known result about shifting starting positions also rules out the proposed way to defeat the full rule. Any genuine failure needs three separated groups of phases occupying less than one-fifth of the circle.

## The same race, with one time or two

Fix the observer at 0, retain speeds 5, 7, 12 and add speed 1. Call a time old-safe if 5, 7 and 12 are all at least $1/5$ from zero. The two-time rule succeeds if speed 1 is at least $2/5$ from zero at a sum of two old-safe times. The triangle inequality guarantees it was at least $1/5$ away at one of the summands.

| Time | Position of speed 5 | Position of speed 7 | Position of speed 12 | Position of added speed 1 |
| --- | --- | --- | --- | --- |
| $1/24$ | $5/24$ | $7/24$ | $1/2$ | $1/24$ |
| $11/24$ | $7/24$ | $5/24$ | $1/2$ | $11/24$ |

Both times are old-safe. Their sum is half a period, giving the added runner the full half-lap displacement. At the second summand the actual five-runner race is already clear. Across the full period, **doubling a single old-safe time never works**: the largest $\|2t\|$ is $13/35<2/5$. The race's true best clearance is $6/19$ at $9/19$, nearly 58% above the required $1/5$. These three quantities answer different questions.

Why did we pick those particular times? Speed 12 is the sum of speeds 5 and 7. Put it half a lap around at the first time. The other two phases then sum to a half lap. Replace the time $s$ by $1/2-s$: the two odd-speed phases swap places and the even-speed phase stays at a half lap. The construction works with core $(a,a+2,2a+2)$ for all odd $a\ge5$. With added speed 1, repeating a single time fails whenever $a\equiv0,3,4\pmod5$. [Proof and exact endpoints](PROOFS.md)

## What a real counterexample would have to look like

Let $A$ be the old-safe times and $B=wA$ the set of positions the added runner can occupy then. Time reversal gives $A=-A$. Thus the largest distance at a sum of two times is just the **greatest circular separation of two points in $B$**. The shifted five-runner theorem, applied with the added runner starting half a lap ahead, guarantees at least one old-safe time with $\|wt\|\le3/10$. Ordinary common starts give one with $\|wt\|\ge1/5$. If either of those times has distance in $[1/5,3/10]$, repeating it succeeds. The simple half-lap concentration proposal is therefore ruled out for all distinct integer speeds. [Alcántara, Criado and Santos, Corollary 1.4](https://arxiv.org/abs/2506.13379)

In a failure both a lower and a higher group must remain. Symmetry and the $2/5$ diameter cutoff force all the positions into a small central arc and two reflected outer arcs, possibly after a half-turn rotation. Their **combined length is strictly below $1/5$**. This gives an immediately usable test. If the three old runners are clear for at least a fifth of the period, the two-time rule works for every distinct integer addition. The proofs also exclude any core with largest speed at least eight times its middle speed, and any core with no nonzero integer relation among the three speeds whose coefficients have absolute value at most 72. [Derivations and prior work](PROOFS.md)

![A race with three phase clusters of diameter 0.45 compared to a synthetic three-cluster set of diameter 0.39](three-arcs.svg)

The actual race in the figure is the closest to failure in the initial panels. With core $(1,4,5)$ and added speed 3, the exact pair score is $9/20$. The times $7/10$ and $9/20$ are old-safe, and the two added-runner phases are $1/10$ and $7/20$. Their sum is $9/20$. For the distance interpretation shown in the figure one can reflect $7/10$ to $3/10$, placing speed 3 at $-1/10$. The original full race's peak is $2/9$ at $4/9$ or $5/9$. In the artificial example all positions lie in $[-.08,.08]$ or $\pm[.305,.31]$ and the exact diameter is $.39$. The lower row is a geometric control illustrating the remaining gap in a proof.

## Exact counterexample search

Every row keeps the stationary observer, three distinct positive primitive core speeds and a fourth distinct positive integer speed. **The added speed is unbounded in every row.** Once an interval of the old two-time sumset has length at least $1/w$, it contains a time that puts speed $w$ at its antipode. Only smaller $w$ require individual checks. Cases falling exactly on the target count as successes.

| Panel | Cores | Core/addition pairs below a half lap | Lowest two-time score | Cores whose old-safe duration alone guarantees success |
| --- | ---: | ---: | --- | ---: |
| Previous core box through 48 | 14,665 | 266 | $9/20$ | 13,252 |
| New largest speed 49–64 | 20,538 | 209 | $32/65$ | 19,397 |
| All odd core speeds, largest 65–101 | 15,211 | 0 | $1/2$ | 14,656 |
| Five structured families | 740 | 111 | $1393/2805$ | 251 |
| Seeded ordinary draws | 120 | 0 | $1/2$ | 118 |

No initial-panel score was at or below $2/5$. The structured and ordinary panels can overlap the others. An independent endpoint-cell construction checked **all 578 distinct below-half core/addition pairs** by constructing the added runner's full phase set and measuring its diameter. [Initial design](DESIGN.md) · [Panel scores](panel-scores.csv) · [All exceptional scores](below-half.csv)

**Targeted follow-up.** We next generated primitive triples $1\le a<b\le120$, $c\in\{a+b-1,a+b,a+b+1\}$ with $c>\max(101,b)$. Of 12,075 such cores, 9,127 were certified for every speed just by the old-safe duration. On the others, 213,446 distinct per-core speed trials fell below the analytic large-speed cutoff. The added runner's phase coverage certified 210,530. Repeating a single time certified another 2,896. **Twenty required a closer look; all twenty attained exactly half a lap using distinct times.** The smaller $(5,7,12)$ example was derived after examining the survivor $(53,55,108)$ with added speed 1. [Frozen follow-up](RESONANCE-TEST.md) · [Counts](resonance-scores.csv) · [Remaining cases](resonance-survivors.csv)

The general two-time statement for unbounded five-runner speed lists remains open in this investigation. The next target is a three-cluster phase set coming from an actual core that has a short speed relation and old-safe duration below $1/5$. As a first symbolic family, vary the coefficients in $c=a+b$ and use its two reflected triangles to bound which phase clusters can coexist. The separate question about the order of marks on the track remains bookmarked in the project handoff.

Run challenge.py, resonance.py, verify.py and families.py in this order to regenerate or verify the records. The figure is generated by figure.py. All decisive computations use rational or integer arithmetic.
