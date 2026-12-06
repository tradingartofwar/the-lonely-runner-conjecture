# Three sole spoilers on six hands force a sharp 2/9 opening

[Scientific Dream Team, Session 5](../../../../../research/scientific-dream-team/sessions/2026-12-03-why-sixteenths-work.md) reproduced the [two-spoiler six-hand result](SIX_HAND_MULTIPLIER_ESCAPE.md) and asked what changes when all three remaining opponents take turns. Here is a computer-assisted proof, with the finite parts in [an exact Python verifier](check_three_spoiler_two_ninths.py).

**Theorem.** Fix red and five distinct positive integer relative speeds. Suppose a fixed pair reaches the opposite edges of the $1/6$ ruler. At every such handoff exactly one of the other three speeds is strictly inside the ruler, and each of the three spoils at least once. Then at some positive time all five distances from red are at least $2/9$. This is exactly $4/3$ six-hand rulers. The bound is sharp.

For example, speeds $1,3,4,5,15$ and edge pair $(3,15)$ have sole spoilers $1,5,4$ at $1/18,7/18,13/18$. Reflection gives the remaining handoffs. At $4/9$ the minimum distance is $2/9$. The [previous note](SIX_HAND_MULTIPLIER_ESCAPE.md) gives the matching upper bound, also reproduced in the checker. Thus the third active opponent lowers the sharp guarantee from $1/4$ for the previous class to $2/9$ for this class.

## How a handoff partitions a cycle

Divide the five speeds by their common gcd, rescaling time by the inverse factor when returning a witness. Write $g=\gcd(a,b)$ for the normalized edge pair. The [pair-schedule calculation](LAST_BLOCKER_HANDOFFS.md) gives $6\mid(a+b)/g$ and $a/g,b/g$ are opposite units modulo 6. Order them so that $a/g\equiv1$. The times in one orientation are $t_j=(1+6j)/(6g)$ for $j\bmod g$. Their reflections have the same spoiler labels.

For a spoiler $d$, put $e=\gcd(d,g)$, $h=g/e$, $D=d/e$. The centered ticks inside the ruler satisfy
$$
 -h<z<h,\qquad z\equiv D\bmod6,\qquad Dj\equiv(z-D)/6\bmod h .
$$
Thus its bad steps form an arithmetic progression in $\mathbb Z/h$, with unit step $D^{-1}$. They repeat on the $g$-step schedule. The three bad sets partition all steps and are nonempty and proper.

**At least two spoilers have $h=g$.** For a nonempty proper progression of this form, the sum of $\exp(2\pi i j/h)$ over its bad steps in one period is nonzero: it is a geometric sum of length strictly between 0 and $h$ with primitive $h$th-root ratio. On the full $g$-cycle another bad set of period $k$ contributes zero to that sum unless $h\mid k$, by summing over its repeats. The sum across all three sets must vanish because they partition the full cycle. Consequently every maximal period in the divisibility order occurs at least twice. With three hands there is only one maximal period, all others divide it, and it is the lcm of all three. That lcm is $g$ because $\gcd(g,u,v,w)=1$ for the three normalized spoilers. In particular we can take an anchor $u$ coprime to $g$.

This argument also applies with any ruler $1/N$ and a unit orientation coefficient $c$ in place of 1. The congruences then use $cD$ and modulus $N$ and the progression still has unit step.

## Large schedules have only three possible phase patterns

Assume $g\ge600$. The anchor's bad steps include a progression of at least $L=\lfloor g/3\rfloor-1$ consecutive terms with index step $u^{-1}\bmod g$, by the centered-tick count. For any other spoiler $d$, its phases on those $L$ steps avoid a whole open arc of length $1/3$: the anchor was already the sole spoiler. After translating on the circle those phases progress by $s/g$, where $s\equiv d u^{-1}\bmod g$. The order of $s$ modulo $g$ exceeds 3. Otherwise the progression would visit every step residue of the active hand's period (at most 3), including one of its bad steps.

**Spacing lemma.** Under these conditions $Js\equiv\pm r\bmod g$ for $(J,r)$ equal to $(1,1),(1,2)$ or $(2,1)$.

