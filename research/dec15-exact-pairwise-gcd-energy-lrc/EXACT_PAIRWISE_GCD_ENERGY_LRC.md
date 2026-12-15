# Exact Pairwise Dilation Identity, Universal Active GCD-Product Energy Theorem, $O(n^2)$ Certification Past $\frac{1}{2n}$, and Exact Face-2 Inverse Dichotomy

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to the stationary reference runner $0$. Covering density $\alpha = 2 n \delta_0$, so the classical union-bound barrier is $\alpha = 1$ ($\delta_0 = \frac{1}{2n}$) and full LRC is $\delta_0 = \frac{1}{n + 1}$ ($\alpha = \frac{2n}{n+1} \uparrow 2$).  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3 & Prop. 4.4 ($\mathrm{ML}(V) > \frac{1+c}{2n}$); Green & Walker (`arXiv:2405.12131`); Gál (1949) & Aistleitner–Berkes–Seip (2015) GCD-sum bounds | `LITERATURE` | Snapshot 2026-12-15. |
| **Theorem 1:** Exact Closed-Form Pairwise Overlap Identity $\mathbb{E}[X_u(\delta)X_w(\delta)] = \frac{2\delta}{w} + 4\delta^2 - \frac{\Delta(u,w;\delta)}{uw}$, dual form $\Delta = 2\delta u + (\alpha-\beta)(1-\alpha-\beta) \in (0, 4\delta u)$, sharp infinitesimal bound $K < \frac{k}{k-1}\cdot 4\delta_0^2$, universal ceiling $4 s^2 \delta_0^2$, and Master Pairwise GCD-Product Bound | `HYPOTHESIS` | Elementary algebraic proof candidate awaiting independent review; verified on 2,408 + 3,528 tuples and independent circle sweeps (`REPRODUCED`). |
| **Theorem 2:** Master Active GCD-Product Energy Theorem & Unconditional Corollaries (all large prime sets $P_n$, small-reciprocal-sum coprime sets, divisibility-tolerant lacunary sets $\lambda \ge 38$) | `HYPOTHESIS` | Proof candidate awaiting independent review; certifies 9/9 large-$n$ / huge-speed families past $\frac{1}{2n}$ via the pure 8-line analytic bound (`REPRODUCED`). |
| **Theorem 3:** Quantitative Face-2 Inverse Dichotomy (failure of Theorem 2 at $\alpha \in (1, \sqrt{2})$ forces $> \frac{c(\alpha, s)}{4 s^2 \alpha^2} n^2$ active pairs with $\frac{v_i v_j}{\gcd(v_i, v_j)^2} \le R n^2$) | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across Wills $n = 30$, 3-smooth, 5-smooth, and 2-cluster sets (`REPRODUCED`). |
| **Theorem 4:** Exact $O(n^2)$ Arbitrary-Magnitude Pure-`Fraction` Certification Past $\frac{1}{2n}$ (up to $\alpha = 1.35$, speeds $> 10^{49}$) | `REPRODUCED` | Certified 11/11 diverse families + independent circle-sweep countercheck, `-W error`. |

---

## 1. Motivation: Turning the Type-II / Type-I Dichotomy Into Explicit Elementary Algebra

In Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026), the first constant relative improvement $\mathrm{ML}(V) > \frac{1 + c}{2n}$ was established by separating Type-I (large-GCD rational boxes) from Type-II (quadratic dilation spillover).

