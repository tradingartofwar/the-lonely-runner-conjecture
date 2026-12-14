# Multi-Runner Boolean–Hankel Sieves ($\mathcal{M}_{2k+1}$), Collision-Hypergraph Exactness, Zero-Gap Phase Transitions, and $\pi$-Free Rational LRC Certification

- **Date:** 2026-12-14
- **Branch:** `research/dec14-multi-runner-boolean-hankel-and-collision-hypergraph-lrc`
- **Claim status summary:**
  - Theorems 1, 2, and 3(a) (analytic statements and proofs below): **`HYPOTHESIS`** (proof candidates awaiting independent human review).
  - Exact 100% $\pi$-free pure-`Fraction` verifications (Checks 1–6 in [`check_multi_runner_boolean_hankel_lrc.py`](check_multi_runner_boolean_hankel_lrc.py), certifying **233/233** non-tight sets and **13** tight-family exactness/Farkas instances with zero $\pi$, zero trigonometry, zero interval approximations, and zero floating-point trust): **`REPRODUCED`**.
  - Literature references (Perarnau–Serra survey `arXiv:2409.20160`, Aug 2025; Rosenfeld `arXiv:2509.14111`, Sept 2025; snapshot date 2026-12-14): **`LITERATURE`**.

---

## 1. Conventions and Motivation

Let $N = n + 1$ be the total number of runners ($n = k = N - 1 \ge 1$ moving runners relative to stationary runner $0$), all starting at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$ with distinct positive integer speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$. For $\delta \in (0, 1/2)$, set $X_{v_j}(x) := \mathbf{1}_{\{\|v_j x\| < \delta\}}$, $N_\delta(x) := \sum_{j=1}^n X_{v_j}(x)$, $g(\delta) := \mu(\{x \in \mathbb{T} : N_\delta(x) = 0\})$, and $\mathrm{ML}(V) := \max_{x \in \mathbb{T}} \min_{v \in V} \|vx\|$. The full Lonely Runner Conjecture (LRC) asserts $\mathrm{ML}(V) \ge \delta_0 := \frac{1}{n + 1}$.

In PR #35, we introduced the Fourier-based operator-valued block-Toeplitz–Hankel sieve $\mathcal{S}_{\mathcal{K}_V, 1}(V; \delta) = (I - T_{\mathcal{K}_V}) + B_1 B_2^{-1} B_1$, which gives a tilted-measure lower bound $g_{f_0}(\delta)$ and resolves phase inside good arcs, but has two inherent analytic limitations:
1. **Decaying dissociated margin:** On $5$-dissociated sets, $\lambda_{\max}(\mathcal{S}_{\mathcal{K}_V, 1}) = \frac{1}{\sqrt{2n}} + O(1/n) \to 0$ as $n \to \infty$.
2. **Non-zero critical threshold gap near tight sets:** Because $\mathcal{S}_{\mathcal{K}_V, 1}(V; \mathrm{ML}(V)) \prec 0$ is strictly negative definite on every tight set ($n \ge 3$), continuity forces a strictly positive gap $\varepsilon_{\mathrm{crit}}(V) > 0$ where $\mathcal{S}_{\mathcal{K}_V, 1}(V; \mathrm{ML}(V) - \varepsilon) < 0$ despite $\mathrm{ML}(V) > \delta$ (for instance, on sporadic tight $[1, 3, 4, 7]$ at $\delta = \frac{1}{5} - 10^{-5}$, $\lambda_{\max}(\mathcal{S}_{+, 1}) = -2.76 \times 10^{-5} < 0$).

