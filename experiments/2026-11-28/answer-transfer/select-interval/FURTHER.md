# A half-turn meeting and a modular test for tightness

**Status, November 28, 2026.** These are AI-assisted proof candidates pending independent mathematical review. The arguments concern a fixed reference runner. They supplement the [selection protocol](PROTOCOL.md) and its prescribed benchmark. Priority remains open.

All $N\ge3$ runners start together on a circle of circumference one. Write $v_1,\ldots,v_{N-1}$ for the positive integer magnitudes of the other runners’ velocities relative to the reference. The phases below use positive speeds. Reflecting a runner with negative relative velocity preserves its distance to the reference and all its meeting times. At time $t$ the reference has clearance $F(t)=\min_i\|v_i t\|$, where $\|x\|$ is distance to the nearest integer. A **meeting** here means a runner reaches the reference. A lineup is **tight for this reference** when $\max_t F(t)=1/N$. Another reference can have a different maximum.

## Exact clearance immediately after the half-turn

At $t=1/2$, every even speed meets the reference and every odd speed is antipodal. Suppose there is at least one even speed. Let $w,W$ be the smallest and largest even speeds. If odd speeds occur, let $U$ be the largest odd speed. On the first open interval between reference meetings after $1/2$, put $x=t-1/2$. Its right endpoint in this coordinate is $\min\{1/W,1/(2U)\}$. Throughout the interval,

$$
F(1/2+x)=\min\{wx,\ 1-Wx,\ 1/2-Ux\}.
$$

Indeed, an even runner of speed $v$ has phase $vx$ between 0 and 1. The minimum over its distances to the two ends of that range, taken over all even runners, is $\min\{wx,1-Wx\}$. Each odd runner has phase $1/2+vx$ and clearance $1/2-vx$ through its next meeting. The fastest odd runner gives the smallest of these clearances.

The increasing line $wx$ first meets a decreasing line at

$$
x_* = \min\left\{\frac1{w+W},\frac1{2(w+U)}\right\}.
$$

This point is interior and its clearance $w x_*$ is the exact maximum in that interval. The allowed offsets at target $1/N$ form the closed interval

$$
\left[\frac1{Nw},\ \min\left\{\frac{N-1}{NW},\frac{N-2}{2NU}\right\}\right],
$$

which is empty if its lower endpoint exceeds its upper endpoint. Equivalently the cell passes exactly when $W\le (N-1)w$ and $2U\le (N-2)w$. Equality can leave just one safe time. Reflection about $1/2$ gives the same answer in the preceding cell. If all speeds are even, omit every term involving $U$. If all speeds are odd, $1/2$ itself has clearance $1/2$ and is a global maximizing time.

**A family that evades bounded rational grids.** For any positive integer $K$ and $N\ge4$, take the speeds

$$
0,\quad 1,\quad 2K,4K,\ldots,2K(N-2).
$$

The reference has clearance $1/(N-1)$ at $t=1/2+1/[2K(N-1)]$. The even runners there occupy the nonzero multiples of $1/(N-1)$, and speed 1 has clearance $1/2-1/[2K(N-1)]\ge1/(N-1)$. This is globally optimal. At any time the $N-1$ auxiliary points $j(2Kt)\bmod 1$ for $0\le j\le N-2$ have two consecutive points at circular distance at most $1/(N-1)$, counting coincident points as a zero gap. Their label difference in absolute value is between 1 and $N-2$, so the corresponding even runner bounds the clearance. Choosing $K$ divisible by every positive denominator through any prescribed bound makes an even runner meet the reference at every time on all those grids. The stated offset still identifies the winning cell.

## Missing residue classes on a short grid

Choose an integer $q$ with $N<q<2N$. Consider times $a/q$ with $\gcd(a,q)=1$. If $q$ divides any speed, that runner meets the reference at every such time. Otherwise a time on this grid clears $1/N$ precisely when no speed lands on residue $1$ or $-1$ modulo $q$. Every other possible nonzero residue has clearance at least $2/q>1/N$.

