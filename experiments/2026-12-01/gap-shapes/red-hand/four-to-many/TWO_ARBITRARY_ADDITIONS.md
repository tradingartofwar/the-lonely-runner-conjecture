# Two unrestricted real speeds on a bounded two-class clock

Start with distinct integer speeds in two residue classes modulo a prime. Add two independently chosen real speeds. Even when both additions erase every old grid witness for the same observer, the following argument supplies a qualifying time for each hand.

**Theorem.** Let $p\ge101$ be prime. Suppose the original integer speeds occupy at most two residue classes modulo $p$ and lie in an interval of length $L<p^2$. Add any two real speeds $u,v$, with all speeds distinct. Write $N$ for the final number of hands and assume $N\ge7p/4$. For every observer $w$ there exists a positive time $t$ such that
$$\|(s-w)t\|\ge 1/N\qquad\text{for every other speed }s.$$
Here $\|y\|$ is the distance from $y$ to the nearest integer, in turns. Equality gives one full ruler. Different observers may use different times. A common translation or nonzero scaling of every speed preserves the conclusion after the corresponding change of frame or time unit.

For $p=500{,}009$, take 500,000 original speeds in each class, in any common interval of span less than $p^2$. This gives **1,000,002 hands** after the additions. The theorem also permits unequal column sizes and a completely occupied column. At most $p$ original speeds can lie in one column, so the lower bound on $N$ forces two nonempty columns.

## The moving clock in two coordinates

Write $t=(j+x)/p$, with $0\le j<p$ integral. Two speeds differing by $pd$ have relative phase $dx$ modulo one. Holding $x$ fixed therefore freezes the observer's own column relative to red. Turning $j$ through its $p$ choices rotates the opposite column through all $p$ grid positions as a group. Its physical span bounds the width of the arc we must move past red. This replaces one constraint per original hand by a bound for each column.

We use two counting facts. An open arc of length $a<1$ excludes at most $\lceil pa\rceil$ positions of a rotated $p$-point grid. On an interval of width $W$, the measure of $x$ for which $dx$ lies in a prescribed arc of length $a$ is at most $a(W+1/|d|)$ for $d\ne0$. To see the second bound, split the interval into full periods of length $1/|d|$ and a remainder. Even the remainder contributes at most one full period's excluded measure.

## Integer additions

Throughout this part $u,v$ are integers. Write $q=p^2$, take the original interval to be the physical hull of the old speeds, and let $\rho=1/N$.

### 1. Red belongs to an old class and is within $q/4$ of the old interval

This includes every original observer. Every original relative speed has magnitude at most $5q/4$. Choose
$$x\in I=[1/N,2/(3p)],\qquad W=|I|\ge2/(21p).$$
Any opponent differing from red by $pd$ with $1\le |d|\le5p/4$ has $\rho\le |d|x\le5/6$. Thus all original opponents in red's column clear, as do any additions in that range. Each larger same-column addition removes at most $(2/N)(W+1/p)$ from $I$. There are at most two. Their combined fraction of $I$ is at most
$$\frac4N\left(1+\frac1{pW}\right)\le46/N<1.$$
Choose a surviving $x$.

All original opponents in the other column occupy an arc of width at most $Lx/p<2/3$ before rotating $j$. Their common rotation has a nonzero step modulo $p$, so at most $p(2/3+2/N)+1$ choices can place any of them closer than $\rho$. Each added opponent outside red's residue class forbids at most $\lceil2p/N\rceil\le2$ further choices. Since $2p/3+2p/N+5<p$, some $j$ works. The bound applies to each original observer using the same two-coordinate rule. On the million-original-hand example, for each surviving $x$, at most 333,345 of the 500,009 choices of $j$ are forbidden (the upper bound before rounding down is below 333,346). **At least 166,664 rotations survive** for that observer. This count concerns integer additions. For nonintegral additions the return argument below supplies separate witnesses.

### 2. Red is an addition in a previously unused residue class

If the other addition is in a different residue class from red, take $t=1/p$. Otherwise write $D=v-u$, a nonzero multiple of $p$.

When $|D|=p$, use $t=1/2+j/p$. The new pair stays half a turn apart. Within each original class there are at most two initial relative positions by parity, and each rotates in a nonzero step modulo $p$. Each of the four positions can exclude at most two $j$'s. At least one of the $p$ choices survives.

