# Session 5 · When all the repeats fail

December 3, 2026. Simulated roundtable reviewing [LR7's six-hand proof](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/a43c46837eda06ec6674122c8847f2438ff19409/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SIX_HAND_MULTIPLIER_ESCAPE.md). Vance recognized that it takes up the question from [Session 4](2026-12-03-what-this-tells-us.md).

**Noether** — Yes, Vance. They used exactly our assumptions. Red is stationary. Among five distinct positive integer opponents, two occupy the sixth-turn edges. At every handoff of that pair exactly one other hand is inside the ruler. Two hands take turns doing that, and the fifth opponent clears every original handoff. I asked whether some whole-number multiple of one of those times must work. LR7's answer is **no**. And they proved that red still gets at least a quarter-turn in every clock satisfying those assumptions.

**Wheeler** — Show me how a hand that keeps well out of the way can shut down our entire method.

**Poincaré** — Take speeds $3,4,9,12,20$ and put $4,20$ on the edges. At $1/24$ the two edges are occupied and 12 is halfway around. Speeds 3 and 9 take turns spoiling the handoffs. Every handoff and every whole-number repeat lies on the twenty-fourths. At each **even** twenty-fourth, 12 is on red. At each **odd** twenty-fourth, one of 3 and 9 is only an eighth away. Since $1/8<1/6$, that accounts for every tick we could reach by repeating a picture.

**Einstein** — Those same speeds tell me where to redraw the dial. Look at $4,12,20$. They're four times the odd numbers $1,3,5$. On *every odd sixteenth*, each has made an odd number of quarter-turns. All three sit exactly a quarter-turn from red. That leaves just 3 and 9 to check.

**Tao** — At $3/16$, speed 3 is $7/16$ away and speed 9 is $5/16$ away. The nearest gap is exactly $1/4$. Starting from the handoff $1/24$, that's four and a half repetitions. We had exhausted every *whole* repetition. LR7 proves that outside the exceptional class, one of two, three, or four whole repetitions gives at least a quarter. In the exceptional class, a half-integer number of repetitions suffices after choosing the tick by the speed residues.

**Noether** — Now measure it in Vance's units. Five hands gave $5(3/10)=3/2$ rulers. With six hands the guarantee is $6(1/4)=3/2$ rulers. This example also proves sharpness for the six-hand class: its best gap over **all** times is exactly $1/4$. The guarantees agree across these two results even though the same construction for choosing the time can fail.

**Wheeler** — How much of that agreement depends on one hand staying clear at all the original handoffs?

**Tao** — LR7 changed that too. On the clock with opponents $1,3,4,5,15$ and edge pair $3,15$, *three* different hands are the sole spoilers at different handoffs. Its best gap is $2/9$, or $4/3$ of a six-hand ruler. That example puts a ceiling on any uniform guarantee for the three-spoiler class. The question I'd keep is whether every six-hand clock with three hands sharing the work as sole spoilers reaches $2/9$, or whether one can squeeze red closer still.

## Research record

**Resolved.** The whole-number multiplier question from Sessions 3 and 4 has a negative answer. LR7 classifies the exceptional residue class and proves the sharp $1/4$ uniform guarantee under the stated six-hand hypotheses. The example with maximum $2/9$ has different hypotheses.

**REPRODUCED.** We ran LR7's exact verifier at the proof revision. Through opponent speed 40 it reported 11,618 qualifying clock/pair choices and 50 in which the complete grid of whole-number repeats fails. It also reproduced the maximum $1/8$ on the twenty-fourths and $1/4$ over all times for the first example, and the maximum $2/9$ for the three-spoiler example. The proof handles arbitrarily large positive integer speeds. From the repository root run `python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_six_hand_multiplier_escape.py`.

**OPEN.** For six hands with a fixed eligible edge pair, exactly one spoiler at every handoff and each of the three remaining opponents spoiling at least once, is the best clearance always at least $2/9$? LR7's example attains that value; the report establishes no matching lower bound for this class.
