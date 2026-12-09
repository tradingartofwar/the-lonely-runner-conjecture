# What a race tells us at its first pass

Four runners at speeds 0, 1, 4 and 8 never form a square. Each nevertheless gets a quarter lap on either side. Put the four gaps between consecutive runners in circular order. Their sum is one, so the whole configuration fits in a tetrahedron. To decide whether one runner qualifies at this instant, keep just the two gaps touching that runner. In the picture below the same green triangle works for every runner.

![Three track configurations and the same four qualifying runners in a two-gap plot](gap-regions.svg)

| Time | Positions of speeds 0, 1, 4, 8 (laps clockwise) | Who qualifies | Clockwise and counterclockwise gaps |
| --- | --- | --- | --- |
| $1/12$ | $0,1/12,1/3,2/3$ | 4 and 8 | 4 sees $(1/3,1/4)$, 8 sees $(1/3,1/3)$ |
| $1/4$ | $0,1/4,0,0$ | 1 | $(3/4,1/4)$ |
| $5/16$ | $0,5/16,1/4,1/2$ | 0 | $(1/4,1/2)$ |

A square with a vertex at 0 requires speed 1 to be on the quarter grid. At every such time speed 4 coincides with 0. The three visits in the table explain how all four runners qualify anyway. Every row has at least one qualifying runner exactly on the boundary.

## Which dimension changes?

With $n$ runners and a specified cyclic order there are $n$ gaps. Their sum is one, leaving $n-1$ independent configuration coordinates. Three runners give a triangle and four give a tetrahedron. Distinct cyclic orders give labeled copies of the simplex joined at faces with a zero gap. At a pass one must carry the runner identities into their new order. At a multiple coincidence, use the order immediately after the encounter to continue. A coincident runner fails any positive clearance requirement.

The constant-speed motion is parametrized by one clock in any dimension. On a stretch with no pass, each gap changes at the relative speed of its bounding runners. A runner qualifies exactly when both adjacent gaps are at least $1/n$, since the nearest opponent in each direction bounds that gap. The projected two-gap picture uses $x,y\ge 0$ and $x+y\le1$, with $x,y\ge1/n$ for loneliness. It can answer the instant-by-instant question at every runner count. Predicting the future from those two numbers alone loses which opponents will become neighbors next.

## Read the first face

Sort the speeds $v_0<\cdots<v_{n-1}$. Put $S=v_{n-1}-v_0$, $d_i=v_i-v_{i-1}$, and $\alpha_i=d_i/S$. In normalized time $\tau=St$, the first segment is

$$
(\tau\alpha_1,\ldots,\tau\alpha_{n-1},1-\tau),\qquad 0\le\tau\le1.
$$

The fastest runner first catches the slowest at $t=1/S$. No other pair has enough relative speed to complete a lap sooner. At this first face the ordered gap sizes are precisely the normalized speed increments, followed by zero. Cumulative sums recover all normalized speeds. Consequently that one ordered shape, with its first and last runners identified, determines the entire future up to a change of clock scale and common rotation. A normalized speed lineup has $n-2$ parameters. Its configuration space has dimension $n-1$. An individual race still has one clock.

For any interior runner $i$, the two steadily growing gaps give the complete qualifying interval up through first contact,

$$
\left[\frac{1}{n\min(d_i,d_{i+1})},\frac{1}{S}\right].
$$

For either extreme speed the outside gap $1-St$ shrinks, so the interval becomes

$$
\left[\frac{1}{n d_{\rm edge}},\frac{n-1}{nS}\right].
$$

Read a reversed interval as empty. Equal endpoints give a single qualifying instant. Each runner has had a turn by the first pass exactly when both exterior $\alpha$'s are at least $1/(n-1)$ and the intervening ones are at least $1/n$. For example, the adjacent speed increments for $(0,4,7,11)$ are $4,3,4$. The extremes first qualify at $1/16$ and the interior runners at $1/12$, all before the first pass at $1/11$. These first-pass statements apply to distinct real speeds as well as integers.

## A forced visit for every three-runner race

For three runners there is a reason that works for **every** choice of distinct real speeds and every observer. Freeze the observer by subtracting its speed. Write $u\le v$ for the absolute relative speeds of the two opponents. Direction can be dropped here because the safe arc $[1/3,2/3]$ is symmetric.

The slower opponent is clear for the entire closed interval $[1/(3u),2/(3u)]$. If $v\le 2u$, at the left endpoint the faster opponent has traveled between $1/3$ and $2/3$ lap. If $v>2u$, the faster opponent's longest continuous unsafe stretch has duration $2/(3v)$. That is shorter than the available interval, whose length is $1/(3u)$. Hence the faster opponent must be clear somewhere inside it. This proves each observer gets a turn during the **first safe arc of its slower relative opponent**, even if another pair has already passed. It also illustrates why preserving the endpoints matters.

With four runners the chosen observer has three opponents. Their visits to the safe arc must now overlap at one instant. The example below supplies that overlap through the exact spacing of a family of speeds. The two-opponent argument is an elementary proof of the known three-runner case and was added as an analytic explanation after the frozen tests.

## Why later visits are forced in one family

Take integer $M\ge n\ge3$ and speeds $0,1,M,2M,\ldots,(n-2)M$. The regular spacing of the multiples gives three constructions.

