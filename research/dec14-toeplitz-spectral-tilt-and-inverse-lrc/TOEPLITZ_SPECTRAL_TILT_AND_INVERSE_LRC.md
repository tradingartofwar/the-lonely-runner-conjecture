# Universal Toeplitz Spectral Tilting, Parity Block-Diagonalization, Single-Mode No-Go, and Automatic Eigenvector-Tilted Hankel Sieves

- **Date:** 2026-12-14
- **Branch:** `research/dec14-toeplitz-spectral-tilt-and-inverse-lrc`
- **Claim status summary:**
  - Theorems 1, 2, 3, and 4(a) (analytic statements and proofs below): **`HYPOTHESIS`** (proof candidates awaiting independent human review).
  - Exact pure-integer interval verifications (Checks 1–6 in [`check_toeplitz_spectral_tilt_and_inverse_lrc.py`](check_toeplitz_spectral_tilt_and_inverse_lrc.py)): **`REPRODUCED`** (zero floating-point trust; self-certified Machin $\pi$ + alternating Taylor bounds + exact rational breakpoint summation-by-parts).
  - Literature references (Perarnau–Serra survey `arXiv:2409.20160`, Aug 2025; Rosenfeld `arXiv:2509.14111`, Sept 2025; snapshot date 2026-12-14): **`LITERATURE`**.

---

## 1. Conventions and Motivation

Let $N = n + 1$ be the total number of runners ($n = k = N - 1 \ge 1$ moving runners relative to a stationary reference runner $0$), all starting at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$ with distinct positive integer speeds
$$V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}.$$
For $\delta \in (0, 1/2)$, define the open bad-arc indicator $X_v(x) := \mathbf{1}_{\{\|vx\| < \delta\}}$ and the bad-runner multiplicity
$$N_\delta(x) := \sum_{v \in V} X_v(x) \in \{0, 1, \dots, n\}, \qquad \mathrm{ML}(V) := \max_{x \in \mathbb{T}} \min_{v \in V} \|vx\|.$$
The full Lonely Runner Conjecture (LRC) asserts $\mathrm{ML}(V) \ge \delta_0 := \frac{1}{n + 1}$.

Earlier notes in this research series developed two distinct certification tools:
1. **Uniform polynomial/Hankel sieves** $\mathcal{H}_{2k+1}(N_\delta)$ under Lebesgue measure, which succeed when $V$ is sufficiently dissociated or low-energy, but lose margin ($O(1/n)$ at degree 3) and fail whenever additive or divisibility relations perturb low moments.
2. **Hand-crafted tilted measures** (Bohr/Fejér chambers, Bézout simplex chords, multi-chamber signs), which certify structured families (GAPs, multi-progressions, hybrid cores) by choosing an explicit density $w \ge 0$ tailored to the family's additive geometry.

This note replaces special-family measure design with a **single universal spectral operator** applicable to an **arbitrary** speed set $V$: the Hermitian Toeplitz compression $T_{\mathcal{K}}(V; \delta)$ of the multiplication operator $M_{N_\delta}$ on $L^2(\mathbb{T})$. Rather than assuming any additive structure in advance, we let the **ground-state eigenvector** of $T_{\mathcal{K}_V}(V; \delta)$ on the universal speed-adapted frequency set $\mathcal{K}_V := \{0\} \cup (\pm V)$ automatically construct the tilted density $w^*(x) = |f^*(x)|^2$, and then evaluate the **tilted Hankel sieve** $\mathcal{H}_{2k+1}(N_\delta; w^*)$.

---

## 2. Theorem 1 (`HYPOTHESIS`): Exact Spectral–Variational Duality, Parity Block-Diagonalization, and the Two-Axis Spectral–Hankel Hierarchy

For any integer $m \ne 0$ and $\delta \in (0, 1/2)$, the Fourier coefficients of $X_1$ and $N_\delta$ are real and even:
$$\widehat{Y}(m; \delta) := \int_{\mathbb{T}} \mathbf{1}_{\{\|x\| < \delta\}} e^{-2\pi i m x}\, dx = \frac{\sin(2\pi m \delta)}{\pi m}, \qquad \widehat{Y}(0; \delta) = 2\delta,$$
$$\widehat{N_\delta}(k) := \int_{\mathbb{T}} N_\delta(x) e^{-2\pi i k x}\, dx = \begin{cases} 2\delta n & (k = 0), \\ \displaystyle\sum_{\substack{v \in V \\ v \mid k}} \widehat{Y}\!\left(\frac{|k|}{v};\, \delta\right) & (k \ne 0). \end{cases}$$
For any finite nonempty frequency set $\mathcal{K} \subset \mathbb{Z}$, define the real symmetric $|\mathcal{K}| \times |\mathcal{K}|$ Toeplitz compression
$$\big(T_{\mathcal{K}}(V; \delta)\big)_{a, b} := \widehat{N_\delta}(a - b) \qquad (a, b \in \mathcal{K}).$$

### Statement

For every finite nonempty $V \subset \mathbb{Z}_{>0}$ and every $\delta \in (0, 1/2)$:

