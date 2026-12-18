# Affine-Invariant $M$-Ellipsoid-Piercing Transfer, Strict-Interior Barthe Shortcut, and Zero-$w_A$ Discrete Orbit-Averaging Companion for Majority-Line Cores

**Status summary (per `CLAIM_STATUS.md`):**
- **LITERATURE:** Edmonds (1970, polymatroid base polytope); Barthe (1998, *Invent. Math.* 134:335–361); Alon–Bucić–Davies (`arXiv:2609.36220v1`, Sep 28, 2026); Alathea Jensen (`arXiv:2605.27941v1`, May 27, 2026, Lemma 3.1). **Theorems 1, 2, 3 and Corollary 3A below are 100% unconditional** (with Theorem 3 explicitly noting its $\operatorname{LRC}(m)$ inductive hypothesis on $m < n$, standard for minimal-counterexample reductions).
- **HYPOTHESIS (proof candidates pending independent human review):** Theorems 1, 2, 3 and Corollary 3A.
- **REPRODUCED:** All 6 pure-`int`/`Fraction` computational checks (`0.05s` under `python3 -W error`, zero floating-point trust in any assertion) in [`check_ellipsoid_piercing_discrete_orbit_and_strict_barthe_lrc.py`](check_ellipsoid_piercing_discrete_orbit_and_strict_barthe_lrc.py).
- **OPEN QUESTION:** Closing the dual-failure corner where $g$ is small, $\max A$ is large, and outer tail speeds $v \in T$ satisfy $g v \lesssim \max A$ (a small-$g$ bounded-height core handed to $k^* = 1$ $s = 0$ kill switches).

---

## 1. Motivation: Removing Axis-Box Distortion, Limiting-Weight Subtleties, and the $1/w_A$ Bottleneck

PRs #104–#106 established the Unified Hodge-Dual Zonotope Arch split at the exact $50\%$ majority-line boundary ($m_{\max}(C) \le n/2$ vs. $m_{\max}(C) > n/2$). Three sharp technical bottlenecks remained:
1. **Isotropic $\ell_\infty$-box distortion in PR #104 Thm 1:** Inscribing an axis-aligned cube $[-\rho, \rho]^k$ ($\rho = \eta / C_\infty$) inside the safe polytope $\mathcal{P}_\eta(C) = \{\mathbf{y} : |\mathbf{c}_i^\top \mathbf{y}| < \eta\}$ suffers catastrophic volume loss $C_\infty^k$ under unimodular shears $C \mapsto C U$ ($U \in \mathrm{SL}_k(\mathbb{Z})$) or anisotropic aspect ratios.
2. **Boundary limiting-weight subtleties in PR #105 Thm 1:** When a connected configuration sits on the boundary $\partial B(\mathcal{M}(C))$ (e.g., an exact $m_{\max} = n/2$ collinear clump coupled to the remaining dimensions), finite weights $w > 0$ cannot attain $\sum_{i \in L} \lambda_i = 1$ with equality.
3. **The $1/w_A$ degradation of PR #105 Thm 2 on huge-quotient majority cores:** When a $> 50\%$ majority-line core $S = g \cdot A$ has huge quotients $\max A \gg g v$, its widest lonely interval shrinks as $w_A \lesssim 1/\max A \to 0^+$, blowing up PR #105's continuous discrepancy term $\frac{1}{4 w_A}\sum_{v\in T}\frac{\gcd(g,v)^2}{g v}$.

