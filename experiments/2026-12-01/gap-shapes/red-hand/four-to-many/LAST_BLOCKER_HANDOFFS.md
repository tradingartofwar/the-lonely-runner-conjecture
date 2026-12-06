# What forces the last blocker to hand off?

The [boundary-opening analysis](BOUNDARY_OPENINGS.md) established Mission Control's pair eligibility test. Here we audit every candidate, including mirrors and multiple pairs at the same instant. We derive the exact role of a third hand's speed relation, prove that all eligible handoffs survive throughout a known infinite family of tight clocks, and exhibit arbitrarily large clocks where precisely the same pairs are all spoiled and red gets extra room.

Throughout, $N\ge4$ is the total number of hands, red is fixed, and speeds in the calculations are positive integer magnitudes relative to red. Distinct physical opponents can have the same magnitude. The census uses distinct magnitudes and red at zero. A clock is tight here when that red's best clearance is exactly $1/N$. With signed physical speeds, replacing a negative relative speed by its magnitude reflects its position without changing its clearance.

## From a short relation to a complete spoiler trace

For a proposed ordered pair $a,b$ set $g=\gcd(a,b)$, $A=a/g$, $B=b/g$. The pair can pin phases $+1/N,-1/N$ exactly when $N\mid A+B$. Then $A$ is a unit modulo $N$. Write $c=A^{-1}\bmod N$ in $1,\ldots,N-1$. The entire schedule in one period is
$$
 t_j=(c+Nj)/(Ng),\qquad 0\le j<g .
$$
The reverse orientation gives the reflected times. The two pinned hands swap the role of nearest blocker if all other hands clear: just before such a time $a$ is inside the ruler, and just after it $b$ is inside.

For any other speed $d$, let $e=\gcd(d,g)$, $h=g/e$, and $D=d/e$. The **smallest** positive multiple of $d$ expressible as an integer combination of $a,b$ is $h d$. Choose any representation
$$
 h d=m a+n b.
$$
It follows by substitution that $h d t_j\equiv(m-n)/N\pmod1$. Write $|z|_N=\min(z\bmod N,(-z)\bmod N)$. As $j$ varies the phase of $d$ visits all $h$ preimages of $(m-n)/N$ under multiplication by $h$, each equally often: its step size is $d/g=D/h$ and $\gcd(D,h)=1$. Therefore
$$
 \min_{0\le j<g}\|d t_j\|=\frac{|m-n|_N}{Nh}.
$$
The coefficient difference modulo $N$ is independent of the choice of $m,n$ because two representations differ by a multiple of $(B,-A)$ and $N\mid A+B$. This proves an exact individual rule: $d$ clears **every** candidate on this schedule precisely when $|m-n|_N\ge h$. When this holds for every other hand, the pair hands off successfully at all $g$ candidates. A supplied relation with a nonminimal positive multiplier still gives a sufficient lower bound by the triangle inequality.

To locate **each** failure, enumerate the integers $z$ such that
$$
 -h<z<h,\qquad z\equiv cD\equiv m-n\pmod N.
$$
For each such $z$, speed $d$ blocks exactly the step class solving
$$
 D j\equiv (z-cD)/N\pmod h .
$$
Indeed, $D(c+Nj)\equiv z\pmod {Nh}$ says that $d$ is less than one ruler from red. The strict endpoints retain exact equality as a success. Each $z$ gives one step residue, and the union across all opponents gives the complete failure set. For $h=1$ the hand's phase is fixed. A relation with $m-n\equiv0\pmod N$ in this case puts it on red at **every** handoff.

The distinction from the [short-relation rank theorem](GENERAL_PROOF_ATTEMPT.md) is important. A rank is a count of independent equations. The representation above always exists, but its coefficients need not be short. Here the coefficients and the pair on which an equation is evaluated specify an actual hand's clearance. A high rank alone does not predict whether there is an isolated equality moment or a strict opening elsewhere.

## Exact clocks and matched controls

In the four-hand clock $D=\{1,2,3\}$ the only eligible unordered pair is $1,3$. At $1/4$, the distances of hands 1 and 3 on their respective sides are both $1/4$, and hand 2 is at $1/2$. The roles reverse at $3/4$. In the nonconsecutive tight clock $D=\{1,3,4,7\}$ the handoffs are $1,4$ at $1/5$ and $3,7$ at $2/5$, and their mirrors. For the first pair $3=4-1$ and $7=2(4)-1$ force both other hands to be $2/5$ away. For the second pair $1=7-2(3)$ and $4=7-3$ do the same. Neither pair can be spoiled.

