# Selecting a successful meeting interval

Fix one reference runner among $N\ge3$ runners starting together on a unit circle. Let $V$ be the $N-1$ positive absolute relative speeds, all integers. A time $t$ passes if $\|vt\|\ge1/N$ for every $v\in V$, where $\|x\|$ is the distance to the nearest integer. A meeting interval is an open interval between successive times at which some opponent meets the reference runner. The selectors below follow [the frozen protocol](PROTOCOL.md).

## A missing residue selects a prime-grid time

Let $p$ be the least prime greater than $N$. Bertrand’s postulate gives $N<p<2N$. At $a/p$ with $1\le a<p$, the folded phase in grid ticks is $\min(av\bmod p,(-av)\bmod p)$. A runner passes exactly when it is at least two ticks away, since $1/p<1/N<2/p$.

If $p\mid v$ for any speed, every such time is a collision. Otherwise mark each folded speed residue $\min(v\bmod p,(-v)\bmod p)$. For an unmarked $b\in\{1,\ldots,(p-1)/2\}$, take $a=b^{-1}\bmod p$. A runner one tick away would have $av\equiv\pm1\pmod p$, hence $v\equiv\pm b\pmod p$, contrary to the choice of $b$. Conversely, each passing numerator has an unmarked folded inverse. The selector uses the least unmarked $b$ and the least positive $a$.

## Escaping a collision at a primitive seed

Use $q=N$ or $q=N-1$. For $1\le a<q$ coprime to $q$, set $t_0=a/q$ and $r_v=av\bmod q$ in $\{0,\ldots,q-1\}$. If every $r_v$ is nonzero, the seed already passes since $1/q\ge1/N$. The benchmark requires a colliding speed at both moduli.

Otherwise let $b=\min\{v:q\mid v\}$. The gap immediately right of $t_0$ contains a passing time **if and only if**

$$
qv\ \le\ b\big[q(N-1)-N r_v\big]\qquad\text{for every }v\in V.
$$

To see this, move a time $x$ to the right. Until the next meeting, runner $v$ has phase $r_v/q+vx$. All noncolliding runners start at or above $1/N$. Among the colliding runners, the slowest reaches the lower threshold last, at $x_*=1/(Nb)$. For that time to work, every phase must also be at most $1-1/N$. Substitution gives the displayed inequalities. When they hold, no runner has yet reached phase one. If an upper bound has already been exceeded at $x_*$, no earlier time can clear speed $b$ and no later time in this gap can restore that upper bound.

Thus $t_0+1/(Nb)$ is the first witness in this gap. Equality in an upper bound is valid and can give a singleton window. Testing all primitive numerators to the right includes the reflections of the left gaps by $t\mapsto1-t$.

For prime $N$, suppose a single speed $b$ is divisible by $N$ and it is the fastest. The other $N-2$ speeds leave some nonzero residue $d$ unoccupied. Choose $a\equiv-d^{-1}\pmod N$. Then none of their $r_v$ equals $N-1$. Each satisfies $v\le b\le b(N-1-r_v)$, and $b$ itself satisfies the condition with $r_b=0$. This supplies an explicit witness for every lineup in this family.

## Reading the interval from the witness

For any passing time $t$, put $k_v=\lfloor vt\rfloor$. The containing meeting interval and its complete closed passing window are respectively

$$
\left(\max_v\frac{k_v}{v},\ \min_v\frac{k_v+1}{v}\right),
\qquad
\left[\max_v\frac{k_v+1/N}{v},\ \min_v\frac{k_v+1-1/N}{v}\right].
$$

Each runner stays in lap $k_v$ throughout the open interval. Intersecting its two inclusive phase bounds gives the closed window.

## Why direct seeds of bounded denominator can all fail

Fix any denominator cap $B$. Take $V=\{1,\ldots,N-2,W\}$ with $W>N-2$ a multiple of $N-1$ and every integer up to $B$. At every reduced $a/q$ with $q\le B$, speed $W$ meets the reference. Nevertheless, writing $s=W/(N-1)$, the time $s/(W+1)$ gives clearance $s/(W+1)\ge1/N$. Indeed the unchanged speeds have residues $s,2s,\ldots,(N-2)s$ modulo $W+1$, and $W$ has phase numerator $-s$ modulo $W+1$.

For $N=5$ and $V=\{1,2,3,420\}$, every denominator through 7 divides 420, including the selected prime 7. At $a/q=1/5$, the shifted selector returns $421/2100$. Its meeting interval is $(84/420,85/420)$ and its closed passing window is $[421/2100,424/2100]$. The endpoints both attain exactly $1/5$.

**Claim status.** These AI-assisted derivations are restricted proof candidates for the stated selectors. The benchmark measures how often they find a witness. The conjectured lower bound for arbitrary runner counts and lineups remains open.
