# Two opposite openings on the reciprocal grid

**Fourth-group follow-up.** The [fourth-group opening test](FOURTH_OPENINGS.md) gives all-red results for a symmetric triple and a fourth remainder, together with an example that erases the earlier reciprocal grid.

Let $p=500009$, $q=p^2$, and take one million distinct integer speeds in an interval of length strictly less than $q$, occupying exactly three classes modulo $p$. Add $2\le k\le22$ independently chosen distinct real speeds, all different from the original speeds, and write $N=1000000+k$, $\rho=1/N$. For every choice of red speed $w$, there is a positive time $t$ with $\|(v-w)t\|\ge\rho$ for every opponent $v$. Here $\|z\|$ denotes distance to the nearest integer. The conclusion applies to arbitrary populations and arbitrary occupied places within the three classes.

The earlier three-group argument covers all observers except possibly an integer $w$ in the middle residue of a modular arithmetic progression, at distance less than $q/4$ from the originals' speed interval. The missing-speed argument treats this case if the middle population is at most 464324, and also if any one of the first $k+1$ narrow-fold denominators is admissible. Assume both tests have failed. Thus at least 464325 originals occupy the middle class. Among the $k+1$ relative speed magnitudes $p,2p,\ldots,(k+1)p$, every magnitude occurs. At least one occurrence is original since there are at most $k$ added opponents. Thus $R=\max_{v\text{ original}}|v-w|\le q+23p$. This also treats a red hand that has just been added. [Previous three-group argument](THREE_SPEED_GROUPS.md) · [Missing-speed argument](MIDPOINT_FOLDS.md)

## Two elementary reductions

Let $d=v-w$. Apply the finite-return lemma to the **physical** added differences $d$, excluding red itself, with parameter $k$. It gives an integer $D>0$ with prime factors at most $k$. Every low difference has $Dd\in\mathbb Z$. For every high difference, $Dd$ is irrational or has additive order greater than $k$ modulo one. In particular $p\nmid D$. At the end, adding an integer multiple of $D$ to the physical time preserves all original and low phases and simultaneously clears all high differences. The original inequalities for the finite returns hold since $N\ge1000002$ and $k\le22$. [Finite-return and simultaneous-clearance lemmas](MANY_ARBITRARY_ADDITIONS.md)

For the reductions use the existing times $t=(a+Dj+x)/p$, $0\le j<p$, with $\rho\le x\le X=33\rho/32$. All nonzero original differences in red's class have form $ph$ with $1\le |h|\le p+23$. Thus $\rho\le |h|x\le1-\rho$. Each low difference with $p\nmid Dd$ rules out at most $\lceil 2p\rho\rceil\le2$ rotations. Handle the remaining low differences by applying the simultaneous-clearance lemma to the nonintegral $d/p$ among them, choosing positive $a$ with $\|ad/p\|\ge E$, where
$$
 E=\eta(22)=13824/3556553.
$$
For integral $|d/p|\ge1$, the whole window is clear when $|d/p| X\le1-\rho$. A nonintegral one is clear throughout if $|d/p| X\le E-\rho$. All residual frequencies $s=|d/p|$ exceed $(E-\rho)/X$. The fraction of a width $W$ covered by an open ruler neighborhood of integers under a frequency $s$ and arbitrary translation is at most $2\rho(1+1/(sW))$. Full periods each cover fraction $2\rho$, and the remaining interval covers at most $2\rho/s$. Since $W=X-\rho=\rho/32$, all residual frequencies together exclude less than
$$
 2(22)\rho\bigl(1+33/(E-\rho)\bigr) < 0.374 .
$$

First, if every original has $|d|\le0.96q$, reflect the signs of the differences from one of the outer residue classes. All outer differences now lie in one nonzero residue and one interval of width at most $1.92q$. At fixed $x$, their phases lie on one arc of length at most $1.92q x/p$, which rotates over the uniform $p$-grid. Counting grid points in the open forbidden arc, the originals and the rotating newcomers together eliminate at most
$$
 \left\lceil 1.92qX+2p\rho\right\rceil+44\le495062<p.
