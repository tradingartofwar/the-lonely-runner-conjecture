# When doubling the peak time reveals a different group of blockers

**Below a full-period peak of one third, at least nine opponents are needed for every single and pair mute to fail while a triple succeeds. Nine suffice.** The reason is a relationship between two instants. At the original peak there must be at least three opponents limiting clearance just before the peak and three others just after it. Doubling that instant moves every one of those opponents farther away. To keep the original peak protected against two mutes, three *other* opponents must now be close.

We keep a stationary observer, distinct positive integer opponent speeds, a common start, and the entire original period $[0,1]$. A mute omits that opponent only from the distance measurement. The original qualifying threshold stays fixed within each race. Write $d_v(t)=\|vt\|$ for distance to the nearest integer, $C=\max_t\min_v d_v(t)$ for the original peak, and $r$ for the fewest mutes that increase it strictly while leaving at least one opponent active. At $C=1/2$ no such group exists.

## One comparison on the same clock

| Opponents | Original threshold | Original peak at $3/7$ | Smallest successful mute, one choice | Revised peak at $6/7$ |
|---|---:|---:|---|---:|
| $1,3,4,6,18,24$ | $1/7$ | $2/7$ | $1,6$ | $3/7$ |
| The same six plus $10,15,25$ | $1/10$ | $2/7$ | $1,6,15$ | $3/7$ |

The track gives the positions at each instant. Keeping the signed phases on one clock makes a prediction possible before searching. Anyone at $2/7$ from zero has phase $2/7$ or $5/7$. Doubling sends those phases to $4/7$ and $3/7$, both at distance $3/7$. Only runners who were farther away at the peak can prevent this opening. In the larger race they exchange roles as follows.

| Speeds in the nine-opponent race | Distance at $3/7$ | Distance at $6/7$ |
|---|---:|---:|
| $3,4,10,18,24,25$ | $2/7$ | $3/7$ |
| $1,6,15$ | $3/7$ | $1/7$ |

