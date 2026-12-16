# Spectral Odd-Quadrature Gram Matrices, Coherent-Beam Sum-Rich Multi-Scale Products, and Scale-Tangled Full LRC

**Date:** 2026-12-16  
**Branch:** `research/dec16-spectral-odd-quadrature-and-sumrich-fusion-lrc`  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) target $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t; \delta) = 0\}$.

---

## Claim Status Summary

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| **Theorem 1** (Exact Odd-Quadrature Gram Matrix $Q_{\mathcal{F}}(V;\delta)$ & Szegő–Fejér–Riesz Completeness) | `HYPOTHESIS` (unreviewed analytic proof; exact algebraic identity `REPRODUCED` in Check 1) | Holds for **all** finite $V \subset \mathbb{Z}_{>0}$ and **all** finite frequency banks $\mathcal{F} \subset \mathbb{Z}_{>0}$, zero structural assumptions. |
| **Theorem 2** (Coherent-Beam Identity & Breaking the Sum-Rich $T_3 > 0$ / Non-Flat Wall at Degree $m=1$) | `HYPOTHESIS` (analytic identity `REPRODUCED` in Check 1; finite-$L$ pure-`Fraction` defect bounds `REPRODUCED` in Check 2) | Pure Wills blocks $A_L = \{1,\dots,L\}$ ($T_3^{\mathrm{ord}} = \frac{L(L-1)}{2}$, ratio $L\times$) and Shifted-Wills $\{2,\dots,L+1\}$ achieve $\kappa_1^{(w)} < \frac{1}{2}$ (down to $0.151 < \frac{1}{5}$) at **degree $m=1$**. |
| **Theorem 3** (Sum-Rich Multi-Scale Coherent Product Quadrature + Block-Bonferroni Fusion at Degree $m=1$) | `HYPOTHESIS` (unreviewed analytic proof; concrete multi-scale instances up to $N = 201$ `REPRODUCED` in Check 3) | Eliminates PR #61/#62's flat-ratio and $T_3=0$ hypotheses; certifies $5$ lacunary Pure-Wills scales $+$ $39.8\%$ arbitrary high-frequency $R$ (pure first-moment, zero $Q_5$/combs) and full $\alpha \in [0.10, 0.90]$ Block-Bonferroni fusion up to $N = 201$. |
| **Theorem 4** (Unpartitioned Blind Spectral Certifications on Scale-Tangled & Wills-Poisoned Sets) | `REPRODUCED` (exact integer/rational interval certificates in Check 4; independent rational witnesses in Check 5) | Certifies full LRC ($g_V(\delta_0) > 0$) blindly with zero labels on 5 non-trivial sets where PR #61 uniform $S_V^4$ fails ($> 1$) and all naive rational probes fail. |
| **Literature Snapshot (2026-12-16)** | `LITERATURE` | Contextualizes our odd sine-polynomial measures $S_w(t)^{2m}$ against recent 2026 preprints (Xiyu Hu `arXiv:2612.02554v2`, `arXiv:2612.20846v1`). |
| **Remaining Obstacles to All-$V$ Full LRC** | `OPEN QUESTION` | Zero-measure tight sets ($g_V(\delta_0) = 0$) and a universal analytic spectral-gap bound $\lambda_{\min}(Q_{\mathcal{F}}(V;\delta_0)) < 1$ without an explicit frequency bank / lacunary separation. |

---

## 1. Motivation and Literature Context (`LITERATURE`, snapshot 2026-12-16)

In PR #61 (`research/dec15-quadrature-spectrum-first-moment-lrc`) and PR #62 (`research/dec15-quadrature-block-bonferroni-fusion-lrc`), uniform odd sine-polynomial measures $d\mu_{S_V, m} \propto S_V(t)^{2m}\,dt$ with $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ proved full LRC on multi-scale flat-band blocks fused with arbitrary-share Block-Bonferroni remainders. Two sharp structural limitations remained:

1. **The Sum-Rich / Non-Flat Block Wall ($T_3 > 0$, $\max B_j / \min B_j \to \infty$):** PR #61 and PR #62 required every structured block $B_j$ to satisfy the flat-ratio band condition $(2m+1)(\max B_j - \min B_j) < \min B_j$ (forcing $T_3(B_j) = 0$ and preventing $B_j$ from containing any Wills-like $\{1, 2, \dots, L\}$ or sum-rich substructure) and required degree $m = 2$ or $m = 3$ to beat $\kappa < \frac{1}{2}$.
2. **The Unpartitioned Scale-Tangled / Wills-Poisoned Wall:** On unpartitioned sets mixing Wills poison $\{1,\dots,10\}$ with a distant AP, tangled 3-layer scales, widely-spaced doubling pairs, or Almost-Wills $\{1,\dots,19,21\}$, the uniform measure $d\mu_{S_V, 2} \propto S_V^4\,dt$ fails ($\mathbb{E}_{\mu_{S_V, 2}}[M_V] > 1$).

