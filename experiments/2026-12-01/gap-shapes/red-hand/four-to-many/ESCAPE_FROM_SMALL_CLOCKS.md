# Which openings force an added hand to clear red?

We followed the same red hand through two successive additions. At each step the newcomer can wipe out either of two openings. Spoiling both of their central times forces a divisibility relation on its speed. That relation makes it move a full ruler before the original hands can close one of the openings.

There is also a limit to this explanation. Even at seven or eight original hands, with red fixed, the number of preselected connected openings needed can grow without bound as the old speeds vary. On the family demonstrating this obstruction, an alternative proof chooses how to group the speeds after seeing the newcomer.

## A seven-hand clock and its actual eight-hand successor

Start at $0,1,2,3,7,11,13$ with red at zero. Add speed 24, keep it on the clock, then add speed 45. Here $N$ counts the hands after the current addition and $d$ denotes any nonzero integer speed relative to red.

| Clock change | Two old-safe times at the new ruler | Blocking both forces | Retained hands stay clear throughout | Actual addition | Qualifying time and nearest clearance |
|---|---|---|---|---:|---|
| 7 to 8 | $1/4,1/6$ | $12\mid d$ | $[25/104,23/88]$ around $1/4$ | 24 | $49/192$, exactly $1/8$ |
| 8 to 9 | $1/5,1/9$ | $45\mid d$ | $[1/9,13/108]$ starting at $1/9$ | 45 | $46/405$, exactly $1/9$ |

At a reduced time $a/b$ with $b\le N$, each integer speed either lands exactly on red or clears by at least $1/b\ge1/N$. To spoil the time it must therefore be divisible by $b$. If it misses either divisibility condition in the table, that time already works. If it hits both, choose the indicated anchor $t_0$ in the fourth column and move to $t_0+1/(N|d|)$. The newcomer travels precisely one ruler. On the first clock the available forward room is $1/88\ge1/(8\cdot12)$, and on the second it is $1/108\ge1/(9\cdot45)$. Thus the rule works for **every nonzero integer addition** to either listed parent, even though the examples deliberately use speeds that erase both anchors.

Two connected components really are necessary for these red-zero examples. On the first half-period in time order, the six components of the first clock can individually be erased by speeds $8,6,5,4,8,5$. The eight components of the second can individually be erased by $9,6,5,9,4,4,5,9$. Reflection supplies the other half-period. The opening around either anchor is part of the original clock's safe set at the new ruler. It need not have been an opening at the older, longer ruler.

## The arithmetic that transfers

For a fixed original observer, let $D$ be the set of absolute old relative speeds. If reduced times $a/b,c/e$ are old-safe at $1/N$, with $b,e\le N$, any added integer speed blocking both is a multiple of $L=\operatorname{lcm}(b,e)$. If the old hands can move forward or backward by $1/(NL)$ from **either** time while staying clear throughout the shift, one of these openings always works. Use the available direction and shift by $1/(N|d|)$ when both times are blocked. The same test works with a single denominator.

One general example starts at the speeds $0,\ldots,N-1$ with one integer $h$ missing, $N/2\le h<N$, and red at 0. At $1/N$ and $1/h$ all old opponents clear. At $1/h$ they clear by at least $1/h$, because $h$ is the only positive multiple of $h$ below $N$. A common blocker has $\operatorname{lcm}(N,h)\mid d$. During a shift by $1/(N|d|)$ any old opponent moves at most
$$\frac{N-1}{N\operatorname{lcm}(N,h)}\le\frac1h-\frac1N,$$
since $\gcd(N,h)$ divides $N-h$. Thus the same escape formula works for all these sizes and holes for the marked endpoint. For $h=6$ the check starts with $0,1,2,3,4,5,7$ and subsequently adds 8. The anchors change from $(1/8,1/6)$ to $(1/9,1/6)$. The old project already contains the $N-2$ hole in its [modular bridge](LR7_MODULAR_BRIDGE.md).

## An exact census across the two sizes

For each size we took **every** integer clock in $[0,14]$ containing 0, and made every original hand red in turn. Translation puts any integer lineup of span at most 14 in this form. Reflections and dilations were counted as separate physical clocks when they gave different normalized speed sets. Subtract the red speed and take absolute values. Two opponents with equal absolute differences impose the same constraint, and we keep the physical hand count in the ruler.

We used the same tests on both transitions. First try the single- and two-denominator rule above, using every reduced numerator on the first half-period for denominators $2$ through $N$. Next compute the exact minimum number of connected old-safe components whenever one or two suffice. The tests count different properties. A component can protect red even when the simple denominator test misses it.

| Transition | Old clocks | Original red choices | One anchor proves escape | Two anchors first prove escape | Anchor rule misses | One component suffices | Exactly two components needed |
|---|---:|---:|---:|---:|---:|---:|---:|
| 7 to 8 | 3,003 | 21,021 | 14,919 | 2,434 | 3,668 | 15,075 | 5,946 |
| 8 to 9 | 3,432 | 27,456 | 22,382 | 1,930 | 3,144 | 22,560 | 4,896 |

For a closed positive-width component $[a,b]$, a speed $d>0$ cannot erase it once $d(b-a)\ge2/N$. Below that threshold it erases the component exactly when both endpoint phases lie strictly in the same forbidden band about one whole lap. We test every component, and then every pair as needed, keeping endpoint equality. A collection of isolated rational times alone has a common-multiple blocker. Reflection preserves the erasing speeds for every component, including one crossing the middle of the period. A second test verifies that the chosen windows are old-safe and checks every residual speed by intersection with its closed safe bands. Thus the census covers additions of either sign with no speed ceiling.