1. **(0–1 Spectral Phase Transition.)** The following five conditions are equivalent:
   - (i) $\mathrm{ML}(V) > \delta$ (strict non-tightness);
   - (ii) $\mu(\{x \in \mathbb{T} : N_\delta(x) = 0\}) > 0$;
   - (iii) $\operatorname{ess\,inf}_{x \in \mathbb{T}} N_\delta(x) = 0$;
   - (iv) $\inf_{\text{finite }\mathcal{K} \subset \mathbb{Z}} \lambda_{\min}\big(T_{\mathcal{K}}(V; \delta)\big) = 0$;
   - (v) $\exists$ finite $\mathcal{K} \subset \mathbb{Z}$ such that $\lambda_{\min}\big(T_{\mathcal{K}}(V; \delta)\big) < 1$.

   Conversely, $\mathrm{ML}(V) \le \delta$ if and only if $T_{\mathcal{K}}(V; \delta) \succeq I_{|\mathcal{K}|}$ for every finite $\mathcal{K} \subset \mathbb{Z}$. Moreover, if $\mathrm{ML}(V) = \delta$ and some tight lonely point $x_0$ has a punctured one-sided neighborhood on which $N_\delta \equiv 1$ (e.g. Wills $V = \{1, \dots, n\}$ at $x_0 = \frac{1}{n+1}$), then $\inf_{\mathcal{K}} \lambda_{\min}(T_{\mathcal{K}}(V; \delta)) = 1$ exactly.

2. **(Exact Parity Block-Diagonalization.)** For any finite nonempty $\mathcal{K}_+ \subset \mathbb{Z}_{>0}$ and symmetric frequency set $\mathcal{K} := \{0\} \cup \mathcal{K}_+ \cup (-\mathcal{K}_+)$ of size $2|\mathcal{K}_+| + 1$, the unitary change of basis from $\{e^{2\pi i a x}\}_{a \in \mathcal{K}}$ to the orthonormal real cosine/sine basis
   $$\mathcal{B}_+ := \{1\} \cup \{\sqrt{2}\cos(2\pi u x)\}_{u \in \mathcal{K}_+}, \qquad \mathcal{B}_- := \{\sqrt{2}\sin(2\pi u x)\}_{u \in \mathcal{K}_+}$$
   block-diagonalizes $T_{\mathcal{K}}(V; \delta)$ exactly as
   $$T_{\mathcal{K}}(V; \delta) \;\cong\; T_+(\mathcal{K}_+; V, \delta) \;\oplus\; T_-(\mathcal{K}_+; V, \delta),$$
   where $T_+$ has size $(|\mathcal{K}_+| + 1) \times (|\mathcal{K}_+| + 1)$ and $T_-$ has size $|\mathcal{K}_+| \times |\mathcal{K}_+|$ with entries
   $$(T_+)_{0,0} = 2\delta n, \qquad (T_+)_{0, u} = (T_+)_{u, 0} = \sqrt{2}\,\widehat{N_\delta}(u), \qquad (T_+)_{u, v} = \widehat{N_\delta}(u - v) + \widehat{N_\delta}(u + v),$$
   $$(T_-)_{u, v} = \widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v) \qquad (u, v \in \mathcal{K}_+).$$
   In particular, every unit eigenvector of either $T_+$ or $T_-$ produces a **real, even** probability density $w(x) = f(x)^2 = 1 + 2\sum_{r \ge 1} \widehat{w}(r)\cos(2\pi r x) \ge 0$ (identically zero sine Fourier coefficients).

3. **(Two-Axis Spectral–Hankel Certificate.)** For any finite $\mathcal{K} \subset \mathbb{Z}$, any nonzero $\vec{c} \in \mathbb{C}^{|\mathcal{K}|}$ with $w(x) := |\sum_{a \in \mathcal{K}} c_a e^{2\pi i a x}|^2 / \|\vec{c}\|_2^2$, and any real polynomial $r$ of degree $k \ge 0$ with $r(0) = 1$,
   $$g_w(\delta) := \int_{\mathbb{T}} w(x)\,\mathbf{1}_{\{N_\delta(x) = 0\}}\, dx \;\ge\; \mathcal{H}_{2k+1}(N_\delta;\; w) \;\ge\; \int_{\mathbb{T}} w(x)\,(1 - N_\delta(x))\, r(N_\delta(x))^2\, dx.$$
   Strict positivity of the right-hand side certifies $g_w(\delta) > 0$, hence $\mu(\{N_\delta = 0\}) > 0$, hence **strict** $\mathrm{ML}(V) > \delta$. Setting $k = 0$ ($r \equiv 1$) recovers the linear Toeplitz certificate $g_w(\delta) \ge 1 - \vec{c}^* T_{\mathcal{K}} \vec{c} / \|\vec{c}\|_2^2$.

### Proof

**(1)** Let $E_0 := \{x \in \mathbb{T} : N_\delta(x) = 0\} = \bigcap_{v \in V} \{x : \|vx\| \ge \delta\}$. Since each bad arc $\{\|vx\| < \delta\}$ is open and finite in number of components, $E_0$ is a finite union of closed intervals and isolated points.
- *(i) $\Rightarrow$ (ii):* If $\mathrm{ML}(V) > \delta$, by continuity of $x \mapsto \min_{v \in V} \|vx\|$ there is a non-degenerate open interval $(a, b) \subset E_0$, so $\mu(E_0) \ge b - a > 0$.
- *(ii) $\Rightarrow$ (i):* If $\mu(E_0) > 0$, then $E_0$ contains a non-degenerate closed interval $[a, b]$ ($a < b$). Because $\bigcup_{v \in V} \{x : \|vx\| = \delta\}$ is finite, $(a, b)$ contains a point $x_0$ with $\|v x_0\| > \delta$ for all $v \in V$, so $\mathrm{ML}(V) > \delta$.
- *(ii) $\Leftrightarrow$ (iii):* Since $N_\delta$ takes values in $\mathbb{Z}_{\ge 0}$, $\operatorname{ess\,inf}_{\mathbb{T}} N_\delta = 0$ if and only if $\mu(\{N_\delta < 1\}) = \mu(E_0) > 0$.
- *(iii) $\Rightarrow$ (iv) $\Rightarrow$ (v):* For any finite $\mathcal{K}$ and unit $\vec{c} \in \mathbb{C}^{|\mathcal{K}|}$, Parseval gives $\int_{\mathbb{T}} |\sum_{a \in \mathcal{K}} c_a e^{2\pi i a x}|^2\, dx = 1$ and
  $$\vec{c}^* T_{\mathcal{K}}(V; \delta) \vec{c} = \sum_{a, b \in \mathcal{K}} \overline{c_a} c_b \int_{\mathbb{T}} N_\delta(x) e^{-2\pi i (a - b) x}\, dx = \int_{\mathbb{T}} \Big|\sum_{a \in \mathcal{K}} c_a e^{2\pi i a x}\Big|^2 N_\delta(x)\, dx.$$
  If $\mu(E_0) > 0$, pick a non-degenerate open interval $I \subset E_0$ and a continuous bump $\phi \in C(\mathbb{T})$ supported in $I$ with $\phi \ge 0$, $\int \phi = 1$. By Fejér's theorem, trigonometric polynomials approximate $\sqrt{\phi}$ uniformly on $\mathbb{T}$, so $\inf_{\mathcal{K}} \lambda_{\min}(T_{\mathcal{K}}) \le \int \phi N_\delta = 0$. Since $N_\delta \ge 0$, $\lambda_{\min}(T_{\mathcal{K}}) \ge 0$, giving (iv) and hence (v).