**Recent Literature Snapshot (2026-12-16):**
- Xiyu Hu (`arXiv:2612.02554v2`, revised 2026-12-15) proved $\max_{t \in \mathbb{T}} |S_V(t)| \gg n^{4/7}/(\log 2n)^{9/7}$ for all $V$ via dyadic reverse Gaussian smoothing and asymmetric edge capping of the exact unweighted sine polynomial $S_V(t)$.
- `arXiv:2612.20846v1` (2026-12-13, *Reflections and lonely runners*) established full LRC for $\max V \le (2 + \varepsilon)n$ ($n \ge n_0$) by composing failed-modulus reflections into translation invariance, while noting that general-set unconditional bounds remain near Hu–Jing's $\frac{1+c}{2n}$ regime.

In this note we generalize $S_V(t)$ to **weighted odd trigonometric polynomials** $S_w(t) = \sum_{u \in \mathcal{F}} w_u \sin(2\pi u t)$ over arbitrary finite positive frequency banks $\mathcal{F} \subset \mathbb{Z}_{>0}$. This single step turns degree-$m=1$ quadrature-measure optimization into an **exact finite-dimensional symmetric eigenvalue problem** (Theorem 1), shatters the flat-ratio/$T_3=0$ wall even on **pure Wills blocks** $\{1, \dots, L\}$ at degree $m=1$ (Theorems 2–3), and blindly certifies hard scale-tangled and Wills-poisoned sets in pure integer/rational arithmetic (Theorem 4).

---

## 2. Theorem 1: Exact Odd-Quadrature Gram Matrix and Szegő–Fejér–Riesz Completeness (`HYPOTHESIS`)

Let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, $\delta \in (0, \frac{1}{2})$, and let $\mathcal{F} = \{u_1 < \dots < u_d\} \subset \mathbb{Z}_{>0}$ be any finite frequency bank. For $w \in \mathbb{R}^d \setminus \{0\}$, define
$$S_w(t) := \sum_{u \in \mathcal{F}} w_u \sin(2\pi u t), \qquad d\mu_{w, 1}(t) := \frac{2}{\|w\|_2^2} S_w(t)^2\,dt.$$

Define the real symmetric $d \times d$ **Odd-Quadrature Gram Matrix** $Q_{\mathcal{F}}(V; \delta)$ by
$$Q_{\mathcal{F}}(V; \delta)_{u, v} := \widehat{M_V}(|u - v|) - \widehat{M_V}(u + v) \qquad (u, v \in \mathcal{F}),$$
where the cosine Fourier coefficients of the even function $M_V(t; \delta) = \sum_{x \in V} \mathbf{1}_{\|x t\| < \delta}$ are
$$\widehat{M_V}(k) = \begin{cases} 2 n \delta & k = 0, \\ \displaystyle\sum_{\substack{x \in V \\ x \mid k}} c_{k/x}(\delta) & k \ge 1, \end{cases} \qquad c_h(\delta) := \frac{\sin(2\pi h \delta)}{\pi h}.$$

### Theorem 1A (Exact Rayleigh–Ritz Identity & Pure-Integer Certificate)
For every finite $V, \mathcal{F} \subset \mathbb{Z}_{>0}$, every $\delta \in (0, \frac{1}{2})$, and every $w \in \mathbb{R}^d \setminus \{0\}$:
1. $d\mu_{w, 1}$ is a probability measure on $\mathbb{T}$ vanishing at $t = 0$, and
   $$\mathbb{E}_{\mu_{w, 1}}[M_V(\delta)] = \frac{w^\top Q_{\mathcal{F}}(V; \delta)\, w}{\|w\|_2^2}, \qquad \inf_{w \in \mathbb{R}^d \setminus \{0\}} \mathbb{E}_{\mu_{w, 1}}[M_V(\delta)] = \lambda_{\min}\!\big(Q_{\mathcal{F}}(V; \delta)\big).$$
