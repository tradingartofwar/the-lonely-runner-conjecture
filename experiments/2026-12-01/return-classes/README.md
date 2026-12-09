# When does the better edit keep switching?

An ideal opening has two measurable features. The first is how closely the real race can align with it. The second is how quickly a small change of clock time can recover a missed alignment. Together they predicted long-run preferences before we calculated the edited races. The clearest case has the same ideal clearance in both directions, and neither direction can ever attain it.

## Two identical misses, two different outcomes

Put the observer at zero. Keep speeds **1, 35, 38, 46 and 74** fixed. Increase speed **60** by $1/q$ and either increase or decrease speed **148** by the same amount. All start together. The five fixed opponents peak at $11/30$ at times $23/60$ and $37/60$ in each unit period.

At the first of these times the two guards start at 0 and $22/30$. If both advance, the only forward drift that puts them both in the safe arc $[11/30,19/30]$ is $19/30$. If 148 falls behind, the only drift is $11/30$. At physical time $k+23/60$ the drift is $(k+23/60)/q$ modulo one. An exact hit would require $60k+23=38q$ or $60k+23=22q$ modulo $60q$. The left side is odd and both right sides even. Reflection gives the same obstruction at the other core time. **Both edits miss the ideal for every integer q.**

At $q=105$, each direction's closest return at $23/60$ misses the required drift on the same side by exactly $1/900$ of a lap. Both have clearance $11/30-1/900$ there. With equal increases, the runner falling short is the one originally moving at 148. With opposite changes, it is the one originally moving at 60. Waiting briefly moves the deficient runner farther from the observer while runner 46 approaches. In the first race the faster deficient runner can recover more clearance before 46 takes over.

![Two equal initial misses, repaired at different rates by the actual runners](recovery.svg)

| Size of change | Best clearance when both speed up | Best clearance when 148 slows down | Preferred change |
|---|---:|---:|---|
| $1/105$ | $7464/20371$ | $4076/11131$ | Both speed up |
| $1/106$ | $346/947$ | $7516/20563$ | Slow down 148 |

For the graph, advance the physical clock by $(1/900)/(46+148+1/105)$ in the first race, and by $(1/900)/(46+60+1/105)$ in the second. The gap below the ideal is exactly 46 times that delay. The first plotted return is at $66+23/60$ for equal increases and $38+23/60$ for opposite changes. A time and its reflection give the same distances; the [exact time ledger](example.csv) lists the earliest global maximizing time.

For this lineup, from $q=68$ onward the winner depends only on the remainder modulo 30. Twelve remainders favor equal increases and eighteen favor opposite changes. Remainders 15 and 16 give the displayed switch for every sufficiently large denominator in those classes. Both peak values tend to $11/30$, so the size of the difference shrinks. The winner keeps switching. The [entire class ledger](classes.csv) includes the coefficients and the cutoff.

## What the geometry can certify

Think of horizontal position as core time modulo one and vertical position as the first guard's phase. Real race times lie along lines given by $q(p-ut)-t\in\mathbb Z$. For an ideal opening with an interval of allowable phases, every sufficiently fine return grid hits the interval. For a single ideal phase point, sacrificing a little clearance opens a polygon around it. Its edges are fixed by the runners nearest the observer. The winning race is the one whose allowable polygon first reaches a real clock line as clearance is lowered. The horizontal displacement allows the small clock adjustment in the picture.

When the two freely adjustable ceilings differ, the larger one eventually gives the larger actual peak. When the ceilings coincide, rational ideal phases make the pattern of misses repeat by denominator class. On any given class the attainable peak is eventually either the exact ceiling or the ceiling minus $1/(Aq+B)$, with rational $A,B$ supplied by the bordering runners and the return line. Comparing these coefficients distinguishes a permanent preference, a recurring tie and persistent switching. The [derivation and sufficient cutoffs](DERIVATION.md) cover both isolated points and intervals. The computation here is specialized to a shared core maximum in the fresh panel.

## Predictions and checks

We selected 32 fresh cores with maximum core speed above 60, using four prespecified groups of eight. They were the first qualifying cores under the [selection protocol](FREEZE.md); 33 eligible cores were visited. Each core appears in one group. Group labels describe whether an edit's freely phased opening at the ceiling is an interval or a point, and how the real clock can hit such a point. The groups were balanced deliberately.

| Geometry at the shared ceiling | Keeps switching between strict winners | Only one direction wins outright, possibly with ties | Eventually always tied |
|---|---:|---:|---:|
| Both isolated, identical exact-hit classes | 1 | 7 | 0 |
| Both isolated, different exact-hit classes | 8 | 0 | 0 |
| One interval and one isolated | 0 | 8 | 0 |
| Both have an interval | 0 | 0 | 8 |
| **Total** | **9** | **15** | **8** |

Of the 15 one-direction cases, three eventually have a strict winner for every denominator and twelve have both strict wins and ties. All nine switching cases have a strict win for each direction even among classes where both edits miss the ideal. The detailed comparison above is the one switching case with identical exact-hit classes; in that race both such sets are empty.

The [frozen class and trial forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/1735d6e4cd3a00018213a10b20687e2437d2f8ee) preceded edited-race scoring.

- The independent clock enumerator checked 166 prescribed fresh comparisons. The eventual winner matched in all 82 checks at or above the appropriate class cutoff. It matched in 82 of the 84 early extrapolations. The two misses were on the same core (case A4) at $q=7$ and 31. The eventual tie there was premature; slowing down the second guard won both races. For individual peak values, 210/210 certified calls and 107/122 early extrapolations matched. The earlier seven-step race is a separate control.
- For every one of the 1,263 fresh residue classes, a second audit tested the first denominator in that class at or above its ranking cutoff, verifying **both exact peak values**. It intersected core-safe intervals with the actual edited guards across the whole period; each proposed peak had a nonempty set of isolated contacts. Continuity rules out anything higher. The seven prior control classes also passed. [Whole-period audit and exact instants](class-audit.csv)
- The infinitely repeated rankings follow from the local polygon and cutoff argument. Testing a representative per class also checks its numerical prediction. These are race-specific large-q guarantees. Conservative case-wide cutoffs in this panel run from 3 to 1,971. The outcomes concern the specified observer and selected families. For the example above, the original eight-runner loneliness threshold is $1/8$, well below the clearances being compared.

## Precedent, reproduction and next question

Jain and Kravitz's *Relative Lonely Runner spectra* gives the broader two-dimensional arithmetic structure, including residue-dependent reciprocal linear corrections. This experiment applies it to deciding between paired changes, gives sufficient cutoffs in the original runner coordinates, and traces a difference in recovery to two specific runners. [Prior paper, §2.1](https://arxiv.org/pdf/2411.12684)

In this directory run **python forecast_classes.py**, **python check_calls.py**, **python audit_classes.py**, **python example.py** and **python figure.py**. The code uses the existing project checker and partial-peak experiment. The earlier [seven-step case, finite checks and partial-peak comparison](../../2026-11-30/projected-clearance/competing-peaks/reserve-test/closing-edges/phase-edits/partial-peaks/README.md) is the preceding checkpoint.

**Next question.** Apply the same comparison where the original stationary observer's peak is exactly $1/n$. Can the limiting runners tell us which paired edits create strict slack and which preserve tightness arbitrarily close to the original speeds? Keep a separate ledger for tight cases and account for equality. The multi-opening cost comparison remains a separate return point.
