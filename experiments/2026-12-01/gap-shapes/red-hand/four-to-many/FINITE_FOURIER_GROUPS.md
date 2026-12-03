# How the remainder labels can protect an opening in four spread groups

Take one million distinct integer speeds in an interval of length less than $p^2$, for $p=500009$. Allow them to occupy **any places** in four residue classes modulo $p$. Add $2\le k\le22$ independently chosen real speeds distinct from one another and the originals. Write $N=1000000+k$. Under the label test below, every red hand has a positive time when its distance from every opponent is at least $1/N$ turns. The test covers at least **99.8858%** of all choices of four distinct remainder labels. It allows arbitrary populations in all four groups, including 250,000 hands each.

For each original label $r$, form the $s=3$ nonzero differences $d_i=c_i-r$ to the other labels. The test requires
$$
\sum_{i=1}^s h_i d_i\not\equiv0\pmod p
\quad\text{for every nonzero integer vector } |h_i|\le m=4.
$$
For example, labels $0,1,142195,483474$ pass for every choice of $r$. A test failure leaves the clock undecided by this bound.

## Counting rotations

Take an integer red in an original class, at most $p^2/4$ outside the old interval. Use the [finite-return construction](MANY_ARBITRARY_ADDITIONS.md) at $t=(a+Bj+x)/p$ with $j=0,\ldots,p-1$ and $\rho=1/N\le x\le X=65\rho/64$. The positive integer $B$ has prime factors at most $k$. All old differences in red's own class have form $ph$, $1\le|h|\le5p/4$. Their displacements $|h|x$ lie between $\rho$ and $1-\rho$.

Each opposing class sweeps out an arc of width less than $pX$ at fixed $x$ by the span hypothesis. Its endpoints rotate by $Bd_i j/p$. The arc stays clear of red whenever that rotation lands in a suitable interval of length at least $1-pX-2\rho>0.49$. Let $z_i$ be its center in turns. Define
$$
P_m(v)=\cos^{2m}(\pi v),\qquad \mu=4^{-m}\binom{2m}{m}.
$$
The frequencies in $P_m$ are the integers from $-m$ to $m$, with constant coefficient $\mu$. For any subset of the classes, the grid average of the product of their $P_m(Bd_i j/p-z_i)$ equals $\mu$ raised to the number of factors. Indeed, every nonconstant term has a nonzero frequency modulo $p$ by the label test and $p\nmid B$. The sum of its $p$ roots of unity vanishes exactly. The centers are arbitrary.

Outside any one of the safe intervals the corresponding factor is at most $\gamma^m$, where $\gamma=13/25$. Its circular distance from the center is at least $0.245$, and $\cos^2(0.245\pi)=(1+\sin(0.01\pi))/2<13/25$. The product of all factors lies between zero and one. Its total weight on rotations that miss the $i$th safe interval is at most $p\gamma^m\mu^{s-1}$, by averaging the other factors. Subtraction gives this lower bound on the number of actual rotations clearing all original hands:
$$
\left\lceil p\mu^{s-1}\big(\mu-s\gamma^m\big)\right\rceil.
$$

The [near-class witness](adaptive_near.py) chooses $a$ and $x$ before this rotation. For completeness, absorb physical added differences $d$ of low order into $B$, making $Bd$ integral. A low direction with $p\mid Bd$ is fixed as $j$ varies. With $u=|d|/p$, simultaneously place nonintegral $u$ at distance at least $E_k$ at the integer anchor $a$, using the finite-return lemma. Integer $u$ is at least one and clears on the whole window if $uX\le1-\rho$. Nonintegral $u$ clears throughout if $uX\le E_k-\rho$. Every remaining fixed direction has $u>(E_k-\rho)/X$. Since $X/(X-\rho)=65$, the fraction of the offset window lost to all these directions is at most $2k\rho(1+65/(E_k-\rho))<1$. Each rotating low direction rules out at most $\lceil2p/N\rceil$ more rotations. Finally, integer shifts by multiples of $B$ preserve every old or low phase while clearing high directions, including irrational relative speeds.

For a nearby added red outside the original classes use the [folded exterior argument](THREE_SPEED_GROUPS.md) with $g$ original classes. For $s'$ bounded companions choose $b\le H(2p,s')$ as in that argument and put $z=E_{g+s'}/b-1/N$. The conditions $z>0$ and $2(k-1-s')(1+1/z)<N$ hold for every split. A hand at least $p^2/4$ outside the original interval uses the preceding [distant-red proof](MANY_ARBITRARY_ADDITIONS.md), which only uses the original integrality and span. The checker verifies all these inequalities exactly, for each $k$.

## Five and six classes

The same argument applies with the parameters below. Each rotation count precedes the reservation of at most $k\lceil2p/N\rceil\le44$ choices for rotating additions.

| Original classes | Degree $m$ | Guaranteed old-safe rotations | Lower bound on fraction of label sets passing for every red |
|---|---:|---:|---:|
| 4 | 4 | 2,023 | 499435/500006 (99.8858%) |
| 5 | 5 | 701 | 96403/100001 (96.4020%) |
| 6 | 5 | 103 | 122449/250002 (48.9792%) |

To obtain the fractions, enumerate every forbidden vector for each red, inserting the coefficient $-\sum h_i$ at the red coordinate. Divide by the gcd, fix its sign, and discard equations supported on just two labels, which would force equal labels. This gives 571, 17,990 and 255,106 distinct normalized integer vectors respectively. For any such equation, after all but one label with nonzero coefficient have been chosen, at most one of the $p-g+1$ remaining choices solves it. The union bound gives the displayed fractions. The bound applies to uniformly chosen ordered distinct labels, and hence to uniformly chosen unordered label sets. No randomness is assumed about the speeds in the theorem.

Run `python3 label_certificate.py` in this directory. It recomputes the relation counts, the rational inequalities and the example label tests. The reduced-clock replays check every hand on three individual compact clocks, for 366 witnesses outside the million-hand parameter bounds. The full-size replays check 91 witnesses against all 1,000,021 opponents on balanced clocks with four, five and six classes, and on an unbalanced four-class clock. On each, every original class reaches both ends of its $p$-slot range. The balanced replays include all 22 newcomers as red on each clock.
