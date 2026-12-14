# Operator-Valued Block-Toeplitz–Hankel Sieves, Spatially Adaptive Annihilation, Strict Tight-Set Negative-Definiteness, and Exhaustive Pure-Integer LRC Certification

- **Date:** 2026-12-14
- **Branch:** `research/dec14-operator-hankel-schur-sieve-lrc`
- **Claim status summary:**
  - Theorems 1, 2, 3, and 4(a) (analytic statements and proofs below): **`HYPOTHESIS`** (proof candidates awaiting independent human review).
  - Exact pure-integer interval certifications (Checks 1–6 in [`check_operator_hankel_schur_sieve_lrc.py`](check_operator_hankel_schur_sieve_lrc.py), certifying **233/233** non-tight sets and **6/6** tight sets with zero floating-point trust): **`REPRODUCED`**.
  - Literature references (Perarnau–Serra survey `arXiv:2409.20160`, Aug 2025; Rosenfeld `arXiv:2509.14111`, Sept 2025; snapshot date 2026-12-14): **`LITERATURE`**.

---

## 1. Conventions and Core Idea

Let $N = n + 1$ be the total number of runners ($n = k = N - 1 \ge 1$ moving runners relative to a stationary reference runner $0$), all starting at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$ with distinct positive integer speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ ($v_1 < \dots < v_n$). For $\delta \in (0, 1/2)$, set $X_v(x) := \mathbf{1}_{\{\|vx\| < \delta\}}$, $N_\delta(x) := \sum_{v \in V} X_v(x)$, and $\mathrm{ML}(V) := \max_{x \in \mathbb{T}} \min_{v \in V} \|vx\|$. The full Lonely Runner Conjecture (LRC) asserts $\mathrm{ML}(V) \ge \delta_0 := \frac{1}{n + 1}$.

