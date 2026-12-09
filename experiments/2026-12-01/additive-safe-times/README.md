# Can several safe times rule out an unknown opponent?

The earlier [marked-track work](../gap-shapes/pass-order/README.md) remains bookmarked at the question of which interior overtakes can be discarded. This experiment changes the object of study. We take the set of times when a smaller lineup already works and add those times together on the clock. The **individual summands** are possible lonely times. The combined time lets us prove that an opponent of unspecified speed cannot spoil all the summands.

## A four-runner experiment one can do by hand

Fix the observer at zero, keep speeds 1 and 5, and reserve a place for any positive integer speed. The final requirement is a quarter lap. In twentieths of a period the two old opponents are both clear precisely on the three closed intervals [5,7], [9,11], [13,15]. They occupy only 30% of the clock. Adding pairs of these intervals makes the consecutive intervals [10,14], [14,18], [18,22], [22,26], [26,30]. Together they run from one half to one and a half periods, covering the entire clock modulo one.

![Three safe windows and the pairwise sums that fill the clock](additive-times.svg)

Give the extra runner any nonzero integer speed. Choose a combined time at which it is half a lap away. Write that time as the sum of two old-safe times. If the new runner were strictly less than a quarter lap away at each summand, its distance at their sum would be strictly less than half a lap by the triangle inequality. Thus one summand works. For speed 2 a combined time is 1/4, represented by 1/2 + 3/4 modulo one. At 1/2 speed 2 is back at zero. At 3/4 speeds 1 and 5 are both exactly a quarter lap away and speed 2 is half a lap away.

## The general certificate

Write $n$ for the total runner count. Work in original time modulo one for integer speeds. Fix an observer and take absolute values of relative speeds, since distance to the nearest integer is symmetric. Let $A$ be the closed set of times at which the $n-2$ retained opponents have clearance at least $1/n$. Write $mA$ for all sums modulo one of exactly $m$ elements of $A$, with repetitions allowed.

For every nonzero integer $v$,

$$
D_v=\max_{a\in A}\|va\| \quad\text{satisfies}\quad D_v\ge \frac{\mu(mA)}{2m}.
$$

Indeed, every $x\in mA$ satisfies $\|vx\|\le mD_v$. Multiplication by $v$ preserves uniform measure on the circle. The set of such $x$ has measure at most $\min(2mD_v,1)$. In particular $\mu(mA)\ge2m/n$ certifies **every** possible added speed. A useful special case is $mA$ equal to the circle for $m\le n/2$. Nonemptiness of $A$ is understood in the displayed maximum and holds for the cores considered here. Results for a fixed core concern the designated observer. Signed relative speeds are allowed. Rational speeds reduce to integers by a common change of time scale.

There is a second certificate. With $m=\lfloor n/2\rfloor$, for each proposed speed $v$ it suffices that $mA$ meet one of the points $(2j+1)/(2v)$, whose image is the antipode. If $mA$ contains a closed arc of length $L>0$, this happens automatically for $v\ge\lceil1/L\rceil$. Test the smaller positive integers outside the core exactly. A missed antipode is inconclusive. Compactness, closed arcs and the strict inequality for a blocker are used throughout.

## A construction for every runner count

For the consecutive core $1,2,\ldots,n-2$, **six old-safe times suffice to sum to any point on the clock for every $n\ge3$**. Thus at $n\ge12$ the above certificate implies that for every added integer speed there is a time when that speed is at least $1/12$ away while all retained speeds are at least $1/n$ away. The equality threshold is kept fixed at the final runner count.

1. The core-safe set contains all fractions $a/n$ with $a$ coprime to $n$, and all $b/(n-1)$ with $b$ coprime to $n-1$. Multiplication by a unit leaves each old speed nonzero modulo the respective denominator.
2. Sums of two units modulo an odd integer attain every residue. For an even modulus they attain every even residue. To write $x=u+(x-u)$ choose $u$ avoiding $0,x$ modulo each odd prime divisor, which is always possible. At 2 choose $u$ odd when $x$ is even. Combine the choices using the Chinese remainder theorem. Modulo 2 itself the two units sum to 0, as required.
3. Use two summands from each denominator. Since $n$ and $n-1$ are coprime and exactly one is even, their sums contain the entire grid of spacing $2/[n(n-1)]$. In units of $1/[n(n-1)]$ the residues are precisely the even ones by the Chinese remainder theorem.
4. The arc $I=[1/n,(n-1)/(n(n-2))]$ is also core-safe: for every $1\le j\le n-2$ the ordinary product $jt$ lies between $1/n$ and $(n-1)/n$. The length of $I+I$ is $2/[n(n-2)]$, at least the grid spacing. Translating it to each grid point covers the circle, giving six summands in total.

The same argument works for any core with two coprime denominators whose unit times are safe and a safe interval long enough to bridge the resulting grid. This proof establishes an additive property and a conservative margin for the added speed. Prescribed-interval methods also cover consecutive cores and related structured families. It does not establish priority for the existence of a lonely time in this family.

## What the tests ruled out

The [original design](DESIGN.md) predicted a universal full-circle test and specified the counterexample search in advance. It failed already for the core $(1,2)$ at $n=4$. Its safe set is $[1/4,3/8]\cup[5/8,3/4]$. The two-fold sum misses $(1/8,1/4)$ and its reflection. Adding speed 3 nevertheless gives the valid isolated instants $1/4$ and $3/4$.

The weaker antipode test can also fail. At $n=4$, core $(3,12)$ has $2A$ disjoint from $(11/24,13/24)$, missing the antipode for the added speed 1. Yet time $7/16$ clears all three moving speeds. This is an obstruction to the certificate itself.

