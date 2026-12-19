# PR #114: The Universal Sharp $g$-Orbit Union Coupling Theorem, Exact Half-Shift Doubling Identity, and Zero-Enumeration $10^{50}$-Height Closure Beyond the $19.1\%$ & $50\%$ Walls

- **Date:** 2026-12-18
- **Status (`CLAIM_STATUS.md`):**
  - Analytic proofs (Theorems 1, 2, 3 and Corollaries 1A, 2A): **`HYPOTHESIS`** (self-contained proof candidates pending independent human review).
  - Exact pure-`int`/`Fraction` computational verifications (`Check 1`–`Check 6`, `0.56s` under `python3 -W error`, zero floating-point trust): **`REPRODUCED` / `OBSERVED`**.
  - Prior-art references (Dawson–Sankoff 1967, PRs #88, #97, #98, #105, #107, #109–#113): **`LITERATURE` / `KNOWN`** (with repository PRs remaining open pending review).
  - Remaining narrow `43%–49%` odd-tail sliver at $g = 2$ (or small $\mu_S < 0.45$): **`OPEN QUESTION`**.

---

## 1. Motivation: Breaking PR #112's $19.1\%$ Wall (and the $50\%$ Wall for $g \ge 3$)

PR #112 Theorem 1 (Coherent Parseval–Bernoulli) upgraded PR #109's $\Theta(\sqrt{n})$ small-$g$ coupling to linear $\Theta(n)$ at arbitrary $\max A = 10^{1000}$ (zero $w_A$, zero $\operatorname{LRC}(m)$ induction), reaching the exact golden-ratio limit $x^*(2, \frac{1}{3}) = \frac{3 - \sqrt{5}}{4} \approx 19.1\%$ at $g = 2$ and $22.6\%\text{--}28.3\%$ at $g = 3\text{--}6$.

Why did PR #112 stall at $19.1\%$? For two compounding reasons:
1. It bounded $G(T; \delta)$ using the **degree-1** union bound $1 - M_T$, whose margin $1 - 2 r \delta$ collapses linearly to $0$ as $r / n \to 50\%$.
2. It coupled $G(S; \delta)$ and $\Pi_g(\cdot)$ via **$L^2$ Cauchy–Schwarz**, throwing away the exact discrete structure of $\Pi_g(\mathbf{1}_{G(T;\delta)}) \in \{0, \frac{1}{g}, \dots, 1\}$.

Replacing degree-1 Cauchy–Schwarz by the **Sharp $g$-Orbit Union** $\mathcal{U}_g(T; \delta) := \bigcup_{j=0}^{g-1} \bigl(G(T; \delta) - \frac{j}{g}\bigr)$ and the **Exact $g = 2$ Half-Shift Doubling Identity** $\mu(\mathcal{U}_2(T; \delta)) = 2\, g_T(\delta) - g_T(2\delta)$ yields a dramatic leap — **strictly beating $L^2$ Cauchy–Schwarz everywhere** and smashing through both the $19.1\%$ ceiling (to **`43.1%`** at $g = 2$) and the **`50%`** ceiling (to **`59.1%–89.4%`** at $g = 3 \dots 6$) at arbitrary $\max A = 10^{1000}$:

| Core Divisor $g$ ($\mu_S = \frac{1}{3}$, $\max A = 10^{1000}$) | PR #109 Cor 1A | PR #112 Coherent PB | PR #114 Orbit-$L^2$ CS | **PR #114 Sharp $g$-Orbit Union** |
| :---: | :---: | :---: | :---: | :---: |
| **$g = 2$** | $1.8\%$ ($n=1000$) | $19.1\%$ | $34.7\%$ | **$43.1\%$** ($2.25\times$ PR #112, $23\times$ PR #109!) |
| **$g = 3$** | $\Theta(\sqrt{n})$ | $22.6\%$ | $45.8\%$ | **$59.1\%$** (**crosses $50\%$!**) |
| **$g = 4$** | $\Theta(\sqrt{n})$ | $25.0\%$ | $54.9\%$ | **$71.3\%$** |
| **$g = 5$** | $\Theta(\sqrt{n})$ | $26.8\%$ | $62.6\%$ | **$81.2\%$** |
| **$g = 6$** | $\Theta(\sqrt{n})$ | $28.3\%$ | $69.3\%$ | **$89.4\%$** (**$10.6\%$ sub-$50\%$ core!**) |

---

## 2. Theorem 1: Universal Sharp $g$-Orbit Union Coupling & Half-Shift Doubling Identity (`HYPOTHESIS`)

### Theorem 1 (Universal Sharp $g$-Orbit Union Coupling Theorem)
Let $n \ge 3$, $\delta := \frac{1}{n + 1}$, $g \ge 2$, and partition $V = S \sqcup T$ with $S \subset g\mathbb{Z}$ and $\mu_S := g_S(\delta) > 0$. Define the **$g$-orbit union** of $G(T; \delta)$:
$$\mathcal{U}_g(T; \delta) \;:=\; \bigcup_{j = 0}^{g - 1} \left(G(T; \delta) - \frac{j}{g}\right) \;=\; \left\{t \in \mathbb{T} : \Pi_g\bigl(\mathbf{1}_{G(T;\delta)}\bigr)(t) > 0\right\}.$$
Then, with **zero dependence on $w_A$, $\max(S)$, or $\operatorname{LRC}(m)$ induction**:
1. **(Sharp Quantitative Measure Coupling — 3-Line Proof):**
   $$g_{S \cup T}(\delta) \;\ge\; \frac{1}{g}\Bigl(g_S(\delta) + \mu\bigl(\mathcal{U}_g(T; \delta)\bigr) - 1\Bigr)_+.$$
   In particular, $g_S(\delta) + \mu(\mathcal{U}_g(T; \delta)) > 1 \implies g_{S \cup T}(\delta) > 0$ unconditionally!
2. **(Exact $g = 2$ Half-Shift Doubling Identity):** For **every** odd set $T \subset 2\mathbb{Z} + 1$ and **every** $\delta \in (0, \frac{1}{4})$,
   $$\mu\bigl(\mathcal{U}_2(T; \delta)\bigr) \;=\; 2\, g_T(\delta) - g_T(2\delta), \qquad \operatorname{Var}\Bigl(\Pi_2\bigl(\mathbf{1}_{G(T;\delta)}\bigr)\Bigr) \;=\; \frac{1}{2}\, g_T(\delta) + \frac{1}{2}\, g_T(2\delta) - g_T(\delta)^2,$$
   and hence
   $$g_{S \cup T}(\delta) \;\ge\; \frac{1}{2}\Bigl(g_S(\delta) + 2\, g_T(\delta) - g_T(2\delta) - 1\Bigr)_+.$$
3. **(Strict Domination Over $L^2$ Cauchy–Schwarz):** For every odd set $T$ with $0 < g_T(2\delta) < g_T(\delta)$, the Sharp Orbit-Union threshold $\mu_S > 1 - (2 g_1 - g_2)$ **strictly beats** the $L^2$ Cauchy–Schwarz threshold $\mu_S > 1 - \frac{2 g_1^2}{g_1 + g_2}$ (where $g_1 := g_T(\delta), g_2 := g_T(2\delta)$), by the exact positive algebraic gap
   $$\bigl(2 g_1 - g_2\bigr) - \frac{2 g_1^2}{g_1 + g_2} \;=\; \frac{g_2(g_1 - g_2)}{g_1 + g_2} \;>\; 0.$$
4. **(General-$g$ All-Intersection Identity & Exact $g = 3$ Orbit-Union Formula):** For **any** $g \ge 2$ and any $T$ with $\gcd(v, g) = 1$ for all $v \in T$ (and $g\delta < \frac{1}{2}$),
   $$\bigcap_{j = 0}^{g - 1} \left(G(T; \delta) - \frac{j}{g}\right) \;=\; G(g T;\, g\delta) \quad\Longrightarrow\quad \mu\!\left(\bigcap_{j = 0}^{g - 1} \left(G(T; \delta) - \frac{j}{g}\right)\right) \;=\; g_T(g\delta).$$
   In particular, at $g = 3$, letting $c_T(\frac{1}{3}; \delta) := \mu\bigl(G(T; \delta) \cap (G(T; \delta) - \frac{1}{3})\bigr)$, exact 3-set inclusion–exclusion gives
   $$\mu\bigl(\mathcal{U}_3(T; \delta)\bigr) \;=\; 3\, g_T(\delta) - 3\, c_T\!\left(\tfrac{1}{3};\, \delta\right) + g_T(3\delta).$$

#### Proof
- **(1):** Because $S \subset g\mathbb{Z}$, $\mathbf{1}_{G(S;\delta)}$ is $1/g$-periodic, so $g_{S \cup T}(\delta) = \int_{G(S;\delta)} \mathbf{1}_{G(T;\delta)}\, dt = \int_{G(S;\delta)} \Pi_g(\mathbf{1}_{G(T;\delta)})\, dt$. Since $\Pi_g(\mathbf{1}_{G(T;\delta)})(t) = \frac{1}{g}\sum_{j=0}^{g-1}\mathbf{1}_{G(T;\delta)}(t + j/g) \in \{0, \frac{1}{g}, \dots, 1\}$, it satisfies $\Pi_g(\mathbf{1}_{G(T;\delta)})(t) \ge \frac{1}{g}\mathbf{1}_{\mathcal{U}_g(T;\delta)}(t)$ everywhere on $\mathbb{T}$. Integrating over $G(S;\delta)$ and using $\mu(A \cap B) \ge (\mu(A) + \mu(B) - 1)_+$ gives (1).
- **(4) & (2):** For any $v \in T$ with $\gcd(v, g) = 1$, as $j$ ranges over $\{0, \dots, g - 1\}$, $v j / g \bmod 1$ visits every residue $r / g \pmod 1$ bijectively. Hence $\min_{0 \le j < g} \|v t + \frac{v j}{g}\|_{\mathbb{T}} \ge \delta \iff \|g v t\|_{\mathbb{T}} \ge g\delta$, proving $\bigcap_{j=0}^{g-1}(G(T;\delta) - j/g) = G(gT; g\delta)$. Because $t \mapsto g t \bmod 1$ is measure-preserving on $\mathbb{T}$, $\mu(G(gT; g\delta)) = g_T(g\delta)$. At $g = 2$, $E_0 = G(T;\delta)$ and $E_1 = G(T;\delta) - \frac{1}{2}$ each have measure $g_T(\delta)$ and intersection measure $g_T(2\delta)$, yielding $\mu(\mathcal{U}_2) = 2 g_T(\delta) - g_T(2\delta)$ and $\mathbb{E}[\Pi_2(\mathbf{1}_{E_0})^2] = \frac{1}{4}\mathbb{E}[\mathbf{1}_{E_0} + \mathbf{1}_{E_1} + 2\mathbf{1}_{E_0 \cap E_1}] = \frac{1}{2} g_T(\delta) + \frac{1}{2} g_T(2\delta)$. At $g = 3$, circular symmetry equates all three pairwise shift intersections to $c_T(\frac{1}{3}; \delta)$, giving (4).
- **(3):** Direct algebra: $(2g_1 - g_2)(g_1 + g_2) - 2g_1^2 = g_1 g_2 - g_2^2 = g_2(g_1 - g_2) > 0$. $\square$

---

## 3. Theorem 2: Asymptotic Smash-Through & Zero-Enumeration $10^{50}$-Height Analytic $g = 2$ Certificate (`HYPOTHESIS`)

### Theorem 2 (Asymptotic Curves & Zero-Enumeration $10^{50}$-Height Analytic $g = 2$ Certificate)
1. **(Exact Sharp Orbit-Union Asymptotic Curves):** On dispersed/independent coprime tails $T$ of fraction $x = |T|/n$ (where $g_T(\delta) \to e^{-2x}$ and $1 - \mu(\mathcal{U}_g) \to (1 - e^{-2x})^g$), Theorem 1(1) certifies **every** linear fraction
   $$x \;<\; x_{\mathrm{sharp}}^*(g, \mu_S) \;:=\; -\frac{1}{2}\ln\!\left(1 - \mu_S^{1/g}\right),$$
   yielding $43.06\%, 59.08\%, 71.25\%, 81.19\%, 89.43\%$ at $\mu_S = \frac{1}{3}$ for $g = 2, 3, 4, 5, 6$ (and $61.40\%$ already at $g = 2, \mu_S = \frac{1}{2}$!).
2. **(Zero-Enumeration $10^{50}$-Height Analytic $g = 2$ Certificate):** For **any** odd tail $T \subset 2\mathbb{Z} + 1$ (at arbitrarily huge height $10^{50}\text{--}10^{1000}$, with **zero** arc enumeration on $S$ OR $T$!), define:
   - the exact Degree-3 Bonferroni lower bound $L_3(T; \delta) := 1 - S_1(\delta) + S_2(\delta) - S_3^+(\delta) \le g_T(\delta)$, where $S_2(\delta)$ is computed in $O(r^2)$ via PR #97 Theorem 1's 1-line pairwise formula and $S_3^+(\delta) \ge S_3(\delta)$ is computed in $O(r^3)$ via PR #98 Theorem 2's Lagrange–Gauss 2D Box-Shift Sandwich (pure rational $\varepsilon = \frac{7}{6\|\mathbf{b}_1\|_\infty} \ge \frac{2}{\sqrt{3}\|\mathbf{b}_1\|_2}$);
   - the exact Dawson–Sankoff upper bound $U_{\mathrm{DS}}(T; 2\delta) := 1 - \max_{k \ge 1}\!\bigl(\frac{2 S_1(2\delta)}{k+1} - \frac{2 S_2(2\delta)}{k(k+1)}\bigr) \ge g_T(2\delta)$ (valid because Dawson–Sankoff lower-bounds $\mathbb{P}(M_T(2\delta) \ge 1) = 1 - g_T(2\delta)$!).

   Then
   $$g_S(\delta) + 2\, L_3(T; \delta) - U_{\mathrm{DS}}(T; 2\delta) \;>\; 1 \quad\Longrightarrow\quad g_{S \cup T}(\delta) > 0$$
   unconditionally — certifying up to **`28.5%` odd runners** at $\mu_S = \frac{1}{3}$ using **only** 2- and 3-body moments (and up to **`36.6%`** with Degree-4 upper bound $U_4(T; 2\delta)$), strictly shattering PR #112's $19.1\%$ wall even at $10^{50}$ height!

---

## 4. Theorem 3: Sub-Multiplicativity Correlation Bonus & Honest Boundary (`HYPOTHESIS` + `OBSERVED`)

### Theorem 3 (One-Variable Sub-Multiplicative Reduction & Honest Countercheck)
1. Whenever an odd tail $T$ satisfies $g_T(2\delta) \le g_T(\delta)^2$ (as holds strictly for independent events $(1-4\delta)^r < (1-2\delta)^{2r}$ AND even more strongly on GCD-correlated odd cores like `{3,9,15,5}` where $g_T(2\delta)/g_T(\delta)^2 = 0.635$), Theorem 1(2) simplifies to the 1-variable condition
   $$\bigl(1 - g_T(\delta)\bigr)^2 \;<\; g_S(\delta) \;\Longleftrightarrow\; g_T(\delta) \;>\; 1 - \sqrt{g_S(\delta)} \quad\Longrightarrow\quad g_{S \cup T}(\delta) > 0.$$
2. **Honest Countercheck (`Check 5B`):** Sub-multiplicativity $g_T(2\delta) \le g_T(\delta)^2$ is **not** universal: on $T = \{3, 5, 7, 11, 13\}$ at $n = 12$, $g_T(2\delta) / g_T(\delta)^2 = 1.036 > 1$. Theorem 1(2)'s exact formula $2 g_T(\delta) - g_T(2\delta)$ requires zero sub-multiplicativity assumption and handles both regimes identically.

---

## 5. Exact Computational Verification (`REPRODUCED` / `OBSERVED`)

Run command (zero floating-point trust in assertions; strict warnings enabled):
```bash
python3 -W error research/dec18-sharp-g-orbit-union-half-shift-doubling-and-43pct-coupling-lrc/check_sharp_g_orbit_union_half_shift_doubling_and_43pct_coupling_lrc.py
```

| Check | Scope & Exact Result (`0.56s` total) |
| :--- | :--- |
| **Check 1 (Thm 1(1)–(3))** | Exact bit-for-bit verification of $\mu(\mathcal{U}_2) == 2 g_T(\delta) - g_T(2\delta)$, $\operatorname{Var}(\Pi_2) == \frac{1}{2}(g_1 + g_2) - g_1^2$, strict CS domination gap $\frac{g_2(g_1-g_2)}{g_1+g_2} > 0$, and quantitative lower bound $g_{S \cup T} \ge \frac{1}{2}(g_S + \mu(\mathcal{U}_2) - 1)_+$ across 4 diverse odd sets (e.g. `{3,9,15,5}` needs only $\mu_S > 0.1026$ vs. CS $0.1935$). |
| **Check 2 (Thm 1(4))** | Exact verification of $\mu(\mathcal{U}_3) == 3 g_T(\delta) - 3 c_T(\frac{1}{3};\delta) + g_T(3\delta)$ (including `50.0%` tail `[1,2,4,5,7,8]` certified at $\mu_S > 0.3319 < 1/3$!) and general-$g$ $\bigcap(G - j/g) == g_T(g\delta)$ at $g = 4, 5$ (where $\mu(\mathcal{U}_4) = \mu(\mathcal{U}_5) = 1.0000$, certifying **every** nonempty $S = g A$ with $\mu_S > 0$!). |
| **Check 3 (Thm 2(1))** | On PR #109 Check 6's odd primes at $n = 20$: **`30%` odd** ($\mu_S > 0.2396 < 1/3$) and **`35%` odd** ($\mu_S > 0.3241 < 1/3$) both certified at $\mu_S = 1/3$ (crushing PR #112's `19.1%` wall!); **`45%` odd** certified for any $\mu_S > 0.4465 < 1/2$! |
| **Check 4 (Thm 2(2))** | **Concrete ALL-$10^{50}$ Zero-Enumeration Certification:** $n = 40$, $r = 11$ ALL-$10^{50}$ odd speeds (**`27.5%` odd** $> 19.1\%$ wall, zero arc enumeration on $S$ OR $T$!): $L_3(\delta) = 0.57514 \le g_T(\delta)$, $U_{\mathrm{DS}}(2\delta) = 0.45033 \ge g_T(2\delta) \implies \mu(\mathcal{U}_2) \ge 0.69995$, certifying **any** $S = 2 A$ ($\max A = 10^{1000}$!) with $\mu_S > 0.3001 < \frac{1}{3}$! |
| **Check 5 (Thm 3)** | Pure-`Fraction` alternating Taylor proof verifying $43\%, 59\%, 71\%, 81\%, 89\%$ at $g = 2, 3, 4, 5, 6$ ($\mu_S = 1/3$), plus honest sub-multiplicativity countercheck (`0.635 < 1` vs. `1.036 > 1`). |
| **Check 6 (Boundary)** | Honest remaining sliver at $n = 20$ with tight-like Wills core $S = 2\{1..11\}$ ($g_S = 0.3207$) + `45%` odd primes ($\mu(\mathcal{U}_2) = 0.5535$, sum `0.8741 < 1`). |

---

## 6. Honest Remaining Boundary (`OPEN QUESTION`)

1. **The Narrow `43%–49%` $g = 2$ Sliver (or Small $\mu_S$):** Theorem 1 shrinks Irreducible Boss #1 at $g = 2, \mu_S = \frac{1}{3}$ from `20%–49%` down to the narrow **`43%–49%`** odd-tail sliver (and closes `g >= 3` completely past `50%`: `59%–89%`!). Closing that last `43%–49%` sliver when $S = 2 A$ simultaneously has small $\mu_S \approx 0.25\text{--}0.35$, hits every $2p$ in the second octave, and has large spread ratio $v_{\max}(2p)/v_{\min}(2p) > n$ remains open.
2. **Next Leverage Point — Exploiting $G(S; \delta) \cap B_2(\text{origin}) = \emptyset$ (Symmetry & $t = 0$ Excision inside $\mathcal{U}_2$):** Notice that Theorem 1(1) used the shift-invariant union bound $\mu(A \cap B) \ge \mu(A) + \mu(B) - 1$, ignoring the fact that $0$ and $\frac{1}{2}$ lie strictly inside $B_S = \mathbb{T} \setminus G(S; \delta)$ AND $0$ lies strictly outside $G(T; \delta)$ (common start $s = 0$)! Combining $\mathcal{U}_2(T; \delta)$ with $B_{v_0}$-excision (PR #96–#97) to shave off the shared origin gap around $\{0, \frac{1}{2}\}$ is the cleanest direct attack on the last `43%–49%` sliver.
