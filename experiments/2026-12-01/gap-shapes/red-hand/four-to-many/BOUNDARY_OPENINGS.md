# Which one-ruler openings survive?

The [relation-rank proof](GENERAL_PROOF_ATTEMPT.md) gives strict clearance for clocks with sufficiently few bounded speed relations. Here we work at exactly one ruler. We can count isolated openings on an unchanged integer clock, decide locally whether an opening persists under small speed changes, and construct a nearby all-red clock from arbitrary integer inputs.

Let $N\ge4$ count every hand. Fix red, subtract its speed, and denote the positive absolute relative speeds by $d_i$. Write $\rho=1/N$ and $\|x\|$ for distance to the nearest integer. Replacing signed relative speeds by absolute values preserves clearance. Clockwise and counterclockwise contacts below refer to this positive-magnitude representation. For red zero and positive speeds these are the physical sides.

## Pin two opponents at one ruler and count the openings

For two integer magnitudes $d,e$, let $g=\gcd(d,e)$, $u=d/g$, and $v=e/g$. There is a time with $dt\equiv+1/N$ and $et\equiv-1/N$ modulo one **exactly when $N\mid u+v$**. In that case $u$ is a unit modulo $N$. Let $c\equiv u^{-1}\pmod N$ with $1\le c<N$. All such times in a period are
$$
 t_l=\frac{l+c/N}{g},\qquad 0\le l<g .
$$
Indeed, the two equations imply $(u+v)gt\in\mathbb Z$. More directly, Bézout's identity for $u,v$ gives $gt=c'/N\pmod1$, then $uc'\equiv1$ and $vc'\equiv-1\pmod N$. These force the stated divisibility and inverse. Substitution gives the converse. At any surviving time, advancing time makes $e$ too close to red and reversing time makes $d$ too close. Thus even a surviving point with no duration is certified.

For another opponent $b$, write $h_b=g/\gcd(g,b)$. As $l$ varies, its position runs through $h_b$ equally spaced points, and its safety depends only on $l\bmod h_b$. Let $s_b$ be the number of these residues that clear at least $1/N$. The open forbidden arc has length $2/N$, so
$$
 s_b\ge h_b-\lceil2h_b/N\rceil .
$$
For $h_b=1$, check its constant phase directly. If the periods greater than one are pairwise coprime and the period-one hands clear, the **exact** number of surviving times in this orientation is
$$
 g\prod_{b\ne d,e}\frac{s_b}{h_b}.
$$
The product is over the remaining hands by index. Each tuple of allowed residues has exactly $g/\prod h_b$ lifts, by the Chinese remainder theorem. Every period at least two has a survivor since $N\ge4$. Shared periods can instead be grouped and checked jointly before applying the product across coprime groups.

**Six-hand example.** Take red zero and speeds $5,35,42,70,175$. The ordinary sixths all fail because of speed 42. The pinning pair $35,175$ gives $g=35$ and $c=1$. Speed 42 allows four of its five residue choices, speed 5 allows five of seven, and speed 70 always clears. Exactly **20 of these 35 times survive**. For example $t=13/210$ puts speeds 35 and 175 precisely one sixth on opposite sides. This counts this oriented schedule. Other schedules can also contribute.

The same mechanism scales to every $N\ge4$. Choose $N-3$ distinct primes $p_i>N$, put $g=\prod_i p_i$, pin the pair $g,(N-1)g$, and add one positive multiple of $Ng/p_i$ per $i$ with multiplier coprime to $p_i$. The $N$ths in this family are all blocked. Each remaining hand has period exactly $p_i$ on the pinning schedule. The product above gives actual isolated times for the designated red. Distinctness follows from the distinct periods, and all physical magnitudes are unbounded across these choices.

Coprimality matters. With red zero and speeds $1,2,5,6,10$, the pair $2,10$ pins at $1/12$ and $7/12$. Speed 1 blocks just the first, speed 5 just the second. Both periods are two. The only other arithmetically eligible pair is $1,5$. Its positive pinning time $1/6$ is blocked by speed 6, as is its mirror. This clock therefore has no surviving opposing pair at the ruler boundary, although $1/4$ gives strict clearance $1/4$.

