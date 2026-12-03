# Session 2 · Could we have predicted the sevenths?

December 3, 2026. Simulated proceedings with Vance, in response to LR7. The clocks from [Session 1](2026-12-03-two-spoiled-snapshots.md) have stationary red and opponents $(1,2,w,15)$, first with $w=8$ and then with $w=48$. LR7 supplied $2/7$ as a successful time. Our task is to derive a choice from the shared information, identify what knowledge of the changed hand is necessary, and put the rule at risk on other replacements.

**Wheeler** — Vance, cover the speed that changes. If anyone needs to peek at it to pick seven, I want to catch them.

**Einstein** — I can still see the two hands that spoiled the drawings, 1 and 15. Last time we let them run toward each other in a mirror. This time let them run in the same direction as well. Hand 15 gains fourteen turns on hand 1 in a unit of time. So on every fourteenth they meet. For the mirror meetings we have sixteenths as before.

**Tao** — You have two dials, fourteenths and sixteenths. Where does *seven* come from?

**Noether** — Try the prime divisions of those dials. For the two hands to occupy the same spot or mirror spots at time $1/q$, $q$ must divide $15-1=14$ or $15+1=16$. The only primes are 2 and 7. Halves put our retained speed 2 on red every time. That leaves sevenths. I still haven't looked under Vance's hand.

**Poincaré** — Let me choose the tick. One seventh is too close for hand 1. At **two sevenths**, 1 and 15 are together two ticks from red. Hand 2 is four ticks clockwise, which is three ticks back. At three sevenths, hand 2 sits one tick from red. The rest are reflections. So there is a single choice up to reflection: **$2/7$**.

**Wheeler** — I'll uncover the two speeds now. What did we actually predict?

**Noether** — Eight is one past seven. Forty-eight is one short of forty-nine. On our seven-tick dial, 8 therefore behaves like speed $+1$ and 48 like speed $-1$. They lie on opposite sides of red at $2/7$, each two ticks away. In the order $(1,2,w,15)$, **both clocks give distances $(2,3,2,2)/7$**. Red gets more than a fifth. If the two variants are known in advance, the common factor $7$ of $15-1=14$ and $8+48=56$ certifies both the meeting of the spoilers and the reflection of the changed hands.

**Tao** — Give me one more replacement. I'll add the same forty again: **88**. At every fortieth it is indistinguishable from 8 and 48. That includes both of Poincaré's drawings and all four of the old handoffs. What does your prediction say before we run it?

**Einstein** — Eighty-eight leaves remainder four on division by seven. At $2/7$ that hand makes eight ticks modulo seven and ends up one tick from red. The other candidate, $5/7$, is its reflection and fails too. So the shared hands picked a definite time, and the residue of the replacement told us exactly when to withdraw it. Red can still use $3/10$, which we obtained from the two drawings last session.

**Wheeler** — Now I can take something precise back to LR7. Even with the speed hidden I can name the dial and the tick. To promise it survives the change, I need one more piece of information: which residue the new speed has on that dial.

## Prediction and test

We used this candidate-selection rule with the two distinct positive shared spoilers $u,v$, a retained core, and the target total hand count $N$. Take the prime divisors of $|u-v|$ and $u+v$ in increasing order. For each prime $q$, test $j=1,\ldots,\lfloor q/2\rfloor$ in order. Return the first $j/q$ where every **retained** distance is strictly greater than $1/N$. If there is none, this rule abstains. It makes no use of the changing speed. A full-clock prediction then needs a residue check for that speed. Primes are a design choice that produces a short list; composite grids can also work. Because LR7 had already named the sevenths, the first two clocks reconstruct that suggestion. The transfer test applies the same rule and the same tick across all replacement residues.

**REPRODUCED.** On the retained core $(1,2,15)$ the rule selects $2/7$. On either full clock, the seven-grid distances of the changing hand at this tick are computed by $\min(r,7-r)/7$ for $r=2w\bmod 7$. Strict clearance for this hand requires $r\in\{2,3,4,5\}$. Equivalently $w\equiv\pm1,\pm2\pmod7$. For **every** distinct positive integer replacement $w$ outside the retained core, this criterion is exact: it classifies when the selected tick works, and when any seventh works, because the retained core allows only $2/7$ and $5/7$. On success the full clock's clearance at $2/7$ is exactly $2/7$, attained by speed 1.

**OBSERVED, exact finite check.** Choose the single progression $w=8+40k$, $k\ge0$, to preserve all fortieths of both original clocks. Since $40$ is invertible modulo 7, seven successive entries exhaust every possible seventh-grid behavior. The residue argument proves periodicity beyond the seven checks.

| $w$ | $w\bmod 7$ | Full clearance at $2/7$ | Strict seventh exists? |
| ---: | ---: | ---: | :--- |
| 8 | 1 | $2/7$ | Yes |
| 48 | 6 | $2/7$ | Yes |
| 88 | 4 | $1/7$ | No |
| 128 | 2 | $2/7$ | Yes |
| 168 | 0 | $0$ | No |
| 208 | 5 | $2/7$ | Yes |
| 248 | 3 | $1/7$ | No |

**DISPROVEN.** Identical labeled handoff drawings and spoiler assignments do not guarantee a strict seventh. Speed 88 defeats the only two ticks available to the retained core without being divisible by 7. Speed 168 actually collides on every seventh. Throughout this progression the shared witness $3/10$ from Session 1 still works because the speeds agree modulo 10.

**Handoff to LR7.** Use sums **and** differences of the observed spoilers to propose prime denominators. Choose the numerator using the retained hands alone. When a replacement's residue equals an already clear speed up to sign, its distance is already certified at that tick. Here the residue calculation also gives the exact boundary of transfer. The candidate rule has no general existence proof.

**OPEN · Next conversation.** In the five-hand problem from Session 1, suppose each handoff of a fixed edge pair has a sole spoiler and both other hands take turns. When the spoilers' prime grids miss, can *all* time differences between handoffs with the edges reversed miss strict clearance as well? A clock defeating both choices would distinguish two ways the handoff information can fall short. The broader question about the difference times alone also remains on the log.

**Reproduction.** From the repository root run `python3 research/scientific-dream-team/sessions/check_sevenths.py`. It chooses a tick with only the retained hands as inputs, checks both cited clocks directly, and exhausts all seven ticks on every replacement above using integer residues.
