# Why the preferred edit changes seven steps at a time

Fix observer 0 and core speeds 1,15,43,50,55. The two guards have speeds 49 and 23. For integer $q\ge2$, increase guard 49 by $1/q$ and either increase or decrease guard 23 by the same amount. Let $P_+(q)$ and $P_-(q)$ be the full-period peaks in the two races. All times below use the original unscaled clock.

| Remainder of $q$ upon division by 7 | Larger peak | Does either reach $3/7$? |
|---|---|---|
| 0, 2, 4 | Both guards sped up | Neither |
| 6 | Both guards sped up | Equal increases reach it |
| 3, 5 | Speed 23 slowed down | Neither |
| 1 | Speed 23 slowed down | Opposite changes reach it |

The ordering holds for every integer $q\ge2$. An analytic argument below covers $q\ge100$. Exact finite enumeration handles 2 through 99. For example, take $q=7j+2$ and $q=7j+3$. At both denominators both edits fall short of the target. The greater peak switches signs for every nonnegative $j$. The difference between the peak values goes to zero. The seven-step pattern concerns their ordering.

## Which return would hit the ideal?

The five core opponents reach their exact best $H=3/7$ only at $t=3/7$ and $4/7$ per unit period. This follows from exact interval intersection, also recoverable from the local windows below. Time reflection interchanges the two branches in the full period of length $q$. Use the first branch, writing $T=k+3/7+\delta$. At $\delta=0$ the original guards' phases are 0 and $6/7$. Both must fall in the closed arc $[3/7,4/7]$. Under equal increases this requires precisely the forward drift $4/7$. Under opposite changes it requires $3/7$. The actual forward drift at this core return is $(k+3/7)/q$.

For a prescribed ideal shift $a/7$ this is equal to the target precisely when $7k+3=aq$ modulo $7q$. Thus the equal edit reaches $H$ iff $q=6\bmod 7$ and the opposite edit iff $q=1\bmod 7$. A contact at a single time counts.

## What a miss costs

Let $e=1/q$. At $\delta=0$ let $z=(k+3/7)/q-a/7$ be the signed error in drift. The integer return just below the ideal has $z=-r/(7q)$ and the following one has $z=(7-r)/(7q)$, with $r=(aq-3)\bmod 7$. If $r=0$, the first of these is exact.

The core itself constrains how much time can move to compensate. Near $3/7$ the core clearance is $H+50\delta$ at negative $\delta$ and $H-55\delta$ at positive $\delta$. For speed 49 the ideal position is $4/7$ under equal increases, and $3/7$ under opposite changes. For speed 23 it is $3/7$ in both cases. A small drift error may be partly recovered by moving the clock until the restrictive guard meets a core edge.

| Edit and error | Guard and core speed determining the local meeting | Compensating clock shift $\delta$ | Remaining shortfall |
|---|---|---:|---:|
| Equal, $z\ge0$ | 49 (adjusted), 50 | $-z/(99+e)$ | $50z/(99+e)$ |
| Equal, $z<0$ | 23 (adjusted), 55 | $-z/(78+e)$ | $55\,|z|/(78+e)$ |
| Opposite, $z\ge0$ | 23 (adjusted), 55 | $z/(78-e)$ | $55z/(78-e)$ |
| Opposite, $z<0$ | 49 (adjusted), 55 | $-z/(104+e)$ | $55\,|z|/(104+e)$ |

For instance, in the first row the core requires $h\le H+50\delta$ and the guard requires $h\le H-z-(49+e)\delta$. Equating them gives the displayed shift. The other guard's lower margin relative to $H$ there is $z+(23+e)\delta\ge0$. The same two inequalities for the active pair give the other rows. In each case the spare guard's active-side clearance at the displayed time is at least $H$.

## Why these local meetings give the global answer for large q

1. In a unit period the complete core-safe set at $2/5$ comprises $[107/250,118/275]$ and its reflection. The supplied checker verifies this by intersecting the five lists of closed intervals $[(j+2/5)/v,(j+1-2/5)/v]$. On the first interval, $-1/1750\le\delta\le1/1925$. Every core speed is on one fixed affine branch. Four increase from $H$, and speed 55 decreases from $H$. The best core formation and the two relevant core edges follow.
2. At $q\ge100$ the return nearest the ideal drift is within $1/(2q)$ at the ideal core time. Its clearance is at least $H-1/(2q)>2/5$. Hence the global maximum must occur in one of the two listed intervals plus an integer. Time reflection lets us use the first one.
3. On the first interval set $x=(k+3/7)/q$ with $0\le k<q$. Speed 49 has unwrapped phase, after removal of the integer contribution, $x+(49+e)\delta$. At a qualifying height $h\ge2/5$ this lies in $[2/5,3/5]$ on the indicated lap, since $0<x<1$ and the correction is under 0.029. This confines $x$ between 0.37 and 0.63. The second guard then has a unique lap choice for either sign. Its unwrapped phase relative to its original lap is $6/7+x+(23+e)\delta$ for the equal edit, or $6/7-x+(23-e)\delta$ for the opposite edit; only the next lap and the original lap, respectively, can be feasible. Within these assigned laps either linear bound on each guard is valid, whether or not it is the one active at a particular clock. Therefore the active-pair inequalities from the table upper-bound the best height for *every* return that can compete.
4. On either side of the ideal, the upper bound decreases as the signed error grows in magnitude. It suffices to try the two adjacent returns. For them $|z|\le1/q\le0.01$, and the compensating shifts have $|\delta|<0.00013$. The seven runners are within 0.017 lap of their target phases ($3/7$ or $4/7$), safely on the corresponding distance branches. Substitution in the seven distances gives precisely the table's shortfall. Thus the best of these two attained values is the global maximum. Reflection supplies its partner.

Set $r_+=(4q-3)\bmod7$ and $r_-=(3q-3)\bmod7$. The exact shortfalls for $q\ge100$ are consequently

$$
7q(H-P_+) = \min\left(\frac{55r_+}{78+e},\frac{50(7-r_+)}{99+e}\right),\qquad
7q(H-P_-) = \min\left(\frac{55r_-}{104+e},\frac{55(7-r_-)}{78-e}\right).
$$

For the seven residues, substituting the extremes $e=0$ and $e=1/100$ separately in each monotone term gives disjoint bounds on these two costs. The sign of their difference gives the ordering in the opening table; the code checks the strict rational inequalities. Both peaks converge to $H$.

## Independent checks and scope

The post-panel [formula freeze](RESIDUE-FREEZE.md) precedes the additional global checks. The [integer clock audit](residues.py) evaluated every possible opposite-branch denominator for the full edited race at each integer $q$ from 2 through 113, plus 702 and 703. It also evaluated all seven actual distances at the formula's named clock. The ordering matched in all 114 comparisons, including every $q$ below the analytic cutoff. The peak value formula matched in 227 of 228 individual edits. Its one exception was the opposite edit at $q=2$, outside the analytic range. There the formula predicts $6/19$, the proposed time gives $65/209$, and the actual peak is $5/16$. The equal edit still wins at $71/199$. [Exact ledger](residues.csv)

This is an argument and reproducible finite check for this specific family. The seven classes arise from the core phase and guard phases in sevenths. The [preceding comparison](README.md) records the predictive test on other families.