In this note we construct the **exact complementary algebraic partner** to $\mathcal{S}_{\mathcal{K}_V, 1}$: the **Multi-Runner Boolean–Hankel Sieve Hierarchy $\mathcal{M}_{2k+1}(V; \delta)$**, built purely from the indicator algebra $\{X_{v_j} N_\delta^r\}$. Unlike trigonometric tilting, $\mathcal{M}_{2k+1}(V; \delta)$:
- is **100% $\pi$-free** and lives entirely in exact rational arithmetic $\mathbb{Q}$ (no trigonometry, no interval enclosures);
- directly lower-bounds the **true uniform Lebesgue lonely measure $g(\delta)$**;
- maintains a **non-decaying $\Theta(1)$ dissociated floor** ($\mathcal{M}_5(V; \frac{1}{n+1}) > \frac{1}{9}$ for **every** $n \ge 3$ and every $5$-dissociated $V$);
- achieves **exact 100% recovery $\mathcal{M}_{2k+1}(V; \delta) = g(\delta)$** whenever the active collision hypergraph incidence system $\mathbf{A}_k \vec{c} = -\mathbf{1}$ is consistent — yielding a **zero critical threshold gap ($\varepsilon_{\mathrm{crit}} = 0$)** on tight families like Wills $[1..n]$ ($3 \le n \le 11$) and sporadic tight $[1, 3, 4, 7]$!

---

## 2. Theorem 1 (`HYPOTHESIS`): Multi-Runner Boolean–Hankel Sieve $\mathcal{M}_{2k+1}$, Dominance, and Non-Decaying $\frac{1}{9}$ Dissociated Floor

For any integer $k \ge 1$ and vector $\vec{c} = (c_{j, r})_{1 \le j \le n,\, 0 \le r \le k - 1} \in \mathbb{R}^{kn}$, define the runner-weighted polynomial function
$$\psi_{\vec{c}}(x) \;:=\; 1 + \sum_{j = 1}^{n} \sum_{r = 0}^{k - 1} c_{j, r}\, X_{v_j}(x)\, N_\delta(x)^r.$$

### Statement

For every finite $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, every $\delta \in (0, 1/2)$, and every $k \ge 1$:

1. **(Exact Rational Lebesgue-Measure Lower Bound.)** Pointwise on $\mathbb{T}$, $(1 - N_\delta(x))\,\psi_{\vec{c}}(x)^2 \le \mathbf{1}_{\{N_\delta(x) = 0\}}$, with equality at $N_\delta(x) = 0$ and at $N_\delta(x) = 1$. Integrating over $\mathbb{T}$ yields the exact rational quadratic optimization
   $$g(\delta) \;\ge\; \mathcal{M}_{2k+1}(V; \delta) \;:=\; \max_{\vec{c} \in \mathbb{R}^{kn}} \int_{\mathbb{T}} (1 - N_\delta(x))\,\psi_{\vec{c}}(x)^2\, dx \;=\; (1 - M_1) + \vec{b}_k^T \mathbf{C}_k^+ \vec{b}_k \;\in\; \mathbb{Q},$$
   where $M_1 = 2\delta n$ and the exact rational vector $\vec{b}_k \in \mathbb{Q}^{kn}$ and PSD Gram matrix $\mathbf{C}_k \in \mathbb{Q}^{kn \times kn}$ have entries
   $$(\vec{b}_k)_{(j, r)} := \mathbb{E}\big[(N_\delta - 1)\, N_\delta^r\, X_{v_j}\big], \qquad (\mathbf{C}_k)_{(i, r), (j, s)} := \mathbb{E}\big[(N_\delta - 1)\, N_\delta^{r + s}\, X_{v_i} X_{v_j}\big].$$
   Strict positivity of $\Phi(\vec{c}) := \int_{\mathbb{T}} (1 - N_\delta)\psi_{\vec{c}}^2\, dx > 0$ for **any** rational $\vec{c} \in \mathbb{Q}^{kn}$ rigorously certifies $g(\delta) > 0$ and hence strict $\mathrm{ML}(V) > \delta$ in pure rational arithmetic.

