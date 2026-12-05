# Choosing the source tick · frozen design

December 5, 2026. The development clock is Session 27's F1 with nine hands, red zero and opponents 40, 15, 55, 17, 70, 128, 6 and 7. Its outcome is known. This test compares $1/q$ with $5/q$ and also makes a choice among every nonzero source tick up to reflection. No fresh fixtures have been run at the time of this design commit.

**Two-way rule.** For the prime denominators here, $N<q\le3N/2$, no speed is divisible by $q$, and the old $q$-dial fails. Halve each even relative speed once and leave the odd ones alone. Take the adjusted speeds modulo $q$, identifying a residue with its negative. Each occupied class $a$ erases the parent tick class $\pm a^{-1}$. The remaining classes are precisely the nonzero sources with a successful new half. This computes one mark per hand, without generating the children.

**Three-way rule.** For each possible nonzero child numerator residue $b=1,2$ modulo 3, each speed $v$ erases the parent residues $e/v$ modulo $q$ with $N|e|<3q$ and $e\equiv bv\pmod3$. All inverses exist in these fixtures. Keep the unmarked source residues for each $b$. This is a fallback when halving gives no candidate. For both splits the old-dial child is already blocked. Strict inequalities preserve exact edge openings.

**Selection, before replay.** First consider only $k=1,5$; separately consider $1\le k\le(q-1)/2$. Prefer a two-way split, then a three-way split. Within the same split, choose the smaller $k$, then the smaller surviving numerator residue $b$. Return the unique child $h/(pq)$ over that source with $h\equiv k\pmod q$ and $h\equiv b\pmod p$. If neither split qualifies, abstain. Report both individual source outcomes, both selected times, and the complete predicted source sets. Compare the pair selector with always trying source 1 first. Report ties, misses and abstentions. Feature the first fresh row on which exactly one of 1 and 5 gives an opening as well as the first fresh row overall.

**Fresh clocks.** Take eight nine-hand clocks with $q=13$ and eight twelve-hand clocks with $q=17$. For each clock, include one speed in each nonzero unsigned residue class, then fill the remaining slots. Signs, extra classes and whole laps are fixed by SHA-256 of the ASCII string `session28|q|row|i`, with one-based row and zero-based speed slot. The complete deterministic construction is in [the sealed checker](check_source_tick_selection.py). All sixteen parent dials fail by design: at each nonzero tick some hand is one tick from red. This tests source selection on two constructed populations; no row is filtered by destination outcome.

**Order.** Commit this rule, fixture generator, ranking and checker. Run only its `forecast` mode. Commit the calls. Then run the independent exact-rational full-dial replay and compare its readout with the sealed forecasts. A missed opening on any nominated split, or a predicted blocked split that actually opens at that source, is a failure. A correct abstention tells us only about the stated sources and splits.

## Sealed calls before replay

Each numbered source column shows the first split expected to work from that source. A dash means both tested splits are blocked there. A selected time is written as source numerator @ time. The development row has a known outcome. All sixteen other rows are prospective.

```text
row | from 1 | from 5 | pair pick | all-source pick | sources for 2 | sources for 3
dev | - | 2 | 5@5/26 | 5@5/26 | 5 | -
13-1 | 2 | - | 1@1/26 | 1@1/26 | 1 4 | 2 3
13-2 | - | 3 | 5@31/39 | 4@17/26 | 4 6 | 5
13-3 | 3 | - | 1@1/39 | 1@1/39 | - | 1 4
13-4 | - | 3 | 5@31/39 | 5@31/39 | - | 5 6
13-5 | - | - | - | - | - | -
13-6 | - | 3 | 5@31/39 | 4@4/39 | - | 4 5
13-7 | - | - | - | - | - | -
13-8 | - | - | - | 4@17/26 | 4 6 | -
17-1 | 2 | - | 1@1/34 | 1@1/34 | 1 3 | 3
17-2 | - | 2 | 5@5/34 | 4@21/34 | 4 5 | 8
17-3 | 2 | 2 | 1@1/34 | 1@1/34 | 1 5 | -
17-4 | - | 3 | 5@22/51 | 3@3/34 | 3 | 5 7
17-5 | - | 3 | 5@22/51 | 8@25/34 | 8 | 2 5 6
17-6 | - | - | - | 3@3/34 | 3 | 3
17-7 | - | 3 | 5@22/51 | 6@23/34 | 6 8 | 5 7
17-8 | - | - | - | 4@21/34 | 4 6 | 3 4
```