This note strips the entire quadratic dilation-spillover functional down to **one exact 5-line elementary identity** — requiring **zero Fourier analysis, zero big-$O$ constants, and zero dependence on $\max(V)$** — and derives:
1. An **exact closed-form arithmetic defect** $\Delta(u, w; \delta) = 2\delta u + (\alpha - \beta)(1 - \alpha - \beta) \in (0, 4\delta u)$ whose $2\delta u$ linear term cancels identically in $s\,\Delta_1 - \Delta_s$, leaving a **purely bounded error** $|s\Delta_1 - \Delta_s| \le \frac{s+1}{4}$;
2. A **universal Active GCD-Product Energy Theorem** tying $\mathrm{ML}(V) > \frac{\alpha}{2n}$ ($\alpha \in (1, \sqrt{2})$) directly to the classical Dyer–Harman / Gál GCD sum $\sum \frac{\gcd(v_i, v_j)^2}{v_i v_j}$ restricted to the active shell $u_{ij} + w_{ij} \ge \frac{1}{s\delta_0}$;
3. An **explicit quantitative Face-2 Inverse Dichotomy**: whenever this 8-line bound fails at $\alpha = 1.20, s = \frac{5}{4}$, $V$ is forced to contain $> \frac{n^2}{360}$ active pairs with reduced product $\frac{v_i v_j}{\gcd(v_i, v_j)^2} \le \frac{45}{2} n^2$;
4. An **$O(n^2)$ exact pure-`Fraction` certifier** completely independent of $\max(V)$, certifying strict positive measure $g_V(\frac{\alpha}{2n}) > 0$ up to $\alpha = 1.35$ on sets with speeds exceeding $10^{49}$.

---

## 2. Theorem 1: Exact Closed-Form Pairwise Overlap & Dilation Identity

Let $v_i < v_j$ be positive integers, $g = \gcd(v_i, v_j)$, $u = v_i / g < w = v_j / g$ ($\gcd(u, w) = 1$), and $\delta \in (0, \frac{1}{2})$ with $\frac{\delta}{u} + \frac{\delta}{w} \le \frac{1}{2}$. Write $x := \delta u$, $y := \delta w$, and
$$A := \lfloor y - x \rfloor, \qquad B := \lfloor y + x \rfloor, \qquad \alpha := (y - x) - A \in [0, 1), \qquad \beta := (y + x) - B \in [0, 1).$$

### Theorem 1 (Exact Pairwise Overlap & Arithmetic Defect Identity)
1. **Exact Pairwise Overlap:**
   $$\mathbb{E}\big[X_{v_i}(\delta)\,X_{v_j}(\delta)\big] \;=\; \frac{2\delta}{w} \;+\; 4\delta^2 \;-\; \frac{\Delta(u, w;\; \delta)}{u w},$$
   where the **arithmetic defect** $\Delta$ satisfies the dual closed forms
   $$\Delta(u, w;\; \delta) \;=\; (B - A) + \beta^2 - \alpha^2 \;=\; 2\delta u \;+\; h(\alpha, \beta), \qquad h(\alpha, \beta) := (\alpha - \beta)(1 - \alpha - \beta).$$
2. **Exact Range of $\Delta$ and $h$:** For every $0 < x < y$,
   $$-\frac{1}{4} \;\le\; h(\alpha, \beta) \;\le\; +\frac{1}{4} \qquad \text{and} \qquad 0 \;<\; \Delta(u, w;\; \delta) \;<\; 4\delta u.$$
3. **Exact $O(1)$ Infinitesimal Pairwise Kernel & Sharp Small-GCD Bound:**
   $$K(v_i, v_j;\; \delta_0) \;:=\; \left.\frac{d}{ds}\right|_{s=1^+}\!\left(\frac{\mathbb{E}[X_{v_i}(s\delta_0) X_{v_j}(s\delta_0)]}{s}\right) \;=\; \frac{(B - A)(B + A + 1)}{u w}.$$
   Whenever $u \ge \frac{k}{2\delta_0}$ for an integer $k \ge 2$, $K(v_i, v_j; \delta_0) < \frac{k}{k - 1}\cdot 4\delta_0^2$.
4. **Exact Cancellation of the Nested Core & Master Finite-$s$ Pairwise Bound:** For any $s > 1$ with $s\delta_0(\frac{1}{u} + \frac{1}{w}) \le \frac{1}{2}$,
   $$\mathbb{E}\big[X_{v_i}(s\delta_0) X_{v_j}(s\delta_0)\big] - s\,\mathbb{E}\big[X_{v_i}(\delta_0) X_{v_j}(\delta_0)\big] \;=\; 4 s(s - 1)\delta_0^2 \;+\; \frac{s\,\Delta_1 - \Delta_s}{u w}.$$
   - If $u + w < \frac{1}{s\delta_0}$, this difference is identically **$0$**.
   - Universally (zero conditions on $(u, w)$): it is strictly $< 4 s^2 \delta_0^2$ (sharp; dividing by $s - 1$ gives the universal ceiling $\frac{4 s^2}{s - 1}\delta_0^2$, minimized at $s = 2$ with exact constant $16$).
   - **Master Pairwise GCD-Product Bound:**
     $$\mathbb{E}\big[X_{v_i}(s\delta_0) X_{v_j}(s\delta_0)\big] - s\,\mathbb{E}\big[X_{v_i}(\delta_0) X_{v_j}(\delta_0)\big] \;\le\; 4 s(s - 1)\delta_0^2 \;+\; \min\!\left(\frac{s + 1}{4\,u w},\;\; \frac{4 s \delta_0}{w}\right).$$

