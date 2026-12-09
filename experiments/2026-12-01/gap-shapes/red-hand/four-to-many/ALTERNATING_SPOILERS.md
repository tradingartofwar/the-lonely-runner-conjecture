# When two hands share every handoff

The [previous escape proof](FROM_SPOILED_TO_STRICT.md) treated a five-hand core where two different hands split the blocking. There is a restriction that holds at every size $N\ge7$. Two hands can erase an entire pair schedule, with neither capable of erasing it alone, only by taking alternate steps. This identifies another schedule on the same clock where both spoilers are a quarter-turn from red. We give a condition for the whole clock to clear there, two counterexamples to extending the condition, and a bound on how many other hands can be required to shut that schedule.

Use $N$ for the total number of hands and fix red. Speeds below are positive integer magnitudes after subtracting red's speed. The ruler is $1/N$. A hand spoils an exact handoff only at a distance **less than** the ruler. To prevent a **strict** opening a distance **equal to** the ruler also suffices.

## A rule for a pair of spoilers

Let $a,b$ be an eligible pair, so $g=\gcd(a,b)$ satisfies $N\mid(a+b)/g$. Put $A=a/g$, $B=b/g$, and let $c$ be the inverse of $A$ modulo $N$. The times when $a$ is on the positive ruler edge and $b$ on the negative edge are
$$
 t_j=\frac{c+Nj}{Ng},\qquad j=0,\ldots,g-1.
$$
Reflection gives the reverse orientation with identical distances for all hands. Suppose two other hands, with speeds $u,v$, together spoil every $t_j$ and neither spoils all of them.

**For $N\ge7$, $g$ must be even. Both $u$ and $v$ are odd multiples of $g/2$. One spoils exactly the even steps and the other exactly the odd steps.** In particular, a clean schedule with odd $g$ cannot be entirely closed by two newcomers unless one speed is a multiple of $Ng$.

To see this, for a spoiler $w$ write $e=\gcd(w,g)$, $h=g/e$, $D=w/e$. Its phases are $D(c+Nj)/(Nh)$ modulo one. A bad step must have a centered numerator $z$ with $-h<z<h$ and $z\equiv cD\pmod N$. Each such $z$ corresponds to one residue class of $j$ modulo $h$ because $D$ is a unit modulo $h$. Thus the blocked fraction is at most $\lceil(2h-1)/N\rceil/h$. This is the counting form of the [exact spoiler ledger](LAST_BLOCKER_HANDOFFS.md).

For $h=1$ the hand blocks all or none, with all occurring exactly when $Ng\mid w$. For $h=2$ it can block at most one parity. For $h=3$ it can block at most one step in three. For $h\ge4$ its number of bad step classes is at most $\lceil(2h-1)/7\rceil\le(2h+5)/7<h/2$. Consequently two proper blockers must each reach one-half and have disjoint bad steps. Only $h=2$ permits this, so $w=(g/2)D$ with $D$ odd for each. The argument analyzes a complete schedule of one pair. Different pairs may have different spoilers.

## What the split forces elsewhere

Examine the $g$ different times
$$
 s_j=\frac{2j+1}{2g},\qquad j=0,\ldots,g-1.
$$
At every one, $u$ and $v$ are exactly a quarter-turn from red. Each retained speed that is an odd multiple of $g$ is half a turn from red. In particular, both pinned hands have this property whenever $N$ is even, since $A+B$ must then be even and $\gcd(A,B)=1$. For odd $N$ this conclusion for the pinned hands requires $A,B$ both odd. The quarter-turn conclusion for the spoilers holds in either case.

Hence if every retained opponent is an odd multiple of $g$, erasing the pinned schedule by genuinely shared blocking forces clearance **exactly $1/4$** at every $s_j$. There is also room for one additional opponent of arbitrary speed $z$ beyond these hands, provided $2g\nmid z$. Either $z$ is an odd multiple of $g$ and sits halfway around, or it visits at least two equally spaced positions as $j$ varies. Among those positions at least one is at distance at least $1/4$. If $2g\mid z$, it instead collides at every $s_j$. When all other hands have speed at most $M$, moving forward from $s_0$ by $1/[4(z+M)]$ still gives clearance exactly $z/[4(z+M)]$, by the [distance-change argument](FROM_SPOILED_TO_STRICT.md). This suffices for a strict opening if $(N-4)z>4M$.

For example, take red zero and seven opponents $1,2,6,9,14,18,22$. The only eligible pairs are $(2,14)$ and $(14,18)$. They share the same four times. Speed 1 spoils $1/16,15/16$ and speed 9 spoils $7/16,9/16$. At $1/4$ or $3/4$ the spoilers are each one quarter away and every other opponent is halfway away. Red gets two rulers.

Two controls locate the hypotheses.

* Replacing 22 by 4 preserves the entire handoff ledger, including the identities of the spoilers. Speed 4 collides at both quarter-turn times. The same clock has a strict opening at $1/5$ with clearance $1/5$. Knowing which hands erased the old handoffs does not determine the behavior of every other hand on the new schedule.
* At $N=6$ take $3,4,9,20,28$. For $(4,20)$, with $g=4$, the four positive-edge steps are $(1+6j)/24$. Speed 3 spoils steps 0 and 1, and speed 9 spoils 2 and 3. They split into consecutive pairs. At every odd eighth one of them is only $1/8$ away. At $1/16$ the full clock gets $3/16>1/6$. Thus seven is the sharp starting size for the alternating rule as stated.

