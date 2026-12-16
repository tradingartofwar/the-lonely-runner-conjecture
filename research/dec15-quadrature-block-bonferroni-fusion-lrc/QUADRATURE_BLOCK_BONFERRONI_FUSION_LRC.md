# Multi-Scale Product Quadrature and Block-Bonferroni Dispersion Fusion for Full LRC

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) threshold $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_\delta(t) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}(\{t \in \mathbb{T} : M_\delta(t) = 0\})$.

## Claim Status Summary

| Result | Status | Scope & Verification |
| :--- | :--- | :--- |
| **Theorem 1A & Corollary 1B** (Exact Piecewise-Linear Universal Simplex Theorem $\Psi_5(p) \ge L_{1/2}(\Lambda)$ on $[0, \frac{1}{2}]^q$ & All-$\alpha$ LP Margin) | `HYPOTHESIS` (unreviewed proof); 10-cell 2D Bernstein certificate `REPRODUCED` | All 10 cells $(k, j)$ ($0 \le k \le 3$, $0 \le j \le 3 - k$) certified in pure-`Fraction` Bernstein basis at raw degree $(5, 4)$ with zero subdivision and zero degree elevation (Check 1). |
| **Lemma 2A & Theorem 2B** (Pointwise Bernoulli-Bonferroni Fusion & Smooth Multi-Scale Product Quadrature + Block-Bonferroni Dispersion Theorem) | `HYPOTHESIS` (unreviewed proof); certificates `REPRODUCED` | Eliminates both PR #57's $s \le 2$ $B$-spline comb ceiling and PR #61's $36.8\%$ remainder ceiling simultaneously via $\|\widehat{\prod P_j}\|_{\ell^\infty} \le 1$ and Cubic $B$-Spline Block Majorants (Checks 2–4). |
| **Corollaries 3A–3B** (All-$\alpha$ $5\%$–$95\%$ Sweep, `N = 201` 10-Scale Multi-Species Blockbuster, Multi-Scale $m = 3$ 2D-GAP Fusion) | `REPRODUCED` | Pure-`Fraction` certified across $\alpha \in \{0.05, 0.25, 0.50, 0.75, 0.95\}$, an `N = 201` 10-AP + 4-species Block-Bonferroni cocktail, and 3- and 5-scale $m = 3$ 2D-GAP $4 \times 4$ hybrids up to `N = 201` (Checks 3–4). |
| **Theorem 4** (Direct Non-Lacunary Head-to-Head vs PR #61) | `REPRODUCED` | Pure-`Fraction` exact antiderivative on `6 AP(40..45) + 7 doubling pairs` ($70\%$ remainder $R$, $n = 20$): PR #61 raw first moment fails (`> 1.468`), PR #62 fusion passes (`> +0.180 > 0`), counterchecked by explicit rational witness $t_* = \frac{3}{211}$ (Check 5). |
| **Honest Boundaries** ($p_{\max} > \frac{1}{2}$ failure & 2D-GAP $m = 2$ insufficiency) | `REPRODUCED` | Explicit counterexamples showing $p_{\max} > \frac{1}{2}$ violates $L_{1/2}$ (and turns $\Psi_5 < 0$) and 2D-GAP $m = 2$ ($\kappa = \frac{5}{6}$) fails at $\alpha = \frac{1}{2}$, necessitating $m = 3$ (Check 6). |
| **Literature Snapshot (2026-12-15)** | `LITERATURE` | Allikvere (`arXiv:2609.02604v2`, Sept 2026) finite-$N$ ($N \le 16$); *Reflections and lonely runners* (`arXiv:2612.20846v1`, Dec 2026) general-$n$ for $\max V \le (2+\varepsilon)n$; Bedert (`arXiv:2511.16636`, 2025) $\mathrm{ML}(V) \ge \frac{1}{2n} + n^{-5/3-o(1)}$ via Riesz products. |

---

## 1. Motivation: Breaking Both Ceilings Simultaneously

Two complementary methods were developed in PR #57–#58 and PR #61, each hitting one ceiling:
- **PR #57 (Phase-Locked $B$-Spline Comb + $Q_5$):** Handles remainders $R$ up to $99\%$ of $V$, but the periodic cubic $B$-spline comb has Fourier $\ell^1$ norm $\prod_{j=1}^s \frac{8}{3 w_j}$, exploding exponentially in the number of scales $s$ and capping $s \le 2$.
- **PR #61 (Multi-Scale Product Quadrature $d\mu_{\mathcal{P}, m} \propto \prod_{j=1}^s S_{B_j}^{2m}\,dt$):** Handles **arbitrarily many scales $s \ge 1$** with **zero** exponential blowup in $s$ (because $\prod_{j=1}^s P_j(t) \ge 0$ is a probability density, so $|\widehat{\prod P_j}(k)| \le 1$ for every $k \in \mathbb{Z}$), but using only the first moment caps the remainder fraction $|R|/n$ at $\frac{7}{19} \approx 36.8\%$ ($m = 2$) or $\approx 44.5\%$ ($m = 3$).

Here we weld both mechanisms together via a **one-line pointwise fusion inequality** and an **exact piecewise-linear universal lower envelope** $L_{1/2}(\Lambda)$ for the degree-5 Block-Bonferroni polynomial $\Psi_5(p)$, eliminating **both** ceilings at once: **arbitrarily many scales $s \ge 1$** *and* **every remainder fraction $1 - \alpha \in [0, 1]$** simultaneously.

---

## 2. Theorem 1: Exact Piecewise-Linear Universal Simplex Theorem for $\Psi_5$ (`HYPOTHESIS`)

Define the degree-5 Bonferroni polynomial on $p = (p_1, \dots, p_q) \in [0, 1]^q$:
$$\Psi_5(p) := 1 - e_1(p) + e_2(p) - e_3(p) + e_4(p) - e_5(p),$$
where $e_d(p) = \sum_{1 \le a_1 < \dots < a_d \le q} p_{a_1} \cdots p_{a_d}$, and define the piecewise-linear convex function $L_{1/2} : [0, 2] \to [\frac{1}{16}, 1]$ interpolating the five nodes $(0, 1), (\frac{1}{2}, \frac{1}{2}), (1, \frac{1}{4}), (\frac{3}{2}, \frac{1}{8}), (2, \frac{1}{16})$:
$$L_{1/2}(\Lambda) := 2^{-k}(1 - r), \qquad \Lambda = \frac{k}{2} + r, \quad k \in \{0, 1, 2, 3\},\; r \in [0, \tfrac{1}{2}], \qquad L_{1/2}(2) := \frac{1}{16}.$$

### Theorem 1A (Exact Tight Lower Envelope on $[0, \frac{1}{2}]^q$ for Every $\Lambda \in [0, 2]$)

For every integer $q \ge 1$, every load $\Lambda \in [0, 2]$, and every $p \in [0, \frac{1}{2}]^q$ with $\sum_{a=1}^q p_a = \Lambda$:
$$\Psi_5(p_1, \dots, p_q) \ge L_{1/2}(\Lambda),$$
with equality attained at $p = (\underbrace{\frac{1}{2}, \dots, \frac{1}{2}}_k, r)$.

**Proof.**
1. *2-Level Affine-Slide Reduction:* Fix all coordinates of $p$ except two interior entries $p_i, p_j \in (0, \frac{1}{2})$ with fixed sum $s = p_i + p_j$ and product $x = p_i p_j$. Expanding $e_d(p) = e_d' + s e_{d-1}' + x e_{d-2}'$ shows $\Psi_5(p)$ is **affine in $x$**. Therefore any global minimizer on $\{p \in [0, \frac{1}{2}]^q : \sum p_a = \Lambda\}$ can be reduced to the 2-level form
   $$p = \Big(\underbrace{\tfrac{1}{2}, \dots, \tfrac{1}{2}}_k,\; \underbrace{u, \dots, u}_m\Big), \qquad \frac{k}{2} + m u = \Lambda, \quad k \in \{0, 1, 2, 3, 4\},\; m \ge 0,\; 0 \le u \le \tfrac{1}{2}.$$
2. *Exact boundary case $m \le 1$:* When $m \le 1$, $k + m \le 4 < 6$, so $\Psi_5(p) = \prod (1 - p_a) = 2^{-k}(1 - r) = L_{1/2}(\Lambda)$ identically.
3. *Exact Bernstein Positivity for all $m \ge 2$:* Write $r := m u \in [0, 2 - \frac{k}{2}]$ and $w := \frac{1}{m}$, so $e_a((r w)^m) = \frac{r^a}{a!}\prod_{t=0}^{a-1}(1 - t w)$. Partition $[0, 2 - \frac{k}{2}]$ into the 10 half-unit cells $r = \frac{j}{2} + \frac{1}{2} x$ ($x \in [0, 1]$, $0 \le k \le 3$, $0 \le j \le 3 - k$).
   - For the discrete values $m \in \{2, 3, 4\}$ with $r/m \le \frac{1}{2}$ (which holds whenever $j \le m - 1$), $F_k(r, 1/m) - L_{1/2}(\frac{k}{2} + r)$ is a univariate degree-5 polynomial in $x \in [0, 1]$ whose exact `Fraction` Bernstein coefficients are all $\ge 0$.
   - For the continuous tail $m \ge 5$, $w \in [0, \frac{1}{5}]$ (ensuring $u = r w \le \frac{2}{5} < \frac{1}{2}$ and $1 - t w \ge 0$ for all $0 \le t \le 4$), $F_k(r, w) - L_{1/2}(\frac{k}{2} + r)$ is a bivariate polynomial of degree $(5, 4)$ in $(x, y) \in [0, 1]^2$ ($w = \frac{1}{5} y$) whose **raw degree-$(5, 4)$ `Fraction` Bernstein coefficients are all $\ge 0$ across all 10 cells** (with zero subdivision and zero degree elevation, verified in Check 1). $\square$

### Corollary 1B (Exact All-$\alpha$ Fusion Margin Theorem)

For every $\kappa \in [0, \frac{1}{2})$, because $L_{1/2}(2(1 - \alpha)) - \kappa \alpha$ is piecewise linear on $\alpha \in [0, 1]$ with breakpoints at $\alpha \in \{0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1\}$,
$$\min_{\alpha \in [0, 1]}\Big(L_{1/2}\big(2(1 - \alpha)\big) - \kappa\,\alpha\Big) = \min\!\left(\frac{1}{16},\; \frac{1}{8} - \frac{\kappa}{4}\right) > 0.$$
In particular, across **every** fraction $\alpha \in [0, 1]$ simultaneously:
- **AP blocks at $m = 2$ ($\kappa = \frac{5}{12}$):** global minimum $= \mathbf{+\frac{1}{48} \approx +0.020833 > 0}$.
- **AP blocks at $m = 3$ ($\kappa \approx 0.1955 < \frac{1}{4}$):** global minimum $= \mathbf{+\frac{1}{16} = +0.062500 > 0}$ (full unperturbed margin!).
- **2D-GAP blocks at $m = 3$ ($\kappa \approx 0.483 < \frac{1}{2}$):** global minimum $> \mathbf{+0.00425 > 0}$.

---

## 3. Lemma 2A & Theorem 2B: Multi-Scale Product Quadrature + Block-Bonferroni Fusion (`HYPOTHESIS`)

### Lemma 2A (Pointwise Smoothed Bernoulli-Bonferroni Fusion Inequality)

Let $V = B \sqcup R$ with $R = G_1 \sqcup \dots \sqcup G_q$. For any measurable majorants $W_a : \mathbb{T} \to [0, 1]$ satisfying $W_a(t) = 1$ whenever $M_{G_a}(t; \delta_0) \ge 1$, and any $U_B : \mathbb{T} \to \mathbb{R}_{\ge 0}$ satisfying $U_B(t) \ge M_B(t; \delta_0)$:
$$\mathbf{1}_{M_V(t; \delta_0) = 0} \ge \Phi_5^{\mathrm{sm}}(W_1, \dots, W_q; t) - U_B(t) \qquad \forall\, t \in \mathbb{T},$$
where $\Phi_5^{\mathrm{sm}}(W_1, \dots, W_q; t) := \Psi_5\big(W_1(t), \dots, W_q(t)\big)$.

**Proof.** Fix $t \in \mathbb{T}$ and let $Z_a \sim \mathrm{Bern}(W_a(t))$ be independent Bernoulli random variables with $Z := \sum_{a=1}^q Z_a$. The elementary integer identity $\sum_{d=1}^5 (-1)^{d-1}\binom{Z}{d} = 1 + \binom{Z-1}{5}\mathbf{1}_{Z \ge 6}$ (for $Z \ge 1$, and $0$ for $Z = 0$) gives upon taking expectations
$$\Phi_5^{\mathrm{sm}}(W; t) = \prod_{a=1}^q\big(1 - W_a(t)\big) - \mathbb{E}\!\left[\binom{Z - 1}{5}\mathbf{1}_{Z \ge 6}\right] \le \prod_{a=1}^q\big(1 - W_a(t)\big).$$
- If $M_R(t) \ge 1$, some $W_{a_0}(t) = 1$, so $\Phi_5^{\mathrm{sm}}(W; t) \le 0 \le U_B(t)$.
- If $M_R(t) = 0$ and $M_B(t) \ge 1$, then $\Phi_5^{\mathrm{sm}}(W; t) \le 1 \le M_B(t) \le U_B(t)$.
- If $M_R(t) = M_B(t) = 0$, then $\Phi_5^{\mathrm{sm}}(W; t) - U_B(t) \le 1 - 0 = \mathbf{1}_{M_V(t) = 0}$. $\square$

### Theorem 2B (All-$s$, All-$\alpha$ Product Quadrature + Block-Bonferroni Dispersion Fusion)

Let $V = (B_1 \sqcup \dots \sqcup B_s) \sqcup (G_1 \sqcup \dots \sqcup G_q) \subset \mathbb{Z}_{>0}$ ($n = |V|$, $\delta_0 = \frac{1}{n+1}$) and fix $m \in \{2, 3\}$.
1. **Multi-Scale Quadrature Blocks $B_1, \dots, B_s$ ($s \ge 1$ arbitrary):** Assume each $B_j$ satisfies the PR #61 flat-band condition $\max B_j < \left(1 + \frac{1}{2m+1}\right)\min B_j$ and scale-gap condition $L_{j+1} > H_B \max B_j + 2 m \sum_{i \le j} \max B_i$, with normalized densities $P_j(t) = \frac{S_{B_j}(t)^{2m}}{\int_{\mathbb{T}} S_{B_j}^{2m}} \ge 0$, product probability measure $d\mu_{\mathcal{P}, m}(t) = \left(\prod_{j=1}^s P_j(t)\right) dt$, and total bandwidth $K_{\mathcal{P}} := 2 m \sum_{j=1}^s \max B_j$. Let $\mathcal{U}_{B, m}(B_1,\dots,B_s; \varepsilon_B, H_B)$ denote PR #61 Theorem 3's trapezoid upper bound on $\mathbb{E}_{\mu_{\mathcal{P}, m}}[U_B]$.
2. **Template Blocks $\mathcal{G}_R = \{G_1, \dots, G_q\}$ ($G_a = u_a \cdot S_a$):** Let $\mathcal{U}(S_a; \delta_0) \subset \mathbb{T}$ consist of $N_a$ disjoint circular intervals with total measure $\mu_a := \mu(\mathcal{U}(S_a; \delta_0))$. Inflate each interval by $\frac{3}{2}\varepsilon_R$ on both sides and convolve 3 times with $\frac{1}{\varepsilon_R}\mathbf{1}_{[-\frac{\varepsilon_R}{2}, \frac{\varepsilon_R}{2}]}$ to obtain the **Cubic $B$-Spline Block Majorant** $W_a(t) := \widetilde{U}_a(u_a t) \in [0, 1]$, which has mean $p_a \le \mu_a + 3 N_a \varepsilon_R$ and exact quartic Fourier decay
   $$|\widehat{W}_a(h)| \le \frac{N_a}{\pi^4 \varepsilon_R^3 h^4} \qquad (\forall\, h \ne 0).$$
   Assume $p_a \le \frac{1}{2}$ for all $a$, $\Lambda_R := \sum_{a=1}^q p_a \le 2$, and the **Band-Separated 5-Body Non-Resonance Condition**
   $$\forall\, 1 \le d \le 5,\; \forall\, 1 \le a_1 < \dots < a_d \le q,\; \forall\, (h_1, \dots, h_d) \in (-H_R, H_R)^d \setminus \{\mathbf{0}\}:\quad \left|\sum_{r=1}^d h_r u_{a_r}\right| > K_{\mathcal{P}}$$
   (satisfied automatically whenever $u_1 > K_{\mathcal{P}}$ and $u_{a+1} > H_R \sum_{i \le a} u_i + K_{\mathcal{P}}$).

Then, setting $\eta := \frac{2 \max_a N_a}{3 \pi^4 \varepsilon_R^3 (H_R - 1)^3}$ and $\mathcal{E}_{\mathrm{tail}}(q, \eta) := \eta \sum_{d=1}^{\min(5, q)} d \binom{q}{d}(1 + \eta)^{d-1}$:
$$\mu_{\mathcal{P}, m}\!\big(\{t \in \mathbb{T} : M_V(t; \delta_0) = 0\}\big) \ge L_{1/2}(\Lambda_R) - \mathcal{E}_{\mathrm{tail}}(q, \eta) - \mathcal{U}_{B, m}(B_1,\dots,B_s; \varepsilon_B, H_B).$$

**Proof.** Integrate Lemma 2A against the probability measure $d\mu_{\mathcal{P}, m}$. Split each $W_a = A_a + \Delta_a$ at $|h| < H_R$, where $\|\Delta_a\|_\infty \le \sum_{|h| \ge H_R} |\widehat{W}_a(h)| < \eta$. Since $|W_a| \le 1$ and $|A_a| \le 1 + \eta$, telescoping each $d$-fold product gives $|\Phi_5^{\mathrm{sm}}(W; t) - \Phi_5^{\mathrm{sm}}(A; t)| \le \mathcal{E}_{\mathrm{tail}}(q, \eta)$ **pointwise everywhere on $\mathbb{T}$** (so integrating against any probability measure $d\mu_{\mathcal{P}, m}$ incurs factor $1$, completely independent of $s$!). Under the band-separated 5-body non-resonance condition, every non-constant frequency of $A_{a_1}\cdots A_{a_d}$ lies outside $[-K_{\mathcal{P}}, K_{\mathcal{P}}] \supset \operatorname{supp}(\widehat{\prod P_j})$, so $\mathbb{E}_{\mu_{\mathcal{P}, m}}[\Phi_5^{\mathrm{sm}}(A)] = \Psi_5(p_1, \dots, p_q) \ge L_{1/2}(\Lambda_R)$ by Theorem 1A. Subtracting PR #61 Theorem 3's upper bound $\mathcal{U}_{B, m}$ on $\mathbb{E}_{\mu_{\mathcal{P}, m}}[U_B]$ finishes the proof. $\square$

---

## 4. Exact Pure-`Fraction` Verification Summary (`REPRODUCED`)

Running `python3 -W error research/dec15-quadrature-block-bonferroni-fusion-lrc/check_quadrature_block_bonferroni_fusion_lrc.py` certifies all 6 check suites with zero floating-point trust:

- **Check 1 (Theorem 1A & Corollary 1B):** All 10 cells $(k, j)$ of $\Psi_5 \ge L_{1/2}$ certified in exact `Fraction` Bernstein basis at raw degree $(5, 4)$ (zero subdivision, zero degree elevation), plus exact all-$\alpha$ margins `+1/48` (AP $m=2$), `+1/16` (AP $m=3$), and `+17/4000` (2D-GAP $m=3$).
- **Check 2 (Lemma 2A & Block Measures):** Pointwise Bernoulli-Bonferroni bound verified; exact block measures and circular interval counts $N_a$ verified for singletons ($2\delta_0, 1$), doubling pairs ($3\delta_0, 2$), 3-Wills blocks ($\frac{13}{3}\delta_0, 4$), and 4-dyadic chains ($5\delta_0, 8$).
- **Check 3 (Theorem 2B & Corollary 3A — Full $5\%$–$95\%$ Sweep + `N = 201` Blockbuster):**
  - `alpha = 0.05` (`95%` $R$, 1 AP + 95 singletons, `N = 101`): $\mu_{\mathcal{P}, 2}(\{M_V = 0\}) \ge +0.055668 > 0$.
  - `alpha = 0.25` (`75%` $R$, 3 APs + 45 singletons, `N = 61`): $\ge +0.023122 > 0$.
  - `alpha = 0.50` (`50%` $R$, 5 APs + 30 singletons, `N = 61`): $\ge +0.043051 > 0$.
  - `alpha = 0.75` (`25%` $R$, 5 APs + 15 singletons, `N = 61`): $\ge +0.185501 > 0$.
  - `alpha = 0.95` (`5%` $R$, 10 APs + 10 singletons, `N = 201`): $\ge +0.493591 > 0$.
  - **`N = 201` Multi-Species Blockbuster** (`10 AP scales = 80 runners [40%]` + `60% 4-species Block-Bonferroni cocktail = 120 runners` [20 doubling pairs + 10 3-Wills blocks + 5 4-dyadic chains + 30 singletons]): $\Lambda_R = 0.9385$, certified $\ge +0.109226 > 0$!
- **Check 4 (Corollary 3B — Multi-Scale $m = 3$ 2D-GAP Fusion):**
  - `3 lacunary 2D-GAP 4x4 (48%) + 52% singletons (N = 101)`: certified $\ge +0.006277 > 0$.
  - `5 lacunary 2D-GAP 4x4 (40%) + 60% doubling/3-Wills R (N = 201)`: certified $\ge +0.112807 > 0$.
- **Check 5 (Theorem 4 — Non-Lacunary Head-to-Head vs PR #61 + Rational Witness):**
  - On tight non-lacunary `6 AP(40..45) + 7 doubling pairs in [101..734]` (`n = 20`, `70%` remainder $R$, breaking $t = \frac{1}{3\min V}$ and $t = \frac{1}{2..6}$):
    - PR #61 raw first moment **FAILS**: $\mathbb{E}_{\mu_{S_B, 2}}[M_V] \in [1.468816, 1.468816] > 1$.
    - PR #62 exact fusion **PASSES** via pure-`Fraction` antiderivative summation-by-parts over all $\Phi_5$-jumps: $\mathbb{E}_{\mu_{S_B, 2}}[\Phi_5^{\mathrm{blk}}(\mathcal{G}_R) - M_B] \in [+0.180759, +0.181219] > 0$.
    - Independent rational witness countercheck: $t_* = \frac{3}{211}$ gives $\min_{v \in V} \|v t_*\| = 0.052133 \ge \frac{1}{21} \approx 0.047619$.
- **Check 6 (Honest Boundaries):**
  - **6A ($p_{\max} > \frac{1}{2}$):** $\Psi_5(0.9999, 0.1^{10}) < 0$ despite $\sum p_a = 1.9999 < 2$, and $\Psi_5(0.6, 0.6, 0.6) = 0.0640 < L_{1/2}(1.8) = 0.0875$.
  - **6B (2D-GAP at $m = 2$ vs $m = 3$):** At $m = 2$ ($\kappa = \frac{5}{6}$) and $\alpha = \frac{1}{2}$, both $L_{1/2}(1) - \frac{5}{12} = -\frac{1}{6} < 0$ and $T_5(1) - \frac{5}{12} = -\frac{1}{20} < 0$, explaining why upgrading to $m = 3$ ($\kappa \approx 0.483 < \frac{1}{2}$) is required for all-$\alpha$ 2D-GAP fusion.

---

## 5. What Remains Uncertain (`OPEN QUESTION`)

1. **Independent Review & Formalization:** Theorems 1A, 2B, and Corollary 1B are unreviewed analytic proofs (`HYPOTHESIS`), though all polynomial inequalities and multi-scale certificates are checked in exact `Fraction` arithmetic.
2. **Scale-Tangled / High-Rank Remainders (`OPEN QUESTION`):** Theorem 2B assumes band-separated 5-body non-resonance between the block bases $\{u_a\}$ of $R$ and the product quadrature bandwidth $K_{\mathcal{P}}$. Allowing controlled low-rank 5-body syzygies inside $R$ (a direct merge with PR #55/#59 Block-Matroid Rank Stratification) and bridging scale-tangled intermediate-energy sets ($n^2 \ll E_4(V) \ll n^3$) remain open for the general all-$V$ conjecture.