$$
For the remaining case, reflect **all** physical differences if necessary so that the original with largest absolute difference is positive. It exceeds $0.96q$. The common span $<q$ now puts every original difference in
$$
 -0.04q<d\le q+23p.
$$

Second, suppose one outer class has size $m\le0.476p$. The other class has length at most $p-1$ in units of its speed step $p$, and hence eliminates at most $\lceil p(p-1)X+2p\rho\rceil\le257822$ rotations. For $N\ge2p$ each of the $m$ hands eliminates at most one more. For $N<2p$, put $\gamma=2p\rho-1$. At fixed $x$, a hand of difference $d$ eliminates at most two rotations, and can eliminate two only when the fractional part of $dx$ lies in $(1-p\rho,p\rho)$, an interval of length $\gamma$. Indeed in units of one rotation slot its translated center is $d(a+x)$, and $d a$ is an integer. A double hit requires $|d|X>1-p\rho$. Thus only hands with $|d|>32(N-p)/33$ can cause one. For each such hand the fraction of the offset window with a double hit is at most $\gamma(1+1/(W|d|))$, by the same interval estimate. Consequently the expected number of extra exclusions from double hits is at most
$$
 0.476p\,\gamma\left(1+\frac{33N}{N-p}\right)<256 .
$$
Take $\gamma=\max(0,2p/N-1)$ for a uniform bound. Both varying factors attain their largest values at $N=1000002$. By Markov's inequality, the fraction of $x$ with more than $0.006p$ double exclusions is below $256/(0.006p)<0.086$. Together with the previous $0.374$ loss this leaves positive measure. For a common permitted $x$, the two original outer classes and all low rotating additions therefore exclude at most
$$
 257822+\lfloor0.476p\rfloor+\lfloor0.006p\rfloor+44
 =498870<p.
$$
For $k=22$ the double exclusions are impossible and the same conclusion follows at every $x$ satisfying the invariant phases.

## Fold the two outer residues into physical speeds with opposite signs

It remains to consider the case where each outer population exceeds $0.476p$, the middle has at least 464325 originals, and the oriented speed bounds above hold. The largest possible outer population is at most $1000000-464325-(\lfloor0.476p\rfloor+1)=297670$.

Call the relative residues of the outer groups $c,-c$ with $1\le c<p$. A hand in the plus group contributes signed frequency $f=d$. A hand in the minus group contributes $f=-d$. Every $f\equiv c\pmod p$, and all have $|f|\le q+23p$. Associate to each such frequency its slot $h=(f-c)/p\pmod p$. More than one frequency can occupy a slot. The test below applies to **every** frequency in that slot.

Let $A$ be the set of slots for which every signed frequency is at least $0.161q$. Let $C$ be the set of slots for which every signed frequency is at most $-0.161q$. Empty slots qualify for both. To lower-bound $|A|$, discard every slot used by the minus group and every plus hand with $d<0.161q$. The latter lie in an interval of length $0.201q$ in one residue, so at most $\lfloor0.201p\rfloor+1=100502$ can occur. To lower-bound $|C|$, discard the plus group and the minus hands with **raw** $d<0.161q$, with the same bound. Therefore each set has at least $p-297670-100502=101837$ slots. Trim both sets arbitrarily to size $s=\lfloor p/5\rfloor=100001$.

## One offset for the entire two-dimensional grid

Retain $D$ from the absorption of physical differences. Among the low additions with $q\mid Dd$, choose an integer $a_0>0$ by simultaneous clearance of just the nonintegral numbers $d/q$. Thus $\|a_0d/q\|\ge E$ for all of them. If this list is empty take $a_0=1$. Use
$$
 T=a_0+D(\alpha+p j),\qquad t=(T+y)/q,\qquad
 \alpha,j\in\{0,\ldots,p-1\},\quad \rho\le y\le Y=65\rho/64 .
