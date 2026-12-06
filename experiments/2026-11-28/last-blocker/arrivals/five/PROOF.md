# Five local constraints and two successive slow laps

**Status.** Computer-assisted, AI-assisted proof candidate. The local theorem concerns five distinct positive speeds $a<b<c<e<f$ relative to an observer. They may have arbitrary initial phases. All physical examples below use a common start. Every safe interval is closed and every blocking interval is open. The exact search advances to the latest exit of any runner strictly blocking at the current time, breaking equal-exit ties by smaller speed. If that exit exceeds the right end of the supplied interval, the rest of that interval is covered.

**Claim.** At $0<d\le1/10$, five constraints take at most 31 latest-exit jumps on a supplied interval. At $d=1/10$ the four faster runners can cover a whole safe gap of $a$, but cannot cover two successive ones. At $d\le1/11$ even one whole bridge is impossible. For each integer $n\ge10$, the 31-jump bound is attained at the first opening of an $n$-runner common-start race at $d=1/n$. There is no uniform jump bound for arbitrary anchors above $1/10$, and at $1/9$ the unbounded behavior occurs at the actual slower group's first opening.

## Orders that can cover one slow gap

Normalize the time of a lap of $a$ to 1. Write $P_v=a/v$ for the four faster periods. At clearance $d=1/n$ a blocking passage of $v$ lasts $2P_v/n$, and a complete safe gap of $a$ lasts $1-2/n$. A bridge strictly covers every instant of that closed gap. Record the selected speed at each jump until its exit is strictly past the end.

At $n\ge10$, in any component of the four faster runners' blocked set, the slowest of those four, $b$, supplies at most one blocking interval. Otherwise $c,e,f$ would bridge a $b$-gap at a cutoff below $1/9$, contradicting the [four-constraint result](../four/PROOF.md). The corresponding one-block statements for the three- and two-runner subsets follow from the preceding research. Thus the orders for any suffix of the sorted speeds are generated recursively. Begin with the empty order. For each new slower letter, keep the previous orders and insert that letter between any two previous orders, either of which can be empty. On each side of a selected slower exit, the faster steps are prefixes of their own latest-exit rule. Truncation at the end of the target gap causes no additional orders. This gives $2,6,42,1806$ orders including the empty one for one through four letters, hence **1,805 nonempty candidates**.

If the ordered letters cover a whole gap, two strict inequalities are necessary.

* $2\sum P_v>n-2$, summing the selected blocks with multiplicity. The open intervals cover the entire closed slow gap.
* For two occurrences of letter $v$ that are $r$ occurrences apart in its subsequence, their meeting indices differ by at least $r$. From the first exit to the later entry there is a closed span of at least $(r-2/n)P_v$. The intervening selected blocks must cover it, so $2\sum_{\rm between} P_x>(nr-2)P_v$.

Divide by $P_b<1$ and use $(1,b/c,b/e,b/f)$ for the periods. Replacing $(n-2)/P_b$ by $n-2$ relaxes the first inequality. All resulting inequalities and the strict ordering are linear. The [order enumerator](orders.py) eliminates three variables with integer Fourier–Motzkin elimination. A lower and an upper strict bound on one variable must leave a strictly positive gap. Combining each lower/upper pair gives precisely these inequalities on the other variables. Exact zero is rejected for a strict constant row.

| Guards at the two ends | Orders surviving at $1/10$ |
|---|---|
| $f$ then $f$ | fbcef, fbecf, fcbef, fcebf, febcf, fecbf, febfcef, fecfbef |
| $e$ then $e$ | efbcfe, efbfcfe, efcbfe, efcfbfe |
| $e$ then $f$ | efbcef, efcbef |
| $f$ then $e$ | febcfe, fecbfe |

There are **16** at $1/10$ and **zero** at $1/11$ and $1/12$. Shrinking the cutoff shrinks every blocker and extends the slow safe gap, so the $1/11$ impossibility holds below it as well. Each of the 16 survivors occurs in an explicit integer-speed race on its saved slow lap. The other four moving opponents stay clear throughout both slow gaps in each case, and all speeds are odd so the stationary observer's full-period optimum is exactly $1/2$. The all-odd witnesses were selected deliberately. They verify realizability and do not estimate the frequency of the orders. [Integer witnesses](witnesses.csv) · [Independent physical checks and full output](examples.csv)

## Why a different order cannot save the next lap

Use fifths of a slow lap as time units. Then each $v$-block has width $P_v$, the target gaps are $[0,4]$ and $[5,9]$, and successive exits of speed $v$ differ by $5P_v$.

**Shared periods.** Use the physical periods, with $1>P_b>P_c>P_e>P_f>0$. Enforce the original inequalities for both orders at once. Of the $16^2=256$ ordered pairs, 80 survive. Applying the same elimination to each single order gives the following convenient lower bounds for any possible bridge:

