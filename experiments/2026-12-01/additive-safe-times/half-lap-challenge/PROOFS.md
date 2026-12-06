# Restrictions on a five-runner two-sum counterexample

Let $a<b<c$ be distinct positive integers, $w>0$ another distinct integer, and the observer be stationary. All phases and all times are taken modulo one. Write $A$ for the closed times with $\|at\|,\|bt\|,\|ct\|\ge1/5$ and $B=wA=\{wt:t\in A\}$. The distance $\|x\|$ is the shorter distance to zero. Since $A=-A$, we have $B=-B$. The largest $\|w(s+t)\|$ for $s,t\in A$ is exactly the circular diameter of $B$. Any diameter at least $2/5$ certifies at least one ordinary five-runner witness by the triangle inequality. Here “failure” means diameter **strictly below** $2/5$. All maxima are attained by compactness.

## The proposed half-lap trap and the remaining three clusters

By Corollary 1.4 of Alcántara, Criado and Santos, the shifted Lonely Runner Conjecture holds for five runners with distinct velocities. Apply it twice, first with ordinary starts, then with only $w$ initially half a lap ahead. This provides old-safe times (possibly different) with $\|wt\|\ge1/5$ and $\|wt\|\le 1/2-1/5=3/10$. The latter time rules out a picture where the added opponent is always strictly more than $3/10$ away at the old-safe times. More generally the same argument permits any starting offset for $w$. [Primary result](https://arxiv.org/abs/2506.13379)

In a failure no $y\in B$ can have $1/5\le\|y\|\le3/10$, because $\|2y\|\ge2/5$ there. There must therefore be both a low radius $l<1/5$ and a high radius $h>3/10$. By symmetry, $\|l+h\|<2/5$ for **every** low and high pair. Hence $l+h<2/5$ or $l+h>3/5$. Two possibilities remain.

* If some $l<1/10$, every high radius is $<2/5$, since $l+h<3/5$. With any of these high values, every low radius must then be $<1/10$. All the sums are $<2/5$.
* If there is no such low radius, no low radius can equal $1/10$: adding any high radius would give a sum in $[2/5,3/5]$. All low radii are $>1/10$ and every high radius must be $>2/5$. Translating $B$ by a half lap preserves diameter and symmetry and changes the radii from $r$ to $1/2-r$. This gives the first configuration.

Thus, after a possible half-turn, the entire phase set fits into **three arcs**. Let $L$ be its largest low radius and $H$ its largest high radius in that orientation. Its central part lies in $[-L,L]$, and the two outer parts have radii strictly between $3/10$ and $H$ inclusive at the upper end. Compactness gives $L+H<2/5$. Consequently
$$
\mu(B)\le2L+2(H-3/10)<1/5.
$$
This argument measures arc length on the phase circle. It gives a sufficient all-additions test: if $\mu(A)\ge1/5$, the two-sum method works for every $w$, because $A$ is contained in the preimage of $B$ under the measure-preserving map $x\mapsto wx$ and hence $\mu(B)\ge\mu(A)$. If $\mu(A)<1/5$, the same test still applies to each individual $\mu(wA)$.

A synthetic symmetric phase set illustrates the remaining logical gap. Take $[-.08,.08]$ and $\pm[.305,.31]$. Its total length is $.17$ and its diameter is $.39$, attained both from $-.08$ to $.31$ and across the circle from $-.305$ to $.305$. This is a set of positions, with no claim that three old runners generate it.

## When two different times do a job that repeating one can never do

Take odd $a\ge5$, $b=a+2$, $c=a+b$ and $w=1$. At an old-safe time, $x=\{at\}$ and $y=\{bt\}$ lie in $[1/5,4/5]$. Since the $c$ runner is safe, $x+y\le4/5$ or $x+y\ge6/5$. These cut out two reflected triangles. In either triangle $|y-x|\le2/5$, so
$$
\|2t\|=\|(b-a)t\|=|y-x|\le2/5.
$$
Equality forces $(x,y)$ to be one of $(1,3),(3,1),(2,4),(4,2)$ divided by five. Because $\gcd(a,b)=1$, both phases on the fifth grid imply $5t$ is an integer. The four possibilities occur exactly when $b\equiv 3a$ or $a\equiv3b\pmod5$ with both nonzero. For $b=a+2$, these are precisely $a\equiv1,2\pmod5$. In all three other residue classes, compactness makes the best repeated-time score strictly below $2/5$.

For every member of the family, take
$$
s=\frac{1}{2(a+b)},\qquad t=\frac12-s .
$$
The $a,b$ phases at $s$ are $as,bs$. At $t$ they trade places because $a,b$ are odd and $(a+b)s=1/2$. Both values lie in $[1/5,3/10]$ because $b\le3a/2$. The $c$ phase is $1/2$ on both occasions. The two old-safe times sum to $1/2$, the best possible pair score for $w=1$, and indeed for **any odd added speed** distinct from the core. The repeated-time obstruction just proved is for $w=1$.

For $(a,b,c)=(5,7,12)$ the old-safe intervals in $[0,1/2]$ are $[1/25,1/15]$, $[1/10,4/35]$, $[11/35,19/60]$, $[7/20,9/25]$ and $[16/35,29/60]$. Reflect these for the second half-period. Checking the endpoints of the doubled intervals gives the exact repeated-time maximum $13/35$, attained for instance at $11/35$. The distinct times are $1/24$ and $11/24$. The original race's exact best clearance is $6/19$ at $9/19$ or $10/19$, independently checked by the project's piecewise-linear maximum solver.

## Two further restrictions on the unbounded search

**A fast third retained speed.** Suppose $c\ge8b$. Let $s,t$ be any two times when the $a,b$ opponents clear $1/4$. Move the times to $s+u,t-u$, preserving their sum. In one period of $u$ of length $1/c$, the two requirements on speed $c$ each exclude an open arc of length $2/(5c)$. Their union has length at most $4/(5c)$. The nearest permitted $u$ to zero has magnitude at most $2/(5c)$, half the length of a possible connected forbidden gap. The old $a,b$ distances change by at most $2b/(5c)\le1/20$. Thus **every sum of two quarter-safe times for the pair is also a sum of two fifth-safe times for the triple**.

The [previous two-speed classification](../SCALE.md) shows those pair sums hit the added runner's half lap unless $b=qa$ with $4\mid q$, and $w\mid a$ with $j=a/w$ odd. Here $w$ is distinct from $a$, so $j\ge3$. In that case the quarter-safe pair-sum set for $(1,q)$ misses just the open arc of radius $1/(2q)$ about $1/2$. For $(a,qa)$ the original sumset is its multiplication-by-$a$ preimage. The added runner's phase image is thus the multiplication-by-$j$ preimage of that same set. Its largest distance to zero is $1/2-1/(2qj)\ge11/24$. Consequently **$c\ge8b$ guarantees a pair score at least $11/24$ for every distinct addition**, with no speed bound. The interval inclusion was also checked on 18 examples. Separately, if none of the four speeds is divisible by five, the fifth-grid times $i/5$ yield the required score directly.

**A short arithmetic relation is necessary.** Any hypothetical failure must satisfy $h_1a+h_2b+h_3c=0$ for some nonzero integer vector with $|h_i|\le72$. To see this, let $I=[1/5,4/5]$ and let $P^+,P^-$ be the standard degree-72 periodic Selberg majorant and minorant of its indicator, with respective integrals $3/5\pm e$, $e=1/73$. Write $P_i^\pm=P^\pm(v_it)$ for the three retained speeds. Telescoping the nonnegative product of upper bounds against the product of indicators gives the lower bound
$$
\mathbf1_A(t)\ge\prod_i P_i^+ -\sum_i(P_i^+-P_i^-)\prod_{j\ne i}P_j^+ .
$$
If there is no stated relation, the constant Fourier coefficient in each three-factor product can come only from choosing three zero frequencies. All product integrals factor. Consequently $\mu(A)\ge(3/5+e)^2(3/5-5e)=9734144/48627125>1/5$. This certifies every added speed by the phase-measure bound above. The relation criterion does not assert that every core with such a relation is difficult. [One-sided polynomials and their exact integrals, Murty and Prabhu, §2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/03E27C13381CFAF3DF87B2A69A84B07D/S0004972718001648a.pdf/the-error-term-in-the-sato-tate-theorem-of-birch.pdf)