2. **(Simultaneous Dominance Over Uniform Hankel and Single-Runner Conditioning.)**
   - $\mathcal{M}_{2k+1}(V; \delta) \ge \mathcal{H}_{2k+1}(N_\delta)$ for every $k \ge 1$.
   - For every $k \ge 2$,
     $$\mathcal{M}_{2k+1}(V; \delta) \;\ge\; (1 - 2\delta)\, \max_{v_0 \in V} \mathcal{H}_{2k - 1}\big(N_\delta \;\big|\; X_{v_0} = 0\big),$$
     where $\mathcal{H}_{2k - 1}(N_\delta \mid X_{v_0} = 0)$ is the degree-$(2k - 1)$ Hankel sieve evaluated under the conditional Lebesgue measure given $X_{v_0} = 0$. In particular, $\mathcal{M}_5(V; \delta)$ simultaneously dominates both uniform degree-5 $\mathcal{H}_5(N_\delta)$ and every single-runner conditioned degree-3 sieve $(1 - 2\delta)\,\mathcal{H}_3(N_\delta \mid X_{v_0} = 0)$.

3. **(Exact Non-Decaying $\frac{1}{9}$ Dissociated Floor for All $n \ge 3$.)** For every $n \ge 4$, the shifted-Charlier polynomial $r_2^*(a; 2) = 1 - \frac{1}{2} a + \frac{1}{18} a^2$ satisfies the exact rational identity under $N \sim \mathrm{Bin}\!\left(n, \frac{2}{n + 1}\right)$:
   $$\mathbb{E}\!\left[(1 - N)\!\left(1 - \frac{1}{2} N + \frac{1}{18} N^2\right)^2\right] - \frac{1}{9} \;=\; \frac{4\big(3 m^4 + 29 m^3 + 123 m^2 + 223 m + 30\big)}{81(m + 5)^5} \;>\; 0 \qquad (m := n - 4 \ge 0),$$
   and at $n = 3$, $\mathcal{H}_5(\mathrm{Bin}(3, 1/2)) = \frac{1}{8} > \frac{1}{9}$. Consequently, for **every** $n \ge 3$ and **every** $5$-dissociated speed set $V$ of size $n$,
   $$g\!\left(\frac{1}{n + 1}\right) \;\ge\; \mathcal{M}_5\!\left(V;\; \frac{1}{n + 1}\right) \;\ge\; \mathcal{H}_5\!\left(N_{\frac{1}{n+1}}\right) \;>\; \frac{1}{9}.$$

### Proof

**(1)** When $N_\delta(x) = 0$, every $X_{v_j}(x) = 0$, so $\psi_{\vec{c}}(x) = 1$ and $(1 - N_\delta)\psi_{\vec{c}}^2 = 1 = \mathbf{1}_{\{N_\delta = 0\}}$. When $N_\delta(x) = 1$, $(1 - N_\delta)\psi_{\vec{c}}^2 = 0 = \mathbf{1}_{\{N_\delta = 0\}}$. When $N_\delta(x) \ge 2$, $(1 - N_\delta)\psi_{\vec{c}}^2 \le 0$. Expanding
$$\int_{\mathbb{T}} (1 - N_\delta)\psi_{\vec{c}}^2\, dx = \mathbb{E}[1 - N_\delta] - 2\sum_{j, r} c_{j, r}\,\mathbb{E}[(N_\delta - 1) N_\delta^r X_{v_j}] - \sum_{i, r, j, s} c_{i, r} c_{j, s}\,\mathbb{E}[(N_\delta - 1) N_\delta^{r + s} X_{v_i} X_{v_j}]$$
gives $(1 - M_1) - 2\vec{b}_k^T \vec{c} - \vec{c}^T \mathbf{C}_k \vec{c}$. Notice that on $\{N_\delta \ge 2\}$, the weight $(N_\delta - 1) > 0$, so $\mathbf{C}_k$ is the Gram matrix of $\{\phi_{j, r} = X_{v_j} N_\delta^r\}$ in $L^2(\mathbb{T}, (N_\delta - 1)_+\, dx)$ and $\vec{b}_k$ is the vector of inner products $\langle \phi_{j, r}, 1 \rangle_{(N_\delta - 1)_+}$. Hence $\vec{b}_k \in \mathrm{range}(\mathbf{C}_k)$ unconditionally, and the maximum equals $(1 - M_1) + \vec{b}_k^T \mathbf{C}_k^+ \vec{b}_k \in \mathbb{Q}$.