$$
A low hand with $q\mid Dd$ has phase $d(a_0+y)/q$ regardless of the pair. For integral $d/q$, its nonzero magnitude is at least one, so all $y$ clear this hand when $|d/q|Y\le1-\rho$. For nonintegral $d/q$, all $y$ clear it when $|d/q|Y\le E-\rho$. Every remaining invariant hand has $|d/q|>(E-\rho)/Y$, and $Y/(Y-\rho)=65$. Their total excluded fraction is bounded by
$$
 2(22)\rho\bigl(1+65/(E-\rho)\bigr)<0.737 .
$$
Fix any one $y$ surviving these exclusions.

Choose a pair with $U=T\bmod p\ne0$, write $u=U^{-1}\pmod p$, $r_0=cU\bmod p\in\{1,\ldots,p-1\}$, and require
$$
 |u|_p\ge0.016p,\qquad 0.42\le r_0/p\le0.58.
$$
Here $|u|_p$ is the centered representative's magnitude. The original opponents in red's class have $d=pb$, $0<|b|\le p+23$. If $b=\pm p$ their clearance is $y$. If $bU\equiv\pm1\pmod p$, then $b\equiv\pm u\pmod p$. Because $0.016p>23$, the allowable lifts with $|b|\le p+23$ all have $|b|\le0.984p$. Their clearance is at least $1/p-0.984Y>\rho$. All other $b$ start at least $2/p$ from zero and move by at most $(1+23/p)Y$. These bounds hold uniformly in $k$.

For signed outer frequencies, $fT\bmod q$ runs in the grid $r_0+p\mathbb Z\bmod q$. The two residues nearest zero are $r_0$ and $r_0-p$, with the latter interpreted as negative. Every other residue starts at distance at least $1.42/p$ and its displacement is at most $(1+23/p)Y$. Thus all other slots meet the ruler condition. Let $h$ denote the slot with residue $r_0$. Lowering this slot label by $u$ changes the numerator by $-puT\equiv-p\pmod q$. Hence the second critical slot is $h-u$. If $h\in A$ and $h-u\in C$, each frequency placed in the positive slot moves forward by at least $0.161y$, and each in the negative slot moves backward by at least the same amount. Their distance from zero is at least $0.42/p+0.161\rho>\rho$. They stay on the same side and within half a turn, since their absolute phases are at most $0.58/p+(1+23/p)Y<1/2$. The uniform conservative ratios at the smallest $N=1000002$ are
$$
 0.42N/p+0.161>1.00098,\quad
 N/p-0.984(65/64)>1.00059,\quad
 1.42N/p-(1+23/p)(65/64)>1.82428 .
$$

For any $U\ne0$, exactly one $\alpha\bmod p$ yields it, since $p\nmid D$. As $j$ varies, the critical slot $h$ traverses all residues once. In detail, with $T_0=a_0+D\alpha$, a prescribed $h$ gives precisely the solution
$$
 j\equiv ((r_0-(c+ph)T_0)/p)(Dc)^{-1}\pmod p .
$$
The quotient in the first factor is an integer. Thus the number of satisfactory $j$'s for that $u$ is $K(u)=|A\cap(C+u)|$. We next show that admissible inverse steps together give more satisfactory pairs than the remaining low additions can cover.

## Count the reciprocals that give two favorable slots

Write $e_p(z)=\exp(2\pi i z/p)$. Use unnormalized Fourier coefficients $\widehat g(h)=\sum_x g(x)e_p(-hx)$, inversion with $1/p$, and convolution with counting measure. For $M=40000$ let
$$
 w(z)=\max(0,1-|z-(p-1)/2|_p/M).
$$
This is the translate of $M^{-1}\mathbf1_I*\mathbf1_{-I}$ for $I=\{0,\ldots,M-1\}$. It has mass $M$, maximum 1, and $p^{-1}\sum_h |\widehat w(h)|=1$ by Parseval. Every $z$ in its support has $0.42\le z/p\le0.58$ in its standard representative, and $w(0)=0$. Put $\Phi(0)=0$, $\Phi(u)=w(c/u)$ for $u\ne0$, so $0\le\Phi\le1$, $\sum_u\Phi(u)=M$.

