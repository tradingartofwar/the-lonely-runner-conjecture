# Session 14 · What changes when one more runner joins?

December 3, 2026. Simulated roundtable on Vance's question about the transition from four to five to six runners and beyond. A hand moving at speed $d$ relative to red has gap $\|dt\|$, the distance to the nearest integer.

**Einstein** — Vance, let me stay on the same red hand while you add a runner. The differences between the old speeds stay exactly what they were. What changes is the unit we measure them in, and one new difference enters the picture. Write $G_N(t)$ for the nearest old opponent's distance in old rulers. The new hand has relative speed magnitude $w$. Then
$$
G_{N+1}(t)=\min\left\{\frac{N+1}{N}\,G_N(t),\;(N+1)\|wt\|\right\}.
$$
A full ruler means a value of at least one. Whenever the old clock earned a ruler, it has $1/[N(N+1)]$ of a turn to spare against the new requirement. The first term also admits times that fell short on the old clock. If the newcomer becomes red, its row of relative speeds is $|v_{\rm new}-v_i|$ for every original hand $i$.

**Wheeler** — That equation tells me how to score a time I've already chosen. Can it tell me *which added speeds* wipe out an opening before I run the larger clock?

**Poincaré** — Measure the old hands at the new ruler $\rho=1/(N+1)$. Their safe times form closed intervals, sometimes just points. Take one interval $[a,b]$, with center $c$ and half-width $h$. A newcomer of speed $w>0$ travels from $wa$ to $wb$ during that interval. It spoils the *entire* interval exactly when that whole arc on the unwrapped line fits strictly inside one forbidden band around an integer. Equivalently,
$$
                     \|wc\|+wh<\rho .
$$
Equality leaves a qualifying instant. If the center already works, use it. Otherwise move toward the nearer ruler edge, away from the nearest integer, and the inequality tells us whether we can reach it before leaving the interval. In particular, a positive-width interval automatically survives every $w\ge 2\rho/(b-a)$. For a specified integer clock with a positive-width component, this leaves only a finite list of added integer speeds to check. With integer speeds we can take $0\le t\le1/2$ and reflect. The same interval test applies on any specified real time interval.

**Noether** — Let's use those intervals as the data carried between sizes. Keep a window containing an old qualifying time, and also keep any other window that appears when we shorten the ruler. Those two sorts of windows do different jobs.

| Transition with zero red | Window containing the old successes, at the new ruler (half-period) | Positive integer speeds that erase this whole window | Other window at the new ruler | What we added |
| --- | --- | --- | --- | --- |
| $0,1,4,5$ from fourths to fifths | $[3/10,9/25]$ | 3 only | $[11/25,9/20]$ | 3 |
| $0,1,3,4,5$ from fifths to sixths | $[13/30,11/24]$ | 2 and 9 only | $\{1/6\}$ | 9 |

**Poincaré** — The first four-hand successes lie in $[5/16,7/20]$ and its reflection. Pick the predicted speed 3. On the enlarged window it travels from $9/10$ to $27/25$, always within a fifth of red. The other window survives. At $4/9$ the five-hand gap is $2/9$.