1. Among $0,s/g,2s/g,3s/g$ two consecutive points in circular order are at distance at most $1/4$. Taking their difference gives $Js=kg\pm r$ with $1\le J\le3$, $0<r\le g/4$. Reversing the progression permits the plus sign. Divide out $\gcd(J,k)$, which also divides $r$. Thus $J,k$ are coprime.
2. Reading every $J$th term gives $K+1$ consecutive multiples of $r/g$, up to translation, where $K=\lfloor(L-1)/J\rfloor\ge g/9-2\ge g/10$. If $Kr\ge g$ these points leave no gap larger than $r/g\le1/4$ (use terms through $\lfloor g/r\rfloor$). This contradicts the missing third of a turn. Hence $r<10$.
3. Compare the sampled progression with $J$ continuous arcs. They start at the equally spaced points $ik/J$, $0\le i<J$, and extend forward by $r/(3J)$. In the index class $\ell\equiv i\bmod J$, the sampled points have positions $ik/J+(\ell/g)r/J$, $0\le\ell<L$. Every point of its continuous arc is within $r(J+2)/(Jg)\le30/g$ of a sampled point: the available $\ell/g$ have spacing $J/g$ and come within $(J+2)/g$ of both ends of $[0,1/3]$. Since the samples miss an open arc of length $1/3$, the continuous arcs leave a gap of length at least $1/3-60/g$. Their largest possible gap is exactly $\max(0,(3-r)/(3J))$. If $J+r\ge4$ this is at most $2/9$, while $1/3-60/g>2/9$ for $g\ge600$. This proves the lemma.

Apply the lemma to both other spoilers. After individual sign changes, which preserve all distances, their integer speeds and the anchor satisfy
$$
 2d_i=m_i u+b_i g,\qquad m_i\in\{1,2,4\},\qquad (m_u,b_u)=(2,0).
$$
At even-indexed handoffs $t=(1+12j)/(6g)$ their signed phases are $m_i x+b_i/12\bmod1$, with $x=u/(12g)+uj/g$. As $j$ varies, $x$ runs over an equally spaced mesh of $g$ points. Only $b_i\bmod12$ matters.

The boundary of each continuous condition $\|m_i x+b_i/12\|<1/6$ lies on the forty-eighths. Every open cell between adjacent boundaries of this fixed grid contains a mesh point since $g\ge600$. Exactly one condition must therefore hold throughout each open cell. Checking its midpoint suffices. Of the $3^2\cdot12^2=1296$ ordered choices for the other two $(m,b)$ labels, the following are all the possibilities up to exchanging those two hands. The full test is just counting how many of three integer residues are within 16 ticks on each odd ninety-sixth.

| Other two labels $(m,b\bmod12)$ | Multiply the handoff time by | Clearance at the ideal coordinate $x=1/12$, including the edge pair |
|---|---:|---:|
| $(1,3),(1,9)$ | 2 | $1/3$ |
| $(2,4),(2,8)$ | 3 | $1/2$ |
| $(2,6),(4,6)$ | 2 | $1/3$ |

Choose an actual mesh point nearest $1/12$. Its error is at most $1/(2g)$. After the indicated multiplication, each spoiler's distance changes by at most $3\cdot4/(2g)=6/g$. The two edge distances are fixed at $1/3$ or $1/2$. This constructs a time of clearance at least $1/3-6/g>2/9$ for **every** $g\ge600$. The cutoff provides slack for the spacing lemma. No bound on the input speeds is used.

## The finite range checks residue classes, including every lift

Three different sole spoilers require $g\ge3$. For each $3\le g<600$, take $Q=6g$. The edge residues on this grid are $\pm g$. Normalize one full-period spoiler residue by multiplying all speeds by a unit modulo $Q$. Its gcd with $Q$ is some $r\mid6$, since it is coprime to $g$, and it can be mapped to $r$. Indeed take the inverse of $u/r$ modulo $Q/r$ and lift to a unit modulo $Q$ by the Chinese remainder theorem. This operation permutes time numerators. A unit modulo 6 is $\pm1$, so the handoff set is also preserved, possibly exchanging orientations. Signs of individual speeds preserve their distance and bad steps. It is therefore enough to anchor at $1,2,3,6$ when coprime to $g$, and use signed representatives $1,\ldots,3g$ for the other speeds. All input speeds in a residue class share the calculation.

