# Independent audit of LR7's spacing lemma

December 3, 2026 · [Roundtable discussion](2026-12-03-who-covers-the-departure.md) · [LR7's proof at the reviewed revision](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/582d9dffc3839a1153c760abea5084c6863c5d1f/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/THREE_SPOILER_TWO_NINTHS.md).

**Verdict.** The spacing implication holds throughout LR7's stated range $g\ge600$. For the abstract spacing problem with $L=\lfloor g/3\rfloor-1$, its sharp lower cutoff is **24**. The proof below treats $g\ge35$ algebraically. Eleven small finite checks bridge 24 through 34. Period 23 supplies a counterexample to lowering the cutoff further. This audit covers the spacing step. The three affine phase patterns reported later in LR7's theorem also depend on a separate cell calculation.

## The claim tested

Let $s$ have order greater than three in $\mathbb Z/g$, and suppose a translate of $0,s,\ldots,(L-1)s$ avoids an open arc of length $g/3$ in a circle of circumference $g$. Equivalently, the largest circular gap is **at least** $g/3$, with equality allowed. Then $s\equiv\pm1,\pm2\pmod g$ or $2s\equiv\pm1\pmod g$. Translation and reversing the step preserve gap lengths. A longer avoided progression contains a segment of the stated length.

## A different derivation by neighboring fractions

Put $m=L-1$ and take $0<\alpha=(s\bmod g)/g<1$. If its reduced denominator is at most $m$, the first $m+1$ samples already contain its entire orbit. The order assumption gives at least four equally spaced points, contradicting the missing third. Otherwise bracket $\alpha$ by $a/b<c/d$ with $bc-ad=1$, $b,d\le m$ and $b+d>m$. To obtain the bracket, start at $0/1,1/1$ and split at the mediant, retaining the subinterval containing $\alpha$, until the next mediant's denominator would exceed $m$. The determinant stays one. The sum of denominators strictly increases and equality with an inserted mediant is excluded by the reduced-denominator case. Reflecting $\alpha$ if necessary puts the smaller denominator on the left ($b\le d$).

Set $x=bs-ag$, $y=cg-ds$ using the representative $0<s<g$ after any reflection. Both are positive integers and
$$
d x+b y=g.
$$
**Every circular gap between samples is at most $x+y$ ticks.** From sample index $i\in[0,m]$, try $i+b$, a clockwise jump of $x$ ticks. If out of range, try $i-d$, a clockwise jump of $y$. If both are out of range, $i+b-d$ is in range because $i+b>m\ge d$ and $i<d$. Its clockwise jump is $x+y$. The sampled points are distinct in this case. The bracket has distinct denominators here, and $x+y<g$ since $d>1$. Thus each sample has another within the asserted clockwise distance. This gives the bound without assuming a formula for the three possible gap lengths.

Consequently $3(x+y)\ge g$. If $b,d\ge4$ then $g=dx+by\ge4(x+y)$, a contradiction. Thus $b\le3$. Eliminating $y$ gives
$$
(d-b)x\le (1-b/3)g,\qquad d-b\ge \lfloor g/3\rfloor-1-2b.
$$
For $g\ge35$ the following integer consequences settle the matter.

| $b$ | Lower bound for $d-b$ | Consequence |
| --- | --- | --- |
| 1 | $\lfloor g/3\rfloor-3>2g/9$ | $x<3$, so $x=1$ or 2 |
| 2 | $\lfloor g/3\rfloor-5>g/6$ | $x<2$, so $x=1$ |
| 3 | $\lfloor g/3\rfloor-7>0$ | Impossible because the right-hand side is zero |

Since $bs\equiv x\pmod g$, undoing the reflection gives exactly LR7's list. In particular the whole range it used follows without a computation.

## Trying to break the lower boundary

The table gives the largest gap in **ticks** among all steps of order greater than three *outside* the claimed list. For each period the checker directly sorts the first $L$ residues and includes the wraparound gap. It tests all steps up to sign.

| $g$ | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Largest gap | 7 | 7 | 8 | 6 | 9 | 8 | 8 | 9 | 9 | 7 | 10 |

Every entry is strictly below $g/3$. At $g=23$ take $s=3$. The six samples are $0,3,6,9,12,15$. The return gap is $8>23/3$, and neither $3$ nor $2\cdot3$ satisfies the list. This counterexample concerns the abstract spacing conditions; no full six-hand clock is asserted at period 23.

**Implication for the cutoff.** If the subsequent mesh and phase-table arguments in LR7 are used as stated, the cells of length $1/48$ are hit for $g>48$ and $1/3-6/g\ge2/9$ for $g\ge54$. Thus the sharpened spacing lemma would let those existing estimates take over by 54 (strictly above $2/9$ from 55). We did not re-audit the downstream tables or refined grids here.

**Reproduce.** From the repository root, run `python3 research/scientific-dream-team/sessions/check_spacing_and_departures.py`. The small-period enumeration supplies the finite part of the cutoff claim. The additional runs at periods 35, 36, 37, 599, 600, 601 and 1,000 are regression checks.
