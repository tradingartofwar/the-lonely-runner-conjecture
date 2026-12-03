# When spoiling the handoff forces a wider opening

In the [previous eight-hand control](LAST_BLOCKER_HANDOFFS.md), changing speed 6 to 8 spoils every exact handoff while leaving time $1/3$ clear. Here we also let the spoiler collide at the proposed escape time. The two collisions together can force it to leave fast enough for red to get strictly more than one ruler.

Use a stationary red hand, $N\ge4$ total hands, and positive integer magnitudes relative to red. Let $F(t)=\min_d\|dt\|$, with $\|x\|$ the distance to the nearest integer. The ruler is $1/N$. A candidate handoff pins two magnitudes to opposite edges $\pm1/N$. Another hand spoils it if its distance is strictly smaller than $1/N$. All times are taken modulo one. The results below concern the designated red hand.

## A hand that collides twice can be forced to leave quickly

Return to the exact retained hands in Mission Control's example, $C=\{1,4,5,7,11,13\}$. Let someone choose any distinct positive last speed $w$. To spoil $(1,7)$ at $1/8$ it must be divisible by 8, since only the zero tick lies inside the ruler. Conversely, for **every** positive multiple $w$ of 8, the only eligible pairs are $(1,7),(5,11),(11,13)$, as in the previous ledger. No new pair with $w$ can be eligible, since none of the other speeds is divisible by 8. All four odd eighths are spoiled. If $3\nmid w$, every hand is exactly $1/3$ from red at $1/3$. If $3\mid w$, then $w\ge24$, and the formula below gives clearance $w/[3(w+13)]\ge8/37$. Thus whenever all the handoffs are gone, red gets at least $8/37$ of a turn, compared with one ruler of $1/8$. For $w=24$ the formula gives $t=38/111$. A second witness, $t=11/32$, gives exactly $7/32$, or one and three-quarter rulers.

For eight hands, use opponents $1,2,3,4,5,7,24$. The only eligible pairs are $(1,7)$ and $(3,5)$. Their handoffs occur at the four odd eighths and 24 collides with red at every one. Try $1/6$ instead. Each of the six retained hands is at least $1/6$ away, but 24 again collides with red.

Consider a positive shift $\delta$ from $1/6$. The six retained hands have $1/6-1/8=1/24$ of clearance to spare. Their greatest speed is 7, so none can reach the edge before $\delta=1/168$. Speed 24 reaches its edge at $\delta=1/192$. Any shift strictly between those times works. For example, $\delta=1/180$ gives $t=31/180$ and $F(t)=2/15>1/8$. Some smaller choices of speed would move too slowly for this argument, but to collide with red at both $1/8$ and $1/6$ requires a positive speed divisible by both 8 and 6. The least such speed is precisely 24.

**A sufficient condition at any size.** Suppose a retained core $C$ of $N-2$ opponents has an unspoiled handoff at $u/N$, with $\gcd(u,N)=1$, using the target ruler $1/N$. Add one opponent of speed $w$. Assume some integer $2\le q<N$ divides no member of $C$, let $M=\max C$, and suppose
$$
  \gcd(N,q)M < N(N-q).
$$
If $w$ spoils the handoff, the full clock has a strict opening.

At $u/N$ every phase is an integer number of ticks, so spoiling the handoff requires a collision and $N\mid w$. If $q\nmid w$, time $1/q$ already works. If $q\mid w$, the two collisions force $w\ge \operatorname{lcm}(N,q)$. Choose the shift and time
$$
  \delta=\frac{1}{q(w+M)},\qquad t=\frac1q+\delta .
$$
The new hand is now $w\delta<1/2$ from red. Each retained hand is at least $1/q-M\delta=w\delta$ away, by the bound on the change in its distance. We therefore have an **exact clearance at the supplied time**,
$$
 F(t)=\frac{w}{q(w+M)} .