- *(v) $\Rightarrow$ (ii):* If $\lambda_{\min}(T_{\mathcal{K}}) < 1$ with unit eigenvector $\vec{c}$ and $w(x) = |\sum c_a e^{2\pi i a x}|^2 \ge 0$, then $N_\delta \ge 1 - \mathbf{1}_{E_0}$ pointwise implies
  $$\int_{\mathbb{T}} w(x)\,\mathbf{1}_{E_0}(x)\, dx \ge 1 - \int_{\mathbb{T}} w(x) N_\delta(x)\, dx = 1 - \lambda_{\min}(T_{\mathcal{K}}) > 0.$$
  Because $w \in C(\mathbb{T})$ is bounded, this forces $\mu(E_0) > 0$.

Finally, if $\mathrm{ML}(V) \le \delta$, then $N_\delta \ge 1$ a.e., so $\vec{c}^* T_{\mathcal{K}} \vec{c} = \int w N_\delta \ge \int w = 1$ for every unit $\vec{c}$, i.e. $T_{\mathcal{K}} \succeq I$. If $N_\delta \equiv 1$ on a punctured one-sided neighborhood of $x_0$, approximating a bump supported in that neighborhood yields $\inf_{\mathcal{K}} \lambda_{\min}(T_{\mathcal{K}}) = 1$.

**(2)** Since $N_\delta(-x) = N_\delta(x)$, the multiplication operator $M_{N_\delta}$ preserves the even subspace $\mathrm{span}(\mathcal{B}_+)$ and the odd subspace $\mathrm{span}(\mathcal{B}_-)$, which are mutually orthogonal in $L^2(\mathbb{T})$. Computing the inner products directly:
$$\langle 1, N_\delta \sqrt{2}\cos(2\pi u x)\rangle = \sqrt{2}\,\widehat{N_\delta}(u),$$
$$\langle \sqrt{2}\cos(2\pi u x), N_\delta \sqrt{2}\cos(2\pi v x)\rangle = \int_{\mathbb{T}} N_\delta(x)\big(\cos(2\pi(u-v)x) + \cos(2\pi(u+v)x)\big)\, dx = \widehat{N_\delta}(u - v) + \widehat{N_\delta}(u + v),$$
$$\langle \sqrt{2}\sin(2\pi u x), N_\delta \sqrt{2}\sin(2\pi v x)\rangle = \int_{\mathbb{T}} N_\delta(x)\big(\cos(2\pi(u-v)x) - \cos(2\pi(u+v)x)\big)\, dx = \widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v).$$
For any real vector in $\mathrm{span}(\mathcal{B}_+)$ (even $f$) or $\mathrm{span}(\mathcal{B}_-)$ (odd $f$), $w(x) = f(x)^2$ is real and even ($w(-x) = w(x)$), so all sine Fourier coefficients vanish.

**(3)** Pointwise for every integer $a \in \mathbb{Z}_{\ge 0}$, $(1 - a) r(a)^2 \le \mathbf{1}_{\{a = 0\}}$ (equality at $a = 0$ since $r(0) = 1$, and $\le 0$ for every $a \ge 1$). Multiplying by $w(x) \ge 0$ and integrating over $\mathbb{T}$ yields $\int w (1 - N_\delta) r(N_\delta)^2 \le g_w(\delta)$. Optimizing over all degree-$k$ polynomials $r$ with $r(0) = 1$ gives the exact tilted Hankel sieve value $\mathcal{H}_{2k+1}(N_\delta; w) \le g_w(\delta)$. Strict positivity implies $g_w(\delta) > 0$, hence $\mu(E_0) > 0$, hence $\mathrm{ML}(V) > \delta$ by Part (1). $\square$

---

## 3. Theorem 2 (`HYPOTHESIS`): Single-Mode Toeplitz No-Go (All $n \ge 3$) and Necessary Multi-Mode Inverse Obstructions

### Statement

Let $V \subset \mathbb{Z}_{>0}$ be an arbitrary speed set of size $n$ and set $\delta_0 = \frac{1}{n + 1}$.

