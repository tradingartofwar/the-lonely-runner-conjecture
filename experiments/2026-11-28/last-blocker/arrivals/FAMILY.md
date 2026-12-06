# The first lonely instant for every added speed in one seven-runner family

**AI-assisted proof candidate.** Place a stationary observer and six movers on a unit track. Five moving speeds are fixed at $2,5,8,14,15$. Let the sixth be any positive integer $v$ distinct from those five. All start together. The inclusive cutoff is $1/7$. This calculation identifies an opening runner and its absolute meeting index at the **first** qualifying instant after the common start.

Put $A=4/49$ and $r=(4v)\bmod49$, using the remainder from 0 through 48.

| Input | First instant | Opening speed and meeting index |
|---|---|---|
| $v=1$ | $15/98$ | $(14,2)$ |
| $v>1$, $7\le r\le42$ | $4/49$ | $(14,1)$ is an opening pair |
| $v>1$, $r<7$ or $r>42$ | $(k+1/7)/v$, with $k$ the nearest integer to $4v/49$ | $(v,k)$ |

If $v\equiv14\pmod{49}$ is admissible, the added speed and speed 14 both open at $A$. If $v\equiv35\pmod{49}$, $A$ is an **isolated first witness**: speed 14 leaves precisely as $v$ enters. Equality decides both cases. There are 36 remainder classes in the middle row and 13 in the bottom row, apart from the explicit small exception and excluded duplicate speeds.

## Why the rule covers unbounded speeds

1. Keep the cutoff $1/7$ while temporarily omitting $v$. The first safe component of the five constraints is $[A,B]=[4/49,3/28]$. Speed 2 blocks from the start to $1/14$, and speed 14 is still blocked at $1/14$ through its exit at $A$. Across $[A,B]$ speeds 2, 5 and 8 stay on their lap-zero safe arcs, while speeds 14 and 15 stay on their lap-one safe arcs. Their phases at $A$ are $(8,20,32,7,11)/49$. At $B$ they are $(6,15,24,14,17)/28$. Each lifted phase moves monotonically on its stated lap. Speed 8 then enters its open blocked interval immediately after $B$.
2. At $A$ the added speed has phase $r/49$. If this lies between $1/7$ and $6/7$ inclusive, $A$ works. Otherwise $A$ lies strictly inside the blocked interval about the nearest meeting $k/v$. Its right edge is the first possible release, $(k+1/7)/v$. It suffices to show that this edge fits in $[A,B]$.
3. Each open blocked interval has length $2/(7v)$. Here $B-A=5/196$, so $2/(7v)\le B-A$ for $v\ge 12$. When $A$ is inside a blocked interval the remaining wait is strictly shorter than that interval, proving the release is in the core window for every such $v$. Among the admissible smaller speeds $3,4,6,7,9,10$ are clear at $A$, and speed 11 clears at $8/77$ within the window. Speed 1 blocks the entire window. In its case speed 1 blocks before $1/7$, then speed 14 blocks until $15/98$. The distances there for speeds $(1,2,5,8,14,15)$ have numerators $(15,30,23,22,14,29)$ over 98.
4. At $A$ speed 14 is the only fixed runner at equality. If $r=7$, $v$ exits at the same instant. If $r=42$, $v$ starts blocking immediately afterward. Multiplication by 4 is invertible modulo 49, yielding the two boundary classes above. Every other first witness has a positive safe interval to its right. In the exceptional small case $v=1$ the next boundary is $6/35$.

The first two paired inputs that suggested this calculation differed only by $89\to369$ (panel pair 7-03). The classification was derived **after** opening the prospective answers. The physical checker confirmed the first instant and the singleton and tied-exit distinctions for all 995 admissible added speeds from 1 through 1,000. The unbounded claim rests on the argument, with independent mathematical review still outstanding. [Reproduce the finite checks](family.py)

The project's October placement study already proved the relevant contact criterion at the level of an AI-assisted proof candidate. For a closed interval with midpoint $c$ and half-width $h$, a speed $v$ leaves a qualifying point exactly when $\|vc\|+vh\ge d$. Our width argument is its easy sufficient case. This calculation uses a **first** fixed-speed interval, then determines the outgoing runner, its lap, and the exceptional first witness for this family. [October placement results at a pinned revision](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/35e426bb200f49fa742165b9e279b13d7524e0b6/experiments/runner-addition/placement/RESULTS.md)
