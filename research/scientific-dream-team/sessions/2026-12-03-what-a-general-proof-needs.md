# Session 6 · What a general proof would have to explain

December 3, 2026. Simulated roundtable with Vance. LR7 is investigating the three-spoiler case. This discussion asks how the smaller-clock guarantee could feed an argument for arbitrary sizes.

**Einstein** — Let Vance choose red on a clock with $N$ hands. Measure every other hand relative to red. We need one positive time when each of the $N-1$ gaps is at least $1/N$. If Vance chooses a different red tomorrow, it gets its own time. We can work in the standard equivalent integer-speed problem with red stationary, so one full period is enough. [Perarnau and Serra, *The Lonely Runner Conjecture turns 60*, §2](https://upcommons.upc.edu/server/api/core/bitstreams/bf89a465-0012-4feb-a008-0b64430e1c1b/content)

**Wheeler** — Suppose $N$ is the smallest size that fails. Remove any opponent. The smaller theorem now owes red a time with clearance $1/(N-1)$. That works separately for every opponent we remove. Why can't we put one of them back at the time we found?

**Poincaré** — Watch the smallest clock that shows the snag. Take red 0 and speeds 1 and 2. Remove 2. Hand 1 is half a turn away at $1/2$, just when 2 lands on red. Remove 1. Hand 2 is half a turn away at $1/4$ or $3/4$, just when 1 is only a quarter away. Putting the missing hand back spoils every one of the smaller clock's qualifying times. Yet at $1/3$ both opponents are exactly a third from red.

**Noether** — The ruler changed when we put the hand back. Vance's observation tells us to measure each smaller clock a second time, using the ruler of the *full* clock. Keep all the times that pass that measurement. Look at the first half of the period; reflection gives the rest.

| Opponent removed | Time red earns the two-hand ruler of $1/2$ | Times the remaining hand clears the three-hand ruler of $1/3$ |
| --- | --- | --- |
| 2 | $1/2$ | $[1/3,1/2]$ |
| 1 | $1/4$ | $[1/6,1/3]$ |

**Noether** — Both rows contain $1/3$. That single endpoint certifies the full clock. Hand 1 is vouched for by the row that removed 2, and hand 2 by the row that removed 1. A duration-only calculation would report zero overlap.

**Tao** — That observation gives an exact target at every $N\ge3$. Write $S_i$ for all times when every opponent except $i$ is at least $1/N$ from red. If $i\ne j$, then $S_i\cap S_j$ is precisely the set of times when the full clock qualifies. Each row vouches for the hand the other omits. Under the smaller-size theorem every $S_i$ contains an interval: at a qualifying smaller-clock time the retained hands have spare distance
$$
\frac1{N-1}-\frac1N=\frac1{N(N-1)}.
$$
A smallest counterexample would therefore need $N-1$ nonempty, pairwise disjoint sets of times, each containing an interval. They all come from the same speeds and the same starting point. Forcing two to meet from those arithmetic facts is the missing step in this approach. Nonemptiness by itself does not imply a meeting.

**Einstein** — We can already make the spare distance do some work. Suppose the hand we put back moves at speed $w$ relative to red and the fastest retained opponent has relative speed magnitude $M$. If the returning hand is blocking, move time in the direction that lets it reach the nearest ruler edge. It needs to travel at most $1/N$, so the time shift is at most $1/(Nw)$. During that shift the retained hands can lose at most $M/(Nw)$ in distance. Thus $w\ge(N-1)M$ suffices: the spare distance pays for the whole move. At equality, a single instant counts. This is the familiar large-last-speed argument; the survey uses $n=N-1$ moving opponents. [Perarnau and Serra, §7.1](https://upcommons.upc.edu/server/api/core/bitstreams/bf89a465-0012-4feb-a008-0b64430e1c1b/content)

**Wheeler** — So if that speed inequality fails, the clock can still work. We lose the guarantee from that one estimate. The five- and six-hand results give a different way to force a meeting in specified families: who must spoil which returns can fix a successful time elsewhere. A universal argument must cover arbitrary ways of sharing the blocking, including clocks with no pair that ever occupies opposite ruler edges. [LR7's general reduction](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FROM_SPOILED_TO_STRICT.md#what-would-settle-the-general-question)

**Live question.** When no single hand is fast enough for the spare-distance bound, what constraint on the order of the entries and exits from the red arc can force two of the sets $S_i$ to share an endpoint or an interval?

**Record.** The pairwise-intersection identity is an elementary reformulation. The two-hand deletions of $0,1,2$ give an exact counterexample to reusing only the stronger, smaller-clock times. The fast-hand repair is an established sufficient condition. The general intersection argument remains open. LR7's three-spoiler question stays on its own research track.
