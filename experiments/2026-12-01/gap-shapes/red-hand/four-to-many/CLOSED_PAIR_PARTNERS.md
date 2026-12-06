# How many partners must each hand have in a closed family of failed pairs?

A closed family is a nonempty collection of unsuccessful speed pairs which contains both replacements whenever a third speed blocks a tick where the paired hands clear. The [blocker-switch theorem](BLOCKER_SWITCH_REACHABILITY.md) shows that such a family exists exactly when red has no opening at the target. Here the target is one ruler, $1/N$, and all speeds are positive integer magnitudes relative to a fixed red. Equal magnitudes share one constraint. A partner of $v$ means a distinct speed $b$ for which the pair $\{v,b\}$ belongs to the family.

**Result.** At $N=1{,}000{,}000$, every speed in any closed family must have at least **76,427 distinct partners** within that family. This holds for arbitrarily large input speeds and uses no smaller-clock conjecture. Under the additional assumption of a smallest counterexample, every opposing speed must also occur as the sole blocker on a grid of a pair in the family. These are necessary conditions. A full million-hand clock could supply more than 76,427 partners per speed.

## Counting on the grid of the largest partner

Fix a participating speed $v$ and its numerically largest partner $b$. Put $q=v+b$. At every tick $j/q$ the pair has equal distances from red. If it clears, the pair's failure supplies at least one strict blocker $c$. Closure makes $c$ a partner of both $v$ and $b$. In particular $0<c<b<q$. Even another physical hand with speed divisible by $q$ could only block such a tick by becoming a larger partner, contrary to the choice of $b$. Thus on this grid the relevant speeds are all nonzero modulo $q$.

Restrict to ticks with $\gcd(j,q)=1$, called primitive ticks. For $d\not\equiv0\bmod q$, put $s=q/\gcd(d,q)\ge2$. On the primitive ticks, the phase of $d$ runs uniformly over the reduced fractions of denominator $s$. Indeed reduction from units modulo $q$ to units modulo its divisor $s$ is onto, with equal fiber sizes, and $d/\gcd(d,q)$ permutes the units modulo $s$. Surjectivity follows by choosing a lift coprime to the prime factors of $q$ absent from $s$ using the Chinese remainder theorem. The fraction of these ticks on which $d$ strictly blocks is exactly
$$
B_N(s)=\frac{2}{\varphi(s)}
\#\{1\le k\le\lfloor(s-1)/N\rfloor:\gcd(k,s)=1\}.
$$
The two signs are disjoint for $N\ge3$. Orders $s\le N$ contribute zero, including equality on the ruler.

Let $C$ be the common partners of $v,b$ and $D=\{v\}\cup C$. The paired speed $b$ has the same bad ticks as $v$ and needs no second entry. Every primitive tick is covered by $D$. Hence
$$
1\le\sum_{d\in D}B_N(q/\gcd(q,d)),\qquad |D|=1+|C|\le\deg(v).
$$
This is a necessary local inequality for every participating speed, including in a composite pair-sum grid. It retains the actual gcds and can be stronger than the uniform bound below. In particular every such largest-partner sum must exceed $N$.

## A speed-independent lower bound

For $s\le N^2$ the count gives $B_N(s)\le 2s/(N\varphi(s))$. Let $p_1,\ldots,p_k$ be the longest initial list of primes whose product is at most $N^2$, and write $P_N=\prod_{i=1}^k p_i/(p_i-1)$. Every $s\le N^2$ has at most $k$ distinct prime factors. The totient product then gives $s/\varphi(s)\le P_N$.

