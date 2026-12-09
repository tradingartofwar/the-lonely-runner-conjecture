# The empty positions identify which runners a clock leaves behind

All $N$ runners start together, their integer speeds are distinct, and each runner may use a different time. Fix an odd prime $N<p<2N$. Record the occupied residues $S$ of the **original labelled speeds** modulo $p$, their multiplicities, and the empty positions $H=\mathbb F_p\setminus S$. A common shift of all speeds just translates this picture.

Earlier project work used missing signed residues for a **designated** runner. This representation keeps the same empty positions for **all** runners. It asks which labels a single clock can certify, what shape its exceptions must have, and what extra information about the actual speeds can repair a failed grid. [Prior single-observer work](../answer-transfer/select-interval/FURTHER.md)

**Status.** The mathematical arguments here are AI-assisted proof candidates pending independent mathematical review. The complete finite census and sampled physical checks below are OBSERVED. The sumset bound and progression rigidity have classical precedents in the Cauchy–Davenport and Vosper theorems. Priority for this runner interpretation is OPEN. [Classical sumset results](https://isa-afp.org/entries/Cauchy_Davenport_Vosper.html)

## One hole pair certifies one label

For a runner with residue $x$, another runner of the same residue prevents every $a/p$, $1\le a<p$, from being a witness. Suppose $x$ occurs once. One tick is too close and two ticks are enough, because $1/p<1/N<2/p$. At time $a/p$, the two forbidden neighboring seats are empty precisely when $x-a^{-1}$ and $x+a^{-1}$ belong to $H$. Consequently

$$
x\text{ has a }p\text{-grid witness}\quad\Longleftrightarrow\quad 2x\in H+H.
$$

Since $x$ is occupied, its two contributing holes must differ. If $h_1+h_2=2x$, set $a=(h_1-x)^{-1}\bmod p$; this gives clearance at least $2/p$. For example, with residues $S=\{0,1,2,3\}$ modulo 7, the holes 4 and 5 have midpoint 1; the corresponding time $5/7$ certifies runner 1.

Cauchy–Davenport gives $|H+H|\ge\min(p,2|H|-1)$. Any hole itself belongs to $(H+H)/2$. Hence among singleton residues at most $\max(0,p-2|H|+1)$ can miss. When $p=2N-1$, a repeated residue implies $|H|\ge N$; **every singleton label then has a grid witness**, while every label in a repeated residue collides on the grid. This is a genuine limitation on all-observer coverage.

## With distinct residues, two misses force one shape

Assume $p=2N-1\ge5$ and all $N$ residues are distinct. At most two observers miss. If $x$ misses, $H$ contains exactly one member of every pair $\{x-u,x+u\}$, $1\le u\le N-1$. Write $f(z)=1_H(z)$. Then
$$
f(z)+f(2x-z)=1-[z=x].
$$
If $y\ne x$ also misses, composing their two reflections gives a translation with step $d=2(y-x)$ and
$$
f(z+d)-f(z)=[z=x]-[z=2x-y].
$$
The nonzero step $d$ visits every position. Starting at $f(x)=0$, the indicator increases once, after $x$, and decreases once, after $2x-y=x+(N-1)d$. Therefore $H=\{x+d,\ldots,x+(N-1)d\}$ with successive step $d$. Its complement $S$ is an arithmetic progression with endpoints $y$ and $x$. Conversely, for every unordered pair $\{x,y\}$ this choice gives those two misses: relative to $x$, the sumset of the holes has step indices $2,\ldots,2N-2$, omitting exactly 0 and 1 (the doubles of the two centers after subtracting $2x$). This counts each two-miss lineup exactly once.

For fixed $x$, choose one of each opposite pair to be a hole. There are $2^{N-1}$ lineups with $x$ missed. Double-counting exceptional observers now gives the complete census of $N$-element residue subsets:

| Observers missed by the grid | Number of residue subsets |
|---:|---:|
| 2 | $\binom p2$ |
| 1 | $p2^{N-1}-2\binom p2$ |
| 0 | $\binom pN-p2^{N-1}+\binom p2$ |

These counts include translated and dilated lineups. For a quick filter, let $s$ range over $S$. At a missed $x$ the differences squared exhaust the nonzero quadratic residues, whose sum is zero in $\mathbb F_p$ for $p\ge5$. Hence $N x^2-2(\sum s)x+\sum s^2=0$ in that field. Only the roots require a separate test for failure of the grid; a root alone does not establish failure. For 1,000 runners, $p=1999$ is prime. With all speeds distinct modulo 1999, at least 998 observers receive strict witnesses from this single grid.

## A failed grid can still supply a time

For this step take $p=2N-1\ge7$, distinct residues, and a missed observer $x$ (use its actual speed $v_x$ when forming differences). Retain the positive magnitudes $w_i=|v_i-v_x|$. Reflecting each negative relative speed preserves that runner's distance at every time. Skewness of the hole pattern guarantees that these magnitudes occupy every signed class $\{u,-u\}$ exactly once. Write $M=\max_i w_i$, let $a$ be the least positive inverse of $M$ modulo $p$, and propose

$$
t_* = \frac{a}{p}+\frac{1/N-1/p}{M}.
$$

At $a/p$ the fastest opponent has positive tick 1. At $t_*$ it reaches exactly $1/N$. Every other distance can change by at most $1/N-1/p$, since every magnitude is at most $M$. A runner starting at least three ticks from the observer therefore stays at least $4/p-1/N\ge1/N$ away at $t_*$. Only the runner of magnitude $u$ on folded tick 2 requires checking:

* If $au\equiv+2\pmod p$, its phase advances from $2/p$ to at most $2/p+(1/N-1/p)=1/p+1/N\le1-1/N$, so it passes.
* If $au\equiv-2\pmod p$, its distance decreases from $2/p$ by $u(1/N-1/p)/M$. It passes exactly when $(N-1)u\le M$.

Thus success or failure of the specified shift requires one signed rival and one speed ratio after identifying the two speeds. Equality counts. The actual unbounded speeds are indispensable: residues alone cannot decide the size of the displacement. This time is one qualifying witness when it passes; earliest time is a separate question.

For consecutive integer speeds $0,1,\ldots,N-1$ and observer zero, the negative-tick rival has magnitude 1 and meets the ratio exactly. With speeds $(0,8,9,10)$ and $p=7$, the shift to $29/40$ gives clearance $1/5<1/4$. Here $u=8$ and $M=10$. The same observer has clearance $4/9$ at $1/18$. Even trying the analogous single-runner shift with each possible choice of magnitude can fail. All five choices fail for speeds $(0,19,21,39,46,51)$ and $p=11$; $1/114$ is a true witness with clearance $1/6$.

## Other clock sizes and isolated equality

For any integer $q\ge2$, retain occupied positions modulo $q$, multiplicities, and the holes. Put $r=\lceil q/N\rceil-1$. At a reduced time $a/q$, multiplication by the unit $a$ sends a unit step $d=a^{-1}\bmod q$ to one tick. A singleton observer $x$ has a witness on this primitive grid exactly when there is a unit $d$ such that **all $2r$ positions $x\pm d,\ldots,x\pm r d$ are empty**. If $r=0$, the singleton condition suffices. When $q$ is a multiple of $N$, the positions at signed offset $(q/N)d$ can be occupied, because equality passes. The two-hole midpoint is the case $r=1$.

For integer speeds this gives a complete, finite reformulation per observer. If any witness exists, the first time in a period is the beginning of a nonempty closed safe component. At that time some positive relative magnitude $w$ first enters its allowed arc on the current lap, so $t=(Nk+1)/(Nw)$ for an integer $k$. This also holds for singleton components. In reduced form the denominator therefore divides $Nw$ and is divisible by $N$. It suffices to test the empty-position condition at divisors of these $Nw$ that are multiples of $N$, over the actual opponents of the observer. This reduction can still be expensive and does not guarantee that any candidate passes.

Equality changes the possible clocks. For speeds $0,1,2,3$ the stationary observer's only safe moments in a period are $1/4$ and $3/4$. Every prime-denominator grid misses both. Any general result using holes has to accommodate these composite-denominator witnesses.

## Reproduction and controlled comparison

From this directory run `python -B roles.py` to regenerate [the complete scores](roles-results.json). The census compares hole midpoints with independently computed forbidden sets for every numerator using direct circular distances. All **1,157,524 observer queries across 118,911 residue subsets** agreed, and all two-miss cases had the required progression endpoints. Some smaller field sizes had already been examined during development. These are exhaustive checks of a finite formula. The new lift panel uses the separate seed and generation order in the [frozen protocol](PROTOCOL.md).

Each row below comprises 128 sampled integer lifts for a designated reference whose entire grid fails. Every proposed shifted time was checked against every actual speed using exact fractions. The earlier three-jump rule seeks a first time; the one-rival rule seeks a valid time. The comparison counts successful witnesses for each, without equating their guarantees or computational costs.

| Total runners | One-rival shift | Prior three jumps | Both | Shift only | Neither |
|---:|---:|---:|---:|---:|---:|
| 7 | 74 | 125 | 73 | 1 | 2 |
| 10 | 78 | 122 | 72 | 6 | 0 |
| 16 | 71 | 121 | 69 | 2 | 5 |
| 22 | 70 | 117 | 64 | 6 | 5 |
| 1,000 | 68 | 117 | 59 | 9 | 2 |
| **Total (640)** | **361** | **602** | **337** | **24** | **14** |

The prime requirement and repeated-residue roles place limits on the census. The frozen shifts also have explicit failures even with distinct residues. The open step is to cover such exceptional observers or change the clock in a way that provably terminates at a witness for every lineup.
