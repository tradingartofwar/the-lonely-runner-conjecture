# No-Majority-Line Universal $k$-D Torus Theorem (Eliminating Full Spark), Exact $50\%$ Majority-Line Periodic Coupling Handoff, and the Unified Hodge-Dual Zonotope Architecture

**Status summary (per `CLAIM_STATUS.md`):**
- **LITERATURE:** Edmonds (1970, polymatroid base polytope lower-bound theorem); Barthe (1998, *Invent. Math.* 134:335–361, Brascamp–Lieb geometric scaling); Alon–Bucić–Davies (`arXiv:2609.36220v1`, Sep 28, 2026, Theorem 3 / Lemma 7 — Equal-Leverage Matrix Integer Avoidance); Beck–Everett (`arXiv:2609.06259v3`, Nov 24, 2026); Poliakova (`arXiv:2609.23952`, Sep 20, 2026) and Fang (`hexagon:2611.01188v1`, Nov 27, 2026 — linear Shifted LRC failure rates $\lfloor n/287\rfloor$ and $\lfloor n/125\rfloor$). Optional architectural remarks reference Reis–Rothvoss subspace flatness (unconditional $O(\log^{3/2} n)$) and unrefereed preprint Wang–Xue (`arXiv:2612.28987v1`, Dec 18, 2026, explicitly labeled conditional); **Theorems 1, 2 and Corollaries 1A, 2A below are 100% unconditional**.
- **HYPOTHESIS (proof candidates pending independent human review):** Theorems 1, 2 and Corollaries 1A, 2A, plus the Unified Architectural Map (Section 4).
- **REPRODUCED:** All 6 pure-`int`/`Fraction` computational checks (`0.35s` under `python3 -W error`, zero floating-point trust in any assertion) in [`check_no_majority_line_torus_barthe_and_50pct_handoff_lrc.py`](check_no_majority_line_torus_barthe_and_50pct_handoff_lrc.py).
- **OPEN QUESTION:** (1) Controlling coefficient growth $C_\infty$ over $\Omega(n)$ sequential absorptions of medium-length generator resonances; (2) Closing bottomed-out $k^* = 1$ ($m = n$) bounded-height cores of super-polynomial height $\le (e\log n + O(1))^{n-1}$ (or majority-line cores whose quotient height $\max A$ exceeds the periodic-coupling budget).

---

## 1. Motivation: Eliminating Full Spark and Locking the Exact $50\%$ Boundary

In PR #103 (Theorem 4, $k = 2$) and PR #104 (Theorem 1, all $k \ge 2$), transferring a $k$-D torus witness to 1D required **full spark** on the coefficient vectors $\{\mathbf{c}_1, \dots, \mathbf{c}_n\} \subset \mathbb{Z}^k$ (every $k$ vectors linearly independent), leaving any collinear pair or coplanar $k$-tuple as an unhandled "spark collapse" obstruction.

In this note we prove that **full spark is completely unnecessary**:
1. **Theorem 1** combines a **coordinate-wise weighted generalization** of Alon–Bucić–Davies Lemma 7 with **Edmonds' Base Polytope Theorem (1970)** and **Barthe's Scaling Theorem (1998)** (given a 4-line self-contained proof via Cauchy–Binet recession coercivity). This proves $\sup_{\mathbf{x}\in\mathbb{T}^k}\min_i \|\mathbf{c}_i\cdot\mathbf{x}-\beta_i\|_{\mathbb{T}} \ge \frac{1}{2\,\rho_{\mathrm{mat}}(C)}$ for **arbitrary** degenerate integer configurations spanning $\mathbb{R}^k$. Crucially, for EVERY $k \ge 2$, no subspace of dimension $r \ge 2$ can ever exceed congestion $\frac{n}{2}$, so $\rho_{\mathrm{mat}}(C) \le \frac{n}{2}$ holds **if and only if no single 1D line contains strictly more than half of all $n$ runners** ($m_{\max}(C) \le \frac{n}{2}$). Consequently, **even up to $50\%$ collinear clumps plus arbitrary coplanar degeneracies still satisfy full Shifted LRC ($\ge \frac{1}{n} > \frac{1}{n+1}$) + positive lonely measure** under PR #103 Thm 4 ($k = 2$) and PR #104 Thm 1 (all $k \ge 2$).
2. **Theorem 2** immediately catches the exact complement — a **$> 50\%$ Majority-Line Core** ($m_{\max}(C) = m \ge \lfloor n/2\rfloor + 1$), where strictly more than half of all runners share a single common factor $g$ ($S = g\cdot A$) and the remaining minority tail $T = V \setminus S$ has size $|T| = n - m \le \lfloor (n-1)/2\rfloor$. Because $G(S; \delta)$ is strictly $1/g$-periodic, we prove the **sharp** periodic-coupling discrepancy bound
   $$\left|\mu\bigl(B_v(\delta) \cap E_{I_A}\bigr) - 2\delta\,|I_A|\right| \le \frac{\gcd(g, v)^2}{4\, g v}$$
   (attained with equality!), showing that the minority tail's conditional coverage on $E_{I_A}$ is at most $\frac{2(n-m)}{n+1} + \frac{1}{4 w_A}\sum_{v\in T}\frac{\gcd(g,v)^2}{g v} < 1$ even with **zero scale gap** ($v \approx g \approx 10^{50}$). Pairing this with PR #104 Theorem 3(1) blossoming yields an unconditional minimal-counterexample exclusion (**Corollary 2A**).