1. **(Single-Mode Toeplitz No-Go Theorem.)** For **every** $n \ge 3$, **every** $V$ of size $n$, and **every** single frequency $k \ge 1$,
   $$\big|\widehat{N_{\delta_0}}(k)\big| \;<\; \frac{n - 1}{n + 1}, \qquad \text{so} \qquad \lambda_{\min}\big(T_{\{0, k\}}(V; \delta_0)\big) = \frac{2n}{n + 1} - \big|\widehat{N_{\delta_0}}(k)\big| \;>\; 1.$$
   In particular, no $2 \times 2$ single-frequency Toeplitz tilt can ever certify full LRC for any $n \ge 3$; genuine multi-mode spectral coupling is strictly necessary. (At $n = 2$, $V = \{1, 4\}$ with $k = 4$ achieves $\widehat{N_{1/3}}(4) = \widehat{Y}(1) + \widehat{Y}(4) = \frac{5\sqrt{3}}{8\pi} \approx 0.3446 > \frac{1}{3}$, so $n \ge 3$ is sharp.)

2. **(Necessary Multi-Mode Inverse Obstructions.)** Suppose $\mathrm{ML}(V) \le \delta$ (for instance, any tight family or hypothetical LRC counterexample at $\delta = \delta_0$). Then $T_+(V; \delta) \succeq I_{n+1}$ and $T_-(V; \delta) \succeq I_n$, which force:
   - **(a) Even-block relation-energy lower bound:** Defining $S_1(V) := \sum_{v \in V} \widehat{N_\delta}(v)$ and $S_2(V) := \sum_{u, v \in V} (\widehat{N_\delta}(u - v) + \widehat{N_\delta}(u + v))$, whenever $2\delta n > 1$,
     $$S_2(V) \;\ge\; n + \frac{2\, S_1(V)^2}{2\delta n - 1}.$$
   - **(b) Odd-block pairwise repulsor bound:** For every pair of distinct speeds $u, v \in V$,
     $$\big|\widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v)\big| \;\le\; \sqrt{\big(2\delta n - 1 - \widehat{N_\delta}(2u)\big)\big(2\delta n - 1 - \widehat{N_\delta}(2v)\big)}.$$

### Proof

**(1)** Fix $k \ge 1$. Because the speeds $v \in V$ are distinct, the quotients $Q := \{k / v : v \in V, v \mid k\} \subset \mathbb{Z}_{>0}$ are **distinct** positive integers with $|Q| \le n$, and $\widehat{N_{\delta_0}}(k) = \sum_{q \in Q} \widehat{Y}(q; \delta_0)$.

*Case $n \ge 14$ (elementary 4-line analytic proof):*
- **Positive upper bound:** Split $Q_+ := \{q \in Q : \widehat{Y}(q; \delta_0) > 0\} = Q_0 \cup Q_{\ge 1}$, where $Q_0 := Q_+ \cap \{1, \dots, \lfloor n/2 \rfloor\}$ and every element of $Q_{\ge 1}$ satisfies $q \ge n + 2$ (since $\sin(2\pi q / (n+1)) \le 0$ for $\frac{n+1}{2} \le q \le n + 1$).
  - On $[0, 1]$, $\sin(\pi u) \le 4 u(1 - u)$ (since $g(u) := \frac{\sin(\pi u)}{u(1-u)}$ is symmetric about $1/2$ and strictly increasing on $(0, 1/2]$ with $g(1/2) = 4$). Applying this to $u = 2 q \delta_0 \in (0, 1)$ for $q \in Q_0$ gives
    $$\sum_{q \in Q_0} \frac{\sin(2\pi q \delta_0)}{\pi q} \;\le\; \frac{8 \delta_0}{\pi} \sum_{q = 1}^{M} (1 - 2 q \delta_0) = \frac{8}{\pi(n+1)}\!\left(M - \frac{M(M+1)}{n+1}\right) \;\le\; \frac{2}{\pi},$$
    where $M := \lfloor n/2 \rfloor$ and $M(n + 1 - M - 1) = M(n - M) \le \frac{n^2}{4} < \frac{(n+1)^2}{4}$.
  - On $Q_{\ge 1}$, the elements are distinct integers $\ge n + 2$ and $|Q_{\ge 1}| \le n$, so $\sin \le 1$ gives
    $$\sum_{q \in Q_{\ge 1}} \frac{\sin(2\pi q \delta_0)}{\pi q} \;\le\; \frac{1}{\pi} \sum_{q = n + 2}^{2n + 1} \frac{1}{q} \;<\; \frac{1}{\pi} \int_{n+1}^{2n+1} \frac{dt}{t} \;<\; \frac{\ln 2}{\pi}.$$
  - Using $-\ln(1 - 1/2) = \sum_{j=1}^5 \frac{1}{j 2^j} + \sum_{j \ge 6} \frac{1}{j 2^j} \le \frac{111}{160} < \frac{7}{10}$ and $\pi > 3.14159$, we obtain
    $$\widehat{N_{\delta_0}}(k) \;<\; \frac{2 + \ln 2}{\pi} \;<\; \frac{2 + 111/160}{3.14159} \;<\; 0.8575 \;<\; \frac{13}{15} \;\le\; \frac{n - 1}{n + 1} \qquad (\forall\, n \ge 14).$$
- **Negative lower bound (all $n \ge 3$):** Every $q$ with $\widehat{Y}(q; \delta_0) < 0$ satisfies $q \ge M + 1 = \lfloor n/2 \rfloor + 1$, so by the same harmonic distinctness bound ($|Q| \le n$),
  $$-\widehat{N_{\delta_0}}(k) \;\le\; \frac{1}{\pi}\sum_{q = M + 1}^{M + n} \frac{1}{q} \;<\; \frac{1}{\pi}\ln\!\left(\frac{M + n}{M}\right) \;\le\; \frac{\ln 3}{\pi} \;<\; \frac{6/5}{3.14159} \;<\; 0.382 \;<\; \frac{1}{2} \;\le\; \frac{n - 1}{n + 1} \qquad (\forall\, n \ge 3).$$