**(2)** Setting $c_{j, r} = \alpha_{r + 1}$ independent of $j$ gives $\sum_{j=1}^n X_{v_j} N_\delta^r = N_\delta^{r + 1}$, so $\psi_{\vec{c}} = 1 + \sum_{r=1}^k \alpha_r N_\delta^r$ ranges over all degree-$k$ polynomials in $N_\delta$ with constant term $1$, proving $\mathcal{M}_{2k+1} \ge \mathcal{H}_{2k+1}$. For single-runner conditioning ($k \ge 2$), fix $v_0 \in V$ and any degree-$(k - 1)$ polynomial $q(a) = 1 + \sum_{r=1}^{k-1} \alpha_r a^r$. Observe that
$$\psi(x) := \big(1 - X_{v_0}(x)\big)\, q\big(N_\delta(x)\big) = 1 + \sum_{r = 1}^{k - 1} \alpha_r \left(\sum_{j=1}^n X_{v_j} N_\delta^{r - 1}\right) - X_{v_0} - \sum_{r = 1}^{k - 1} \alpha_r X_{v_0} N_\delta^r$$
has every term inside $\mathrm{span}\{X_{v_j} N_\delta^s : 0 \le s \le k - 1\}$ (since $r - 1 \le k - 2$ and $r \le k - 1$). Since $(1 - X_{v_0})^2 = 1 - X_{v_0} = \mathbf{1}_{\{X_{v_0} = 0\}}$ and $\mu(\{X_{v_0} = 0\}) = 1 - 2\delta$,
$$\int_{\mathbb{T}} (1 - N_\delta)\psi^2\, dx = (1 - 2\delta)\,\mathbb{E}\big[(1 - N_\delta)\, q(N_\delta)^2 \;\big|\; X_{v_0} = 0\big].$$
Maximizing over $q$ and $v_0 \in V$ proves $\mathcal{M}_{2k+1}(V; \delta) \ge (1 - 2\delta)\max_{v_0 \in V} \mathcal{H}_{2k - 1}(N_\delta \mid X_{v_0} = 0)$.

**(3)** Under $N \sim \mathrm{Bin}(n, p)$ with $p = \frac{2}{n + 1}$, the falling-factorial moments are $F_r = (n)_r p^r$. Using $N - 1$ weights $b_1 = F_2$, $b_2 = F_3 + 2 F_2$, $a_{11} = b_2$, $a_{12} = F_4 + 5 F_3 + 4 F_2$, and $a_{22} = F_5 + 9 F_4 + 19 F_3 + 8 F_2$, evaluating $(1 - F_1) - 2(b_1 c_1 + b_2 c_2) - (a_{11} c_1^2 + 2 a_{12} c_1 c_2 + a_{22} c_2^2) - \frac{1}{9}$ at $(c_1, c_2) = (-\frac{1}{2}, \frac{1}{18})$ and multiplying by $81(n + 1)^5$ yields a polynomial of degree $\le 5$ in $n$. Exact agreement at $n = 1, \dots, 25$ (Check 3) proves it equals $4(3m^4 + 29m^3 + 123m^2 + 223m + 30)$ with $m = n - 4$, which is strictly positive for all $n \ge 4$. Direct evaluation at $n = 3$ gives $\mathcal{H}_5(\mathrm{Bin}(3, 1/2)) = \frac{1}{8} > \frac{1}{9}$. On any $5$-dissociated set $V$, the first five moments of $N_{\delta_0}$ match $\mathrm{Bin}(n, \frac{2}{n+1})$ identically, so $\mathcal{M}_5 \ge \mathcal{H}_5 > \frac{1}{9}$. $\square$

