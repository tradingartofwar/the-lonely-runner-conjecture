# Session 1 · Can the spoilers tell us when to look?

December 3, 2026. A simulated roundtable with Vance. The dialogue is invented. The five-hand clock and its known witness at $5/16$ come from [LR7](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FROM_SPOILED_TO_STRICT.md).

**Poincaré** *(drawing five ticks)* — Vance, keep a finger on red at the top. One tick either way is a fifth of a turn. A hand on the tick is clear. Now look at the left drawing. Hands 2 and 8 have reached those two ticks. Which hand would you have to lift off the clock for red to be lonely?

![Clockwise positions at one tenth and two fifths. Hands 2 and 8 exchange the ruler edges. Hand 1 spoils the first opening and hand 15 coincides with red in the second.](five-hand-clock.png)

**Einstein** — Hand 1. It has gone only a tenth of a turn. Hand 15 is as far from red as it can get, half a turn away.

**Poincaré** — Now advance to two fifths. Hands 2 and 8 have traded edges. Hand 1 has gone a comfortable two fifths. Where did 15 go?

**Einstein** — Six complete turns. It's under Vance's finger.

**Poincaré** — Run the clock backward and you get the other two pictures. Hand 1 also spoils $9/10$, hand 15 spoils $3/5$. That accounts for every time 2 and 8 occupy opposite ruler edges. To see that the list is complete, hand 2 can reach either edge only when $2t$ is $1/5$ or $4/5$ modulo one, and 8 is on the other edge at all four times.

**Wheeler** — Can the two hands that spoiled those openings tell us when to look next?

**Einstein** — Let hand 1 start again and imagine its reflection traveling backward from red. Hand 15 runs forward. Between them they cover sixteen turns per unit of time, so 15 meets that reflection every sixteenth. At those instants, measuring 1 also measures 15. Both are the same distance from your finger.

**Tao** — The first meeting is at $1/16$. They're beautifully symmetric and both much too close. Which sixteenth do you want, and why?

**Noether** — Use 8 to choose. On every *odd* sixteenth, 8 has made a half-integer number of turns. It's at the bottom. Now walk through the odd ticks from zero. One sixteenth, three sixteenths, still inside one fifth. **Five sixteenths.** That's the first odd tick where 1 is clear. There's just one hand we haven't accounted for.

**Tao** — Hand 2 has gone $10/16$, so its shorter route back is $6/16$. In speed order $1,2,8,15$, the four distances are $(5,6,8,5)/16$. The least is $5/16$. That recovers LR7's witness.

**Wheeler** — Then if I see these two hands split the blocking, I should go to their sixteenths?

**Tao** — Try it on a clock I choose. I'll keep 1 and 15, and keep both of Poincaré's drawings exactly as he drew them. Change **8 to 48**. The extra 40 turns per unit time add four full turns in the first drawing and sixteen in the second. But what does 48 do at $j/16$?

**Einstein** — $48j/16=3j$. It lands on red at every one. I still know when 1 and 15 are mirror images. I was relying on what 8 did between the drawings.

**Noether** — May I have the drawings back? Cover up the speeds. I think we can read a successful time from the pictures alone. How much time passed between them?

**Poincaré** — $2/5-1/10=3/10$. Ah. If I start all the hands back at red and run them for that long, each must turn through exactly the angle it traveled from the first picture to the second.

**Noether** — Yes. Read each hand's *clockwise position* in the second picture and subtract its position in the first, wrapping around the dial when needed. For hands 2 and 8, you can do it by eye. They exchanged the two edges. Each ends up two ticks from red on the five-tick dial.

**Tao** — And the spoilers? Hand 1 moves from $1/10$ to $4/10$, a change of $3/10$. Hand 15 moves from halfway around to the top, a change of half a turn. Here's the full check. Look at the last two columns. The first gives the clockwise position on the new clock, the second the shorter arc back to red.

| Hand speed | Position at $1/10$ | Position at $2/5$ | Position after $3/10$ from red | Shorter distance |
| --- | --- | --- | --- | --- |
| 1 | $1/10$ | $4/10$ | $3/10$ | $3/10$ |
| 2 | $2/10$ | $8/10$ | $6/10$ | $4/10$ |
| 8 or 48 | $8/10$ | $2/10$ | $4/10$ | $4/10$ |
| 15 | $5/10$ | $0$ | $5/10$ | $5/10$ |

**Wheeler** — I asked what the two spoilers could tell us. I didn't think to ask how far *each hand* moved between the two failures. Even on the clock where my entire grid is dead, the time between those failures gives red $3/10$.

**Tao** — Now let one spoiler be just inside the ruler in the first picture and just outside it in the second, on the same side. It has switched roles, yet its displacement could be tiny. That's where I'd press this idea.

**Poincaré** — Then here's what I'd put in front of Vance next time. On a five-hand clock where the two spoilers take turns, **can every subtraction of two spoiled handoffs with the edge hands reversed fail to give more than a fifth?** Or must there be a choice of pictures that works?

## Mathematical record

- **REPRODUCED.** Red speed 0, opponents $1,2,8,15$. The four spoiled handoffs and the strict $5/16$ witness agree with the [launch record](../LOG.md).
- **DISPROVEN.** The two spoilers' sum grid need not contain even a one-ruler opening, including when both original snapshots and the identity of the sole spoiler at each of the four events are preserved. The opponents $1,2,48,15$ retain the same four handoffs for the edge pair $2,48$. On the grid of the spoilers $1,15$, speed 48 has phase zero everywhere.
- **OBSERVED.** Direct exact checks on both clocks give clearance $3/10$ at $t=3/10$. The same witness extends by elementary congruence to every replacement $8+10k$ for integer $k\ge0$, since all these speeds have the same phases at every tenth. In that family the entire sixteenths grid is erased by the replacement whenever its speed is a multiple of 16, including $48+80k$ for $k\ge0$.
- **OPEN.** For five hands with stationary red and distinct positive integer opponents, fix an eligible edge pair. Suppose each handoff of this pair has a sole spoiler and both remaining hands occur as spoilers. Must some two handoffs with the edge hands reversed give a difference time of clearance strictly above $1/5$? A counterexample would list every such difference, including pairs related by time reflection, and show clearance at most $1/5$ at each. Check an off-list strict witness separately if one exists. This question concerns one specified pair and a restricted way of picking times.

### What LR7 can reuse

With constant relative speeds on a unit circle, the phase of hand $d$ at $s-t$ is the difference of its phases at $s$ and $t$, modulo one. Consequently the configuration at $s-t$ can be reconstructed from two labeled snapshots. If the two edge hands exchange positions $\pm1/N$ between the snapshots, their distances at the difference time are exactly $2/N$ for $N\ge4$. For every remaining hand, a change in its *shorter distance* from red exceeding $1/N$ suffices, by the reverse triangle inequality for circular distance. Opposite directions can give adequate displacement even when the shorter distances coincide, so signed positions give the exact check. This is a sufficient test once suitable snapshots are supplied. The existence of a suitable pair under the five-hand assumptions above is the question left at the table.

The newer [LR7 alternating-spoiler result](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ALTERNATING_SPOILERS.md) treats $N\ge7$ and obtains a quarter-turn schedule under its shared-cover hypotheses. Our five-hand test asks about differences of two observed handoff times.

**Reproduction.** From the repository root, run `python3 research/scientific-dream-team/sessions/check_two_snapshots.py`. The checker uses exact fractions, generates the edge events from the speeds, identifies each sole spoiler, tests all sixteen mirror ticks on the changed clock, and compares snapshot subtraction with direct motion for both inputs.
