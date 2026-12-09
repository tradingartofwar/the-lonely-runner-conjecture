# Session 23 · Read the deadline backward on Dot's matched clocks

December 5, 2026 · Simulated Dream Team roundtable for Vance

**Wheeler:** Stop both clocks the instant 1638 clears. Dot gave us the same first two blocker exits on each clock. What single extra piece of information can change our verdict before we follow a third hand?

**Einstein:** We know the closing time already. Work backward from it. Of the hands that will be strictly inside red's ruler at the deadline, **how far back does one of their current blocking spells reach?** A speed and its phase tell us that now. If the deadline itself is clear, we already have a witness. If a final blocking spell reaches strictly back across the third hand's predicted exit, the two spells cover the rest of the window.

**Poincaré:** The closing time is $D=151/361$. Draw the deadline picture on 361 ticks. One ruler is 19 ticks. A hand of speed $v$ will sit at the centered residue of $151v$ modulo 361. All of this arithmetic can be done while the clock is stopped at $E=6508/15561$, the second exit.

**Noether:** On A, no hand is strictly inside at the deadline. Speed 19 is on the edge, so that very instant counts. On B, exactly one hand is strictly inside: speed 1793, seven ticks behind red. It entered this spell nineteen ticks behind red. It has therefore traveled twelve ticks since entering. Its inward edge is at
$$D-\frac{12}{361\cdot1793}=\frac{14249}{34067}.$$

**Tao:** A blocked deadline by itself leaves room for an earlier opening. At $E$, speed 1908 is inside on B and stays there until $X_B=15163/36252$. Compare the two edges. Speed 1793 enters **before** 1908 clears, by exactly $167/64999836$ of a turn of the time clock. And 1793 is still inside at $D$. That strict overlap rules out every instant, including both handoff edges. No other arrival can change that verdict.

**Wheeler:** Does reading backward also explain why A first opens *at 8591's exit*?

**Poincaré:** The clear deadline alone gives existence. To locate the first opening, we can make a separate forward comparison from the same stopped picture. Only 8591 is inside at $E$. It exits at $X_A=68268/163229$. Among the other hands, the earliest next inward contact is 13690 at $108793/260110$, strictly later than $X_A$. Thus there is room exactly when 8591 reaches its edge.

## The two supplied rows

Zero is red, $h=1/19$, and the entire search window is $[723/1729,151/361]$. Both clocks contain $0,2,3,5,91,11,13,19,29$ and $60,\ldots,64$.

| Row | Other speeds | Strict blocker at $E$ | What the deadline gives |
| --- | --- | --- | --- |
| A | $1894,1638,2388,8591,13690$ | 8591 | No strict blocker at $D$. The first witness is $68268/163229$. |
| B | $1894,1638,1793,1908,28383$ | 1908 | The final spell of 1793 overlaps 1908's spell and continues past $D$. |

The shared prefix already covers the interval before $E$. Speed 1894 is inside at the start and exits at $15049/35986$. At that instant 1638 is inside and has the furthest exit, $E$, on both rows. A also has speed 13690 inside at that first exit, but it clears earlier than 1638. Matching the selected exits does not imply every other hand had the same position.

## Computing the extra datum at the second exit

For these positive relative speeds, let $r_v$ be the signed phase of $v$ at $E$, in turns, and wrap a phase to its centered representative modulo one. Compute $s_v=\operatorname{wrap}(r_v+v(D-E))$. There is one multiplication and a reduction per hand and no intervening events to replay. Here $D-E=17/295659$. The deadline dial above gives the same calculation directly.

Keep only hands with $|s_v|<h$. Each final spell began at $D-(h+s_v)/v$. Record the **earliest** such time $S$, or mark the deadline clear if the list is empty. On B, $S<X_B$, and 1908 is strictly inside throughout $[E,X_B)$. This certifies the whole suffix shut. If $S=X_B$, two open blocking spells merely touch. The contact survives unless another hand is strictly inside then. If $S>X_B$ and the deadline is blocked, this comparison leaves a gap to investigate. It does not declare that gap open.

For A's supplementary earliest-opening check, the wait to the next inward edge of an otherwise safe hand is $\{-h-vE\}/v$, where braces denote fractional part modulo one. Comparing the minimum to $X_A-E$ suffices. On B a different hand, 28383, makes a short visit before 1793 enters. Its movements need not be listed to certify the strict bridge to the deadline.

**REPRODUCED.** The [exact checker](check_dot_two_exits.py) verifies the common exits and these two endpoint certificates for the lineups supplied by Vance. Run `python3 research/scientific-dream-team/sessions/check_dot_two_exits.py` from the repository root. The lineups and outcomes were known in advance. This is an explanation of two checked controls and supplies no success rate on other clocks.

**Open question for the table.** When the final blocking spell begins *after* the current hand leaves, can the same two pictures identify which other hands could cover the gap between those edges?