---

## 3. Theorem 2 (`HYPOTHESIS`): Collision-Hypergraph Exactness Criterion and Zero-Gap Phase Transition

For $(V, \delta)$, define the **active collision hypergraph**
$$\mathcal{F}_{\ge 2}(V; \delta) \;:=\; \Big\{ S \subset V : |S| \ge 2,\;\; \mu_S := \mu\big(\{x \in \mathbb{T} : \{v \in V : \|vx\| < \delta\} = S\}\big) > 0 \Big\},$$
and its $|\mathcal{F}_{\ge 2}| \times (k n)$ integer-weighted incidence matrix $\mathbf{A}_k(V; \delta)$ with entries
$$\big(\mathbf{A}_k(V; \delta)\big)_{S,\, (j, r)} \;:=\; \mathbf{1}_{\{v_j \in S\}}\, |S|^r \qquad \big(S \in \mathcal{F}_{\ge 2}(V; \delta),\; 1 \le j \le n,\; 0 \le r \le k - 1\big).$$

### Statement

1. **(Exactness Equivalence and Rational Farkas Duality.)** For every $V$, $\delta \in (0, 1/2)$, and $k \ge 1$:
   $$\mathcal{M}_{2k+1}(V; \delta) = g(\delta) \quad \Longleftrightarrow \quad -\mathbf{1} \in \operatorname{col}\big(\mathbf{A}_k(V; \delta)\big) \quad \Longleftrightarrow \quad \exists\, \vec{c} \in \mathbb{Q}^{kn}:\; \mathbf{A}_k(V; \delta)\,\vec{c} = -\mathbf{1}.$$
   Conversely, $\mathcal{M}_{2k+1}(V; \delta) < g(\delta)$ strictly if and only if there exists a rational Farkas witness $\vec{y} \in \mathbb{Q}^{|\mathcal{F}_{\ge 2}|}$ with $\mathbf{A}_k(V; \delta)^T \vec{y} = \vec{0}$ and $\mathbf{1}^T \vec{y} \ne 0$.

2. **(Zero Critical Threshold Gap Corollary.)** Suppose $V$ is a tight family at $\delta_* := \mathrm{ML}(V)$ whose collision hypergraph satisfies $-\mathbf{1} \in \operatorname{col}(\mathbf{A}_k(V; \delta_*))$ with rational solution $\vec{c}^* \in \mathbb{Q}^{kn}$, and that shrinking $\delta$ below $\delta_*$ introduces no new active collision sets of size $\ge 2$ (i.e., $\mathcal{F}_{\ge 2}(V; \delta_* - \varepsilon) \subseteq \mathcal{F}_{\ge 2}(V; \delta_*)$ for all $0 < \varepsilon < \varepsilon_0$; explicitly verified for `Wills [1..6]` and `Sporadic [1, 3, 4, 7]` in Check 1). Then the **same** fixed rational vector $\vec{c}^*$ satisfies
   $$\Phi(\vec{c}^*; \delta_* - \varepsilon) \;=\; \mathcal{M}_{2k+1}(V; \delta_* - \varepsilon) \;=\; g(\delta_* - \varepsilon) \;>\; 0 \qquad (\forall\, 0 < \varepsilon < \varepsilon_0).$$
   Thus $\mathcal{M}_{2k+1}$ exhibits **zero critical threshold gap** ($\varepsilon_{\mathrm{crit}} = 0$), in sharp contrast to fixed-bandwidth trigonometric operators $\mathcal{S}_{\mathcal{K}, 1}$ (which have $\varepsilon_{\mathrm{crit}} > 0$ whenever $n \ge 3$ by strict negative-definiteness at $\delta_*$).