When $|D|\ge2p$, use $t=1/(N|D|)+j/p$. The pair stays precisely one ruler apart. Each original column begins in a relative arc of width at most $L/(N|D|)<p/(2N)$. Enlarge it by $1/N$ at each end. Its length is less than $(p/2+2)/N<1/3$. Each column forbids at most $\lceil p/3\rceil$ choices. Two columns together cannot cover all $p$.

### 3. Red is an addition outside and at distance at least $q/4$ from the old interval

This argument works for any residue of red. Let $A$ be its distance to the nearest old speed, let $B=A+L$ be its distance to the farthest, and let $\delta>0$ be its distance to the other addition. All old relative speeds have the same sign and $B\le5A$.

* If $\delta\ge A/4$, every $t\in[1/(4B),1/(2B)]$ places the absolute old displacements between $1/20$ and $1/2$. Over this interval the companion travels at least $\delta/(4B)\ge1/80\ge2/N$. A closed interval this long in phase cannot fit inside a single open forbidden component of width $2/N$.
* If $\delta<A/4$ and $\delta\ge4L$, start at $t_0=1/(2\delta)$ and shift by at most $1/(2A)$ to place the nearest old speed exactly opposite red. The companion then remains at least $3/8$ away. The old relative phases span at most $L(t_0+1/(2A))\le1/8+1/32=5/32$ from the nearest one's position. They all clear.
* Otherwise $\delta<A/4$ and $\delta<4L<4p^2$. Choose an integer $b$ with $2\le b\le N/6$ that does not divide $\delta$. At $1/b$ the companion is at least $1/b$ away, and every old hand either coincides with red or is at least $1/b$ away. Move forward by $1/(NA)$. The absolute displacements of the old phases are between $1/N$ and $5/N$. Old coincidences now clear, and each other old hand retains at least $1/b-5/N\ge1/N$. The companion moves less than $1/(4N)$.

For the last case, if $101\le p<3000$, the primes through 23 are all at most $N/6$ and their product $223092870$ exceeds $4p^2$. At least one does not divide $\delta$. For $p\ge3000$, put $s=\lfloor p/10\rfloor$. The integers $s,s+1,2s+1$ are pairwise coprime, the largest is at most $N/6$, and their product exceeds $2(p/11)^3>4p^2$. Again one of them works.

These three cases cover every red hand in the integer problem.

## Real additions

Integer time shifts preserve the original integer hands' positions. They also give a small choice of distinct positions for each nonintegral increment.

**One increment.** Every $\alpha\notin\mathbb Z$ has a positive integer $k$ with $\|k\alpha\|\ge1/3$. If $d=\|\alpha\|<1/3$, take $k=\lceil1/(3d)\rceil$, giving $kd\in[1/3,2/3)$. Otherwise take $k=1$. Thus one of two trial positions avoids any arc of length strictly less than $1/3$.

**Two increments.** For any nonintegral $\alpha$ other than a half-integer, some multiplier $m$ gives three positions $0,m\alpha,2m\alpha$ pairwise at least $1/5$ apart. If $\|\alpha\|>2/5$, first double the increment to obtain a nonzero distance below $1/5$. For distance $d<1/5$ multiply by $\lceil1/(5d)\rceil$. The resulting distance lies in $[1/5,2/5]$, which gives the stated spacing. For a half-integer use the two positions at distance $1/2$.

Given two nonintegral increments $\alpha,\beta$, take all integer shifts $i m_\alpha+j m_\beta$ indexed by the two lists. For any starting phases, with $j$ fixed at most one $i$ is bad for the first increment, and with $i$ fixed at most one $j$ is bad for the second. The bad fractions add to at most $1/2+1/3<1$ whenever at least one list has size three. This uses $2/N<1/5$, and it even applies when the increments are rationally dependent.

### One integral and one nonintegral addition

Temporarily replace the nonintegral addition by a spare distinct integer and use the integer theorem. An original or integral added observer keeps that witness or shifts it by an integer from the one-increment argument to clear the nonintegral speed. The latter speed itself can be red at a positive integer time when all integral hands coincide and it is at least $1/3$ away.

### Two nonintegral additions, original observer