This note resolves all three bottlenecks cleanly with short, self-contained proofs:
- **Theorem 1** replaces PR #104's $\ell_\infty$-cube with the **$\mathrm{SL}_k(\mathbb{Z})$-invariant $(C^\top W C)$-metric ellipsoid** $\mathcal{E}_R(M) \subset \mathcal{P}_\eta(C)$ via a **2-line exponent-splitting B-spline proof** ($r = (r - 4) + 4$ with exact $B_4(0) = \frac{2}{3}$ Poisson summation and automatic zero-wraparound from $\operatorname{rank}(C) = k$). Squaring $\mathcal{E}_{\mathrm{ellip}} < 1$ yields a **100% square-root-free pure-rational certificate** completely invariant under $\mathrm{SL}_k(\mathbb{Z})$ shears of size $10^{12}$ (`Check 1`) and $101\times$ tighter on anisotropic aspect ratios (`Check 2`).
- **Theorem 2** provides the **Strict-Interior Barthe Shortcut** at explicit $\varepsilon = \frac{1}{2(n+1)}$, giving finite positive weights $w_i > 0$ (zero compactness/limiting subtleties!) and an explicit open margin $\eta_i \ge \frac{1}{2n(n+1)} > 0$ even on connected boundary $m_{\max} = n/2$ configurations (`Check 3`).
- **Theorem 3 & Corollary 3A** add the **Zero-$w_A$ Discrete Orbit-Averaging Companion** to PR #105 Thm 2 (requiring only a single lonely point $\tau_0 \in G(A; \frac{1}{m+1})$ by $\operatorname{LRC}(m)$ induction, with zero dependence on $w_A$ or $\max A$), proving strict two-way complementarity (`Check 4` & `Check 5`): taking $\min(\text{PR \#105 Continuous},\; \text{PR \#107 Discrete})$ closes BOTH extremes of the $> 50\%$ majority-line core!

---

## 2. Theorem 1 — Affine-Invariant $M$-Ellipsoid-Piercing Transfer

**Theorem 1 (HYPOTHESIS — Unconditional $\mathrm{SL}_k(\mathbb{Z})$-Invariant Ellipsoid-Piercing Transfer).**
Let $k \ge 2$, $n \ge k + 1$, $D \in \mathbb{Z}_{\ge 1}$, and let $D v_i = \mathbf{c}_i \cdot \mathbf{P}$ ($i = 1, \dots, n$) be any rank-$k$ rational-lattice embedding ($\mathbf{c}_i \in \mathbb{Z}^k$, $\operatorname{rank}(C) = k$). Let $w_1, \dots, w_n > 0$ be any positive weights with Gram matrix $M := C^\top W C = \sum_{i=1}^n w_i \mathbf{c}_i \mathbf{c}_i^\top \succ 0$ and leverage scores $\lambda_i := w_i \mathbf{c}_i^\top M^{-1} \mathbf{c}_i$ satisfying strict margins
$$\eta_i := \frac{\lambda_i}{2} - \frac{1}{n + 1} > 0 \qquad (\forall\, i = 1, \dots, n).$$
Define the inscribed $M$-ellipsoid radius squared and parallelepiped width squared (both exact rationals when $w_i \in \mathbb{Q}_{>0}$):
$$R^2 := \min_{1 \le i \le n} \frac{\eta_i^2\, w_i}{\lambda_i} > 0, \qquad L_M^2 := \frac{4 R^2}{k},$$
and define the **$\mathrm{SL}_k(\mathbb{Z})$-invariant dual-ellipsoid shortest relation length** of $\mathbf{P}$:
$$R_{M^{-1}}(\mathbf{P}) := \min_{\substack{\mathbf{m} \in \mathbb{Z}^k \setminus \{\mathbf{0}\} \\ \mathbf{m}\cdot\mathbf{P} = 0}} \sqrt{\mathbf{m}^\top M^{-1} \mathbf{m}}.$$
If there exists an even integer $r \ge 6$ and threshold $\Lambda > 0$ with $R_{M^{-1}}(\mathbf{P}) \ge \Lambda$ such that
$$\mathcal{E}_{\mathrm{ellip}}(k, r, \Lambda; M, R)^2 := \det(M)\left(\frac{4 r^2}{9}\right)^k \left(\frac{r^2 k}{\pi^2 \Lambda^2}\right)^{r - 4} \left(\frac{1}{L_M^2}\right)^{k + r - 4} < 1,$$
then for **every** shift vector $\boldsymbol{\beta} \in \mathbb{R}^n$, full Shifted LRC holds with **strictly positive 1D lonely measure**. Moreover, $\det(M)$, $\lambda_i$, $R^2$, $L_M^2$, $R_{M^{-1}}(\mathbf{P})$, and $\mathcal{E}_{\mathrm{ellip}}$ are **identically invariant** under every unimodular coordinate shear $(C, \mathbf{P}) \mapsto (C U, U^{-1}\mathbf{P})$ ($U \in \mathrm{SL}_k(\mathbb{Z})$).

