# $s$-Averaged Dilation Spillover ($\overline{\mathcal{D}}_2$), Zero-Zone Credit vs. Red-Zone Excess, Algebraic Zero-Zone Coupling Inequality, and the Divisibility $K_{r, s}$-Free Obstruction

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to the stationary reference runner $0$. Covering density $\alpha = 2 n \delta_0$, so $\alpha = 1$ is the classical $\frac{1}{2n}$ barrier and $\alpha = \frac{2n}{n+1} \uparrow 2$ is full LRC.  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3 & Prop. 4.4 ($\mathrm{ML}(V) > \frac{1+c}{2n}$); Green & Walker (`arXiv:2405.12131`) | `LITERATURE` | Snapshot 2026-12-15. |
| **Theorem 1:** Exact $O(1)$ pure-`Fraction` $s$-averaged pairwise kernel $K_{\mathrm{bar}}(x, y; S)$, analytic tail bound $\le \frac{4(2S+1)}{3} + \frac{S+3}{4(S-1)xy}$, global 1-line bound $< \frac{8(S^2+S+1)}{3(S-1)}$, Zero-Zone vanishing, and exact ridge law $K_{\mathrm{bar}}(x, 1-x; S) = \frac{2}{x(1-x)}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified against direct critical-breakpoint integration & 792 rational triples (`REPRODUCED`). |
| **Theorem 2:** Zero-Zone Credit vs. Red-Zone Excess Decomposition $\overline{\mathcal{D}}_2 \ge (1 - \frac{2S+1}{6}\alpha^2) + \frac{2S+1}{6}\alpha^2 p_{\mathrm{zero}} - \mathcal{E}_{\mathrm{red}}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; certifies 10/10 diverse families past $\frac{1}{2n}$ at $\alpha = 1.05$ (`REPRODUCED`). |
| **Theorem 3:** 100% Algebraic Zero-Zone Coupling Inequality at $S = 2, \alpha = \frac{21}{20}$ ($\overline{\mathcal{D}}_2 \le 0 \implies p_{\mathrm{red}} > \frac{65}{2581} + \frac{1405}{2581} p_{\mathrm{zero}}$) & 1-Line Unconditional Corollary ($p_{\mathrm{zero}} \ge \frac{1258}{1993} \implies \mathrm{ML}(V) > \frac{1.05}{2n}$) | `HYPOTHESIS` | Proof candidate awaiting independent review; exact rational constants verified (`REPRODUCED`). |
| **Theorem 4:** Divisibility Red-Zone $K_{r, s}$-Free Obstruction Theorem (3-line $\operatorname{lcm}(A)$ proof) & Absence of Active Length-2 Divisibility Paths | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across dense divisor, smooth, Wills, and power sets (`REPRODUCED`). |
| **Frontier Conjecture ($\overline{\mathcal{D}}_2$-Positivity):** Does $\inf_{n, V} \overline{\mathcal{D}}_2(V; \frac{1+c}{2n}; S) > 0$ hold for some explicit $c > 0$ (e.g. $c = 0.05, S = \frac{3}{2}$ or $2$)? | `OPEN QUESTION` / `HYPOTHESIS` | 0 counterexamples across all tested families, smooth/divisor sets, 200 random sets, 1,600 Red-Zone packings, and adversarial hill-climbing at $\alpha = 1.05$; explicit counterexample at $\alpha = 1.15, S = \frac{3}{2}$ documented in Check 6 (`REPRODUCED`). |

---

## 1. Motivation: Why Zero-Zone Credit Eliminates Every Structured Failure at $\alpha = 1.05$

