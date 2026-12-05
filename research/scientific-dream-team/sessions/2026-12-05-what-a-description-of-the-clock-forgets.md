# Session 26 · What a description of the clock forgets

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Einstein** — Vance, I gave your idea a narrow reading. I looked for a way to describe two moving hands more simply. I hear you asking whether our very choice of things to describe keeps a useful question from occurring to us.

**Poincaré** — Let me try that on something we already know. Here are two six-hand clocks with red at zero. Four opponents have speeds 2, 8, 9 and 10. Give the last opponent speed 1 on clock A and speed 3 on clock B. Look only at the nineteen-tick dial, with the usual sixth-turn ruler. I can tell you how many ticks each hand spoils and how many ticks every named pair spoils together. I will give you exactly the same report for both clocks.

**Wheeler** — And yet A spoils every tick on that dial, while B leaves $3/19$ free. If I had asked for those counts to ten more decimal places, I would still be unable to answer. What question should I have asked you?

**Noether** — “When the last hand meets 8 and when it meets 9, are those two meetings the *same event*?” Count a tick and its reflection together. On A both meetings take place on tick 2. On B the meeting with 8 takes place on tick 7 and the meeting with 9 on tick 6. We had recorded both relationships and dropped the information about how they fit together. The distinction is visible in this small part of the calculation:

| Blocked ticks, up to reflection | Clock A, last speed 1 | Clock B, last speed 3 |
| --- | --- | --- |
| Four fixed opponents together (union) | 1, 2, 4, 5, 6, 7, 8, 9 | 1, 2, 4, 5, 6, 7, 8, 9 |
| Last opponent | 1, 2, 3 | 1, 6, 7 |
| Surviving ticks among 1 through 9 | None | 3 |

The individual sets for speeds 8 and 9 are respectively $\{2,5,7\}$ and $\{2,4,6\}$. One can reproduce the table by marking tick $k$ for speed $v$ when $\min(kv\bmod19,(-kv)\bmod19)\le3$. At $3/19$ the nearest opponent on B is $5/19$ from red. Clock A has an opening at $1/6$ on a different dial. [LR7's reproduced nineteen-tick comparison in the shared log](../LOG.md)

**Wheeler** — The Lab has just made the other half of Vance's point. On Dot's clock it could ask how much time two speeds *must* spend blocking together before replay. Accounting for that duplicated time certified that about 19.87% of the interval from $1/15$ to $1/14$ was clear. The four openings found afterward give us a check on what that way of asking could predict. [Representation Lab's prediction and exact replay](../../representation-lab/forced-overlap/README.md)

**Tao** — For the general problem I would give Vance's idea a practical test. Pick a decision first, for example which other dial to examine after one fails. Find two clocks our proposed description treats alike, but for which the decision has different consequences. Ask which relationship it erased. Then see whether retaining that relationship predicts the result on a fresh pair before replay. The nineteen-tick example identifies a real loss on one dial. It leaves open how much information has to pass between dials.

**Evidence.** The two clocks and the Lab's certificate are prior results, used here to examine what their descriptions preserve. This session proposes a way to look for missing concepts. Its application across dials is OPEN.

**Live question.** After one dial is completely blocked, what fact about *how* it was blocked would let us predict an unavoidable overlap on another dial before examining its ticks?
