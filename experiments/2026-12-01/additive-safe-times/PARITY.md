# What signed subset sums force in a tight race

Write \(n\) for the total number of runners and \(k=n-1\) for the number of nonzero relative speeds. Let \(A=(v_1,\ldots,v_k)\) be a tuple of positive integers and put

\[
L(A)=\max_{t\in\mathbb R/\mathbb Z}\min_i\|v_it\|,\qquad h_n=4\sin^2(\pi/n).
\]

Call a vector ternary when its entries belong to \(\{-1,0,1\}\). Its support size is the number of nonzero entries. An odd-support ternary relation on \(A\) is exactly an equality of two disjoint subset sums where the two subsets have different cardinality parity.

**Results.** If \(L(A)\le 1/n\), then for \(n\ge19\) there is an odd-support ternary relation, and for \(n\ge20\) there are two linearly independent such relations. More generally, the dimension of the span of all ternary relations is at least \(\log_2 n-O(\log\log n)\) as \(n\to\infty\). The extra relations in the last assertion need not have odd support. These are necessary conditions, and the consecutive-speed tight family satisfies them.

## An exact certificate for strict loneliness

For any subset of indices \(B\), define

\[
P_B(z)=\prod_{i\in B}(1-z^{v_i}),\qquad
E(B)=\sum_u \bigl([z^u]P_B(z)\bigr)^2.
\]

Write \(E\) for the energy of the full set and \(E_i\) for the energy after deleting index \(i\). For \(k\ge2\),

\[
E\ \ge\ h_n\sum_i E_i \quad\Longrightarrow\quad L(A)>1/n.
\]

To prove this, put \(x_i(t)=|1-e^{2\pi i v_it}|^2\). If \(L(A)\le1/n\), at every \(t\) some \(x_i(t)\le h_n\), and hence

\[
\prod_i x_i(t)\le h_n\sum_i\prod_{j\ne i}x_j(t).
\]

The inequality is strict except possibly at the finite set of zeros of the factors, because the sum has other positive terms whenever all factors are positive. Integrate over one period and use Parseval. This proves the strict inequality \(E<h_n\sum_iE_i\) under the stated hypothesis and justifies the weak comparison in the certificate.

## Counting odd relations

Let \(\mathcal R=\{\varepsilon\in\{-1,0,1\}^k:\varepsilon\cdot v=0\}\), let \(r=r(\varepsilon)\) be support size, and define \(a=2\sin^2(\pi/n)\), \(d_r=1-a(k-r)\). Expanding each factor \(2-z^{v_i}-z^{-v_i}\) gives the exact constant-term identities

\[
2^{-k} E=\sum_{\varepsilon\in\mathcal R}(-1)^r2^{-r},\qquad
2^{-k}\bigg(E-h_n\sum_i E_i\bigg)
=\sum_{\varepsilon\in\mathcal R}(-1)^r2^{-r}d_r.
\]

A relation contributes to precisely \(k-r\) deletion energies. Under \(L(A)\le1/n\) the second sum is strictly negative. For \(n\ge19\), \(a(n-1)<1\), since \(a<2\pi^2/n^2\) and \((n-1)/n^2\) decreases. Thus every \(d_r\) is positive and the zero relation contributes \(d_0>0\). An odd relation is necessary.

For \(n\ge20\), \(an<1\) follows from \(2\pi^2/n<1\). An odd relation has \(r\ge3\) because speeds are nonzero. For \(r\ge3\), \(2^{-r}d_r\) decreases with \(r\), since \(d_{r+1}=d_r+a\) and \(d_r>a\). A single pair \(\pm\varepsilon\) therefore subtracts at most \(d_3/4\). But \(d_0-d_3/4=3(1-an)/4>0\), even before counting the other nonnegative even terms. Hence there must be at least two distinct odd pairs. Parallel nonzero ternary vectors are equal up to sign, so the two pairs yield independent relations.

## A bound on the number of independent ternary relations

Let \(M=\operatorname{span}_{\mathbb R}\mathcal R\) and \(R=\dim M\). Then

\[
\frac{\sum_iE_i}{E}\le \frac k2+\frac{R4^R}{4}.
\]

First, \(E\ge 2^{k-R}\). Project the unit cube in \(\mathbb R^k\) to \(\mathbb R^k/M\), and denote the projected coordinate vectors by \(b_i\). They span the quotient, and none is zero because \(M\subseteq v^\perp\) and \(v_i>0\). Select \(k-R\) independent \(b_i\). All sign patterns of a linear functional on these independent vectors occur on nonempty open sets. In each set choose a functional nonzero on all the \(b_i\). It has a unique maximizing Boolean subset, obtained by selecting the positive coordinates. Each such subset has a unique projected sum. Any other subset with the same *integer* speed sum would differ by a ternary relation in \(M\) and thus would also have the same projected sum. These \(2^{k-R}\) singleton subset sums each supply a coefficient of absolute value one to \(P_A\).

Second, choose \(R\) pivot coordinates on which projection is injective on \(M\). Each nonzero relation maps to a different nonzero ternary vector on the pivots, with support size \(j\le r\). Since \(r2^{-r}\le j2^{-j}\) whenever \(r\ge j\ge1\),

\[
\sum_{\varepsilon\in\mathcal R} r2^{-r}
\le\sum_{j=1}^R {R\choose j}2^j j2^{-j}
=R2^{R-1}.
\]

Put \(S=E/2^k\ge2^{-R}\). The deletion identity gives

\[
\frac{\sum_i E_i}{E}=\frac k2-\frac{1}{2S}
\sum_{\varepsilon\in\mathcal R}(-1)^r r2^{-r},
\]

which proves the bound. Every non-strict instance must consequently satisfy

\[
R4^R>\csc^2(\pi/n)-2(n-1).
\]

The right side is asymptotic to \(n^2/\pi^2\). This implies the claimed logarithmic rank lower bound. The statement holds without assuming the conjecture in smaller dimensions.

## Exact checks and limits

- For the tight control \(A=\{1,\ldots,19\}\), \(n=20\), coefficient convolution gives \(E=1120\) and \(\sum_iE_i=34702\). The certificate fails, as it must. The time \(t=1/20\) attains \(1/20\). Among the twenty circle points \(0,t,\ldots,19t\), some cyclic gap is at most \(1/20\), so their difference gives the matching upper bound. This also handles coincident points.
- For a positive control with an actual odd relation, begin with \(\{1,2,3\}\) and append \(m\) speeds, each exceeding the sum of all previous speeds. The base energy is 6, and its three deletion energies are each 4. Every appended factor doubles the preceding energy because coefficient supports are disjoint, also after deleting a previous factor. Thus \(\sum_iE_i/E=2+m/2=n/2\) with \(n=m+4\). The certificate succeeds for every \(n\ge20\). All appended speeds may be multiples of \(\operatorname{lcm}(1,\ldots,n)\), in which case every rational time of denominator at most \(n\) is blocked.
- The certificate is sufficient. A negative value of its left side after subtracting the right side leaves the original race undecided. The rank estimate does not classify high-rank configurations or resolve the conjecture.

Benjamin Bedert uses Riesz products and additive dimension for the Lonely Runner problem. Matthias Beck and Samuel Everett derive bounded odd integer relations via a compactly supported Fourier kernel. The arguments here concern relations with each coefficient in \(\{-1,0,1\}\) and the energy of one explicitly specified polynomial. Priority for the stated corollaries remains unverified. [Bedert](https://arxiv.org/abs/2511.16636) · [Beck and Everett](https://arxiv.org/abs/2609.06259)
