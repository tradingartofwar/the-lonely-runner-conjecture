# Missing relative speeds in the three-group clock

**Follow-up.** The [reciprocal-grid proof](RECIPROCAL_MIDPOINT.md) now covers all three-class populations and spreads at these million-hand parameters with 2 through 22 independent real additions. This note gives an earlier construction used in that investigation.

For one million original hands divided as evenly as possible among three groups, **the hands may now occupy any places in each group**. All three groups can extend from one end of the available speed range to the other. We can add between 2 and 22 independently chosen real speeds, and every hand gets a moment with at least one average gap on each side. The times can depend on the red hand.

## Exact scope

Let $p=500{,}009$, $q=p^2$. Take one million distinct integer speeds in a common interval of length strictly less than $q$, occupying exactly three residues modulo $p$. Add $2\le k\le22$ arbitrary distinct real speeds different from the originals. Let $N=1{,}000{,}000+k$. For every speed $w$ there exists $t>0$ such that $\|(v-w)t\|\ge 1/N$ for every other speed $v$, provided either of these conditions holds.

- The three residues have no modular midpoint. This is the [previous theorem](THREE_SPEED_GROUPS.md).
- The residues are $r-c,r,r+c$ modulo $p$, with $c\ne0$, and **at most 464,324 originals occupy the middle residue $r$**. The two outer counts may be arbitrary. This condition includes every balanced triple, for any choice of labels. The limit is sufficient and has no known converse.

A [second result](COMMON_SLOT_BAND.md) removes the middle-population restriction at $k=22$ when all new speeds lie in a single translate of $q\mathbb Z$. The translate can be real and each hand may select its own integer.

## The clock that lost both sets of candidate times

Use old speeds $0,p$ in the middle, and $1+ip$ and $p-1+ip$ for $0\le i<499{,}999$ in the outer groups. Mark 0 red. At the [previous offset](THREE_SPEED_GROUPS.md) the original opponents erased all 500,009 rotations. Add $q,2q,\ldots,22q$. These hands coincide with red at every time on the backup grid $j/q$.

There is a simple exact escape. Put $a=(p-1)/2$ and take
$$t=\frac{a}{23p}=\frac{250004}{11500207}.$$
Multiplying the phase of an outer runner by 23 gives $\pm a/p$ modulo one. Consequently each original outer distance is at least $a/(23p)$, with equality at speed 1. The other middle hand has phase $a/23$. The 22 new hands run through the nonzero residues modulo 23 in their phases because $23$ divides neither $p$ nor $a$. Thus the exact nearest gap is $t$, over 21,739 rulers. The general argument below chooses a denominator using the speeds actually present.

## A missing speed gives an alternative observation time

The previous theorem already handles outer-class red, red in an unused class, noninteger red, and red at distance at least $q/4$ outside the old speed interval. It remains to treat an integer red $w$ in the middle class, old or new, at distance less than $q/4$ from the interval. Write $R=\max_{v\text{ old}}|v-w|\le5q/4$, $\rho=1/N$. Every nonzero old middle difference is $ph$ with $0<|h|\le5p/4$.

Reflect the differences in the $-c$ group by changing their signs. Distance to the nearest integer is invariant under this operation. Both outer groups now belong to the **same** nonzero residue $c$. Their combined relative speeds run from $d_-$ to $d_+$, with $D=d_+-d_-\le2R$.

Use times $t=(Bj+a/b+x)/p$ with $j=0,\dots,p-1$. The [finite-return lemma](MANY_ARBITRARY_ADDITIONS.md) provides a positive integer $B$ with prime factors at most $k$. Added differences $d=v-w$ divide into those with $Bd\in\mathbb Z$ and the remaining high-order directions. Whole time shifts by integer multiples of $B$ will clear all high-order directions at the end while preserving the other clearances. This includes irrational differences. For $Bd\in\mathbb Z$ with $p\nmid Bd$, at most $\lceil2p/N\rceil$ rotations are forbidden for each $d$. For the other low-order differences write $u=|d|/p>0$. Their phases modulo sign are $u(a/b+x)$ independently of $j$.

For $b<p$, consider all such nonintegral $u/b$, and also $1/\ell$ for each distinct prime $\ell\mid b$. There are at most $k+6$ increments, since the product of the first seven primes exceeds 487,000. Choose a positive integer $a$ by the [simultaneous-clearance lemma](MANY_ARBITRARY_ADDITIONS.md) so that every listed increment multiplied by $a$ has distance at least $E=\eta(k+6)$ from the integers. In particular $\gcd(a,b)=1$.

