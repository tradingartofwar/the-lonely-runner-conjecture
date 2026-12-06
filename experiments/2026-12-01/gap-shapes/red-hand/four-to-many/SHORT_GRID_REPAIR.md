# Moving off a completely blocked short grid

Fix a red runner in a clock with $N\ge 2$ hands. Write $D$ for the list of $N-1$ positive absolute speed differences from red, retaining multiplicities, and $M=\max D$. All speeds in this note are integers. A time qualifies when $\|dt\|\ge1/N$ for every $d\in D$, with $\|x\|$ the distance to the nearest integer. A signed class modulo $q$ is the pair of residues $\{r,-r\}$.

## Repairing a single obstruction

Take an integer $q=N+k$ with $0<k<N$. Assume $q$ divides no member of $D$. Suppose a particular opponent $d$ is coprime to $q$ and is the only opponent in its signed class. Choose $a\equiv d^{-1}\pmod q$. At time $t_0=a/q$, the pivot $d$ is at tick 1 and all other opponents are at least two ticks from red.

If
$$
 (N-k)d\ \ge\ kM,
$$
then the following time qualifies:
$$
 t=\frac aq+\frac{k}{Nqd}.
$$
Indeed, the pivot reaches exactly $1/N$. Every other opponent travels a distance at most $kM/(Nqd)$, bounded by $(N-k)/(Nq)=2/q-1/N$. The distance to the nearest integer is 1-Lipschitz, so all other opponents retain at least one ruler. Equality is included. This argument does not require the whole old grid to fail.

If $N\ge3$ and the whole old grid did fail, a different pair-sum grid now has a qualifying time. Maximize the continuous piecewise-linear clearance on the closed qualifying component containing $t$. At a maximum below $1/2$, some active opponent has positive slope and another has negative slope. Their phases are opposite, hence $(u+v)t_{\max}\in\mathbb Z$ for their magnitudes $u,v$. At a maximum of $1/2$, all phases equal $1/2$ and any two opponents work. In both cases their sum differs from $q$, since the whole $q$-grid failed.

### An exact orientation test for a fastest pivot

Suppose $d=M$ satisfies the same coprimality, uniqueness and absence-of-zero hypotheses. Allow $0<k\le N$. At the proposed time a nonpivot originally at tick $r\in\{2,\ldots,q-2\}$ advances by $ke/(NM)\le1$ ticks, where $e$ is its speed. The required tick distance is $q/N=1+k/N\le2$. All original ticks through $q-3$ stay within the safe closed interval $[q/N,q-q/N]$; a hand starting on $q-2$ stays safe exactly when $ke\le(N-k)M$. Consequently the proposed time qualifies if and only if every $e\equiv-2M\pmod q$ satisfies that inequality (with the pivot excluded). This allows a check through $q=2N$. For $q\le3N/2$, the inequality holds for every nonpivot automatically.

## How many singleton speeds must a blocked prime grid leave?

Let $p=N+k$ be an odd prime, $0<k<N$, and suppose $p$ divides no member of $D$. At $a/p$ with $a\ne0$, exactly the ticks $\pm1$ can spoil red. Thus the entire grid fails precisely if all $K=(p-1)/2$ signed nonzero classes occur among the $N-1$ opponents. If $S$ of these classes occur exactly once, then
$$
 N-1\ge S+2(K-S),\qquad S\ge p-N=k.
$$
For each singleton the preceding repair applies when $(N-k)d\ge kM$. In particular, put the magnitudes in nondecreasing order $d_1,\ldots,d_{N-1}$, retaining multiplicity. Whenever
$$
 (N-k)d_k\ge kM,
$$
some old prime-grid time works or a singleton repair works. Otherwise, in a clock with no qualifying time, a prime $p$ free of zero residues would force at least $k$ different singleton magnitudes strictly below $kM/(N-k)$. The estimate is informative for $k\le N/2$. These statements apply at arbitrary clock sizes and supply sufficient conditions on the speeds.

For pairwise distinct magnitudes another necessary condition follows. Since the fastest pivot always meets the size inequality for $N<p\le3N/2$, every prime in that band would have to divide
$$
 \left(\prod_{d\in D}d\right)\prod_{d<M}(M-d)(M+d)
$$
in a counterexample. Otherwise there is no zero residue and the fastest pivot is coprime to $p$ and alone in its signed class.

## Eight hands, with an erased pair-sum grid

Take red at zero and $D=\{1,3,4,5,10,12,13\}$. At the denominator $q=1+10=11$, every signed class occurs and every numerator fails. The fastest speed $13\equiv2\pmod{11}$ is alone in its signed class. Its inverse is 6. Moving from $6/11$ by $3/(8\cdot11\cdot13)$ gives $57/104$. At this new time the clearance is exactly $1/8$. At the nearby time $5/9=10/(5+13)$, the pair $5,13$ gives the larger clearance $2/9$.

There is also a ten-hand example with opponents $1,2,3,4,7,8,9,10,60$. The entire 11-grid is blocked. Only speed 60 blocks at $9/11$. The correction $1/6600$ yields $491/600$, at exactly one ruler. This calculation is checked in [the general proof checker](check_general_proof.py).

## An arbitrarily long run of failures using the smallest speed as anchor

For every positive integer $h$, a primitive speed list exists where pairing its smallest magnitude with each of the next $h$ smallest magnitudes produces $h$ completely blocked grids. None of these failures involves a speed divisible by its grid denominator. A later partner of that same smallest magnitude supplies an explicit qualifying time.

Choose $N$ sufficiently large and $h$ distinct odd primes $q_i\in(N+1,3N/2)$, with $N/4>h+2$. Existence follows from the prime number theorem. Begin the speed list with
$$
 B=\{1,q_1-1,\ldots,q_h-1\}.
$$
No $q_i$ divides a member of $B$. The numbers $q_j-1$ are positive even integers smaller than $2q_i$, so none can be a positive multiple of the odd prime $q_i$. There are $L=N-h-2$ free speed slots; this exceeds $(q_i-1)/2$ for each $i$. For each $q_i$ independently assign the slots representatives of every missing signed nonzero class, and residue 1 for spare slots. Also prescribe residue $-1\pmod N$ for every slot. The moduli $N,q_1,\ldots,q_h$ are pairwise coprime. The Chinese remainder theorem supplies speeds meeting all assignments. Choose distinct lifts above every member of $B$.

Every $q_i$-grid is fully covered and has no zero speed residue. The list is primitive because it contains 1. At $1/N$ every speed is nonzero modulo $N$, so the clearance is exactly $1/N$ thanks to speed 1. Every added lift $x$ satisfies $N\mid 1+x$, hence this time lies on a later pair grid $1+x$. This rules out a uniform bound on how far a smallest-speed search must go when its partner is tried in ascending speed order. It leaves open adaptive choices of pairs.

## Related results and verification

Yuhan Zhang's [Theorem 2.9](https://arxiv.org/html/2608.13599v3) uses an inverse-modulus witness after deleting an entry from a consecutive speed set. Barajas and Serra's [Lemma 2](https://doi.org/10.37236/772) filters prime-power residue layers. Modular inverse witnesses and congruence filters have established precedents. The argument above is presented as an independently derived conditional criterion without a priority claim.

Run `python3 check_short_grid_repair.py` for exact tests of the repair, signed-class count, order statistic, sharp orientation test, eight-hand example, and CRT panels.
