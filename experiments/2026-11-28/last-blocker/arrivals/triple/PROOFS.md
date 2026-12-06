# How long can three runners keep passing the blockage?

**Status.** AI-assisted proof candidates for a particular exact search procedure. The bounds apply to the three runners tested inside a supplied interval. A whole race also needs a reason why its other runners are clear there. The constructions below supply that reason. All original runners start together, the observer has speed zero, and equality counts.

## Seven jumps suffice at clearance $d\le 1/6$

For positive speed $v$, meeting $k$ blocks the open time interval $((k-d)/v,(k+d)/v)$. Its length is $2d/v$. The closed safe interval between successive blockages of that runner has length $(1-2d)/v$. From a supplied time $A$, inspect the intervals strictly containing the current time. Jump to the latest of their right endpoints. If none contains it, the time qualifies. If this exit passes the supplied limit $B$, the rest of $[A,B]$ is blocked. Every completed jump certifies its entire half-open stretch of time. Two intervals that only touch leave their shared endpoint available.

**Two-runner width.** For $b<c$ and $0<d\le 1/6$, every connected interval blocked continuously by the pair has length at most $4d/b$. One $c$-block is shorter than a whole $b$-safe interval. A component can thus contain at most one $b$-block. If $c\le 2b$, then $2d/b\le(1-2d)/c$, so the reverse obstruction holds as well. The length is at most $2d/b+2d/c\le 4d/b$. If $c>2b$, at most one $c$-block extends each end of the unique $b$-block. The total is at most $2d/b+4d/c<4d/b$. A component with no $b$-block is a single $c$-block and satisfies the same bound.

At $d=1/6$, Bohman, Holzman and Kleitman give the stricter width $<2/(3b)$ as Lemma 4 in §2 of *Six Lonely Runners* (2001). Their open-block argument also establishes the obstruction to bridging a slower runner's safe interval. The prior [two-runner search](../pair/README.md) turned this obstruction into a three-exit bound for a pair. This note applies that work to the number of exits for three runners. [Published paper](https://doi.org/10.37236/1602)

**Three-runner count.** Write $a<b<c$. Between successive $a$-blocks lies a closed gap of length $(1-2d)/a$. This exceeds $4d/b$ because $6d\le1$ and $a<b$. The pair $b,c$ cannot cover the whole gap. A connected component blocked by the three contains at most one $a$-block.

The procedure stays inside the component containing $A$ until it reaches a safe endpoint or the supplied interval ends. It can select $a$ at most once, as time advances through the end of the selected block. Before that step, the selected exits form an initial segment of the two-runner procedure for $b,c$. After that step, all remaining exits form another such segment starting at the exit of $a$. If $a$ is never selected there is just one segment. For the pair, at most one $b$-block occurs in a component and the only possible three-step order is $c,b,c$. Equal latest exits give the same next time under either choice of label. The triple therefore requires at most $3+1+3=7$ jumps. This reasoning applies to any supplied starting time, with positive real speeds and common start, and to every smaller positive cutoff.

For $d=1/n$, the following convenient sufficient conditions tighten the budget.

| Condition, $n\ge6$ | Allowance | Reason |
|---|---:|---|
| $4c\le(n-2)a$ | 3 | Even the shortest single-runner safe gap is at least the width bound for either of the remaining two. No runner can occur twice in a component. |
| $4b\le(n-2)a$ | 5 | Both $a$ and $b$ occur at most once. Successive jumps cannot select the same runner, leaving at most three selections of $c$. |
| $2c\le(n-2)b$ | 5 | The component of the pair $b,c$ has at most one blockage of either speed. Each of the two pair segments takes at most two steps. |
| Otherwise | 7 | One $a$-exit between two segments of at most three exits each. |

Equality in a width test is sufficient. An open interval of a given length cannot contain a closed interval of the same length.

## Seven are necessary in an actual race for every integer $n\ge6$

Take stationary zero, the consecutive slow speeds from $m=n-1$ through $2n-6$ inclusive, and three faster speeds $u=m^2-2,\ v=mu,\ w=nv$. There are $n$ runners in all. Speed $m$ keeps zero blocked until $A=1/(nm)$.

Write $C=1/u$, $h=d/u$, $j=d/v$ and $e=d/w$ with $d=1/n$. Direct substitution gives $A=C-h-2j$. The slowest of the three fast runners, $u$, blocks $(C-h,C+h)$. The neighboring $v$-blocks are $(A,C-h)$ and $(C+h,C+h+2j)$. They are centered on laps $n-2$ and $n$. There is also a $v$-block about $C$, wholly inside the larger $u$-block. Speed $w$ meets zero at each of $A,C-h,C+h,C+h+2j$. Its open blocks straddle those instants. Thus the fact that the $u$ and $v$ bands only touch fails to produce an opening there.

