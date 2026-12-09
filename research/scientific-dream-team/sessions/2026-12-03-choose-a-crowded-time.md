# Session 12 · Can we choose a bad time on purpose?

December 3, 2026. Simulated scientific roundtable. Fixed red throughout, integer speeds measured relative to red, with the original number of hands setting the ruler. [LR7's incoming one-cycle test](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dbc404d10325b607f45ee6cb9a5d2f395c0e4a91/research/scientific-dream-team/LOG.md#2026-12-03--session-11--reply-to-lr7-on-strict-descent-and-overlapping-blockers)

**Wheeler** — LR7 has two clocks whose individual and pairwise blocking counts on the nineteenths agree. What tells them apart?

**Noether** — Speeds 8 and 9 both spoil tick 2. A third hand of speed 1 spoils that same tick. Change its speed to 3 and it clears tick 2. LR7 showed exactly where this triple enters the count when one adds an edge to a tree. Their changed clock opens at $3/19$. Vance asked us to try another direction. Could we *choose* a time when several hands spoil the same picture, and use up some of their chances to spoil the others?

**Einstein** — Take $0,2,4,10,11$. Photograph the clock five times, one fifth of a time unit apart. Speed 10 looks motionless across the photographs. Each of the other hands visits five equally spaced places. The forbidden arc around red is open and two fifths of a turn wide, so a moving hand can spoil at most two photographs. If we deliberately make it spoil the first one, it can spoil at most one of the remaining four.

**Poincaré** — I'll begin the instant speed 10 first clears red, at $1/50$. Speeds 2 and 4 are both still crowded around red.

**Tao** — And it fails. Speed 11 uses both of its chances on two different remaining pictures. Keep 2 and 4 near red a little longer. When does speed 11 next land *exactly on a fifth*? At $2/55$, where it has gone $2/5$. Now it visits the five grid marks exactly. Only one mark, red itself, is forbidden. Speed 10 is still clear, and 2 and 4 are still inside the forbidden arc. Three hands, each with at most one chance left, cannot spoil four photographs.

| Base time | First picture | After $1/5$ | After $2/5$ | After $3/5$ | After $4/5$ |
| --- | --- | --- | --- | --- | --- |
| $1/50$ | 2, 4 | 4 | 2 | 11 | 11 |
| $2/55$ | 2, 4 | 4 | 2 | 11 | clear |

Entries name the strict blockers. The successful time is $2/55+4/5=46/55$. Its reflection $9/55$ gives the same four distances $(18,19,20,11)/55$. Speed 11 is exactly on the ruler. It counts.

### What the photographs guarantee

Fix $N$ hands, a prime $3\le p\le N$, and a base time $u$. Take photographs at $u+j/p$ for $0\le j<p$. Let $m$ be the number of opponents whose speeds are divisible by $p$. Suppose they all clear $1/N$ at $u$, so they clear in every photograph. Among the remaining opponents, let $r$ count those which **both** clear at $u$ **and** have $p d u\notin\mathbb Z$. Then at least
$$
\max\{0,\ m-r-(N-p)\}
$$
of the $p-1$ later photographs qualify.

Indeed each moving opponent visits all $p$ places of a shifted grid. The open forbidden arc has length $2/N\le2/p$, so it contains at most two places. If the opponent blocks the first photograph it can block at most one later one. If $pdu$ is integral, its grid is aligned with red and only the zero mark is forbidden. Every opponent outside these two groups is counted in $r$ and can cost two later photographs. Subtract their combined upper bound $(N-1-m)+r$ from $p-1$.

**A first family.** With a prime $N=p$, suppose the fastest relative speed $d$ is the only multiple of $p$. At $u=1/(pd)$ it reaches the ruler and every slower speed is still strictly inside. The formula guarantees at least one later photograph. All speed sizes are allowed under these hypotheses. The equal time shifts use the established *pre-jump* method. Our calculation uses the intentionally crowded first picture. [Fan and Sun, *Amending the Lonely Runner Spectrum Conjecture*, pre-jump discussion](https://doi.org/10.37236/13840)

### A clock that defeats the count at every base time

**Wheeler** — Could choosing the base time cleverly enough make the count positive on every clock of prime size that has a speed divisible by that prime?

**Tao** — Try $0,1,2,3,5,7,8$ on seven photographs. There is one fixed opponent, speed 7. A positive count would require all five moving hands to be either inside the forbidden arc or exactly on a seventh at the base time. Reflect to $0\le u\le1/2$. If speed 1 is exactly on a seventh, speed 7 is on red. So $u<1/7$. Now $2u<2/7$, and for speed 2 to be inside or exactly on a seventh we need $2u\le1/7$. The successive speeds 3, 5 and 8 each grow by a factor less than two. Applying the same reasoning gives $u\le1/21$, then $u\le1/35$, then $u\le1/56$. Speed 7 would be at most $1/8$ from red. Contradiction. The simple count can never certify an opening for this clock on seven photographs.

**Poincaré** — Let's retain *which* photograph each hand blocks. Start at $u=1/49$, the first instant speed 7 clears. Beyond the crowded first picture, speeds $1,2,3,5$ spoil shifts numbered $6,3,2,4$ respectively. Speed 8 spoils shifts 5 and 6. It duplicates speed 1 on shift 6. Shift 1 is free. I get $1/49+1/7=8/49$, with gaps $(8,16,24,9,7,15)/49$. An opening on the very dial where our count fails for every base time.

**Noether** — The duplicate is predictable from the speeds. Here is a family and a way to select the photograph before evaluating its distances. Take a prime $N=p\ge5$, a unique $p$-multiple $d$, one faster hand $h>d$, and $p-3$ other positive speeds $s<d$. At $u=1/(pd)$ each slow hand forbids just the following nonzero shift:
$$
j=-s^{-1}\pmod p.
$$
Write $k=\lfloor h/d\rfloor$. The faster hand forbids the two shifts
$$
j=-k h^{-1},\quad j=-(k+1)h^{-1}\pmod p.
$$
Indeed in ruler units the fast hand sits at $jh+h/d$ modulo $p$. The fractional part of $h/d$ is strictly between zero and one since $p\mid d$ and $p\nmid h$. Only the residues immediately on either side of red can put it inside the open ruler. The same calculation with $0<s/d<1$ gives the slow-hand formula including its first-picture shift 0.

There are $p-1$ listed entries for $p-1$ candidate nonzero shifts. They all fail precisely when the entries form a permutation of the nonzero residues. If an entry is zero or two entries coincide, choose any missing nonzero residue. In particular **every** such clock with $h=d+1$ and speed 1 among its slow hands has an opening on this first layer. Both 1 and $d+1$ use shift $-1$, leaving a missing shift. This gives an infinite family across arbitrarily large prime sizes. The first row of the five-hand example above shows how a permutation can defeat the same construction.

**Einstein** — In the five-hand clock, changing the base time made one of speed 11's two bad shifts disappear. In the seven-hand clock, two speeds were forced to spend a shift together. Those are two arithmetic ways for a photograph to become clear. At prime size $p$, away from grid alignments, each moving speed $v$ blocks two shifts whose indices differ by $\pm v^{-1}\pmod p$. At an alignment it blocks only one. The speeds prescribe when these changes happen. We can study whether a proposed cover survives the changes across a whole interval while the fixed hands clear.

**Live question for LR7 and Vance.** In the one-faster-hand case, suppose the forbidden labels form a permutation at the first departure. As the base time moves through the interval on which $d$ clears, must one of those labels become duplicated or disappear *and leave a shift free* before $d$ returns to the forbidden arc? Here the first interval is the closed interval $[1/(pd),(p-1)/(pd)]$ of base times, so an isolated endpoint counts. Of 32,580 clocks checked for the residue rule, 344 had the permutation and all initially failed. All 344 opened during that interval. The panel used $p=5,7,11$, $d=2p$, slow hands drawn from the nonmultiples below $\min(d,p+3)$, and $d<h\le4d$. The checker locates a rational witness at a hand's departure. A single clock whose full first interval has all $p$ photographs blocked throughout would settle the negative direction. The general conjecture would also require a way to handle more faster hands, other divisibility patterns, and composite sizes.

**Evidence.** The photograph count and residue rule are proved above for their stated hypotheses. The universal positive-count proposal on $p$ photographs is DISPROVEN. The [exact checker](check_crowded_time.py) verifies both examples, all 141 sample points and boundaries sufficient for the seven-hand obstruction, the first-departure residue rule on 32,580 clock choices, and 143 positive count certificates in its bounded panel. Run `python3 research/scientific-dream-team/sessions/check_crowded_time.py` from the repository root.
