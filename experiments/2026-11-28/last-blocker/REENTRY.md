# Which lap does each group occupy when safety returns?

Fix the stationary reference, 15 distinct positive moving speeds, and $d=1/16$. In the four-weight examples those 15 speeds are the nonempty subset sums. At anchor $a=1/3$, all speeds $v$ in the same class $r=v\bmod 3$ start at the same phase $r/3$. At time $a+h$ the lifted phase, measured from that anchor phase, is $r/3+vh$. We retain completed turns for this calculation. Subtracting its integer part translates it back to the original circle.

## An exact interval from a specified lap assignment

Suppose a residue group is required to occupy local lap $j$ on its next safe interval. Every member must satisfy

$$j+d\ \le\ r/3+vh\ \le\ j+1-d.$$

In the assignment tested, $j=0$ for class zero and $j=1$ for each other class. For $h\ge0$ the slowest member has the smallest lifted phase and the fastest has the largest. The entire group qualifies on that lap precisely on

$$\left[\frac{j+d-r/3}{v_{\min}},\ \frac{j+1-d-r/3}{v_{\max}}\right].$$

All numerators are positive for these particular assignments. Take the maximum of the left edges and the minimum of the right edges across the occupied classes, and keep equality. A nonempty interval certifies real physical times. An empty intersection rules out precisely the specified common laps. Retaining every member's actual lap, and allowing different assignments, recovers the original per-observer condition.

For the known weights the individual bounds on the offset are

| Initial phase | Speeds, slowest to fastest | Common allowable $h$ for the specified return |
|---|---|---|
| 0 | 60 to 123 | $[1/960,5/656]$ |
| $1/3$ | 1093 to 1216 | $[35/52464,77/58368]$ |
| $2/3$ | 449 to 767 | $[19/21552,61/36816]$ |

All twelve initially clear runners cross the neighborhood of zero once before the last of them returns. Their first blocked offsets are $(29/(48v),35/(48v))$ for starting phase $1/3$ and $(13/(48v),19/(48v))$ for starting phase $2/3$. Thus $19/21552 < 1/960 < 77/58368$. These three numbers are the last return of the twelve, the slowest collider's exit, and the first subsequent loss by any of the twelve. Adding the anchor gives the physical times in the report. At $107/320$, the distance numerators over 320, in ascending speed order, are $20,21,41,43,63,64,84,108,128,129,149,151,149,148,128$. Speed 60 is exactly at equality on absolute lap 20. Since 60 was blocked for every earlier $h$ from this anchor, the left endpoint is first locally.

## A primitive infinite family with explicit opening and closing runners

**Status.** AI-assisted proof candidate. For any multiple of three $m\ge6$, take weights $(m,m+3,7m+2,10m+2)$. With the common start, stationary reference and 15 positive subset speeds, the first window after $1/3$ is

$$\left[\frac13+\frac1{16m},\ \frac13+\frac{77}{48(19m+7)}\right].$$

Speed $m$ opens on absolute lap $m/3$. Speed $19m+7$, the sum of all four weights, closes. Both boundaries count. This gives a last blocker and its lap directly from the input for a specified anchor on an unbounded set of lineups.

**Argument.** Each weight exceeds the sum of its predecessors, so all subset sums are distinct. The gcd of the first pair is 3 and $7m+2$ is coprime to 3, so the family is primitive. The three nonempty residue classes have the following extrema. Adding either or both of the small weights leaves the residue unchanged.

| $r$ | Minimum speed | Maximum speed | Necessary and sufficient $v/m$ range on its assigned lap at $h=1/(16m)$ |
|---:|---:|---:|---|
| 0 | $m$ | $2m+3$ | $[1,15]$ |
| 1 | $17m+4$ | $19m+7$ | $[35/3,77/3]$ |
| 2 | $7m+2$ | $12m+5$ | $[19/3,61/3]$ |

All three groups meet these inequalities for $m\ge6$. Only $v=m$ is at its lower threshold. That speed blocks every $0\le h<1/(16m)$. For classes 0, 2 and 1 the right bounds are $45/[48(2m+3)]$, $61/[48(12m+5)]$ and $77/[48(19m+7)]$, respectively. The last is strictly smallest, since the cross-product differences are $701m+84$ and $235m+42$. It lies strictly after the opening since $20m>21$. Its unique limiting speed is the full sum. Immediately afterward that runner enters the open forbidden arc, establishing the right edge of the physical component. The result concerns first passage after the specified anchor. There may be witnesses earlier in the race.

## What the extrema forget

The challenger constructed two ordinary 16-runner integer lineups. Each includes speed zero and the 15 positive speeds below. The only change is $11\to14$.

| Residue | A | B |
|---:|---|---|
| 0 | 3, 6, 9, 12, 15 | same |
| 1 | 1, 4, 7, 10, 13 | same |
| 2 | 2, 5, 8, 11, 20 | 2, 5, 8, 14, 20 |

All three counts, minima and maxima agree. At $t=1/3+1/48=17/48$ speed 3 has clearance $3/48=1/16$. In the changed class, speed 11 has clearance $5/48$ whereas speed 14 has $2/48$. The shared speed 20 has clearance $4/48$. The two lineups' minimum distances are $1/16$ and $1/24$. At this time the slowest and fastest residue-2 speeds occupy different laps. The shared extrema settle the assigned-lap question exactly, but they cannot tell whether an interior member landed in the forbidden gap between two safe laps. These two ordinary inputs challenge general use of the summary. The four-weight control provides a separate physical abstention *within* the subset-sum family.

In the control $(39,97,225,460)$ the largest lower bound is $35/4656$ from speed 97 and the smallest upper is $61/39408$ from speed 821. The assignment is therefore empty. The full calculation finds a witness at $3681/10960$, on which the group that started at $1/3$ is spread over local laps 0, 1 and 2. Both the class labels and the speed ranges matter when deciding how much information to discard.

[Research summary and same-lineup comparison](README.md) · [Replay the class calculation](reentry.py) · [Independent physical check](independent.py)