$$P_b\ge4/5,\quad P_c\ge2/3,\quad P_e\ge4/9,\quad P_f\ge2/9.$$

**Four endpoint phases.** Each order's first and last letters must strictly block at the specified left and right endpoints. If two endpoints $D$ fifth-laps apart name the same speed, some integer meeting-index difference $j$ satisfies

$$|D-5jP_v|<P_v.$$

This follows because both times lie strictly inside bands, each half-width $P_v/2$ about its meeting. For $D\le9$ the period bounds imply $0\le j\le9$. Enumerate these alternatives, keeping each pair's periods shared. Eight pairs pass these necessary endpoint tests. They are the four ordered pairs formed from {efbcef, efcbef} and the four from {febcfe, fecbfe}. Each brace allows either word on either lap. This stage is a relaxation; passing it does not certify a physical cover. [Exact pair and period checks](endpoint_pairs.py)

**The exit window.** In every remaining pair, $e$ is first on both laps or last on both. The total width on either lap is the same number

$$S=P_b+P_c+2P_e+2P_f.$$

A bridge needs $S>4$. The two $e$ passages in any such word have three intervening letters, one each of $b,c,f$, so $4P_e<P_b+P_c+P_f$. Using $P_b,P_c<1$ and $P_f<P_e$ yields

$$1/2<P_e<2/3,\qquad S-4<4P_e-2.$$

The like endpoints, one slow lap apart, must both be blocked by $e$. Since $1/P_e$ lies between $3/2$ and $2$, and the two endpoint phases differ from their meeting positions by less than $1/10$ each, the two meeting indices must differ by **two**.

Now ask when that particular $e$-passage must end. If $e$ is first, its exit lies strictly between $4-(S-P_e)$ and $P_e$. An earlier exit leaves too much time for the remaining blocks, while $e$ was already active at the start. If $e$ is last, its exit lies strictly between $4$ and $S$. Either interval has width $S-4$. The permissible window on the next lap is the same interval shifted by 5. But the actual second exit, two $e$-laps later, shifts by $10P_e$. Its excess shift is

$$10P_e-5=5(2P_e-1)>2(2P_e-1)=4P_e-2>S-4.$$

It therefore misses its entire permissible window on the second lap. All eight possibilities fail. This establishes the no-consecutive-bridge statement without assuming the same order twice. Checking only the four endpoint obligations would have left all eight undecided.

**Separate full-phase formulation.** A runner with period $5P_v$ and first nonnegative exit $s_v$ has bands $(s_v+5jP_v-P_v,\ s_v+5jP_v)$. A closed interval is strictly covered exactly when its left endpoint and every band exit inside it have a strict blocker. The period bounds above make the needed indices finite. [Independent Z3 encoding](phase.py) returns satisfiable on one gap and unsatisfiable on two, retaining the same four phases on both gaps and imposing no handoff order. It also accepts each of the 16 specified single orders with the actual latest-exit and tie rules. The [direct arithmetic checker](examples.py) independently reconstructs the integer-speed witnesses with no solver.

## The local upper bound

At $d=1/10$ a connected blocked component contains at most two $a$-blocks, since three would require two consecutive bridges. With at most one $a$-block, the earlier four-speed result gives at most $15+1+15=31$ jumps. With two, normalize their centers to 0 and 1. Each neighboring slow gap, $[-9/10,-1/10]$ and $[11/10,19/10]$, contains an instant when all five are clear. Therefore the component, including its endpoint, spans at most $14/5$ slow laps. In this span the period lower bounds allow at most 4, 5, 7 and 13 distinct periodic exits for $b,c,e,f$. There are at most two selected exits of $a$, again totaling at most 31. At smaller $d$, the blocked component is contained in a component at $1/10$. The larger component either permits at most one $a$-block, or supplies the same length and speed-ratio bounds for the smaller-cutoff exits. This proves the stated upper budget for any supplied anchor.

## A construction that forces 31 exits, and extends to any group size

More generally, fix $k\ge2$ test speeds and $n\ge k+2$ total runners with $d=1/n$. The following common-start construction forces **$2^k-1$ latest-exit jumps** from a true slower-group opening to the global first witness. This is a lower bound for the procedure at arbitrary group size. Here we prove that it is also an upper bound for $k=5$ at $n\ge10$.

Work in rational speed units and initially center time at zero. Start with a single speed 1 and its tile $(-d,d)$. Inductively a symmetric interval $[-R,R]$ is tiled by blocking passages of the chosen speeds with isolated, simultaneously clear seams at every junction. At the outer right edge only the original tile speed is at equality and it is leaving a blockage. Reflection gives the analogous left edge. For the induction use the following operation.

