# Any fixed number of dispersed residue classes on a sufficiently large clock

**Theorem.** Fix integers $g\ge2$ and $k\ge2$. For all sufficiently large primes $p$ depending on $g,k$, take $n_0\ge7p/4$ distinct integer speeds in exactly $g$ residues modulo $p$ and in a common interval shorter than $p^2$. Add $k$ arbitrary distinct real speeds, different from the originals. Every hand $w$ has a positive time when every other hand has relative distance at least $1/(n_0+k)$ from it. The group sizes and their occupied places are arbitrary under these hypotheses. Since a class has at most $p$ places, $n_0\le gp$ automatically.

This extends the [compact balanced result](THREE_SPEED_GROUPS.md) to arbitrary locations and populations in the classes. The quantifiers fix the number of classes and newcomers before choosing how large $p$ must be. For specific million-hand counts use the [numerical four-class theorem and table](TWO_PRIME_OPENINGS.md).

Write $q=p^2$, $N=n_0+k$, $\rho=1/N$. The [far-observer proof](MANY_ARBITRARY_ADDITIONS.md) holds eventually at fixed $k$. In the [nearby exterior proof](THREE_SPEED_GROUPS.md) there are $g$ original representatives. For each $0\le s\le k-1$, the denominator bound $H(2p,s)=O_k(1+\log p)$ and the initial margin $\eta(g+s)>0$ imply that $z_s=\eta(g+s)/H(2p,s)-1/N$ is positive and $2(k-1-s)(1+1/z_s)=O_{g,k}(1+\log p)<N$ eventually. Only a nearby integer observer in an occupied original class remains. All original relative magnitudes are at most $5q/4$. Absorb the physical added differences and retain the period $B\le k^k$ from the finite-return lemma. Let $H$ count originals in the observer's class. Set
$$
 m=2g,\qquad \delta=1/(32g^2).
$$

## When the observer's class has at most $\delta n_0$ originals

Choose the smallest positive integer $b$ for which no opponent's nonzero absolute difference equals $p t b$, $1\le t<m$. Only the $H$ same-class originals and at most $k$ additions can interfere. Each excludes at most $m-1$ values of $b$, so
$$
 b\le(m-1)(H+k)+1 .
$$
This bound also makes $b<p$ eventually, since $H\le\delta n_0\le\delta gp$ gives $b/p\le(m-1)\delta g+o(1)<1/16+o(1)$. Thus $p\nmid b$.

Use $t=(a/b+Bj+x)/p$, with
$$
 1/(mbN)\le x\le X=33/(32mbN).
$$
Choose $a$ by simultaneous clearance for the nonintegral $|d|/(pb)$ from low-order additions with $p\mid Bd$, together with $1/\ell$ for every prime divisor $\ell$ of $b$. This makes $a$ coprime to $b$. The number of constraints is $r\le k+\log_2 b=O_{g,k}(1+\log p)$. The [simultaneous-clearance constant](MANY_ARBITRARY_ADDITIONS.md) satisfies $1/\eta(r)=O(1+r^2)$.

An old same-class difference is $ph$, $|h|\le5p/4$. If $b\nmid h$ it starts at distance at least $1/b$ and moves at most $(5p/4)X$. The required inequality is $1-(5p/4)bX\ge b/N$. It holds with room to spare: $(5p/4)bX\le165/(224m)$ and $b/N\le(m-1)\delta+o(1)$. If $b\mid h$, the absence condition gives $|h|\ge mb$, so $|h|x\ge\rho$ and $|h|X\le1-\rho$.

For the $j$-invariant low additions put $s=|d|/p$. If $s/b$ is integral then $s\ge mb$, so all offsets work when $sX\le1-\rho$. If $s/b$ is nonintegral the anchor supplied clearance at least $\eta(r)$, so all work when $sX\le\eta(r)-\rho$. The other frequencies exceed $(\eta(r)-\rho)/X$. The window has width $X/33$. The total excluded fraction is at most $2k\rho(1+33/(\eta(r)-\rho))=O_{g,k}((1+\log p)^2/p)<1$ eventually.

Each opposing class has physical diameter less than $q$. Its folded arc and the rotating additions together give the following upper bound on the fraction of rotations lost:
$$
 (g-1)\left(\frac{33p}{32mN}+\frac{2b}{N}+\frac1p\right)
 + \frac{k\lceil2p/N\rceil}{p}.
$$
The limiting upper bound is at most $(g-1)(33/(56m)+2(m-1)\delta)<1$ with the chosen $m,\delta$. Thus there is a surviving rotation. Whole-period shifts finish the high-order additions.

## When the observer's class exceeds $\delta n_0$

Choose a second prime in the interval
$$
 (1-\delta/2)n_0<b<(1-\delta/4)n_0 .
$$
For fixed $g$, the prime number theorem shows that the number of primes in this interval tends to infinity as $n_0$ grows. Indeed the difference of the two prime-counting functions is asymptotic to $(\delta/4)n_0/\log n_0$. [Prime number theorem, Theorem 1.2.10 in William Stein's number theory notes](https://www.maths.tcd.ie/pub/Maths/Courseware/NumberTheory/Stein.pdf)

Discard primes dividing the reduced numerators of low-order differences with $|d|\le p^2 n_0$. Each such numerator is at most $k^k p^2n_0=O_{g,k}(p^3)$, so each has at most a bounded number of prime factors of this size (all candidate primes exceed a fixed positive multiple of $p$). Some prime remains. It exceeds $5p/4$ eventually. For any low addition with $b\mid Bd$, the offset frequency $|d|/(bp)$ therefore exceeds $p$.

Use the two-index grid of the [finite proof](TWO_PRIME_OPENINGS.md) with $0\le y\le Y=\delta/(32p)$. Fix $J=\lceil8/\delta\rceil$. Since $g$ and $J$ are fixed, $J^{g-1}<p$ eventually. The box argument gives a nonzero $u$ with $|c_su|_p/p<1/J$ simultaneously for all opposing classes. Choose the row $1+Bbj\equiv u\pmod p$. The total fraction of offsets erased by low additions invariant along that row is at most $2k\rho(1+1/(pY))=2k\rho(1+32/\delta)<1$ eventually.

For all old hands the drift in folded units is at most $(5p/4)Y=5\delta/128$. In particular $1/J+5\delta/128\le\delta/8+5\delta/128<\delta/4<1-b/N$. Every rotating opposing original costs at most one final choice. The own-class gap after removing its single exceptional choice is at least $(1-5\delta/128)/b>1/N$. Opposing originals whose difference is divisible by $b$ start at distance at least $1/p$ on this nonzero row. Their drift at most $5\delta/(128b)$ leaves them clear since $b>5p/4$ and $N\ge7p/4$. Finally $b<N$ implies each rotating low newcomer costs at most two choices. The number left is at least
$$
 b-(n_0-H)-1-2k > (\delta/2)n_0-1-2k ,
$$
positive eventually. The final shift by a multiple of $B$ preserves all these clearances.

This proves the claim for all observers. At the level of the motion, the argument still depends on a common integral speed interval, residue structure, and a positive density of occupied speeds relative to $p$. Allowing the number of occupied classes to grow with the clock requires new uniform estimates; handling arbitrary speed configurations is a further question. This family theorem awaits external mathematical review.