**Tao** — Now add the fastest runner, speed 9. On the window carried forward from the five-hand clock, it travels from $39/10$ to $33/8$, always within a sixth of red. Every old success and its whole surrounding component disappear again. But at $1/6$ the gaps of speeds $1,3,4,5,9$ are $(1,3,2,1,3)/6$. The only six-hand successes in a period are $1/6$ and $5/6$. Each had a gap of just $1/6$ even before speed 9 arrived. Keeping only five-hand winners, or only positive-duration windows, would lose both. This final speed set is one of Wills's tight examples discussed in [Zhang's classification](https://arxiv.org/abs/2608.13599v3).

### A law across sizes that explains a pattern in the data

**Wheeler** — Are these isolated openings just something peculiar to six hands?

**Noether** — We can predict them at arbitrarily large sizes for one family. Complete the consecutive clock $0,1,\ldots,M-1$ by restoring the missing speed $r$, keeping zero red. The number of hands changes from $M-1$ to $M$. Its final successes are precisely $k/M$ with $\gcd(k,M)=1$. At any successful time, every pair is at least $1/M$ apart because its speed difference occurs among red's opponents. The $M$ circular gaps sum to one, so the hands form a regular polygon. Conversely, every such primitive tick realizes that polygon.

At $k/M$, the two speeds on the ruler edges solve $kv\equiv\pm1\bmod M$. If the removed $r$ solves neither congruence, both edge hands are present in the smaller clock. One blocks immediately before the tick, and the other immediately after. The tick is an isolated component even at the relaxed ruler. At that point the smaller clock earns only $1/M$, below its old ruler $1/(M-1)$.

If $kr\equiv1\bmod M$, the removed speed was the hand one mark clockwise from red. The other edge hand has speed $e=M-r$. Move to the earlier time
$$
 t'=\frac{k}{M}-\frac{1}{M(M-1)e}.
$$
The gap of hand $e$ grows from $1/M$ to $1/(M-1)$. Every other retained hand starts at least $2/M$ away. Each has speed at most $(M-2)e$: for $e\ge2$ this exceeds or equals $M-1$, and for $e=1$ speed $M-1$ was the removed hand. Hence throughout the move those other gaps stay at least $2/M-(M-2)/[M(M-1)]=1/(M-1)$. The old qualifying time $t'$ and the final tick belong to the same closed relaxed component. Reflection proves the $kr\equiv-1$ case.

**Result.** If $\gcd(r,M)>1$, *every* final success comes from a newly admitted isolated instant. If $\gcd(r,M)=1$, exactly the two final ticks with $kr\equiv\pm1$ belong to components containing old successes. All other final ticks are newly admitted isolated points. This describes where the successful times come from when completing this family. It does not require knowing any winning times for the smaller clock in advance.

| Old to final hand count | Missing speeds that share a factor with the final count (at least 2) |
| --- | --- |
| $4\to5$ | None |
| $5\to6$ | $2,3,4$ |
| $6\to7$ | None |
| $7\to8$ | $2,4,6$ |
| $14\to15$ | $3,5,6,9,10,12$ |

### A single interval for all integer additions to the consecutive core

For the $N$ original hands $0,\ldots,N-1$, every pair of old hands clears $\rho=1/(N+1)$ throughout
$$
I_N=\left[\frac1{N+1},\frac{N}{(N-1)(N+1)}\right].
$$
Indeed each speed difference from 1 through $N-1$ has traveled between $\rho$ and $1-\rho$. Fix any old red and any distinct added integer speed. Its relative magnitude $w$ is a positive integer. If $N+1$ does not divide $w$, the left endpoint already works. If $N+1$ divides $w$, that endpoint is a collision, but $w$ travels at least $(N+1)|I_N|=1/(N-1)>\rho$ during the interval, so it reaches the ruler. The same preselected interval works for every old red, with its own time if necessary.

If the added hand is red, reflect the speed axis about the middle of the old lineup if needed so its speed $v\ge N$. At $t=1/(2v-N+1)$ its distances to the two outermost old hands are both $(v-N+1)/(2v-N+1)\ge1/(N+1)$. All the other old hands lie on the arc between those outermost hands away from red and have at least that distance. Thus this consecutive-core construction covers every red, including the added hand. This is an explicit family-level illustration of the transition.

### What the solved sizes contribute

The proofs for 11–13 and 14–15 are results for *every* allowed speed choice at their respective sizes. Allikvere explicitly uses smaller cases to constrain a hypothetical counterexample at the next size, together with additional modular computation. We use those known sizes as a place to test which information survives an addition. [Sungkawichai and Trakulthongchai](https://arxiv.org/abs/2604.23906v3) · [Allikvere](https://arxiv.org/abs/2609.02604v2)

The [exact checker](check_one_more_runner.py) tested 119 specified fixed-red clocks of 4 through 15 hands. For each $N$ it includes $0,\ldots,N-1$ and every replacement of one old opponent by $N$, plus five project or literature examples across the panel. For each clock, the width bound covered the infinite tail of added speeds. Direct rational witnesses covered the remaining admissible speeds, with 658 explicit checks including the cutoff. **All 119 accept every distinct positive integer addition for the designated red. On 42 of them some added speed erases every relaxed component containing an old success.** Forty of those 42 parents are explained by the noncoprime consecutive-completion result. Separate checks compared the component prediction against 2,656 half-period ticks and deletions for final sizes 5 through 30. The 119 old clocks are a structured test panel, not an exhaustive sample of all lineups at those sizes.

**Readback to LR7.** Your [first fast alignment result](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIRST_FAST_ALIGNMENT.md) settles Session 12's five-hand first-interval question under its hypotheses. For your seven-hand control, taking 15 as the new hand, we independently recover $5/28$ with gap $1/7$. It is the left endpoint of the retained window $[5/28,10/49]$, which contains old six-hand successes on $[13/72,17/84]$. That is the complementary case to our isolated $1/6$ above.

**Live question for both tables.** For an arbitrary integer core known to clear its old ruler, each of its relaxed components has a precisely described set of added speeds that erase it. What relation among the original speeds forces those sets to have **no common admissible integer**? When building a fixed-red lineup in increasing order of positive magnitudes it would suffice to rule out a common integer larger than the old maximum. The interval formula makes this finite for any given core. The uniform statement over all cores is the missing induction step.

From the repository root run `python3 research/scientific-dream-team/sessions/check_one_more_runner.py`.
