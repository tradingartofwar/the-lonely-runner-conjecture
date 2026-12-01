# Which opening outlasts the other?

An opening has two ends in time. Raising the required clearance moves each end by an amount set by the runner standing there. The wider opening can disappear first. On a fresh eight-runner example we could choose the decisive clearance before we knew the best time.

![Exact durations of the two competing openings as the required clearance rises](two-openings.svg)

The observer is stationary. The moving speeds are 1, 15, 47, 74, 81, 158 and 159. At the initial clearance $62/239$, only two core lap patterns have positive duration. Other patterns can at most touch that level. We identify a lap pattern with its reflection under $t\mapsto1-t$.

| Opening at $62/239$ | Time width (fraction of a period) | Runners at left / right edge | Last qualifying clearance | First attaining time |
|---|---:|---:|---:|---:|
| Wider | $363/937358$ | 74 / 159 | $65/233$ | $67/233$ |
| Narrower | $539/2001386$ | 158 / 159 | $89/317$ | $139/317$ |

The first two numeric columns were available for the forecast. The wider opening starts about 44% wider. If the clearance increases by $h$, its time width falls by $h(1/74+1/159)$ while the same edges remain in control. The narrower opening loses only $h(1/158+1/159)$. The two edge meetings predict the heights in the fourth column. At the smaller height, $65/233$, the wider opening is down to a point. The narrower one still has width $22/975571$. That certifies which opening wins without finding its best time. A full-period check then recovered $139/317$ and its reflection $178/317$. Speeds 158 and 159 flank the observer at positions $89/317$ and $228/317$ then. Every other opponent is at least $124/317$ away. In this example the same runners set the edges all the way to collapse in both intervals. The straight lines in the picture follow exactly from their slopes and the verified endpoint contacts.

## The one-step rule

For a positive full lap interval $[a,b]$ at clearance $d$, let $u$ determine the left edge and $w$ the right. These two constraints alone put an upper bound on its highest attainable clearance:

$$D=d+\frac{b-a}{1/u+1/w}.$$

Indeed the interval must fit between $a+(h-d)/u$ and $b-(h-d)/w$ at height $h$. A third runner can shrink that interval further. Use the smaller of $D$ and the original core pattern's ceiling. If the new runner occupies multiple laps within a core pattern, take the largest bound across its positive-width intervals. Isolated contacts at $d$ cannot survive any increase. With two competing patterns, try the smaller of their bounds. Exactly one pattern with positive width certifies a unique winner. If every surviving interval is a point, their owners give the complete set of winners. If all disappear at the proposed level, abstain. Closed intervals preserve equality throughout.

In the development example, add speed 63 to (1,34,57,72,96,100). At $19/73$ the widths were $1/10950$ and $1/5256$. Speeds 100 and 63 cap the first at $43/163$. The other interval has positive width at that cap and eventually reaches $4/15$ at $37/135$, with speeds 63 and 72 flanking the observer. The outcome was already known when the rule was designed.

## Two panels, frozen before exact checks

From 43 eligible fresh cores we selected ordinary first draws and two-opening cases using only the starting geometry. Both panels have 40 different cores internally. They share 37 cores and two entire races. Core maxima are 121–160; the observer is zero throughout. The ordinary panel includes insertions with any number of initial rivals. The challenge panel selects the first qualifying insertion per core with exactly two positive-width patterns. Rank numbers in the ledgers are zero-based indices in descending unedited core height.

| Prespecified rule on the 40 two-opening challenges | Complete winning sets correct | Incorrect | Abstained |
|---|---:|---:|---:|
| Choose the initially widest interval | 35 | 2 | 3 |
| One trial halfway to the higher original core ceiling | 14 | 0 | 26 |
| One trial at the smaller of the two capped edge bounds | 40 | 0 | 0 |

Two of the 40 winners were exact ties, with distinct lap patterns attaining the same peak at distinct times. In the ordinary panel the starting-height rule alone certified 37/40, including 30 races where only isolated contacts survived. The edge step resolved both ordinary races with two positive rivals, bringing the combined total to 39/40. The remaining ordinary race had three positive-width patterns, outside the frozen second step. The exact peak there was $17/49$, at $20/49$ and its reflection. Both panels compare *which openings win*. They do not measure how quickly a program finds a lonely instant.