In our companion study on the Exact Pairwise Dilation Identity (PR #44), every structured set with dense common divisors (`Wills`, `3/5/7-smooth`, `divisors of 7560`, `2-cluster`) failed the pure analytic GCD-product energy bound at $\alpha = 1.20$ — **yet paradoxically, exact $\mathcal{D}_2$ was massively positive on every single one of them!**

The reason is **Zero-Zone Compensation**:
- Any pair $(v_i, v_j)$ with reduced sum $u_{ij} + w_{ij} \le \frac{1}{S\delta_0}$ has **zero** dilation spillover across the entire interval $s \in [1, S]$ — saving the full dissociated cost $\frac{4(2S+1)}{3}\delta_0^2$ per pair!
- Whenever a speed set $V$ uses large GCDs to pack pairs into the narrow **Red Zone** where $K_{\mathrm{bar}}(x_{ij}, y_{ij}; S)$ exceeds the dissociated value $\frac{4(2S+1)}{3}$, those same GCDs typically push $65\%$–$83\%$ of all pairs into the **Zero Zone** — overwhelming the Red-Zone excess by $7\times$ to $100\times$!

Integrating $\mathcal{D}_2(V; \delta_0; s)$ over $s \in [1, S]$ turns this observation into an exact, $O(1)$-per-pair pure-`Fraction` theory and yields a **100% algebraically proved Zero-Zone Coupling Inequality** that simultaneously rules out both dense structured sets ($p_{\mathrm{zero}} \ge \frac{1258}{1993} \approx 63.1\%$) and dissociated large-prime sets ($p_{\mathrm{red}} < \frac{65}{2581} \approx 2.5\%$).

---

## 2. Theorem 1: Exact $O(1)$ $s$-Averaged Kernel $K_{\mathrm{bar}}(x, y; S)$ & Analytic Bounds

For $0 < \delta_0 < S\delta_0 \le \frac{1}{3}$, integrating $s\,g_V(\delta_0) - g_V(s\delta_0) \ge \mathcal{D}_2(V; \delta_0; s)$ over $s \in [1, S]$ and dividing by $\int_1^S (s - 1)\,ds = \frac{(S - 1)^2}{2}$ gives:
$$\frac{S + 1}{S - 1}\,g_V(\delta_0) \;\ge\; \frac{S + 1}{S - 1}\,g_V(\delta_0) - \frac{2}{(S - 1)^2}\int_1^S g_V(s\delta_0)\,ds \;\ge\; \overline{\mathcal{D}}_2(V;\; \delta_0;\; S) \;:=\; 1 - \delta_0^2 \sum_{1 \le i < j \le n} K_{\mathrm{bar}}\!\left(\delta_0 u_{ij},\; \delta_0 w_{ij};\; S\right),$$
where for $0 < x < y$ ($x = \delta_0 u, y = \delta_0 w$):
$$K_{\mathrm{bar}}(x, y;\; S) \;:=\; \frac{2}{(S - 1)^2\,\delta_0^2}\int_1^S \Big(\mathbb{E}[X_u(s\delta_0) X_w(s\delta_0)] - s\,\mathbb{E}[X_u(\delta_0) X_w(\delta_0)]\Big)\,ds.$$

### Theorem 1 (Exact $O(1)$ Structure & Universal Bounds for $K_{\mathrm{bar}}$)
For every $S > 1$ and every $0 < x < y$:
1. **Exact $O(1)$ Pure-`Fraction` Evaluation:** Writing $\ell_m(s) := \min(2 s x,\; (s(x + y) - m)_+)$, every integer $m \le A_1 := \lfloor y - x \rfloor$ satisfies $\ell_m(s) - s\ell_m(1) \equiv 0$. On the remaining range $m \in [A_1 + 1, B_S]$ ($B_S := \lfloor S(x + y) \rfloor$), splitting at the at most two integers $B_1 := \lfloor x + y \rfloor$ and $A_S := \lfloor S(y - x) \rfloor$ decomposes $[A_1 + 1, B_S]$ into $\le 3$ sub-intervals on each of which $\int_1^S \ell_m(s)\,ds - \frac{S^2 - 1}{2}\ell_m(1)$ is a single quadratic polynomial in $m$, summed in **true $O(1)$ arithmetic operations** independent of $\max(V)$.
2. **Zero-Zone Vanishing:** If $x + y \le \frac{1}{S}$, then $K_{\mathrm{bar}}(x, y; S) = 0$ identically.
3. **Analytic Tail Bound (4-Line Proof):**
   $$K_{\mathrm{bar}}(x, y;\; S) \;\le\; \frac{4(2S + 1)}{3} \;+\; \frac{S + 3}{4(S - 1)\,x y}.$$
4. **Universal 1-Line Global Bound (Zero Conditions on $0 < x < y$):**
   $$0 \;\le\; K_{\mathrm{bar}}(x, y;\; S) \;<\; \frac{8(S^2 + S + 1)}{3(S - 1)} \qquad \left(= \frac{56}{3} \text{ at } S = 2\right).$$
5. **Exact Critical Ridge Law:** For every $x \in \left[\frac{S - 1}{2 S},\; \frac{1}{2}\right)$,
   $$K_{\mathrm{bar}}(x,\; 1 - x;\; S) \;=\; \frac{2}{x(1 - x)}.$$

**Proof.**
(1)–(2) follow directly from $\mathbb{E}[X_u(s\delta_0) X_w(s\delta_0)] = \frac{2 s \delta_0}{w} + \frac{2}{uw}\sum_{m \ge 1} \ell_m(s)$: for $m \le A_1$, $m \le y - x \implies s_{\mathrm{sat}} = \frac{m}{y - x} \le 1$, so $\ell_m(s) = 2 s x$ on $[1, S]$ and cancels identically; when $S(x + y) \le 1$, $B_S = 0$ so the sum is empty.
(3) From the companion exact identity $\mathbb{E}[X_u(s\delta_0)X_w(s\delta_0)] - s\,\mathbb{E}[X_u(\delta_0)X_w(\delta_0)] = 4s(s - 1)\delta_0^2 + \frac{s h(\alpha_1, \beta_1) - h(\alpha_s, \beta_s)}{uw}$ with $|h| \le \frac{1}{4}$, integrating over $s \in [1, S]$ gives $\int_1^S 4s(s-1)\,ds = \frac{2}{3}(2S + 1)(S - 1)^2$ and $|\int_1^S (s h_1 - h_s)\,ds| \le \frac{S^2 - 1}{8} + \frac{S - 1}{4} = \frac{(S - 1)(S + 3)}{8}$; dividing by $\frac{(S - 1)^2}{2}$ yields (3).
(4) From the universal bound $\mathbb{E}[X_u(s\delta_0)X_w(s\delta_0)] - s\,\mathbb{E}[X_u(\delta_0)X_w(\delta_0)] < 4 s^2 \delta_0^2$, integrating $4 s^2$ over $[1, S]$ gives $\frac{4}{3}(S^3 - 1)$, and dividing by $\frac{(S - 1)^2}{2}$ yields $\frac{8(S^2 + S + 1)}{3(S - 1)}$.
(5) On $y = 1 - x$ with $x \in [\frac{S-1}{2S}, \frac{1}{2})$, we have $y - x = 1 - 2x \le \frac{1}{S}$, so $A_1 = 0$, $B_1 = 1$, $s_{\mathrm{on}}(1) = 1$, and $s_{\mathrm{sat}}(1) = \frac{1}{1 - 2x} \ge S$; also $S(x + y) = S < 2$ (for $S \le 2$; if $S = 2$ then $m = 2$ turns on at $s = 2$ with zero integral). Thus ONLY $m = 1$ contributes, with $\ell_1(s) = s - 1$ on $[1, S]$ and $\ell_1(1) = 0$, giving $\frac{4}{(S-1)^2 x(1-x)}\int_1^S (s - 1)\,ds = \frac{2}{x(1 - x)}$. $\square$

---

## 3. Theorems 2 & 3: Zero-Zone Credit & Algebraic Zero-Zone Coupling Inequality

### Theorem 2 (Zero-Zone Credit vs. Red-Zone Excess Decomposition)
Let $K_{\mathrm{dis}}(S) := \frac{4(2S + 1)}{3}$, let $p_{\mathrm{zero}}(V; S\delta_0) := \binom{n}{2}^{-1}\#\{(i, j) : u_{ij} + w_{ij} \le \frac{1}{S\delta_0}\}$, and define the Red-Zone Excess
$$\mathcal{E}_{\mathrm{red}}(V;\; \delta_0, S) \;:=\; \delta_0^2 \sum_{1 \le i < j \le n} \Big(K_{\mathrm{bar}}(\delta_0 u_{ij}, \delta_0 w_{ij};\; S) - K_{\mathrm{dis}}(S)\Big)_+.$$
Then for every $V = \{v_1, \dots, v_n\}$ and $\alpha = 2 n \delta_0$:
$$\overline{\mathcal{D}}_2(V;\; \delta_0;\; S) \;\ge\; \left(1 - \frac{n - 1}{n}\cdot\frac{2S + 1}{6}\,\alpha^2\right) \;+\; \frac{n - 1}{n}\cdot\frac{2S + 1}{6}\,\alpha^2\,p_{\mathrm{zero}}(V;\; S\delta_0) \;-\; \mathcal{E}_{\mathrm{red}}(V;\; \delta_0, S).$$

**Proof.** On every Zero-Zone pair ($p_{\mathrm{zero}}$ fraction), $K_{\mathrm{bar}} = 0 = K_{\mathrm{dis}} - K_{\mathrm{dis}}$; on every active pair, $K_{\mathrm{bar}} \le K_{\mathrm{dis}} + (K_{\mathrm{bar}} - K_{\mathrm{dis}})_+$. Summing over all $\binom{n}{2}$ pairs and noting $\binom{n}{2}\delta_0^2 K_{\mathrm{dis}}(S) = \frac{n-1}{n}\frac{2S+1}{6}\alpha^2$ yields the bound immediately. $\square$

### Theorem 3 (100% Algebraic Zero-Zone Coupling Inequality & Unconditional $p_{\mathrm{zero}}$ Corollary)
Fix $S = 2$ and $\alpha = \frac{21}{20} = 1.05$ ($\delta_0 = \frac{21}{40 n}$), and define the **Compact Red Zone**
$$\mathcal{R}(V) \;:=\; \left\{(i, j) \;:\; \frac{v_i + v_j}{\gcd(v_i, v_j)} > \frac{20}{21}\,n \;\;\text{and}\;\; \frac{v_i v_j}{\gcd(v_i, v_j)^2} \le \frac{200}{13}\,n^2\right\}, \qquad p_{\mathrm{red}}(V) := \frac{|\mathcal{R}(V)|}{\binom{n}{2}}.$$
1. **Zero-Zone Coupling Inequality:** If $\overline{\mathcal{D}}_2(V;\; \frac{21}{40 n};\; 2) \le 0$, then
   $$p_{\mathrm{red}}(V) \;>\; \frac{65}{2581} \;+\; \frac{1405}{2581}\,p_{\mathrm{zero}}(V;\; 2\delta_0) \;\approx\; 0.02518 \;+\; 0.54436\,p_{\mathrm{zero}}(V;\; 2\delta_0).$$
2. **1-Line Unconditional Zero-Zone Corollary:** Since $p_{\mathrm{red}} \le 1 - p_{\mathrm{zero}}$ always, **every** speed set $V$ satisfying
   $$p_{\mathrm{zero}}\!\left(V;\; \frac{21}{20 n}\right) \;\ge\; \frac{1258}{1993} \;\approx\; 0.63121$$
   automatically satisfies $\overline{\mathcal{D}}_2(V;\; \frac{21}{40 n};\; 2) > 0$, hence **$g_V(\frac{1.05}{2n}) > 0$ and $\mathrm{ML}(V) > \frac{1.05}{2n}$**!

**Proof.** At $S = 2, \alpha = \frac{21}{20}$, $\binom{n}{2}\delta_0^2 < \frac{\alpha^2}{8} = \frac{441}{3200}$, so $\overline{\mathcal{D}}_2 \le 0$ forces the pair-averaged $K_{\mathrm{bar}}$ to exceed $\frac{8}{\alpha^2} = \frac{3200}{441} = \frac{20}{3} + \frac{260}{441}$. Choose $R_0 = \frac{441}{104}$ so that for every pair with $x y > R_0$ (equivalently $u w > R_0 / \delta_0^2 = \frac{200}{13} n^2$), Theorem 1(3) gives $K_{\mathrm{bar}} - \frac{20}{3} \le \frac{5}{4 R_0} = \frac{130}{441}$. On the Red Zone $\mathcal{R}(V)$ ($x y \le R_0$), Theorem 1(4) gives $K_{\mathrm{bar}} - \frac{20}{3} < \frac{56}{3} - \frac{20}{3} = 12$. On the Zero Zone, $K_{\mathrm{bar}} - \frac{20}{3} = -\frac{20}{3}$. Averaging over all $\binom{n}{2}$ pairs:
$$12\,p_{\mathrm{red}} + \frac{130}{441}\big(1 - p_{\mathrm{zero}} - p_{\mathrm{red}}\big) - \frac{20}{3}\,p_{\mathrm{zero}} \;>\; \frac{260}{441}.$$
Rearranging gives $(12 - \frac{130}{441}) p_{\mathrm{red}} > \frac{130}{441} + (\frac{20}{3} - \frac{130}{441}) p_{\mathrm{zero}}$, i.e., $p_{\mathrm{red}} > \frac{65}{2581} + \frac{1405}{2581} p_{\mathrm{zero}}$. Setting $p_{\mathrm{red}} \le 1 - p_{\mathrm{zero}}$ yields $p_{\mathrm{zero}} < \frac{2516}{3986} = \frac{1258}{1993}$. $\square$

---

## 4. Theorem 4: Divisibility Red-Zone $K_{r, s}$-Free Obstruction (3-Line Proof)

### Theorem 4 (No Large Divisibility Bicliques or Active Length-2 Chains in the Red Zone)
Let $G_{\mathrm{div}}(V; W) := \{(v_i, v_j) \in V^2 : v_i \mid v_j,\; 1 < v_j / v_i \le W\}$.
1. **$K_{r, s}$-Free Obstruction:** For any positive integers $r, s$ with $r s > W$, $G_{\mathrm{div}}(V; W)$ contains **no** complete bipartite subgraph $K_{r, s}$.
2. **No Active Length-2 Divisibility Paths:** Inside the active divisibility shell $\frac{1}{2\delta_0} \le \frac{v_j}{v_i} \le \frac{1}{\delta_0}$ (for $\delta_0 < \frac{1}{4}$), there is **no** triple $v_1 \mid v_2 \mid v_3$ whose three pairwise ratios all lie in $[\frac{1}{2\delta_0}, \frac{1}{\delta_0}]$.

**Proof.** (1) If $A = \{a_1, \dots, a_r\}$ and $B = \{b_1, \dots, b_s\}$ satisfy $a_i \mid b_j$ and $b_j / a_i \le W$ for all $i, j$, set $L := \operatorname{lcm}(a_1, \dots, a_r)$. Then $a_i = L / d_i$ for $r$ distinct positive integers $d_1 < \dots < d_r$ (hence $d_r \ge r$) and $b_j = Q_j L$ for $s$ distinct positive integers $Q_1 < \dots < Q_s$ (hence $Q_s \ge s$), forcing $b_s / a_r = d_r Q_s \ge r s > W$, contradiction. (2) $v_3 / v_1 = (v_3/v_2)(v_2/v_1) \ge \frac{1}{4\delta_0^2} > \frac{1}{\delta_0}$ since $\delta_0 < \frac{1}{4}$. $\square$

---

## 5. Exact Rational Verification & Open Frontier Question (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_s_averaged_dilation_zero_zone_coupling_lrc.py` pass under `-W error` with zero floating-point trust:
- **Check 1:** Exact $O(1)$ $K_{\mathrm{bar}}$ matches direct critical-breakpoint integration on 12 triples; tail bound, global bound, and Zero-Zone vanishing verified on 792 triples; exact ridge law verified.
- **Check 2:** **10/10** diverse families certified strictly $> 0$ at $\alpha = 1.05$ under BOTH $S = \frac{3}{2}$ (`+0.3287` to `+0.9376`) and $S = 2$ (`+0.1509` to `+0.8324`) — including `Wills {1..50}`, `3/5/7-smooth`, `All 64 divisors of 7560`, `Shifted {25..64}`, `Product {1..5}*{31..47}`, `First 40 primes`, `Powers of 2`, and `Resonant {1..15} U 57*{1..15}` (where infinitesimal $\mathcal{D}_2' = -1.186 < 0$!), plus independent circle-sweep counterchecks.
- **Check 3:** Exact Theorem 3 constants verified; `Wills {1..50}`, `All 64 divisors of 7560`, and `7-smooth (n=40)` are ruled out **unconditionally by the 1-line $p_{\mathrm{zero}} \ge \frac{1258}{1993}$ Corollary alone**, while `Primes >= 200` is ruled out by $p_{\mathrm{red}} = 0 < \frac{65}{2581}$.
- **Check 4:** Zero active length-2 divisibility paths and exact $\operatorname{lcm}(A)$ $K_{r, s}$-free bound verified across 4 dense sets.
- **Check 5:** Hardest adversarial extremizers found by hill-climbing at $\alpha = 1.05$ (`n = 12` and `n = 20`) remain strictly positive in exact `Fraction` (`+0.10935` and `+0.16940` at $S = \frac{3}{2}$; `+0.04461` and `+0.07201` at $S = 2$).
- **Check 6 (Honest Scope Boundary):** At $\alpha = 1.15, S = \frac{3}{2}$, the explicit adversarial set `ce_12 = [5, 10, 95, 190, 200, 346, 424, 1805, 6320, 6574, 6920, 7208]` yields $\overline{\mathcal{D}}_2 = -0.04976 < 0$ — immediately recovered by tightening to $S = \frac{11}{10}$ (`+0.02084 > 0`) or $\alpha = 1.05, S = \frac{3}{2}$ (`+0.17039 > 0`).

---

## 6. Sharp Open Frontier Question

> **Open Question (Pure Type-II Constant Improvement Past $\frac{1}{2n}$):** Does there exist an explicit constant $c > 0$ (for instance $c = \frac{1}{20}$, i.e., $\alpha = 1.05$, with $S = \frac{3}{2}$ or $S = 2$) such that $\overline{\mathcal{D}}_2(V;\; \frac{1+c}{2n};\; S) > 0$ for **every** finite speed set $V \subset \mathbb{Z}_{>0}$?

An affirmative proof (via bounding the Red-Zone / Zero-Zone tradeoff $p_{\mathrm{red}} - \frac{1405}{2581} p_{\mathrm{zero}}$ over all finite sets $V \subset \mathbb{Z}_{>0}$) would yield a **completely elementary, pure Type-II proof of $\mathrm{ML}(V) > \frac{1 + c}{2n}$ with explicit constant and zero rational-box peeling**. Conversely, any explicit counterexample at $\alpha = 1.05, S = 2$ must satisfy $p_{\mathrm{red}} > \frac{65}{2581} + \frac{1405}{2581} p_{\mathrm{zero}}$ while respecting Theorem 4's $K_{r, s}$-free divisibility obstruction.
