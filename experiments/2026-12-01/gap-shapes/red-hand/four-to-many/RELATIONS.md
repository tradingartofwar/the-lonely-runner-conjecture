# When four runners suffice for a 1,000-hand clock

Mark one hand red and subtract its speed from every speed. Write \(u=(u_1,\ldots,u_m)\) for the signed relative speeds of the remaining \(m=999\) hands. For \(y\in(\mathbb R/\mathbb Z)^m\), let
\[
C(y)=\min_i\|y_i\|,\qquad \|z\|=\operatorname{dist}(z,\mathbb Z).
\]
The required clearance is \(C(tu)\ge1/1000\). All 1,000 hands start together and their speeds are distinct.

## The established transfer for real speeds

Let \(d=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{u_i\}\). The orbit closure \(U=\overline{\{tu\bmod1:t\in\mathbb R\}}\) is a connected \(d\)-dimensional subtorus. No coordinate vanishes identically on \(U\), since each \(u_i\ne0\). The number of independent rational linear equations satisfied by \(u\) is \(m-d\).

Giri and Kravitz prove that the worst maximum clearance among such \(d\)-dimensional subtori in \(m\) coordinates equals the worst maximum clearance among one-dimensional subtori in \(m-d+1\) coordinates. Their Lemma 3.3 uses distance from \((1/2,\ldots,1/2)\), which is \(1/2-C(y)\) in the maximum norm. The one-dimensional problem corresponds to \(m-d+1\) moving opponents and one observer. Coordinate sign changes and duplicate absolute speeds preserve the clearance. [Giri and Kravitz, *The structure of Lonely Runner spectra*, Lemma 3.3](https://doi.org/10.1017/S0305004125101497)

Consequently, if \(m-d\le2\), the four-runner theorem and its smaller cases give a point \(x\in U\) with \(C(x)\ge1/4\). The orbit visits points arbitrarily close to \(x\), giving an actual time with \(C(tu)>1/1000\). Attainment of \(1/4\) itself is guaranteed in the compact closure; the actual orbit suffices for any smaller threshold. The rational span of all pairwise speed differences is independent of which hand is red. Hence this conclusion holds for every observer. The one-step irrational-speed reduction precedes the spectra theorem. [Bohman, Holzman and Kleitman, *Six Lonely Runners*, Lemma 8](https://doi.org/10.37236/1602)

## A finite test for integer speeds

All integer relative speeds lie in a one-dimensional rational span. A more useful question in that case is how many independent equations can be expressed with bounded integer coefficients.

**Proposition.** Suppose all \(u_i\) are nonzero integers. Put \(K=12{,}000\), and let \(E\) be the real span of the vectors
\[
h\in\mathbb Z^{999},\qquad h\cdot u=0,\qquad \max_i|h_i|\le K.
\]
If \(\dim E\le2\), there is a time \(t\in[0,1]\) with \(C(tu)>1/1000\).

**Proof.** Write \(W=E^\perp\) and let \(V=W\bmod\mathbb Z^{999}\) be its image in the torus. The subspace \(W\) is rational and contains \(u\), so \(V\) is a compact connected subtorus of dimension at least 997, with every coordinate projection nonconstant. By Lemma 3.3 and the four-runner theorem, choose \(x\in V\) with \(C(x)\ge1/4\). Consider
\[
P(y)=\prod_{i=1}^{999}\cos^{2K}\!\bigl(\pi(y_i-x_i)\bigr).
\]

1. **Matching averages.** Each Fourier frequency \(h\) of \(P\) satisfies \(\max_i|h_i|\le K\). Averaging its character over \(y=tu\), \(0\le t\le1\), gives 1 if \(h\cdot u=0\) and 0 otherwise. Haar averaging on \(V\) gives 1 if \(h\perp W\) and 0 otherwise. At the indicated frequencies these tests coincide. Indeed \(h\cdot u=0\) puts a bounded \(h\) in \(E\) by definition, and every element of \(E\) annihilates \(u\). Thus the two averages of \(P\) are equal.
2. **Lower bound in the larger space.** Partition the ambient torus into \(1000^{999}\) half-open cubes. Two independent uniform points of \(V\) belong to the same cube with probability at least \(1000^{-999}\), by summing the squares of the cube probabilities. Their difference is uniform on \(V\). Translation by \(x\) therefore puts at least this much Haar mass within coordinatewise distance \(1/1000\) of \(x\). On that neighborhood, \(\cos^2(\pi z)\ge1-(\pi/1000)^2>1-16/10^6\) in every factor. Bernoulli's inequality gives \((1-16/10^6)^{999}>0.98\). The Haar average of \(P\) is at least \(1000^{-999}(0.98)^K\).
3. **Upper bound if the clock always crowds red.** If \(C(tu)\le1/1000\) for every \(t\), at least one coordinate of \(tu\) is at circular distance at least \(1/4-1/1000\) from the corresponding coordinate of \(x\). For that factor, before raising to the \(K\)th power, \(\cos^2(\pi(1/4-1/1000))=(1+\sin(2\pi/1000))/2<0.51\). All the other factors are at most 1. Thus the time average is at most \((0.51)^K\).

The lower bound exceeds the upper bound: \(0.98/0.51>1.9\), \(1.9^4>10\), and \(K/4=3000>2997=3\cdot999\). This contradicts the matching averages and proves the proposition.

**Interpretation.** To defeat this transfer for a designated observer, an integer clock must have at least three independent exact relations with all coefficients at most 12,000 in absolute value. The existence of such relations leaves the clock undecided by this test. The argument yields an existence certificate without specifying the first qualifying time. Checking the rank condition by brute force in 999 dimensions is impractical.

For a common sufficient condition across **all** observers, write \(v_0,\dots,v_{999}\) for the original speeds. Take the span of all integer coefficient vectors \(c\) satisfying \(\sum c_i=0\), \(\sum c_i v_i=0\), and \(\max|c_i|\le999K\). If this span has dimension at most two, every observer satisfies the proposition. Indeed a bounded relation for relative speeds extends to an affine relation by using minus the sum of its coefficients at the red label. This extension is injective for each choice of label.

For example, the 1,000 speeds
\[
0,\ 1,\ 2,\ 3,\ B,\ B^2,\ldots,B^{996},\qquad B=100{,}000{,}000,
\]
have this property. Set \(H=999K=11{,}988{,}000\). If \(B^j\) is the largest power with a nonzero coefficient, the lower-speed terms have absolute sum at most \(H(6+\sum_{i=1}^{j-1}B^i)<B^j\). For the strict inequality use \(6H<B\) at \(j=1\) and induction, since \(H+1<B\). Thus every relation in the bounded test is supported on \(0,1,2,3\); the sum-zero and speed-weighted sum-zero equations there are independent, leaving dimension two.

A further counting consequence holds for 1,000 distinct integer speeds sampled uniformly without replacement from \(\{1,\ldots,X\}\), as \(X\to\infty\). The fraction of lineups failing the common sufficient condition is \(O(X^{-3})\). There are finitely many possible triples of independent bounded normals. For each triple, fix the 997 coordinates outside an invertible three-column minor. The remaining three speeds have at most one solution. Summing over the finitely many triples gives \(O(X^{997})\) ordered exceptions out of \(X(X-1)\cdots(X-999)\). The implied constant is extremely large; this asymptotic gives no practical percentage at moderate speed bounds.

The finite proposition is a team derivation using known tools. Its explicit cutoff is a sufficient choice. Tao already uses a transformed clock with a collision, the slack between two runner counts, and Fourier comparison to transfer a smaller theorem back to integer speeds. Giri and Kravitz also prove a quantitative approximation result for subtori in their Lemma 4.4. No priority claim is made for the finite criterion. [Tao, *Some remarks on the lonely runner conjecture*, Theorem 1.4 and §4](https://arxiv.org/abs/1701.02048)
