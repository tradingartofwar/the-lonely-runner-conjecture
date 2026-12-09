# A prime clock, its missing labels, and a move to a physical pair-sum time

Write $N$ for the total number of hands and $\|x\|$ for distance to the nearest integer. A red speed $w$ qualifies at $t$ if every other speed $v$ satisfies $\|(v-w)t\|\ge1/N$. Times may depend on the red hand. The results below give restricted, constructive certificates.

## 1. A shared prime grid for every red

Let $N<p<2N$ with $p$ prime, and let $A$ be the set of occupied speed labels modulo $p$. Write $B=\mathbb F_p\setminus A$ for the holes. If another speed has the red label $w$, red fails at every $a/p$. Otherwise a nonzero numerator $a$ works exactly when both $w-a^{-1}$ and $w+a^{-1}$ are holes. These are the two labels that would land one tick from red. Zero and one tick are the only forbidden distances on this grid.

Consequently a uniquely represented red label works exactly when $2w\in B+B$. A representation $2w=u+v$ by holes automatically has $u\ne v$, since $p$ is odd and $w$ is occupied. Take $a=(u-w)^{-1}$ modulo $p$. This proves necessity and sufficiency and permits arbitrary independent integer lifts of the labels, including negative lifts. This auxiliary grid works regardless of whether $p$ divides an actual sum of two absolute relative speeds.

An explicit all-red family follows. Choose $b=\lceil\sqrt p\rceil$. Reserve as holes the integers $0,\ldots,b-1$ and every positive multiple of $b$ less than $p$. Any $N$ distinct remaining labels can be occupied if enough remain. Every residue is the sum of a multiple of $b$ and its remainder in $0,\ldots,b-1$. Apply this division to the least nonnegative residue of $2w$ to compute an individual witness. At $p=2{,}000{,}003$ and $N=1{,}000{,}002$, there are 2,828 reserved holes and 1,997,175 available labels. Every choice of 1,000,002 distinct available labels and every independent integer lift qualifies for all reds.

## 2. Sharp count at $p=2N-1$

Suppose $p=2N-1$ is prime, all $N$ labels are distinct, and let $H=N-1$. There are $H$ opposite pairs $w\pm r$ around $w$ and exactly $H$ other occupied labels. Red fails on the grid exactly when each opposite pair has one occupied label and one hole. Thus $2^H$ sets fail for a prescribed red. In particular, if two distinct opponents have absolute relative speeds $d,e$ with $p\mid d+e$, and red has no collision, then those opponents fill one signed class twice so a different class escapes. This last implication even allows collisions amongst other opponents.