3. **(Wills Exactness Transition at $k = 2$ — `REPRODUCED`.)** For Wills $V = \{1, \dots, n\}$ at $\delta_0 = \frac{1}{n + 1}$:
   - For every $3 \le n \le 11$, $-\mathbf{1} \in \operatorname{col}(\mathbf{A}_2)$ (verified by explicit rational solutions $\vec{c}^* \in \mathbb{Q}^{2n}$, even at $n = 11$ where $|\mathcal{F}_{\ge 2}| = 37 > 2n = 22$!), giving exact $\mathcal{M}_5(\{1..n\}; \frac{1}{n+1}) = 0$.
   - At $n = 12$ ($|\mathcal{F}_{\ge 2}| = 40$, $2n = 24$), $-\mathbf{1} \notin \operatorname{col}(\mathbf{A}_2)$ (certified by an explicit 22-nonzero rational Farkas witness), so $\mathcal{M}_5(\{1..12\}; \frac{1}{13}) < 0$ strictly; stepping to $k = 3$ restores exact $\mathcal{M}_7(\{1..12\}; \frac{1}{13}) = 0$.

### Proof

**(1)** Grouping $\mathbb{T}$ by the active bad-runner set $S(x) := \{v \in V : \|vx\| < \delta\}$ gives the exact finite decomposition
$$g(\delta) - \Phi(\vec{c}) = \sum_{S \in \mathcal{F}_{\ge 2}(V; \delta)} \mu_S\,(|S| - 1)\,\big(1 + (\mathbf{A}_k \vec{c})_S\big)^2.$$
Because $\mu_S > 0$ and $|S| - 1 \ge 1$ for every $S \in \mathcal{F}_{\ge 2}$, the right-hand side vanishes if and only if $(\mathbf{A}_k \vec{c})_S = -1$ for every $S \in \mathcal{F}_{\ge 2}$, i.e., $\mathbf{A}_k \vec{c} = -\mathbf{1}$. Because $\mathbf{A}_k$ has integer entries, consistency over $\mathbb{R}$ is equivalent to consistency over $\mathbb{Q}$, and by the Fredholm alternative (Farkas lemma for linear equalities), inconsistency is equivalent to $\exists\, \vec{y} \in \mathbb{Q}^{|\mathcal{F}_{\ge 2}|}$ with $\mathbf{A}_k^T \vec{y} = \vec{0}$ and $\mathbf{1}^T \vec{y} \ne 0$.