**An all-size family in which every exact handoff is genuinely shared.** For any $N\ge7$, put $B=2N-1$, use the retained magnitudes $2B$ and $2A_j$ with $A_j=1+2NBj$ for $0\le j\le N-5$, and include the two spoilers $1,v$, where $v=N+1$ for even $N$ and $v=N$ for odd $N$. There are $N-1$ distinct opponents. The only eligible pairs are $(2A_j,2B)$ in either order. Indeed, the raw sums of all other pairs are nonzero modulo $N$, whereas $\gcd(A_j,B)=1$ and $A_j+B\equiv0\pmod N$. Each schedule has $g=2,c=1$ when $2A_j$ is at the positive edge. Speed 1 spoils $1/(2N)$, speed $v$ spoils $(1+N)/(2N)$, and reflection supplies the other two times. All retained hands clear the original schedule, and at $1/4$ every retained hand is halfway around. The full clock has $N/4$ rulers at that instant. The proof is valid for arbitrarily large $N$.

## How many more hands must close the new times?

The following count applies to any denominator $Q\ge2$. For the schedule above take $Q=2g$ and retain its times $p/Q$ with $\gcd(p,Q)=1$. The spoilers still sit a quarter-turn away, since $p$ is odd. Many unrelated other speeds are allowed.

Let $p_1,\ldots,p_k$ be the first $k$ primes, with $k$ maximal such that their product is at most $N^2$, and set
$$
 P_N=\prod_{i=1}^{k}\frac{p_i}{p_i-1}.
$$
**If there is no multiple of $Q$ among the opponents, closing every strict opening on this primitive grid takes at least $\lceil N/(2P_N)\rceil$ opponents that obstruct at least one of its times.** Hands already known to clear this grid play no part in that count. The estimate is uniform in $Q$ and in the magnitudes of the speeds.

For a single speed $d$ put $h=Q/\gcd(d,Q)$. If $h=1$ it closes the whole grid. For $h>1$ the fraction it can close is exactly
$$
 \frac{2}{\varphi(h)}\,\#\{1\le r\le h/N:\gcd(r,h)=1\}.
$$
Indeed, reduction from the units modulo $Q$ onto those modulo $h$ has equal fibers, and multiplication by $d/\gcd(d,Q)$ permutes the latter. Uniform reduction follows prime power by prime power by the Chinese remainder theorem. This is the [earlier composite-grid formula](COMPOSITE_PAIR_GRIDS.md) with the endpoint included to detect **strict** clearance. The use of unit numerators is standard in the discrete formulation. [The Lonely Runner Conjecture turns 60, §3.1, equation (7)](https://upcommons.upc.edu/server/api/core/bitstreams/bf89a465-0012-4feb-a008-0b64430e1c1b/content)

For $h\le N^2$, discard the coprimality requirement in the numerator. The fraction is then at most $2h/(N\varphi(h))\le 2P_N/N$, since a number this size has at most $k$ distinct prime divisors and $p/(p-1)$ decreases with $p$.

For $h>N^2$, write $\omega(h)$ for its number of distinct prime divisors. Inclusion-exclusion on those primes puts the one-sided count at most $\varphi(h)/N+2^{\omega(h)-1}$. To see the error, replace each floor by its argument: only the $2^{\omega(h)-1}$ negative-sign terms can contribute a positive rounding error, each less than one. Also
$$
 \frac{2^{\omega(h)}\sqrt h}{\varphi(h)}
 =\prod_{p^a\parallel h}\frac{2p^{1-a/2}}{p-1}
 \le\sqrt{30}.
$$
The factors for $p\ge7$ are at most one, and the largest possible factors for $2,3,5$ multiply to $\sqrt{30}$. Thus the closed fraction is at most $2/N+\sqrt{30/h}<(2+\sqrt{30})/N$. For $N\ge7$ the primorial $2\cdot3\cdot5$ fits below $N^2$, so $2P_N\ge15/2>2+\sqrt{30}$. This proves the same bound for all $h$. Summing over possible blockers proves the claim even if their blocked times overlap.

At $N=1{,}000{,}000$ the last prime is 31, giving $P_N=86{,}822{,}723/13{,}271{,}040$. Thus a single opponent with speed divisible by $2g$ can collide at all the new times. In its absence at least **76,427 other hands** must obstruct the primitive times to remove all strict openings there. This is a necessary count. A million-hand clock can contain that many other opponents. For unbounded $N$ the required count grows: $P_N\le k+1\le 1+2\log_2N$ follows from $p_i\ge i+1$.

## Where this leaves the conjecture

A shared obstruction can force the two spoilers clear simultaneously on another grid. Other hands can still erase that entire grid, as the eight-hand replacement shows. The divisibility of any single full-grid spoiler and the count required of a distributed cover give two different explanations to test when that happens. A general proof must account for clocks where several hands obstruct the first schedule, as well as clocks with no eligible pair at all.

Run `python3 check_alternating_spoilers.py` beside the existing `check_last_blocker_handoffs.py`. The checker uses direct integer phases, enumerates all spoiler residues on 2,304 schedules, and recovers 3,024 unordered two-spoiler covers. It checks the example and both controls, the extra-hand rule, the family at every size from 7 through 200 and again at one million, 5,592 unit-density bounds, and the exact million-hand constant. The unbounded claims above follow from the proofs.