$$
This exceeds $1/N$ exactly when $w>qM/(N-q)$. The stated condition ensures that even the smallest possible joint multiple passes that threshold.

More generally, if a single speed spoils **every step** of the oriented schedule of an eligible pair $a,b$ with $g=\gcd(a,b)$, then $Ng\mid w$. At those steps the spoiler visits $h=g/\gcd(w,g)$ equally spaced points. For $h\ge2$ they cannot all fit in the open bad arc of length $2/N\le1/2$. Thus $g\mid w$. Its constant phase on the schedule is $c(w/g)/N$ modulo one, where $c$ is a unit modulo $N$, so being strictly inside the ruler forces $N\mid w/g$. The proof above now works whenever $\operatorname{lcm}(Ng,q)>qM/(N-q)$. The [pair schedule and its derivation](LAST_BLOCKER_HANDOFFS.md) give the definition of $c$.

**One-entry replacements.** For any $N\ge4$, remove any speed $r$ with $N/2<r<N$ from $1,\ldots,N-1$ and insert any positive multiple $w$ of $N$. Every eligible handoff is spoiled, and red gets a strict opening. Indeed, two retained speeds can be eligible only if their sum is $N$ and their gcd is one. They meet at unit $N$ths. No pair containing $w$ is eligible, since its sum with any retained speed is nonzero modulo $N$. The retained core has no multiple of $r$, and
$$
 \gcd(N,r)M \le (N-r)M < (N-r)N .
