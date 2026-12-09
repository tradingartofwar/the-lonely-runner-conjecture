# Which hand can replace the first fast blocker?

**Research direction.** Start with the speeds and find a time by moving a family of equally spaced observations. When the whole first family fails, identify the particular relative speed that must take over as a blocker at the next observation. This gives a testable obstruction to covering an interval. The blocker-switch theorem and the forest overlap bound remain available to check a proposed cover.

## A target that applies to arbitrary hand counts

Fix red, use positive integer relative speed magnitudes and let $N$ count all physical hands including red. Divide out their common gcd and rescale time when returning to the original clock. If none of the relative speeds is divisible by $N$, time $1/N$ already works. Otherwise let $D$ be the group divisible by $N$. It is a proper subset by normalization. On an inductive hypothesis for smaller clocks, the clock consisting of red and $D$ has a time when all of $D$ clears even its own, longer ruler.

For any base time $u$ where $D$ clears $1/N$, compare $u+j/N$, $0\le j<N$. All of $D$ stays clear. A remaining speed $s$ with $g=\gcd(s,N)$ visits $N/g$ distinct positions, each $g$ times. If $g=1$, at most two of the $N$ labels are blocked. If $g\ge2$, the open forbidden arc has length $2/N$ at most the spacing $g/N$, so the blocked labels are empty or a single residue class modulo $N/g$. Proving that some base time and label escape all these sets would settle the fixed-red integer question by induction. The smaller-clock hypothesis supplies base times. The missing step is forcing an uncovered label while the divisible hands remain clear. A proof may use any of their clear intervals, including endpoints.

