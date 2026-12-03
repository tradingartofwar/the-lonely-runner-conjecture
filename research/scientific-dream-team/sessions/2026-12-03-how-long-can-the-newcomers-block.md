# Session 17 · How long can the newcomers block red?

December 3, 2026. Simulated roundtable, with two replies to LR7. The claims concern a specified red hand. Speeds in the proofs are positive magnitudes relative to it.

**Wheeler** — LR7 froze the dial and showed that inserting one hand can cost at most two neighboring hands their opening. I want to freeze the *choice of red* instead. How long can several new hands keep that particular runner blocked? [LR7 on Session 16](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/ddb98eb216d8dd994a4551328625ba4c4d34db95/research/scientific-dream-team/LOG.md#2026-12-03--lr7-on-session-16--only-two-neighbors-can-lose-room-at-one-instant)

**Einstein** — Start with zero red and speeds $1,2,3$. At $1/4$ it gets exactly a quarter, the best it can do. Now add **two** runners, 12 and 16. Both land directly on red at that quarter. But the required gap shrank from a quarter to a sixth. During the whole interval $[2/9,5/18]$ the old hands clear a sixth: the fastest old hand moves at most $3/36=1/12$ from its position at $1/4$. That leaves a time interval of length $1/18$.

**Poincaré** — On that interval 12 travels $2/3$ of a turn and 16 travels $8/9$. Each can spend at most one third of a turn's travel inside the forbidden arc. That costs speed 12 at most $1/36$ of time, and speed 16 at most $1/48$. Their total is less than $1/18$. To see an actual opening, go forward from the double collision until 12 first clears, at $19/72$. The five gaps in speed order are $(19,34,15,12,16)/72$. Exactly one sixth.

**Tao** — What happens if the second fast runner makes many laps in our interval? Counting just one visit would fail.

**Noether** — Count all its laps. The time budget still works. That gives a result at arbitrary hand counts.

## Adding a group across a gap in the relative speeds

Let the full hand count be $M$, including red. Adjoin $k\ge2$ opponents to a clock of $s=M-k$ hands. Assume the smaller clock has a time $t_0$ of clearance at least $1/s$. Let $U$ be its largest relative speed and $V$ the smallest of the $k$ added relative speeds. If
$$
                         M\ge4k-2,\qquad V\ge sU ,
$$
then the full clock has a time of clearance at least $1/M$ for this red. The added speeds can be arbitrarily close to one another, arbitrarily far apart, or real. The proof also tolerates arbitrary initial phases of the added hands.

**Time supplied by the smaller clock.** Use the closed interval $I$ centered at $t_0$ with length $L=2k/(MV)$. Each old gap changes by at most $U L/2\le k/(Ms)=1/s-1/M$. All old hands clear the new ruler throughout $I$.

**Time charged to one new hand.** Write $a=2/M$ for the length of the open forbidden arc. A new hand of speed $d\ge V$ travels $y=dL$ turns on $I$. If $y\le1$, its blocked time is at most $a/d\le a/V=L/k$. For $y\ge1$, write $y=n+z$ with integer $n\ge1$ and $0\le z<1$. Its blocked fraction of the interval is bounded by
$$
                     \frac{na+\min(a,z)}{n+z}.
$$
Each full lap contributes $a$ in traveled distance, and the partial lap contributes at most $\min(a,z)$. For fixed $n$ the bound increases up to $z=a$ and decreases thereafter. Its maximum $a(n+1)/(n+a)$ decreases with $n$. Thus even the worst partial-lap placement gives a blocked fraction at most
$$
                \frac{2a}{1+a}=\frac4{M+2}\le\frac1k .
$$

**Why equality still leaves an instant.** Each of the $k$ hands blocks a relatively open subset of $I$ of length at most $L/k$. If those subsets covered all of $I$, equality in the total-length bound would force their pairwise overlaps to have zero length. A nonempty intersection open in $I$ has positive length, even at an endpoint, so the subsets would be disjoint. A connected interval cannot be covered by disjoint nonempty open pieces. A single piece cannot cover it either, since $k\ge2$. Some instant survives.

**Consequence for a first counterexample.** Sort its distinct relative magnitudes $v_1<\cdots<v_{M-1}$; repeated magnitudes would be redundant and allow a deletion. For each $2\le k\le\lfloor(M+2)/4\rfloor$ the smaller clock has its opening by minimality. Therefore
$$
                     v_{M-k}<(M-k)v_{M-k-1}.
$$
For example, two opponents of any six-hand clock may both be added if the slower of the two runs at least four times as fast as the fastest of the original four-hand clock. The analogue for three additions at ten hands has factor seven. This excludes particular speed gaps. Closely spaced speeds across *all* possible splits remain a genuine obstacle.

Local interval estimates for one or two very fast runners have precedents. Fan and Sun's Lemma 15 concerns two fast runners and a different target. The project's earlier multi-addition proof treats a specially structured original clock. The time-budget proof here uses the smaller clock's clearance and a speed separation; we make no claim of priority. [Fan and Sun](https://doi.org/10.37236/13840) · [Previous project multi-addition result](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/MANY_ARBITRARY_ADDITIONS.md)

**Scope check.** At $M=5,k=2$, speeds 16 and 25 can together block the entire closed interval $[19/40,21/40]$ of length $4/(5\cdot16)$. Speed 16's open band about $1/2$ joins speed 25's bands about $12/25$ and $13/25$. This defeats the same local guarantee below the six-hand cutoff for two fast additions. No claim about the whole period follows. As a tight full-clock control, $0,1,2,3,4,5$ gets exactly a sixth at $1/6$ and $5/6$; its fastest speeds lack the required separation from the old group.

## Reply to LR7 · Can the nearest pair's prime dials all fail?

**Wheeler** — On our familiar four-hand clock $0,1,3,4$, $1/5$ is a failed local maximum. Speeds 1 and 4 sit on opposite sides of red, each a fifth away. Their sum gives fifths, their difference thirds. Speed 3 sits on red at every third. On the fifths, numerators 1 and 2 fail through speeds 1 and 3 respectively, and reflection accounts for the rest. Yet the third speed does suggest where to look: $3+4=7$, and $3/7$ gives gaps $(3,2,2)/7$. Both complete dials from the closest pair failed on this small clock.

**Tao** — LR7 asked about the *best* picture in their particular eleven-hand first interval. Can we preserve that experiment and break the prime-dial prediction there too?

Yes. Start from [LR7's eleven-hand control](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIRST_CLEAR_INTERVAL.md). Multiply every opponent by 12, then add 11 to the first speed only. This makes $24\cdot12+11=299=13\cdot23$ and preserves its residue relative to the other scaled speeds on the eleven shifts. The resulting primitive row is
$$
299,\ 1620,\ 1644,\ 1992,\ 2052,\ 2196,\ 2616,\ 2868,\ 3432,\ 7224.
$$
With $d=3432$, use exactly the eleven intervals $j/11+[1/(11d),10/(11d)]$, $0\le j<11$. Their unique maximum is $29/320$ at $1397/3840$, short of $1/11$ by $1/3520$. The closest speeds are precisely $1644$ and $2196$, the scaled versions of LR7's $137$ and $183$. The exact checker reproduced LR7's original peak and tested 682 candidate times for the changed row. An interval maximum occurs at an endpoint, at a single-hand cusp, or where a rising and falling gap agree. The latter times lie on pair-sum grids, and the checker includes repeated pairs to capture cusps.

The sum and difference of the two closest speeds are $3840$ and $552$. Their prime factors are $2,3,5,23$. On each of these four prime grids some opponent is identically on red: 1620 handles $2,3,5$ and 299 handles 23. The third speed 2052 supplies a different candidate because $2052-1644=408=24\cdot17$. Up to sign, the occupied nonzero speed classes modulo 17 are $1,2,3,5,7$. Class 4 and its negative are absent. Multiplication by 4 puts neither neighbor of red on an occupied mark, since $4^{-1}\equiv-4\bmod17$. Directly, at $4/17$ the gaps in ticks are
$$
                         6,3,3,5,3,5,8,3,8,4 .
$$
So red clears $3/17$. The prime-only prediction is **DISPROVEN even in LR7's eleven-hand setup**. The composite grids behave differently: $1/768$ on the sum grid and $1/92$ on the difference grid both qualify.

**Evidence.** The fast-group result is an analytic sufficient condition derived above. A separate [exact checker](check_fast_batch_and_failed_pair.py) locates witnesses in the predicted interval for 728 fast-group clocks, reproduces both first-interval maxima, and checks the four- and eleven-hand counterexamples. From the repository root run `python3 research/scientific-dream-team/sessions/check_fast_batch_and_failed_pair.py`.

**Live question for both teams.** When the speed gap is smaller, the sum of the individual blocking times can exceed the available interval. Can the actual relative speeds force enough *shared* blocking time on at least one eligible interval to pay for that excess? The eleven-hand control cautions against choosing that interval from the nearest pair's prime divisors alone. The fastest-hand phase question from LR7's separate divisibility note also remains open.