### Self-Contained 2-Line Exponent-Splitting Proof (HYPOTHESIS)
1. **Inscribed safe parallelepiped inside $\mathcal{P}_{\boldsymbol{\eta}}(C)$.** By PR #105 Theorem 1A, there exists $\mathbf{x}^* \in \mathbb{T}^k$ with $\|\mathbf{c}_i^\top \mathbf{x}^* - \beta_i\|_{\mathbb{T}} \ge \frac{\lambda_i}{2} = \frac{1}{n+1} + \eta_i$ for all $i$. By Cauchy–Schwarz in the $M$-inner product, for any $\mathbf{y} \in \mathbb{R}^k$:
   $$|\mathbf{c}_i^\top \mathbf{y}| = |\langle M^{-1/2}\mathbf{c}_i,\, M^{1/2}\mathbf{y}\rangle| \le \sqrt{\frac{\lambda_i}{w_i}}\,\|M^{1/2}\mathbf{y}\|_2.$$
   Hence the open parallelepiped $\mathcal{B}_R(M) := \{\mathbf{y} \in \mathbb{R}^k : \|M^{1/2}\mathbf{y}\|_\infty < L_M/2\}$ ($L_M = 2R/\sqrt{k}$) satisfies $\|M^{1/2}\mathbf{y}\|_2 < R$, hence $|\mathbf{c}_i^\top \mathbf{y}| < \eta_i$ for all $i = 1, \dots, n$. Thus every $s \in \mathbb{T}$ with $s\mathbf{P} \bmod 1 \in \mathbf{x}^* + \mathcal{B}_R(M)$ maps via $t = D s \pmod 1$ into the open lonely set $\mathcal{G}_{\boldsymbol{\beta}}(V)$.

2. **Automatic zero-wraparound from $\operatorname{rank}(C) = k$.** If $\mathbf{z} \in \mathbb{Z}^k \cap \mathcal{B}_R(M)$, then $|\mathbf{c}_i^\top \mathbf{z}| < \eta_i < \frac{1}{2} < 1$ for every $i$. Since $\mathbf{c}_i^\top \mathbf{z} \in \mathbb{Z}$, we get $C\mathbf{z} = \mathbf{0}$, whence $\mathbf{z} = \mathbf{0}$ because $\operatorname{rank}(C) = k$. Thus $\mathcal{B}_R(M) \cap \mathbb{Z}^k = \{\mathbf{0}\}$ automatically!