Every isolated one-ruler time of a positive integer clock must have contacts on opposite sides: if all active phases were on one side, a small time shift would improve them all. Thus the pinning pairs capture every isolated opening. The open implication is that every integer clock with no strict opening must have some compatible pair with a surviving time. The preceding example shows why that hypothesis matters. Pair-sum times for local maxima are classical. See [Kravitz, Proposition 2.1](https://doi.org/10.5070/C61055383).

## A forced arithmetic relationship if every pinned time is covered

The product count gives an answer when the periods separate. The preceding relation-rank method also works **on the exact boundary schedule itself**, even when all the periods coincide.

Write the remaining $r=N-3$ magnitudes as $b_1,\ldots,b_r$, and set $L=16r^2$. For an integer vector $m$ with $|m_i|\le L$, put $S_m=\sum m_i b_i$. Suppose that **whenever $g\mid S_m$**, the following compatibility condition holds:
$$
 2c(S_m/g)\equiv N\sum_i m_i\pmod {2N}.
$$
Then at some pinned time **every remaining opponent clears strictly**, so only the two pinned hands limit red. This gives a necessary arithmetic obstruction: if none of the $g$ times works, at least one bounded vector $m$ must violate this congruence while satisfying $g\mid S_m$.

For proof, at the $g$ pinned times average the product
$$
 F_l=\prod_i\cos^{2L}\bigl(\pi(b_i t_l-1/2)\bigr).
$$
In its Fourier expansion each unshifted coefficient is nonnegative, each frequency satisfies $|m_i|\le L$, and the product constant coefficient is at least $(2L+1)^{-r}$ by the central binomial coefficient. Averaging $\exp(2\pi i lS_m/g)$ kills precisely the nonresonant modes with $g\nmid S_m$. The displayed congruence says the phase factor of every surviving mode equals one. Thus the mean is at least $(2L+1)^{-r}$. If any remaining hand is at or inside one ruler, its distance from the antipode is at least $1/2-1/N\ge1/4$, so $F_l\le2^{-L}$. Since $2^L>(2L+1)^r$ (use $32r^2+1\le64^r$), some $l$ gives strict clearance to all remaining hands. More precisely, at least the following fraction of the $g$ candidates does so:
$$
 \frac{(2L+1)^{-r}-2^{-L}}{1-2^{-L}} .
$$
The bound uses $F_l\le1$ at the successful candidates. Its role is to force existence while the two boundary phases remain exact.

Here is a family with maximal sharing of periods. Take an odd integer $B>2L+1$, $g=NB^r+1$, and pin $g,(N-1)g$. For $0\le i<r$ take each other speed independently of the form $NB^i+Ng z_i$, with any integer $z_i$ giving a positive speed. All these speeds block the conventional $N$ths and each has the same period $g$ on the pinned schedule. Nevertheless $g\mid S_m$ would imply $g\mid\sum m_i B^i$. The magnitude of the latter sum is less than $g$, and the highest nonzero power would dominate all lower ones. Thus the only bounded resonant vector is zero. One can check an actual witness here by choosing $Nl+1\equiv\lfloor g/2\rfloor\pmod g$. Each $B^i$ is odd and the other hands land within $B^{r-1}/(2g)$ of the antipode. The general compatibility test does not require this special form.

## What a small speed change does to a tight opening

Suppose a baseline integer clock qualifies at $s\in(0,1)$, and let $P$ contain the indices at phase $+\rho$ and $M$ those at $-\rho$. Assume both are nonempty. Replace each magnitude $d_i$ by $d_i'=\lambda_i d_i$ with factors sufficiently near one. The inactive hands have a positive margin. In a small time neighborhood of $s$, the active inequalities are exactly $t\ge s/\lambda_i$ for $i\in P$ and $t\le s/\lambda_i$ for $i\in M$. Thus a local time exists exactly when
$$
 \min_{i\in P}\lambda_i\ \ge\ \max_{i\in M}\lambda_i .
$$
If this holds, choose any time in the resulting closed interval. The mirror $1-s$ reverses the two sets. This is a local statement: choose neighborhoods where each contact stays on its original side and inactive hands retain slack, then choose a sufficiently small perturbation that all candidate interval endpoints are in those neighborhoods.

A **single opponent on each side** therefore guarantees a nearby qualifying moment at one of the two baseline times, for every sufficiently small independent real speed change. If their scale factors differ, that branch has a strict opening. If equal, the two contacts can be pinned by rescaling time. With three or more contacts, the factors on the two sides can interleave and erase both local branches.

An exact tight example has $N=8$, red zero, and $D=\{1,4,5,6,7,11,13\}$. Its four qualifying moments are $1/8,3/8,5/8,7/8$ modulo one, verified by exact maximization. At $3/8$, speed 11 is on the positive boundary and speeds 5 and 13 are on the negative boundary. Change 5 to $5+\epsilon$ and 13 to $13-\epsilon$. The scale factor of 11 is now strictly between the other two. Both this opening and its mirror at $5/8$ disappear locally for every sufficiently small $\epsilon>0$. At $1/8$, speeds 1 and 7 still pin red, and the changed hands still have slack. The checker also tests fixed neighborhoods for one exact rational perturbation.

**Exact census.** For $4\le N\le12$ we checked every primitive $(N-1)$-subset of $\{1,\ldots,N+8\}$ with red zero. Among 352,572 lineups, 13 were tight. All 13 had at least one time with a single opponent on each side. One also had the three-contact time just described. Global maxima lie on pair-sum grids, so the finite denominator check is exact for this panel. The counts do not classify tight clocks outside it. Tight speed sets and examples have been studied by [Goddyn and Wong](https://www.sfu.ca/~goddyn/Papers/063tight_lonely_runner.pdf).

## Actual attainment for real clocks

For a fixed real clock, let $H$ be the closure of its positive-time phase orbit. Take rational $0<\rho<1/2$. The actual orbit attains at least $\rho$ if and only if there is a point $y\in H$ clearing $\rho$ at which either all hands clear strictly or the speeds of all boundary hands are commensurate (their ratios are rational).

For necessity, if $t>0$ is a witness then $d_it\in\mathbb Z\pm\rho$ is rational for each boundary hand. For sufficiency, approach $y$ through actual times and choose a boundary speed $d$. Correct each approximate time by an amount tending to zero to put $d$ exactly at its target phase. On that slice a hand whose speed is a rational multiple of $d$ takes only finitely many phases. Its corrected phases converge to its target, so eventually they equal the target exactly. The finitely many other hands have slack. Positive times can be taken arbitrarily large by recurrence of a torus rotation.

In particular, a point of $H$ with **at most two boundary hands** always gives an actual witness. The only additional case is two incommensurate boundary speeds. Express all speeds as integer linear forms in a rationally independent real basis after clearing denominators. By Kronecker's theorem the phase closure is the image of the corresponding parameter torus. The two boundary rows are linearly independent. A small parameter change can move both phases toward the safe interior, keeping the other hands clear. A strict opening in the closure is reached to sufficient accuracy at an actual time.

The distinction is real. At the test radius $1/3$, opponents $1,2,\sqrt2,2\sqrt2$ have supremum clearance $1/3$, because their two independent phase parameters can both approach $1/3$. Each pair attains $1/3$ only at parameter $1/3$ or $2/3$ modulo one. Actual attainment would require both $t$ and $\sqrt2t$ to be rational. The conjecture's target for these five hands is $1/5$, at which they do have strict openings.

The [arithmetic tilt theorem](ARITHMETIC_TILT.md) turns the contact argument into an all-red construction from arbitrary integer inputs with explicit rational witnesses. Run `python3 check_boundary_openings.py` and `python3 check_arithmetic_tilt.py`. The pinning theorem concerns the original speeds. The tilt theorem concerns modified speeds.