Use an old-safe time from the integer theorem with two spare integers. Apply the two-increment return argument unless both added speeds are half-integers. In that exceptional case let $D=v-u$, a nonzero integer. We will find an old-safe time $t$ with
$$\|Dt-1/2\|\ge 2/N.$$
If both $t$ and $t+1$ failed, different added hands would have to block the two trials, since each shifts by half a turn. At $t$ one would be strictly within $1/N$ of red and the other strictly within $1/N$ of the opposite point. Their relative phase would be strictly within $2/N$ of $1/2$, a contradiction.

Use the interval $I$ from the integer proof, screening only original speeds. When $p\nmid D$, the half-turn restriction removes at most $\lceil4p/N\rceil\le3$ choices of $j$, leaving room after the opposite column. If $p\mid D$, put $d=D/p$. For $|d|\le p/2$, $|d|x\le1/3$ throughout $I$ and the half-turn restriction holds. For $|d|>p/2$, the excluded fraction of $I$ is at most
$$\frac4N\left(1+\frac2{pW}\right)\le88/N<1.$$
Pick a surviving $x$, then rotate the opposite column away as before. This proof works with a fully occupied opposite column.

### Two nonintegral additions, added observer

If $u$ and $v$ have different fractional parts, consider red at $u$ at integer times. The old hands coincide. The two required increments are $u$ and $v-u$. Both are nonintegral and they cannot both be half-integers because their sum is $v$. The two-increment argument starting at zero supplies a time. Interchange $u,v$ for the other red choice.

If the fractional parts agree, call that part $\alpha\ne0$ and put $D=v-u\in\mathbb Z\setminus\{0\}$. Integer time shifts preserve the new pair's separation and rotate red past fixed old positions.

* For odd $D$, choose an odd positive $J$ with $\|J\alpha\|\ge1/4$. If $d=\|\alpha\|<1/4$, choose the first odd $J$ with $Jd\ge1/4$, so $Jd<3/4$. Otherwise take 1. At $t=J/2$ all old hands are at 0 or $1/2$. Both new hands are at least $\|J\alpha\|/2\ge1/8$ from these positions and opposite one another.
* For even $D$ with $p\nmid D$, take $t=k/p$, where $k$ is an inverse modulo $p$ of the difference of the two original residue classes. The old positions are adjacent on the $p$-grid, and the new pair has separation at least $1/p$. The old arc enlarged by $1/N$ at each end has length $1/p+2/N<1/3$. An integer shift from the one-increment argument clears the selected red hand.
* For even $D$ with $p\mid D$, we have $|D|\ge2p$. At $t=1/(N|D|)$ the new pair is exactly one ruler apart. The entire original clock is in an arc of length at most $L/(N|D|)$. After enlargement its length is less than $(p/2+2)/N<1/3$. The same one-increment argument clears red.

This completes the proof for both real speeds. The use of finite returns handles irrational additions directly.

## An old grid with every opening erased

For a concrete million-original-hand example, take $kp$ and $1+kp$ for $0\le k<500{,}000$, set red at 0 and add $q$ and $2q$. At every old grid time $j/q$ both additions land exactly on red. Move to $t=(1+1/N)/p$. The other speeds $kp$ then have phases $k/N$, and speeds $1+kp$ have phases $t+k/N$. Each clears red. The added phases are $p/N$ and $16/N$ modulo one, since $2p=N+16$. The speed $p$ is exactly $1/N$ away. The new time can therefore meet the bound with equality even after the entire old grid has failed.

## Scope and replay

The two unrestricted choices cost no hypotheses on size, sign, rationality, or separation beyond distinctness. The span and residue restrictions apply to the original speeds. The proof for an original red gives a quantitative answer to how many openings two additions can cover. Other observers sometimes need a different time construction. Extending the assertion to a third unrestricted red hand or an arbitrary original lineup requires further argument.

Run `python3 check_two_additions.py` in this directory. The default replay checks all observers in the specified small fixtures, then selected observers against every hand in the million-original-hand clock. It uses integer cross-multiplication to verify the actual nearest distance, including equality. Irrational speeds are covered by the proof. The executable witnesses accept integers and exact fractions. The recorded replay passed 10,980 observer checks across 60 small lineups and 14 witnesses against all 1,000,001 opponents apiece on the large clock, including the displayed boundary witness.

[Integer witnesses](two_integer_additions.py) · [Real return witnesses](two_real_returns.py) · [Exact verification](check_two_additions.py) · [Previous one-addition theorem](ARBITRARY_LAST_SPEED.md)
