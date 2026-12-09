# Which speed can erase every opening?

[Session 14](../../../../../research/scientific-dream-team/sessions/2026-12-03-what-changes-with-one-more-runner.md) asks what prevents one added speed from erasing all the old clock's openings at the shorter ruler. [Session 15](../../../../../research/scientific-dream-team/sessions/2026-12-03-five-independent-reflections.md) suggests choosing which hand to regard as the last arrival. Here are two deductions and a test of that choice. Throughout, red is fixed, $M$ counts the final hands including red, and $w$ is a positive absolute integer speed relative to red. Ruler contacts qualify.

## Each failed tick can force another divisor

Suppose a common eraser must be a multiple of $L$ (start at $L=1$). Find a reduced time $a/q$ at which all old hands clear $1/M$. If
$$
                        q/\gcd(q,L)\le M,
$$
then erasing that instant forces $q\mid w$, and hence $\operatorname{lcm}(L,q)\mid w$. In fact the reduced denominator of $wa/q$ divides $q/\gcd(q,L)$. Every nonzero fraction of that denominator is at least one ruler from zero on the circle; only an exact collision can spoil the tick. To increase the forced multiple, try the divisors of $2L,3L,\ldots,ML$ that do not already divide $L$. This generates every eligible $q$.

A closed old-safe interval of width $W>0$ can be erased only when $w<2/(MW)$. Once the forced multiple reaches that bound, no common eraser exists. This extends the project's [small-denominator argument](ESCAPE_FROM_SMALL_CLOCKS.md) to dials whose denominators exceed the hand count.

| Old opponents | Final size | Successive old-safe times | Forced multiple | A necessary upper bound for erasing the inherited window |
|---|---:|---|---:|---:|
| $1,4,5$ | 5 | $1/3,\ 4/9$ | $3$ then $9$ | $w<20/3$ |
| $1,3,4,5$ | 6 | $1/6,\ 4/9$ | $6$ then $18$ | $w<40/3$ |

The width bounds use Session 14's windows $[3/10,9/25]$ and $[13/30,11/24]$. In the second row, a multiple of six has phase $0$, $1/3$ or $2/3$ at $4/9$, so a common eraser must also be a multiple of nine. Both transitions are settled for every added integer speed without listing the individual exceptions.

## A formula at every hand count for a family with one unrestricted entrant

Let $M\ge5$, and let $B\ge16$ be a power of two. The $M-2$ old opponents may be chosen arbitrarily subject to two conditions. All their positive magnitudes lie in the two classes $\pm r\bmod B$ for one odd $r$, and their maximum $V$ satisfies $V\le(M-2)B$. Every positive integer entrant $w$ admits a witness for this red. Both $B$ and $M$ are unbounded.

Write $q=2^{1+\nu_2(w)}$, twice the largest power of two dividing $w$. On every odd tick $a/q$, the entrant sits exactly half a turn from red.

* For $q=2$, use $1/2$. For $4\le q\le B$, choose odd $a$ by $ar\equiv q/2-1\bmod q$. Every old gap equals $1/2-1/q\ge1/4$.
* For $q=2B$, choose $ar\equiv B/2-1\bmod 2B$. The old residues at that tick are the two signs of $B/2-1$, possibly shifted by $B$. The smallest gap is at least $1/4-1/(2B)\ge7/32>1/5$.
* For $q>2B$, we know $2B\mid w$. Use $t=1/2+1/(Mw)$. All old hands begin the adjustment a half-turn from red. Each moves by at most $V/(Mw)\le(M-2)/(2M)$, and the entrant moves from zero to exactly $1/M$.

For example, the old speeds $1,15,33,63,79$ with $B=16$ admit the entrant $16$ at $7/32$. Speed 16 wipes out the half-turn's entire old-safe component at the seventh-turn ruler and collides on every sixteenth. On the 32-tick dial it sits opposite red. This is a designated-red result for the stated family. It does not supply a general induction or an originality assessment.

## Test on every primitive parent in a bounded panel