| Jump | Speed | Meeting index | Exit time |
|---:|---:|---:|---|
| 1 | $w$ | $u$ | $A+e$ |
| 2 | $v$ | $n-2$ | $C-h$ |
| 3 | $w$ | $u+2$ | $C-h+e$ |
| 4 | $u$ | $1$ | $C+h$ |
| 5 | $w$ | $n^2-1$ | $C+h+e$ |
| 6 | $v$ | $n$ | $C+h+2j$ |
| 7 | $w$ | $n^2+1$ | $T=C+h+2j+e$ |

To see that these are the selected exits, at each of the four listed meetings of $w$ the touching larger bands stand at equality or lie outside. At each of the next times one $w$-radius later, $w$ also stands at equality. The next larger band in the table is then strictly active, and the other larger speed is clear. At $T$ the $v$-block has ended and the next $v$-entry is still ahead. The $u$-block has ended and $T<(2-d)/u$, so $u$ has not entered its next block. These inequalities follow from $j=h/m$, $e=j/n$, and $m\ge5$.

Throughout $[A,T]$ each slow speed $s$ has $st\ge mA=d$ and $st<(2n-6)2/u\le2/3<1-d$. So the table certifies the *global first* for zero. The full-interval and merged-block checkers both reproduce the first windows for $6\le n\le12$, including the first case at the boundary $d=1/6$. For $n=7$ the speeds are $(0,6,7,8,34,204,1428)$, the first component is $[117/3332,89/2499]$, and speed 1428 opens it on lap 50. [Family checks](families.py)

## Why a uniform limit breaks above $1/6$

Fix $1/6<d\le1/2$. Give three runners speeds $M,M+1,M+2$. Near $t=1/3$, subtracting the rotation $Mt$ leaves points $0,t,2t$ with circular gaps $t,t,1-2t$. All three gaps equal $1/3$ at $t=1/3$. They stay strictly smaller than $2d$ on a fixed interval of positive length independent of $M$. Throughout that interval every point of the track is strictly closer than $d$ to a runner. The procedure takes steps of length at most $2d/M$. It cannot traverse that entire blocked interval with a speed-independent number of jumps. This is an arbitrary-anchor statement. The following five-runner family places the anchor at the actual first opening of the slower runner and supplies a later witness.

## A five-runner first time directly from the gaps

Use speeds $(0,3,M,M+10,M+20)$, odd $M\ge181$, and cutoff $d=1/5$. Speed 3 rules out all times before $A=1/15$ and is clear on $[A,3/40]$. Set $x=10t$. Subtracting $Mt$ from the three fast positions leaves the ordered points $0,2x-1,x$ throughout this interval. Their gaps are $2x-1,1-x,1-x$. The latter two are always at most $1/3$. Until $t=7/100$, the first is also strictly smaller than $2/5$. A point needing $1/5$ on each side cannot fit in any gap. This argument rules out an interval of length $7/100-1/15=1/300$ for *every* $M$ in the family.

A single latest-exit jump can advance at most $2/(5M)$. Hence reaching the first full opening from $A$ requires at least $\lceil M/120\rceil$ jumps. All four moving speeds are odd. At $t=1/2$ they all lie opposite the observer, giving the largest physically possible clearance $1/2$.

Now restore the absolute phase. In the unwrapped copy of the only potentially adequate gap, the bordering positions are $Mt$ and $(M+20)t-1$. The observer is an integer $k$. It fits exactly when

$$Mt+1/5\le k\le(M+20)t-1-1/5.$$

Equivalently, $t$ must belong to $[(k+6/5)/(M+20),(k-1/5)/M]$. This interval is nonempty precisely when $k\ge(7M+20)/100$. Thus put

$$k_0=\left\lceil\frac{7M+20}{100}\right\rceil,\qquad T=\frac{k_0+6/5}{M+20}.$$

We have $7/100\le T<7/100+1/(M+20)<3/40$. The lower endpoints increase with $k$. Smaller integers give empty intervals and larger integers first work later. So $T$ is the global first time, predicted from the speeds alone. Speed $M+20$ releases the observer at distance exactly $1/5$ on lap $k_0+1$. The integer test is essential. A gap of width $2/5$ establishes that *some* observer position could fit. Its location decides whether speed zero fits.

The full safe-interval intersection and independently merged open blocks agree with the formula for every odd $M$ from 181 to 501, plus 601, 603, 1201, 3001 and 6001. The direct physical checks and latest-exit trace also agree at 100001 and 1000001. The two full-period checkers were used only where the documented interval budget permitted. [Reproduction](families.py)
