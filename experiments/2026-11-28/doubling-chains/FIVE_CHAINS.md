# Five doubling chains guarantee a positive duration

**November 28, 2026 · Computer-assisted proof candidate (HYPOTHESIS).** Select a reference runner in a common-start race on a unit circle. Suppose its 17 distinct positive integer relative speed magnitudes partition into five chains of the form $a,2a,\ldots,2^{m-1}a$. The fraction of a unit period with all 17 distances **strictly greater than $1/18$ is at least $1/200$**. The five initial speeds can be arbitrarily large. Together with the [four-chain result](FOUR_CHAINS.md), this covers at most five chains. A common change of speed unit preserves the duration fraction.

The [previous estimate](FOUR_CHAINS.md) certified one of the 47 five-chain length patterns. Its weakest pattern was $2,3,4,4,4$. The improvement comes from using information discarded by that estimate. When two chains block unusually little time together, there are only finitely many possible ratios between their scales. At each such ratio we know the entire shape of their combined blocked times and can compare the other three chains against it.

## Account for the blocked time

Let $E_m$ be the set of phases where one of the speeds $2^0,2^1,\ldots,2^{m-1}$ in the doubling chain is within $1/18$ of the reference, with endpoints included. Write $B_m$ for its measure. The [18-cell recurrence](README.md#count-the-blocked-times-within-one-chain) computes all the $B_m$. Each event is a finite union of closed circular intervals; changes to endpoints preserve its measure.

Start with $1-\sum B_{m_i}$ and add back guaranteed overlaps. For overlap calculations alone, keep the first $\min(6,m_i)$ speeds of each chain. This gives lower bounds because the full chain contains its prefix. All blocked-time costs in the starting sum use the full lengths.

1. Choose a longest chain as the anchor. For each other chain compare its prefix with the anchor prefix. For sets of measures $b,d$, the ordinary target used here is their product minus $1/120$, rounded downward as specified below. If all four pairs meet their targets, adding their four overlaps to the starting sum gives at least $1/200$ for each length pattern. A multiplication of measures defines a threshold for this check; no statistical independence is assumed.
2. If a pair falls below target, the finite reduction below gives its exact reduced scale ratio $a/b$. Normalize its two starting speeds to $a$ and $b$, and let $F$ be the union of their blocked prefixes. Add their measured overlap once. Each of the other three chains can now earn an overlap with $F$. This is valid because its blocked times outside $F$ are the only ones that can add to the union after counting $F$.
3. Compute a universal lower bound for each of these three overlaps, allowing every possible scale. If their sum suffices, the case is complete. Otherwise use targets $|F|B_{\min(6,m)}-1/100$. The verifier checks that **any one** of the three meeting its target suffices when the other two receive their individual lower bounds. If none meets its target, all three remaining scale ratios to $F$ are on explicit finite lists.
4. All five speeds that generate the chains are now fixed up to a common factor. If the exact pair overlaps still leave the duration bound uncertain, certify enough entire time intervals directly against all 17 original speeds. For a cell of width $1/Q$, distance to the nearest integer for speed $v$ can fall by at most $v/(2Q)$ from its midpoint value. A midpoint distance greater than $1/18+v/(2Q)$ for every speed certifies the whole cell. The verifier locates at least $\lceil Q/200\rceil$ distinct such cells. This final step also covers candidate tuples with repeated speeds, which the original statement permits us to discard.

To see the accounting in step 2, replace two prefixes by their union, thereby recovering their common time once. Subtract each remaining prefix's time outside this union. Charging all omitted tails separately gives the same starting sum of full-chain costs, with the measured pair overlap and three overlaps against $F$ added back.

## Why the ratio lists are exhaustive

Let $E$ denote the new chain prefix and $F$ the other blocked set. Both are unions of arcs on rational grids. Let $b=|E|$, $d=|F|$, and let $P_E,P_F$ be the circular component counts. Normalize the two speeds to coprime integers $p,q$, in that order. Write
$$H_{E,q}(u)=\#\{0\le j<q:(j+u)/q\in E\}.$$
By the Chinese remainder theorem, the joint blocked measure $J$ is $\int_0^1 H_{E,q}(u) H_{F,p}(u)\,du/(pq)$. The mean of $H_{E,q}$ is $qb$. Each arc of length $L$ gets at least $qL-1$ grid hits almost everywhere, so $J\ge d(b-P_E/q)$. For a target $t<bd$, all $q\ge\lceil dP_E/(bd-t)\rceil$ are covered.

For each remaining $q$, form the periodic primitive
$$A(x)=\int_0^x\big(H_{E,q}(u)-qb\big)\,du.$$
It is piecewise linear and $A(1)=A(0)=0$. Splitting the integral for $J$ over the arcs $[l,r]$ of $F$ and changing variables gives the exact identity
$$J=bd+\frac1{pq}\sum_{[l,r]\subset F}\big(A(pr)-A(pl)\big),$$
where the sum is over the component arcs. The two pieces meeting at zero may be joined because $A$ is periodic. Therefore $J\ge bd-P_F(\max A-\min A)/(pq)$. All remaining $p$ to check are strictly below $\lceil P_F(\max A-\min A)/(q(bd-t))\rceil$. The checker evaluates the identity at the remaining coprime pairs.

The primitive is evaluated on integers. If $E$ uses cells of width $1/D$ and has $N$ blocked cells, multiply each centered cell height by $D$ to obtain $D H_{E,q}-qN$. Their prefix sums give $D^2 A$ at the cell boundaries. All endpoints of the scaled compound $F$ lie on a grid of size $M$ divisible by $D$. Integer linear interpolation gives $DM A$ at these endpoints and their integer multiples. This calculation uses the normalized shapes and the finite bounds, independent of the original speed magnitudes.

The verifier uses $U=1{,}080{,}000$ units per period. It charges $\lceil U B_m\rceil$ units for each full chain and credits $\lfloor U J\rfloor$ units for a measured overlap. The generic targets in these units are $\lfloor Ubd\rfloor-U/120$ and $\lfloor Ubd\rfloor-U/100$. The required guarantee is exactly 5,400 units.

## Reproduction and counterchecks

From the repository root, run Python 3.10+ on Linux with a C++17 compiler supporting 128-bit integers available as `c++`. The driver compiles the scanner in a temporary directory. Both files are part of this record.

```sh
python3 experiments/2026-11-28/doubling-chains/five_chains.py
```

The replay covers all 47 partitions of 17 into five positive lengths. The first split has 7,752 pair cases counted across length patterns and distinct prefix roles. Of these, 146 require the second list of exceptions. There are 7,120 final branches, reducing to 3,199 distinct normalized configurations. Dyadic grids of at most 8,192 cells suffice to certify the required duration directly. A separate exact interval-union sweep rechecks every distinct final configuration. Of those configurations, 644 have 17 distinct magnitudes. The smallest measured good duration among those 644 is $125693/997920$ (about 12.60%), at (length, scale) pairs $(1,10),(2,11),(3,7),(3,9),(8,1)$. This finite minimum applies only to the final list. The checks are deterministic. [Case reduction and physical verifier](five_chains.py) · [Exact overlap scanner](overlap_scan.cpp)

A second integration method computes shifted grid occupancies for both sets and integrates their product cell by cell. Its full list of 36 exceptional reduced scale pairs matches the primitive method for a two-speed chain against the compound formed by a length-two chain of scale 3 and a length-four chain of scale 2.

A physical control uses lengths $(2,3,4,4,4)$ and scales $(45,35,34,33,65)$. Each denominator from 2 through 17 divides at least one speed, yet time $9/23$ achieves clearance $2/23$. A separate interval-endpoint sweep gives strict good duration $597979/2506140$, about 23.86%. The uniform bound applies across all scales and is conservative.

## Remaining question

With six chains, lengths $(2,3,3,3,3,3)$ show a specific obstruction. Even replacing every overlap with its product of measures, the single-anchor estimate gives $-7/162$. The five-chain argument begins with a positive bound in that situation. A six-chain extension needs a way to account for simultaneous blocking among the other chains even when all individual pair overlaps are ordinary.

The claim concerns the selected runner. Independent mathematical review, novelty assessment and the general eighteen-runner problem remain open. Codex supplied the argument and implementation. Perarnau and Serra studied correlations of individual runners’ blocked times in 2016. The source comparison for doubling chains is in the [original note](README.md#replay-and-limits). [Perarnau and Serra](https://doi.org/10.37236/5123)