With all nine active, the original maximizers are $3/7,4/7$. With speeds $1,6,15$ muted the only maximizers are $1/7,6/7$. The track display keeps the three muted runners visible in gray. Open the nine-opponent race, select **Double time**, then **Load example mutes**. [Muting Lab](https://lonely-runner-muting-lab.senthein.chatgpt.site/?race=nine) · [Every exact position and distance](witnesses.csv)

### Why smaller removals fail everywhere

Split the nine speeds into three disjoint groups, $(1,3,4)$, $6(1,3,4)$, and $5(2,3,5)$. Each group keeps someone within $2/7$ of zero at *every* instant. The short certificates below list consecutive closed intervals and the speed that covers each interval. Each row follows by checking $|vt-k|\le 2/7$ at both ends for a single integer $k$. Reflection covers the second half of the period. Multiplying all speeds in a group by an integer composes its coverage with the same multiplication of time modulo one.

| Group | Successive endpoints in $[0,1/2]$ | Covering speeds in order |
|---|---|---|
| $(1,3,4)$ | $0,2/7,3/7,1/2$ | $1,3,4$ |
| $(2,3,5)$ | $0,1/7,9/35,3/7,1/2$ | $2,5,3,2$ |

Any two mutes in the larger race leave an entire group intact. All three groups attain $2/7$ together at $3/7$, so the peak is exactly $2/7$ after every one of the nine single mutes and all 36 pair mutes. In the six-opponent race, either one of the first two groups survives any single mute. At $6/7$, removing the listed runners opens $3/7$ in both races. The surviving speeds 3 and 4 cap the revised peak there. Indeed, if both were farther than $3/7$, then $3t$ and $4t$ would each be within $1/14$ of a half-integer. In the identity $4(3t)-3(4t)=0$, the corresponding combination of half-integers is a half-integer and the total error is strictly less than $7/14$. This is impossible.

## Counting opponents at a peak and at its multiples

At a time $t_*$ where the original peak $0<C<1/2$ is attained, call an opponent a contact when $d_v(t_*)=C$. Each contact has a strictly rising or strictly falling distance curve near $t_*$. All other distances are strictly above $C$ and stay above it in a sufficiently small neighborhood. There must be both a rising and a falling contact, since otherwise moving a little in one direction improves the original peak.

Mute all rising contacts and move slightly left. Every surviving distance is then greater than $C$. The falling contacts similarly give an improving set by moving slightly right. Therefore **there are at least $r$ rising and $r$ falling contacts at every original peak**. In particular $m\ge2r$ for $m$ opponents.

For an integer $L$, every original contact has distance $\|LC\|$ at $Lt_*$, regardless of which side of zero it occupied at $t_*$. Whenever $\|LC\|>C$, none of the original contacts can block that new instant. At least $r$ opponents must nevertheless be at distance at most $C$ there. Otherwise muting that smaller set would give a strict improvement, with the old contacts still active. These are disjoint groups, so **$m\ge3r$ whenever some integer multiple of $C$ has distance greater than $C$**.

In particular $L=2$ works throughout $0<C<1/3$. Up to $C=1/4$ its distance is $2C$. Above $1/4$ and below $1/3$ it is $1-2C$. The strict inequality ceases exactly at $1/3$, where the [earlier six-opponent example](../README.md) really does require three mutes. The lower bound $m\ge3r$ is sharp at $C=2/7$ for any $r\ge1$. Take disjoint copies $15^j(1,3,4)$ for $0\le j<r$. All cap $2/7$, all attain it at $3/7$, and muting the $r$ speeds $15^j$ together leaves only distances $3/7$ at $6/7$ (since $15\equiv1\bmod 7$).

### Which peaks are possible when $2r\le m<3r$?

For integer speeds $C$ is rational. The lower envelope is piecewise affine with integer slopes and intercepts between bends, and every maximum is at a bend or crossing. Write $C=p/q$ in lowest terms. As $L$ ranges over integers, $Lp$ ranges over all residues modulo $q$. The largest possible $\|LC\|$ is $\lfloor q/2\rfloor/q$. When $m<3r$, the bound just proved forces $C$ to equal that maximum. Since an improvable peak is less than $1/2$, the possible values are therefore

$$C=\frac{q-1}{2q},\qquad q=3,5,7,9,\ldots.$$

Every listed height is achievable for each $r$ and $2r\le m<3r$. Start with disjoint pairs $(a,(q-1)a)$, where $a=1+2qj$ for $j=0,\ldots,r-1$. The odd and even members are distinct. Each pair always keeps one member at distance at most $C$. To see this, if $\|at\|>C$, then $at$ is within $1/(2q)$ of a half-integer. Multiplication by the even number $q-1$ puts its partner strictly within $C$ of an integer. At $t=C$ both distances equal $C$ in every pair. Any set of fewer than $r$ mutes leaves a whole pair. Muting all $r$ even members gives $1/2$ at $t=1/2$. For $m>2r$, add distinct further odd speeds of the same form $1+2qj$. They have distance $C$ at $t=C$ and $1/2$ at $t=1/2$, preserving both conclusions.

The two-speed heights and the use of opposite-slope contacts are established in Kravitz, *Barely lonely runners and very lonely runners*, Proposition 2.1 and Theorem 4.1. Here the quantity being counted is the minimum number of mutes, and the extra restriction comes from comparing all contacts at an integer multiple of the same time. This project makes no priority claim. [Kravitz (2021)](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf)

## Frozen test and independent checks

The prediction and the speed bound were recorded before the census. We included every six-element subset of speeds $1,\ldots,24$, including scaled copies. The search compares full-period maxima after removals without using the predicted $1/3$ cutoff. Reflection permits a half-period grid. A peak time is a corner with denominator dividing $2v$ or an opposite-slope crossing with denominator dividing $u+v$. With speed bound $B$, all reduced fractions through denominator $2B$ therefore include every maximum, and their heights have the same denominator bound. Bitsets intersect the times where each speed attains at least a proposed height. [Frozen prediction](FREEZE.md) · [Census program](census.py)

| Fewest mutes raising the peak | All six-speed lineups | Lineups with $C<1/3$ |
|---|---:|---:|
| One | 128,024 | 114,049 |
| Two | 5,415 | 118 |
| Three | 232 | 0 |
| Already at $1/2$ | 925 | 0 |
| **Total** | **134,596** | **114,167** |

The 232 three-mute cases had original peaks $1/3$ (88), $2/5$ (133), $3/7$ (10) and $4/9$ (1). Every peak had three contacts on each side. The local contact count alone is insufficient. At $C=1/3$ another 1,161 lineups also had three per side at the *first* peak, yet one mute raised clearance elsewhere. [Counts by exact height](census.csv) · [All three-mute lineups and their maximizing half-period times](three-mutes.csv)

The frozen near-miss selection gave 33 two-mute lineups with $1/4<C<1/3$, at least three even opponents and at least three speeds divisible by three. The smallest by maximum speed and then lexicographic order was $(2,3,4,5,9,12)$. At $t=1/7$ its peak is $2/7$. At $2/7$ only speeds 3 and 4 are closer than $3/7$, and muting them gives exactly $3/7$. Two other pairs work with different revised peaks, $(2,9)$ at $3/8$ and $(5,12)$ at $1/3$.

Run `python census.py` and then `python certify.py` here. The verifier uses the repository's affine-crossing checker and its separate closed-interval intersection. It checks every smaller removal in the named comparisons, the full peak lists and all 15 pair mutes for each of the 232 cases, 120 deterministic grid controls and 20 constructions across five denominators. From the parent folder, `python compare_viewer.py` checks complete maxima and qualifying windows for 787 display states, including every mute mask in the two new races. [Verifier](certify.py) · [Repository checker](../../../../lonely_runner/checker.py)

**Question carried to the next experiment.** At the minimum of nine opponents, must every race with $C<1/3$ that requires three mutes split into three disjoint trios, each of which caps clearance at $C$ throughout the period? The counting argument forces three different groups at particular instants. The stronger claim would give each group a job over the entire period. Seek a counterexample by checking whether any of the 280 partitions into three unlabeled trios has that property. The separate [middle-order investigation](../../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md) resumes at the recorded checkpoint.


The [fixed-trio experiment](trio-cover/README.md) answers this: three instants force incompatible assignments after changing speed 15 to 13. Of the 344 qualifying lineups through speed 25, just five admit a permanent partition.
