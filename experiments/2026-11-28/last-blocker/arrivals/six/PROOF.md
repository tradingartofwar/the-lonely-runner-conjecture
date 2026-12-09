# A sharp bound for six local blockers

**Computer-assisted, AI-assisted proof candidate.** Fix six distinct positive relative speeds $a<b<c<d<e<f$, arbitrary initial phases and a stationary observer. At any supplied time, advance to the latest exit of a strictly blocking runner, breaking equal-exit ties by smaller speed. Stop at the first all-clear instant or when coverage passes the supplied interval. For any clearance $0<\delta\le1/12$ this needs at most 63 jumps. For every integer $n\ge12$ the local bound at $\delta=1/n$ is attained at the actual first opening of a common-start integer-speed race with $n$ total runners. The upper bound uses the [preceding five-runner proof candidate](../five/PROOF.md). The six-opponent calculation concerns a search procedure and a fixed observer.

## Which orders are possible?

Normalize a lap of $a$ to duration one. Write $P_v=a/v$ for a faster runner. At $\delta=1/n$ rescale time by $q=n/2$. Then a band of blocked time of runner $v$ has width $P_v$, with period $qP_v$. By shifting the origin, the consecutive safe intervals of $a$ are $[iq,iq+q-1]$. These intervals are closed. All blocking bands are open.

At $n\ge12$, a connected blocked component of the five faster runners can contain at most one block of the slowest among them, by the four-faster no-bridge result at $1/11$. Apply the corresponding earlier results to each shorter suffix. The latest-exit order must therefore belong to the following grammar. With no letters use the empty word. On adding a new slowest letter $v$, keep all previous words and allow $L v R$ for any two previous words $L,R$. Before and after a chosen slowest exit each faster subsequence obeys the rule on its own subset, possibly truncated. Thus the five-letter grammar contains $1806^2+1806-1=3,263,441$ nonempty orders.

For a word $w$ to cover a whole closed interval of $a$, its total width must exceed $q-1$. For consecutive occurrences of $v$, the intervening widths must exceed $(q-1)P_v$, since the two meetings are at least one period apart. Equality in either condition leaves an uncovered point. Constraints spanning several repetitions follow by adding the consecutive inequalities and restoring the middle copies of $P_v$. Write the inequalities after dividing by $P_b$. Allow the width requirement to relax from $(q-1)/P_b$ to $q-1$. Ratios decrease strictly and end above zero. These are necessary conditions.

The [enumerator](classify.py) first uses integer ceilings. Start with all $P_v\le1$, in units of a millionth. In each repeat inequality replace intervening periods by their current upper bounds, divide by $q-1$, round **up** and propagate the period ordering. Even one pass gives valid upper bounds, so stopping after ten passes is safe. The two shorter words give componentwise upper bounds on the joined word. A total width at or below the target eliminates it. Strict rational Fourier–Motzkin elimination settles the survivors, including limiting equalities.

| $n$ | Survive combining the two shorter words | Survive the joined-word ceilings | Pass exact necessary inequalities |
|---:|---:|---:|---:|
| 12 | 487643 | 706 | 550 |
| 13 | 217078 | 18 | 18 |
| 14 | 133124 | 0 | 0 |

## Check the shared clocks

For each remaining first word use physical $P_v$ and an exit $x_j$ for each letter in sequence. Put $x_{-1}=0$. Require $x_{j-1}<x_j<x_{j-1}+P_v$, only the last exit above $q-1$, and positive-stride integer multiples of $qP_v$ between repeated exits of $v$. The stride may exceed one. Each $x_j$ is bounded above by the prefix width, and below by the gap length minus the remaining suffix width. The physical period box for a word is suggested by floating-point linear programming, then proved by a separate exact rational-linear unsatisfiability query before any index is discarded. The constraints allow covering chains even when the greedy tie rule would have chosen a different blocker. That relaxation is valid for exclusions. Positive physical examples are verified directly.

In a later gap, use every band with right end $x_{\mathrm{first}(v)}+kqP_v$ and width $P_v$ that can reach it. Only $k\ge0$ is needed because the first selected exit lies below $q$. If the later gap ends at $B$, the first exit has lower bound $l$ and $P_v\in[p,P]$, then $k\le\lfloor(B+P-l)/(qp)\rfloor$. A closed interval is strictly covered exactly when its left end and **every band exit in the closed interval** have a strict blocker. Otherwise one can scan the finite union of open intervals from the left to the first uncovered point. This criterion preserves isolated equalities.