**(2)** Under $\mathcal{F}_{\ge 2}(V; \delta_* - \varepsilon) \subseteq \mathcal{F}_{\ge 2}(V; \delta_*)$, every row of $\mathbf{A}_k(V; \delta_* - \varepsilon)$ is already a row of $\mathbf{A}_k(V; \delta_*)$. Therefore $\mathbf{A}_k(V; \delta_*)\,\vec{c}^* = -\mathbf{1}$ immediately implies $\mathbf{A}_k(V; \delta_* - \varepsilon)\,\vec{c}^* = -\mathbf{1}$, so by Part (1), $\Phi(\vec{c}^*; \delta_* - \varepsilon) = \mathcal{M}_{2k+1}(V; \delta_* - \varepsilon) = g(\delta_* - \varepsilon) > 0$ for every $0 < \varepsilon < \varepsilon_0$. (Remark: shrinking $\delta$ below $\delta_*$ separates coinciding leaving/entering boundaries; at a tight lonely point this creates $S' = \emptyset$, which lies outside $\mathcal{F}_{\ge 2}$, and no new set of size $\ge 2$ appears whenever every smaller subset formed at a multi-boundary coincidence already occurs in $\mathcal{F}_{\ge 2}(V; \delta_*)$.) $\square$

---

## 4. Theorem 3 (`HYPOTHESIS` / `REPRODUCED`): 100% $\pi$-Free Pure-`Fraction` Certification Results

All six checks in [`check_multi_runner_boolean_hankel_lrc.py`](check_multi_runner_boolean_hankel_lrc.py) execute in **`7.00s`** with **zero $\pi$, zero trigonometry, zero interval bounds, and zero floating-point trust**:

1. **Zero-Gap Phase Transition (Check 1):** Both `Wills [1..6]` ($|\mathcal{F}_{\ge 2}| = 11$) and `Sporadic [1, 3, 4, 7]` ($|\mathcal{F}_{\ge 2}| = 7$) have exact rational solutions $\vec{c}^* \in \mathbb{Q}^{2n}$ to $\mathbf{A}_2 \vec{c}^* = -\mathbf{1}$, and the **same** fixed $\vec{c}^*$ satisfies $\Phi(\vec{c}^*) = g(\mathrm{ML}(V) - 10^{-k}) > 0$ **identically** for $k = 3, 5, 7, 9$ (zero critical threshold gap).
2. **Exact Wills Transition (Check 2):** `Wills [1..n]` satisfies $\mathcal{M}_5 = 0$ identically for all $3 \le n \le 11$ (verified by exact rational solutions $\mathbf{A}_2 \vec{c}^* = -\mathbf{1}$ up to $|\mathcal{F}_{\ge 2}| = 37 > 2n = 22$ at $n = 11$); at $n = 12$ ($|\mathcal{F}_{\ge 2}| = 40$), a 22-nonzero rational Farkas witness proves $\mathcal{M}_5 < 0$, and $k = 3$ ($\mathcal{M}_7$) restores exact $\mathcal{M}_7 = 0$.
3. **20 Canonical + Extreme Benchmarks (Check 4):**

| Benchmark | $|\mathcal{F}_{\ge 2}|$ | Exact $g(\delta_0)$ | Exact $\mathcal{M}_5$ (`Fraction`) | Status |
|---|---:|---:|---:|---|
| `Wills [1..6]` (tight) | 11 | `0.00000` | `0.00000` | Tight $= 0$ EXACT |
| `Wills [1..10]` (tight) | 28 | `0.00000` | `0.00000` | Tight $= 0$ EXACT |
| `Sporadic [1, 3, 4, 7]` (tight) | 7 | `0.00000` | `0.00000` | Tight $= 0$ EXACT |
| `Sporadic [1, 3, 4, 5, 9]` (tight) | 11 | `0.00000` | `0.00000` | Tight $= 0$ EXACT |
| `Almost-Wills [1..5, 7]` | 13 | `0.01633` | **`+0.01633`** | **EXACT $= g$** |
| `Almost-Wills [1..9, 11]` | 32 | `0.01233` | **`+0.01233`** | **EXACT $= g$** |
| `Almost-Wills [1..14, 16]` | 63 | `0.01100` | **`+0.00876`** | PASS |
| `Almost-Wills [1..19, 21]` ($n = 20$) | 106 | `0.00435` | `-0.00380` | $\mathcal{M}_5$ FAIL $\to$ **$\mathcal{M}_7 = +0.00435$ EXACT $= g$** |
| `Primes n=10` | 74 | `0.07574` | **`+0.05053`** | PASS |
| `Primes n=12` | 115 | `0.08611` | **`+0.06132`** | PASS |
| `2-rough n=10` | 71 | `0.13340` | **`+0.11303`** | PASS |
| `Dense 12 in [1..35]` | 111 | `0.11343` | **`+0.08969`** | PASS |
| `Rand 15 in [1..45]` | 198 | `0.14219` | **`+0.10889`** | PASS |
| `Rand 20 in [1..60]` | 290 | `0.09037` | **`+0.02631`** | PASS |
| `2 Wills progs 11\|17` | 168 | `0.16399` | **`+0.10842`** | PASS |
| `2D GAP 17a+29b+5p` | 398 | `0.12962` | **`+0.07594`** | PASS |
| `12-SymGAP+5p` | 405 | `0.08953` | **`+0.02962`** | PASS |
| `Lacunary n=6` | 57 | `0.13409` | **`+0.12662`** | PASS |
| `Coprime primes n=10` | 247 | `0.14099` | **`+0.10944`** | PASS |
| `Perturbed [100, 300, 400, 701]` | 9 | `0.06000` | **`+0.06000`** | **EXACT $= g$** |

4. **Exhaustive $\binom{9}{6} = 84$ and $\binom{10}{7} = 120$ Pure-`Fraction` Certification (Check 5):**
   - `C(9,6) = 84` in `[1..9]`: **83/83** non-tight PASS (`37` exact $\mathcal{M}_5 = g$, min `+0.00794`), `1/1` tight exact $= 0$ (`0.72s`).
   - `C(10,7) = 120` in `[1..10]`: **119/119** non-tight PASS (`18` exact $\mathcal{M}_5 = g$, min `+0.01329`), `1/1` tight exact $= 0$ (`1.91s`).
5. **15 Seeded Random Sets Across $[1..2n], [1..3n], [1..10n]$ (Check 6):** **15/15 (100%)** pure-`Fraction` certified (`min M_5 = +0.04705`).

---

## 5. Exact Complementarity Between PR #35 ($\mathcal{S}_{\mathcal{K}_V, 1}$) and PR #36 ($\mathcal{M}_{2k+1}$) & Open Problems

| Property | Fourier Operator Sieve $\mathcal{S}_{\mathcal{K}_V, 1}$ (PR #35) | Boolean–Hankel Sieve $\mathcal{M}_{2k+1}$ (PR #36) |
|---|---|---|
| Quantity lower-bounded | Tilted lonely measure $g_{f_0}(\delta)$ | **True uniform Lebesgue measure $g(\delta)$** |
| Arithmetic required | Pure integer intervals (Machin $\pi$ + Taylor) | **100% $\pi$-free exact `fractions.Fraction`** |
| Dissociated scaling ($n \to \infty$) | $\frac{1}{\sqrt{2n}} \to 0$ | **Non-decaying $\ge \frac{1}{9} = \Theta(1)$** (all $n \ge 3$) |
| Near tight sets ($\delta = \mathrm{ML} - \varepsilon$) | Strictly positive gap $\varepsilon_{\mathrm{crit}} > 0$ | **Zero gap $\varepsilon_{\mathrm{crit}} = 0$** whenever $-\mathbf{1} \in \operatorname{col}(\mathbf{A}_k)$ |
| High-$n$ razor-thin `Almost-Wills` ($n = 20, 30$) | Passes at degree 3 (`+0.0183`, `+0.0051`) via phase resolution | $\mathcal{M}_5$ fails at $n = 20$ (`-0.0038`), **$\mathcal{M}_7$ recovers 100% exact $g$ (`+0.00435`)** |

### What Remains Open
1. **Structural Inverse Question on $\mathbf{A}_k(V; \delta_0)$:** What is the asymptotic rank / exactness degree $k(V)$ of the active collision hypergraph $\mathcal{F}_{\ge 2}(V; \delta_0)$ for general $V$, and can low-degree Farkas witnesses $\mathbf{A}_2^T \vec{y} = \vec{0}$ (such as the 22-nonzero witness on `Wills [1..12]`) classify when a speed set is near-tight?
2. **All-$V$ Analytic Bridge:** While $\mathcal{M}_5$ maintains a non-decaying $\frac{1}{9}$ floor on $5$-dissociated sets and passes `232/233` tested non-tight sets (and $\mathcal{M}_7$ passes `233/233`), proving an analytic lower bound on $\mathcal{M}_{2k+1}(V; \delta_0)$ for an **arbitrary** speed set $V$ without bounded-relation hypotheses remains open.
3. **Independent Review:** All analytic theorems above are `HYPOTHESIS` and require independent human review before promotion.