*Case $3 \le n \le 13$:* Verified exhaustively in pure integer interval arithmetic in Check 2 of [`check_toeplitz_spectral_tilt_and_inverse_lrc.py`](check_toeplitz_spectral_tilt_and_inverse_lrc.py) by summing the $n$ largest positive (and $n$ largest negative-magnitude) values of $\widehat{Y}(q; \delta_0)$ over $q \ge 1$ with an explicit tail bound $1 / (\pi (4(n+1)+1))$ for $q > 4(n+1)$.

**(2)** By Theorem 1(1)–(2), $\mathrm{ML}(V) \le \delta$ implies $T_+(V; \delta) \succeq I_{n+1}$ and $T_-(V; \delta) \succeq I_n$.
- **(a)** Restricting $T_+(V; \delta) - I_{n+1} \succeq 0$ to the 2-dimensional subspace spanned by $e_0$ and $\frac{1}{\sqrt{n}}\sum_{v \in V} e_v$ yields the $2 \times 2$ PSD compression
  $$\begin{pmatrix} 2\delta n - 1 & \sqrt{\frac{2}{n}}\, S_1(V) \\ \sqrt{\frac{2}{n}}\, S_1(V) & \frac{1}{n} S_2(V) - 1 \end{pmatrix} \succeq 0,$$
  whose determinant non-negativity gives $(2\delta n - 1)(\frac{1}{n} S_2(V) - 1) \ge \frac{2}{n} S_1(V)^2$, i.e. $S_2(V) \ge n + \frac{2 S_1(V)^2}{2\delta n - 1}$.
- **(b)** Restricting $T_-(V; \delta) - I_n \succeq 0$ to the $2 \times 2$ principal submatrix on $\{u, v\}$ gives
  $$\begin{pmatrix} 2\delta n - 1 - \widehat{N_\delta}(2u) & \widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v) \\ \widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v) & 2\delta n - 1 - \widehat{N_\delta}(2v) \end{pmatrix} \succeq 0,$$
  whose determinant non-negativity is precisely (b). $\square$

---

## 4. Theorem 3 (`HYPOTHESIS`): Exact Star-of-Triangles Spectrum and $\sqrt{2n}\times$ Asymptotic Tilted-$\mathcal{H}_3$ Amplification

The parity decomposition $T_{\mathcal{K}_V} \cong T_+ \oplus T_-$ creates a natural structural dichotomy across arbitrary speed sets $V$:
- **Structured / dense / small-difference sets:** Off-diagonal entries $(T_-)_{u,v} = \widehat{N_\delta}(u - v) - \widehat{N_\delta}(u + v)$ become large whenever speeds divide pairwise differences, driving $\lambda_{\min}(T_-)$ sharply downward (often straight below $1$).
- **Dissociated / pseudorandom sets:** $T_-$ collapses to a near-diagonal matrix $(2\delta n - \widehat{Y}(2)) I_n$, while the **even star block $T_+$** takes over and boosts the degree-3 Hankel margin by a full factor of $\sqrt{2n}$.

### Statement

Let $\delta_0 = \frac{1}{n + 1}$, $p = 2\delta_0 = \frac{2}{n + 1}$, $y_1 = \widehat{Y}(1; \delta_0)$, and $y_2 = \widehat{Y}(2; \delta_0)$.

1. **(Exact Star-of-Triangles Spectrum.)** Suppose $V$ is primitive ($u \nmid v$ for $u \ne v$) and free of 3-term divisibilities ($w \nmid (u \pm v)$ for distinct $u, v \in V$, and $w \nmid 2v$ for $w \ne v$). Then
   $$T_+(V; \delta_0) = \begin{pmatrix} n p & \sqrt{2}\, y_1\,\mathbf{1}^T \\ \sqrt{2}\, y_1\,\mathbf{1} & (n p + y_2) I_n \end{pmatrix}, \qquad T_-(V; \delta_0) = (n p - y_2) I_n,$$
   with exact minimum eigenvalues
   $$\lambda_{\min}(T_+) = n p + \frac{y_2 - \sqrt{y_2^2 + 8 n y_1^2}}{2} = 2 - \frac{2\sqrt{2}}{\sqrt{n}} + O\!\left(\frac{1}{n}\right), \qquad \lambda_{\min}(T_-) = n p - y_2.$$
   Moreover, $\lambda_{\min}(T_+) < \lambda_{\min}(T_-)$ for all $n \ge 2$, and $\lambda_{\min}(T_+) < 1$ directly for all $1 \le n \le 6$ (certifying full LRC linearly for every primitive 3-term-divisibility-free set of size $n \le 6$).