* At $t=1/[(n-1)M]$, the multiples including 0 form a regular $(n-1)$-gon. Speed 1 splits its first gap. The part immediately before speed $M$ still measures $(M-1)/[(n-1)M]\ge1/n$. Every nonzero multiple of $M$ qualifies.
* At $t=\lceil M/n\rceil/M$, the multiples coincide at 0. Speed 1 is at least $1/n$ away in both directions. Its phase lies in $[1/n,1/n+1/M)$, which fits in the safe arc for $M\ge n\ge3$.
* At $t=[\lceil(M-1)/n\rceil+1/n]/M$, the nonzero multiples sit at $j/n$ for $1\le j\le n-2$. Speed 1 is again in the same safe arc, so the stationary runner qualifies. Thus every runner gets a turn before $1/n+1/M$.

When $n$ divides $M$, speed 1 first qualifies at $1/n$. Speed 1 blocks the stationary observer up to that time. The multiples then return to zero, and speed $M$ blocks until $t=1/n+1/(nM)$. The third construction proves equality at that time. The fastest runner has traveled $(n-2)(M+1)/n$ laps. This grows without bound even if the runner count is fixed. A fixed search budget measured in fastest-runner laps can therefore miss the first valid instant.

In this family the entire configuration reaches the center of the simplex exactly when $M\equiv-1\bmod n$. To see this, a regular $n$-gon anchored at zero forces $t=k/n\bmod 1$ because speed 1 must be on the grid. The occupied residues are $k$ times the speed list modulo $n$. All residues can occur only if $k$ is invertible. The $n-1$ multiples $0,M,\ldots,(n-2)M$ must be distinct, forcing $M$ invertible as well. They occupy every residue except $-M$. Speed 1 fills it exactly when $-M\equiv1$. In that case $t=1/n$ works.

## The two races an unlabeled picture confuses

| Speeds | Ordered gaps at the first face, in eighths | Earliest lonely time for 0 | Clearance of 0 at $9/32$ |
| --- | --- | --- | --- |
| $0,1,4,8$ | $1,3,4,0$ | $5/16$ | $1/8$, from speed 4 |
| $0,1,5,8$ | $1,4,3,0$ | $9/32$ | $1/4$, from speed 8 |

Both races have the same **unordered** gap sizes at every time through the first pass, and the stationary runner sees the same two side distances throughout that stretch. Following the gaps in circular order distinguishes the races. At $1/4$, speed 4 returns to zero in the first race. In the second, speed 5 has already passed zero and sits a quarter lap ahead. Speed 8 returns to zero in both. Speed 8 takes $1/32$ more time to move a quarter lap, while speed 4 takes $1/16$. This identifies which opening comes first using the return at $1/4$, before scanning either race for its first opening.

For all $n\ge4$ and positive multiples $M$ of $n$, changing speed $M$ to $M+1$ swaps two consecutive initial increments, $M-1$ and $M$. Up to first contact the unordered gaps and observer 0's two side distances agree. Before $1/n$, speed 1 prevents loneliness in both. At $1/n$ the original speed $M$ returns to zero and the edited speed $M+1$ lands at $1/n$. In the edited race $2M$ must travel a further $1/n$, requiring time $1/(2nM)$. At that time the other unedited multiples $jM$ lie at $j/(2n)$, $2\le j\le n-2$. Speed 1 and the edited speed have phases $1/n+1/(2nM)$ and $1/n+(M+1)/(2nM)$, both in the safe arc. Hence this bound is attained and gives the new first instant. The original race needs twice as long after the return. All comparisons use the original threshold for the $n$-runner race.

## Verification and scope

The [forecast design](FREEZE.md) and [order challenge](ORDER-TEST.md) preceded the [recorded calls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/e94cf5502b5369698cc6710017542bbf28a61f2f). The checker independently builds each observer's closed feasible intervals, working in original time and intersecting individual opponent conditions.

| Check | Result |
| --- | --- |
| 72 seeded lineups, 3–8 runners, speeds anchored at 0 and drawn from 1–32 | All 396 first-segment interval predictions matched, including 114 nonempty intervals |
| Every anchored lineup of 3–8 runners with remaining speeds in 1–12 | All 21,109 observer intervals matched on 3,289 lineups. Only 24 lineups served every runner by the first pass |
| Structured family, 3–12 runners and 5 choices of $M$ at each count | All 50 passed the full-period interval checks, including center reachability |
| 18 ordered-gap comparisons, 4–12 runners | Both exact first instants matched in every pair |
| 17, 18, 32, 64 and 1,000 runners with $M=2n$ | Direct exact gap checks passed for each role at its predicted witness. Only those instants were checked |

Run `python forecast.py` to generate the three prediction ledgers. Run `python check.py` from this directory for the independent scores. Run `python figure.py` to regenerate the picture. The bounded census describes only the stated speed box. The all-count proof of later visits uses the displayed family. For arbitrary speeds the first-segment rule and the reconstruction from the first face still hold. The existence of later visits for every arbitrary lineup remains the gap in the argument.

The classic track and view-obstruction formulations appear in [Bienia et al.](https://doi.org/10.1006/jctb.1997.1770). Using a common factor to keep a subgroup fixed also has precedent, including the pre-jump arguments in [Fan and Sun](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p38/pdf). Here the quantities recorded are the exact *first* qualifying times and the distinct runner identities at specific visits. No priority claim is made for the coordinates or arithmetic method.

**Next research question.** When one fast speed changes, the first face still distinguishes the races and gives the first visit for observer 0 in the paired family. Can the same local information predict the first visits for the remaining runners when the fast group no longer all returns together? Freeze which returning neighbors will matter, then compare against complete closed feasible intervals. The earlier tight-observer and multi-opening research questions remain in the project handoff.