3. **Section 4** synthesizes PRs #1–#105 into a single architectural map: **Shift-Invariant Hodge-Dual Zonotope Descent** ($\mathcal{Z}_d(M)$ across $d = 1 \dots n - 1$) compressing arbitrary speeds to the exact $50\%$ majority-line boundary, handed directly to **Common-Start ($s = 0$) Arithmetic Kill Switches**.

---

## 2. Theorem 1 — No-Majority-Line Universal $k$-D Torus & Transfer Theorem

**Theorem 1 (HYPOTHESIS — Unconditional Coordinate-Wise Weighted Lemma 7 & Subspace-Congestion Torus Theorem).**
Let $k \ge 1$, $n \ge k$, and let $C = [\mathbf{c}_1, \dots, \mathbf{c}_n]^\top \in \mathbb{Z}^{n \times k}$ have nonzero rows spanning $\mathbb{R}^k$ (no full-spark assumption). Define the **subspace congestion (matroid density)** and **maximum 1D line multiplicity**:
$$\rho_{\mathrm{mat}}(C) := \max_{\substack{H \subset \mathbb{R}^k \\ 1 \le \dim H \le k}} \frac{|\{i \in [n] : \mathbf{c}_i \in H\}|}{\dim H}, \qquad m_{\max}(C) := \max_{\mathbf{u} \in \mathbb{R}^k \setminus \{\mathbf{0}\}} \bigl|\{i \in [n] : \mathbf{c}_i \in \mathbb{R}\mathbf{u}\}\bigr|.$$

1. **(Part A — Coordinate-Wise Weighted Lemma 7):** For **any** positive weights $w_1, \dots, w_n > 0$ with $W = \operatorname{diag}(w_1, \dots, w_n)$, $M = C^\top W C = \sum_{i=1}^n w_i \mathbf{c}_i \mathbf{c}_i^\top \succ 0$, leverage scores $\lambda_j := w_j \mathbf{c}_j^\top M^{-1} \mathbf{c}_j \in (0, 1]$, and **any** shift vector $\boldsymbol{\beta} \in \mathbb{R}^n$, every 1-coordinate-optimal minimizer $(\mathbf{x}^*, \mathbf{k}^*) \in \mathbb{R}^k \times \mathbb{Z}^n$ of $\Phi(\mathbf{x}, \mathbf{k}) := \sum_{i=1}^n w_i (\mathbf{c}_i^\top \mathbf{x} - \beta_i - \frac{1}{2} - k_i)^2$ satisfies
   $$\|\mathbf{c}_j^\top \mathbf{x}^* - \beta_j\|_{\mathbb{T}} \ge \frac{\lambda_j}{2} \qquad \text{for every } j = 1, \dots, n.$$
2. **(Part B — Universal Matroid-Congestion Lower Bound):** For every shift vector $\boldsymbol{\beta} \in \mathbb{R}^n$,
   $$\sup_{\mathbf{x} \in \mathbb{T}^k} \min_{1 \le i \le n} \|\mathbf{c}_i^\top \mathbf{x} - \beta_i\|_{\mathbb{T}} \ge \frac{1}{2\,\rho_{\mathrm{mat}}(C)}.$$
3. **(Part C — No-Majority-Line Collapse for All $k \ge 2$):** If $k \ge 2$ and **$m_{\max}(C) \le \frac{n}{2}$** (no single 1D line contains strictly more than half of all $n$ vectors), then every subspace of dimension $r \ge 2$ automatically satisfies $|S_H|/r \le n/2$, hence $\rho_{\mathrm{mat}}(C) \le \frac{n}{2}$ and
   $$\sup_{\mathbf{x} \in \mathbb{T}^k} \min_{1 \le i \le n} \|\mathbf{c}_i^\top \mathbf{x} - \beta_i\|_{\mathbb{T}} \ge \frac{1}{2\,\rho_{\mathrm{mat}}(C)} \ge \frac{1}{n} > \frac{1}{n + 1},$$
   with strict margin $\eta := \frac{1}{2\,\rho_{\mathrm{mat}}(C)} - \frac{1}{n+1} \ge \frac{1}{n(n+1)} > 0$.