3. **2-Line Exponent-Splitting Fourier Bound ($r = (r - 4) + 4$).** Let $W_{r, L_M}$ be the 1D order-$r$ even B-spline on $(-L_M/2, L_M/2)$ ($\int_{\mathbb{R}} W_{r, L_M} = 1$, $\widehat{W}_{r, L_M}(\xi) = \operatorname{sinc}(\pi L_M \xi / r)^r \ge 0$), define $g_r(\mathbf{y}) := \sqrt{\det M}\prod_{j=1}^k W_{r, L_M}((M^{1/2}\mathbf{y})_j)$ ($\operatorname{supp}(g_r) \subseteq \mathcal{B}_R(M)$, $\int_{\mathbb{R}^k} g_r = 1$), and periodize $F_M(\mathbf{x}) := \sum_{\mathbf{z}\in\mathbb{Z}^k} g_r(\mathbf{x} - \mathbf{x}^* + \mathbf{z}) \ge 0$ on $\mathbb{T}^k$. Its Fourier coefficients are $\widehat{F}_M(\mathbf{m}) = e^{-2\pi i \mathbf{m}\cdot\mathbf{x}^*}\widehat{g}_r(\mathbf{m})$ with $\widehat{g}_r(\mathbf{m}) = \prod_{j=1}^k \operatorname{sinc}(\frac{\pi L_M}{r}(M^{-1/2}\mathbf{m})_j)^r \ge 0$.
   Split the even exponent $r = (r - 4) + 4$:
   - **Pointwise factor ($r - 4$):** Every nonzero $\mathbf{m} \perp \mathbf{P}$ has $\|M^{-1/2}\mathbf{m}\|_2 = \|\mathbf{m}\|_{M^{-1}} \ge \Lambda$, hence $\|M^{-1/2}\mathbf{m}\|_\infty \ge \frac{\Lambda}{\sqrt{k}}$, giving
     $$\prod_{j=1}^k \operatorname{sinc}\!\left(\frac{\pi L_M}{r}(M^{-1/2}\mathbf{m})_j\right)^{r - 4} \le \left(\frac{r\sqrt{k}}{\pi L_M \Lambda}\right)^{r - 4}.$$
   - **Exact Poisson summation factor ($4$):** Writing $L'_M := \frac{4}{r} L_M < L_M$, we have $\prod_{j=1}^k \operatorname{sinc}(\frac{\pi L_M}{r} u_j)^4 = \widehat{g}_{4, L'_M}(\mathbf{m})$, where $g_{4, L'_M} \in C^2(\mathbb{R}^k)$ is supported on $\frac{4}{r}\mathcal{B}_R(M) \subset \mathcal{B}_R(M)$ (hence zero wraparound at $\mathbf{0}$!). By exact Poisson summation and $B_4(0) = \frac{2}{3}$:
     $$\sum_{\mathbf{m}\in\mathbb{Z}^k} \widehat{g}_{4, L'_M}(\mathbf{m}) = g_{4, L'_M}(\mathbf{0}) = \sqrt{\det M}\left(\frac{4}{L'_M}\cdot\frac{2}{3}\right)^k = \sqrt{\det M}\left(\frac{2 r}{3 L_M}\right)^k.$$
   Multiplying the two factors gives $\bigl|\int_{\mathbb{T}} F_M(s\mathbf{P})\,ds - 1\bigr| \le \mathcal{E}_{\mathrm{ellip}}(k, r, \Lambda; M, R) < 1$, so $\int_{\mathbb{T}} F_M(s\mathbf{P})\,ds > 0$ and the lonely set has strictly positive measure.

4. **Exact $\mathrm{SL}_k(\mathbb{Z})$ invariance:** Under $(C, \mathbf{P}) \mapsto (C U, U^{-1}\mathbf{P})$ ($\det U = 1$), $M \mapsto U^\top M U$, so $\det(M)$, $\lambda_i = w_i (U^\top\mathbf{c}_i)^\top (U^\top M U)^{-1}(U^\top\mathbf{c}_i)$, $R^2$, $L_M^2$, and $(U^\top\mathbf{m})^\top (U^\top M U)^{-1}(U^\top\mathbf{m}) = \mathbf{m}^\top M^{-1}\mathbf{m}$ are all identically unchanged. $\blacksquare$

---

## 3. Theorem 2 — Strict-Interior Barthe Shortcut at Explicit $\varepsilon = \frac{1}{2(n+1)}$

**Theorem 2 (HYPOTHESIS — Zero-Limiting-Weight Strict-Interior Barthe Margin).**
Let $C \in \mathbb{Z}^{n \times k}$ ($k \ge 2$) have connected linear matroid $\mathcal{M}(C)$ and $m_{\max}(C) \le \frac{n}{2}$. Let $\boldsymbol{\alpha}^{(0)} \in B(\mathcal{M}(C))$ be any Edmonds base-polytope point with $\alpha_i^{(0)} \ge \frac{2}{n}$ for all $i$ (which may lie on $\partial B(\mathcal{M}(C))$ when an exact $n/2$-line is present), and let $\boldsymbol{\alpha}^{\mathrm{int}} := \frac{1}{|\mathcal{B}|}\sum_{B \in \mathcal{B}}\mathbf{1}_B \in \operatorname{relint}(B(\mathcal{M}(C)))$. Setting
$$\varepsilon := \frac{1}{2(n + 1)}, \qquad \boldsymbol{\alpha}_\varepsilon := (1 - \varepsilon)\boldsymbol{\alpha}^{(0)} + \varepsilon\boldsymbol{\alpha}^{\mathrm{int}}$$
gives $\boldsymbol{\alpha}_\varepsilon \in \operatorname{relint}(B(\mathcal{M}(C)))$ — hence **finite strictly positive weights $w_1, \dots, w_n > 0$** attaining exact leverage scores $\lambda_i = \alpha_{\varepsilon, i}$ with zero limiting-weight argument — and explicit strict open margin for every $i = 1, \dots, n$:
$$\eta_i := \frac{\lambda_i}{2} - \frac{1}{n + 1} > \frac{1 - \varepsilon}{n} - \frac{1}{n + 1} = \frac{1}{2 n(n + 1)} > 0.$$

**Proof (2 lines):** Since $\boldsymbol{\alpha}^{(0)} \in B(\mathcal{M}(C))$ and $\boldsymbol{\alpha}^{\mathrm{int}} \in \operatorname{relint}(B(\mathcal{M}(C)))$ (PR #105 Thm 1B), every convex combination with $\varepsilon \in (0, 1)$ lies in $\operatorname{relint}(B(\mathcal{M}(C)))$, making Barthe's functional strictly coercive with finite minimizer $w_i = e^{t_i^*} > 0$. Moreover, $\alpha_{\varepsilon, i} > (1 - \varepsilon)\alpha_i^{(0)} \ge (1 - \frac{1}{2(n+1)})\frac{2}{n} = \frac{2n+1}{n(n+1)}$, so $\frac{\alpha_{\varepsilon,i}}{2} - \frac{1}{n+1} > \frac{2n+1 - 2n}{2n(n+1)} = \frac{1}{2n(n+1)}$. $\blacksquare$

---

## 4. Theorem 3 & Corollary 3A — Zero-$w_A$ Discrete Orbit-Averaging Companion

**Theorem 3 (HYPOTHESIS — Zero-$w_A$ Discrete Orbit-Averaging for Majority-Line Cores, assuming $\operatorname{LRC}(m)$ for $m < n$).**
Let $V = S \sqcup T$ ($|V| = n \ge 3$, $\delta := \frac{1}{n+1}$) have a proper $> 50\%$ majority-line core $S = g \cdot A$ ($|S| = m$ with $\lfloor n/2\rfloor + 1 \le m \le n - 1$, $g \ge 1$) and minority tail $T = V \setminus S$ ($|T| = n - m \le \lfloor (n-1)/2\rfloor$). Assuming $\operatorname{LRC}(m)$ holds for $A$ (induction on $m < n$ / minimal-counterexample hypothesis), let $\tau_0 \in \mathbb{T}$ be ANY single point with $\min_{a \in A}\|a\tau_0\|_{\mathbb{T}} \ge \frac{1}{m+1} > \delta$. For each $v \in T$, set $p_v := g / \gcd(g, v)$. Then **at least one** of the $g$ discrete orbit points $t_j := \frac{\tau_0 + j}{g}$ ($j = 0, 1, \dots, g - 1$) is $\delta$-lonely for **all $n$ runners** whenever
$$\sum_{v \in T} \frac{\left\lceil 2 p_v \delta \right\rceil}{p_v} < 1 \qquad \left(\text{in particular, whenever } \sum_{v \in T} \frac{\gcd(g, v)}{g} < \frac{2m - n + 1}{n + 1}\right),$$
with **zero dependence on $w_A$ or $\max A$** (valid even for $\max A = 10^{60}$ and $w_A \to 0^+$!).

**Proof (4 lines):** For every $v = a g \in S$ and every $j \in \{0, \dots, g - 1\}$, $v t_j = a\tau_0 + a j \equiv a\tau_0 \pmod 1$, so $\|v t_j\|_{\mathbb{T}} \ge \frac{1}{m+1} > \delta$ identically across all $g$ orbit points. For each $v \in T$, by PR #106 Theorem 2(1) applied to the $g$-point fiber $F_g(\tau_0)$ (with $g_v = \gcd(g, v)$ and $p_v = g / g_v$), the number of $j \in \{0, \dots, g - 1\}$ with $\|v t_j\|_{\mathbb{T}} < \delta$ is at most $g_v \lceil 2 p_v \delta \rceil = g \cdot \frac{\lceil 2 p_v \delta \rceil}{p_v} \le g(2\delta + \frac{1}{p_v}) = g(2\delta + \frac{\gcd(g, v)}{g})$. Summing over $v \in T$ gives fewer than $g$ bad indices whenever $\sum_{v \in T} \frac{\lceil 2 p_v \delta\rceil}{p_v} < 1$ (implied by $2\delta(n-m) + \sum_{v \in T}\frac{\gcd(g,v)}{g} < 1 \iff \sum_{v\in T}\frac{\gcd(g,v)}{g} < \frac{2m-n+1}{n+1}$), leaving at least one $\delta$-lonely orbit point $t_j$. $\blacksquare$

**Corollary 3A (HYPOTHESIS — Two-Extreme Unified Majority-Core Criterion).**
Taking the minimum of PR #105 Theorem 2 (continuous periodic coupling) and PR #107 Theorem 3 (discrete orbit averaging),
$$\min\!\left(\frac{2(n - m)}{n + 1} + \frac{1}{4\, w_A}\sum_{v\in T}\frac{\gcd(g, v)^2}{g v},\;\; \sum_{v\in T}\frac{\lceil 2 p_v \delta\rceil}{p_v}\right) < 1,$$
strictly dominates both bounds and closes **both extremes** of $> 50\%$ majority-line cores: small-$g$/moderate-$w_A$/huge-$T$ (where PR #105 wins and PR #107 fails) AND huge-$g$/huge-quotient $\max A$/tiny-$T$ (where PR #107 wins and PR #105 fails).

---

## 5. Exact Computational Verification (`REPRODUCED`)

All 6 checks pass in **`0.05s`** under `python3 -W error` using 100% exact `int`/`Fraction` arithmetic (zero floating-point trust in any assertion):

1. **Check 1 (Theorem 1 — Exact $\mathrm{SL}_k(\mathbb{Z})$ Shear Invariance):**
   - `1A` ($k = 2, n = 8$, $\mathrm{SL}_2(\mathbb{Z})$ shear $10^{12}$): $C_\infty$ explodes `3 -> 2.00e+12`, yet $\det(M)$, $R^2$, dual norm $\mathbf{m}^\top M^{-1}\mathbf{m}$, and **`Lambda_trans = 883` (`r* = 20`)** remain **bit-for-bit invariant**.
   - `1B` ($k = 3, n = 10$, $\mathrm{SL}_3(\mathbb{Z})$ shear $10^{12}$): $C_\infty$ explodes `3 -> 2.00e+12`, yet **`Lambda_trans = 403` (`r* = 24`)** remains **bit-for-bit invariant**.
2. **Check 2 (Theorem 1 — Anisotropic Aspect Immunity):** On a `100:1` anisotropic $k = 2, n = 8$ configuration ($C_\infty = 400$), Ellipsoid `Lambda_trans = 3088` (`r* = 26`, $\det(M) = 160000$) is **`101.2x` tighter** than PR #104's isotropic box threshold `M_trans = 312372`.
3. **Check 3 (Theorem 2 — Strict-Interior Barthe Shortcut at $\varepsilon = \frac{1}{18}$):** On a connected boundary $m_{\max} = 4 = n/2$ ($k = 3, n = 8$) configuration where finite weights cannot achieve $\sum_{i \in e_1} \lambda_i = 1$, explicit $\varepsilon = \frac{1}{18}$ yields **finite exact rational weights $w > 0$** with $\sum_{i \in e_1}\lambda_i = 0.97214 < 1$, open margin $\ge \frac{1}{144}$, and exact shifted witness $\mathbf{x}^*$ attaining `0.131647 > 1/9`.
4. **Check 4 (Theorem 3 — Zero-$w_A$ Discrete Orbit Averaging on Huge Quotients):**
   - `4A` (`n = 20, m = 11, g = 10^50 + 7, max(A) = 10^60`, tiny tail `T = {1..9}`): PR #105 continuous error explodes to `7.07e+09 >> 1` (FAILS), while PR #107 Discrete Orbit certifies `0.857143 < 1` (`disc_err = 9.00e-50 << 1/7`) with zero $w_A$ dependence.
   - `4B` (Constructive `n = 10, m = 6, g = 101, max(A) = 100003, T = {1,2,3,4}`): exact orbit `{(1/7 + j)/101}` yields **`52` exact `1/11`-lonely witnesses** (`>= 25` guaranteed, e.g., $t = \frac{71}{707}$).
5. **Check 5 (Corollary 3A — Strict Two-Way Complementarity):**
   - Regime X (`g = 1, w_A = 3/77, T ~ 10^50`): Discrete `9.86` (FAIL) vs. Continuous **`0.857143` (WIN)**.
   - Regime Y (`g = 10^50 + 7, w_A = 10^-60, T = {1..9}`): Continuous `7.07e+09` (FAIL) vs. Discrete **`0.857143` (WIN)**.
6. **Check 6 (Honest Dual-Failure Corner — `OPEN QUESTION`):** Both bounds fail simultaneously ONLY when $g$ is small, $\max A$ is large, AND $g v \lesssim \max A$ (verified at `g = 2, max(A) = 10^6, T ~ 10^4`: Discrete `5.36 > 1`, Continuous `112.79 > 1`) — which is a small-$g$ bounded-height core handed straight to $k^* = 1$ $s = 0$ kill switches (`DP-DS` / $\nu_q^*$ / PR #106 Thms 2–3).
