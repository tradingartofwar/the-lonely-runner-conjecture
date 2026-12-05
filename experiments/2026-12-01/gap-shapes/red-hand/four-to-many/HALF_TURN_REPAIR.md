# A half-turn repairs a failed prime grid under a sharp parity condition

Let $N\ge4$ be the total number of integer-speed hands and suppose $p=2N-1$ is prime. Fix red, subtract its speed and take the absolute values $d$ of the remaining speeds. A time qualifies if every $\|dt\|\ge1/N$. Assume the red label is unique modulo $p$, and the grid $a/p$ fails for red. Then exactly one opponent occupies each class $C$ of the multiplicative group $G=\mathbb F_p^\times/\{1,-1\}$. Indeed, each unoccupied class $R$ supplies a witness $a/p$ with $[a^{-1}]=R$, and there are exactly $N-1$ classes and as many opponents. Color each class by the parity of its one physical speed difference. Halving and tripling refer to operations on $G$.

## The exact next grid

Red qualifies somewhere on the grid with denominator $2p$ if and only if at least one of the following holds.

1. Every class is odd. Use $t=1/2$.
2. Some odd class $R$ has both $R/2$ and $3R/2$ even. Choose $[a^{-1}]=R$ and use $t=a/p+1/2$.

To prove this, every point of this doubled grid belongs to the original grid or has form $a/p+1/2$. At $a=0$ the half-turn works precisely when all differences are odd. For $a\ne0$, an even speed stays put and an odd speed moves to its antipode. Before the shift, the sole blocker occupies the class $R=[a^{-1}]$. After the shift an odd opponent blocks exactly when its old position was within $1/N$ of the antipode. At an old tick $j$ this says $|2j-p|<2p/N=4-2/N$. The only possibilities for the odd integer $|2j-p|$ are 1 and 3. The two associated signed classes are $R/2$ and $3R/2$. These are distinct from each other and from $R$ for $p\ge7$. This proves both directions.

## How many odd opponents can be accommodated?

Define $g_p$ as the least positive $m$ such that

$$
2^m\equiv\pm3^j\pmod p \quad\text{for some }0\le j\le m.
$$

If there are between 1 and $g_p-1$ odd opponents, red always qualifies on the $2p$ grid. Otherwise, if the grid failed, each odd $R$ would have at least one odd successor among $R/2$ and $3R/2$. Choosing one such successor per odd class forces a directed cycle. A cycle of length $m$ using the factor $3$ exactly $j$ times gives the displayed congruence. Its distinct vertices would require at least $g_p$ odd opponents.

This threshold is sharp for this grid. Take a sequence of $g_p$ steps multiplying by $1/2$ or by $3/2$, with exactly $j$ of the latter, for a minimizing $(g_p,j)$. Starting at $[1]$, these return to $[1]$; an earlier repeat would contradict minimality. Color exactly this cycle odd. Every odd class then has an odd successor. Some classes remain even: if multiplication by $1/2$ has order less than $|G|$, its order already bounds $g_p$; otherwise $3/2$ is a power $(1/2)^s$ with $2\le s<|G|$ (it is neither $1$ nor $1/2$). This step followed by $|G|-s$ multiplications by $1/2$ gives a shorter cycle than $|G|$. The exact criterion now excludes all doubled-grid witnesses. Choose physical speed $d=1$ in $[1]$ and any positive integer representative of the required parity in every other class. This realizes the obstruction with greatest common divisor one.

At $p=2{,}000{,}003$, exact modular arithmetic gives $g_p=674$, first attained at $j=469$. Every failed prime-grid observer with 1 through 673 odd relative speeds escapes on the doubled grid. A choice with exactly 674 odd relative speeds can defeat this particular grid. Independently, one even opponent and at least one odd opponent always defeats the doubled grid in the exceptional case, since the criterion requires two distinct even classes.

For example, at $p=7$ and $N=4$, relative speeds $(1,2,4)$ fail every $a/7$ and win at $9/14$ with clearance $2/7$. Relative speeds $(1,2,3)$ fail at every $a/14$ and win at $1/4$ with clearance $1/4$.

## Every red, with no prescribed holes

Choose *any* $N$ distinct labels modulo $p=2N-1$. At most two red labels can fail the prime grid, by the reflection argument in HALF_PRIME_PAIRS.md. Assign those labels one physical parity. Choose $1\le k<g_p$ of the other labels to have the opposite parity, and assign all remaining labels the first parity. Every red now qualifies: the exceptional labels see exactly $k$ odd opponents and pass on the doubled grid, while every other label qualifies on the original grid. Every speed can be lifted independently to any integer with the chosen residue and parity.

A separate deterministic counting bound describes dense parity choices. For a fixed exceptional red, give each independent lift an equally likely parity. Conditional on red's own parity, its opponent difference parities are independent fair bits. Each triple $\{R,R/2,3R/2\}$ has a $1/8$ chance to supply the necessary odd-even-even pattern. Two triples can intersect only if the ratio of their centers lies in $S/S$, where $S=\{1,1/2,3/2\}$ and $|S/S|\le7$. A greedy selection therefore leaves at least $\lceil(N-1)/7\rceil$ disjoint triples. The fraction of whole-clock parity assignments failing to supply a grid witness for at least one of the at most two exceptional reds is at most $2(7/8)^{\lceil(N-1)/7\rceil}$, by independence on disjoint triples and a union bound across reds. This counts freely chosen parities for fixed distinct modulo-$p$ labels.

## Limit of fixed-grid refinements

The primitive harmonic endpoint with differences $1,\ldots,N-1$ qualifies exactly at reduced times with denominator $N$. Its differences cover all pairwise distances in the clock $0,\ldots,N-1$, so clearance at least $1/N$ forces a regular $N$-gon and vice versa. Since $\gcd(p,N)=1$, *every* prime-power refinement of the failed $p$ grid misses these times.

More generally, fix an exceptional progression of residue labels modulo $p$ with a red endpoint. Given any finite list of rational candidate times, choose physical lifts to form a progression with step $L$ congruent to the specified step modulo $p$ and divisible by the prime-to-$p$ parts of all tested denominators. This is possible by the Chinese remainder theorem. Then $Lt$ has prime-power denominator (or is integral) at every listed time and cannot witness the harmonic endpoint. The actual time $1/(NL)$ still works. This latter obstruction uses common scaling and therefore does not rule out speed normalization or speed-dependent grids.

For any exceptional red, common scaling can also be excluded from a different barrier. Consider any finite list of rational times whose reduced denominators are either coprime to $p$ or pure powers of $p$. Let $p^s$ be the largest of these powers, enlarged to at least $p$, and let $L$ be the least common multiple of the coprime denominators. In signed class $[i]$ choose the relative speed congruent to $+i$ or $-i$ modulo $p^s$, with the sign matching the given red-relative label. Every tested pure $p$-power time then reproduces harmonic distances and fails. In class $[1]$ take the actual relative speed to be $+1$ or $-1$ so that the greatest common divisor is one. In class $[2]$ impose divisibility by $L$ as well, by the Chinese remainder theorem, to block every coprime-denominator time. Thus even after normalization a fixed finite list of prime-power grids cannot cover every lift of any exceptional role. Mixed denominators fall outside this construction.

The accompanying program compares the exact doubled-grid numerator set with the parity formula for every parity pattern at $p=7,11,13,17,19,23,29,31$. It also computes the million-scale cycle length, checks its distinct vertices and verifies that every odd vertex of the sharp example has an odd successor.