**Proof.**
1. By scale invariance on $\mathbb{T}$, $\mathbb{E}[X_{v_i}(\delta) X_{v_j}(\delta)] = \mathbb{E}[X_u(\delta) X_w(\delta)]$. Since $\gcd(u, w) = 1$, the center separations $\frac{b}{w} - \frac{a}{u} \pmod 1$ hit every $\frac{m}{uw}$ ($m \in \mathbb{Z}/uw\mathbb{Z}$) exactly once. With $r_1 = \delta/u > r_2 = \delta/w$ and $r_1 + r_2 \le \frac{1}{2}$, $m = 0$ contributes $2 r_2$, each $1 \le |m| \le A$ is nested (contributing $2 r_2$), and each $A + 1 \le |m| \le B$ contributes $r_1 + r_2 - \frac{|m|}{uw}$. Summing gives
   $$u w\!\left(\mathbb{E}[X_u(\delta)X_w(\delta)] - \frac{2\delta}{w}\right) = 4 A x + 2(B - A)(x + y) - (B - A)(B + A + 1).$$
   Substituting $x + y = B + \beta$ and $2x = (B - A) + (\beta - \alpha)$ yields $B^2 - A^2 + 2B\beta - 2A\alpha - (B - A)$. Subtracting from $4xy = (B + \beta)^2 - (A + \alpha)^2$ gives $\Delta = (B - A) + \beta^2 - \alpha^2$. Since $B - A = 2x + \alpha - \beta$, factoring $\alpha^2 - \beta^2 = (\alpha - \beta)(\alpha + \beta)$ gives $\Delta = 2x + (\alpha - \beta)(1 - \alpha - \beta)$.
2. On $[0, 1]^2$, setting $t = \alpha + \beta \in [0, 2]$ and $d = \alpha - \beta \in [-\min(t, 2-t), \min(t, 2-t)]$, we have $|h(\alpha, \beta)| = |d|\,|1 - t| \le \min(t, 2-t)|1 - t| \le \frac{1}{4}$ (achieved at $(\frac{1}{2}, 0)$ and $(1, \frac{1}{2})$). For $\Delta > 0$: if $B \ge A + 1$, $\Delta \ge 1 - \alpha^2 > 0$; if $B = A$, then $0 \le \alpha < \beta < 1$ so $\Delta = \beta^2 - \alpha^2 > 0$. For $\Delta < 4x$: let $p = B - A \ge 0$. If $p = 0$, $\Delta = 2x(\alpha + \beta) < 4x$. If $p = 1$, $\alpha = 1 - 2x + \beta \ge 1 - 2x$, so $\Delta = 1 - (1 - 2x)(\alpha + \beta) \le 1 - (1 - 2x)^2 = 4x - 4x^2 < 4x$ (for $x \le \frac{1}{2}$; for $x > \frac{1}{2}$, $\Delta = 1 + \beta^2 - \alpha^2 < 2 < 4x$). If $p \ge 2$, then $2x = p + \beta - \alpha > p - 1 \ge 1$, so $4x > 2x + \frac{1}{4} \ge 2x + h(\alpha, \beta) = \Delta$ whenever $x \ge \frac{1}{8}$ (which holds since $2x > 1 \implies x > \frac{1}{2}$).
3. Differentiating each overlap $\ell(d; s\delta_0)/s$ at $s = 1^+$ gives $0$ on nested ($|m| \le A$) and disjoint ($|m| > B$) pairs, and $+\frac{|m|}{uw}$ on each $A + 1 \le |m| \le B$, summing to $\frac{(B-A)(B+A+1)}{uw}$. Writing $p = B - A$ and $q = B + A + 1 \ge p + 1$, minimizing $(2x)(2y) = (p + \beta - \alpha)(q - 1 + \beta + \alpha)$ over $\alpha, \beta \in [0, 1)$ sends $\beta \downarrow 0$, leaving the concave quadratic $(p - \alpha)(q - 1 + \alpha) > \min(p(q-1), (p-1)q) = (p - 1)q$, so $K / (4\delta_0^2) = \frac{pq}{4xy} < \frac{p}{p-1} \le \frac{k}{k-1}$ whenever $p \ge \lfloor 2x \rfloor \ge k \ge 2$.
4. Subtracting $s$ times (1) at $\delta_0$ from (1) at $s\delta_0$ cancels $\frac{2s\delta_0}{w}$ identically. Since $\mathbb{E}[X_u(\delta_0) X_w(\delta_0)] \ge \frac{2\delta_0}{w}$ and $\Delta_s > 0$, the difference is $< 4 s^2 \delta_0^2$. Finally, $s\Delta_1 - \Delta_s = s h(\alpha_1, \beta_1) - h(\alpha_s, \beta_s) \le \frac{s+1}{4}$ (by $2s\delta_0 u$ cancellation!) AND $s\Delta_1 - \Delta_s < s\Delta_1 < 4 s \delta_0 u$, so dividing by $u w$ yields $\min(\frac{s+1}{4uw}, \frac{4s\delta_0}{w})$. If $u + w < \frac{1}{s\delta_0}$, then $A_1 = B_1 = A_s = B_s = 0$, so both overlaps equal $\frac{2\delta}{w}$ and their difference is $0$. $\square$