1. Choose a common period $L>3R$ for the existing rational speeds. The same tiling then occurs about $-L$ and $L$.
2. Insert a slower speed $s=d/(L-R)$. Its central block spans $(-L+R,L-R)$, exactly between the two copies. On the wings, $s|t|$ ranges from $d$ to $d(L+R)/(L-R)<2d<1-d$. The new speed stays clear on both copies, including at the junctions. It is strictly clear at the new outer edges. The existing speeds are simultaneously clear at both ends of the new tile. Any faster blocks inside it cannot extend beyond its clear endpoint.
3. Replace the old interval by $[-L-R,L+R]$. A tiling with $m$ tiles now has $2m+1$. After collecting $k-1$ tile speeds, there are $2^{k-1}-1$ tiles.

Choose one last, sufficiently fast integer speed $z$ whose meetings fall on all the rational seams, including the outer endpoints. Take a large multiple of their denominators, so $d/z$ is smaller than every tile and smaller than the time from the outer right edge to the next tile-runner entry. At each seam only $z$ blocks. At its exit the interior of the next tile is blocked all the way to the next seam. Every other active block must end by that seam because the tile runners are simultaneously clear there. Finally $z$ exits beyond the outer edge and all are clear. Thus there are $2^{k-1}$ jumps by $z$ and $2^{k-1}-1$ tile exits.

Translate the whole pattern to a sufficiently large common meeting time $C>R$, itself an integer period for $z$. Add the stationary observer and $n-k-1$ guards of speeds $g,2g,\ldots,(n-k-1)g$ with $g=d/(C-R)$. Speed $g$ rules out all earlier times. As $C$ increases through common periods the largest guard's phase at $C+R+d/z$ tends to $(n-k-1)d<1-d$. Thus all guards are clear over the entire handoff and can be chosen slower than all tile speeds. Multiply all rational speeds by a common denominator and divide times by the same factor to obtain the integer-speed race.

The [construction and exact tests](sharp.py) check two, three, four, five, six and seven local speeds. In the ten-runner, five-speed case the last runner exits on lap 49,841,201 at $3863659/192485829954900$. A full closed-interval intersection clipped to the slow guard's certified opening independently returns that first time. The two larger examples force 63 and 127 jumps; they do not establish upper bounds for six or seven.

In the ten-runner sharpness example, letting $g$ denote the slowest integer speed, the four guards are $g,2g,3g,4g$ and $z/g=K=498267790$, a multiple of five. Write $H=K/[5(K+1)]=99653558/498267791$. Direct intersection of the guards' safe intervals in their own period at height $H$ leaves four windows, each within $1/5-H$ of $j/5$ for $j=1,2,3,4$. Speed $K$ is within $K(1/5-H)=H$ of zero in every such window. This certifies a full-period upper bound for the observer. All opponents are at least $H$ away at $H/g$, so the exact optimum is almost twice $1/10$.

## The other side of the cutoff

For any $1/10<d\le1/2$, take speeds $M,M+1,\ldots,M+4$ near $t=1/5$. Their circular gaps after subtracting $Mt$ are $t,t,t,t,1-4t$. Every gap is strictly smaller than $2d$ throughout a fixed neighborhood of $1/5$, independent of $M$. No observer position fits there; each jump advances at most $2d/M$. This disproves a uniform bound for arbitrary supplied anchors above $1/10$.

For a nine-runner common-start family use $0,11,13,15,M,M+20,M+40,M+60,M+80$ for odd $M\ge1531$, at clearance $d=1/9$. The slower runners first clear at $A=1/99$. In $[A,1/90)$ the four gaps of width $20t$ and the remaining gap $1-80t$ are all smaller than $2/9$. The duration $1/990$ forces at least $\lceil M/220\rceil$ jumps. At $1/2$ all moving runners are opposite zero.

On $[1/90,1/85]$ the slow runners remain clear and only the four growing gaps can hold zero. In each, bounded by consecutive speeds $v,v+20$, the condition is $vt+d\le j\le(v+20)t-d$. Its earliest admissible integer is $j_v=\lceil(v+10)/90\rceil$. The minimum of $(j_v+d)/(v+20)$ across the four gaps is the global first time. These left endpoints are less than $1/90+1/(M+20)<1/85$. [Direct verification](threshold.py) includes $M=100001$, where 506 jumps and four integer comparisons give the same first time and lap.

## Prior work

Rifford's *On the time for a runner to get lonely*, arXiv v2 (2022), uses slow-lap covering problems, covering orders and finite polytope checks. The preceding repository studies provided the two-, three- and four-runner local bounds used here. The present result concerns greedy exits from an arbitrary supplied gap, an endpoint-and-release obstruction for five local speeds, and an explicit method of constructing long chains. We make no claim of priority. [Rifford](https://arxiv.org/abs/2111.13688) · [Four-runner proof and sources](../four/PROOF.md)
