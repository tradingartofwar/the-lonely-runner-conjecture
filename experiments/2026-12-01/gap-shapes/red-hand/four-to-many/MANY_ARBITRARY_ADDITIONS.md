# How many independently chosen speeds can a two-column clock absorb?

For the million-original-hand clock, the bounds below allow **22 additional hands with arbitrary real speeds**. Each of the 1,000,022 hands can serve as red and gets its own qualifying time. More generally, **any prescribed finite number of free real speeds** can be added when the original two-column clock is sufficiently large. The proof also allows the number of independent additions to grow with the size of the original clock.

The two constraints on the old speeds matter. They occupy two remainder classes and have bounded physical span. Either column may be full, their sizes may differ, and the choice of occupied speeds inside them is arbitrary subject to the density condition. There is no size, sign, separation, or commensurability condition on the new speeds beyond all hands having distinct speeds.

This continues the [two-addition theorem](TWO_ARBITRARY_ADDITIONS.md) and the [small-clock experiment](ESCAPE_FROM_SMALL_CLOCKS.md). That experiment showed how a newcomer can erase any preset number of connected openings. Here the times are chosen after observing the speeds and choosing red.

## Statement and a worked clock

Let $p$ be prime, $q=p^2$, and take distinct integer original speeds in two residue classes modulo $p$ with physical span strictly less than $q$. Adjoin $k\ge2$ arbitrary real speeds, all distinct from each other and the originals. Let $N$ be the final count, $N\ge7p/4$. When the explicit inequalities below hold, for each choice of red speed $w$ there is a positive time $t$ at which $\|(v-w)t\|\ge1/N$ for every opponent $v$. The norm is distance to the nearest integer, in turns. All sufficiently large primes satisfy the inequalities for any fixed $k$.

At $p=500{,}009$ take 500,000 original speeds in each class, in one interval shorter than $p^2$. The inequalities hold for every $2\le k\le22$. Twenty-two is a sufficient count, with no claim of optimality.

To see an old grid disappear, take the original speeds $ip,1+ip$ for $0\le i<500{,}000$, red at 0, and add $q,2q,\ldots,22q$. Every newcomer sits on red at every grid time $j/q$. Nevertheless
$$t=(1+1/N)/p,\qquad N=1{,}000{,}022,$$
gives nearest clearance exactly $1/N$. The old positions are $i/N$ and $t+i/N$, and speed $p$ supplies equality. Since $2p=N-4$, new speed $hq$ has phase $hp/N$. For even $h=2j$ its distance is $4j/N$; for odd $h$ it is $1/2-2h/N$. The same rule for arbitrary additions below includes observers chosen from the newcomers.

## Two counting tools

A speed of magnitude $d>0$ spends at most $a(W+1/d)$ time in a prescribed circular arc of length $a$ during an interval of width $W$. Split into whole periods and a remaining part of one period. Also an open arc of length $a<1$ contains at most $\lceil pa\rceil$ positions of any rotated $p$-point grid. All forbidden arcs in the proof are open, so exact ruler equality qualifies.

Define $H(C,s)$ to be the first $h\ge2$ such that $\operatorname{lcm}(1,\ldots,h)>C^s$. For any list of at most $s$ positive integers of size at most $C$, some $2\le b\le H(C,s)$ divides none of them. Otherwise every candidate $b$ divides the product of the listed integers, contradicting the definition of $H$. Empty lists permit $b=2$.

### Simultaneously clearing nonintegral increments

Put $P_r=\prod_{\ell\le r,\ \ell\ {\rm prime}}\ell/(\ell-1)$ and $E_r=1/\max(4r+2,2rP_r)$ for $r\ge1$. Set $E_0=1/2$. For any list of at most $r$ nonintegral real increments $z_i$, some positive integer $a$ satisfies $\|az_i\|\ge E_r$ for all of them.

Start with $B=1$. While some remaining increment $Bz_i$ has finite additive order at most $r$ modulo one, multiply $B$ by that order and set that increment aside. All set-aside increments are now integral after multiplying by $B$. Previously set-aside increments stay integral under subsequent multiplications. The prime factors of $B$ are at most $r$.

First select a residue $a_0$ coprime to $B$. For a set-aside nonintegral increment of reduced denominator $d\mid B$, multiplying by a uniformly chosen unit modulo $B$ gives a uniform unit modulo $d$ after multiplication by its reduced numerator. This follows from reduction of units prime-power by prime-power. Among all nonzero residues modulo $d$, strictly fewer than $2dE_r$ lie at distance strictly less than $dE_r$ from 0. Thus the fraction of units spoiled by this increment is strictly less than $2E_r d/\varphi(d)\le2E_r P_r$. Even $r$ such constraints cannot exhaust the choices. With no set-aside constraints take $a_0=1$.

