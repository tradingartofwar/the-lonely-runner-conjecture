# The first safe window for two bands of speeds

The nine-runner input with relative speeds $2,8,9,17,18,19,20,21$ has its first safe time at $10/153$. The first safe window reaches a peak of $4/23$ at $2/23$. Both times follow from the speed list. The same calculation applies to an explicit family with arbitrarily many runners.

**Status.** AI-assisted proof candidate pending independent mathematical review. All $N$ runners start together on the unit circle. Fix one reference and use the $N-1$ positive magnitudes of the relative speeds. Reflecting a negative relative velocity preserves its distance from the reference. A time is safe when every such distance is at least $1/N$. “First” is measured forward from the common start.

## A cell selected from four speeds

Partition the ordered speeds into two nonempty groups. Write $a,b$ for the smallest and largest slow speeds and $c,d$ for the smallest and largest fast speeds, with $0<a\le b<c\le d$. One concrete selection rule puts every speed at most $d/2$ in the slow group and every larger speed in the fast group. The formulas below hold for any specified cut with $d<2c$.

After the last fast runner completes its first lap, consider the interval in which every slow runner is still on lap zero and every fast runner has completed exactly one lap. Under the stated inequalities this is the nonempty interval between consecutive meetings with the reference

$$
C=\left(\frac1c,\ \min\left\{\frac1b,\frac2d\right\}\right).
$$

For $t\in C$, the smallest clearance among all runners is

$$
F(t)=\min\{at,\ 1-bt,\ ct-1,\ 2-dt\}.
$$

Indeed the slow phases lie between $at$ and $bt$ and the fast phases between $ct-1$ and $dt-1$. The two ends of each range are attained. For a positive target $\delta$, the safe times in this cell therefore form the closed interval

$$
[L_\delta,U_\delta]=
\left[\max\left\{\frac{\delta}{a},\frac{1+\delta}{c}\right\},
\ \min\left\{\frac{1-\delta}{b},\frac{2-\delta}{d}\right\}\right]
$$

when $L_\delta\le U_\delta$. Equality gives one safe time. If $L_\delta>U_\delta$, the cell fails. Comparing both lower bounds to both upper bounds gives the exact local peak height

$$
\min\left\{\frac{a}{a+b},\frac{2a}{a+d},
\frac{c-b}{c+b},\frac{2c-d}{c+d}\right\}.
$$

Each term is positive because $b<c$ and $d<2c$. At this height one lower and one upper bound coincide, giving the unique peak time. A group can contain just one speed. If $d\ge2c$, the prescribed fast runners have no open interval in which they are all on lap one.

The clock $t_*=2/(a+d)$ is especially simple. If $2b\le d-a$ and $2c\ge d+3a$, the upper slow phase and the lower fast phase also clear $2a/(a+d)$. Speeds $a,d$ then bracket the reference at that distance. The inequalities allow equality and the formula gives the exact local peak.

## When this is the first safe window of the race

Take $\delta=1/N$. Suppose the selected cell passes, $d>(N-1)a$, and successive speeds $u<v$ in the fast group satisfy $(N-1)v<(N+1)u$. Then $L_{1/N}$ is the earliest safe time in the whole race.

To see this, speed $a$ rules out every time from zero up to $1/(Na)$, excluding that right endpoint. A fast speed $v$ rules out the open interval

$$
\left(\frac{N-1}{Nv},\frac{N+1}{Nv}\right)
$$

around its first meeting. The successive-speed inequalities make these intervals overlap throughout the fast group. Their union extends from $(N-1)/(Nd)$ to $(N+1)/(Nc)$, with open endpoints. Its start precedes $1/(Na)$ by the assumption on $d$. Together the two obstructions rule out every time before $L_{1/N}$. The cell calculation supplies the safe endpoint itself. If two forbidden intervals only touch, their common endpoint needs a separate check because equality counts.

## A family containing the nine-runner case

For each integer $N\ge9$, use exactly these $N-1$ positive relative speeds

$$
\{2\}\ \cup\ \{8,9,\ldots,N\}\ \cup\ \{2N-1,2N,2N+1,2N+2,2N+3\}.
$$

The cutoff $d/2=N+3/2$ gives $(a,b,c,d)=(2,N,2N-1,2N+3)$. The five fast speeds are consecutive and satisfy the strict overlap test since $N-1<2u$ for each one. The largest speed exceeds $2(N-1)$. The inequalities $2b\le d-a$ and $2c\ge d+3a$ give $t_*=2/(2N+5)$ with clearance $4/(2N+5)>1/N$. On substituting the four extrema into the safe-window formula, the slowest fast runner determines its start and the fastest determines its end.

The [primary blocking-runner rule](PROTOCOL.md) selects this same window in **one jump** for every $N\ge9$. At its initial time $g=1/(2N)$, exactly three speeds have clearance strictly below $1/N$. They are $2N-1,2N,2N+1$, with respective clearances $1/(2N),0,1/(2N)$. Speeds 2 and $2N+2$ are already exactly at the target. For each blocker the nearest integer to $vg$ is the same lap number $k=1$. Its forward exit time is $(1+1/N)/v$. The latest exit belongs to the smallest of these speeds, $c=2N-1$, so the selected meeting is $1/(2N-1)$ and the jump lands at $(N+1)/[N(2N-1)]$. There, speed $c$ has phase $1/N$ and the safe-window formula certifies every other runner, giving clearance exactly $1/N$.

| Total runners | First safe window in the race | Peak time in that window | Peak clearance |
|---:|---|---:|---:|
| $N\ge9$ | $[(N+1)/(N(2N-1)),\ (2N-1)/(N(2N+3))]$ | $2/(2N+5)$ | $4/(2N+5)$ |
| 9 | $[10/153,\ 17/189]$ | $2/23$ | $4/23$ |
| 1,000 | $[1001/1999000,\ 1999/2003000]$ | $2/2005$ | $4/2005$ |

For nine runners the selected meeting interval is $(1/17,2/21)$. At the peak, the slow phases have numerators $4,16,18$ modulo 23 and the fast phases have numerators $11,13,15,17,19$. Speeds 2 and 21 sit on opposite sides of the reference at distance $4/23$.

At 1,000 runners the jump selects the meeting $1/1999$ and the first safe time $1001/1999000$. Speed 1999 has traveled $1001/1000$ laps there, giving clearance exactly $1/1000$. The larger value $4/2005$ occurs later within this window. The argument identifies the globally first safe time and the peak of its cell. A later cell could have a larger peak.