After scoring we varied the bounds while keeping the one-step policy fixed. The smaller original core ceiling alone certified 15/40 challenges. The bare two-edge bounds certified 39/40. Combining them gave the frozen 40/40. The one case that needed the core ceiling was challenge 20. In 11 of the 82 individual positive intervals, across 10 of the 40 races, an intervening constraint lowered the actual peak below even the capped edge bound. A correct decision about the winning opening does not require that both predicted collapse heights be attained. [Bound comparison](bounds-compared.csv) · [Exact interval peaks](checked-edges.csv)

## A direct attempt to break the rule

After the first scoring, we froze a separate stress search on cores with maxima 161–200. Among the 33,753 insertions actually visited on 160 cores, 1,332 left two positive-width core patterns. In five cases the one-step trial jumped above *both* peaks. We kept the first such case per core and stopped scanning additions on that core. We found five of the six examples sought before exhausting the core budget. These are counts for the visited sequence. [Stress protocol](STRESS-FREEZE.md) · [Pre-check calls](stress-predictions.csv) · [Full-period results](stress-checked.csv)

For each surviving interval we now ask which runner most violates its assigned lap margins at the time its two original edges would meet. Keep that runner as a third constraint. With its assigned lap $k_v$ fixed, the signed margins are $vt-k_v$ and $k_v+1-vt$. Thus even a time outside the assigned lap gives a meaningful violation. For a set of retained runners the exact ceiling for those constraints is the minimum of $[v(k_z+1)-z k_v]/(v+z)$ over their ordered pairs, including pairs with the same speed. This follows by requiring each lower endpoint to stay below every upper endpoint. The additional computation uses this formula on at most three runners per interval and keeps the original core cap. We recorded its forecasts before the independent exact checks. It settled all five selected abstentions, including one tie.

For the tie, add 153 to (1,12,54,141,180,189). In two different openings, speeds 153 and 180 determine the initial edges. The capped two-edge trial at $20/67$ leaves no feasible instant. At the two uncapped projected edge meetings, $103/333$ and $119/333$, speed 12 is the strongest conflicting runner. Adding its constraint lowers both bounds to $16/55$. This time both openings survive at isolated instants. The independent clock found $17/55$, $59/165$, and their reflections. At $17/55$ speeds 153 and 12 sit on opposite sides at distance $16/55$. At $59/165$ they have exchanged sides at distance $48/165=16/55$.

## Evidence and return point

The projection of the safe region along the velocity direction is established in the [Lonely Runner projection paper](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/linearly-exponential-checking-is-enough-for-the-lonely-runner-conjecture-and-some-of-its-variants/A51A991DE89B8C9C2E2FF13FBD4501DA). The per-lap bounds reuse the repository's [projected-label checker](../../../stopping-test/ranked.py). The contribution here is the tested decision about which clearance to try next and the trace back to specific runners. These finite panels concern the specified observer and integer speeds. The 40/40 first-panel result and 5/5 stress repair are bounded observations. The interval certificates themselves follow from the inequalities above.

Reproduce in this directory with `python forecast_edges.py`, `python verify_edges.py`, `python challenge_edges.py`, `python verify_stress.py`, `python compare_bounds.py` and `python figure.py`. The time-domain scorer evaluates all possible denominators of a global peak from opposite slopes or a single antipode, then recovers every attaining time by full-period closed interval intersection. It also recomputes each proposed decision directly in time coordinates. The verifier separately restricts the candidate clocks to the forecast intervals to check individual local maxima. [First freeze](FREEZE.md) · [First calls](predictions.csv) · [Edge evidence](edges.csv) · [Full-period answers](checked.csv) · [Stress edge evidence](stress-edges.csv)

**Next question.** When three or more openings survive, can we dismiss all but the eventual winners by tightening only the bounds that still matter? Start with the bookmarked three-opening ordinary race (1,97,114,116,126,143) plus 178. Freeze a rule using the second-highest upper bound and the most violated runner. Compare it with the existing exact per-pattern solver and count all runner constraints inspected, including selection overhead, on unseen multi-opening races. The earlier [reserve-pattern study](../README.md) and the 17-runner work remain separate return points.
