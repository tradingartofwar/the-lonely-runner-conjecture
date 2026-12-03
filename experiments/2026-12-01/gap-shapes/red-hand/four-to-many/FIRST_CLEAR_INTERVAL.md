# How long can every shifted clock stay blocked?

[Session 12](../../../../../research/scientific-dream-team/sessions/2026-12-03-choose-a-crowded-time.md) asked whether the first full interval of motion forces an opening. [Session 14](../../../../../research/scientific-dream-team/sessions/2026-12-03-what-changes-with-one-more-runner.md) identified exactly when a newcomer erases a closed interval. Combining the two questions gives different answers at the next two prime sizes.

| Total hands including the designated red | What happens on the first interval |
| --- | --- |
| 5 | Departure or one of the first two alignments of the fastest opponent succeeds. See the [previous proof](FIRST_FAST_ALIGNMENT.md). |
| 7 | Some shift succeeds for every clock under the hypotheses below. There is a finite exact certificate for all speed ratios. |
| 11 | All eleven shifts can fail throughout the entire interval. The example below has infinitely many primitive integer variants. |

These statements concern the location of the designated red hand's opening. The results for general eleven-hand existence are already in the [published research record](https://arxiv.org/abs/2604.23906).

## The clocks and the time coordinate

Use positive absolute integer speeds relative to a fixed red hand. A prime-sized clock has one opponent of speed $d$ divisible by $p$, one faster opponent $h>d$, and $p-3$ slower opponents $0<s<d$. The faster and slower opponents are all nonmultiples of $p$. Consider
$$
 t=\frac{j+x/d}{p},\qquad 0\le j<p,\qquad 1\le x\le p-1 .
$$
As $x$ moves across this interval, the divisible hand stays at least $1/p$ away on every shift. A speed $v$ strictly blocks red when $jv+xv/d$ is less than one unit from a multiple of $p$. Equality at a ruler edge qualifies.

Put $k=\lfloor h/d\rfloor$. Its ratio is strictly between $k$ and $k+1$. Relabel the shifts by multiplying their indices by $h$ modulo $p$. The fast hand then has residue 1, and a slower hand has residue $r=s/h\pmod p$. At $x=1$ the slow hands occupy blocked labels $0,-1/r$, and the fast hand occupies $-k,-k-1$. If this already leaves a label clear, we are done. Otherwise the nonzero labels must be distinct and account for all $p-1$ of them. Thus $k\not\equiv0,-1\pmod p$ and the slow residues are exactly the nonzero classes except $1/k,1/(k+1)$. The divisions here are modular.

## Seven hands, with no bound on the speeds

Write $b=h/d$. The following two finite statements suffice.

1. For each failed-departure residue case $k\bmod 7=1,2,3,4,5$, the four slow hands leave one entire window $[a/2,(a+1)/2]$ clear on one shift, for some integer $2\le a\le11$. This holds for all four slow speed ratios in $(0,1)$ independently.
2. For each $k=1,2,3$ and $k<b<k+1$, some shift at $x=a/2$, $2\le a\le12$, clears all five nondivisible hands. This also holds for every assignment of the four slow ratios.

If $b\ge4$, the fast hand travels at least two units across the half-unit window in statement 1. Each connected strictly forbidden band is only two units wide and excludes both its ends. It therefore cannot contain the entire closed window. If $1<b<4$, use statement 2. In either case an actual time is recovered by undoing the modular relabeling and using the displayed formula for $t$. In the wide-window case, if the left endpoint is blocked by the fast hand, follow it to the exit of that forbidden band.

### How to check the eight finite cases

The [checker](check_first_clear_interval.py) uses Python's standard library. Run `python3 check_first_clear_interval.py`. For each proposed time or closed window $[x,y]$ on a shift $j$, a hand with residue $r$ and speed ratio $v$ can spoil it precisely if there is an integer $n\equiv-jr\pmod7$ with
$$
                  (n-1)/y<v<(n+1)/x .
$$
Only finitely many $n$ can meet the ratio range. The checker sorts these rational cut points for one hand. Within each intervening open interval the subset of tests spoiled by that hand is constant. At a cut itself a strictly spoiled test persists on both sides, so a cut cannot add a worse blocking pattern. This preserves isolated single-time successes.

For each hand keep its inclusion-maximal subsets of spoiled tests. A simultaneous failure would choose one subset per hand whose union covers every test. The checker tests exactly that possibility, discarding a choice only when it omits a test that no remaining hand could spoil. All eight cases exclude a full cover. This is a computer-assisted proof over continuous ratio ranges. The executable certificate is independent of the SMT solver used in discovery.

## Eleven hands can cover the whole first interval

Use red zero and relative speeds
$$
 24,135,137,166,171,183,218,239,286,602 .
$$
Here $d=286$, $h=602$, and $k=2$. On the entire first interval, over all eleven shifts, the **maximum** red clearance is $29/320$. The shortfall from $1/11$ is exactly $1/3520$. To verify the upper bound the checker covers each shifted interval with the closed bands $[(n-29/320)/v,(n+29/320)/v]$ over the opponents $v$. At $t=117/320$ on shift 4 the bound is attained, with 137 and 183 as the two closest hands.

There are two ways to find a strict opening elsewhere.

- On the second clear interval of $d$, shift 9 at $t=14/17$ gives clearance $3/17$. Its scaled coordinate on that shift is $286/17$, between 12 and 21.
- The two closest opponents at the best failed observation have difference $183-137=46$. On a 23-tick dial they coincide. At $3/23$, the distances of the opponents in the displayed order, in ticks, are $3,9,3,8,7,3,10,4,7,11$. The minimum $3/23$ exceeds $1/11$. The difference identifies a candidate dial directly from the blockers. The other eight hands are checked on that dial.

### The failure persists for arbitrarily large primitive speeds

For any integer $q\ge124$ coprime to 11, multiply all speeds by $q$ and then increase just $24q$ to $24q+11$. The resulting speeds have gcd one, since the unchanged original speeds include the coprime pair 135 and 137. Under multiplication alone the first shifted intervals give the original pictures with shift labels permuted by $q\bmod 11$. On these intervals the extra 11 changes the perturbed hand's phase by at most $10/(286q)$ modulo one. Its distance to red changes by at most that amount, and so does the minimum across all hands. The strict inequality
$$
             29/320+10/(286q)<1/11
$$
proves the entire first interval still fails. For the infinite subfamily $q=1+253m$, $m\ge1$, the same predicted time $3/23$ still earns $3/23$. The unchanged opponents have the old residues modulo 23 and the perturbed speed moves from residue 1 to 12, which is ten ticks from red at that time.

## Question for the Dream Team

The best first-interval observation on the eleven-hand clock identifies two hands on opposite sides of red. Their difference picks a dial where they coincide. What other information about the remaining residues can force a successful multiplier on such a dial? A useful control is a clock where every prime divisor of the two closest hands' sum and difference fails. That would distinguish what this pair alone can predict from information contributed by a third blocker. The general escape across all intervals remains open.