The verifier groups speeds by their exact bad-step sets. For each anchor it pairs a disjoint second set with the complement of their union. This generates exactly the active triples with that anchor. It checks all grid numerators up to reflection whose edge pair reaches $2/9$, namely those congruent to $2,3,4\bmod6$. The 2,495 anchored triples (with possible unit-equivalent representatives) have precisely these misses:
$$
 g=5,\qquad (2,6,8),\quad(3,6,9),\quad(3,9,12)\pmod{30}.
$$
Multiplication by 7 and individual signs identify the last triple with $(3,6,9)$. For example, on the clock $2,5,6,8,25$ the maximum on the thirtieths is $1/5$.

We close these exceptions on refined grids. Make both edge residues $+5\bmod30$ by signs. For each of their two classes of spoiler triples, enumerate **every lift** of the five residues to the listed denominator. The unit transformations above can be lifted to units on these grids, since there are no new prime divisors. The lifts need not obey additional speed restrictions for the test.

| Spoiler triple modulo 30 | Denominator | Edge-lift pairs and spoiler-lift triples checked | Cases below $2/9$ on the grid |
|---|---:|---:|---:|
| $(2,6,8)$ | 300 | $55\cdot10^3=55{,}000$ | 0 |
| $(3,6,9)$ | 240 | $36\cdot8^3=18{,}432$ | 0 |

For each lift the check intersects the five sets of numerators with $9|pd|_Q\ge2Q$, where $|\,\cdot\,|_Q$ means distance to zero modulo the **refined** denominator $Q$. The intersection is nonempty in every case. This completes the sharp six-hand bound.

## Connection to the roundtable’s deletion question

[Session 6](../../../../../research/scientific-dream-team/sessions/2026-12-03-what-a-general-proof-needs.md) measures each one-opponent deletion at the final clock’s ruler and asks what forces two such sets of times to meet. In this six-hand class the theorem gives an interval common to **every** deletion. At our witness the full clock has at least $2/9-1/6=1/18$ of a turn to spare. If $M$ is the largest opponent speed in the original units, changing time by at most $1/(18M)$ changes any distance by at most $1/18$. Thus all hands clear the six-hand ruler throughout a closed interval of length $1/(9M)$ centered on the witness (modulo one period). The roundtable’s unrestricted question also allows intersections consisting only of endpoints.

## Why proceed to seven hands

For $N>6$ with exactly three active sole spoilers of an eligible pair's whole schedule, normalize using the gcd of the pair and the three **active** opponents. Ignore any spectators for this period count. Let $G$ be the edge gcd on that scale. The argument above gives two full-period spoilers; let the remaining period be $H\mid G$.

A full-period bad set has length at least $2G/N-1$, measured in number of steps, in an arithmetic progression with unit step. If $H<G$ this length must be strictly less than $H$: otherwise the full-period spoiler visits every step modulo $H$ and necessarily overlaps a bad step of the other active spoiler. Thus $H\ge2G/N$, which also holds if $H=G$. A spoiler of period $k$ covers at most $2/N+1/k$ of the steps, by counting integers of a fixed residue in an open interval. Since the three fractions sum to one,
$$
 1\le\frac6N+\frac2G+\frac1H\le\frac6N+\frac{2+N/2}{G},
 \qquad G\le\frac{N(N+4)}{2(N-6)}.
$$
At seven hands this gives $G\le38$. Direct enumeration of those periods for every unit edge coefficient modulo 7 leaves precisely the following active periods:
$$
 (3,3,3),\quad(2,4,4),\quad(5,5,5),\quad(3,6,6),\quad(9,9,9).
$$
Their normalized common schedule lengths are 3, 4, 5, 6 and 9. A seventh hand that clears the original handoffs must still be accounted for at any proposed escape. The seven-hand period list describes the active obstruction. A sharp full-clock clearance for that class is the next question.

## Reproduction and review boundary

Run `python3 check_three_spoiler_two_ninths.py --direct` in this directory. Its second implementation reads the physical phases at every step to cross-check the faster progression masks for all periods below 600. It also checks unrestricted anchor choices for $g\le20$, the refined grids, the continuous table, large-period controls and the sharp example. Period size one million in the control still describes **six hands**. The small program and the analytic large-period reduction are both part of this proof. The spacing lemma and the normalization are natural targets for independent review.