For $s>N^2$, put $x=\lfloor(s-1)/N\rfloor$ and let $w$ be the number of distinct prime factors of $s$. Inclusion-exclusion for integers coprime to $s$ gives
$$
\#\{k\le x:k\ge1,\ \gcd(k,s)=1\}\le x\varphi(s)/s+2^{w-1}.
$$
Replacing each floor by its argument in the divisor sum gives the main term. Only negative terms can increase the error above it, and exactly $2^{w-1}$ square-free divisors have negative sign. [Standard Möbius identities](https://dlmf.nist.gov/27.5)

The elementary estimate $2^w/\varphi(s)\le\sqrt{30/s}$ follows prime by prime. For $p^a$ exactly dividing $s$, the factor in $2^w\sqrt{s}/\varphi(s)$ is $2p^{1-a/2}/(p-1)\le2\sqrt{p}/(p-1)$. For $p\ge7$ this is at most one. The factors greater than one, for $2,3,5$, multiply to $\sqrt{30}$. Consequently
$$
B_N(s)\le 2/N+\sqrt{30/s} < (2+\sqrt{30})/N\quad (s>N^2).
$$
Combining both ranges gives the general degree bound
$$
\deg(v)\ge\left\lceil \frac{N}{\max(2P_N,2+\sqrt{30})}\right\rceil .
$$

At $N=10^6$ the initial list ends at 31. Its product is $200{,}560{,}490{,}130$, while including 37 gives $7{,}420{,}738{,}134{,}810>10^{12}$. Here $P_N=86{,}822{,}723/13{,}271{,}040$ and $2P_N>2+\sqrt{30}$. The ceiling is **76,427**. Equivalently, on that one pair's primitive ticks at least 76,426 *other* hands must take a turn as blockers when the pair clears: in the covering argument $C$ can be restricted to hands which actually do so. The number is a lower bound whose optimality is open.

## What smaller clocks force

Suppose every one-opponent deletion clears the original target and the full clock has a closed failed family $F$. This hypothesis follows for a smallest fixed-red integer counterexample, since deleting an opponent gives a smaller clock with the stronger ruler $1/(N-1)$. Such a minimal counterexample also has distinct relative magnitudes: otherwise deleting a redundant magnitude preserves all distance constraints. Interpret $F$ as a graph on speeds.

For each speed $d$ there is an edge of $F$ omitting $d$. To see this, any pair $a,b$ can clear on its own grid: in lowest terms its phase grid has denominator $(a+b)/\gcd(a,b)\ge3$, and its maximum distance is at least $1/3$. At such a tick a failed pair has a blocker, and closure supplies a triangle. At least one edge of the triangle omits $d$.

Start from such an edge and run the [reachability theorem](BLOCKER_SWITCH_REACHABILITY.md) on the clock with $d$ removed, at the original target. Every permitted switch along the deletion path also exists on the full clock and stays in $F$. At the first grid tick clearing the deletion, the pair still fails on the full clock. **Speed $d$ is the sole blocker there.** Both switches to $d$ lie in $F$. This proves that every speed participates, and every speed has its own sole-blocker witness inside each closed family. This part uses the deletion hypothesis; the degree estimate does not.

## Overlap that the single-hand counts miss

For $2\le k\le N/2$, if two effective speeds are $d$ and $\pm kd\bmod q$, their shared bad fraction on primitive ticks is exactly $B_{kN}(q/\gcd(q,d))$. Whenever $\|dj/q\|<1/N$, its $k$-fold multiple traverses at most half a turn, so the second hand blocks exactly when $\|dj/q\|<1/(kN)$. This common fraction can be subtracted in the covering inequality for each disjointly matched pair of speeds.

For a seven-hand example take red zero and opponents $1,2,3,5,6,9$. Use the pair $6,9$. On the fifteenths the primitive numerators up to reflection are $1,2,4,7$. Speed 1 blocks numerators $1,2$, and speed 2 blocks $1,7$. The others clear every primitive tick. Adding the two single-hand fractions gives one, just enough to cover the grid on paper. Their overlap is $1/4$, and tick $4$ survives. At $4/15$ the six distances are $(4,7,3,5,6,6)/15$, giving $1/5$ of a turn. The next arithmetic question is what amount of overlap a closed family must spend across its many required partners.

## Checks

Run the [exact checker](check_closed_pair_partners.py) with Python 3. It compares the unit-count formula with all primitive ticks in 42,834 cases and checks the overlap identity in 19,418 cases. As a control, seven physical hands with speeds $0$ through $6$ are tested at the deliberately longer target $1/6$. Every deletion clears that target, the full clock fails, and all 15 starting pairs generate closed families satisfying the participation and local-cover tests. At the actual $1/7$ ruler the same clock clears at $1/7$. The million-hand assertion uses the analytic bound and exact rational arithmetic, with no simulated million-hand clock.