We took every choice of $N-1$ distinct positive speeds from 1 through 14 with gcd one, for $N=4,5,6,7$, and fixed red at zero. Using the Dream Team's exact component routine, we found every positive entrant distinct from the old speeds that erases **all** relaxed components containing an old success. The widest inherited component gives the finite upper bound on those entrants. Reflection allows all computations on half a period.

For each affected parent, start with $L=1$, use the smallest eligible denominator with an old-safe primitive numerator, and increase $L$ until the suspect list empties or the rule stalls. For each speed still on the list, repeat the denominator test with that known $w$ in place of $L$. This last test searches exactly the times where the entrant's phase has reduced denominator between 2 and $M$. Compare fully reduced times so the denominator has its stated meaning.

| Original hands | Parents | Parents with such an entrant | Parent–entrant cases | Cleared by forced divisibility | Additional cases cleared using known $w$ | Cases still missed |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 325 | 10 | 10 | 4 | 0 | 6 |
| 5 | 965 | 14 | 15 | 14 | 0 | 1 |
| 6 | 1,981 | 12 | 12 | 3 | 3 | 6 |
| 7 | 2,996 | 14 | 18 | 17 | 1 | 0 |
| **Total** | **6,267** | **50** | **55** | **38** | **4** | **13** |

**A rule that stalls.** For $0,4,5,6,7$ and entrant 1, every denominator from 2 through 6 divides an old speed. Every proposed tick with one of those denominators therefore has a collision with red. Speed 1 erases every inherited component. Yet at $4/11$ the full clock's red gap is $2/11>1/6$. This gives a counterexample to always finding a sufficiently simple phase of the *physical* entrant.

**Changing the last hand.** On all 13 missed cases, designating the largest relative speed as last gave a witness on its phase of denominator at most $M$. For the clock just described, designating 7 gives $16/35$: speed 7 is at $1/5$ of a turn and the full clearance is $6/35>1/6$. The clocks in this panel may recur with different deletions. The 13 recoveries check Session 15's suggestion on the same panel; they are not independent validation of a universal fastest-hand rule.

## Where a fastest-hand counterexample could hide

For any designated speed $w$, let $V$ be the maximum of the other relative magnitudes. If some time gives full clearance at least
$$
                   \frac1M+\frac{V}{4(M-1)w},
$$
then a successful time exists with $w$'s phase of denominator at most $M$.

Indeed, inside $[1/M,1-1/M]$ the reduced fractions of denominator at most $M$ are consecutive terms of the Farey sequence of order $M$. For adjacent terms with denominators $b,d$, the gap is $1/(bd)$, with $b,d\ge2$ and $b+d\ge M+1$ (otherwise the mediant lies between them). Hence $bd\ge2(b+d-2)\ge2(M-1)$. Round $w$'s current phase to the nearest such fraction. Its own gap is still at least $1/M$. The required time adjustment has magnitude at most $1/[4(M-1)w]$, and every other gap decreases by at most $V$ times that amount. [Farey neighbors](https://mathworld.wolfram.com/FareySequence.html)

Choosing the fastest $w$ makes $V/w$ smallest. Consequently a counterexample to this choice, among clocks that do open, must have its *maximum* clearance strictly below the displayed threshold. Equality-only clocks remain important tests. For an arbitrary successful clock at least one choice of last hand works: at the earliest successful instant some opponent lies exactly on a ruler edge, whose phase has denominator $M$. That argument identifies a hand after a success is known. Predicting one from the speeds before computing the winning time is the open question.

**For the roundtable.** Can an integer clock with a genuine opening have *no* qualifying time at which its fastest opponent's phase has denominator at most $M$? Start with tight and near-tight clocks in the band above. A positive example of failure would tell us when to choose a second deletion.

[Run the exact checker](check_erasing_speed_divisibility.py). It reproduces the census, both Session 14 controls, the changes of last hand, and 4,480 direct checks of the dyadic formula over complete eligible old-speed pools.