For each remaining increment, there is a positive step $h_i$ for which the $r+1$ phases $0,h_i Bz_i,\ldots,rh_i Bz_i$ are pairwise at least $1/(2r+1)$ apart. For rational order $d\ge r+1$, choose a step reaching $\lfloor d/(r+1)\rfloor/d$, which lies in $[1/(2r+1),1/(r+1)]$. For irrational increments the density of irrational rotation gives a step in the interior of that interval. Try shifts $B\sum_i j_i h_i$ with $0\le j_i\le r$. For fixed other indices at most one choice of $j_i$ puts its own phase in an open forbidden arc of length at most $1/(2r+1)$. The total bad fraction is at most $r/(r+1)$. This works for arbitrary starting phases and arbitrary dependencies among increments. Starting at $a_0$ proves the claim since $2E_r\le1/(2r+1)$.

We will also use the latter product of shifts by itself, preserving phases already made integral by $B$. The finite orders in this proof are denominators in lowest terms. Irrational increments always enter the product-of-shifts case.

## 1. Red in an original class, within $q/4$ of the original interval

This includes every original observer. Apply the order procedure with $r=k$ to the relative speeds $d$ of the other additions. Integral increments also get set aside, with order 1. Call the resulting two lists low and high. For the low increments $Bd$ is integral. Use
$$t=(a+Bj+x)/p,\qquad 0\le j<p,\quad x\in[1/N,2/(3p)].$$
Write $W$ for the width of this interval in $x$, so $W\ge2/(21p)$. For low increments with $p\mid Bd$, put $c=d/p$. Choose a positive integer $a$ giving $\|ac\|\ge E_k$ for all nonintegral such $c$, by simultaneous clearance. If there are none, choose 1.

An original same-class difference is $pc$ with $c$ an integer of absolute value between 1 and $5p/4$. Its relative phase reduces to $cx$. The absolute displacement lies between $1/N$ and $5/6$, so it clears for every $x$. This also handles low additions with integer $c$ in that range. Nonintegral $c$ with $|c|\le E_k p/2$ moves at most $E_k/3$ from the safe phase $ac$.

Each remaining $j$-invariant low addition has $|c|>E_k p/2$. The fraction of the $x$-interval it spoils is at most $(2/N)(1+1/(W|c|))\le(2/N)(1+21/E_k)$. The first set of bounds below leaves a common $x$. In the opposite old class the integer $a$ contributes a common rotation and the $x$ term gives an arc of width less than $2/3$ by the span bound. Its rotation as $j$ varies is a nonzero step modulo $p$ since $p>k$ and $p\nmid B$. The old arc rules out at most $p(2/3+2/N)+1$ choices. Each rotating low addition rules out at most $\lceil2p/N\rceil\le2$ more. Choose a surviving $j$. Finally the product of integer shifts by multiples of $B$ clears the high additions while preserving every old and low relative phase.

## 2. A nearby added red outside both original classes

Write the old classes as $c_1+p\mathbb Z$ and $c_2+p\mathbb Z$. This case includes any nonintegral red within $q/4$ of the old interval. All old differences from red have magnitude at most $T=2q$. Write $m=k-1$ and split red's $m$ companion differences $d$ into $s$ bounded ones with $|d|\le T$ and the rest.

Choose $b\le H(2p,s)$ dividing none of the nonzero integer quotients $|d|/p$ from the bounded list. Consequently no bounded $d/(bp)$ is integral. Both $(c_i-w)/p$ are nonintegral since red lies outside the two old classes. Choose a positive integer $a$ giving clearance $E_{s+2}$ simultaneously to these $s+2$ increments.

At $t_0=a/(bp)$, multiplying an old relative phase by $b$ gives exactly $a(c_i-w)/p$ modulo one. Thus each old hand has clearance at least $E_{s+2}/b$, using $\|by\|\le b\|y\|$. Each bounded companion has at least $E_{s+2}$. All these hands remain clear on the forward interval of width $E_{s+2}/(2bT)$. Each faster companion excludes a fraction at most $(2/N)(1+2b/E_{s+2})$. The second set of bounds leaves a surviving time. This step accounts for all the original speeds using just their two class representatives and their span.

## 3. A distant added red

Assume red is at distance $A\ge q/4$ from the old interval, and put $m=k-1$, $E=E_m$. Its absolute old differences all have the form $A+u$ with $u$ integral, $0\le u<q$. In particular their maximum is at most $5A$. Set $D=A$ if $A\le32q$ and $D=q$ otherwise. Choose $b\le H(32q,m)$ dividing none of the positive integral companion magnitudes at most $D$. Put
$$f=\min(1,10bE),\qquad R=b/f=\max(b,1/(10E)).$$
A companion is slow here if its magnitude $d<fD$. For all slow companions $d/b$ is nonintegral. Choose an integer $a\ge1$ giving all slow companions clearance at least $E$ at $t_0=a/b$. With none, take $a=1$.

