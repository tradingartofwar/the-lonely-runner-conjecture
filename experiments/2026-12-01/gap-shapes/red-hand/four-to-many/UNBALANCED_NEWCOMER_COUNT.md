# How many old openings can one newcomer spoil?

**LR7 proof candidate, December 4, 2026.** On the [unbalanced three-group clock](MIDPOINT_FOLDS.md), with zero red and one additional hand of any distinct real speed, one can choose an arithmetic progression of 500,009 positive observation times. At least **499,996** observations clear every original opponent by the original million-hand ruler. Of those, **at most one** is spoiled at the new ruler. At least **499,996 survive** in every case, as the case counts below show. Every count includes equality as a success.

Each progression is specified as a whole. Once chosen, we retain every index passing the original-hand test. The count is of observation times, one per distinct winding of the original speed-$p$ hand modulo the original clock's period. It does not count all instants in a continuous interval. Some schedules require waiting many periods. There is no waiting-time bound uniform in the newcomer speed.

| Newcomer relative to red | Original-safe observations | Maximum spoiled |
| --- | ---: | ---: |
| Any noninteger real | 500,006 | 0 |
| Integer not divisible by 500,009 | 500,006 | 1 |
| Nonzero integer divisible by 500,009 | At least 499,996 | 0 |

## The clock and the old observations

Write $p=500009$, $M=1000000$, $N=M+1$, and $\rho=1/N$. The old speeds are $0,p$ and $1+ip,(i+1)p-1$ for $0\le i<499999$. Write $w$ for the absolute value of the newcomer's nonzero relative speed. Write $|a|_p$ for distance to the nearest multiple of $p$, and $\|x\|$ for distance to the nearest integer.

For integers $2\le b\le13$, $u\ge0$, $K>0$ with $p\nmid K$, observe
$$t_j=(u+Kj+1/b)/p,\qquad 0\le j<p.$$
The $p$ hand is $1/b$ from red. The $+1$ group occupies $t_j+i/b$ modulo one and fills all $b$ residues. The other outer group has the same distances after reflection and reordering. The nearest old gap is consequently
$$g(t_j)=\frac{\|bt_j\|}{b}=\frac{|b(u+Kj)+1|_p}{bp}.$$
The numerator runs through the absolute residues of a complete dial. Exactly $2\lceil bp/M\rceil-1$ indices fail the original threshold $1/M$. For halves and thirds this excludes three indices. Even for thirteenths it excludes only thirteen. The same excluded counts apply at $1/N$ for these denominators. The integer parts $u+Kj$ modulo $p$ are distinct, so each observation represents a different part of the old cycle separated by a collision of the $p$ hand with red.

## Where page 70 works differently

The [prompt](LR7_ZETA_PAPER.md) points to Theorem III.3.1(b)–(c) on [page 70 of the November 22 working draft](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=70). Part (b) excludes bounded integer relations between differences of three distinct elements of a specially constructed set. In (c), three exact progression hits on a translate at indices $a<b<c$ would yield such a relation after eliminating the common step. The order and size hypotheses let the proof lift the congruence to an equality between integers. On the clock, the forbidden set is an open arc of positive width. It can contain many distinct, equally spaced phases. A near collision is already a spoiled observation.

Take the ordinary half-turn observations $s_j=(j+1/2)/p$ and $D=2N$. At $w=2p+1/D$ the phase is $2j+1+s_j/D$. Every one of the 500,006 original-safe observations is spoiled, with positive distance less than $1/(2N)$. For example $j=1,2,3$ give three consecutive original-safe near misses. In fact the phase step has additive order $pD$, much greater than $4p$. A large order alone gives no clock bound. At $w=1/D$ even the entire time interval $[0,1]$ is spoiled.

There is a direct rescue for both speeds. Look again exactly $N$ old periods later. Every original hand is in the identical position, and each newcomer has advanced half a turn modulo one. All 500,006 openings survive, in the same order.