| Panel | Core sets | Full-circle certificate | Full circle despite original measure below $2/n$ | All additions certified by either test |
| --- | ---: | ---: | ---: | ---: |
| Every size $n-2$ subset of 1–12, $n=4,\ldots,9$ | 3,289 | 3,016 | 3,005 | 3,274 |
| Seventeen runners, remove any one speed from 1–16 | 16 | 16 | 16 | 16 |
| Eighteen runners, remove any one speed from 1–17 | 17 | 17 | 17 | 17 |

For the 17- and 18-runner panels the last speed can be **any positive integer**, however large. Each row describes a specified collection of cores, not arbitrary races at that runner count. The 17-runner consecutive core occupies only $11384/765765$ of the clock. Its four-fold sum is the whole clock. It follows that any one added speed can reach at least $1/8$ while that core keeps clearance $1/17$. [Core census](census.csv)

**Choosing the omitted opponent.** The [follow-up protocol](DELETION-TEST.md) tests whether every lineup has a deletion whose remainder certifies every possible addition. All 3,718 lineups in the specified speed box and all 84 fresh lineups had such a deletion. A deliberately constructed counterexample to the unrestricted same-scale claim is $(3,12,48)$ at $n=4$. In core $(3,12)$ or $(3,48)$, having $1/2$ in $2A$ would require two safe times a half-period apart, because $A=-A$. The two speed-3 phases are opposite. For both to be a quarter lap clear they must be at $1/4$ and $3/4$. At either, every speed divisible by 12 sits at zero. Thus both cores miss the antipode for an added speed 1. Core $(12,48)$ is the fourfold frequency scaling of $(3,12)$ and fails for an added speed 4. None meets the separate measure test: for each core $A$ is a proper closed subset of a single old runner's safe half-period set, of strictly smaller measure, and $2A$ misses an open arc for its failing speed. The original race clears, for example, at $t=1/9$: its phases are $1/3,1/3,1/3$. Dividing the whole lineup by three gives $(1,4,16)$, for which the test does find certifying deletions. The unresolved question is which failures remain after normalizing and restricting attention to the actual speed that must be reinserted. [Deletion ledger](deletions.csv)

In fact every $(a,4a,16a)$ with odd $a>1$ gives the same obstruction at the original speed scale. For the first two cores containing $a$, speed $a$ advances a half lap modulo one between times separated by $1/2$, forcing both phases onto the quarter marks if both are safe. The faster multiple of $4a$ is then at zero. For $(4a,16a)$ apply the same argument after the fourfold time change. The missed added speeds are respectively 1, 1, and 4 depending on which pair is retained. The core measures are all $1/4$ and the pair-sum measures are $3/4,15/16,3/4$ for the ordered list of cores $(a,4a),(a,16a),(4a,16a)$. These values follow by scaling the checked intervals, since the preimage of a circle sum under integer multiplication equals the sum of the preimages. Thus the mass test also fails for the whole family.

**Adversarial follow-up.** Wider exhaustive boxes contained 275,564 lineups in total. For 4 through 8 runners the maximum moving speeds checked were 64, 48, 20, 17 and 16, respectively. The only lineup for which every deletion failed both universal certificates was $(3,12,48)$. No lineup with greatest common divisor one failed in this finite search. In a separate small stress panel all 45 deliberately constructed primitive prime-product lineups passed. The widened boxes overlap the earlier census and were chosen after it. The numbers give no frequency estimate for unrestricted speeds. [Stress-test results](stress-results.csv) · [Reproduction](stress.py)

**Independent checks.** The main implementation sums integer-coordinate closed intervals modulo the period. A second implementation built safe cells from all threshold crossings and summed on the real line before reducing modulo one. It checked 113 selected rows, including all large-panel cores and every antipode failure, and verified 293 distinct original races with the project's full-period checker. The grid construction was checked through $n=120$ and the full six-fold interval sum through $n=30$. [Independent checker](verify.py) · [Construction and deletion checks](deletions.py)

## Prior work and parallel ideas

Tao used Bohr-set covers and additive combinatorics for Lonely Runner. Circle sumset inequalities go back to Raikov, Macbeath and Kneser. A character mapping a set into a short arc also has a classical interpretation in terms of polar sets. The specific use tested here is to add safe times of a smaller race to force success against an unspecified final speed, even when the total safe duration is too small for the direct measure argument. A targeted literature search did not establish whether this exact certificate was previously used. Nearby prescribed-interval work on insertions reinforces why solving a structured extension family alone is insufficient for a novelty claim. [Tao on Lonely Runner](https://arxiv.org/abs/1701.02048) · [Kneser's inequality and inverse results](https://arxiv.org/abs/1711.04337) · [Polar sets](https://arxiv.org/abs/0807.3846) · [Related insertion result](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/)

Two independently developed candidates concern the *speed lists* that could support a tight race or counterexample. The [signed subset-sum argument](PARITY.md) gives necessary parity relations for 19 or more total runners. The [conditional Fourier bound](SECOND-ROUTE.md) bounds the size of a primitive counterexample assuming smaller cases and is weaker than specialized known bounds in some relevant dimensions. Both derivations merit independent mathematical review. Neither settles the general conjecture. A third proposal based on finding a stationary point of a smooth sum of independent runner energies faces an explicit obstruction: at threshold $1/6$, both $(1,2,3,4,5)$ and $(1,3,4,5,9)$ have only the two witnesses $\pm1/6$, but replacing speed 2 by 9 changes that objective's derivative there by $2f'_2(1/3)$ for symmetric differentiable periodic per-speed profiles. A nonzero derivative difference prevents both races from being solved by such a stationary-point rule.

To reproduce, run sumsets.py, deletions.py and verify.py in that order with Python 3. The chart is generated by figure.py.