The [compressed CSV](escape_openings.csv.gz) has one row per original observer. It gives the clock, red, the selected times and allowed shift when available, the forced speed multiple, and a covering menu for every row. [Run the census](escape_transfer.py) with `python3 escape_transfer.py --csv openings.csv`. It uses [component extraction and direct verification](escape_components.py) and the existing [exact endpoint sweep](lap_equations.py).

## Why no preset number of connected openings works for every clock

Fix the final size $N=8$ or $9$ and any positive integer $K$. Take the original speeds
$$0,1,\ldots,N-3,M,\qquad M\ge N(2N)^K,$$
with red at 0. There are $N-1$ hands. Each connected old-safe opening has width at most $(1-2/N)/M<1/M$, since the speed-$M$ hand itself can stay clear for only that long on one lap.

Choose **any** $K$ such openings, with midpoints $t_1,\ldots,t_K$. Divide the unit cube in $K$ coordinates into $(2N)^K$ boxes, each of side $1/(2N)$. Among the $(2N)^K+1$ points with coordinates $jt_i$ modulo one, starting at $j=0$, two lie in the same box. Subtracting their indices gives an integer $1\le d\le(2N)^K$ with $\|dt_i\|<1/(2N)$ for every midpoint. Across a half-opening this speed moves less than $d/(2M)\le1/(2N)$. Hence speed $-d$ stays strictly inside one ruler throughout **every one of the selected openings**. It is distinct from every nonnegative original speed. Translating all speeds gives an example with all speeds nonnegative if desired.

So for every proposed bound $K$, a clock of the same fixed size defeats it. The clock depends on $K$, and the added speed can depend on the selected openings. The quantifier order matters. The eight- and nine-runner theorems still guarantee a surviving moment elsewhere. The earlier [single-opening obstruction](TIGHT_CLOCK_INSERTIONS.md) is the one-dimensional version of this argument.

For $K=2$ we also verified explicit **three-opening** certificates. In the table each listed numerator interval is divided by the common denominator. The lower bound above proves three is the minimum.

| Final size | Old speeds | Common denominator | Three old-safe windows |
|---|---|---:|---|
| 8 | $0,1,2,3,4,5,2048$ | 16,384 | $[2049,2055], [2273,2279], [2761,2767]$ |
| 9 | $0,1,2,3,4,5,6,2916$ | 26,244 | $[2917,2924], [3043,3050], [11332,11339]$ |

## A short rule for the same clocks with arbitrarily many fragments

Keep the consecutive speeds $C=\{0,\ldots,N-3\}$ together, and treat $M$ and the entrant's absolute speed $d$ as the two remaining constraints. For red zero, $N\ge5$ and $M\ge N^2(N-3)/(N-4)$, the following two cases give a witness on the entire family above.

* If $d\le M/(N-1)$, consider $C$ and $d$ first at radius $1/(N-1)$. If $N-1$ does not divide $d$, take $1/(N-1)$. Otherwise move forward by $1/((N-1)d)$, which puts $d$ exactly one ruler away and keeps all speeds in $C$ clear (the time is at most $1/(N-2)$). Let $B=\max(N-3,d)$. At the final radius $1/N$, an interval of width $2/[N(N-1)B]$ centered on this witness stays safe for $C$ and $d$, since no phase moves faster than $B$. The large old hand travels at least $2/N$ across this interval as $M\ge(N-1)B$, so it must clear somewhere.
* If $d>M/(N-1)$, the consecutive speeds are safe on $[1/N,(N-1)/(N(N-3))]$, of width $W=2/[N(N-3)]$. A speed $s$ blocks at most $(2/N)(W+1/s)$ units of time there, by splitting the interval into full periods and one remainder. Together $M,d$ block less than $4W/N+2/M\le W$. Some time survives.

This proof changes which hand is inserted last according to the entrant's speed. It explains the entire example family with two cases even when many individually vulnerable openings would have to be listed in the original ordering.

## Scope and relation to the solved sizes

For each *specified* integer smaller clock at these two sizes one can obtain a finite menu for an original observer. The smaller theorem supplies a point with clearance $1/(N-1)$, hence a positive-width interval at $1/N$ by continuity. One such interval handles all sufficiently fast integer entrants. For each of the finitely many slower magnitudes, the solved enlarged clock supplies a qualifying point in some old-safe component. Repeated old magnitudes already clear on every old-safe component. The lower bound above explains why the number of components can depend on the old speeds.

The fixed-window counts concern integer relative speeds. A nonintegral entrant on an integer original clock can be handled for an original red by integer time shifts of one old-safe instant. Some integer $k$ gives $\|kd\|\ge1/3$: for $0<\|d\|<1/3$ take $k=\lceil1/(3\|d\|)\rceil$, otherwise take 1. At least one of $t,t+k$ avoids the forbidden arc of length $2/N<1/3$. These later copies can lie outside a prespecified list of actual time intervals. The census studies original observers, and the published theorems establish loneliness for the newcomer as well.

Rosenfeld's eight-runner proof uses the reciprocal-time divisibility test in Lemma 4 and bounds on possible counterexamples. Trakulthongchai refines the computational search with a sieve to prove nine and ten runners. The fast-runner perturbation already appears in Kravitz, Proposition 8.1. The comparison here records how these ingredients interact on individual original clocks, and where a fixed collection of connected openings necessarily fails. [Rosenfeld, eight runners](https://arxiv.org/abs/2509.14111) · [Trakulthongchai, nine and ten runners](https://doi.org/10.37236/14972) · [Kravitz, fast-runner perturbation](https://arxiv.org/abs/1912.06034)