One can also rescue both examples by taking $t_j=(Dj+1/2)/p$. Since $D$ is coprime to $p$, the original clock visits the same half-turn pictures in a different order, possibly in later periods. Both newcomers now have phases $j/p+1/(2pD)$ modulo one. Only $j=0$ can be too close and that index already fails the original-hand test. All 500,006 survive. The earlier [rotating-addition count](MIDPOINT_FOLDS.md) uses the same underlying fact about the spacing of clock phases.

## Why the bound holds for every real newcomer

**Integer $w$, with $p\nmid w$.** Use $b=3,u=0,K=1$. In units of $1/p$, the newcomer visits every integer modulo $p$, shifted by $w/3$. The offset from the nearest integer is $0$ or $1/3$. The second closest position to red is at least $2/(3p)>1/N$. Thus at most one observation is spoiled even before testing the old hands. Speed 5 attains one on this grid. On the ordinary half-turn grid the upper bound is two by spacing, and speed 3 attains it. Its two strict losses are each $1/1000018$ from red.

**Nonintegral rational $w=A/D$ in lowest terms, $D\ge2$.** Use $b=2$ to preserve all 500,006 original-safe pictures.

- If $p\nmid A$, choose $K$ inverse to $A$ modulo $pD$. This stride permutes the old windings and advances the newcomer by $1/(pD)$ modulo one at each observation. Its $p$ positions span an arc of length $(p-1)/(pD)$. Changing $u$ rotates the center of that arc through a grid of spacing $1/(pD)$. Put the center within $1/(2pD)$ of the opposite side of the clock. Every newcomer distance is then at least $1/2-1/(2D)\ge1/4$.
- If $p\mid A$, write $A=ph$. Here $p\nmid D$ and $h$ is coprime to $D$. Set $K=D$ so all newcomer phases coincide. Changing $u$ rotates their common position on a grid of spacing $1/D$, giving distance at least $1/2-1/(2D)\ge1/4$.

**Irrational $w$.** Again use $b=2$. Choose a nonnegative integer $u$ so that $(u+1/2)w/p$ is between $3/8$ and $5/8$ modulo one. Choose $K=1+pk$ with $k\ge0$ and $\|Kw/p\|<1/(8p)$. These choices exist by density of irrational rotations, applied to $w/p$ and $w$ respectively. The total drift of the newcomer across all $p$ observations is less than $1/8$. All the old pictures recur and the newcomer stays at least $1/4$ from red.

**Integer $w=ph$.** Try $b=2,\ldots,13$ with $u=0,K=1$. If any $b$ fails to divide $h$, then the newcomer always stays at distance $\|h/b\|\ge1/b$. At least $p-13$ observations clear every old hand and all survive.

If every $b$ divides $h$, then $h$ is even and at least $\operatorname{lcm}(2,\ldots,13)=360360$. Shift the half-turn progression by the same $\delta=1/(Nw)$ at every index. The newcomer had phase zero at every observation and now stands exactly one ruler away at every one. For the $p-5$ indices with $|2j+1|_p\ge3$, the initial old gap was at least $3/(2p)$. The maximum old speed $R=499999p-1$ is less than $p^2$, so the new old gap is at least
$$3/(2p)-R\delta > 3/(2p)-p/(360360N)>1/M.$$
These indices guarantee the count. Any further old-safe indices on the shifted progression also survive. Since $p\delta<1/2$, the observations still represent different old windings.

## Reproduction and transfer question

Run `python check_unbalanced_newcomer_count.py` in this directory. The [checker](check_unbalanced_newcomer_count.py) enumerates complete observation grids using integer arithmetic, includes both near misses and exact edge clearance, compares selected observations directly against all 999,999 old opponents, and cross-checks every fold from 2 to 13 on a smaller clock. The irrational result follows from the proof. The counts concern this lineup, red at zero, and one newcomer.

**Open.** Which other old clocks admit an arithmetic progression that visits many original-safe windings and still allows the starting time or stride to change without losing them? The three remainder classes supply that freedom here. A general extension would need a way to find it from the old speeds.
