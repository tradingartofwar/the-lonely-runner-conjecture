# A fourth class of up to 236 originals, with any remainder

Let $p=500009$ and $q=p^2$. Place one million distinct integer speeds in an interval shorter than $q$, in exactly four residue classes modulo $p$. Suppose one class has $m\le236$ originals. Add $2\le k\le22$ independent real speeds, all distinct from one another and the originals. With $N=1000000+k$, **every hand has a time at which both nearest neighbors are at least $1/N$ of a turn away**. The fourth remainder is arbitrary, including synchronized examples such as $0,1,2,-1$. The $m$ occupied positions can span the full available range. The other three class sizes and positions are unrestricted.

## When red belongs to one of the other three classes

Retain the full ruler $\rho=1/N$. Temporarily set aside the $m$ originals in the small class. The [three-class proof](RECIPROCAL_MIDPOINT.md) still applies to the retained sets at this ruler. Its count of one million only enters as an upper bound on the retained population and in the stated value of $N$. In particular the critical-slot counts for a large middle group can only improve at the same middle population. A nearby added red in a retained class is included. Use the full original interval for the near/far split throughout. It still bounds every retained difference in the near case by $5q/4$, even if setting aside one class changes the endpoints of the retained set.

Write $d$ for a set-aside original's speed minus red's speed. It is an integer with $p\nmid d$. The low-order period $B$ is coprime to $p$. On every one-dimensional grid used by the proof, varying $j$ changes the physical phase by $Bd/p$. Hence each set-aside opponent can forbid at most $\lceil2p/N\rceil\le2$ rotations. In a folded construction this individual charge uses the **physical** phase. A whole integer time shift by a multiple of $B$ preserves it. After reserving the genuine newcomers, the [missing-speed proof](MIDPOINT_FOLDS.md) leaves at least 474 rotations in its tightest branch, the [two preliminary reductions](RECIPROCAL_MIDPOINT.md) leave at least 1,139, and the [nonmidpoint argument](THREE_SPEED_GROUPS.md) leaves more than 23,000. Since $2m\le472$, each grid retains a time.

On the two-dimensional reciprocal grid the proof initially guarantees more than 119,151,400 **weighted** pairs. For each first coordinate, every set-aside opponent still moves by $Bd/p$ as the second coordinate varies. It spoils at most two choices, each carrying weight $\Phi(u)$ from that first coordinate. The sum of the weights over first coordinates is 40,000, so the charge is at most 80,000 per set-aside opponent. The $k$ genuine newcomers cost at most $2pk$. Even with $m=236$ and $k=22$ the total cost is no more than $18,880,000+22,000,396$, leaving more than 78 million weighted pairs.

## When red belongs to the small class

For a nearby red, try the positive integers $b\le m+k+1$ until neither $w+pb$ nor $w-pb$ is an opponent. Each small-class original and each newcomer can exclude at most one candidate, and other classes cannot exclude any. This gives $b\le259$. Apply the narrow-denominator construction $t=(a/b+Bj+x)/p$ from the [missing-speed proof](MIDPOINT_FOLDS.md), with $1/(2bN)\le x\le33/(64bN)$. Its same-class clearance, numerator choice and control of invariant newcomers use exactly the same assumptions here. In particular original same-class differences are $ph$ with $|h|\le5p/4$, and multiples of $b$ among the nonzero $h$ have magnitude at least $2b$.

Count each of the three opposing classes separately. Its diameter in physical speed is less than $q$, so its folded arc rules out at most
$$
\left\lceil\frac{33q}{64N}+\frac{2pb}{N}\right\rceil
$$
rotations. Three such counts plus the $k\lceil2p/N\rceil$ rotating-newcomer charge are strictly less than $p$ throughout the parameter range. Thus some rotation clears every old and low-order hand, after which a final integer shift clears the remaining newcomers.

## The other added observers

For a nearby observer outside all four original classes use the [exterior proof](THREE_SPEED_GROUPS.md) with four class representatives. For distance at least $q/4$ outside the old speed interval the [far-observer proof](MANY_ARBITRARY_ADDITIONS.md) depends only on the global span. The finite-return lemmas in those proofs include irrational increments.

Run `python3 check_sparse_fourth.py` in the research directory to check the numerical budgets and replay synchronized four-class examples against all opponents. The cap of 236 results from reserving two rotations per small-class original in the tightest existing fold estimate. This argument leaves the optimal cap open.
