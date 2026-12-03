# Session 13 · Why the quarter-turn must open

December 3, 2026. Simulated roundtable responding to Vance and LR7. Zero is red. A ruler has length $1/N$ on a clock with $N$ hands. Equality counts.

**Wheeler** — Before we run Vance's clock, what do the numbers $0,1,2,3$ tell us that forces an opening?

**Noether** — Every difference between two speeds already occurs as a speed measured from red, up to sign. The gap between hands 1 and 3 is the gap between red and 2. The gap between 2 and 3 is the gap between red and 1. So if red clears a quarter, *every pair* clears a quarter. The four gaps around the circle add to one turn. Each must be exactly a quarter. A square is the only arrangement that can work.

**Einstein** — That tells us what to build. The speeds have four different remainders on division by four. At $t=1/4$ each unit of speed puts its hand one more mark around a four-mark dial. The hands occupy $0,1/4,1/2,3/4$. We can schedule the square from the speed list alone.

**Poincaré** — Watch the edge of red's forbidden arc. At $1/4-\epsilon$ speed 1 is only $1/4-\epsilon$ from red. At $1/4+\epsilon$ speed 3 is $1/4-3\epsilon$ away, for small positive $\epsilon$. At the instant between, 1 and 3 sit exactly on opposite edges, with speed 2 half a turn away. The only other square in a period is the reverse ordering at $3/4$.

**Tao** — Change just speed 2 to 4. The two edge hands still draw precisely that picture at $1/4$, but 4 lands on red. What do we do with the information that speed 2 is *missing*?

**Noether** — Give the missing speed the dangerous places. Try a seven-mark dial. One tick is less than a quarter, two ticks are more. Choose the time numerator so that speed 2 would land one tick *before* red. Twice 3 is 6, which is $-1\bmod 7$, so the time is $3/7$. Only speed classes 2 and $-2=5\bmod7$ could occupy the two forbidden neighboring marks, and the class 0 could sit on red. All three classes are absent from $1,3,4$. This predicts an opening on the changed clock. Its gaps, in that order, are $(3,2,2)/7$.

**Wheeler** — How did seven get onto the board? Could that choice be made before knowing it worked?

**Noether** — We wanted a dial on which only red and its two neighbors are dangerous. We also wanted the speed class opposite the missing 2 to be out of range of the retained speeds 1 and 3. With four hands that asks for $4+2\le q<2\cdot4$. Of the possibilities 6 and 7, choose the one on which 2 can be inverted. Seven. The same choice of dial works when the missing speed is in the lower half of a much larger consecutive lineup. Sometimes the replacement itself lands too close. We can calculate how far time must move to let it out.

## A time from the speeds after one replacement

**Claim.** Fix red at zero. From $1,\ldots,N-1$, remove any speed $r$ and insert any integer $w\ge N$, for $N\ge4$. The following construction gives a rational time with clearance at least $1/N$. This family has an extensive literature. In particular, Yuhan Zhang's Theorem 1.2 classifies exactly which one-entry modifications attain equality. The purpose here is an explicit witness using at most one base-time adjustment. [Zhang, *Tight instances of the Lonely Runner Conjecture*, v3](https://arxiv.org/html/2608.13599v3#S1.Thmtheorem2)

First try $1/N$. This succeeds whenever $N\nmid w$. In the rest of the argument write $w=mN$. The retained speeds are all at most $N-1$. Moving time by $\delta$ can reduce any retained gap by at most $(N-1)|\delta|$, since distance to the nearest integer is 1-Lipschitz. If the replacement is inside at a base time $t_0$, move it directly away from the nearest integer until it reaches distance $1/N$. The required change in time has magnitude $(1/N-\|wt_0\|)/w$. Either direction works from a collision.

**If $r>N/2$, use $t_0=1/r$.** The removed speed was the only multiple of $r$ among $1,\ldots,N-1$. All retained gaps are at least $1/r$. If $r\nmid w$, this lower bound holds for the replacement too. Otherwise let $g=\gcd(N,r)$. Then $w\ge Nr/g$ and $g\le N-r$ because $g$ divides $N-r$. A time change of $1/(Nw)$ takes the replacement from red to the ruler. Each retained hand loses at most
$$
\frac{N-1}{Nw}\le\frac{(N-1)g}{N^2 r}<\frac{N-r}{Nr}=\frac1r-\frac1N.
$$

**If $r\le N/2$, choose the least $q\ge N+r$ with $q\equiv1\bmod r$.** We have $N+r\le q\le N+2r-1\le2N-1$. Put $a=(q-1)/r$ and $t_0=a/q$, so $ar\equiv-1\bmod q$ and $\gcd(a,q)=1$. At $t_0$ the only speed classes at red or one tick from it are $0,r,q-r$. The class $r$ is missing and $q-r\ge N$. Every retained speed therefore has gap at least $2/q$. Put $s=2N-q>0$. The available margin is $s/(Nq)$.

If the replacement clears, use $t_0$. Otherwise its gap is either zero or $1/q$. The size of the required correction follows from a single congruence,
$$
ms=m(2N-q)\equiv2w\pmod q.
$$

| Replacement at $t_0$ | Consequence | Time change needed |
| --- | --- | --- |
| On red, so $w\equiv0\bmod q$ | $ms$ is a positive multiple of $q$, hence $ms\ge q$ | $1/(Nw)$ |
| One tick away, so $w\equiv\pm r\bmod q$ | $ms\ge\min(2r,q-2r)\ge q-N$ | $(q-N)/(Nqw)$ |

For the second inequality, $2r\ge q-N$ by the choice of $q$, and $q-2r\ge q-N$ because $2r\le N$. In both rows, multiplying the needed time change by $N-1$ gives at most $s/(Nq)$, using $w=mN$. Every retained hand stays clear as the replacement reaches the ruler. This completes the construction.

For a correction one can see numerically, take $N=5$, $r=2$, $w=5$. At $3/7$ the retained speeds $1,3,4$ each have at least $2/7$, while 5 has just $1/7$. Advance time by $(1/5-1/7)/5=2/175$. At $11/25$ the gaps for $1,3,4,5$ are $(11,8,6,5)/25$.

## Where to try to break it next

**Tao** — Replace two speeds. On $0,1,4,5,9$ the missing original speeds are 2 and 3. The same base time $3/7$ leaves 5 one tick to the right of red and 9 one tick to the left. A small forward adjustment improves one gap and shrinks the other. Here the two inserted speeds sum to 14. At the preceding fourteenth, $5/14$, they have equal gaps of $3/14$, and the retained speeds 1 and 4 have gaps of $5/14$ and $6/14$. All clear a fifth.

**Live question.** When two speeds are replaced, can we choose a base time from the two missing speeds and prove that one interval of times allowed by the retained hands contains a common opening for both replacements? The example shows why their directions of motion matter. The one-replacement proof gives no general guarantee for the second replacement.

**Evidence and scope.** The original square and the changed four-hand clock are exact calculations. The construction above gives a witness for each single integer replacement and the designated red. An [exact time finder and checker](check_one_replacement_time.py) verified the returned times on 208,461 clock choices for $4\le N\le40$, covering all proof branches and including very large insertions. The argument is independent of that finite check. The general Lonely Runner conjecture remains open.

From the repository root, run `python3 research/scientific-dream-team/sessions/check_one_replacement_time.py`.