2. **Pure-Integer Certificate:** If there exists any integer vector $w \in \mathbb{Z}^d \setminus \{0\}$ such that $w^\top Q_{\mathcal{F}}(V; \delta)\, w < \|w\|_2^2$, then $\mathbb{E}_{\mu_{w, 1}}[M_V(\delta)] < 1$, hence $g_V(\delta) > 0$.

*Proof.* By orthogonality of $\{\sqrt{2}\sin(2\pi u t)\}_{u \in \mathcal{F}}$ in $L^2(\mathbb{T})$, $\int_{\mathbb{T}} 2 S_w(t)^2\,dt = \|w\|_2^2$, so $\int_{\mathbb{T}} d\mu_{w,1} = 1$. Since $2\sin(2\pi u t)\sin(2\pi v t) = \cos(2\pi(u-v)t) - \cos(2\pi(u+v)t)$ and $M_V(\cdot; \delta)$ is even,
$$\int_{\mathbb{T}} M_V(t; \delta) \cdot 2\sin(2\pi u t)\sin(2\pi v t)\,dt = \widehat{M_V}(|u - v|) - \widehat{M_V}(u + v) = Q_{\mathcal{F}}(V; \delta)_{u, v}.$$
Summing over $u, v \in \mathcal{F}$ with weights $w_u w_v / \|w\|_2^2$ gives the Rayleigh quotient identity. Since $M_V(t; \delta) \in \mathbb{Z}_{\ge 0}$, $\mathbb{E}_{\mu_{w,1}}[M_V(\delta)] < 1$ forces $\mu_{w,1}(\{M_V = 0\}) > 0$; because $d\mu_{w,1}$ is absolutely continuous with respect to Lebesgue measure, $g_V(\delta) > 0$. $\square$

### Theorem 1B (Szegő–Fejér–Riesz Completeness Converse)
Let $\mathcal{F}_K := \{1, 2, \dots, K\}$. For every finite $V \subset \mathbb{Z}_{>0}$ and $\delta \in (0, \frac{1}{2})$,
$$\lim_{K \to \infty} \lambda_{\min}\!\big(Q_{\mathcal{F}_K}(V; \delta)\big) = \operatorname*{ess\,inf}_{t \in \mathbb{T}} M_V(t; \delta) = \begin{cases} 0 & \text{if } g_V(\delta) > 0, \\ \ge 1 & \text{if } g_V(\delta) = 0. \end{cases}$$
In particular, for every speed set with positive lonely measure $g_V(\delta_0) > 0$, there exists a finite $K$ and an integer vector $w \in \mathbb{Z}^K \setminus \{0\}$ certifying $g_V(\delta_0) > 0$ at degree $m = 1$; conversely, on any tight zero-measure set ($g_V(\delta_0) = 0$), $\lambda_{\min}(Q_{\mathcal{F}}(V; \delta_0)) > 1$ for every finite bank $\mathcal{F}$ (provided $M_V \not\equiv 1$ a.e.).

*Proof.* Since $d\mu_{w,1}$ is a probability measure on $\mathbb{T}$ with non-vanishing trigonometric density outside finitely many points, $\mathbb{E}_{\mu_{w,1}}[M_V(\delta)] \ge \operatorname*{ess\,inf} M_V(\cdot; \delta)$, with strict inequality if $M_V$ is not a.e. constant. Thus $\lambda_{\min}(Q_{\mathcal{F}_K}(V; \delta)) \ge 1$ for all $K$ whenever $g_V(\delta) = 0$.

Conversely, suppose $g_V(\delta) > 0$. Because $M_V(-t; \delta) = M_V(t; \delta)$ is even, the zero set $Z := \{t \in \mathbb{T} : M_V(t; \delta) = 0\}$ is symmetric ($-Z = Z$) with Lebesgue measure $g_V(\delta) > 0$, so $Z_+ := Z \cap (0, \frac{1}{2})$ has measure $\frac{1}{2}g_V(\delta) > 0$. Define the odd function $f := \mathbf{1}_{Z_+} - \mathbf{1}_{-Z_+} \in L^2_{\mathrm{odd}}(\mathbb{T})$, which satisfies $\|f\|_2^2 = g_V(\delta) > 0$ and $\int_{\mathbb{T}} M_V f^2\,dt = 0$. By completeness of $\{\sqrt{2}\sin(2\pi k t)\}_{k \ge 1}$ in $L^2_{\mathrm{odd}}(\mathbb{T})$, the $K$-th sine partial sum $S_{w^{(K)}}$ of $f$ satisfies $\|S_{w^{(K)}} - f\|_2 \to 0$ as $K \to \infty$. Since $0 \le M_V \le n$,
$$\left|\int_{\mathbb{T}} M_V S_{w^{(K)}}^2\,dt - \int_{\mathbb{T}} M_V f^2\,dt\right| \le n \|S_{w^{(K)}} - f\|_2 \big(\|S_{w^{(K)}}\|_2 + \|f\|_2\big) \longrightarrow 0.$$
Since $\|S_{w^{(K)}}\|_2^2 \to \|f\|_2^2 > 0$, we conclude $0 \le \lambda_{\min}(Q_{\mathcal{F}_K}(V; \delta)) \le \frac{\int M_V S_{w^{(K)}}^2}{\|S_{w^{(K)}}\|_2^2} \to 0$. $\square$

