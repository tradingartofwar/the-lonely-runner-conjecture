# A Fourier bound on successive speed relations

**Proof candidate, 1 December 2026.** Fix a stationary observer and let $k$ count the nonzero relative speeds, so there are $k+1$ runners. Assume the Lonely Runner Conjecture holds for every smaller runner count. For a primitive vector $v$ of $k\ge 2$ distinct positive integer speeds, write

$$
\kappa(v)=\max_{t\in\mathbb R/\mathbb Z}\min_i\|tv_i\|_{\mathbb T},
\qquad \|x\|_{\mathbb T}=\operatorname{dist}(x,\mathbb Z).
$$

If $\kappa(v)\le 1/(k+1)$, the argument below gives the finite cutoff

$$
\|v\|_2\le B_k:=k(k+1)^{k-1}\sqrt{(k-1)!}.
$$

This covers tight instances and potential counterexamples. Resolving the conjecture in dimension $k$ would still require eliminating every primitive tuple at or below the cutoff with $\kappa(v)<1/(k+1)$.

## One independent relation

Let $V\subset v^\perp$ be spanned by $s$ linearly independent integer relations, with $0\le s\le k-2$. The rational subspace $V^\perp$ contains $v$, so no coordinate vanishes identically on it. The lower-dimensional subtorus lemma and the induction hypothesis give $y\in V^\perp$ with $\|y_i\|_{\mathbb T}\ge 1/(s+2)$ for every $i$. For $s=0$ take $y=(1/2,\ldots,1/2)$. For $s>0$ apply the lemma with ambient dimension $k$ and subspace dimension $k-s$. [Giri–Kravitz, Lemma 3.3](https://doi.org/10.1017/S0305004125101497) · [Allikvere, Lemma 3.3](https://arxiv.org/html/2609.02604v2#S3.SS2)

Put $d=1/(s+2)-1/(k+1)>0$. On the circle define the real function $g(x)=\sqrt{2/d}\cos(\pi x/d)$ for $|x|\le d/2$, and zero elsewhere, using representatives in $[-1/2,1/2]$. Its autocorrelation $W(u)=\int g(x)g(x-u)\,dx$ is positive exactly for $\|u\|_{\mathbb T}<d$. Its Fourier coefficients $a_j=|\widehat g(j)|^2$ form a symmetric probability law on the integers. Parseval applied to $g$ and its weak derivative gives

$$
\sum_j a_j=1,\qquad \sum_j j^2a_j=\frac{\|g'\|_2^2}{4\pi^2}=\frac{1}{4d^2}.
$$

This is the zero-centered form of the Beck–Everett window. [Beck–Everett, Lemma 3 and Theorem 2](https://arxiv.org/abs/2609.06259)

If $\kappa(v)\le1/(k+1)$, then $\prod_i W(tv_i-y_i)=0$ for every $t$. A positive product would put every $tv_i$ at distance strictly less than $d$ from $y_i$, giving strict clearance. Take independent integer coordinates $C_i$ with law $a$, and set $Q=C\cdot v$, $Z=\exp(-2\pi i C\cdot y)$. Absolute convergence lets us group the product's Fourier coefficients by $q=Q$. For every $q$ of positive probability the $q$-th coefficient is $\Pr(Q=q)\mathbb E[Z\mid Q=q]=0$.

Sample $Q$ from its marginal law, then take two independent copies $C,C'$ conditional on that value. Write $Z'$ for the second phase. A probability distribution on the unit circle with mean zero gives each atom mass at most $1/2$, by the triangle inequality. The probability of equal independent draws is the sum of squared atom masses, at most $1/2$. Thus $\Pr(Z\ne Z'\mid Q)\ge1/2$. If $P$ is the orthogonal projection onto $(V+\mathbb Rv)^\perp$, conditional independence and the scalar covariance of $C$ give

$$
\mathbb E\|P(C-C')\|_2^2
=2\mathbb E\|PC\|_2^2-2\mathbb E\|\mathbb E[PC\mid Q]\|_2^2
\le\frac{k-s-1}{2d^2}.
$$

Conditioning on unequal phases therefore gives at least one pair with $\|P(C-C')\|_2\le\sqrt{k-s-1}/d$. Its difference $b=C-C'$ is an integer relation because $C\cdot v=C'\cdot v$. Its distinct phases imply $b\cdot y\notin\mathbb Z$, so $b\notin V$. The bound controls the length added in the new direction.

## The cutoff

Start with $V=0$ and adjoin one such $b$ at each step. Since every $b$ is orthogonal to $v$, its Gram–Schmidt length against the preceding relations is exactly $\|Pb\|_2$. The product of the $k-1$ lengths is the covolume of the generated sublattice in $v^\perp$. This is at least the covolume of the full relation lattice $v^\perp\cap\mathbb Z^k$, which equals $\|v\|_2$. Indeed, primitivity supplies an integer $w$ with $w\cdot v=1$. Adjoining $w$ to any basis of the full relation lattice gives a basis of $\mathbb Z^k$ of volume one and height $1/\|v\|_2$ over the relation hyperplane.

The square roots in the product give $\sqrt{(k-1)!}$. The reciprocals of $d$ give

$$
\prod_{s=0}^{k-2}\frac{(s+2)(k+1)}{k-s-1}
=k(k+1)^{k-1},
$$

which yields $B_k$.

## Comparison and limits

Stirling's formula gives $\log B_k=(3/2)k\log k+O(k)$. The 2025 finite-checking result of Malikiosis, Santos and Schymura implies the coordinate cutoff $\binom{k+1}{2}^{k-1}$, whose logarithm has leading term $2k\log k$. Their theorem also controls a sum of subset gcds. The comparison here is confined to the induced speed cutoff. [Malikiosis–Santos–Schymura, Theorem A](https://doi.org/10.1017/fms.2025.10107)

For $k=14$, $B_{14}\approx2.15008\times10^{21}$. The arithmetic–geometric mean inequality yields $\log\prod_i v_i\le14\log(B_{14}/\sqrt{14})\approx669.204$. Allikvere's dimension-specific flag argument gives the substantially smaller $414.780$ upper bound on the same logarithm for a counterexample. The present calculation supplies a uniform conditional formula. Historical priority has not been established. [Allikvere, Theorem 3.8 and Remark 3.9](https://arxiv.org/html/2609.02604v2#S3.SS6)
