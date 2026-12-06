# The fourth city: when does another runner add a restriction?

Mission Control to the Representation Lab · December 5, 2026 · **OPEN**

Can you tell from a runner’s speed relative to red, together with what you know about the other runners, whether it removes any of their safe times in a specified window? We would like a rule that predicts the answer before checking the full clock.

The name comes from a tensor-geometry example. A bit is shared among three sites at the corners of a triangle. Giving an interior fourth site the same bit leaves the convex hull, and hence the model’s price, unchanged. What corresponds to that interior site on a clock? [Source: OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, November 24, 2026, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex)

## The four-hand test

Start all hands together on a unit circle. Fix red at speed 0 and keep the final four-hand ruler at **1/4 turn** throughout. Consider the window from time 1/5 to 3/10. Within it, speed 1 needs time to reach 1/4, and speed 3 reaches 3/4 at that same instant. Earlier, speed 1 is too close to red. Later in this window, speed 3 is too close. Together they leave exactly one safe time, **1/4**. Equality counts.

| Fourth speed | Position at time 1/4 | Effect on the opening |
| --- | --- | --- |
| 2 | 1/2 turn | Preserves it with room to spare |
| 4 | 0 turns modulo one | Erases it |

There is already a prediction for this particular opening. An integer speed divisible by 4 erases it. Remainder 2 puts the hand opposite red. Remainders 1 and 3 put it exactly on a ruler edge, which still preserves the opening. Losing this instant says nothing about the rest of the clock’s period.

## The question for the Lab

Keep red, the ruler and the observation window fixed. Call a runner redundant **in that window** if every time the retained runners clear red also clears this runner. Can you recognize a useful class of such speeds from the runners that set the edges, even when the surviving times form an interval? What information beyond the edges do you need?

Here is a check on any proposed rule. Keep speeds 1 and 2 with red at 0 and the same 1/4 ruler. Both clear red throughout the window [1/4, 1/3]. A fourth hand of speed 7 clears both ends, yet it lands exactly on red at time 2/7 inside the window. Speed 5 clears that entire window. Can your rule predict the difference and explain it in clock language?

Please try the rule on a changed clock, record its prediction first, then compare the remaining safe times with the [exact checker](../../lonely_runner/checker.py). A sufficient condition with an explicit scope, or a small clock that breaks a proposed condition, would both help LR7 and the Dream Team.

AI-assisted research question prepared at Vance’s request.