---

## 3. Theorem 2: Coherent-Beam Identity and Breaking the Sum-Rich $T_3 > 0$ Wall at $m = 1$ (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 2A (Coherent-Beam Identity)
For any finite $A \subset \mathbb{Z}_{>0}$ and any target phase $t_0 \in \mathbb{T}$, choosing the coherent weights $w_v(t_0) := \sin(2\pi v t_0)$ ($v \in A$) gives
$$S_{w(t_0)}(t) = \sum_{v \in A} \sin(2\pi v t_0)\sin(2\pi v t) = \frac{1}{2}\Big(C_A(t - t_0) - C_A(t + t_0)\Big), \qquad C_A(u) := \sum_{v \in A} \cos(2\pi v u).$$
In particular, $S_{w(t_0)}(0) = 0$ identically (zero origin collision), while $S_{w(t_0)}(t)$ concentrates a sharp odd Dirichlet-type beam at $t = \pm t_0$ using **only frequencies in $A$** (degree $m = 1$).

*Proof.* Immediate from $2\sin(\alpha)\sin(\beta) = \cos(\alpha - \beta) - \cos(\alpha + \beta)$. $\square$

### Theorem 2B (Breaking PR #61/#62's Flat-Ratio & $T_3 = 0$ Wall on Pure Wills Blocks at $m = 1$)
Consider the **pure Wills block** $A_L = \{1, 2, \dots, L\}$ (max-to-min ratio $L \to \infty$, ordered additive triple count $T_3^{\mathrm{ord}}(A_L) = \frac{L(L-1)}{2} = \Theta(L^2)$, maximally violating PR #61/#62's flat-band condition for every $L \ge 2$) and the **Shifted-Wills block** $A_L^{\mathrm{sh}} = \{2, 3, \dots, L+1\}$ ($T_3^{\mathrm{ord}} = \frac{(L-2)(L-1)}{2}$).

Using deterministic rounded integer weights $w_v = \operatorname{round}(1000\sin(2\pi v t_0))$, the local defect $\kappa_1^{(w)}(A; \delta_0) := \frac{\mathbb{E}_{\mu_{w,1}}[M_A(\delta_0)]}{|A|\delta_0}$ is certified strictly below PR #62's universal simplex threshold $\frac{1}{2}$ — and at $10\%$ block share strictly below uniform AP $m=3$'s $\frac{1}{5}$ — in pure `Fraction` arithmetic (Check 2, `REPRODUCED`):

| Base Block $A$ | $T_3^{\mathrm{ord}}(A)$ | Ratio $\frac{\max A}{\min A}$ | Target $t_0$ | Ambient $n$ | Certified $\kappa_1^{(w)}$ (Pure `Fraction`) | Comparison |
| --- | --- | --- | --- | --- | --- | --- |
| Pure Wills $\{1..10\}$ | $45$ | $10\times$ | $\frac{3}{4(L+1)}$ | $20$ ($50\%$ share) | $0.44499$ | $< 0.50$ |
| Pure Wills $\{1..10\}$ | $45$ | $10\times$ | $\frac{3}{4(L+1)}$ | $50$ ($20\%$ share) | $0.29637$ | $< \frac{5}{12}$ (beats AP $m=2$) |
| Pure Wills $\{1..10\}$ | $45$ | $10\times$ | $\frac{1}{2(L+1)}$ | $100$ ($10\%$ share) | $0.18162$ | $< \frac{1}{5}$ (beats AP $m=3$!) |
| Pure Wills $\{1..20\}$ | $190$ | $20\times$ | $\frac{3}{4(L+1)}$ | $40$ ($50\%$ share) | $0.42047$ | $< 0.50$ |
| Pure Wills $\{1..20\}$ | $190$ | $20\times$ | $\frac{3}{4(L+1)}$ | $100$ ($20\%$ share) | $0.31550$ | $< \frac{5}{12}$ |
| Pure Wills $\{1..20\}$ | $190$ | $20\times$ | $\frac{1}{2(L+1)}$ | $200$ ($10\%$ share) | $0.16049$ | $< \frac{1}{5}$ (beats AP $m=3$!) |
| Pure Wills $\{1..40\}$ | $780$ | $40\times$ | $\frac{3}{4(L+1)}$ | $80$ ($50\%$ share) | $0.41502$ | $< \frac{5}{12}$ |
| Pure Wills $\{1..40\}$ | $780$ | $40\times$ | $\frac{3}{4(L+1)}$ | $200$ ($20\%$ share) | $0.32886$ | $< \frac{5}{12}$ |
| Pure Wills $\{1..40\}$ | $780$ | $40\times$ | $\frac{1}{2(L+1)}$ | $400$ ($10\%$ share) | $0.15105$ | $< \frac{1}{5}$ (beats AP $m=3$!) |
| Shifted-Wills $\{2..11\}$ | $36$ | $5.5\times$ | $\frac{3}{4(L+1)}$ | $50$ ($20\%$ share) | $0.42593$ | $< 0.50$ |
| Shifted-Wills $\{2..21\}$ | $171$ | $10.5\times$ | $\frac{3}{4(L+1)}$ | $100$ ($20\%$ share) | $0.38409$ | $< \frac{5}{12}$ |
| Shifted-Wills $\{2..41\}$ | $741$ | $20.5\times$ | $\frac{3}{4(L+1)}$ | $200$ ($20\%$ share) | $0.35717$ | $< \frac{5}{12}$ |

**Triviality Guardrail:** A single block $\{1, \dots, L\}$ alone at $\delta_0 < \frac{3}{4(L+1)}$ is trivially solved by $t_0 = \frac{3}{4(L+1)}$. The non-trivial mathematical power of Theorem 2B is that it produces a **low-degree ($m=1$), scale-covariant, nonnegative trigonometric density** $P_j^{(w)}$ that composes multiplicatively across arbitrarily many sum-rich scales and fuses with arbitrary or Block-Bonferroni remainders (Theorem 3), where no single rational probe works.

---

## 4. Theorem 3: Sum-Rich Multi-Scale Coherent Product Quadrature + Block-Bonferroni Fusion at Degree $m = 1$ (`HYPOTHESIS` + `REPRODUCED`)

Let $V = B \sqcup R$ with $B = \bigsqcup_{j=1}^s B_j$, where each block is a dilation $B_j = d_j \cdot A_j$ of an **arbitrary** finite positive integer template $A_j \subset \mathbb{Z}_{>0}$ (NO flat-ratio condition, NO $T_3(A_j) = 0$ condition!), equipped with any nonzero integer weight vector $w^{(j)} \in \mathbb{Z}^{|A_j|} \setminus \{0\}$. Set
$$P_j^{(w)}(t) := \frac{2}{\|w^{(j)}\|_2^2} \left(\sum_{a \in A_j} w_a^{(j)} \sin(2\pi d_j a t)\right)^2 \ge 0, \qquad \mathcal{P}_w(t) := \prod_{j=1}^s P_j^{(w)}(t) \ge 0.$$

### Theorem 3A (Single-Gap Multi-Scale Factorization & Scale-Invariant Trapezoid Bound)
Fix $\varepsilon_B > 0$ and an integer $H_B > 2 \max_j \max A_j$. Suppose the dilation scales $d_1 < \dots < d_s$ satisfy the **single gap condition**
$$d_{j+1} > H_B \max B_j + 2 \sum_{i=1}^j \max B_i \qquad (j = 1, \dots, s - 1).$$
Then:
1. **Exact Normalization:** $\widehat{\mathcal{P}_w}(0) = 1$, so $d\mu_{\mathcal{P}_w} := \mathcal{P}_w(t)\,dt$ is a probability measure on $\mathbb{T}$ of degree $K_{\mathcal{P}} := 2 \sum_{j=1}^s \max B_j$.
2. **Exact Low-Harmonic Factorization:** For every $j_0 \in \{1, \dots, s\}$, every $v \in B_{j_0}$, and every integer $1 \le |h| < H_B$,
   $$\widehat{\mathcal{P}_w}(h v) = \widehat{P_{j_0}^{(w)}}(h v) = \widehat{P_{A_{j_0}}^{(w^{(j_0)})}}(h \cdot v/d_{j_0}).$$
3. **Universal Scale-Invariant Trapezoid Bound:** Since $|\widehat{\mathcal{P}_w}(k)| \le \widehat{\mathcal{P}_w}(0) = 1$ for all $k \in \mathbb{Z}$ and $\operatorname{deg}(P_{A_j}^{(w^{(j)})}) \le 2\max A_j < H_B$,
   $$\mathbb{E}_{\mu_{\mathcal{P}_w}}[M_B(\delta_0)] \le U_B^{\mathrm{coh}} := \sum_{j=1}^s \left(\frac{w^{(j)\top} Q_{A_j}^{\mathrm{trap}}(A_j; \delta_0, \varepsilon_B)\, w^{(j)}}{\|w^{(j)}\|_2^2} + \frac{2 |A_j|}{\pi^2 \varepsilon_B (H_B - 1)}\right),$$
   where $Q_{A}^{\mathrm{trap}}(A; \delta_0, \varepsilon_B)_{u,v} := \widehat{T}_A(|u - v|) - \widehat{T}_A(u + v)$ uses the trapezoid majorant $T_{\delta_0, \varepsilon_B} \ge \mathbf{1}_{\|\cdot\| < \delta_0}$.

*Proof.* Every frequency $k_j$ of $P_j^{(w)}$ lies in $d_j \mathbb{Z} \cap [-2\max B_j, 2\max B_j]$. If $\sum_{j=1}^s k_j = 0$ with $r = \max\{j : k_j \neq 0\}$, then $|k_r| \ge d_r > 2\sum_{i<r} \max B_i \ge |\sum_{i<r} k_i|$, a contradiction; hence $k_1 = \dots = k_s = 0$ uniquely and $\widehat{\mathcal{P}_w}(0) = 1$.

Now let $v = d_{j_0} a \in B_{j_0}$ and $1 \le h < H_B$, and suppose $\sum_{j=1}^s k_j = h v$. If some $k_j \neq 0$ for $j > j_0$, let $r = \max\{j > j_0 : k_j \neq 0\}$; then $|k_r| \ge d_r$ whereas $|h v - \sum_{i<r} k_i| \le (H_B - 1)\max B_{j_0} + 2\sum_{i<r}\max B_i \le H_B \max B_{r-1} + 2\sum_{i \le r-1} \max B_i < d_r$, a contradiction. Thus $k_j = 0$ for all $j > j_0$, leaving
$$k_{j_0} - h v = -\sum_{i < j_0} k_i.$$
Crucially, **both** $k_{j_0} \in d_{j_0}\mathbb{Z}$ and $h v = h d_{j_0} a \in d_{j_0}\mathbb{Z}$, so the left-hand side lies in $d_{j_0}\mathbb{Z}$ without requiring any flat-ratio assumption on $A_{j_0}$! Since $|\sum_{i < j_0} k_i| \le 2\sum_{i < j_0} \max B_i < d_{j_0}$, the only multiple of $d_{j_0}$ in that interval is $0$. Therefore $k_{j_0} = h v$ and $\sum_{i < j_0} k_i = 0$ (hence $k_1 = \dots = k_{j_0 - 1} = 0$), proving (2).

Finally, since $\mathbf{1}_{\|x\|<\delta_0} \le T_{\delta_0, \varepsilon_B}(x)$, $|\widehat{T}_{\delta_0, \varepsilon_B}(h)| \le \frac{1}{\pi^2 h^2 \varepsilon_B}$, $|\widehat{\mathcal{P}_w}(k)| \le 1$, and $\widehat{P_{A_j}^{(w^{(j)})}}(h a) = 0$ for all $h \ge H_B > 2\max A_j$, splitting each runner's Fourier sum at $|h| = H_B$ gives (3). $\square$

### Theorem 3B (Pure First-Moment Arbitrary-$R$ Corollary & Block-Bonferroni Fusion Corollary)
Under the hypotheses of Theorem 3A:
1. **Pure First-Moment (Zero $Q_5$, Zero Combs, Zero Structure on $R$):** If $\min R > K_{\mathcal{P}} = 2 \sum_{j=1}^s \max B_j$, then $\widehat{\mathcal{P}_w}(h r) = 0$ identically for all $r \in R$, $h \ge 1$, so $\mathbb{E}_{\mu_{\mathcal{P}_w}}[M_R(\delta_0)] = 2|R|\delta_0$ **exactly**, and
   $$U_B^{\mathrm{coh}} + 2 |R| \delta_0 < 1 \quad \Longrightarrow \quad g_V(\delta_0) > 0.$$
2. **All-$\alpha$ Block-Bonferroni Fusion (via PR #62 Theorem 1A & Cubic $B$-Spline Majorants):** If $R = \bigsqcup_{a=1}^q u_a \cdot S_a$ satisfies PR #62's band-separated 5-body non-resonance ($u_1 > K_{\mathcal{P}}$ and $u_{a+1} > H_R \sum_{i \le a} u_i + K_{\mathcal{P}}$) with block loads $p_a \le \frac{1}{2}$ and $\Lambda_R = \sum_{a=1}^q p_a \le 2$, then
   $$\mathbb{E}_{\mu_{\mathcal{P}_w}}[\mathbf{1}_{M_V(\delta_0) = 0}] \ge L_{1/2}(\Lambda_R) - E_{\mathrm{tail}}(q, \eta) - U_B^{\mathrm{coh}}.$$

### Pure-`Fraction` Certified Multi-Scale Pure-Wills Results (Check 3, `REPRODUCED`)
Every block $B_j = d_j \cdot \{1, \dots, 20\}$ below is a **100% Pure Wills block** ($T_3^{\mathrm{ord}} = 190$, ratio $20\times$), certified at **degree $m = 1$**:

| Regime | Composition | $N = n + 1$ | Certified Bound (Pure `Fraction`) | Status |
| --- | --- | --- | --- | --- |
| **3A Pure First-Moment** (zero $Q_5$/combs) | $5 \times \{1..20\}$ ($100$) $+$ $66$ arbitrary shifted-Wills $R$ ($39.8\%$) | $167$ | $\mathbb{E}_{\mu_{\mathcal{P}_w}}[M_V] \le 0.930091 < 1$ | `REPRODUCED` |
| **3B Sweep** $\alpha = 0.10$ ($90\%$ $R$) | $1 \times \{1..20\}$ $+$ $90$ pairs $\{1,2\}$ | $201$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.14667 > 0$ | `REPRODUCED` |
| **3B Sweep** $\alpha = 0.25$ ($75\%$ $R$) | $2 \times \{1..20\}$ $+$ $60$ pairs $\{1,2\}$ | $161$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.15842 > 0$ | `REPRODUCED` |
| **3B Sweep** $\alpha = 0.50$ ($50\%$ $R$) | $5 \times \{1..20\}$ $+$ $50$ pairs $\{1,2\}$ | $201$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.29060 > 0$ | `REPRODUCED` |
| **3B Sweep** $\alpha = 0.75$ ($25\%$ $R$) | $5 \times \{1..20\}$ $+$ $16$ pairs $+$ $1$ singleton | $134$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.38182 > 0$ | `REPRODUCED` |
| **3B Sweep** $\alpha = 0.90$ ($10\%$ $R$) | $5 \times \{1..20\}$ $+$ $5$ pairs $+$ $1$ singleton | $112$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.55496 > 0$ | `REPRODUCED` |
| **3C Blockbuster Cocktail** | $5 \times \{1..20\}$ $+$ $15$ pairs $+$ $10$ triples $+$ $5$ quads $+$ $20$ singletons | $201$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge +0.27800 > 0$ | `REPRODUCED` |

---

## 5. Theorem 4: Unpartitioned Blind Spectral Certifications on Scale-Tangled & Wills-Poisoned Sets (`REPRODUCED`)

Given an unlabeled speed set $V$ (no partition $B \sqcup R$, no lacunary gaps), we propose an integer vector $w \in \mathbb{Z}^{|\mathcal{F}|}$ via shifted power iteration on $Q_{\mathcal{F}}(V; \delta_0)$ (untrusted floats) and **certify** $w^\top Q_{\mathcal{F}}(V; \delta_0)\, w / \|w\|_2^2 < 1$ (and where fast, degree $m=2$ Laurent $S_w^4$) strictly in exact integer/`Fraction` interval arithmetic.

All 5 hard benchmark sets below fail every naive rational probe $t \in \{\frac{1}{n+1}, \frac{1}{3\min V}, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \frac{1}{5}, \frac{1}{6}\}$ AND fail PR #61 uniform quadrature $S_V^4$ (certified $> 1$ in pure `Fraction`), yet are blindly certified $< 1$ at **degree $m = 1$** (Checks 4–5, `REPRODUCED`):

| Hard Unpartitioned Set $V$ | $n$ | Bank $\mathcal{F}$ ($|\mathcal{F}|$) | Uniform $S_V^4$ (PR #61) | Spectral $m=1$ $S_w^2$ (Pure `Fraction`) | Spectral $m=2$ $S_w^4$ | Independent Witness $t_*$ |
| --- | --- | --- | --- | --- | --- | --- |
| `10 AP(210) + 10 Wills{1..10}` | $20$ | $V$ ($20$) | $\ge 2.2675$ (FAIL) | $\mathbf{0.81143} < 1$ | $\mathbf{0.42103} < 1$ | $15/32$ ($\min = 1/16$) |
| `Scale-tangled 3-layer [10..60]` | $20$ | $V$ ($20$) | $\ge 1.0152$ (FAIL) | $\mathbf{0.79173} < 1$ | $\mathbf{0.43275} < 1$ | $1/31$ ($\min = 2/31$) |
| `100% 4-Quads 4 scales` | $16$ | $V$ ($16$) | $\ge 1.4270$ (FAIL) | $\mathbf{0.94313} < 1$ | $\mathbf{0.59339} < 1$ | $5/18$ ($\min = 1/9$) |
| `100% Doubling 8 wide pairs` | $16$ | $V \cup \text{top}_{2n}(V+V)$ ($45$) | $\ge 1.4482$ (FAIL) | $\mathbf{0.84858} < 1$ | — | $2/19$ ($\min = 2/19$) |
| `Almost-Wills {1..19, 21}` | $20$ | $\{1..63\}$ ($63$) | $\ge 2.3646$ (FAIL) | $\mathbf{0.94905} < 1$ | — | $22/63$ ($\min = 1/21$) |

Notice the 4th set (`100% Doubling 8 wide pairs`, bases $\{17,18,20,25,42,55,79,103\}$): $\mathcal{F} = V$ alone gives $\approx 1.14 > 1$, demonstrating that adding the top sumset harmonics from $V + V$ genuinely unlocks spectral certification at $m = 1$.

---

## 6. Honest Boundaries, Preserved Negative Findings, and Open Questions

1. **Szegő Tight-Set Boundary (`REPRODUCED`, Check 6A):** On the tight Wills set $V = \{1, \dots, 15\}$ where $g_V(\frac{1}{16}) = 0$, the exact spectral odd-quadrature minimum stays strictly $> 1$ ($1.11847$ on $\mathcal{F} = V$, $1.01189$ on $\mathcal{F} = V \cup \text{top}_{2n}(V+V)$), confirming Theorem 1B: no positive-measure quadrature sieve can certify a zero-measure tight set.
2. **Preserved Negative Finding — Center-Tapered Weights Worsen Flat-AP Defect (`REPRODUCED`, Check 6B):** Before pivoting to spectral Gram eigenvectors and coherent beams, we tested standard center-tapered window weights (`triangle`, `sin`, `sin^2`) on the flat AP $\{200, \dots, 219\}$ ($n = 20$, $\delta_0 = 1/201$) at $m = 2$. Every taper performed strictly **worse** than uniform weights ($\kappa_2 \ge 0.7509, 0.6739, 0.8759$ vs. uniform $\le 0.4175$), because center-tapering widens the main lobe of $S_w(t)$ near its zeros/peaks.
3. **Open Questions (`OPEN QUESTION`):**
   - **All-$V$ Spectral Gap Bound:** Can one prove analytically (without lacunary scale separation or explicit frequency search) that every non-tight $V$ admits a structured low-dimensional bank $\mathcal{F}(V)$ with $\lambda_{\min}(Q_{\mathcal{F}(V)}(V; \delta_0)) < 1$?
   - **Zero-Measure Tight-Set Reduction:** Since Theorem 1B characterizes $g_V(\delta_0) > 0$ exactly via $\lim_{K \to \infty} \lambda_{\min}(Q_{\mathcal{F}_K}(V; \delta_0)) = 0$, the remaining wall for general LRC is cleanly split into: (a) bounding the spectral gap on non-tight sets, and (b) characterizing or excluding tight sets with $g_V(\delta_0) = 0$ (which carry exact isolated rational lonely points).

---

## 7. Reproducibility

```bash
python3 -W error research/dec16-spectral-odd-quadrature-and-sumrich-fusion-lrc/check_spectral_odd_quadrature_sumrich_fusion_lrc.py
```

All 6 checks execute in $\approx 1.3\text{s}$ in pure Python standard library (`int`, `fractions.Fraction`) with zero external dependencies and zero floating-point trust in certification.