Multiplying the phases of the reflected outer hands by $b$ puts them all on one arc of width at most $Dbx/p$. Indeed their relative speeds differ by multiples of $p$, so the $Bj$ and $a/b$ contributions agree after multiplication. The arc rotates by $bBc/p$ per step, visiting all $p$ grid rotations since $p$ is prime and $p\nmid bBc$. Keeping the entire arc at distance at least $b\rho$ from zero is sufficient for the original phases to clear $\rho$. If $0\le x\le X$, the number of rotations lost to all outer originals is therefore at most
$$\left\lceil DbX+2pb/N\right\rceil.$$
Here and below equality at the edge of a forbidden arc is safe. We reserve a further $k\lceil 2p/N\rceil$ choices for rotating additions.

### First choice of denominator

Try the smallest $1\le b\le240{,}000$ for which no opponent has absolute difference $pb$ from red. Choose $L=1/(2bN)$, $X=33/(64bN)$ and $x\in[L,X]$. An old middle $h$ with $b\nmid h$ starts at distance at least $1/b$, and moves at most $|h|X\le(5p/4)X\le1/b-\rho$. For $b\mid h$, absence of the slot gives $|h|\ge2b$, hence $|h|L\ge\rho$ and $|h|X\le1-\rho$.

An added $u$ with $u/b$ integral has $u\ge2b$ and clears the entire window when $uX\le1-\rho$. An added $u$ with $u/b$ nonintegral clears throughout when $uX\le E-\rho$. Thus every remaining offset constraint has $u>(E-\rho)/X$. In an interval of width $W$, a frequency $u$ excludes at most a fraction $2\rho(1+1/(uW))$, by counting full periods and the remaining fraction of one period. Since $X/(X-L)=33$, the total excluded fraction is at most $2k\rho(1+33/(E-\rho))<1$.

For $b\le k+1$ use $D\le5q/2$. For the smallest missing $b>k+1$ every slot $1,\ldots,k+1$ has an occupant, so at least one is original. Its speed lies within $(k+1)p$ of red. The old span is less than $q$, whence $D\le2(q+(k+1)p)$. The rotation count is positive in both cases.

### Second choice of denominator

If no first-choice slot remains, try $250{,}005\le b\le487{,}000$. Require that no original middle opponent has $b\mid h$, and no added relative quotient $u$ equals $mb$ for $1\le m\le4000$. Use $0\le x\le X=1/(100bp)$. Every original middle opponent starts at distance at least $1/b$ and moves at most $1/(80b)$. Every nonintegral $u/b$ again starts at distance at least $E$. For the remaining offset obstacles, either $u>(E-\rho)/X$ or $u>4000b$. Their total excluded fraction is at most
$$2k\rho\left(1+\max\{1/(E-\rho),100p/4000\}\right)<1.$$
Use $D\le5q/2$ for the folded arc. The [exact checker](check_midpoint_folds.py) verifies both offset inequalities and all rotation budgets for each $k=2,\ldots,22$. Across the entire range, the first choice leaves at least 177,685 or 2,148 rotations in its two cases. The second leaves at least 474. These are after reserving the individual rotating additions. The final integer shifts in the finite-return lemma give the asserted red-hand witness.

## Why some denominator survives

There are 476,996 candidates across the two ranges. Each original middle opponent can disqualify at most one. In the first range it can disqualify only $b=|h|$. In the second range the multiplier can only be 1 or 2, since $|h|\le5p/4$. The intervals for the first range, the second range and twice the second range are pairwise disjoint.

An added opponent can disqualify at most one first-choice denominator. To disqualify any second choice its $u$ must be an integer at most $487000\cdot4000$. The ratio of the largest to smallest second-choice denominator is less than 2. Two such divisors of $u$ cannot have the same odd part, since one would be at least twice the other. Hence there are at most as many as the number of divisors of the odd part of $u$. The maximum divisor count for any odd integer up to 1,948,000,000 is 576. To verify exhaustiveness, sort the prime exponents in decreasing order and assign them to consecutive increasing odd primes. This minimizes the product for that exponent multiset and preserves its divisor count. The checker enumerates all such products within the bound by exact recursion. The odd number 1,527,701,175 attains 576. A newcomer spoiling a first-choice denominator has $u\le240000$, too small to affect any second choice. Each newcomer therefore disqualifies at most 576 candidates across both ranges combined.

If $H$ originals occupy the middle and red is original, at most $H-1$ other originals and $k$ newcomers can disqualify candidates. If red is added the counts are $H$ and $k-1$. Since $476996-22\cdot576=464324$, both cases leave a denominator when $H\le464324$. A given observer with more middle hands is also covered whenever the search finds an admissible denominator with a positive rotation budget. Establishing all-red coverage for every larger middle group with independent unrestricted newcomers remains open here.

Run `python3 check_midpoint_folds.py` and `python3 alias_band.py` from this directory with assertions enabled. The uniform inequalities and divisor enumeration use exact arithmetic. The replays evaluate the actual circular phase of every opponent at each reported test time; the mathematical argument supplies the real-speed and all-observer quantifiers. Both family results await external mathematical review.