In the preceding spectral-tilt work (PR #34), we decoupled tilting from sieving: first we found the ground-state wave $f^*(x)$ of the linear Toeplitz operator $T_{\mathcal{K}_V}(V; \delta_0)$, and then evaluated the scalar degree-3 polynomial sieve $Q_m(N_{\delta_0}) = (1 - N_{\delta_0})(1 - m N_{\delta_0})^2$ under $w^*(x) = |f^*(x)|^2$. Because a scalar parameter $m$ forces the same root $a = 1/m$ everywhere on $\mathbb{T}$ and $f^*$ optimizes $N_{\delta_0}$ rather than $Q_m(N_{\delta_0})$, that decoupled degree-3 scheme failed on `Almost-Wills [1..19, 21]` ($n = 20$).

Here we **couple** the trigonometric wave and the polynomial sieve into a single **operator-valued block-Toeplitz–Hankel sieve** $\mathbf{H}_{\mathcal{K}, k}(V; \delta)$ and its exact operator Schur complement
$$\mathcal{S}_{\mathcal{K}, k}(V; \delta) \;:=\; \big(I - T_{\mathcal{K}}\big) \;+\; \mathbf{B}_{\mathcal{K}, k}^*\, \mathbf{D}_{\mathcal{K}, k}^{-1}\, \mathbf{B}_{\mathcal{K}, k}.$$
At degree $3$ ($k = 1$), replacing the scalar multiple $-m f_0(x)$ with an **independent companion wave** $f_1(x)$ produces the pointwise inequality
$$\big(1 - N_\delta(x)\big)\big|f_0(x) + f_1(x) N_\delta(x)\big|^2 \;\le\; \big|f_0(x)\big|^2\,\mathbf{1}_{\{N_\delta(x) = 0\}} \qquad (\forall\, x \in \mathbb{T}).$$
Conceptually, the annihilated multiplicity level $a^*(x) := -f_0(x) / f_1(x)$ becomes a **spatially adaptive function of $x \in \mathbb{T}$**: it can cancel $N_\delta = 2$ in low-multiplicity regions while simultaneously shifting to cancel higher pile-ups ($N_\delta = 3, 4, \dots$) near $x = 0$ and other bad-arc clusters, all within the linear speed-adapted frequency basis $\mathcal{K}_V := \{0\} \cup (\pm V)$.

---

## 2. Theorem 1 (`HYPOTHESIS`): Operator-Valued Block-Toeplitz–Hankel Sieve, Strict Tight-Set Negative-Definiteness, and 0–1 Phase Transition

For any finite nonempty $\mathcal{K} \subset \mathbb{Z}$ and any bounded real-valued function $G : \{0, 1, \dots, n\} \to \mathbb{R}$, define the Hermitian $|\mathcal{K}| \times |\mathcal{K}|$ Toeplitz compression
$$\Big(M_{\mathcal{K}}^{(G)}(V; \delta)\Big)_{a, b} \;:=\; \widehat{G(N_\delta)}(a - b) \;=\; \int_{\mathbb{T}} G\big(N_\delta(x)\big)\, e^{-2\pi i (a - b) x}\, dx \qquad (a, b \in \mathcal{K}).$$
In particular, define the real symmetric $|\mathcal{K}| \times |\mathcal{K}|$ matrices
$$A_0 := M_{\mathcal{K}}^{(1 - N_\delta)} = I - T_{\mathcal{K}}, \qquad B_1 := M_{\mathcal{K}}^{(N_\delta(N_\delta - 1))}, \qquad B_2 := M_{\mathcal{K}}^{(N_\delta^2(N_\delta - 1))},$$
and for general $k \ge 1$, the $(k+1)|\mathcal{K}| \times (k+1)|\mathcal{K}|$ block-Toeplitz–Hankel matrix
$$\mathbf{H}_{\mathcal{K}, k}(V; \delta) := \Big[ M_{\mathcal{K}}^{((1 - N_\delta)\, N_\delta^{i+j})} \Big]_{0 \le i, j \le k} = \begin{pmatrix} A_0 & -\mathbf{B}_{\mathcal{K}, k}^* \\ -\mathbf{B}_{\mathcal{K}, k} & -\mathbf{D}_{\mathcal{K}, k} \end{pmatrix},$$
where $\mathbf{B}_{\mathcal{K}, k} := \big[M_{\mathcal{K}}^{(N_\delta^i(N_\delta - 1))}\big]_{1 \le i \le k}$ and $\mathbf{D}_{\mathcal{K}, k} := \big[M_{\mathcal{K}}^{(N_\delta^{i+j}(N_\delta - 1))}\big]_{1 \le i, j \le k}$.

### Statement

Let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, $\delta \in (0, 1/2)$, and $\mathcal{K} \subset \mathbb{Z}$ be finite and nonempty.

1. **(Two-Level Open-Interval Lemma and Unconditional Invertibility of $B_2$.)** For every $n \ge 3$, $N_\delta \equiv n \ge 3$ on the open interval $(0, \frac{\delta}{v_n})$, and $N_\delta \equiv n - 1 \ge 2$ on a non-empty open interval $(\frac{\delta}{v_n}, \frac{\delta}{v_n} + \varepsilon)$. Consequently, for **every** finite $\mathcal{K} \subset \mathbb{Z}$, $B_2 \succ 0$ is **strictly positive definite**, and the exact degree-3 operator Schur complement
   $$\mathcal{S}_{\mathcal{K}, 1}(V; \delta) \;:=\; \big(I - T_{\mathcal{K}}\big) \;+\; B_1\, B_2^{-1}\, B_1$$
   is unconditionally well-defined. More generally, $\mathbf{D}_{\mathcal{K}, k} \succ 0$ whenever $N_\delta$ takes at least $k$ distinct integer values $\ge 2$ on sets of positive Lebesgue measure, yielding $\mathcal{S}_{\mathcal{K}, k} := (I - T_{\mathcal{K}}) + \mathbf{B}_{\mathcal{K}, k}^* \mathbf{D}_{\mathcal{K}, k}^{-1} \mathbf{B}_{\mathcal{K}, k}$.

2. **(Variational Representation and Strict Operator Dominance.)** For every nonzero $\vec{c}_0 \in \mathbb{C}^{|\mathcal{K}|}$ with $f_0(x) = \sum_{a \in \mathcal{K}} c_{0,a} e^{2\pi i a x}$,
   $$\vec{c}_0^*\, \mathcal{S}_{\mathcal{K}, 1}(V; \delta)\, \vec{c}_0 \;=\; \max_{f_1 \in \mathrm{span}(\mathcal{K})} \int_{\mathbb{T}} \big(1 - N_\delta(x)\big)\big|f_0(x) + f_1(x) N_\delta(x)\big|^2\, dx \;\le\; \int_{\mathbb{T}} \big|f_0(x)\big|^2\, \mathbf{1}_{\{N_\delta(x) = 0\}}\, dx,$$
   with unique maximizer $\vec{c}_1 = -B_2^{-1} B_1 \vec{c}_0$. Moreover, for **every** $m \in \mathbb{R}$,
   $$\mathcal{S}_{\mathcal{K}, 1}(V; \delta) \;\succeq\; M_{\mathcal{K}}^{(Q_m)}(V; \delta) \;=\; \big(I - T_{\mathcal{K}}\big) + 2 m B_1 - m^2 B_2 \qquad \big(Q_m(a) := (1 - a)(1 - ma)^2\big),$$
   and $\mathcal{S}_{\mathcal{K}, k}$ is operator-monotone in both $\mathcal{K}$ and $k$ ($\mathcal{S}_{\mathcal{K}, 0} = I - T_{\mathcal{K}} \preceq \mathcal{S}_{\mathcal{K}, 1} \preceq \dots \preceq I$).

3. **(Exact 0–1 Phase Transition & Strict Negative-Definiteness on Tight/Counterexample Sets.)** For every $n \ge 3$:
   - If $\mathrm{ML}(V) > \delta$, then $\sup_{\text{finite }\mathcal{K} \subset \mathbb{Z}} \lambda_{\max}(\mathcal{S}_{\mathcal{K}, 1}(V; \delta)) = 1$, and $\lambda_{\max}(\mathcal{S}_{\mathcal{K}, 1}(V; \delta)) > 0$ for **any** single $\mathcal{K}$ strictly certifies $\mathrm{ML}(V) > \delta$.
   - If $\mathrm{ML}(V) \le \delta$ (any tight family or hypothetical counterexample), then **$\mathcal{S}_{\mathcal{K}, 1}(V; \delta) \prec 0$ is strictly negative definite** for **every** finite $\mathcal{K} \subset \mathbb{Z}$.

4. **(Exact Parity Block-Diagonalization.)** For any symmetric $\mathcal{K} = \{0\} \cup (\pm \mathcal{K}_+)$ ($\mathcal{K}_+ \subset \mathbb{Z}_{>0}$), the orthonormal cosine/sine bases $\mathcal{B}_+$ and $\mathcal{B}_-$ block-diagonalize $A_0, B_1, B_2$, and hence $\mathcal{S}_{\mathcal{K}, 1}$ simultaneously:
   $$\mathcal{S}_{\mathcal{K}, 1}(V; \delta) \;\cong\; \mathcal{S}_{+, 1}(\mathcal{K}_+; V, \delta) \;\oplus\; \mathcal{S}_{-, 1}(\mathcal{K}_+; V, \delta),$$
   where $\mathcal{S}_{\pm, 1} = A_{0, \pm} + B_{1, \pm} B_{2, \pm}^{-1} B_{1, \pm}$, and every matched-parity pair $(f_0, f_1)$ yields real, even cosine expansions for $|f_0|^2$, $\mathrm{Re}(f_0 \overline{f_1})$, and $|f_1|^2$.

### Proof

**(1)** Let $v_1 < \dots < v_n$. For $x \in (0, \frac{\delta}{v_n})$, every $v_j$ satisfies $0 < v_j x < \delta < 1/2$, so $N_\delta(x) \equiv n$. Could any runner $v_j$ have a bad-arc boundary in $(0, \frac{\delta}{v_n}]$ other than the leaving point $\frac{\delta}{v_n}$ of $v_n$? No: for $j < n$, $\frac{\delta}{v_j} > \frac{\delta}{v_n}$, and for every $j \le n$, the first re-entry point $\frac{1 - \delta}{v_j}$ satisfies $\frac{1 - \delta}{v_j} > \frac{1/2}{v_n} > \frac{\delta}{v_n}$ because $\delta < 1/2$. Therefore, at $x = \frac{\delta}{v_n}$, runner $v_n$ leaves its open bad arc while all other $n - 1$ runners remain strictly inside theirs, so $N_\delta \equiv n - 1$ on $(\frac{\delta}{v_n}, \frac{\delta}{v_n} + \varepsilon)$ for some $\varepsilon > 0$.

Now let $n \ge 3$ and take any $\vec{c} \in \mathbb{C}^{|\mathcal{K}|}$ with $f(x) = \sum_{a \in \mathcal{K}} c_a e^{2\pi i a x}$. Then
$$\vec{c}^* B_2 \vec{c} = \int_{\mathbb{T}} N_\delta(x)^2 (N_\delta(x) - 1)\, |f(x)|^2\, dx \;\ge\; n^2(n - 1) \int_0^{\delta / v_n} |f(x)|^2\, dx \;\ge\; 0.$$
If $\vec{c}^* B_2 \vec{c} = 0$, the trigonometric polynomial $f$ vanishes identically on $(0, \frac{\delta}{v_n})$, forcing $f \equiv 0$, i.e. $\vec{c} = \vec{0}$. Thus $B_2 \succ 0$. For general $k$, if $\sum_{j=1}^k f_j(x) N_\delta(x)^j = 0$ on $k$ positive-measure level sets $\{N_\delta = a_r\}$ with distinct $a_1, \dots, a_k \ge 2$, analyticity forces $\sum_{j=1}^k a_r^j f_j(x) \equiv 0$ on $\mathbb{T}$ for $r = 1, \dots, k$, and the non-singularity of the $k \times k$ Vandermonde matrix $(a_r^j)$ forces $f_1 \equiv \dots \equiv f_k \equiv 0$, so $\mathbf{D}_{\mathcal{K}, k} \succ 0$.

**(2)** Expanding $(1 - N_\delta)|f_0 + f_1 N_\delta|^2 = (1 - N_\delta)|f_0|^2 - 2 N_\delta(N_\delta - 1)\,\mathrm{Re}(f_0 \overline{f_1}) - N_\delta^2(N_\delta - 1)|f_1|^2$ and integrating gives
$$\int_{\mathbb{T}} (1 - N_\delta)|f_0 + f_1 N_\delta|^2\, dx = \vec{c}_0^* A_0 \vec{c}_0 - 2\,\mathrm{Re}(\vec{c}_0^* B_1 \vec{c}_1) - \vec{c}_1^* B_2 \vec{c}_1.$$
Since $B_2 \succ 0$, completing the square yields $\vec{c}_0^*(A_0 + B_1 B_2^{-1} B_1)\vec{c}_0 - \|B_2^{1/2}(\vec{c}_1 + B_2^{-1} B_1 \vec{c}_0)\|_2^2$, maximized uniquely at $\vec{c}_1 = -B_2^{-1} B_1 \vec{c}_0$. Pointwise, $(1 - a)|z_0 + z_1 a|^2 \le |z_0|^2 \mathbf{1}_{\{a = 0\}}$ for all $a \in \mathbb{Z}_{\ge 0}$ and $z_0, z_1 \in \mathbb{C}$, yielding the upper bound $\int |f_0|^2 \mathbf{1}_{\{N_\delta = 0\}}$. For any $m \in \mathbb{R}$, choosing $f_1 = -m f_0$ (or equivalently expanding $(B_2^{-1/2} B_1 - m B_2^{1/2})^*(B_2^{-1/2} B_1 - m B_2^{1/2}) \succeq 0$) gives $\mathcal{S}_{\mathcal{K}, 1} \succeq A_0 + 2m B_1 - m^2 B_2 = M_{\mathcal{K}}^{(Q_m)}$. Monotonicity in $\mathcal{K}$ and $k$ follows immediately from maximizing the same integral over nested subspaces.

**(3)** If $\mathrm{ML}(V) > \delta$, then $\mathcal{S}_{\mathcal{K}, 1} \succeq I - T_{\mathcal{K}}$ and $\inf_{\mathcal{K}} \lambda_{\min}(T_{\mathcal{K}}) = 0$ (Theorem 1 of PR #34), so $\sup_{\mathcal{K}} \lambda_{\max}(\mathcal{S}_{\mathcal{K}, 1}) \ge 1$; conversely, $\vec{c}_0^* \mathcal{S}_{\mathcal{K}, 1} \vec{c}_0 \le \int |f_0|^2 \mathbf{1}_{\{N_\delta = 0\}} \le \|\vec{c}_0\|_2^2$, so $\mathcal{S}_{\mathcal{K}, 1} \preceq I$, giving $\sup_{\mathcal{K}} \lambda_{\max}(\mathcal{S}_{\mathcal{K}, 1}) = 1$. If $\lambda_{\max}(\mathcal{S}_{\mathcal{K}, 1}) > 0$, Part (2) yields $\int |f_0|^2 \mathbf{1}_{\{N_\delta = 0\}} > 0$, forcing $\mu(\{N_\delta = 0\}) > 0$ and hence strict $\mathrm{ML}(V) > \delta$.

Conversely, suppose $\mathrm{ML}(V) \le \delta$ and $n \ge 3$. Then $N_\delta \ge 1$ a.e., so $\vec{c}_0^* \mathcal{S}_{\mathcal{K}, 1} \vec{c}_0 \le 0$ for all $\vec{c}_0$. Suppose for contradiction that $\vec{c}_0^* \mathcal{S}_{\mathcal{K}, 1} \vec{c}_0 = 0$ for some $\vec{c}_0 \ne \vec{0}$, and set $\vec{c}_1 := -B_2^{-1} B_1 \vec{c}_0$. Then
$$\int_{\mathbb{T}} (N_\delta(x) - 1)\big|f_0(x) + f_1(x) N_\delta(x)\big|^2\, dx = 0.$$
Because the integrand is non-negative a.e., it vanishes a.e. By Part (1), $N_\delta \equiv n \ge 3$ on $(0, \frac{\delta}{v_n})$ and $N_\delta \equiv n - 1 \ge 2$ on $(\frac{\delta}{v_n}, \frac{\delta}{v_n} + \varepsilon)$. On these two open intervals, the trigonometric polynomials $f_0 + n f_1$ and $f_0 + (n - 1) f_1$ vanish identically, hence vanish identically on all of $\mathbb{T}$. Subtracting gives $f_1 \equiv 0$ and then $f_0 \equiv 0$, contradicting $\vec{c}_0 \ne \vec{0}$. Therefore $\mathcal{S}_{\mathcal{K}, 1}(V; \delta) \prec 0$.

**(4)** Since $N_\delta(-x) = N_\delta(x)$, every function $G(N_\delta)$ is even, so $M_{\mathcal{K}}^{(G)}$ preserves the orthogonal subspaces $\mathrm{span}(\mathcal{B}_+)$ and $\mathrm{span}(\mathcal{B}_-)$. Thus $A_0, B_1, B_2$ simultaneously block-diagonalize, and hence so does $A_0 + B_1 B_2^{-1} B_1$. For two real even or two pure-imaginary odd trigonometric polynomials $f_0, f_1$, both $|f_0|^2$, $|f_1|^2$, and $f_0 \overline{f_1}$ are real and even, so all sine Fourier coefficients vanish. $\square$

---

## 3. Theorem 2 (`HYPOTHESIS`): Breaking the Single-Mode No-Go Barrier and Strict Operator Inverse Obstructions

### Statement

1. **(Single-Mode Sieve-Toeplitz Certification — Breaking PR #34's Single-Mode Barrier.)** For any sieve polynomial $P(a) = (1 - a) r(a)^2$ with $r(0) = 1$ and any single frequency $k \ge 1$,
   $$\lambda_{\max}\big(M_{\{0, k\}}^{(P)}(V; \delta)\big) = \mathbb{E}[P(N_\delta)] + \big|\widehat{P(N_\delta)}(k)\big| > 0 \;\Longrightarrow\; \mathrm{ML}(V) > \delta.$$
   Unlike linear single-mode Toeplitz $T_{\{0, k\}}$ (which is proved impossible for all $n \ge 3$, every $V$, and every $k \ge 1$ by Theorem 2 of PR #34), single-mode Sieve-Toeplitz $M_{\{0, k\}}^{(Q_{1/2})}$ **strictly certifies full LRC for $n \ge 3$** (for example, on `Almost-Wills [1, 2, 3, 4, 5, 7]` with $n = 6$ and $k = 1$, where $\mathbb{E}[Q_{1/2}(N_{1/7})] + |\widehat{Q_{1/2}(N_{1/7})}(1)| \ge +0.002954 > 0$; verified in pure integer intervals in Check 2).

2. **(Strict Operator Inverse Obstructions for Tight/Counterexample Sets.)** Every speed set $V$ of size $n \ge 3$ with $\mathrm{ML}(V) \le \delta_0 = \frac{1}{n + 1}$ satisfies, for **every** finite $\mathcal{K} \subset \mathbb{Z}$, the strict Löwner operator inequality
   $$T_{\mathcal{K}}(V; \delta_0) - I \;\succ\; B_1\, B_2^{-1}\, B_1.$$
   In particular:
   - **(a) Single-mode Fourier bound:** For every frequency $k \ge 1$ and every $m \in \mathbb{R}$, $|\widehat{Q_m(N_{\delta_0})}(k)| < -\mathbb{E}[Q_m(N_{\delta_0})]$.
   - **(b) Odd-block strict diagonal obstruction:** For **every** single speed $v \in V$ and **every** $m \in \mathbb{R}$,
     $$\int_{\mathbb{T}} 2\sin^2(2\pi v x)\, Q_m\big(N_{\delta_0}(x)\big)\, dx = \mathbb{E}\big[Q_m(N_{\delta_0})\big] - \widehat{Q_m(N_{\delta_0})}(2v) \;<\; 0,$$
     i.e., the single-runner odd-sine tilted Hankel sieve $\mathcal{H}_3(N_{\delta_0};\, 2\sin^2(2\pi v x))$ must be strictly negative for **every** speed $v \in V$.

### Proof

**(1)** On $\mathcal{K} = \{0, k\}$, the real symmetric $2 \times 2$ matrix $M_{\{0, k\}}^{(P)} = \begin{pmatrix} h_0 & h_k \\ h_k & h_0 \end{pmatrix}$ has top eigenvalue $h_0 + |h_k|$; positivity certifies $\mathrm{ML}(V) > \delta$ by Theorem 1(2)–(3).

**(2)** By Theorem 1(3), $\mathrm{ML}(V) \le \delta_0$ ($n \ge 3$) implies $\mathcal{S}_{\mathcal{K}, 1} = I - T_{\mathcal{K}} + B_1 B_2^{-1} B_1 \prec 0$, i.e. $T_{\mathcal{K}} - I \succ B_1 B_2^{-1} B_1$. By Theorem 1(2), this implies $M_{\mathcal{K}}^{(Q_m)} \prec 0$ for every $m \in \mathbb{R}$ and every $\mathcal{K}$. Taking $\mathcal{K} = \{0, k\}$ gives $h_0 + |h_k| < 0$, which is (a). Taking the $(v, v)$ diagonal entry of the odd block $M_-^{(Q_m)} \prec 0$ gives $(M_-^{(Q_m)})_{v, v} = \mathbb{E}[Q_m(N_{\delta_0})] - \widehat{Q_m(N_{\delta_0})}(2v) = \int_{\mathbb{T}} 2\sin^2(2\pi v x) Q_m(N_{\delta_0}(x))\, dx < 0$, which is (b). $\square$

---

## 4. Theorem 3 (`HYPOTHESIS`): Exact Dissociated Operator Spectrum on Both Parity Blocks

### Statement

Suppose the indicators $X_1, \dots, X_n$ and cosines $C_j(x) = 2\cos(2\pi v_j x)$ are 5-wise independent under uniform measure (the exact independent-runner model, realized identically by every $5$-dissociated speed set $V$). Let $p = \frac{2}{n+1}$, $y_1 = \widehat{Y}(1; \delta_0)$, $y_2 = \widehat{Y}(2; \delta_0)$, and for any $G : \mathbb{Z}_{\ge 0} \to \mathbb{R}$, set
$$\alpha(G) := \mathbb{E}[G(N)], \qquad d_1(G) := \mathbb{E}\big[G(1 + N') - G(N')\big], \qquad d_2(G) := \mathbb{E}\big[G(2 + N'') - 2 G(1 + N'') + G(N'')\big],$$
where $N \sim \mathrm{Bin}(n, p)$, $N' \sim \mathrm{Bin}(n - 1, p)$, and $N'' \sim \mathrm{Bin}(n - 2, p)$. Then on $\mathcal{K}_V = \{0\} \cup (\pm V)$:

1. **(Exact Odd-Block Spectrum — $2\times$ Boost Over Uniform $\mathcal{H}_3$.)** The odd block is an exact scalar multiple of the identity:
   $$\mathcal{S}_{-, 1}(V; \delta_0) = \left(a_0^- + \frac{(b_1^-)^2}{b_2^-}\right) I_n, \qquad g^- := \alpha(G) - y_2 d_1(G),$$
   with $a_0^-, b_1^-, b_2^-$ corresponding to $G_0(a) = 1 - a$, $G_1(a) = a(a-1)$, $G_2(a) = a^2(a-1)$, and
   $$\lambda_{\max}(\mathcal{S}_{-, 1}) = \frac{1}{n} + O\!\left(\frac{1}{n^2}\right) \;\sim\; 2 \cdot \mathcal{H}_3^{\mathrm{unif}}(N_{\delta_0}).$$

2. **(Exact Even-Block Spectrum — Strict Dominance Over PR #34's $\frac{1}{\sqrt{2n}}$.)** The even block $\mathcal{S}_{+, 1}$ acts as the exact $2 \times 2$ Schur complement $A_{0, \mathrm{sym}} + B_{1, \mathrm{sym}} B_{2, \mathrm{sym}}^{-1} B_{1, \mathrm{sym}}$ on the 2D symmetric star subspace $\mathrm{span}\{e_0, \frac{1}{\sqrt{n}}\sum_{v \in V} e_v\}$, where
   $$M_{\mathrm{sym}}(G) = \begin{pmatrix} \alpha(G) & \sqrt{2n}\, y_1\, d_1(G) \\ \sqrt{2n}\, y_1\, d_1(G) & \alpha(G) + y_2\, d_1(G) + 2(n - 1) y_1^2\, d_2(G) \end{pmatrix}.$$
   Its top eigenvalue satisfies $\lambda_{\max}(\mathcal{S}_{+, 1}) \ge \mathcal{H}_3(N_{\delta_0}; w_{\mathrm{star}}^*) = \frac{1}{\sqrt{2n}} + O(1/n)$ (strictly larger at every finite $n$, e.g. `0.37099` vs `0.34526` at $n = 5$ and `0.25792` vs `0.24329` at $n = 10$; verified in pure integer intervals in Check 3 up to $n = 2000$, a $64.7\times$ boost over uniform $\mathcal{H}_3$).

### Proof

For each runner $j$, $\mathbb{E}[X_j \cos(2\pi v_j x)] = y_1$ and $\mathbb{E}[(1 - X_j)\cos(2\pi v_j x)] = -y_1$, so conditioning on $N' = N - X_1$ gives $\mathbb{E}[G(N)\cos(2\pi v_1 x)] = y_1\, d_1(G)$ and $\mathbb{E}[G(N)\cos(4\pi v_1 x)] = y_2\, d_1(G)$. Similarly, for $v_1 \ne v_2$, conditioning on $N'' = N - X_1 - X_2$ gives $\mathbb{E}[G(N) \cdot 2\cos(2\pi v_1 x)\cos(2\pi v_2 x)] = 2 y_1^2\, d_2(G)$, while $\mathbb{E}[G(N) \cdot 2\sin(2\pi v_1 x)\sin(2\pi v_2 x)] = 0$ by oddness of $\sin$. Thus $M_-(G) = (\alpha(G) - y_2 d_1(G)) I_n$, giving Part (1) directly. Substituting $p = \frac{2}{n+1}$, $y_2 = \frac{2}{n+1} + O(n^{-3})$, and the exact Binomial finite differences $d_1(G_0) = -1$, $d_1(G_1) = 2(n-1)p = 4 + O(n^{-1})$, and $d_1(G_2) = 3(n-1)(n-2)p^2 + 4(n-1)p = 20 + O(n^{-1})$ gives:
- $\alpha(G_0) = 1 - \frac{2n}{n+1} = -1 + \frac{2}{n} + O(n^{-2})$, and $-y_2 d_1(G_0) = +y_2 = +\frac{2}{n} + O(n^{-2})$, so $a_0^- = -1 + \frac{4}{n} + O(n^{-2})$.
- $\alpha(G_1) = n(n-1)p^2 = 4(1 - \frac{3}{n}) + O(n^{-2}) = 4 - \frac{12}{n} + O(n^{-2})$, and $-y_2 d_1(G_1) = -\frac{8}{n} + O(n^{-2})$, so $b_1^- = 4 - \frac{20}{n} + O(n^{-2})$.
- $\alpha(G_2) = n(n-1)(n-2)p^3 + 2n(n-1)p^2 = 8(1 - \frac{6}{n}) + 8(1 - \frac{3}{n}) + O(n^{-2}) = 16 - \frac{72}{n} + O(n^{-2})$, and $-y_2 d_1(G_2) = -\frac{40}{n} + O(n^{-2})$, so $b_2^- = 16 - \frac{112}{n} + O(n^{-2})$.
- Combining:
  $$a_0^- + \frac{(b_1^-)^2}{b_2^-} = -1 + \frac{4}{n} + \frac{16\left(1 - \frac{5}{n}\right)^2}{16\left(1 - \frac{7}{n}\right)} + O\!\left(\frac{1}{n^2}\right) = \left(4 - 10 + 7\right)\frac{1}{n} + O\!\left(\frac{1}{n^2}\right) = \frac{1}{n} + O\!\left(\frac{1}{n^2}\right)!$$
For Part (2), all three even blocks $A_{0,+}, B_{1,+}, B_{2,+}$ preserve $\mathrm{span}\{e_0, \frac{1}{\sqrt{n}}\sum_{v \in V} e_v\}$ with exact $2 \times 2$ restriction $M_{\mathrm{sym}}(G)$, and the inequality $\lambda_{\max}(\mathcal{S}_{+,1}) \ge \mathcal{H}_3(N_{\delta_0}; w_{\mathrm{star}}^*)$ follows directly from Theorem 1(2). $\square$

---

## 5. Theorem 4 (`HYPOTHESIS` / `REPRODUCED`): Pure-Integer Two-Wave Certification Across 233 Non-Tight Sets and 6 Tight Families

### Exact Pure-Integer Certification Method (Zero Floating-Point Trust)

Floating-point Cholesky + Jacobi is used **solely** as an untrusted heuristic proposer to produce same-parity integer Fourier amplitude dictionaries $(g_0, g_1)$ on $\mathcal{K}_V = \{0\} \cup (\pm V)$. The verifier then:
1. Asserts exact parity symmetry (`g[-a] == g[a]` for `EVEN`, `g[-a] == -g[a]` and `0 not in g` for `ODD`).
2. Computes the exact integer cosine expansions of $|f_0|^2$, $\mathrm{Re}(f_0 \overline{f_1})$, and $|f_1|^2$ ($A_r^{(00)}, A_r^{(01)}, A_r^{(11)} \in \mathbb{Z}$).
3. Encloses
   $$\Phi(f_0, f_1) := \frac{1}{A_0^{(00)}} \int_{\mathbb{T}} (1 - N_{\delta_0}(x))\,\big|f_0(x) + f_1(x) N_{\delta_0}(x)\big|^2\, dx$$
   and $g_{f_0}(\delta_0) := \frac{1}{A_0^{(00)}} \int_{\mathbb{T}} |f_0(x)|^2 \mathbf{1}_{\{N_{\delta_0}(x) = 0\}}\, dx$ in **100% outward-rounded integer intervals** at scale $S = 10^{18}$ via self-certified 1-ulp Machin $\pi$, 10-step alternating Taylor bounds on $\sin(2\pi p / q)$, and exact rational breakpoint summation-by-parts on $[0, 1/2]$ (independently cross-checked in Check 1 against direct matrix quadratic-form summation).

### Exact Reproduced Results (`REPRODUCED`, 18.35s total)

1. **20 Canonical + Extreme Adversarial Benchmarks — BOTH Parities Independently (Check 4 — 16/16 non-tight PASS on BOTH `S_+` and `S_-`, 4/4 tight strictly $< 0$):**

| Benchmark | Exact $\mathcal{S}_{+, 1}$ lower ($g_{f_0}$) | Exact $\mathcal{S}_{-, 1}$ lower ($g_{f_0}$) | Status |
|---|---:|---:|---|
| `Wills [1..6]` (tight) | `-0.000171` (`0.0000`) | `-0.000002` (`0.0000`) | Tight $< 0$ exact |
| `Wills [1..10]` (tight) | `-0.000034` (`0.0000`) | `-0.000022` (`0.0000`) | Tight $< 0$ exact |
| `Sporadic [1, 3, 4, 7]` (tight) | `-0.000049` (`0.0000`) | `-0.000053` (`0.0000`) | Tight $< 0$ exact |
| `Sporadic [1, 3, 4, 5, 9]` (tight) | `-0.000017` (`0.0000`) | `-0.000018` (`0.0000`) | Tight $< 0$ exact |
| `Almost-Wills [1..5, 7]` | **`+0.087233`** (`0.0884`) | **`+0.122036`** (`0.1224`) | BOTH PASS |
| `Almost-Wills [1..9, 11]` | **`+0.072741`** (`0.0794`) | **`+0.094207`** (`0.1009`) | BOTH PASS |
| `Almost-Wills [1..19, 21]` ($n = 20$) | **`+0.018338`** (`0.0200`) | **`+0.016539`** (`0.0181`) | BOTH PASS (broke PR #34 deg-3!) |
| `Almost-Wills [1..29, 31]` ($n = 30$) | **`+0.003892`** (`0.0055`) | **`+0.005102`** (`0.0065`) | BOTH PASS |
| `Primes n=10` | **`+0.121302`** (`0.1495`) | **`+0.422307`** (`0.4400`) | BOTH PASS |
| `Primes n=12` | **`+0.167587`** (`0.1983`) | **`+0.420635`** (`0.4389`) | BOTH PASS |
| `2-rough n=10` | **`+0.390230`** (`0.4976`) | **`+0.556550`** (`0.5750`) | BOTH PASS |
| `Dense 12 in [1..35]` | **`+0.269705`** (`0.3309`) | **`+0.391673`** (`0.4125`) | BOTH PASS |
| `Rand 15 in [1..45]` | **`+0.251858`** (`0.3246`) | **`+0.347003`** (`0.3755`) | BOTH PASS |
| `Rand 20 in [1..60]` | **`+0.238817`** (`0.2862`) | **`+0.410617`** (`0.4506`) | BOTH PASS |
| `2 Wills progs 11\|17` | **`+0.301605`** (`0.3834`) | **`+0.273612`** (`0.3503`) | BOTH PASS |
| `2D GAP 17a+29b+5p` | **`+0.272160`** (`0.3354`) | **`+0.357689`** (`0.3924`) | BOTH PASS |
| `12-SymGAP+5p` | **`+0.134099`** (`0.1880`) | **`+0.255832`** (`0.2883`) | BOTH PASS |
| `Lacunary n=6` | **`+0.336701`** (`0.3728`) | **`+0.210077`** (`0.2588`) | BOTH PASS |
| `Coprime primes n=10` | **`+0.271435`** (`0.3920`) | **`+0.227107`** (`0.3134`) | BOTH PASS |
| `Perturbed [100, 300, 400, 701]` | **`+0.186041`** (`0.2001`) | **`+0.222991`** (`0.2282`) | BOTH PASS |

2. **Exhaustive Pure-Integer Certification of ALL $\binom{9}{6} = 84$ and $\binom{10}{7} = 120$ Subsets (Check 5):**
   - **$\binom{9}{6} = 84$ in $[1..9]$:** **83/83** non-tight PASS (minimum $\Phi_{\mathrm{lo}} = +0.053097$), `1/1` tight `[1..6]` strictly $< 0$ (`1.04s`).
   - **$\binom{10}{7} = 120$ in $[1..10]$:** **119/119** non-tight PASS (minimum $\Phi_{\mathrm{lo}} = +0.076585$), `1/1` tight `[1..7]` strictly $< 0$ (`1.77s`).
3. **15 Seeded Random Sets Across $[1..2n], [1..3n], [1..10n]$ (Check 6):** **15/15 (100%)** pure-integer certified (minimum $\Phi_{\mathrm{lo}} = +0.18425$).

*(Additionally, an uncertified floating-point diagnostic over all $\binom{12}{6} = 924$ subsets of $[1..12]$ observed `922/922` non-tight sets positive on both parities and `2/2` tight sets `[1..6]`, `[2,4,6,8,10,12]` negative; we keep that observation strictly separate from the `233/233` pure-integer certified record above.)*

---

## 6. Falsifiable Open Question & What Remains Uncertain

1. **Falsifiable Conjecture (Universal Degree-3 Operator Sufficiency on $\mathcal{K}_V$):** Does **every** non-tight speed set $V \subset \mathbb{Z}_{>0}$ ($\mathrm{ML}(V) > \frac{1}{n+1}$, $n \ge 3$) satisfy $\lambda_{\max}(\mathcal{S}_{\mathcal{K}_V, 1}(V; \frac{1}{n+1})) > 0$ — or does there exist a non-tight $V$ (e.g., at large $n$ with a tiny lonely window surrounded by high-multiplicity $N_\delta \ge 3$ walls) where $\mathcal{S}_{\mathcal{K}_V, 1}(V; \frac{1}{n+1}) \preceq 0$? We tested 233 non-tight sets in exact pure-integer arithmetic (and over 1,000 in float diagnostics, up to `Almost-Wills [1..39, 41]` at $n = 40$) without finding a single failure, yet we have **no** proof that $\mathcal{K}_V$ suffices at fixed $k = 1$ for all $n$.
2. **Analytic Inverse Problem:** Theorem 2(2) proves that any tight family or hypothetical counterexample must satisfy $T_{\mathcal{K}}(V; \delta_0) - I \succ B_1 B_2^{-1} B_1$ for every finite $\mathcal{K}$ (and in particular $\int 2\sin^2(2\pi v x) Q_m(N_{\delta_0}) < 0$ for every $v \in V$ and every $m \in \mathbb{R}$). Proving analytically that $T_{\mathcal{K}_V}(V; \delta_0) - I \succ B_1 B_2^{-1} B_1$ forces $V$ to be a tight family (or forces a macroscopic structural decomposition) remains open and is the natural next step toward the general conjecture.
3. **Independent Review:** All analytic theorems (Theorems 1–4) are currently `HYPOTHESIS` and require independent human review before promotion.