**Corollary 1A (HYPOTHESIS — Full-Spark-Free Upgrade of PR #103 Thm 4 & PR #104 Thm 1).**
Let $D v_i = \mathbf{c}_i \cdot \mathbf{P}$ ($i = 1, \dots, n$) be ANY $k$-D rational-lattice embedding ($k \ge 2$, $\operatorname{rank}(C) = k$, $C_\infty := \max_i \|\mathbf{c}_i\|_1$) satisfying **$m_{\max}(C) \le \frac{n}{2}$** (zero full-spark requirement). Then with $\eta := \frac{1}{2\,\rho_{\mathrm{mat}}(C)} - \frac{1}{n+1} \ge \frac{1}{n(n+1)} > 0$:
- At $k = 2$ with $g = \gcd(P_1, P_2)$ and $P_j' = P_j / g$: whenever $\max(P_1', P_2') > \frac{C_\infty}{2\eta}$, **full Shifted LRC holds unconditionally** via PR #103 Theorem 4.
- For all $k \ge 2$ and any $\rho \in (0, \eta / C_\infty)$: whenever $R_\infty(\mathbf{P}) \ge M_{\mathrm{trans}}(k, \rho)$, **full Shifted LRC + strictly positive lonely measure hold unconditionally** via PR #104 Theorem 1.

### Self-Contained Proof of Theorem 1 (HYPOTHESIS)

**Proof of Part A:** Because $\mathbf{c}_i \in \mathbb{Z}^k$, $\phi(\mathbf{x}) := \min_{\mathbf{k}\in\mathbb{Z}^n}\Phi(\mathbf{x}, \mathbf{k}) = \sum_{i=1}^n w_i \|\mathbf{c}_i^\top \mathbf{x} - \beta_i - \frac{1}{2}\|_{\mathbb{T}}^2$ is continuous and $\mathbb{Z}^k$-periodic on the compact torus $\mathbb{T}^k$, so a global (hence 1-coordinate-optimal) minimizer $(\mathbf{x}^*, \mathbf{k}^*)$ exists. For fixed $\mathbf{k}$, minimizing $\mathbf{x} \mapsto \Phi(\mathbf{x}, \mathbf{k})$ yields $\mathbf{x}^*(\mathbf{k}) = M^{-1} C^\top W \mathbf{y}$ (where $y_i := \beta_i + \frac{1}{2} + k_i$) and minimum value
$$\Phi^*(\mathbf{k}) = \mathbf{y}^\top Q \mathbf{y}, \qquad Q := W - W C M^{-1} C^\top W = W^{1/2}(I_n - P)W^{1/2} \succeq 0,$$
where $P := W^{1/2} C M^{-1} C^\top W^{1/2}$ is an orthogonal projection with diagonal entries $P_{jj} = w_j \mathbf{c}_j^\top M^{-1} \mathbf{c}_j = \lambda_j$. Directly, $(Q\mathbf{y})_j = w_j (y_j - \mathbf{c}_j^\top \mathbf{x}^*)$ and $Q_{jj} = w_j (1 - \lambda_j)$. Perturbing $\mathbf{k}^* \mapsto \mathbf{k}^* + \sigma \mathbf{e}_j$ ($\sigma \in \{\pm 1\}$) shifts $\mathbf{y} \mapsto \mathbf{y} + \sigma \mathbf{e}_j$, giving
$$0 \le \Phi^*(\mathbf{k}^* + \sigma \mathbf{e}_j) - \Phi^*(\mathbf{k}^*) = 2\sigma (Q\mathbf{y})_j + Q_{jj} = w_j\bigl(2\sigma (y_j - \mathbf{c}_j^\top \mathbf{x}^*) + 1 - \lambda_j\bigr).$$
Dividing by $w_j > 0$ and choosing $\sigma = -\operatorname{sgn}(y_j - \mathbf{c}_j^\top \mathbf{x}^*)$ yields $|(\mathbf{c}_j^\top \mathbf{x}^* - \beta_j) - (\frac{1}{2} + k_j^*)| \le \frac{1-\lambda_j}{2}$, hence $\|\mathbf{c}_j^\top \mathbf{x}^* - \beta_j\|_{\mathbb{T}} \ge \frac{1}{2} - \frac{1-\lambda_j}{2} = \frac{\lambda_j}{2}$. $\square$

**Proof of Part B (via Edmonds' Base Polytope + 4-Line Barthe Recession Coercivity):**
Decompose the linear matroid $\mathcal{M}(C)$ on $[n]$ into its connected components $[n] = E_1 \sqcup \dots \sqcup E_c$, corresponding to a direct-sum decomposition $\mathbb{R}^k = V_1 \oplus \dots \oplus V_c$ where $V_m = \operatorname{span}\{\mathbf{c}_i : i \in E_m\}$ has dimension $k_m = r(E_m)$ ($\sum_{m=1}^c k_m = k$). Note $\rho_{\mathrm{mat}}(C|_{E_m}) \le \rho_{\mathrm{mat}}(C)$ for every component $m$. If we construct $\mathbf{y}_m^* \in V_m^*$ on each component satisfying $\min_{i \in E_m} \|\langle \mathbf{c}_i, \mathbf{y}_m^* \rangle - \beta_i\|_{\mathbb{T}} \ge \frac{1}{2\rho_{\mathrm{mat}}(C|_{E_m})}$, then because $(\mathbb{R}^k)^* = V_1^* \oplus \dots \oplus V_c^*$, the unique vector $\mathbf{x}^* \in \mathbb{R}^k$ matching $\mathbf{y}_m^*$ on each $V_m$ satisfies $\min_{1 \le i \le n}\|\mathbf{c}_i^\top \mathbf{x}^* - \beta_i\|_{\mathbb{T}} \ge \frac{1}{2\rho_{\mathrm{mat}}(C)}$ (and reducing $\mathbf{x}^* \bmod \mathbb{Z}^k \in \mathbb{T}^k$ preserves $\mathbf{c}_i^\top \mathbf{x}^* \bmod 1$ since $\mathbf{c}_i \in \mathbb{Z}^k$).

It therefore suffices to assume $\mathcal{M}(C)$ is **connected** of rank $k$. Let $r(S) := \dim\operatorname{span}\{\mathbf{c}_i : i \in S\}$ and $\alpha_{\min}^* := \frac{1}{\rho_{\mathrm{mat}}(C)}$. By definition of $\rho_{\mathrm{mat}}(C)$, $\alpha_{\min}^* |S| \le r(S)$ for all $S \subseteq [n]$. By **Edmonds' Base Polytope Lower-Bound Theorem (1970)**, there exists $\boldsymbol{\alpha}^{(0)} \in B(\mathcal{M}(C))$ (i.e., $\sum_{i \in S}\alpha_i^{(0)} \le r(S)$ for all $S$, $\sum_{i=1}^n \alpha_i^{(0)} = k$) with $\alpha_i^{(0)} \ge \alpha_{\min}^*$ for all $i$.

Next, let $\boldsymbol{\alpha}^{\mathrm{int}} := \frac{1}{|\mathcal{B}|}\sum_{B \in \mathcal{B}} \mathbf{1}_B$ be the uniform average of all bases of $\mathcal{M}(C)$. For any nonempty proper flat $S \subsetneq [n]$ ($0 < r(S) < k$), there exists a basis $B \in \mathcal{B}$ with $|B \cap S| < r(S)$ (otherwise every basis would satisfy $|B \cap ([n]\setminus S)| = k - r(S)$, forcing $r([n]\setminus S) = k - r(S)$ and contradicting connectedness of $\mathcal{M}(C)$). Hence $\sum_{i \in S} \alpha_i^{\mathrm{int}} < r(S)$ strictly for every nonempty proper flat $S$.

For any $\varepsilon \in (0, 1)$, set $\boldsymbol{\alpha}^{(\varepsilon)} := (1 - \varepsilon)\boldsymbol{\alpha}^{(0)} + \varepsilon \boldsymbol{\alpha}^{\mathrm{int}}$. Then $\alpha_i^{(\varepsilon)} > (1 - \varepsilon)\alpha_{\min}^*$, $\sum_{i=1}^n \alpha_i^{(\varepsilon)} = k$, and $\sum_{i \in S} \alpha_i^{(\varepsilon)} < r(S)$ **strictly** for every nonempty proper flat $S$. Consider Barthe's smooth convex functional on $H_0 := \{\mathbf{t} \in \mathbb{R}^n : \sum_{i=1}^n \alpha_i^{(\varepsilon)} t_i = 0\}$:
$$F_{\boldsymbol{\alpha}^{(\varepsilon)}}(\mathbf{t}) := \log\det\!\left(\sum_{i=1}^n e^{t_i}\mathbf{c}_i\mathbf{c}_i^\top\right) - \sum_{i=1}^n \alpha_i^{(\varepsilon)} t_i.$$
For any nonzero direction $\mathbf{u} \in H_0$ (reindexed so $u_1 \ge u_2 \ge \dots \ge u_n$), Cauchy–Binet gives $\det(\sum_i e^{s u_i}\mathbf{c}_i\mathbf{c}_i^\top) = \sum_{I \in \mathcal{B}} (\det C_I)^2 e^{s\sum_{i\in I} u_i}$, and the matroid greedy algorithm yields $\max_{I \in \mathcal{B}}\sum_{i \in I} u_i = k u_n + \sum_{j=1}^{n-1}(u_j - u_{j+1})r(\{1..j\})$, whence
$$\lim_{s \to +\infty} \frac{F_{\boldsymbol{\alpha}^{(\varepsilon)}}(s\mathbf{u})}{s} = \sum_{j=1}^{n-1}(u_j - u_{j+1})\!\left(r(\{1..j\}) - \sum_{i=1}^j \alpha_i^{(\varepsilon)}\right) > 0$$
(because $\mathbf{u} \in H_0 \setminus \{\mathbf{0}\}$ is non-constant, so at least one $j$ has $u_j > u_{j+1}$, and $\{1..j\}$ is contained in a proper flat or has $r(\{1..j\}) = k > \sum_{i=1}^j \alpha_i^{(\varepsilon)}$). Thus $F_{\boldsymbol{\alpha}^{(\varepsilon)}}$ is coercive on $H_0$ and attains a global minimum $\mathbf{t}^*(\varepsilon)$ where $0 = \frac{\partial F}{\partial t_j} = e^{t_j^*}\mathbf{c}_j^\top M^{-1}\mathbf{c}_j - \alpha_j^{(\varepsilon)}$, i.e., exact positive weights $w_j(\varepsilon) = e^{t_j^*(\varepsilon)} > 0$ achieve $\lambda_j(\varepsilon) = \alpha_j^{(\varepsilon)} > (1 - \varepsilon)\alpha_{\min}^*$. By Part A, there exists $\mathbf{x}^*(\varepsilon) \in \mathbb{T}^k$ with $\min_i \|\mathbf{c}_i^\top \mathbf{x}^*(\varepsilon) - \beta_i\|_{\mathbb{T}} \ge \frac{1-\varepsilon}{2}\alpha_{\min}^*$. Sending $\varepsilon \to 0^+$ along a convergent subsequence in the compact torus $\mathbb{T}^k$ yields $\min_i \|\mathbf{c}_i^\top \mathbf{x}^* - \beta_i\|_{\mathbb{T}} \ge \frac{\alpha_{\min}^*}{2} = \frac{1}{2\rho_{\mathrm{mat}}(C)}$. $\square$

**Proof of Part C:** For any subspace $H \subset \mathbb{R}^k$ of dimension $r \ge 2$, $\frac{|\{i : \mathbf{c}_i \in H\}|}{r} \le \frac{n}{r} \le \frac{n}{2}$. For any 1D subspace ($r = 1$), $\frac{|\{i : \mathbf{c}_i \in H\}|}{1} \le m_{\max}(C) \le \frac{n}{2}$. Hence $\rho_{\mathrm{mat}}(C) \le \frac{n}{2}$ and $\frac{1}{2\rho_{\mathrm{mat}}(C)} \ge \frac{1}{n} > \frac{1}{n+1}$. $\blacksquare$

---

## 3. Theorem 2 — Exact $50\%$ Majority-Line Core $\to$ Zero-Scale-Gap Periodic Coupling Kill Switch

When Theorem 1's condition $m_{\max}(C) \le \frac{n}{2}$ fails, strictly more than half of all $n$ runners lie on a single 1D line: $V = S \sqcup T$ where $S = g \cdot A = \{a_1 g, \dots, a_m g\}$ has $m \ge \lfloor n/2\rfloor + 1$ and the minority tail $T = V \setminus S$ has $|T| = n - m \le \lfloor (n-1)/2\rfloor$.

**Theorem 2 (HYPOTHESIS — Sharp Periodic-Coupling Discrepancy & Zero-Scale-Gap Majority-Core Kill Switch).**
1. **(Part A — Sharp $\frac{1}{4 p q}$ Periodic Discrepancy):** Let $p, q \ge 1$ be coprime integers, $I = [c, c + w) \subset \mathbb{T}$ be any interval of width $w \in (0, 1)$, and $\delta \in (0, \frac{1}{2})$. Define the $1/p$-periodic lifted set $E_{p, I} := \{u \in \mathbb{T} : p u \bmod 1 \in I\}$ (of measure $\mu(E_{p,I}) = w$) and $B_q(\delta) := \{u \in \mathbb{T} : \|q u\|_{\mathbb{T}} < \delta\}$. Then
   $$\left|\mu\bigl(B_q(\delta) \cap E_{p, I}\bigr) - 2\delta\, w\right| \le \frac{1}{4\, p q},$$
   and the constant $\frac{1}{4}$ is **sharp** (attained with exact equality).
2. **(Part B — Exact $50\%$ Majority-Line Core + Arbitrary Minority Tail Certificate):** Let $V = S \sqcup T$ with $S = g \cdot A$ ($|S| = m \ge \lfloor n/2\rfloor + 1$, $|T| = n - m \le \lfloor (n-1)/2\rfloor$) and $\delta := \frac{1}{n+1}$. Suppose $G(A; \delta)$ contains an interval $I_A$ of width $w_A > 0$, and let $E_{I_A} := \{t \in \mathbb{T} : g t \bmod 1 \in I_A\} \subseteq G(S; \delta)$. Then
   $$\frac{1}{\mu(E_{I_A})}\sum_{v \in T} \mu\bigl(B_v(\delta) \cap E_{I_A}\bigr) \le \frac{2(n - m)}{n + 1} + \frac{1}{4\, w_A} \sum_{v \in T} \frac{\gcd(g, v)^2}{g v}.$$
   Consequently, **full LRC + strictly positive lonely measure hold unconditionally** whenever
   $$\sum_{v \in T} \frac{\gcd(g, v)^2}{g v} < \frac{4(2m - n + 1)}{n + 1} \cdot w_A.$$

**Corollary 2A (HYPOTHESIS — Minimal-Counterexample Majority-Core Exclusion via PR #104 Blossoming).**
On any minimal counterexample $V = S \sqcup T$ with a proper majority-line core $S = g \cdot A$ ($\lfloor n/2\rfloor + 1 \le m \le n - 1$, $\max A \le C_\infty$), since $|A| = m \le n - 1$ satisfies LRC at threshold $\frac{1}{m+1}$, PR #104 Theorem 3(1) blossoming guarantees an interval $I_A \subseteq G(A; \frac{1}{n+1})$ of width $w_A \ge \frac{2(n-m)}{(m+1)(n+1) C_\infty}$. Hence $V$ is unconditionally excluded whenever
$$\sum_{v \in T} \frac{\gcd(g, v)^2}{g v} < \frac{8(n - m)(2m - n + 1)}{(m + 1)(n + 1)^2 C_\infty}.$$
Furthermore, any tail runner $v \in T$ with small $p_v q_v = \frac{g v}{\gcd(g, v)^2}$ satisfies $p_v v = q_v g$ and can be absorbed directly into the majority core ($g \mapsto g/p_v$, $m \mapsto m + 1$, shrinking $|T|$ and widening the surplus $\frac{2m-n+1}{n+1}$).

### Elementary 6-Line Proof of Theorem 2 (HYPOTHESIS)
- **Part A:** By the change of variables $u = \frac{k + x}{q}$ ($k \in \{0, \dots, q-1\}$, $x \in (-\delta, \delta)$), we have
  $$\mu\bigl(B_q(\delta) \cap E_{p,I}\bigr) = \frac{1}{q}\int_{-\delta}^{\delta} \sum_{k=0}^{q-1} \mathbf{1}_I\!\left(\frac{p x}{q} + \frac{p k}{q}\right) dx.$$
  Since $\gcd(p, q) = 1$, as $k$ runs over $\{0, \dots, q-1\}$, $p k / q \bmod 1$ visits every point of $\{0, \frac{1}{q}, \dots, \frac{q-1}{q}\}$ exactly once. Writing $q w = M + \theta$ ($M = \lfloor q w \rfloor$, $\theta \in [0, 1)$), the $1/q$-periodic function $f(y) := \sum_{j=0}^{q-1} \mathbf{1}_I(y + j/q)$ equals $M + \mathbf{1}_{J_\theta}(y)$ where $J_\theta \subset [0, 1/q)$ has length $\theta/q$ (so $\int_0^{1/q} f = w$). Setting $y = \frac{p}{q} x$ (interval of length $2\delta p / q = \frac{N + \phi}{q}$ with $N = \lfloor 2\delta p\rfloor$, $\phi \in [0, 1)$): the $N$ complete $1/q$-periods contribute exactly $\frac{N w}{p}$, while the single partial period of length $\phi/q$ differs from its mean $\frac{\phi w}{p}$ by at most
  $$\frac{1}{p q} \max\bigl(\min(\theta, \phi) - \theta\phi,\; \theta\phi - \max(0, \theta + \phi - 1)\bigr) \le \frac{\max(\theta(1-\phi), \phi(1-\theta))}{p q} \le \frac{1}{4\, p q}.$$
- **Part B:** For each $v \in T$, let $d_v = \gcd(g, v)$, $p_v = g/d_v$, $q_v = v/d_v$ (coprime). Scaling $u = d_v t \pmod 1$ preserves Lebesgue measure on $\mathbb{T}$ and sends $E_{I_A}$ to $E_{p_v, I_A}$ and $B_v(\delta)$ to $B_{q_v}(\delta)$, so Part A gives $\mu(B_v(\delta) \cap E_{I_A}) \le 2\delta w_A + \frac{1}{4 p_v q_v} = 2\delta w_A + \frac{\gcd(g,v)^2}{4 g v}$. Dividing by $\mu(E_{I_A}) = w_A$ and summing over $v \in T$ yields Part B. Whenever the sum is $< 1$, $\mu(E_{I_A} \setminus \bigcup_{v \in T} B_v(\delta)) > 0$, proving full LRC with strictly positive lonely measure. $\blacksquare$

---

## 4. The Unified PR #1–#105 Hodge-Dual Zonotope Architecture

All 105 PRs project onto **one single invariant** — the Cauchy–Binet $d$-zonotope volume $\mathcal{Z}_d(M) := \sum_{|I|=d} |\det M_I|$ of a primitive rank-$d$ relation sublattice $L_d \subset \Lambda(\mathbf{v}) = \mathbf{v}^\perp \cap \mathbb{Z}^n$ ($k = n - d$ effective torus dimensions) — split cleanly at the **exact $50\%$ Majority-Line boundary**:

| Rank $d$ (Torus dim $k = n - d$) | Invariant $\mathcal{Z}_d(M)$ | Engines & PRs Living Here |
|---|---|---|
| $d = 1$ ($k = n - 1$, Dispersed Pole) | $\mathcal{Z}_1(\mathbf{m}) = \|\mathbf{m}\|_1$ | Beck–Everett Thm 2 / PR #99 (Fourier Dual), PR #54–#55/#58/#65 (Matroid-Rank Dispersion) |
| $d = 2$ (3-runner sublattices) | $\mathcal{Z}_2([\mathbf{b}_1; \mathbf{b}_2]) = v_1 + v_2 + v_3$ | PR #98 (Lagrange–Gauss 2D oracle), PR #88/#97/#100 (Dual-Family `DP-DS`) |
| $2 \le d \le n - 2$ ($2 \le k \le n - 2$, Middle Spectrum) | Exact $k$-D GAP weight ($D + \sum_j |c_{i,j}| \le \mathcal{Z}_d(M)$) | PR #102 (Subspace Flatness), PR #103 (Cramer Embedding + 2D Bezout), PR #104 (All-$k$ B-Spline Transfer + Recursive Absorption), **PR #105 Thm 1 ($m_{\max} \le n/2$, Zero Full Spark)** |
| Exact $50\%$ Handoff ($m_{\max} > n/2$) | Majority-Line Core $S = g\cdot A$ ($|S| > n/2$) + Minority Tail $T$ ($|T| < n/2$) | **PR #105 Thm 2 & Cor 2A** (Zero-Scale-Gap Periodic Coupling $\le \frac{1}{4 p_v q_v}$ + PR #104 Thm 3 Blossoming) |
| $d = n - 1$ ($k = 1$, Collapsed Pole) | **Hodge Dual:** $\mathcal{Z}_{n-1}(\Lambda(\mathbf{v})) = \|\mathbf{v}\|_1$ | PR #103 Thm 1, PR #17 (Banaszczyk), PR #70 (Discrete Ramanujan $\nu_q^*$), PR #93–#94/#96 (Wills & Exact Möbius), PR #97/#100 (`DP-DS`) |

**Why the $50\%$ split is structurally sharp (Poliakova / Fang barrier):**
- **Part 1 (Theorem 1 + PR #103–#104, $m_{\max} \le n/2$)** is completely **shift-invariant** (proves full Shifted LRC + positive measure!). Because Shifted LRC fails linearly ($\lfloor n/125\rfloor$, Fang 2026), Part 1 *must* stall at $m_{\max} > n/2$ or $k^* = 1$.
- **Part 2 (Theorem 2 + $s = 0$ Kill Switches, $m_{\max} > n/2$ and $k^* = 1$)** breaks shift invariance via common-start ($s = 0$) origin collisions, discrete Ramanujan–Totient $\nu_q^*$ / exact Möbius weights, and $1/g$-periodic core lifting.

---

## 5. Exact Computational Verification (`REPRODUCED`)

All 6 checks pass in **`0.35s`** under `python3 -W error` using 100% exact `int`/`Fraction` arithmetic (zero floating-point trust in any assertion):

1. **Check 1 (Theorem 1A — Unequal Coordinate-Wise Lemma 7, separating from Alon–Bucić–Davies Equal Leverage):**
   - `1A` ($k = 2, n = 7$, 3-clump + 2-clump): exact rational Barthe weights achieve $\min_i \lambda_i = 0.28571 > \frac{2}{8}$; exact rational $\mathbf{x}^*$ attains $\min_{\text{dist}} = 0.18304$ ($\boldsymbol{\beta} = \mathbf{0}$) and $0.28475$ (adversarial shifts), both $> \frac{1}{8}$.
   - `1B` ($k = 3, n = 10$, 4-clump on $e_1$ + 4 coplanar in $\operatorname{span}(e_2, e_3)$ + 2 couplers): **equal leverage $\frac{3}{10}$ is strictly impossible** ($4 \cdot \frac{3}{10} = \frac{6}{5} > 1$), yet unequal Edmonds–Barthe rational weights give $\min_i \lambda_i = 0.22493 > \frac{2}{10} > \frac{2}{11}$ and exact rational $\mathbf{x}^*$ gives $\min_{\text{dist}} = 0.11699 > \frac{1}{10} > \frac{1}{11}$ under adversarial shifts!
2. **Check 2 (Theorem 1B & Corollary 1A — 50% Collinear + Coplanar ALL-$10^{50}$ Zero-Gap Monsters, ZERO Full Spark):**
   - `2A` ($k = 2, n = 10$, 50%+50% double collinear clump $\{1..5\}\cdot P_1 \cup \{1..5\}\cdot P_2$, shifted, ALL-$10^{50}$): exact $\lambda_i = \frac{1}{5}$ for all 10 runners; exact 1D Bezout transfer attains $\min_{1\text{D}} = 0.110294 > \frac{1}{11}$.
   - `2B` ($k = 3, n = 12$, 50% collinear clump of 6 on $e_1$ + 6-runner coplanar clump in $\operatorname{span}(e_2, e_3)$, shifted, ALL-$10^{50}$): exact $\min_i \lambda_i = \frac{1}{6}$, exact 3D witness attains $0.090217 \ge \frac{1}{12} > \frac{1}{13}$, certified unconditionally by PR #104 Thm 1 ($B = 21905, r^* = 24, M_{\mathrm{trans}} = 10952$) $\implies$ **full Shifted LRC + strictly positive lonely measure**.
3. **Check 3 (Theorem 2A — Exact Sharpness of $\frac{1}{4 p q}$):** Verified across **`1,200/1,200`** exact `Fraction` cases of coprime $(p, q)$, widths $w$, shifts $c$, and radii $\delta$: $\max(|\text{err}| / \frac{1}{4pq}) = 1$ exactly (**exact tightness hit 4 times**).
4. **Check 4 (Theorem 2B & Corollary 2A — ALL-$10^{50}$ Zero-Scale-Gap Majority-Line Monsters):**

| Benchmark ($g = 10^{50} + 7$, zero scale gap $< 10^{-47}$) | $n$ | Core size $m$ | Widest $w_A$ (Cor 2A floor) | Exact Conditional Tail Bound | Status |
|---|---:|---:|---:|---|---|
| `4A`: $\{1..11\}\cdot g$ + 9 coprime $10^{50}$ giants | 20 | 11 (55%) | `0.038961` (`0.006494`) | `0.857143 + 5.77e-99 < 1` | **CERTIFIED ($g > 0$)** |
| `4B`: $\{1..21\}\cdot g$ + 19 coprime $10^{50}$ giants | 40 | 21 (52.5%) | `0.022067` (`0.002006`) | `0.926829 + 2.15e-98 < 1` | **CERTIFIED ($g > 0$)** |
| `4C`: $\{1,2,3,5,7,11,13,17,19,23,29\}\cdot g$ + 9 coprime $10^{50}$ giants | 20 | 11 (55%) | `0.015778` (`0.002463`) | `0.857143 + 1.43e-98 < 1` | **CERTIFIED ($g > 0$)** |

5. **Check 5 (Small-$p_v q_v$ Tail Absorption & $50\%$ Sharpness):** Absorbing $v_{\mathrm{comm}} = \frac{3}{2} g_0$ ($p_v q_v = 6$) into the $n = 10, m = 6$ core lifts $m = 6 \to 7$, dropping the tail bound from $\frac{8}{11}$ to $\frac{6}{11} + 2.47\times 10^{-99} < 1$; and at $n = 5, m_{\max} = 3$, shift-invariant $\frac{1}{2 m_{\max}} = \frac{1}{6}$ hits zero surplus while the $s = 0$ core $\{1, 2, 3\}$ keeps exact interval width $w_A = \frac{1}{9} > 0$.
6. **Check 6 (Honest Remaining Open Fronts — `OPEN QUESTION`):**
   - Verified exact $50\%$ partition across $n \in \{4, 5, 10, 11, 40, 100\}$: Part 1 ($m_{\max} \le n/2$) always has $\eta > 0$; Part 2 ($m_{\max} > n/2$) always has tail surplus $\ge \frac{2}{n+1} > 0$.
   - Two clean remaining open fronts for an unconditional all-$n$, all-$V$ proof:
     1. **Multi-step absorption blowup:** Controlling $C_\infty$ over $\Omega(n)$ recursive absorptions of medium-length generator resonances (candidate tool: LLL / Minkowski sublattice reduction on the active generator subspace).
     2. **Bottomed-out $k^* = 1$ ($m = n$) super-polynomial height cores:** When all tail runners absorb into one 1D line with height $\le (e\log n + O(1))^{n-1}$ (where continuous lonely measure can vanish, e.g., Wills $\{1..10\}$ has $\mu = 0$), requiring an unconditional all-$n$ $s = 0$ discrete/arithmetic closure uniting PR #70 $\nu_q^*$, PR #96 Exact Möbius, Dual-Family `DP-DS`, and Jensen Lemma 3.1 AP mixed-threshold reduction.