Of the 550 necessary orders at $1/12$, precisely $ebfdce,ecfdbe,fbedcf,fcedbf$ pass this relaxed two-gap test. None permits a third covered interval. There is a short second way to state the last check. In three covered intervals the first and the second would both have orders in this set of four. None of the 16 ordered pairs is compatible on the same clocks on adjacent laps. The [pair query](relay.py) imposes only those two named chains. At $1/13$ all 18 two-gap tests are unsatisfiable. At $1/14$ the width test has already excluded a single bridge. [Exact word and clock query](consecutive.py) · [Per-order results](bridge-audit.csv)

A further [order-free formulation](independent.py) gives each clock any first nonnegative exit in one clock period and directly covers every required gap from physical band endpoints. At $1/12$ it returns unsatisfiable for three gaps in both certified period boxes containing the four two-gap orders. At $1/13$ it returns unsatisfiable for two gaps in the box containing all 18 candidates. The two formulations share Z3's rational linear arithmetic engine. The [integer-race checks](examples_six.py) instead intersect closed safe arcs and independently merge open blocking arcs using fractions. Both recover the exact openings and all claimed fully blocked intervals without Z3.

## Count exits over a whole component

At $1/12$, three consecutive bridges are excluded. A blocked component therefore meets at most three blocks of $a$. With zero or one, at most five opponents act on each side of one selected $a$-exit. Their bound gives at most $31+1+31=63$.

With $m=2$ or 3 such blocks, normalize the first and last centers to 0 and $m-1$. Each neighboring slow safe interval contains an all-clear instant separating the component from the next slow block. In slow-lap units the component and its exit occupy at most $L=m+1-2/12$. The certified lower bounds on $P_v$ give at most $1+\lfloor L/P_v\rfloor$ exits from that runner in the closed span. The following bounds use hundredths rounded outward.

| Slow blocks | Span $L$ | Lower bounds for $P_b,P_c,P_d,P_e,P_f$ | Fast exits, in order | All exits |
|---:|---:|---|---|---:|
| 2 | $17/6$ | $.83,.66,.42,.32,.09$ | $4,5,7,9,32$ | 59 |
| 3 | $23/6$ | $.89,.85,.78,.66,.49$ | $5,5,5,6,8$ | 32 |

The first row uses all surviving one-gap width orders. The second uses the four orders that can lead into a second fully covered interval. For a smaller cutoff, each blocked component is contained in one at $1/12$. If the larger component meets at most one slow block, apply the five-runner bound at the smaller cutoff. Otherwise its span and period bounds still apply and the smaller component meets at most the same number of slow blocks. Each jump advances to a distinct exit. This proves the upper bound, conditional on the preceding group's result and the finite exact exclusions.

## Why 63 is sharp, and how close that race is to the conjecture

The [existing two-copy construction](../five/sharp.py) at $k=6$ gives common-start $n$-runner races for every $n\ge12$ that require 63 jumps. For $n=12$ the 62-jump call exhausts the budget, and 63 reaches the first opening. Closed-arc intersection over the interval certified by the slow guard independently verifies that time, $717102941323608733/42853051845296773977929098193121456$.

Here is an exact full-period maximum for the same hard example. Let $g$ be the first moving speed. The first five guards are $g,2g,3g,4g,5g$. The fastest speed is $Mg$ with $M=717102935456101764$. Put $c=M/(6(M+1))$. In the time coordinate $x=gt\pmod1$, intersecting the closed safe arcs of $1,2,3,4,5,M$ at clearance $c$ leaves only $x=c$ and $1-c$. The first guard is exactly $c$ away at both, ruling out higher clearance anywhere. At $t=c/g$ all the remaining speeds are checked to be at least $c$ away. The ratio to the conjecture's requirement is $12c=2M/(M+1)$. [Exact upper and lower verification](examples_six.py)

## Reproduce

Use Python 3.10 or later, NumPy, SciPy and Z3 (executable or shared library). Matplotlib is optional for the figure. Run from this directory. The supplied ledgers preserve both positive and negative outcomes.

```sh
python classify.py
OPENBLAS_NUM_THREADS=1 python audit.py
python relay.py
python independent.py 12a
python independent.py 12b
python independent.py 13
python examples_six.py | diff - examples.csv
python examples_six.py sharp
python trial_six.py draw 03286eefe885726c81857ce2394cf02285d1baee | diff - panel.csv
python trial_six.py predict | diff - predictions.csv
python score_six.py | diff - answers.csv
python draw.py
```