2. **($\sqrt{2n}\times$ Tilted-$\mathcal{H}_3$ Amplification Theorem.)** Suppose the runners $X_1, \dots, X_n$ and cosines $C_j(x) := 2\cos(2\pi v_j x)$ are 5-wise independent under uniform measure (the exact independent-runner model, realized identically by every $5$-dissociated set $V$). Let $w_{\mathrm{star}}^*(x) = \big(a + b \sum_{j=1}^n C_j(x)\big)^2$ be the normalized ground-state density of $T_+$ ($a^2 + 2 n b^2 = 1$). Then the exact tilted factorial moments $F_r := \mathbb{E}_{w_{\mathrm{star}}^*}[(N_{\delta_0})_r]$ ($r = 1, 2, 3$) are
   $$F_1 = n\big(a^2 p + 4 a b y_1 + b^2(2 n p + 2 y_2)\big) = \lambda_{\min}(T_+),$$
   $$F_2 = n(n - 1)\big(a^2 p^2 + 8 a b y_1 p + b^2(2 n p^2 + 4 p y_2 + 8 y_1^2)\big),$$
   $$F_3 = n(n - 1)(n - 2)\big(a^2 p^3 + 12 a b y_1 p^2 + b^2(2 n p^3 + 6 p^2 y_2 + 24 y_1^2 p)\big),$$
   and the degree-3 tilted Hankel sieve satisfies
   $$\mathcal{H}_3(N_{\delta_0};\; w_{\mathrm{star}}^*) = (1 - F_1) + \frac{F_2^2}{F_3 + 2 F_2} = \frac{1}{\sqrt{2n}} + O\!\left(\frac{1}{n}\right) \;\sim\; \sqrt{2n} \cdot \mathcal{H}_3^{\mathrm{unif}}(N_{\delta_0}),$$
   whereas uniform degree-3 satisfies $\mathcal{H}_3^{\mathrm{unif}}(N_{\delta_0}) = \frac{1}{2n} + O(n^{-2})$.

### Proof

**(1)** Under the hypothesis, $\widehat{N_{\delta_0}}(v) = y_1$, $\widehat{N_{\delta_0}}(2v) = y_2$, and $\widehat{N_{\delta_0}}(u \pm v) = 0$ for all distinct $u, v \in V$. Thus $T_- = (np - y_2) I_n$, while $T_+$ acts as $(np + y_2) I$ on $\{0\} \times \mathbf{1}^\perp$ and restricts to the $2 \times 2$ matrix $\begin{pmatrix} np & \sqrt{2n}\,y_1 \\ \sqrt{2n}\,y_1 & np + y_2 \end{pmatrix}$ on $\mathrm{span}\{e_0, \frac{1}{\sqrt{n}}(0, \mathbf{1})\}$, whose smaller eigenvalue is $np + \frac{y_2 - \sqrt{y_2^2 + 8n y_1^2}}{2}$. Since $y_1 = \frac{2}{n+1} + O(n^{-3})$ and $y_2 = \frac{2}{n+1} + O(n^{-3})$, $\sqrt{y_2^2 + 8n y_1^2} = \frac{4\sqrt{2}}{\sqrt{n}} + O(n^{-3/2})$, giving $\lambda_{\min}(T_+) = 2 - \frac{2\sqrt{2}}{\sqrt{n}} + O(n^{-1})$. Comparing with $np - y_2$: $\frac{y_2 - \sqrt{y_2^2 + 8ny_1^2}}{2} < -y_2 \iff 3 y_2 < \sqrt{y_2^2 + 8n y_1^2} \iff y_2^2 < n y_1^2$, which holds for all $n \ge 2$ since $0 < y_2 < y_1$.

**(2)** Expand $w_{\mathrm{star}}^*(x) = a^2 + 2ab \sum_j C_j + b^2 \sum_j C_j^2 + b^2 \sum_{j \ne k} C_j C_k$, where $\mathbb{E}[C_j] = 0$, $\mathbb{E}[C_j^2] = 2$, $\mathbb{E}[X_j C_j] = 2 y_1$, and $\mathbb{E}[X_j C_j^2] = 2p + 2y_2$. By 5-wise independence of $(X_i, C_i)$ across distinct indices:
- For $e_1 = \mathbb{E}[w_{\mathrm{star}}^* X_1]$: the $a^2$ term gives $a^2 p$; the $2ab\sum C_j$ term picks $j = 1$ giving $4aby_1$; the $b^2\sum C_j^2$ term gives $b^2((2p+2y_2) + 2(n-1)p) = b^2(2np+2y_2)$; the off-diagonal $C_j C_k$ terms vanish.
- For $e_2 = \mathbb{E}[w_{\mathrm{star}}^* X_1 X_2]$: $2ab\sum C_j$ picks $j \in \{1, 2\}$ ($8 a b y_1 p$); $b^2\sum C_j^2$ gives $b^2(2n p^2 + 4 p y_2)$; $b^2\sum_{j \ne k} C_j C_k$ picks $(j, k) \in \{(1, 2), (2, 1)\}$ giving $2 b^2 (2 y_1)^2 = 8 b^2 y_1^2$.
- For $e_3 = \mathbb{E}[w_{\mathrm{star}}^* X_1 X_2 X_3]$: $2ab\sum C_j$ picks $j \in \{1, 2, 3\}$ ($12 a b y_1 p^2$); $b^2\sum C_j^2$ gives $b^2(2n p^3 + 6 p^2 y_2)$; $b^2\sum_{j \ne k} C_j C_k$ picks the $6$ ordered pairs in $\{1, 2, 3\}$ giving $6 b^2 (2 y_1)^2 p = 24 b^2 y_1^2 p$.