* For $q/4\le A\le32q$, write $z$ for the centered residue of $bA t_0$. Shift from $t_0$ in the direction of the sign of $z$ (either sign when zero), by $y$ ranging from $1/(NA)$ to $1/(20bA)$. All initial old phases multiplied by $b$ have the same residue $z$. Their folded displacement magnitudes are between $b/N$ and $1/4$. The unwrapped magnitudes after moving away from zero therefore lie between $b/N$ and $3/4$, giving folded clearance at least $b/N$. The original hands clear. Slow companions move at most $f/(20b)\le E/2$. The physical time remains positive. For $N>120b$ its exact width $(1/20-b/N)/(bA)$ exceeds $1/(24bA)$. The fast companions together spoil at most a fraction $(2m/N)(1+24R)$.
* For $A>32q$, use a forward interval of width $W=1/(32bq)$. Slow hands move by at most $f/(32b)\le 5E/16$. All folded old relative phases differ from $bAt$ modulo one by less than $1/32$ throughout, since $bu t_0$ is integral. To clear them all, avoid the arc around zero of radius $b/N+1/32$ for this single phase. It spoils at most a fraction $(2b/N+1/16)(1+1/(bAW))<4b/N+1/8$. Each fast hand additionally spoils at most $(2/N)(1+32R)$. The combined loss is strictly below one under the bounds below.

These cases exhaust every choice of red. The argument in this last case only uses the span and integrality of the old speeds.

## Uniform inequalities and growth

The following strict inequalities suffice. Write $m=k-1$, $h=H(32p^2,m)$, and $R_*=\max(h,1/(10E_m))$. In addition to $p>k$ and $N\ge7p/4$, require:

* $N>2(2k+1)$, $N>2/E_k$, $2k(1+21/E_k)<N$, and $p(2/3+2/N)+1+2k<p$.
* For each $0\le s\le m$, put $h_s=H(2p,s)$. Require $N>2h_s/E_{s+2}$ and $2(m-s)(1+2h_s/E_{s+2})<N$.
* $N>120h$, $N>2/E_m$, $2m(1+24R_*)<N$, and $N/8+4h+2m(1+32R_*)<N$.

For fixed $k$, $H(C,s)=O(1+s\log C)$. Indeed every binomial coefficient $\binom{h}{j}$ divides $\operatorname{lcm}(1,\ldots,h)$: its valuation at a prime $\ell$ is a sum of at most $\lfloor\log_\ell h\rfloor$ zeros or ones by the factorial formula. The largest coefficient is at least $2^h/(h+1)$. These estimates give the stated $O$ bound with an absolute constant, also when $s$ varies. Further, $P_r\le r$ by comparison with the telescoping product over all integers 2 through $r$, so $1/E_r=O(r^2)$. It follows that all the inequalities hold eventually if $k^4\log p=o(p)$ and $N\ge7p/4$. In particular one can let $k$ grow, for example as $\lfloor p^{1/5}\rfloor$ for sufficiently large primes. The inequalities themselves give much sharper numerical results for particular clocks.

For the million-original-hand example with $k=22$, $N=1{,}000{,}022$. The near offset loss multiplied by $N$ is below 237,766, and the maximum new-class interval loss multiplied by $N$ is below 953,762. The middle-distance loss multiplied by $N$ is 623,994. The far-distance loss multiplied by $N$ is 959,456.75. Every bound is strict. The same uniform tests pass for $k=2$ through 21. For $k=23$ the displayed new-class interval estimate exceeds $N$. This identifies slack to investigate and imposes no mathematical upper bound on how many additions can work.

## Exact replay and scope

Run `python3 check_adaptive_additions.py`. The program verifies the size inequalities with rational arithmetic, 970 original- or added-observer witnesses on smaller clocks, and 440 simultaneous-return checks. The full-size replay verifies 30 witnesses directly against all 1,000,021 opponents, including all 22 added observers in the old-grid example, nearby fractional red, distant red, nested rational periods, and large signed magnitudes. Computational inputs are integers and rational numbers; the proof above includes irrational speeds by the irrational rotation step. The written result awaits external review.

[Verification](check_adaptive_additions.py) · [Finite returns and interval measure](adaptive_returns.py) · [Original-class observer](adaptive_near.py) · [Nearby exterior observer](adaptive_exterior.py) · [Distant observer](adaptive_far.py)
