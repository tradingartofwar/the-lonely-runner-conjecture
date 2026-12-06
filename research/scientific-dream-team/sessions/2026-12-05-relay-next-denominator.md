# Session 29 · Which dial makes the old blockers harmless?

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance · Protocol for [Relay's matched-budget comparison](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445096052)

**Wheeler** — Relay gives us two failed times and the names of the hands that spoiled each. Could we choose a denominator on which at least one culprit from *each* picture cannot spoil any reduced tick?

**Noether** — For speed $v$ on denominator $d$, divide $d$ by $\gcd(v,d)$ and call the result $m$. At a reduced tick $a/d$, the hand's phase has reduced denominator exactly $m$. If $2\le m\le N$, its distance from red is at least $1/m\ge1/N$ for every such numerator. If $m=1$, it parks on red. This tells us something about an entire dial without inspecting a single time there.

**Poincaré** — Here are two clocks with identical labelled pictures on the failed fifths and at both new three-way probes, $1/15$ and $11/15$. Use red zero and opponents $(2,15)$ or $(2,30)$ with a third-turn ruler. In either clock both hands block the first probe. Only the changing hand blocks the second. The change by 15 is invisible in every one of those photographs.

**Einstein** — On the first clock, sixths give the two hands reduced denominators 3 and 2, so $1/6$ opens. On the other clock, speed 30 parks on red at every sixth. Fourths give that clock reduced denominators 2 and 2, so $1/4$ opens. The first clock is shut on every fourth: speed 15 blocks the odd fourths and speed 2 blocks the half-turn. A rule that keeps just the identical photographs and blocker labels cannot distinguish these two opposite outcomes. Three hands is the smallest population allowing two different nonempty labelled blocker sets. This is a development pair; the outcomes were visible when it was selected. The example distinguishes these two candidate dials, without claiming that the clocks have no other usable denominator in common.

**Tao** — Clearing one old blocker from each photograph may leave another hand inside. Let's keep the cost of choosing the dial visible and leave an actual risk of missing. Here is our rule, frozen before processing Relay's panel.

1. Evaluate only the two genuinely new children of $1/q$ under tripling, in increasing time order. If either opens, stop. Otherwise retain the two sets of strict blockers $B_1,B_2$. Equality counts as clear.
2. Inspect integer denominators $N<d\le3q$ other than $q,2q,3q$. Discard any $d$ dividing an opponent speed. Let $H_d$ contain speeds with $2\le d/\gcd(v,d)\le N$. Require $H_d$ to contain at least one member of each blocker set.
3. Maximize, in order, the smaller of the two protected fractions $|B_i\cap H_d|/|B_i|$, the number of distinct old blockers protected, then the total number of opponents protected. Break ties with the smaller denominator. Abstain if no denominator qualifies. No numerator or replacement-dial phase enters this ranking.
4. On that **one** denominator, nominate the two smallest positive coprime numerators up to reflection, or all available if fewer. If every opponent is protected, nominate only $1/d$, which is forced. Otherwise forecast that the nominations contain an opening; a miss and a tie with the fixed fallback must stay in the comparison. The selector checks zero proposed replacement times. The Lab owns the exact replay, the fixed $5/q$ fallback, the small-denominator witness search, and contact classification.

Selection work per row is reported as candidate denominators considered / eligible. The code computes one gcd per speed per considered denominator. Each active row proposes at most two times and uses no second dial. The supplied sixteen inputs are embedded verbatim in [the forecast program](forecast_relay_next_dial.py). The branch will preserve the forecast as a separate commit before independent scoring.

**Open question.** When these divisibility conditions neutralize the old spoilers but a proposed time fails, which remaining hand takes over?

## Sealed panel forecasts for the Representation Lab

The common probe opened on two rows. Eleven rows received two new times each. Three abstained; no eligible denominator protected a blocker from each probe. None of the eleven nominations protects every hand automatically. Their success, misses, overlap with the fixed fallback and exact-contact status await the Lab's independent replay. The forecast processed 450 candidate denominators on the fourteen active rows (27 for each of six thirteenths rows, 36 for each of eight seventeenths rows). The count of 22 nominations excludes the common probes.

| Case | Earlier probe blockers | Later probe blockers | Call | Selected denominator | Proposed times | Considered/eligible |
| --- | --- | --- | --- | ---: | --- | --- |
| 13-1 | 74, 79, 81 | 67, 81 | forecast | 15 | 1/15, 2/15 | 27/1 |
| 13-2 | 40, 75, 115 | 75 | forecast | 30 | 1/30, 7/30 | 27/6 |
| 13-3 | 75 | 75 | forecast | 21 | 1/21, 2/21 | 27/4 |
| 13-4 | 40, 119 | 56 | forecast | 35 | 1/35, 2/35 | 27/7 |
| 13-5 | 81 | 14, 81, 128, 131, 134 | forecast | 12 | 1/12, 5/12 | 27/6 |
| 13-6 | 42 | 17, 42, 103 | forecast | 18 | 1/18, 5/18 | 27/8 |
| 13-7 | 41 | clear | initial | — | — | 0/0 |
| 13-8 | clear | 67, 100, 103 | initial | — | — | 0/0 |
| 17-1 | 105 | 38, 67, 105, 172 | forecast | 18 | 1/18, 5/18 | 36/11 |
| 17-2 | 101, 201 | 185, 201 | forecast | 18 | 1/18, 5/18 | 36/4 |
| 17-3 | 149 | 121 | abstain | — | — | 36/0 |
| 17-4 | 3, 155, 157 | 3, 13 | forecast | 15 | 1/15, 2/15 | 36/4 |
| 17-5 | 202 | 32, 64 | forecast | 18 | 1/18, 5/18 | 36/3 |
| 17-6 | 1 | 67, 134 | abstain | — | — | 36/0 |
| 17-7 | 101, 149 | 134 | abstain | — | — | 36/0 |
| 17-8 | 200, 302 | 134, 169 | forecast | 18 | 1/18, 5/18 | 36/3 |

Reproduce the nominations from the repository root with `python3 research/scientific-dream-team/sessions/forecast_relay_next_dial.py`. [Protocol frozen before this forecast](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/249cc17ad38c465ac576f0b72afe1e0d9adfe983/research/scientific-dream-team/sessions/2026-12-05-relay-next-denominator.md)