The bound of two also follows from the Cauchy–Davenport inequality applied to $B+B$. When exactly two fail, the progression structure agrees with the equality case in Vosper’s theorem. See [Tao and Vu, Additive Combinatorics, §5.1](https://math.bme.hu/~gabor/oktatas/SztoM/TaoVu.AddComb.pdf). The reflection argument below also identifies the two exceptional red hands.

If two distinct labels $x,y$ fail, let $t=2(y-x)$. Reflection in either failed label $z$ takes $B$ onto $A\setminus\{z\}$. Composing the reflections gives

$$
B+t=(B\cup\{y\})\setminus\{x+t\}.
$$

Here $y\notin B$, while $x+t\in B$. Translation by nonzero $t$ goes through all $p$ residues. The displayed identity therefore says $B$ is one contiguous block of length $H$ in that order, starting at $x+t$. Its complement is

$$
 A=\{x,x-t,\ldots,x-Ht=y\}.
$$

Conversely, for every $x\ne y$ this progression has exactly those two failures. Each endpoint sees one occupant in every opposite pair. Every interior label has its two progression neighbors in a single opposite pair, forcing another pair empty. This includes $N=2,p=3$.

If $C_j$ is the number of $N$-subsets with exactly $j$ failed reds, then

$$
 C_2=\binom p2,\qquad C_1=p\,2^H-2C_2,\qquad
 C_0=\binom pN-p\,2^H+C_2.
$$

The counts classify failures of this grid, including those that still succeed at other times. Distinctness and $p=2N-1$ matter to the bound using a single pair. At $N=4,p=7$, speeds $0,1,6,7$ have $1+6=7$ but red zero collides on this grid. At $N=5,p=7$, $0,1,6,2,3$ has the same pair and no collision, yet none of the six numerators works for red zero. Time $1/5$ works in the second example.

## 3. A local move to an actual pair-sum denominator

In the preceding half-size case, take a failed red with one absolute relative speed in each class modulo sign. Assume $N\ge3$. Let $M$ be the largest absolute relative speed and choose $aM\equiv1\bmod p$. Exactly one speed $e$ occupies the class with $ae\equiv\pm2$. The others start at least $3/p$ away at $a/p$.

If $ae\equiv-2$, advance to

$$
 t_*=\frac ap+\frac1{p(M+e)}=\frac{m}{M+e},\qquad
 m=\frac{a(M+e)+1}{p}.
$$

Then $m$ is an integer and the distances of $M,e$ are equal at $(2M+e)/(p(M+e))$, one increasing and the other decreasing. Every remaining speed moved by less than $1/p$, so those two determine the clearance and $t_*$ is a local maximum. It reaches $1/N$ exactly when $M\ge(N-1)e$.

If $ae\equiv+2$, advance by $(1/N-1/p)/M$. Now $M$ reaches precisely $1/N$. The $e$-hand moves outward from $2/p$ by at most $1/N-1/p$, so its position stays between $1/N$ and $1-1/N$. The other distances exceed $3/p-(1/N-1/p)>1/N$.

For the harmonic relative speeds $1,\ldots,N-1$ the first rule wins at equality and gives $(N-1)/N$. With relative speeds $2,8,10$ and $p=7$, the first rule gives $13/18$, where the clearance is only $2/9$. A different numerator at the same denominator, $3/18$, gives clearance $1/3$.

## 4. A window for insertion outside a core

Let $N\ge3$, $p=2N-1$ prime. Take a core of $N-1$ integer speeds distinct modulo $p$, with span $W$. A new real speed outside the core, at distance $G\ge 2pW/(N+1)$ from its nearest core speed, gives an all-red $N$-hand family.

For an original red, the $N-2$ original opponents occupy $N-1$ possible classes modulo sign. The number of empty classes exceeds the number containing at least two by at least one. Doubling permutes classes, so some empty class $r$ has at most one opponent in class $2r$. Choose $a=r^{-1}$. At $a/p$ all original opponents are at least $2/p$ away and at most one is exactly $2/p$ away. Let $D$ be their greatest absolute relative speed. Drift in the direction that carries the possible single hand at $2/p$ outward. On the resulting closed one-sided time interval of length

$$
 L=\frac{3/p-1/N}{D},
$$

all original opponents remain at distance at least $1/N$. Those initially at least $3/p$ satisfy the Lipschitz bound directly. The exceptional hand moves outward by at most $3/p-1/N$, so its outward position lies between $2/p$ and $5/p-1/N\le1-1/N$. A newcomer of relative speed magnitude $d$ can block only open intervals of length $2/(N d)$. The stated gap guarantees $2/(N d)\le L$ since $D\le W$ and $d\ge G$. At least one moment in the closed interval survives, including at equality. For red at the newcomer use $1/(2G+W)$, giving clearance $G/(2G+W)\ge1/N$. For $N=2$, any pair has clearance $1/2$ at half the reciprocal of its speed difference.

Two refinements follow from the same construction. If the newcomer is an integer speed, then its signed position at the original grid is an integer tick. If its position is initially blocked, it is at $0$ or $\pm1/p$. In the chosen direction it can reach a safe boundary in displacement at most $1/N+1/p$. Thus $G\ge(3N-1)W/(N+1)$ suffices for integer newcomers. This still gives $G/(2G+W)\ge1/N$ when red is the newcomer.

If the newcomer is a noninteger real speed and $N\ge4$, its position can instead vary freely relative to the core under integer time shifts. For an original red choose any core-safe $a/p$ as above, then add an integer $k$. The core positions stay fixed. For relative speed $d$, the positions of the newcomer form a translate of either a dense orbit or an equally spaced set of size $q\ge2$. One of them is in $[1/N,1-1/N]$, a closed arc of length at least $1/2$. For red at the newcomer, choose an integer time to put all core hands at zero, and use the same observation. This allows the newcomer anywhere relative to the core.

## Exact replay

Run **python check_half_prime_pairs.py** with assertions enabled. The checker exhausts all 2,226 residue sets at $p=3,5,7,11,13$, compares every grid numerator with the hole criterion, verifies 1,104 moves from a failed grid and 5,884 exact insertion witnesses, checks all 1,000,002 modular certificates in one sample from the large family and replays four of those reds directly against every other lifted speed. The arithmetic proof covers every choice in the family. The grid can fail for particular observers, and the local repair covers only the stated cases.
