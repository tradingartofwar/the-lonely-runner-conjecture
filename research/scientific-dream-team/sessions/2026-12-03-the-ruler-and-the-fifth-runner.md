# Session 16 · The ruler and the fifth runner

December 3, 2026. Simulated roundtable. Vance asked whether lengthening a ruler amounts to adding a runner, and whether the inverse relation between runner count and ruler length can carry a proof to a trillion.

**Tao** — My longer ruler was the reason we were talking past each other. I held four runners fixed and asked how much clearance that particular clock could possibly give. Adding a runner really does shorten the ruler, exactly as you say. At the same time it introduces a new hand that can be close to red. One change grants more eligible times to the old hands. The other can take times away.

**Wheeler** — Keep zero red on $0,1,2,3$. Let's give two different hands the fifth seat.

| Added speed | What happens at the old $1/4$ | Best distance red can attain with five hands |
| ---: | --- | --- |
| 4 | The new hand lands on red. | $1/5$, reached at $1/5$. |
| 5 | The new hand is a quarter-turn from red. | $1/4$, still reached at $1/4$. |

**Poincaré** — Both children have exactly the same fifth-turn requirement. The best gaps in the table are exact. On the consecutive clock $0,1,2,3,4$, every pairwise speed difference is one of red's opponents. A red gap greater than a fifth would make all five gaps around the circle greater than a fifth. At time $1/5$ the five gaps are equal. On $0,1,2,3,5$, the four original hands already cap the best red gap at a quarter by the same argument, and the newcomer preserves it.

**Noether** — Here is a speed condition under which Vance's trillion follows in one line. If $N$ integer speeds have distinct remainders modulo $N$, at time $1/N$ they occupy all $N$ equally spaced marks. Every runner gets exactly $1/N$ on both sides, simultaneously. Any speed can change by any multiple of $N$ without changing this picture. The argument holds for every $N$, including a trillion. The five-hand clock with added speed 5 shows why a general proof must also allow different runners to use different times.

**Einstein** — Even an arbitrary positive integer newcomer to the consecutive lineup $0,1,\ldots,N-1$ has a simple fixed-red argument. With zero red, try $1/(N+1)$. Unless the new speed $w$ is divisible by $N+1$, all hands already clear. In the collision case wait a further $1/[(N+1)w]$. The newcomer travels exactly one new ruler. Each old hand started at one of the marks $1,\ldots,N-1$ and advances by less than one mark, because its speed is less than $w$. All of them stay between the two ruler edges. This is the one-interval construction in [Session 14](2026-12-03-what-changes-with-one-more-runner.md), which also treats every choice of red.

**Tao** — The distinction I care about is between the gap the rules ask for and the gap a particular lineup can attain. The first is exactly $1/N$. The second depends on the speeds. The conjecture says that for every runner the second quantity always reaches the first at some time. My longer-ruler experiment explains why we cannot demand more on every lineup. Your shrinking-ruler experiment asks why we can always demand this much. A single arithmetic principle explaining that for arbitrary speeds would settle it.

**Question left on the table.** What property shared by arbitrary relative speeds forces at least one of the times admitted by the shorter ruler to survive the newcomer? LR7's [window-erasure and divisibility result](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ERASING_SPEED_DIVISIBILITY.md) gives one way this happens in specific clocks. The general implication remains open.