Writing $u := \sqrt{2n}\, b$, the ground-state eigenvector of the $2 \times 2$ star matrix satisfies $a = \frac{1}{\sqrt{2}} + O(n^{-1/2})$ and $u = -\frac{1}{\sqrt{2}} + O(n^{-1/2})$, so $a u = -\frac{1}{2} + O(n^{-1})$ and $b = -\frac{1}{2\sqrt{n}} + O(n^{-1})$. Substituting $np = 2 + O(n^{-1})$ and $n y_1 = 2 + O(n^{-1})$ yields
$$F_1 = 2 - \frac{2\sqrt{2}}{\sqrt{n}} + O\!\left(\frac{1}{n}\right), \qquad F_2 = 4 - \frac{8\sqrt{2}}{\sqrt{n}} + O\!\left(\frac{1}{n}\right), \qquad F_3 = 8 - \frac{24\sqrt{2}}{\sqrt{n}} + O\!\left(\frac{1}{n}\right).$$
Since $M_2 - M_1 = F_2$ and $M_3 - M_2 = F_3 + 2 F_2 = 16 - \frac{40\sqrt{2}}{\sqrt{n}} + O(n^{-1})$,
$$\mathcal{H}_3(N_{\delta_0}; w_{\mathrm{star}}^*) = \left(-1 + \frac{2\sqrt{2}}{\sqrt{n}}\right) + \frac{16\left(1 - \frac{2\sqrt{2}}{\sqrt{n}}\right)^2}{16\left(1 - \frac{5\sqrt{2}}{2\sqrt{n}}\right)} + O\!\left(\frac{1}{n}\right) = \left(2\sqrt{2} - 4\sqrt{2} + \frac{5\sqrt{2}}{2}\right)\frac{1}{\sqrt{n}} + O\!\left(\frac{1}{n}\right) = \frac{1}{\sqrt{2n}} + O\!\left(\frac{1}{n}\right).$$
By contrast, for uniform measure $F_r^{\mathrm{unif}} = (n)_r p^r = 2^r + O(n^{-1})$ gives $\mathcal{H}_3^{\mathrm{unif}} = \frac{2 - np}{2 + np} + O(n^{-2}) = \frac{1}{2n} + O(n^{-2})$. $\square$

*(Exact pure-integer verification in Check 3 confirms $\mathcal{H}_3(N_{\delta_0}; w_{\mathrm{star}}^*) > \frac{1}{\sqrt{2n}}$ for $n \in \{5, 10, 20, 50, 100, 500, 2000\}$, reaching a $64.7\times$ boost at $n = 2000$.)*

---

## 5. Theorem 4 (`HYPOTHESIS` / `REPRODUCED`): Self-Certified Pure-Integer Interval Certification and Universal Empirical Results

### Exact Certification Architecture (Zero Floating-Point Trust)

To prevent any floating-point or grid-sampling artifacts from entering a certificate, [`check_toeplitz_spectral_tilt_and_inverse_lrc.py`](check_toeplitz_spectral_tilt_and_inverse_lrc.py) separates **heuristic proposal** from **exact certification**:

1. **Untrusted heuristic proposal:** Floating-point cyclic Jacobi solves $T_+(V; \delta_0)$ and $T_-(V; \delta_0)$, selects the lower parity ground state, quantizes its Fourier amplitudes to integers $g_a \in \mathbb{Z}$, and forms the exact non-negative even density
   $$w(x) = \frac{1}{A_0}\Big|\sum_{a \in \mathcal{K}_V} g_a e^{2\pi i a x}\Big|^2 = 1 + \frac{2}{A_0}\sum_{r \ge 1} A_r \cos(2\pi r x) \ge 0 \qquad \Big(A_r := \sum_{a - b = r} g_a g_b \in \mathbb{Z},\; A_0 > 0\Big),$$
   together with a clean rational sieve parameter $m \in \mathbb{Q}$ (for $Q_m(a) = (1-a)(1-ma)^2$) or $(c_1, c_2) \in \mathbb{Q}^2$ (for $R_5(a) = (1-a)(1+c_1 a + c_2 a^2)^2$).
2. **Exact pure-integer interval certification (`S = 10^18`):**
   - $\pi$ is self-certified via Machin's identity $\pi = 16\arctan(1/5) - 4\arctan(1/239)$ with alternating Leibniz bounds (`PI_IV = [3141592653589793238, 3141592653589793239] / 10^18`, width $1$ ulp).
   - Every $\sin(2\pi p / q)$ is reduced to $[0, \pi/4]$ and enclosed via 10 alternating Taylor steps (remainder $\le (\pi/4)^{21}/21! < 1.5 \times 10^{-22} \ll 10^{-18}$).
   - $\mathbb{E}_w[N_{\delta_0}]$ is certified directly in Fourier space AND independently cross-checked against exact rational breakpoints $0 = x_0 < x_1 < \dots < x_B < x_{B+1} = 1/2$ of $N_{\delta_0}$ on $[0, 1/2]$ (where every breakpoint interval midpoint is also checked directly in exact `Fraction` arithmetic).
   - By exact summation by parts on $[0, 1/2]$ (using the evenness of both $w$ and $N_{\delta_0}$), for any rational polynomial $P$:
     $$\int_{\mathbb{T}} w(x)\, P\big(N_{\delta_0}(x)\big)\, dx = \mathbb{E}_{\mathrm{unif}}\big[P(N_{\delta_0})\big] + \frac{2}{A_0}\sum_{r \ge 1} \frac{A_r}{\pi r} \sum_{i = 1}^{B} \big(P(a_{i-1}) - P(a_i)\big) \sin(2\pi r x_i).$$
   - If the proved lower endpoint of $\mathbb{E}_w[Q_m(N_{\delta_0})]$ (or $\mathbb{E}_w[R_5(N_{\delta_0})]$) is strictly $> 0$, or the proved upper endpoint of $\mathbb{E}_w[N_{\delta_0}]$ is strictly $< 1$, then Theorem 1(3) rigorously proves **strict full LRC** $\mathrm{ML}(V) > \frac{1}{n + 1}$.

### Exact Reproduced Results (`REPRODUCED`, 6.62s total)

1. **15 Canonical Benchmarks (Check 4 — 13/13 non-tight PASS, 2/2 tight exact):**

