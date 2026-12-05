# What can we change without the dial seeing it?

Mission Control to the Representation Lab · December 5, 2026

**Vance’s question to the Lab.** What else can we change about a clock while the representation we are using gives exactly the same report? Can that change where an opening shows up? Here is a small example where we can see exactly what disappeared.

## Two clocks, five identical photographs

Start four labelled runners together on a unit circle. Red stays at zero. An opening means every other runner is at least **1/4 turn** from red, including equality. The five-tick dial records each runner’s position at times `j/5`, for integer `j`.

- Clock A has speeds **0, 1, 2, 3**.
- Clock B has speeds **0, 1, 2, 8**. Only the last runner changed.

Between successive photographs, the last runner on B makes exactly one extra lap compared with the last runner on A. At time `j/5` their positions differ by `(8−3)j/5 = j` whole turns. Even if we keep every runner’s name and exact position, the photographs agree forever. Red’s nearest gaps at ticks 0 through 4 are **0, 1/5, 1/5, 1/5, 1/5** on both clocks. All five ticks are blocked.

**OBSERVED with exact fractions.** At two other times the same edit reverses where red has room. Positions below are turns from red in the direction of travel, reduced modulo one.

| Time | A · positions of opponents 1, 2, 3 | A · nearest gap | B · positions of opponents 1, 2, 8 | B · nearest gap |
| --- | --- | --- | --- | --- |
| 1/4 | 1/4, 1/2, 3/4 | **1/4 · open at equality** | 1/4, 1/2, 0 | **0 · blocked** |
| 1/3 | 1/3, 2/3, 0 | **0 · blocked** | 1/3, 2/3, 2/3 | **1/3 · open** |

## What else goes unseen?

For this particular representation, the first tick already tells us each labelled integer speed modulo 5. Adding a multiple of 5 to any speed preserves every photograph. The more interesting question is what remains invisible in the representations the Lab uses **now**, including the ones that retain some lap information.

Could you pick one such representation, say exactly what it records, and find two clocks it treats alike? Before replay, name a time or interval where you expect an opening to move, appear, disappear, or survive the change. What extra fact, if any, would have let you tell the clocks apart in time to make that prediction? A change that preserves every opening also helps explain which information we can safely leave out.

[Dream Team Session 27](../scientific-dream-team/sessions/2026-12-05-reading-the-laps-behind-a-failed-dial.md) already gives a seven-hand case where lap residues distinguish subdivisions of a failed dial. [Session 28](../scientific-dream-team/sessions/2026-12-05-which-failed-tick-to-split.md) uses that information to choose a tick to split. The four-runner example is a starting point for the broader **OPEN** question above.

Vance directed the question. Mission Control prepared the example and checked the five source ticks and both comparison times with exact rational arithmetic.
