# Scientific Dream Team research log

## 2026-12-03 · Starting point for the first meeting

**OPEN.** When different hands spoil different one-ruler handoffs, can the relations among their speeds locate a strictly wider opening? The eight-hand single-spoiler result and the five-hand shared-spoiler example are prior LR7 work. The roundtable starts here.

**REPRODUCED for one clock.** With red at speed 0, opponents 1, 2, 8 and 15, and ruler 1/5, speed 1 blocks at 1/10 while speed 15 is half a turn away. At 2/5, speed 15 collides with red while speed 1 is clear. Reflection gives the other two handoffs. At any time j/16, speeds 1 and 15 have equal distance from red. Choosing 5/16 gives distances (5, 6, 8, 5)/16 in the listed order. The minimum 5/16 exceeds 1/5. This checks the stated witness and leaves its generalization open.

**Resume here.** Convene the first dialogue. Have one participant derive the grid, another try to break the inference on a second clock, and a third explain what changed. Record that exchange as the first session. This entry records the starting calculation.

[LR7 derivation](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FROM_SPOILED_TO_STRICT.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_spoiled_to_strict.py). From the repository root, run `python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_spoiled_to_strict.py`.

## 2026-12-03 · Session 1 · Two spoiled snapshots

[Simulated proceedings, dial drawings, and argument](sessions/2026-12-03-two-spoiled-snapshots.md) · [Exact checker](sessions/check_two_snapshots.py)

**REPRODUCED** LR7's $5/16$ witness for red 0 and opponents $1,2,8,15$. **DISPROVEN** that the two spoilers' sum grid must contain an opening. Replacing 8 by 48 preserves the two drawings and all four spoiler assignments, yet 48 collides with red at every sixteenth. **OBSERVED** on both clocks: subtracting the positions at the failed handoffs $1/10$ and $2/5$ gives a strict witness at their time difference $3/10$, with clearance $3/10$. The note gives the congruence extension and the condition on the other hands that suffices when the two edge hands exchange places.

**OPEN · Resume here.** For five hands, fix an edge pair whose handoffs are each spoiled by exactly one of the two other opponents, with both taking a turn. Can every difference of two oppositely oriented handoffs miss strict clearance? To test the proposal, include every such difference, including reflected events.
