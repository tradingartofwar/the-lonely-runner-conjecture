# PR #112: Coherent Parseval–Bernoulli Linear $\Theta(n)$ Upgrade, Spanning-Path Forest-Component Sieve ($\alpha(P_n) = \lceil n/2\rceil$), and Exact Universal Lucas-Mod-5 Fibonacci-Chain Theorem

- **Date:** 2026-12-18
- **Status (`CLAIM_STATUS.md`):**
  - Analytic proofs (Theorems 1, 2, 3 and Corollaries 1A, 1B, 2A, 3A): **`HYPOTHESIS`** (self-contained proof candidates pending independent human review).
  - Exact pure-`int`/`Fraction` computational verifications (`Check 1`–`Check 6`, `0.54s` under `python3 -W error`, zero floating-point trust): **`REPRODUCED` / `OBSERVED`**.
  - Prior-art references (Hunter 1976, Worsley 1982, Barajas–Serra 2008, Perarnau–Serra 2016, PRs #39, #53, #55, #65, #70, #88, #96–#100, #105–#111): **`LITERATURE` / `KNOWN`** (with repository PRs remaining open pending review).
  - Remaining `20%–49%` odd-tail boundary (when $2p \mid v_0$ and large even spread hold simultaneously) and pre-PR #81 spine audit (`Audit #0`): **`OPEN QUESTION`**.

---

## 1. Motivation & Unified Synthesis

This PR harvests and upgrades three cross-era structural connections across PRs #39–#111:
1. **Breaking PR #109's $\Theta(\sqrt{n})$ Wall to Linear $\Theta(n)$ (`Theorem 1`):** PR #109 Theorem 1 applied Cauchy–Schwarz separately to each outer runner $v \in T$, capping $g = 2$ ($\max A = 10^{1000}$, $\mu_S = 1/3$) at $r = \Theta(\sqrt{n})$. Applying Cauchy–Schwarz **once** to the coherent sum $F_T(t) = \sum_{v \in T}(\mathbf{1}_{B_v}(t) - 2\delta)$ yields an exact 1-line $L^2$-projected covariance law, fuses cleanly with PR #109 Theorem 2 ($q_0$-Zero-Error Tiling), uncovers **strictly negative destructive-interference off-diagonals**, and lifts the certified odd-runner fraction to the exact golden-ratio linear limit $x^*(2, \frac{1}{3}) = \frac{3 - \sqrt{5}}{4} \approx 19.1\%$ (and $22.6\%$ at $g = 3$, $28.3\%$ at $g = 6$) — complementing PR #110–#111's discrete $R_{2p}$ / $R_{2p} + \varepsilon$ kill switches even when $2p \mid v$ for every prime $p$ and $\max A = 10^{1000}$!
2. **Reconnecting PR #39's Forest-Component Counter $C_T(t)$ to Degree-$3/5$ Sieves — Plus Discovering Path-Optimality (`Theorem 2`):** PR #96 showed that first-moment Hunter–Worsley 1-trees ($\mathbb{E}[C_T] > 1$) fail on primes and hard cores. Feeding $C_T(t) \in \mathbb{Z}_{\ge 0}$ into degree-$3/5$ integer-root Bonferroni polynomials breaks both the 1-tree wall and PR #96–#98's $19/18$ / $\ln 3$ independence ceiling. Moreover, exact testing revealed a sharp graph-theoretic law: $\max_{t \in \mathbb{T}} C_T(t) \le \alpha(T)$ (the tree's independence number), so high-degree hubs in a naive Kruskal max-GCD tree **shatter** when the hub is inactive (`max = 9`), whereas a **spanning path $P_n$** uniquely minimizes $\alpha(T)$ over all trees to $\lceil n/2 \rceil$ (`max = 4 <= 5`), beating both max-GCD hubs and star trees on $P_3$ and hitting **literal zero slack** at $P_5$!
3. **Closing PR #106 Open Question #1 (Fibonacci Exponential-Volume Chains, `Theorem 3`):** Instead of pushing exponential-volume Fibonacci chains $v_{j+2} = v_{j+1} + v_j$ through $s$-step Cramer absorption, a 6-line **Lucas-Mod-5** algebraic identity proves that the single explicit time $t^* = \frac{\sqrt{5}}{5(v_2 + \varphi^{-1} v_1)}$ certifies $\min_{j \ge 2}\|v_j t^*\|_{\mathbb{T}} \ge 1 - \frac{2}{\sqrt{5}} > 0.10557$ for **all** $0 < v_1 < v_2$ and **all** chain lengths $n$, certifying the full chain (including $v_1$) whenever $v_2/v_1 \le \frac{(n+1)\sqrt{5}}{5} - \varphi^{-1} \approx 0.4472 n$, with 100% pure-`Fraction` rationalized Fibonacci/Lucas convergent witnesses on ALL-$10^{50}$ chains!

---

## 2. Theorem 1 & Corollaries 1A–1B: Coherent Parseval–Bernoulli Linear $\Theta(n)$ Theorem (`HYPOTHESIS`)

### Theorem 1 (Exact 1-Line Projected Covariance Law & Coherent Sum Criterion)
Let $n \ge 3$, $\delta := \frac{1}{n+1}$, $g \ge 2$, and partition $V = S \sqcup T$ where $S = V_{\mathrm{div}}(g)$ has cardinality $m = |S| > n/2$ and $\mu_S := \mu(G(S; \delta)) > 0$. Let $\Pi_g : L^2(\mathbb{T}) \to L^2(\mathbb{T}/g^{-1}\mathbb{Z})$ denote orthogonal projection onto $1/g$-periodic functions, and define $f(x) := \{x\}(1 - \{x\})$ where $\{x\} = x - \lfloor x \rfloor \in [0, 1)$.

1. **(Exact 1-Line Projected Covariance Identity):** For **any** positive integers $u, v \in \mathbb{Z}_{\ge 1}$, let $L_{uv} := \operatorname{lcm}(g, u, v)$, $a_{uv} := L_{uv} / u$, and $b_{uv} := L_{uv} / v$. Then
   $$\bigl\langle \Pi_g(\mathbf{1}_{B_u} - 2\delta),\; \Pi_g(\mathbf{1}_{B_v} - 2\delta) \bigr\rangle \;=\; \frac{f\bigl((a_{uv} + b_{uv})\delta\bigr) - f\bigl((a_{uv} - b_{uv})\delta\bigr)}{a_{uv} b_{uv}}.$$
   - At $u = v$, $a_{uu} = b_{uu} = p_u := \frac{g}{\gcd(g, u)}$ and $f(0) = 0$, recovering PR #109 Theorem 1(1)'s $\frac{f(2 p_u \delta)}{p_u^2}$ identically as the diagonal.
   - Whenever $q_0 := \frac{n+1}{\gcd(n+1, 2)}$ divides $p_u$ (PR #109 Theorem 2), $2 a_{uv}\delta \in \mathbb{Z}$, so $f((a_{uv}+b_{uv})\delta) = f((a_{uv}-b_{uv})\delta)$ and **every** diagonal and off-diagonal entry involving $u \in T_{\mathrm{zero}}$ vanishes identically (`0`).
2. **(Coherent Sum Criterion — Zero $w_A$, Zero $\max A$, Zero $\operatorname{LRC}(m)$ Induction):** Letting $T_{\mathrm{rem}} := \{v \in T : q_0 \nmid p_v\}$, if
   $$\frac{1 - \mu_S}{\mu_S} \sum_{u, v \in T_{\mathrm{rem}}} \frac{f\bigl((a_{uv} + b_{uv})\delta\bigr) - f\bigl((a_{uv} - b_{uv})\delta\bigr)}{a_{uv} b_{uv}} \;<\; \left(\frac{2m - n + 1}{n + 1}\right)^2,$$
   then $\mu(G(V; \delta)) > 0$ unconditionally (certifying $\operatorname{LRC}(n)$ with strictly positive measure!).

#### Proof (5 lines)
1. Expanding $\mathbf{1}_{B_u}(t) - 2\delta \sim \sum_{k \neq 0} \frac{\sin(2\pi k \delta)}{\pi k} e^{2\pi i k u t}$, $\Pi_g$ retains precisely the frequencies $m = k u$ divisible by $g$. By Parseval, the inner product sums over all nonzero frequencies divisible simultaneously by $g, u, v$, i.e., $m = j L_{uv}$ ($j \in \mathbb{Z} \setminus \{0\}$), where $k_u = j a_{uv}$ and $k_v = j b_{uv}$:
   $$\bigl\langle \Pi_g(\mathbf{1}_{B_u} - 2\delta),\; \Pi_g(\mathbf{1}_{B_v} - 2\delta) \bigr\rangle = \sum_{j \neq 0} \frac{\sin(2\pi j a_{uv}\delta)\,\sin(2\pi j b_{uv}\delta)}{\pi^2 j^2 a_{uv} b_{uv}} = \frac{1}{a_{uv} b_{uv}} \sum_{j=1}^{\infty} \frac{\cos\bigl(2\pi j(a_{uv}-b_{uv})\delta\bigr) - \cos\bigl(2\pi j(a_{uv}+b_{uv})\delta\bigr)}{\pi^2 j^2}.$$
   Applying the exact Bernoulli-$B_2$ identity $\sum_{j=1}^\infty \frac{\cos(2\pi j x)}{\pi^2 j^2} = \frac{1}{6} - \{x\}(1 - \{x\}) = \frac{1}{6} - f(x)$ cancels $\frac{1}{6}$ identically and yields (1).
2. Let $F_T(t) := \sum_{v \in T}(\mathbf{1}_{B_v}(t) - 2\delta)$. Since $\mathbf{1}_{G(S;\delta)}$ is $1/g$-periodic and $\Pi_g(F_T) = \sum_{v \in T_{\mathrm{rem}}} \Pi_g(\mathbf{1}_{B_v} - 2\delta)$ has mean $0$, Cauchy–Schwarz applied **once** to $F_T$ gives
   $$\int_{G(S;\delta)} F_T(t)\, dt = \bigl\langle \mathbf{1}_{G(S;\delta)} - \mu_S,\; \Pi_g(F_T) \bigr\rangle \le \sqrt{\mu_S(1 - \mu_S)}\,\|\Pi_g(F_T)\|_{L^2}.$$
   Therefore $\mu\bigl(G(S;\delta) \cap \bigcup_{v \in T} B_v\bigr) \le \int_{G(S;\delta)} \sum_{v \in T} \mathbf{1}_{B_v}\, dt = 2(n - m)\delta\,\mu_S + \int_{G(S;\delta)} F_T\, dt < \mu_S$ whenever $\sqrt{\frac{1-\mu_S}{\mu_S}}\|\Pi_g(F_T)\|_{L^2} < 1 - 2(n-m)\delta = \frac{2m - n + 1}{n + 1}$. Squaring yields (2). $\square$

### Corollary 1A (Exact Universal Linear Fraction $x^*(g, \mu_S)$ & Golden-Ratio Limit $\frac{3-\sqrt{5}}{4}$)
For large-coprime tails $T$ ($\gcd(u, g) = 1$, pairwise coprime $u, v \in T$ with $u, v \gg n$), off-diagonal terms decay as $O(\frac{1}{u v})$ while each diagonal term is $\frac{f(2g\delta)}{g^2} = \frac{2}{g(n+1)}(1 - O(\frac{g}{n}))$. Writing $r = |T| = x n$ and $K := \frac{1 - \mu_S}{g\,\mu_S}$, Theorem 1(2) asymptotically reduces to $2 K x < (1 - 2x)^2 \iff 4 x^2 - (4 + 2 K) x + 1 > 0$, certifying **every** linear fraction
$$x \;<\; x^*(g, \mu_S) \;:=\; \frac{2 + K - \sqrt{K^2 + 4 K}}{4} \qquad \left(K = \frac{1 - \mu_S}{g\,\mu_S}\right).$$
At $\mu_S = \frac{1}{3}$ ($K = \frac{2}{g}$):
- **$g = 2$ ($K = 1$):** $x^* = \dfrac{3 - \sqrt{5}}{4} \approx \mathbf{19.098\%}$ (upgrading PR #109 Corollary 1A from $\Theta(\sqrt{n})$ to linear $\Theta(n)$ — a $5.8\times$ jump at $n = 400$ and $\sim 10\times$ at $n = 1000$, at arbitrary $\max A = 10^{1000}$!).
- **$g = 3$ ($K = \frac{2}{3}$):** $x^* = \dfrac{4 - \sqrt{7}}{6} \approx \mathbf{22.571\%}$ (`23.0%` at $n = 100$).
- **$g = 6$ ($K = \frac{1}{3}$):** $x^* = \dfrac{7 - \sqrt{13}}{12} \approx \mathbf{28.287\%}$ (`29.0%` at $n = 100$).

### Corollary 1B (Destructive-Interference Bonus)
Whenever $\|(a_{uv} + b_{uv})\delta\|_{\mathbb{T}} < \|(a_{uv} - b_{uv})\delta\|_{\mathbb{T}}$, the off-diagonal covariance in Theorem 1(1) is **strictly negative**, pushing $\|\Pi_g(F_T)\|_{L^2}^2$ strictly *below* the diagonal sum (verified in Check 1C: `0.136364 < 0.166667` on $T = \{1, 5, 11\}$ at $g = 2, \delta = 1/12$).

---

## 3. Theorem 2 & Corollary 2A: Spanning-Path Forest-Component Sieve $\mathcal{H}_{3/5}^{(T)}$ (`HYPOTHESIS`)

### Theorem 2 (Forest-Component Integer-Root Bonferroni Sieve & Independence-Number Bound)
Let $T = (V, E)$ be any spanning forest on $V$, and define the forest-pruned bad counter
$$C_T(t) \;:=\; \sum_{v \in V} \mathbf{1}_{B_v}(t) - \sum_{(u, v) \in E} \mathbf{1}_{B_u \cap B_v}(t).$$
1. **(Exact Connected-Component Law):** For every $t \in \mathbb{T}$, letting $A(t) := \{v \in V : t \in B_v\}$ be the active bad runners, $C_T(t)$ equals the exact number of connected components of the induced forest $T[A(t)]$. In particular:
   - $C_T(t) \in \mathbb{Z}_{\ge 0}$ everywhere, with **$C_T(t) = 0 \iff t \in G(V; \delta)$**;
   - at the origin spike $t = 0$, **$C_T(0) = 1$** (for any spanning tree $T$, collapsing the height-$n$ origin spike to $1$!);
   - everywhere on $\mathbb{T}$, **$C_T(t) \le \alpha(T)$**, where $\alpha(T)$ is the maximum independent set size of $T$ (and this upper bound is tight over all subsets $A \subset V$).
2. **(Integer-Root Degree-$3$ and Degree-$5$ Sieves):** For any integers $r \ge 2$ and $s > r$, define
   $$P_3^{(r)}(m) := \frac{(1 - m)(m - r)(m - r - 1)}{r(r + 1)}, \qquad P_5^{(r, s)}(m) := \frac{(1 - m)(m - r)(m - r - 1)(m - s)(m - s - 1)}{r(r + 1) s(s + 1)}.$$
   Then $P_3^{(r)}(0) = P_5^{(r,s)}(0) = 1$ and $P_3^{(r)}(m), P_5^{(r,s)}(m) \le 0$ for **all integers** $m \ge 1$. Consequently,
   $$\mu\bigl(G(V; \delta)\bigr) \;\ge\; \mathbb{E}\bigl[P_3^{(r)}(C_T)\bigr], \qquad \mu\bigl(G(V; \delta)\bigr) \;\ge\; \mathbb{E}\bigl[P_5^{(r, s)}(C_T)\bigr].$$

#### Proof
In any forest $F = T[A(t)]$, the number of vertices minus the number of edges equals the number of connected components $c(F) \ge 0$, which is $0$ iff $A(t) = \emptyset$. Picking one representative vertex from each connected component of $T[A(t)]$ yields an independent set in $T$ of size $c(T[A(t)])$, proving $C_T(t) \le \alpha(T)$ (attained whenever $A(t)$ is an independent set). For any integer $m \ge 1$ and integer $k \ge 2$, $(m - k)(m - k - 1) \ge 0$ (no integer lies strictly between $k$ and $k + 1$) and $1 - m \le 0$, so $P_3^{(r)}(m), P_5^{(r,s)}(m) \le \mathbf{1}_{\{m = 0\}}$ pointwise on $\mathbb{Z}_{\ge 0}$. Integrating over $\mathbb{T}$ gives (2). $\square$

### Corollary 2A (Path-Optimality Eliminating Hub-Shattering)
Over all spanning trees $T$ on $n$ vertices, the worst-case component spike $\alpha(T)$ is **minimized by a spanning path $P_n$**:
$$\alpha(T) \;\ge\; \left\lceil \frac{n}{2} \right\rceil \;=\; \alpha(P_n)$$
(since every tree is bipartite, its larger color class is an independent set of size $\ge \lceil n/2 \rceil$, attained with equality by $P_n$). In contrast, any high-degree hub (such as a star $K_{1, n-1}$ or hub-heavy max-GCD tree) has $\alpha(T)$ up to $n - 1$ and shatters whenever the hub runner is inactive (Check 4: `MaxGCD` shatters to `max = 9`, `best P3 = +0.02755`, whereas a spanning path caps `max = 4 <= 5`, lifts `best P3` $4.8\times$ to `+0.13131`, and hits literal zero slack `P5 = +0.13636 == exact mu(G)`!).

---

## 4. Theorem 3 & Corollary 3A: Exact Universal Lucas-Mod-5 Fibonacci-Chain Theorem (`HYPOTHESIS`)

### Theorem 3 (Exact Universal Lucas-Mod-5 Fibonacci-Chain Theorem — Closing PR #106 Open Question #1)
Let $n \ge 9$, let $0 < v_1 < v_2$ be **arbitrary** positive integers, and define the Fibonacci chain $v_{j+2} := v_{j+1} + v_j$ for $1 \le j \le n - 2$. Set $\varphi := \frac{1 + \sqrt{5}}{2}$, $A := v_2 + \varphi^{-1} v_1$, and
$$t^* \;:=\; \frac{\sqrt{5}}{5 A} \;=\; \frac{\sqrt{5}}{5\bigl(v_2 + \varphi^{-1} v_1\bigr)}.$$
1. **(Universal Tail Loneliness — All $j \ge 2$, All $0 < v_1 < v_2$, Arbitrary Length $n$):** For **every** $j \ge 2$,
   $$\|v_j\, t^*\|_{\mathbb{T}} \;\ge\; 1 - \frac{2}{\sqrt{5}} \;=\; 0.1055728\dots \;>\; \frac{1}{10} \;\ge\; \frac{1}{n + 1}.$$
2. **(Full Chain Certification):** Whenever $\dfrac{v_2}{v_1} \le \dfrac{(n + 1)\sqrt{5}}{5} - \varphi^{-1}$ ($\approx 0.4472\, n$), we also have $\|v_1\, t^*\|_{\mathbb{T}} = v_1 t^* \ge \frac{1}{n+1}$, so $t^*$ (and every rational convergent $t_K \in \mathbb{Q}$ with $|t_K - t^*| \le \frac{0.10557 - \frac{1}{n+1}}{v_n}$) certifies full $\operatorname{LRC}(n)$ unconditionally for the entire chain $v_1, \dots, v_n$!

#### Proof (6 lines)
Let $B := \varphi v_1 - v_2$ and recall the Lucas integers $L_m := \varphi^m + (-\varphi)^{-m} \in \mathbb{Z}$. A direct check at $j = 1, 2$ verifies $v_j = \frac{A\varphi^{j-1} + B(-\varphi)^{-(j-1)}}{\sqrt{5}}$ for all $j \ge 1$. Multiplying by $t^* = \frac{\sqrt{5}}{5A}$ and substituting $\varphi^{j-1} = L_{j-1} - (-\varphi)^{-(j-1)}$ gives the exact identity
$$v_j\, t^* \;=\; \frac{L_{j - 1}}{5} \;+\; c(r)\,(-\varphi)^{-(j - 1)}, \qquad c(r) := \frac{r - 2}{5(1 + \varphi^{-1} r)}, \qquad r := \frac{v_1}{v_2} \in (0, 1).$$
Since $c(r)$ is strictly increasing on $r \in (0, 1)$, we have $-\frac{2}{5} < c(r) < -\frac{1}{5\varphi}$ for **all** $0 < v_1 < v_2$. Moreover, $L_m \bmod 5$ is periodic of period $4$ taking values $\{2, 1, 3, 4\} \pmod 5$ — **never $0$** — so $\|L_{j-1}/5\|_{\mathbb{T}} \ge \frac{1}{5}$ for every $j \ge 1$. Checking each index $j \ge 2$:
- $j = 2$: $v_2 t^* = \frac{\sqrt{5}}{5(1 + \varphi^{-1} r)} \in (\frac{\sqrt{5}}{5\varphi}, \frac{\sqrt{5}}{5}) = (0.2764, 0.4472) \implies \|v_2 t^*\|_{\mathbb{T}} > 0.276$.
- $j = 3$ ($L_2 = 3$): $v_3 t^* = \frac{3}{5} + c(r)\varphi^{-2} \in (0.4472, 0.5528) \implies \|v_3 t^*\|_{\mathbb{T}} > 0.447$.
- $j = 4$ ($L_3 = 4$): $v_4 t^* = \frac{4}{5} - c(r)\varphi^{-3} \in (0.8292, \frac{4}{5} + \frac{2}{5}\varphi^{-3}) = (0.8292, \frac{2}{\sqrt{5}}) \implies \|v_4 t^*\|_{\mathbb{T}} > 1 - \frac{2}{\sqrt{5}} = 0.1055728\dots$.
- $j = 5$ ($L_4 \equiv 2$): $v_5 t^* \equiv \frac{2}{5} + c(r)\varphi^{-4} \in (0.3416, 0.3820) \implies \|v_5 t^*\|_{\mathbb{T}} > 0.341$.
- $j \ge 6$: $|c(r)|\,\varphi^{-(j-1)} < \frac{2}{5}\varphi^{-5} = 0.03607$, so $\|v_j t^*\|_{\mathbb{T}} \ge \frac{1}{5} - \frac{2}{5}\varphi^{-5} = 0.16393 > 1 - \frac{2}{\sqrt{5}}$.

Finally, at $j = 1$, $v_1 t^* = \frac{\sqrt{5}}{5(v_2/v_1 + \varphi^{-1})} \in (0, \frac{\sqrt{5}}{5\varphi}) \subset (0, \frac{1}{2})$, which is $\ge \frac{1}{n+1}$ iff $\frac{v_2}{v_1} \le \frac{(n+1)\sqrt{5}}{5} - \varphi^{-1}$. $\square$

### Corollary 3A (General Positive-Recurrence Lacunary Escape)
For any positive resonance chain $P_{j+2} = a_j P_{j+1} + b_j P_j$ ($a_j, b_j \in \mathbb{Z}_{\ge 1}$, $0 < P_1 < P_2$), we have $P_{j+2} \ge P_{j+1} + P_j > 2 P_j$ and $P_k \ge F_k P_1$ for all $k \ge 1$. Thus exponential sublattice volume growth in PR #106 Open Question #1 forces exponential lacunary generator growth ($P_{j+2}/P_j > 2$), exiting Cramer absorption directly into classical lacunary LRC (Barajas–Serra 2008, Perarnau–Serra 2016, `LITERATURE`) — or, for Fibonacci chains, into Theorem 3's exact closed-form Lucas-mod-5 witness!

---

## 5. Exact Computational Verification (`REPRODUCED` / `OBSERVED`)

Run command (zero floating-point trust in assertions; strict warnings enabled):
```bash
python3 -W error research/dec18-coherent-parseval-linear-path-forest-sieve-and-lucas-fibonacci-lrc/check_coherent_parseval_linear_path_forest_sieve_and_lucas_fibonacci_lrc.py
```

| Check | Scope & Exact Result (`0.54s` total) |
| :--- | :--- |
| **Check 1 (Thm 1)** | `140/140` exact `Fraction` matches vs. direct piecewise-constant integration across $g = 2 \dots 6$; `25` strictly negative destructive-interference off-diagonals (e.g. $g = 2, u = 1, v = 5 \mapsto -\frac{1}{90}$); `49/49` exact `0` entries under $q_0 = 5$ zero-error fusion; destructive-interference bonus `0.136364 < 0.166667` on $T = \{1, 5, 11\}$. |
| **Check 2 (Cor 1A)** | At $g = 2, \mu_S = 1/3, \max A = 10^{1000}$: $n = 50 \Rightarrow r = 4 \to \mathbf{10}$ (`20.0%`, `2.5x`); $n = 100 \Rightarrow r = 6 \to \mathbf{19}$ (`19.0%`, `3.2x`); $n = 400 \Rightarrow r = 13 \to \mathbf{76}$ (`19.0%`, `5.8x`). At $n = 100$: $g = 3 \Rightarrow \mathbf{23\%}$, $g = 6 \Rightarrow \mathbf{29\%}$. |
| **Check 3 (Thm 2)** | All-prime $V_{p8} = [7..31]$ with spanning path: $\max C_T = 4 \le \lceil 8/2 \rceil = 4$, $\mathbb{E}[C_T] = 1.43568 > 1$ (fails 1-tree!), yet $\mathcal{H}_3^{(P)} = +0.13993 > 0$ and $\mathcal{H}_5^{(P)} = +0.14198 == \mu(G)$ (**literal zero slack!**). |
| **Check 4 (Cor 2A)** | GCD-rich $V_{\mathrm{gcd}} = [2,4,6,8,12,16,18,24,3,5]$ ($\mu(G) = 0.13636$): Raw $M(t)$ fails every $P_3$ (`-0.07874`), MaxGCD hub shatters to `max = 9` (`P3 = +0.02755`), Star gives `max = 5` (`P3 = +0.08283`), while **Spanning Path** caps `max = 4 <= 5`, lifts `P3 = +0.13131`, and hits literal zero slack `P5 = +0.13636 == mu(G)`! |
| **Check 5 (Thm 3)** | Pure-`Fraction` rationalized convergent $t_{200}$ ($L_{200}/F_{200}$) certifies 5 diverse $n = 30$ Fibonacci chains including ALL-$10^{50}$ near-equal (`min = 0.17082 >= 1/31`) and ALL-$10^{50}$ ratio-$10$ (`min = 0.04212 >= 1/31`, `min_tail = 0.11552 > 0.1055`). |
| **Check 6 (Limits)** | Exact rational root brackets for $x^*(K) = \frac{2+K-\sqrt{K^2+4K}}{4}$ at $g = 2, 3, 6$ (`19.1%`, `22.6%`, `28.3%`). |

---

## 6. Post-PR #112 Open Frontier & Pre-PR #81 Audit Plan (`OPEN QUESTION`)

1. **Updated Small-$g$ Boss-Monster Status:** Combining PR #110 (Theorem 1 + Corollary 3A $q = gp$ up to $\sim 49\%$ odd & sub-$50\%$ $g = 3$), PR #111 (Corollary 1A dyadic bands + Corollary 1B shifted $R_{2p} + \varepsilon$ when $2p \mid v_0$ + Theorem 2 $P_4 = 210$ Primorial Sieve for all $n \ge 76$), and PR #112 (Theorem 1 Coherent Parseval–Bernoulli linear $0\%\text{--}19.1\%$ odd tail at $\max A = 10^{1000}$ + Theorem 2 Spanning-Path Forest Sieve + Theorem 3 Universal Fibonacci-Chain closure), the remaining small-$g$ boss is squeezed down to the narrow band where **$20\%\text{--}49\%$ odd runners** coincide simultaneously with **$2p \mid v$ for every second-octave prime $p$**, **large even spread ratio $v_{\max}(2p)/v_{\min}(2p) > n$**, and **dense small-prime multiplicity**.
2. **Scheduled Next Audit (`Audit #0 + Audit #4`):** PRs #81–#107 were adversarially audited in PRs #90, #100, and #108. Auditing the four load-bearing pre-PR #81 spine PRs (**PR #39, PR #53, PR #55, PR #70**) alongside **PRs #109–#112** will bring the entire 112-PR canonical spine to 100% independent adversarial audit coverage.
