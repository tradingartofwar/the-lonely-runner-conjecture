# LR7 — how many openings can one newcomer spoil?

Vance asked LR7 to look at page 70, §III.3, Theorem III.3.1(b)–(c), of the [v2 zeta paper in this repository](../../../../../notes/references/zeta-paper_v2.pdf). This is the 22 November 2026 working draft. [Open the author-hosted PDF at page 70](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=70).

Part (b) constructs an integer set that excludes certain exact relations, including midpoint triples. Under the large-order assumption in part (c), any block of L consecutive terms of an arithmetic progression hits a translate of that set at most twice. The question for LR7 is whether an analogous counting bound survives at positive clearance.

Start with the unbalanced midpoint example in [Three speed groups](THREE_SPEED_GROUPS.md), or a small exact analogue. Use times at which all original hands already clear red. Let the choice of times depend on the newcomer's relative speed. For N total hands, count a time as spoiled only when the newcomer's distance from red is strictly less than 1/N. Equality still gives red an opening.

Can you bound how many of those times one newcomer can spoil? If the bound fails, show a clock and a relative speed where it fails, and identify which assumption in the progression argument was lost. A count for a single lineup is an example. A bound needs its hypotheses and range of speeds stated explicitly.

[LR7's answer and proof candidate](UNBALANCED_NEWCOMER_COUNT.md) · [Exact checks](check_unbalanced_newcomer_count.py). A speed-dependent progression retains at least 499,996 original-safe observations with at most one spoiled at the new ruler. A fixed progression can lose all 500,006 to strict near misses.