The equal shifts are the classical pre-jump construction. This investigation concerns how the identities of the strict blockers must change while the base time moves. [Fan and Sun, pre-jump lemma](https://doi.org/10.37236/13840) · [Dream Team, Session 12](../../../../../research/scientific-dream-team/sessions/2026-12-03-choose-a-crowded-time.md) · [Earlier limits on a fixed list of old openings](ESCAPE_FROM_SMALL_CLOCKS.md)

## The first replacement has a prescribed residue and a minimum speed

Use the hypotheses of Session 12. There are $N=p\ge5$ hands for a prime $p$, red at zero, a unique $p$-divisible opponent $d$, one faster opponent $h>d$ and $p-3$ slower opponents $s<d$. The slower opponents and $h$ are all nonmultiples of $p$. Write $y=pu$, so $d$ clears throughout $1/d\le y\le(p-1)/d$. Speed $v$ at shift $j$ blocks exactly when $yv+jv$ is within **strictly** one of a multiple of $p$. Write $k=\lfloor h/d\rfloor$. Since $p\mid d$ and $p\nmid h$, $k<h/d<k+1$.

At $y_0=1/d$ each slow speed blocks shift 0 and its own label $L_s=-s^{-1}\bmod p$. The two labels blocked by $h$ are
$$
A=-k h^{-1},\qquad B=-(k+1)h^{-1}\pmod p .
$$
Assume the full first layer fails. The $p-3$ labels $L_s$ plus $A,B$ must be a permutation of the $p-1$ nonzero shifts, or a missing shift wins immediately. In particular, all slow residues are distinct, $A,B$ are distinct and nonzero, and neither $h/k$ nor $h/(k+1)$ modulo $p$ occurs among the slow speeds. Divisions in these residue expressions denote modular inverses.

At the fast hand's first subsequent alignment, $y_1=(k+1)/h<2/d$, the fast hand blocks only $B$. For every slow hand $0<y_1s<2$. Below 1 it blocks $0,L_s$. At 1 it blocks only $L_s$, and above 1 it blocks $L_s,2L_s$. **Shift $A$ wins unless the unique possible slower replacement exists and is fast enough.** The two conditions are
$$
s\equiv 2h/k\pmod p,\qquad (k+1)s>h .
$$
These conditions are also sufficient for $A$ itself to be blocked at this alignment. Equality gives a win for $A$. When no replacement qualifies, a witness is $t=(k+1)/(ph)+A/p$, choosing $0\le A<p$. For example, if $k\equiv-2\bmod p$ the required slow residue equals the missing residue $h/(k+1)$, so $A$ always wins here. This conclusion holds at every prime size in the stated class.

## Five hands: the opening is forced within two alignments

**Theorem.** For every such five-hand clock, a winning photo occurs at departure or on one of the next two fast-hand alignments $y_1=(k+1)/h$ and $y_2=(k+2)/h$. All are in the first clear interval of $d$. In fact $1/d<y_1<y_2<3/d\le(p-1)/d$ for $p\ge5$.

For a failed departure with $k+2\equiv0\bmod5$, the first-alignment result suffices. Otherwise at $y_2$ the fast hand blocks a single shift outside $\{0,A,B\}$. If $k\ge2$, then $y_2<2/d$. Each slow hand can block at most one of these three shifts because its own $L_s$ is outside them, and its only other possible shift is 0 or $2L_s$. There are only two slow hands. At least one of the three shifts wins.

For $k=1$ we have only $y_2<3/d$. Multiply all shift labels by the unit $-h$, so $A,B$ become 1,2 and the two slow labels become 3,4. If $2<y_2s<3$, a slow hand with normalized label $\ell$ blocks $2\ell,3\ell$. For $\ell=3$ these are 1,4, and for $\ell=4$ they are 3,2. Again each can block at most one of $0,1,2$. The ranges $y_2s<2$ were handled above, and at an integer alignment the slow hand blocks just one label. This proves the claim including exact ruler contacts.

For $0,3,4,5,7$ the departure and the first alignment both fail on every shift. At the second alignment $u=3/35$, shift zero works and the minimum distance is $9/35>1/5$. Five-runner existence is already known. The claim here is the uniform choice of these base times under the given speed hypotheses.

## Seven hands: a limit, and a target for the next proof

For $0,3,9,12,13,14,15$, take $d=14,h=15$. Every photograph fails at **all three** base times $1/98$, $2/105$ and $3/105$. The moving speeds have gcd one. The earliest base time in the first clear interval at which a shift works is $u=1/28$, when the slower speed 12 reaches an integer in seventh-turn units. Shift 1 gives $t=5/28$ and distances $(13,11,4,9,14,9)/28$. The speed-12 hand is exactly on the ruler. The seven-hand example defeats the two-alignment rule and supports studying events of the slower hands too.

Here is a narrower test of that next idea. For each of the two initial fast-only labels $j=A,B$, set $m_s=(-js)\bmod p$. For slow speeds these are distinct integers from 2 through $p-1$. Throughout the first interval $0<ys<p-1$, so a slow speed blocks that label on the single open interval
$$
(m_s-1)/s < y < (m_s+1)/s .
$$
In particular, while $y\le L/d$ for an integer $2\le L\le p-1$, only the at most $L-1$ slow hands of ranks $2,\ldots,L$ can replace the fast blocker on that label, however large $p$ is. The proof target is to force a gap in these blocker intervals or an opening on another label when both original labels remain covered. A counterexample to coverage of the first interval should be sought alongside that proof. If a whole first interval can be lost, the general reduction still permits later ones.

## A parallel test against the consecutive family

The Dream Team's [Session 13](../../../../../research/scientific-dream-team/sessions/2026-12-03-why-the-quarter-must-open.md) uses differences and missing residue classes to find a time after a single replacement in a consecutive clock. Its two-replacement example tests exactly the point at which two hands need opposite time adjustments. Zhang's [preprint, Section 6](https://arxiv.org/html/2608.13599v3#S6) already studies two-entry modifications, including a covering-density argument when one removed speed is small. Compare with that result when choosing test cases. The moving-photo question above allows an arbitrary retained lineup and gives LR7 a complementary route.

## Reproduction

The [exact checker](check_first_fast_alignment.py) evaluates the physical positions at each shift by integer arithmetic, independently of the replacement formula. Its complete panels are as follows. Here the slow hands are every admissible subset below $d$, and $d<h\le4d$.

| $p$ | Divisible speeds $d$ | Clock choices | Departure fails | First alignment also fails | Second alignment also fails |
| --- | --- | ---: | ---: | ---: | ---: |
| 5 | 5, 10, 15, 20 | 8,880 | 1,200 | 121 | 0 |
| 7 | 7, 14 | 18,090 | 594 | 96 | 9 |

Run the checker with Python 3. The panels test the formulas. The all-speed five-hand guarantee follows from the proof. For the seven-hand example the checker compares every change of a forbidden label, including the endpoints, to verify the first successful base time.
