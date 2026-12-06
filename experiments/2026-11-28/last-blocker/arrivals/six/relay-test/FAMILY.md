# A family attaining the earliest return at every size from six onward

**Elementary proof candidate, awaiting independent review.** For every integer $q\ge6$, there exists a common-start race with $2q$ runners at clearance $1/(2q)$ in which the observer is blocked throughout two consecutive safe intervals of the slowest of $q$ local opponents. The runner closing the first interval returns at position $q-2$ in the second. The other $q-1$ moving opponents stay clear throughout those intervals. In this family the observer's full-period best clearance is $1/2$.

## Construction with specified phases

Use the time units of the [return inequality](PROOF.md). Put

$$r=q-5,\quad s=\frac{q-1}{q+1},\quad l=\frac{q}{q+1},\quad p=1-\frac{s}{q},\quad w=p-l=\frac{1}{q(q+1)}.$$

The desired orders are $H,B,G,D_1,\ldots,D_r,C,H$ and $G,B,D_1,\ldots,D_r,H,C,G$. The middle clocks must cover the gap between the same two arrangements on successive laps. At the limiting widths $P_H=P_G=s$, $P_B=P_C=1$ and $P_{D_i}=p$, the required middle stretch on the first lap starts at $1+2s$ and ends at $q-2-s$. On the second lap both ends shift earlier by $s$ in coordinates relative to that lap. The physical time displacement is $q-s$, exactly the period $qp$ of each middle clock. The stretch has length $rl$. Putting the middle exits $l$ apart leaves an overlap of $w$ per handoff. This spare width allows us to separate the speeds and cover all endpoints strictly.

Choose $t=1/(100q^5)$. The table gives the actual widths and the first selected exit $x$ on the first interval. Every exit is $x+kqP$ and its band is $(x+kqP-P,x+kqP)$.

| Clock | Width $P$ | First selected exit $x$ |
|---|---|---|
| $B$ | $1-t$ | $1+s-2t$ |
| $C$ | $1-2t$ | $qs+3qt$ |
| $D_i$, $1\le i\le r$ | $p-it$ | $1+2s+i l+w/2$ |
| $H$ | $s+2t$ | $s$ |
| $G$ | $s+t$ | $q+s-qP_G$ |

The widths strictly decrease in the table's order. The limiting differences $1-p=s/q$ and $p-s=1/q$ exceed the perturbations.

## Strict overlaps and the actual selected orders

At $t=0$, the exit lists relative to the starts of the two laps are

$$s,\ 1+s,\ 1+2s,\ (1+2s+i l+w/2)_{i=1}^r,\ qs,\ q-1,$$
$$s,\ 1+s,\ (1+s+i l+w/2)_{i=1}^r,\ q-2-s,\ qs,\ q-1.$$

At each end of the middle stretch the overlap is $w/2$, and between consecutive middle clocks it is $w$. Every successive exit separation, including the first exit's distance from the gap start, is at least $s-w/2>2/3$. Other periodic copies end outside $[0,q]$ in each lap's coordinates, with a margin of at least $s$. These bounds follow by subtracting or adding one clock period to the first or last listed exit of each clock. For example, the first lap's next $G$ exit is $q+s$, and the second lap's previous $H$ exit is $-1$.

In the displayed perturbation each relevant exit moves by at most $4q^2t$, including the nearest unused copy on each side (their indices relative to the first selected exit range from $-1$ through 3). Each width changes by at most $qt$. Consequently a positive middle overlap changes by at most $9q^2t<w/2$. Successive exits remain increasing, and two-apart exits remain more than one unit apart. The previously unused copies stay outside $[0,q]$. Thus an intervening runner cannot skip a prescribed handoff by offering a later exit while already active. The second exit of each lap also remains more than one unit from the gap start.

For the contacts that had zero slack, these are the exact *positive* margins after perturbation. At the left endpoint the margin is the time since entry. At the right endpoint it is the time until exit. At a handoff it is the preceding exit minus the next runner's entry.

| First lap | Margin | Second lap | Margin |
|---|---:|---|---:|
| $H$ active at start | $2t$ | $G$ active at start | $t$ |
| $H$ to $B$ | $t$ | $G$ to $B$ | $(q+1)t$ |
| $B$ to $G$ | $(q-1)t$ | $H$ to $C$ | $(3q-2)t$ |
| $C$ to $H$ | $(q+2)t$ | $C$ to $G$ | $t$ |
| $H$ active at end | $2qt$ | $G$ active at end | $qt$ |

This proves that the two specified words are the latest-exit handoffs, including both safe-interval endpoints. The first-lap closer $H$ appears at position $q-2$ on the next lap. [Exact rational verifier](family.py) · [Computational checks up to 64 local speeds](family.csv)

## Realizing the construction with integer speeds and a common start

For fixed $q$, all decisive inequalities above are strict. It is enough to approximate the relative periods and the phases at a slow safe-interval start. Let $Q=2q(2m+1)$ and choose $u=Q/2-1$ when $Q/2$ is even, or $u=Q/2-2$ otherwise. Then $u$ is odd and coprime to $Q$, and $A=u/Q$ tends to $1/2$. Choose the slow speed $a$ just above $Q^2$ in the residue class satisfying $au\equiv Q/(2q)\pmod Q$. It is odd and its phase at $A$ is exactly $1/(2q)$, so the safe interval starts there.

The target phase for a clock of width $P$ and reference exit $x$ is $1/(2q)-x/(qP)$ modulo one. Approximate it by an odd residue divided by $Q$, with circular error at most $1/Q$. Choose an odd integer speed $v$ in the corresponding residue class modulo $Q$ nearest to $a/P$, so $|v-a/P|\le Q/2$. Its phase at $A$ is the one chosen, and $a/v\to P$ as $m\to\infty$. The selected exits converge to the specified exits, and the finitely many relevant open-band comparisons hold for all sufficiently large $m$. The distinct speed order also persists.

Add the stationary observer and the $q-1$ odd speeds $1,3,\ldots,2q-3$. These guards stay clear across both gaps for sufficiently large $m$, since the entire time interval tends to $1/2$ and their speeds are fixed. At time $1/2$ every moving runner is exactly opposite zero, attaining the largest possible clearance. The [integer implementation](integer_races.py) verifies each actual handoff, reconstructs the closed safe arcs and independently merges open blocked arcs. [Integer-speed ledger](integer-family.csv)
