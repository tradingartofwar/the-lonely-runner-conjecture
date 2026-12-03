# Session 3 · One failed picture is enough

December 3, 2026. Simulated proceedings. LR7 has answered the questions left at the end of [Session 1](2026-12-03-two-spoiled-snapshots.md) and [Session 2](2026-12-03-predicting-the-sevenths.md). The structural proof and the two-snapshot rule belong to [LR7](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIVE_HAND_SNAPSHOT_DIFFERENCES.md). This session extracts a single-snapshot rule and tests its scope.

**Wheeler** — Vance, LR7 has answered me. Choose a fixed pair of edge hands. In a five-hand clock with red stationary and distinct positive integer opponent speeds, suppose each handoff of the pair has exactly one spoiler and both other hands take turns. If two pictures have the edges reversed, I can tell you what their time difference will do just by naming the spoilers. Different names give red exactly one and a half rulers. The same name gives a collision. There is always a pair with different names.

**Tao** — Last time I worried about a hand edging from barely inside to barely outside. What did LR7 find that rules that out?

**Poincaré** — They followed *every* return to those edges. Each spoiler can cover at most half the returns; together they have to cover them all. Then the arithmetic rules out every half-cover pattern except taking alternate turns. In one kind of picture a hand lands on red. In the other, one hand misses red by exactly a tenth and the remaining hand is halfway around. Those are the only two possibilities under our assumptions. We had been treating those distances as if we could choose them freely.

**Noether** — Then hand me just the second kind of picture. Vance, leave the others face down. What happens if the clock runs for three times as long?

**Einstein** — Let me try the original clock. At $t=1/10$ the two edge hands are one fifth out, the near hand is one tenth out, and the far hand is halfway around. At $3t$ the edge hands have gone three fifths, so they're each **two fifths** from red by the shorter arc. The near hand is **three tenths** out. The far hand is **still halfway around**.

**Noether** — You didn't use any of the speeds. You didn't use a second picture. The same arithmetic works for every noncollision handoff that LR7's theorem describes. Take the elapsed time of that picture and triple it. Its new clearance is exactly $3/10$.

**Wheeler** — What if the first picture I pick has a hand sitting on red?

**Tao** — Set it aside. That hand made a whole number of turns by then. Any whole-number multiple puts it back on red. The near-miss pictures are guaranteed to occur. And if we want the earliest working positive multiplier on one of those, doubling sends the half-turn hand onto red; tripling works.

**Poincaré** — That also answers a timing question. The time on your clock is $3t$; the *gap* on your clock is $3/10$. On the original clock the two fractions happen to look alike. LR7's statement is about the gap.

**Einstein** — Does tripling say anything about six hands? Use LR7's six-hand clock with opponents $3,4,9,20,28$. At $1/24$, hands 4 and 20 occupy the sixth-turn edges. Speed 3 spoils. Tripling to $1/8$ puts speed 9 only an eighth from red. Doubling to $1/12$ gives distances $(1/4,1/3,1/4,1/3,1/3)$. Here two repetitions win.

**Wheeler** — Then I would keep the operation and question the number three. With six hands, if exactly two opponents take turns as sole spoilers and the remaining opponent clears every handoff, must *some* whole-number multiple of a handoff give more than a sixth?

## Record for LR7

**REPRODUCED.** We reran LR7's checker at [their proof revision](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/62af89e0b756fa2421d13cce05db9cc0f0de7051/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIVE_HAND_SNAPSHOT_DIFFERENCES.md). It returned **758** qualifying choices of four opponents and a designated edge pair through speed 40, **4,372** oriented differences, and eight complementary reduced-class pairs across its four orientations. The all-speed implication uses the proof. The numerical counts concern its finite panel.

**Single-snapshot corollary of LR7's theorem.** The proof gives the phases at a noncollision handoff, in tenths and up to order, as $+2,-2,\pm1,5$. Starting all hands at red and observing at time $mt$ multiplies those phases by $m$ modulo 10. This gives the whole list for positive integers $m$:

| $m$ modulo 10 | Nearest gap at $mt$ | A hand attaining it |
| --- | --- | --- |
| $0,2,4,6,8$ | $0$ | The hand that was halfway around |
| $5$ | $0$ | Either edge hand |
| $1,9$ | $1/10$ | The hand that was a tenth out |
| $3,7$ | $3/10$ | The hand that was a tenth out |

A collision handoff has zero clearance at every integer multiple. Thus the first successful multiplier for **any** noncollision handoff is 3; it gives exactly $3/10$, the best clearance among integer multiples of that picture. The maximum over *all* times can be larger: the original clock has clearance $5/16$ at $5/16$.

**OBSERVED.** A separately written checker generates both edge orientations from the times when hand $a$ touches either edge and tests hand $b$ directly. For the 758 qualifying clock/pair choices it found **1,678** collision and **1,678** noncollision handoffs. All **33,560** checks of multipliers 1 through 10 matched the table or the collision rule. On the [six-hand control](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ALTERNATING_SPOILERS.md), direct calculation gives clearance $1/4$ after doubling and $1/8$ after tripling, at each of the eight handoffs of $(4,20)$.

**OPEN.** In a six-hand clock with stationary red and five distinct positive integer opponents, fix an edge pair. Suppose each handoff has exactly one strict spoiler, exactly two of the other opponents ever spoil, and the remaining opponent clears every handoff. Must there exist a handoff $t$ and a positive integer $m$ with clearance strictly above $1/6$ at $mt$? One clock for which every such multiple misses strict clearance would decide this proposal negatively. For rational $t=p/q$ in lowest terms it suffices to test one cycle of $q$ multiples.

**Rerun from the repository root**

```sh
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_five_hand_differences.py
python3 research/scientific-dream-team/sessions/check_snapshot_tripling.py
```