For the known tight eight-hand clock $D=\{1,4,5,6,7,11,13\}$, replace just 6 by 8 to form a control. These are all the eligible pairs. Each row includes both orientations.

| Pair | Candidate times | Original clock | Changed clock |
|---|---|---|---|
| 1, 7 | $1/8,7/8$ | Both survive | Speed 8 collides with red at both |
| 5, 11 | $5/8,3/8$ | Both survive | Speed 8 collides with red at both |
| 11, 13 | $3/8,5/8$ | Both survive | Speed 8 collides with red at both |

There are six oriented pair events and four distinct instants. For the first pair the changed equation is visible directly: $6=7-1$ fixes a gap of $2/8$, while $8=7+1$ fixes a gap of zero. On every row $g=1$, so a spoiler must be divisible by 8. No other hand is. Both clocks have six independent relations with coefficients at most 13, five of them identical on the shared six opponents (use speed 1 as reference). Yet after the change, all speeds are nonzero modulo three and $t=1/3$ gives clearance $1/3$. That is optimal because speeds 4 and 8 are in ratio $1:2$ (if $\|x\|>1/3$, then $\|2x\|<1/3$). Goddyn and Wong list the original eight-hand and five-hand clocks as tight. [Tight Instances of the Lonely Runner, p. 2](https://www.sfu.ca/~goddyn/Papers/063tight_lonely_runner.pdf)

Two controls exercise the step-by-step spoiler rule:
* For $N=6$, $D=\{1,2,5,6,10\}$, speed 6 blocks the $1,5$ pair at $1/6$ by a collision. For the $2,10$ pair, speed 1 blocks $1/12$ at signed distance $+1/12$, and speed 5 blocks $7/12$ at signed distance $-1/12$. Their mirrors have the same spoilers. These are all the pairs. Time $1/4$ gives strict clearance.
* For $N=6$, $D=\{5,35,42,70,175\}$, take the positive edge to be the smaller listed member of each pair. For pair $35,175$, speed 5 blocks exactly $j\equiv0,6\pmod7$, speed 42 blocks exactly $j\equiv4\pmod5$, and speed 70 never blocks. Among 35 steps there are eight spoiled by 5 alone, five by 42 alone, two by both and twenty by neither. For the only other pair $5,175$, speed 42 blocks just $j=4\pmod5$ and all others clear throughout. The ledger records both orientations and every individual spoiler, including two at the same step.

## An all-size class with no spoiled eligible handoffs

Start with $1,\ldots,N-1$ and replace each speed $r$ by $m_r r$, preserving distinct speeds. Assume that for each changed index ($m=m_r\ge2$), with $s=N-r$,
$$
 \gcd(r,b)>1\quad\text{for every integer }b=s,\ldots,ms-1 .
$$
Goddyn and Wong proved that this family is tight even when several runners are accelerated. Our deduction concerns **all arithmetically eligible pairs**, including candidates one might expect the other hands to spoil. [Goddyn–Wong's theorem as restated in Zhang, Theorem 5.1](https://arxiv.org/html/2608.13599v3#S5)

**The eligible pairs are exactly the unchanged complementary units $u,N-u$ with $\gcd(u,N)=1$. Every candidate survives.** There are $\varphi(N)/2$ unordered pairs and $\varphi(N)$ distinct times per period; $\varphi(N)$ counts the units modulo $N$. At each time precisely the two named hands touch the ruler.

First, an elementary bound on the changed residue is $0<ms\le N/2$, with equality possible only for $(N,r,m)=(8,6,2)$. Here are the details. Since $s$ is blocked by the gcd hypothesis, $s\ge2$. If $s\ge r$, the interval $[s,2s-1]$ contains an integer congruent to 1 modulo $r$, impossible. Hence $s\le r-1$. Since $r-1$ is coprime to $r$, $2s\le r-1$. Any integer $x\ge s$ coprime to $r$ forces $ms\le x$.
* For odd $r$, take $x=(r-1)/2$. For $r=2v$ with $v$ even, take $x=v-1$. Both choices are at least $s$ and below $N/2$.
* For $r=2v$ with $v$ odd and $s\le v-2$, take $x=v-2$, coprime to $2v$. Otherwise $s=v-1$. For $v\ge5$ the coprime integer $v+2$ belongs to $[s,2s-1]$, impossible. This leaves $v=3,s=2$, where the next coprime integer 5 forces $m=2$.

A changed speed is congruent to $-ms\pmod N$. Its residue is nonzero and a nonunit because $\gcd(r,s)=\gcd(N,s)>1$. No two changed speeds can sum to zero modulo $N$: their two positive offsets are each at most $N/2$ and only one index could attain equality. For a changed speed $mr$ and an unchanged speed $a$ to have sum divisible by $N$, the latter must equal $ms$. But then their normalized sum is
$$
 \frac{mr+ms}{\gcd(mr,ms)}=\frac{N}{\gcd(r,s)}<N .
$$
Thus such a pair also fails eligibility. Two unchanged speeds are both below $N$, so eligibility forces sum $N$ and gcd one. Every unit index is unchanged. At every candidate time $j/N$ with $j$ a unit, no speed is zero modulo $N$ and hence none can spoil it. The accelerated speeds are nonunits and cannot land on either adjacent tick. This proves the assertion and gives the surviving times without enumerating them.

For example $N=23{,}174$ admits simultaneous doublings of $N-2,N-4,N-8$. The checker independently enumerated the raw opposite-residue pairs, checked their normalized sums, and verified the residue condition for all opponents. It recovered 5,793 pairs and 11,586 surviving times. The three-doubling input is from [Zhang, Example 5.2](https://arxiv.org/html/2608.13599v3#S5).

## An all-size obstruction to using the same pairs or rank alone

For every even $N\ge6$ replace $N-2$ in the consecutive clock by $N$. The removed speed is a nonunit and participates in no eligible pair of the consecutive clock. Speed $N$ cannot form an eligible pair with any retained opponent, since their sum is nonzero modulo $N$. The eligible pairs are unchanged. Every single one is spoiled by the added speed $N$ at every candidate unit $N$th. Yet $t=1/(N-2)$ gives at least $1/(N-2)>1/N$, because $N-2$ was the only positive multiple of $N-2$ among $1,\ldots,N$.

This comparison can even start from a **nonconsecutive** tight clock for every $N\equiv2\pmod6$, $N\ge8$. Use speed $2(N-2)$ in the exceptional slot in the tight clock and $N$ in the strict clock. The former meets the acceleration condition ($N-2$ is divisible by both 2 and 3); the same complementary unit pairs are eligible in both clocks. At the $1,N-1$ pair the former hand is $2((N-1)-1)$ and the latter is $(N-1)+1$. The signed coefficients directly explain why the first clears and the second collides.

Consequently a proof for arbitrary clocks has to allow a strict alternative. Rank and the eligible-pair list can agree across opposite outcomes for arbitrarily large $N$. On the known tight family the specific relations rule out spoilers; we have no proof for every integer lineup that the absence of a strict time forces at least one unspoiled schedule. The surviving-pair assertion is automatic for a clock *already known* to be tight: its one-dimensional piecewise-linear clearance has opposing active slopes at a maximum of $1/N$. Showing all eligible schedules survive in a family, or deriving survival directly from its speeds, gives additional information.

## Reproduction and continuity

Run `python3 check_last_blocker_handoffs.py`. Add `--write-csv` to regenerate [the complete handoff ledger](handoff_spoilers.csv). The default run also checks that the saved ledger agrees with the regenerated rows. A row with a spoiler reports its step class and signed phase numerator modulo the listed common denominator $Ng$. Its absolute value is strictly smaller than the edge tick $g$. Multiple spoilers appear on separate rows for the same event. A blank spoiler records a surviving event.

The checker reidentified all 13 tight clocks in the previous 352,572-clock bounded panel by exact maximization before auditing their handoffs. All 58 oriented pair events across those clocks survived (56 distinct clock/time combinations). For the additional published acceleration examples it uses the proved tightness criterion. It also exercises the even matched controls through $N=300$. The [earlier boundary results](BOUNDARY_OPENINGS.md) and the [short-relation theorem](GENERAL_PROOF_ATTEMPT.md) remain the starting points for the general question.