*(Remark: Setting $V = \{1, \dots, n\}$ and $\delta_0 = \frac{1}{n+1}$ in Theorem 1(3), our companion result $\mathcal{D}_2'(\{1, \dots, n\}; \frac{1}{n+1}) \equiv 0$ immediately recovers the classical Farey neighbor identity $\sum_{1 \le i < j \le n,\,\gcd(i,j)=1,\, i+j \ge n+1} \frac{2}{ij} = 1$.)*

---

## 3. Theorem 2: Master Active GCD-Product Energy Theorem & Unconditional Corollaries

Summing Theorem 1(4) over all $\binom{n}{2}$ pairs inside finite-$s$ quadratic dilation spillover $s\,g_V(\delta_0) - g_V(s\delta_0) \ge (s - 1) - \sum_{i < j}(\mathbb{E}[X_i(s\delta_0)X_j(s\delta_0)] - s\,\mathbb{E}[X_i(\delta_0)X_j(\delta_0)])$ yields:

### Theorem 2 (Master Active GCD-Product Energy Theorem)
For **every** speed set $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, every $\delta_0 \in (0, \frac{1}{2})$, and every $s > 1$ with $s\delta_0 < \frac{1}{2}$ (note that $s\delta_0(\frac{1}{u} + \frac{1}{w}) \le \frac{3}{2}s\delta_0 \le \frac{1}{2}$ holds for all $1 \le u < w$ whenever $s\delta_0 \le \frac{1}{3}$):
$$s\, g_V(\delta_0) - g_V(s\delta_0) \;\ge\; (s - 1)\Big(1 - 2 s n(n - 1)\delta_0^2\Big) \;-\; \mathcal{E}_{\mathrm{gcd}}(V;\; \delta_0, s),$$
where
$$\mathcal{E}_{\mathrm{gcd}}(V;\; \delta_0, s) \;:=\; \sum_{\substack{1 \le i < j \le n \\ u_{ij} + w_{ij} \ge \frac{1}{s\delta_0}}} \min\!\left(\frac{s + 1}{4\,u_{ij}\,w_{ij}},\;\; \frac{4 s \delta_0}{w_{ij}}\right), \qquad u_{ij} = \frac{\min(v_i, v_j)}{\gcd(v_i, v_j)},\; w_{ij} = \frac{\max(v_i, v_j)}{\gcd(v_i, v_j)}.$$
In particular, at $\delta_0 = \frac{\alpha}{2n}$ with $\alpha \in (1, \sqrt{2})$ and $s \in (1, \frac{2}{\alpha^2})$,
$$\mathcal{E}_{\mathrm{gcd}}(V;\; \delta_0, s) \;<\; (s - 1)\!\left(1 - \frac{s}{2}\alpha^2\right) \quad \Longrightarrow \quad g_V\!\left(\frac{\alpha}{2n}\right) \;>\; 0 \quad \Longrightarrow \quad \mathrm{ML}(V) \;>\; \frac{\alpha}{2n}.$$

### Immediate Unconditional Corollaries
- **Corollary 2.1 (All Large Prime Sets $P_n = \{p_1, \dots, p_n\}$):** Every active pair satisfies $p_j \ge \frac{1}{2s\delta_0} = \frac{n}{s\alpha}$, so by Mertens's theorem $\sum_{i < j,\, p_i + p_j \ge \frac{2n}{s\alpha}} \frac{1}{p_i p_j} \le (\sum_{i=1}^n \frac{1}{p_i})(\sum_{p_j \ge \frac{n}{s\alpha}} \frac{1}{p_j}) = O(\frac{\log\log n}{\log n}) \to 0$. Thus for every $\varepsilon > 0$ and all sufficiently large $n$, $\mathrm{ML}(P_n) > \frac{\sqrt{2} - \varepsilon}{2n}$.
- **Corollary 2.2 (Small-Reciprocal-Sum Coprime Sets):** For any pairwise coprime $V$ with $\sum_{v \in V} \frac{1}{v} \le \eta$, $\mathcal{E}_{\mathrm{gcd}} \le \frac{s+1}{8}\eta^2$, certifying $\mathrm{ML}(V) > \frac{\sqrt{2} - O(\eta^{2/3})}{2n}$.
- **Corollary 2.3 (Divisibility-Tolerant Lacunary Bound):** For *any* lacunary set $v_{j+1}/v_j \ge \lambda$ (even when $v_i \mid v_j$ for every pair, e.g. $\{1, \lambda, \lambda^2, \dots\}$!), $\frac{1}{w_{ij}} \le \frac{v_i}{v_j} \le \lambda^{-(j-i)}$, so $\mathcal{E}_{\mathrm{gcd}} \le \frac{4 s \delta_0 n}{\lambda - 1} = \frac{2 s \alpha}{\lambda - 1}$. Setting $\alpha = \frac{21}{20} = 1.05$ and $s = \frac{3}{2}$, every $\lambda \ge 38$ satisfies $\frac{2 s \alpha}{\lambda - 1} < (s - 1)(1 - \frac{s}{2}\alpha^2)$, proving $\mathrm{ML}(V) > \frac{1.05}{2n}$ for **every $n \ge 2$**.

---

## 4. Theorem 3: Quantitative Face-2 Inverse Dichotomy

### Theorem 3 (Forced $\Omega(n^2)$ Low-Reduced-Product Core)
Fix $\alpha \in (1, \sqrt{2})$ and $s \in (1, \frac{2}{\alpha^2})$, and set
$$c(\alpha, s) \;:=\; (s - 1)\!\left(1 - \frac{s}{2}\alpha^2\right) > 0, \qquad R(\alpha, s) \;:=\; \frac{s + 1}{4\,c(\alpha, s)}.$$
If $V = \{v_1, \dots, v_n\}$ fails Theorem 2 at $\delta_0 = \frac{\alpha}{2n}$ (so $\mathcal{E}_{\mathrm{gcd}}(V; \delta_0, s) \ge c(\alpha, s)$), then:
1. All active pairs with $u_{ij} w_{ij} > R n^2$ contribute strictly less than $\frac{c(\alpha, s)}{2}$ to $\mathcal{E}_{\mathrm{gcd}}$;
2. The active core $\mathcal{C}(V) := \{(i, j) : u_{ij} + w_{ij} \ge \frac{2n}{s\alpha} \text{ and } u_{ij} w_{ij} \le R n^2\}$ carries energy $> \frac{c(\alpha, s)}{2}$;
3. Since every active pair satisfies $2 w_{ij} > u_{ij} + w_{ij} \ge \frac{1}{s\delta_0}$, each summand is $\le \frac{4 s \delta_0}{w_{ij}} < 8 s^2 \delta_0^2 = \frac{2 s^2 \alpha^2}{n^2}$, forcing
   $$\#\left\{(i, j) \;:\; \frac{v_i v_j}{\gcd(v_i, v_j)^2} \le R n^2 \;\;\text{and}\;\; \frac{v_i + v_j}{\gcd(v_i, v_j)} \ge \frac{2n}{s\alpha}\right\} \;>\; \frac{c(\alpha, s)}{4 s^2 \alpha^2}\,n^2.$$

*(Explicit benchmark at $\alpha = 1.20, s = \frac{5}{4}$: $c = \frac{1}{40}$, $R = \frac{45}{2} = 22.5$, forcing $> \frac{n^2}{360}$ active pairs with $\frac{v_i v_j}{\gcd(v_i, v_j)^2} \le 22.5\,n^2$.)*

---

## 5. Exact Rational Verification & Honest Scope Boundary (`REPRODUCED`)

Running `python3 -W error research/dec15-exact-pairwise-gcd-energy-lrc/check_exact_pairwise_gcd_energy_lrc.py` passes **all 6 pure-`Fraction` checks in `8.62s`** (zero floating-point trust):
- **Check 1:** Exact pairwise identity and $0 < \Delta < 4\delta u$, $|h| \le \frac{1}{4}$ verified across 2,408 coprime pairs; $O(n^2)$ $K(u, w)$ matches independent circle sweep on 6 diverse sets; Farey identity verified on Wills $n = 2..15$.
- **Check 2:** Sharp infinitesimal bound $K < \frac{k}{k-1}\cdot 4\delta_0^2$ ($k = 2, 3, 4, 5, 10$), universal $4 s^2 \delta_0^2$ ceiling, and Master Pairwise GCD-Product Bound verified across 3,528 tuples.
- **Check 3 (Pure 8-Line Analytic Certificate):** Certifies **9/9** large-$n$ / huge-speed families strictly past $\frac{1}{2n}$ via the pure analytic bound alone (`Primes >= 101`, `Squares`, `Cubes`, `4th powers`, `Powers of 2`, `Powers of 3`, `Powers of 10` up to $10^{49}$, `Fibonacci`, and `25^k` up to $> 10^{68}$), plus Corollary 2.3 ($\lambda \ge 38$).
- **Check 4 (Exact $O(n^2)$ Finite-$s$ $\mathcal{D}_2$):** Certifies **11/11** diverse large-$n$ families past $\frac{1}{2n}$ up to $\alpha = 1.35$ (`First 50/100/300 primes`, `Primes >= 101`, `Squares`, `Cubes`, `4th powers`, `Powers of 2/3/10`, `Fibonacci`) + independent circle-sweep countercheck on the first 12 primes.
- **Check 5 (Theorem 3 Inverse):** Verified exact energy split (`E_tail < 0.0125 < E_core`) and forced $> n^2/360$ active low-product pairs on `Wills n=30`, `3-smooth M=256`, `5-smooth M=120`, and `2-cluster {1..10}U{101..110}`.
- **Check 6 (Honest Scope Boundary):** Confirms the strict quadratic ceiling $\alpha < \sqrt{2} \approx 1.4142$ (at $\alpha = 1.50$, even `Powers of 100 (n=50)` has exact $\mathcal{D}_2 < 0$ for all tested $s \in [1.01, 1.50]$).

---

## 6. What Remains Open

1. **Closing the Type-I Half of Theorem 3:** Proving that $\Omega(n^2)$ pairs with $\frac{v_i v_j}{\gcd(v_i, v_j)^2} \le R n^2$ always yields an explicit rational box (via Green–Walker / Hu–Jing Type-I peeling) with an explicit constant would turn Theorems 2–3 into a completely elementary proof of $\mathrm{ML}(V) > \frac{1 + c_{\mathrm{explicit}}}{2n}$ for all $V$.
2. **Lifting the Exact Closed-Form Defect to 3- and 4-Body ($\mathcal{D}_4$ / $\mathcal{D}_6$):** Crossing $\alpha = \sqrt{2}$ toward full LRC $\alpha = 2$ requires combining this exact pairwise decomposition with higher-order 3-/4-body spillover (PRs #41–#42).
3. **Independent Review:** Theorems 1–3 are `HYPOTHESIS` proof candidates awaiting independent human review.