Provided no speed is divisible by $q$, the grid succeeds if and only if the speed residues omit some pair $\{m,-m\}$ with $\gcd(m,q)=1$. Choose $a\equiv m^{-1}\pmod q$. Conversely, a successful numerator $a$ identifies the missing pair $\{a^{-1},-a^{-1}\}$. For composite $q$, a nonunit speed residue can never be taken to $1$ or $-1$ by multiplying by a unit. In particular, fewer than $\varphi(q)/2$ speeds coprime to $q$ suffice if there is no multiple of $q$. The witness extends in both directions by at least $(2/q-1/N)/\max_i v_i$ while maintaining the closed target, since $F$ can change by at most $\max_i v_i$ times the elapsed time.

### A necessary arithmetic condition for tightness

For prime $p$ with $N<p<2N$, put $h=(p-1)/2$ and $e=N-1-h$. Work modulo $p$. Nonzero signed residue pairs correspond one-to-one with the $h$ nonzero squares. If no speed is divisible by $p$, the failure of this grid is equivalent to

$$
1-z^h\quad\text{dividing}\quad P(z)=\prod_{i=1}^{N-1}(1-v_i^2z)
\quad\text{in }\mathbb F_p[z].
$$

The nonzero squares form a subgroup $H$ of order $h$. Its elements are the distinct roots of $X^h-1$, so $\prod_{u\in H}(1-uz)=1-z^h$. Divisibility therefore says that every signed pair occurs among the speeds. If divisibility holds, the quotient has degree $e$. For each $e<d<h$, the coefficient of $z^d$ in $P$ vanishes. Writing $E_d$ for the elementary symmetric function of degree $d$, a tight lineup must satisfy the following divisibility condition at each eligible prime.

$$
p\ \bigm|\ \left(\prod_i v_i\right) E_d(v_1^2,\ldots,v_{N-1}^2).
$$

The factor $\prod_i v_i$ includes the possibility of a meeting on the entire grid. If the divisibility test fails, there is a missing signed pair and hence an explicit time of clearance **strictly greater** than $1/N$. When several primes satisfy $e<d<h$ for the same $d$, their product divides this same integer for a tight lineup. At $N=1000$, one such choice is $d=2$ and primes $1997,1999$, giving $e=1,0$ respectively.

In particular, when $p=2N-1$ is prime, $h=N-1$ and there are exactly as many speeds as signed pairs. With no multiple of $p$, any duplicate signed pair forces a missing pair. If the grid fails, $P(z)=1-z^h$, so $\sum_i v_i^2\equiv0\pmod p$. A nonzero sum alone certifies success. A zero sum can be inconclusive. For $N=6$, the speeds $1,2,9,10,12$ have sum of squares $330\equiv0\pmod{11}$ but omit the pair $\{3,-3\}$. At $t=4/11$ the folded residues are $4,3,3,4,4$, giving clearance $3/11>1/6$. The consecutive speeds $1,\ldots,5$ have the same zero sum modulo 11 and occupy every signed pair. They attain $1/6$ on the separate grid of denominator six.

When exactly one signed pair is duplicated and one is missing at $p=2N-1$ with $h>2$, two sums also recover the missing pair. Let $x$ and $y$ be the duplicated and missing squared residues. Set $S_1=\sum_i v_i^2$ and $S_2=\sum_i v_i^4$ modulo $p$. The sums of first and second powers over $H$ both vanish, since multiplying $H$ by a generator permutes it and the generator has order $h>2$. Thus $S_1=x-y\ne0$ and $S_2=x^2-y^2$. It follows that $y=(S_2/S_1-S_1)/2$ in the field. Either square root of $y$ gives a missing $m$, hence the successful numerator $m^{-1}$. For example, the speeds $1,2,3,4,10$ give $S_1=9$ and $S_2=3$ modulo 11, recovering $y=3$ and $m=\pm5$.

The polynomial test can identify a successful modulus from the speeds. Finding the missing pair then supplies the witness. Passing any collection of necessary divisibility conditions leaves open what happens at other times.