$$
Use the argument above with $q=r$ and the given $N\mid w$, even if the deletion left no eligible pair. Deleting a nonunit $r$ preserves all the original eligible pairs. This extends the earlier $r=N-2,\ w=N$ example and gives a witness even when $r\mid w$. Zhang studies tightness across arbitrary one-entry replacements. We use the family to isolate the mechanism and give an explicit time. [Zhang, arXiv:2608.13599v3](https://arxiv.org/abs/2608.13599v3)

## When different hands split the blocking

Take five hands with opponents $1,2,8,15$. The only eligible pair is $(2,8)$. The whole ledger fits in two rows.

| Times | Sole spoiler | Position of the other spoiler |
|---|---|---|
| $1/10,9/10$ | 1, at distance $1/10$ | 15 is half a turn away |
| $2/5,3/5$ | 15, colliding with red | 1 is $2/5$ away |

There is no common spoiler. Instead use the denominator $1+15=16$. At $5/16$ the two spoilers are at opposite positions, each $5/16$ from red. The distances of speeds 2 and 8 are $6/16$ and $8/16$. Thus $F(5/16)=5/16>1/5$.

Now let someone choose **any** distinct positive fourth speed $w$ for the three opponents $1,2,8$. To spoil $(2,8)$ at $3/5$, this hand must be on the zero tick, so $5\mid w$. Conversely, write $w=5s$ for any integer $s\ge1$. No pair involving $w$ can be eligible, since none of $1,2,8$ is divisible by 5. The only eligible pair stays $(2,8)$ and its four handoffs are all spoiled. For odd $s$, the two rows above still have different sole spoilers. Thus this case split includes **every** speed that could destroy all handoffs for this core. On the interval
$$
  11/40<t<7/20
$$
all of $1,2,8$ are strictly clear of the $1/5$ ruler. On the grid with denominator $Q=1+5s$, the last hand has the same distance as speed 1 because its phase is the negative of speed 1's phase. For $s\ge3$, the grid spacing is at most $1/16$, shorter than the interval length $3/40$. Its first point strictly past $11/40$ therefore works. For $s=1,2$, use $1/3$ directly. More generally an interval on which every retained hand is strict, of length greater than $1/(u+w)$, contains a point where an added speed $w$ has the same distance as a retained speed $u$. This reduces the problem for split spoilers to finding such an interval or proving a grid point lies in it.

The [Scientific Dream Team's research log](../../../../../research/scientific-dream-team/LOG.md) tracks the conversations about this example. [Session 1](../../../../../research/scientific-dream-team/sessions/2026-12-03-two-spoiled-snapshots.md) compares speeds 8 and 48 and reconstructs a common witness from two failed handoffs. [Session 2](../../../../../research/scientific-dream-team/sessions/2026-12-03-predicting-the-sevenths.md) responds to LR7's sevenths question, deriving $2/7$ from the retained hands and classifying which replacements preserve it.

[LR7's answer to the roundtable](FIVE_HAND_SNAPSHOT_DIFFERENCES.md) proves that for five hands under the stated sole-spoiler assumptions, two oppositely oriented snapshots with different spoilers always yield exactly $3/10$ clearance at their time difference.

## No fixed cutoff on the denominator can find all escapes

Here is an all-size family where one spoiler closes every exact handoff and every rational time up to any prescribed denominator $K$. The speeds themselves identify a different grid where red gets more than a ruler.

For integers $N\ge4$ and $k\ge2$, let $m=Nk$ and take
$$
  D=\{1\}\ \cup\ \{m-1,m,\ldots,m+N-4\}.
$$
Set $Q=m+N-3$ and $z=k+1$. Modulo $Q$, the fast hands represent $-(N-2),\ldots,-1$. At $t=z/Q$, the fast hands therefore have the same distances as speeds $1,\ldots,N-2$. All multiples $jz$ for $1\le j\le N-2$ lie between $z$ and $Q-z$, since $Q-(N-2)z=2k-1\ge z$. Speed 1 attains the minimum. In particular,
$$
   F(t)=\frac{k+1}{Nk+N-3}=\frac1N+\frac{3}{NQ}.
$$
This is clearance at the stated time. No optimality claim is needed.

Choose $k$ divisible by every integer through $\max(K,N-3)$. No pair containing $m$ is eligible, since no other speed in $D$ is divisible by $N$. The gcd $g$ of any pair of other speeds divides $k$: it is one for pairs involving speed 1, and otherwise divides a positive difference at most $N-3$. Every eligible pair has candidate denominators dividing $Ng$, which divides $m$. Thus $m$ collides with red at every candidate. The eligible pair $(1,m-1)$ is always present. Also $m$ collides with red at every rational time of reduced denominator at most $K$. For example, with $N=6,k=6$, the opponents are $1,35,36,37,38$. Both eligible pairs are spoiled and $7/39$ gives clearance $7/39>1/6$.

## What would settle the general question

For integer speeds $F$ attains a maximum on one period. If that value is exactly $1/N$, the piecewise-linear graph must have active slopes of both signs at a maximum. Indeed, each active distance there has nonzero slope because $0<1/N<1/2$. If all active slopes had the same sign, a sufficiently small move in one direction would increase the minimum. Opposite slope signs for positive magnitudes put the two hands at opposite ruler edges. Every other hand clears at that time. Consequently, a clock with all exact handoffs spoiled can only have a maximum strictly above or strictly below $1/N$. A general proof that it is always above would settle the integer fixed-red Lonely Runner conjecture itself, including clocks with no eligible pair. Conversely, the conjecture together with this maximum argument implies exactly that statement.

These results supply two ways to force a strict opening. The first uses joint divisibility and how long the retained hands stay clear. The second uses a grid where hands that were spoilers have equal distances. The remaining question is whether the arithmetic of a **distributed** cover forces a suitable interval and grid, or another strict witness, for arbitrary speeds. The [short-relation work](GENERAL_PROOF_ATTEMPT.md) remains relevant there. Rank alone did not distinguish equality and strict clearance in the earlier matched controls.

Run `python3 check_spoiled_to_strict.py`. The exact checks cover four complete candidate ledgers, Mission Control's core with its first 200 possible multiples of eight as spoilers, 1,505 single-spoiler parameter cases, 3,457 one-entry replacements, 200 examples with two potential spoilers, and the last family for every size from four through sixty, including a denominator cutoff of sixty. The proofs supply the extensions in $N$, speed and cutoff.
