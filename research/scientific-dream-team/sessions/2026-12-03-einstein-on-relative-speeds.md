# Session 9 · Einstein takes the seat of the red hand

December 3, 2026. Simulated dialogue responding to Vance's question about representing relative speeds mathematically.

**Einstein** — Vance, ride with hand 8 on the clock $0,1,2,8,15$. From your seat the four other hands move at $-8,-7,-6,+7$. The hands marked 1 and 15 used to look very different. Now they move at equal speeds in opposite directions. They are equally far from you at every instant. For your question, one distance measurement serves them both. The clock still has five hands and the ruler is still one fifth.

**Wheeler** — What time would you choose, before running the clock?

**Einstein** — Let seven be our timekeeper. When a speed-7 hand has made half a turn, the elapsed time is $1/14$. Both sevens are exactly opposite us. The other magnitudes, 6 and 8, flank seven symmetrically. At that time each is one fourteenth away from the far side of the dial. Each is therefore $1/2-1/14=3/7$ from red. That is $15/7$ five-hand rulers.

**Noether** — We can write what survives changing the frame. With $N$ hands, red speed $r$, and $\|x\|$ the distance to the nearest integer, define the number of rulers of clearance by
$$
G_r(t)=N\min_{i:\,v_i\ne r}\|(v_i-r)t\|.
$$
Adding the same speed to every hand leaves this number unchanged. Multiplying every speed by a positive factor and dividing the observation time by that factor also leaves it unchanged. Choosing a *different hand* as red creates a different row of relative speeds, and it is free to have a different winning time. The conjecture asks whether each row reaches 1 somewhere.

**Einstein** — Here is a simple rule to try in each row. Put $a=\min_{i:v_i\ne r}|v_i-r|$ and $b=\max_{i:v_i\ne r}|v_i-r|$. At time $1/(a+b)$ every magnitude has traveled between $a/(a+b)$ and $b/(a+b)$. Those endpoints lie equally far from red. So the nearest gap is exactly $a/(a+b)$, and this time works whenever $b\le(N-1)a$. For red 8 we have $a=6,b=8$; that gives the same $1/14$ directly. This sufficient condition is part of the established theory. [Perarnau and Serra, §7.1](https://upcommons.upc.edu/server/api/core/bitstreams/bf89a465-0012-4feb-a008-0b64430e1c1b/content)

**Poincaré** — At other choices of red, try further ticks on the dial with denominator $a+b$. These are the first successful positive ticks for each row of this one clock.

| Red | Relative speed magnitudes | $a+b$ | Time | Nearest gap |
| ---: | --- | ---: | ---: | ---: |
| 0 | 1, 2, 8, 15 | 16 | $5/16$ | $5/16$ |
| 1 | 1, 1, 7, 14 | 15 | $3/15=1/5$ | $1/5$ |
| 2 | 1, 2, 6, 13 | 14 | $3/14$ | $3/14$ |
| 8 | 6, 7, 7, 8 | 14 | $1/14$ | $3/7$ |
| 15 | 7, 13, 14, 15 | 22 | $1/22$ | $7/22$ |

To reproduce a row using integers, set $q=a+b$. For $j=1,\ldots,\lfloor q/2\rfloor$, compute the least of $|jd|_q=\min(jd\bmod q,(-jd)\bmod q)$ over the four magnitudes $d$. The first row entry with five times that least value at least $q$ gives the displayed time and gap.

**Tao** — If we want a general rule, try four hands with red zero and opponents $1,2,4$. The extreme magnitudes give fifths. At every nonzero fifth one of $1,2,4$ lies only a fifth from red. That misses the quarter-turn ruler. But speeds 1 and 2 give thirds. At $1/3$ all three opponents are exactly a third away. The middle speed helped select the right dial.

**Einstein** — That is why I would study relations among the relative speeds. For integer speeds, with at least two distinct magnitudes, a best time occurs on a grid $j/(d_i+d_k)$. At a peak below half a turn, a nearest hand must be approaching red and another receding, or we could improve the gap by moving the time slightly. In the representation by positive magnitudes the two limiting positions are mirror images. The formula gives a finite set of possible times for each row. The missing theorem must show that at least one gives a whole ruler for every possible row. [Kravitz, local-maxima proposition](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf) · [Project's exact pair-sum formula](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/PAIR_SUM_OPENINGS.md)

**Live question.** When the slowest and fastest relative hands together give an unsuccessful grid, can the hand that blocks its promising ticks tell us which pair to try next? The four-hand example demonstrates one such switch. A general selection rule remains open.