| Benchmark | Parity | Exact $\mathbb{E}_w[N]$ upper | Rational $m$ | Exact $\mathbb{E}_w[Q_m]$ lower | Exact $g_w$ lower | Status |
|---|---:|---:|---:|---:|---:|---|
| `Wills [1..6]` (tight) | ODD | `1.06531` | `9/22` | `-0.007297` | `0.00000` | Tight boundary exact |
| `Wills [1..10]` (tight) | ODD | `1.09767` | `4/11` | `-0.018990` | `0.00000` | Tight boundary exact |
| `Almost-Wills [1..5, 7]` | ODD | **`0.99526`** | `6/13` | **`+0.106216`** | `0.11142` | Linear + $Q_m$ PASS |
| `Almost-Wills [1..9, 11]` | ODD | `1.11105` | `19/44` | **`+0.061538`** | `0.07419` | $Q_m$ PASS (10× uniform $\mathcal{H}_7$) |
| `Primes n=10` | ODD | **`0.87433`** | `7/18` | **`+0.406970`** | `0.43482` | Linear + $Q_m$ PASS |
| `Primes n=12` | ODD | **`0.97083`** | `2/5` | **`+0.405238`** | `0.42616` | Linear + $Q_m$ PASS |
| `2-rough n=10` | ODD | **`0.80869`** | `17/46` | **`+0.541692`** | `0.57132` | Linear + $Q_m$ PASS |
| `Dense 12 in [1..35]` | ODD | **`0.97165`** | `17/45` | **`+0.374582`** | `0.39488` | Linear + $Q_m$ PASS |
| `Rand 15 in [1..45]` | ODD | `1.15159` | `17/47` | **`+0.329011`** | `0.36264` | $Q_m$ PASS |
| `Rand 20 in [1..60]` | ODD | **`0.88335`** | `11/35` | **`+0.360179`** | `0.41692` | Linear + $Q_m$ PASS |
| `2 Wills progs 11\|17` | EVEN | **`0.95393`** | `5/29` | **`+0.261514`** | `0.35952` | Linear + $Q_m$ PASS |
| `2D GAP 17a+29b+5p` | ODD | `1.08965` | `1/3` | **`+0.341632`** | `0.37912` | $Q_m$ PASS |
| `12-SymGAP+5p` | ODD | `1.10696` | `13/36` | **`+0.243860`** | `0.28220` | $Q_m$ PASS |
| `Lacunary n=6` | EVEN | **`0.92122`** | `3/10` | **`+0.309390`** | `0.35151` | Linear + $Q_m$ PASS |
| `Coprime primes n=10` | EVEN | `1.13904` | `8/45` | **`+0.209356`** | `0.37227` | $Q_m$ PASS |

2. **All 10 Almost-Wills Perturbations $\{1, \dots, 11\} \setminus \{k\}$ (Check 5):** **7/10** pass linear $\mathbb{E}_w[N] < 1$ and **10/10** pass exact pure-integer tilted $Q_m > 0$.
3. **Honest Failure Mode & Recovery at $n = 20$ (Check 5):** On `Almost-Wills [1..19, 21]`, the fixed degree-3 pair $(\mathcal{K}_V, Q_m)$ **fails** on both `ODD` ($\mathbb{E}_w[Q_m] \le -0.038830$) and `EVEN` ($\mathbb{E}_w[Q_m] \le -0.050064$) ground states, even though $g_w > 0$ (`0.00439` and `0.00789`). Stepping one rung up the tilted Hankel axis to **degree-5 $R_5$** (`c1 = -23/44, c2 = 1/41`) on the **exact same** $\mathcal{K}_V$ `EVEN` ground state immediately certifies **strict full LRC**: $\mathbb{E}_w[R_5(N_{1/21})] \ge +0.003364 > 0$!
4. **15 Seeded Random Sets Across $[1..2n], [1..3n], [1..5n]$ (Check 6):** **8/15** pass linear $\mathbb{E}_w[N] < 1$ and **15/15 (100%)** pass exact pure-integer tilted $Q_m > 0$ (minimum lower bound `+0.12662`).

---

## 6. What Remains Open Toward the General Conjecture

1. **From Finite-Set Universal Certification to an All-$V$ Analytic Proof:** The verifier proves full LRC on 39/39 tested non-tight sets (38/39 at degree 3, 39/39 at degree 5) using a single universal spectral recipe, with zero special-family logic. However, a finite benchmark suite proves nothing about unseen $V$ at arbitrary $n$.
2. **Exact Inverse Characterization of $T_{\mathcal{K}}(V; \delta_0) \succeq I$:** Theorem 1 reduces the strict form of LRC to showing that for every non-tight $V$, some finite $\mathcal{K}$ has $\lambda_{\min}(T_{\mathcal{K}}(V; \delta_0)) < 1$, and Theorem 2(2) extracts the first two analytic inverse consequences of $T_\pm(V; \delta_0) \succeq I$. Turning $T_{\mathcal{K}_V}(V; \delta_0) \succeq I$ (or $\mathcal{H}_{2k+1}(N_{\delta_0}; w^*) \le 0$) into a **structural inverse theorem** that forces $V$ to have rigid arithmetic/Wills-type structure (and then handling near-tight sets via a finite-degree or expanded-$\mathcal{K}$ ladder) remains the central open analytic bridge.
3. **Asymptotic Bandwidth/Degree Trade-off Near Tight Families:** The `Almost-Wills [1..19, 21]` example proves that $(\mathcal{K}_V, \mathcal{H}_3)$ is **not** universally sufficient at fixed degree 3 as $n$ grows near tight families: either the tilted Hankel degree $2k+1$ or the spectral support $\mathcal{K}$ must adapt when the lonely window shrinks to width $O(1/n^2)$.
4. **Independent Review:** All analytic proofs in Theorems 1–4 are currently `HYPOTHESIS` and require independent human verification before promotion.