For $h\ne0$, expand $w$ by Fourier inversion. The inner sum over $u\ne0$ is $\sum e_p(-hu+\ell c/u)$, bounded in magnitude by $2\sqrt p$ by Weil for $\ell\ne0$. It equals $-1$ at $\ell=0$. Therefore $|\widehat\Phi(h)|\le2\sqrt p$. This is the only external spectral estimate used here. [Gergely Harcos, *Weil's bound for Kloosterman sums*, Theorem 1](https://www.renyi.hu/~gharcos/weil.pdf)

The Fourier transform of $K$ is $\widehat{\mathbf1_A}\,\overline{\widehat{\mathbf1_C}}$. Its constant coefficient is $s^2$, and by Cauchy–Schwarz and Parseval the sum of the magnitudes of all its coefficients is at most $ps$. Fourier inversion gives
$$
 \sum_u\Phi(u)K(u)\ge Ms^2/p-2\sqrt p\,s .
$$

Exclude $|u|_p<0.016p$. Let $H=\lceil0.016p\rceil=8001$, $L=2H+1=16003$, and take $g(u)=2\max(0,1-|u|_p/L)$. It majorizes the indicator of the excluded steps, has mass $2L$, and $p^{-1}\sum |\widehat g|=2$, by the same triangle identity. The sum of $\Phi(u)$ over these steps is at most $2LM/p+4\sqrt p$. As $K\le s$, the number of eligible pairs, counted with weights at most one per pair, is consequently at least
$$
 s\bigl(Ms/p-2LM/p-6\sqrt p\bigr)>119151400.
$$
The final strict rational bound uses $\sqrt{500009}<708$ and the integers above.

## Charge low newcomers against pairs, and conclude

If $e=Dd\in\mathbb Z$ with $p\nmid e$, then for each fixed $\alpha$ the newcomer's phases over $j$ move by $e/p$, visiting a uniform $p$-grid. It blocks at most $\lceil 2p\rho\rceil\le2$ values of $j$ for each $\alpha$. If $p\mid e$ but $q\nmid e$, its phases are constant over $j$, but as $\alpha$ varies they visit a uniform $p$-grid since the increment is $e/q$ of exact order $p$. At most two whole $\alpha$-rows can be lost. Both statements hold for any $a_0,y$, including rational noninteger physical $d$. Either type consumes at most $2p$ pairs. The low additions with $q\mid e$ were cleared by the common offset. Thus at most $2pk\le22000396$ pairs are lost, fewer than the guaranteed old-safe pairs. Apply the finite-return shift to the resulting time to clear the high additions. Each observer may obtain a different time.

The spectral counting argument concerns existence of times in a finite grid, with all real offsets and speeds treated as above. Its scope still requires the three residue classes, the common span, and the specified modulus and counts.

## Exact checks and next question

Run `python3 check_reciprocal_midpoint.py` from this directory with assertions enabled. It checks the population, offset, rotation, and reciprocal-pair inequalities for every allowed number of newcomers. It also checks the paired-slot identities 108,104 times at three smaller primes. On million-original-hand clocks it checks 50 actual witnesses against every opponent, including every newcomer on one mixed lineup and a forced reciprocal case for each $k$.

On the forced example every possible middle slot is occupied. The outer groups have 249,995 and 249,996 originals with residues $125088$ and $-125088$, respectively. Each takes approximately half its indices from each end of the available range. Red is zero. Add $q,pN,3q,4q,\ldots,22q$. The first addition cancels the initial square grid. The second cancels the alternate interval in the [common-slot proof](COMMON_SLOT_BAND.md). The reciprocal witness nevertheless has nearest clearance exactly $129/(128N)$, or **129/128 average gaps**. The exact rational computations exercise the implementation. Irrational speeds enter through the finite-return lemma. The family proof awaits external mathematical review.

For a fourth original residue, first keep a pair of opposing residues symmetric about red. Determine which of the surviving pairs the additional residue can forbid when its speeds occupy arbitrary places across the same interval. The existing pair count supplies a concrete set on which to measure that loss. Coverage for four arbitrary classes at this modulus and density remains open in this work.

[Reciprocal witness](reciprocal_witness.py) · [Preliminary cases](reciprocal_prelim.py) · [Exact verification](check_reciprocal_midpoint.py)
