# Origin-Excised Tuned-Root Bonferroni Sieves ($Q_5, Q_7$) on Multi-Scale `Check 6B`, Intra-Decade Beat-Note Obstruction, Exact $U_q$ Reduced-Ratio Variance Identity, and Minimal-`L2` Shift Theorem for the Lonely Runner Conjecture

- **Claim status:** Analytic theorems and corollaries are **HYPOTHESIS** (proof candidates pending independent human review); all 6 exact `int`/`Fraction` computational checks are **REPRODUCED** / **OBSERVED** within stated scopes; naive multi-runner block Riesz factorization and high-$\omega$ excess-variance bumps in $U_q$ are explicitly **DISPROVEN** by concrete counterexamples (Theorem 2).
- **Convention:** $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ (equivalently $n + 1$ total runners including a stationary reference runner at speed $0$), all starting at $0$, with loneliness threshold $\delta = \frac{1}{n+1}$.
- **Verifier:** [`check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py`](check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py) (`python3 -B -W error`, 6/6 pure `int`/`Fraction` checks, zero floating-point assertions).

---

## 1. Context and Summary of Results

PR #119 Check 6B identified the uniform-flatness Coprime + Composite Hybrid (`350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5` at $10^{50}$ height, $n = 1000$) defeating raw single-prime fibre-minimum projection across all $11$ primes in $\mathcal{L}_{0, 4}(1000)$. PR #120 and PR #122 then showed three critical structural facts: (i) PR #119's single-decade `V_hybrid` had $v_{\max}/v_{\min} = 5 \le n$ and is immediately cleared by the coherent Archimedean band letter `L3`; (ii) full time-reversal parity splitting on $G_q$ ($q \ge 3$) gives identically equal `even` and `odd` spectra (eliminating parity-splitting on $G_q$); and (iii) across separated decades, multiplicative Riesz products outperform additive runner-adapted bases while doubly-positive $U_q(t) = \sum \cos^{2q}(\pi v_i t)$ satisfies a universal variance floor $\mathrm{Var}(U_q) \ge \mathrm{Var}_{\mathrm{orth}}(U_q)$.

This note builds the **true 4-Decade Multi-Scale `Check 6B`** benchmark ($10^{10}, 10^{20}, 10^{30}, 10^{50}$, $v_{\max}/v_{\min} > 10^{40} \gg n$, defeating `L1`, `L2`, `L3-1band`, `L3-2band`, and PR #119 raw fibre-minimum projection simultaneously) and establishes three clean results:

1. **Theorem 1 (HYPOTHESIS — Origin-Excised Tuned-Root Bonferroni Sieves $Q_5, Q_7$ on $G_{P\ell}$ & $F_\ell(x^*)$):**
   Because $G_{P\ell}$ excises $t = 0$ identically (preventing PR #84's $10^{17}$ origin-spike blowup!), odd-degree tuned-root Bonferroni polynomials $Q_{2d+1}(M; \mathbf{r}) = (1 - M)\prod_{j=1}^d (1 - M/r_j)^2 \le \mathbf{1}_{M=0}$ achieve exact Poisson survival thresholds up to $\lambda_5^*(3, 6) \in [2.72, 2.73)$ and $\lambda_7^*(2, 5, 8) \in [2.98, 2.99)$—smashing past PR #116's Sequential Dawson–Sankoff ceiling $\Lambda^* \approx 1.835$. On **4-Decade Multi-Scale `Check 6B`**:
   - Inside $F_\ell(x^*)$: **`Q5(2, 5) > 0` on `11/11` primes** and **`Q7(2, 4, 7) > 0` on `11/11` primes** (tracking exact lonely density within `< 0.01`);
   - On **full $G_{210\ell}$**: **`Q5(3, 6) > 0` on `9/11` primes** and **`Q7(2, 5, 8) > 0` on `11/11` primes**!
2. **Theorem 2 (HYPOTHESIS / DISPROVEN naive extensions — Intra-Decade Beat-Note Obstruction & Exact Reduced-Ratio $U_q$ Variance Identity):**
   - **Part 2A (Riesz Block Factorization vs. Beat Notes):** While lacunary 1-runner-per-decade Riesz products factorize with zero aliasing ($v_{b+1} > 2d\sum_{j \le b} v_j$), multi-runner decades defeat both single-frequency block factors (zero Fourier correlation with coprime speeds) and per-runner block products (two Decade-2 primes near $10^{20}$ generate a low-frequency beat note $|p_b - p_a| = 36 \ll 10^{10}$ aliasing directly into Decade 1). Conversely, **Nested $J_1$ Archimedean Peeling + PR #74 Gauss–Tent** silences $100\%$ of Decade 1 identically and certifies LRC whenever Decade 1 holds $> 50\%$ of runners (`505/505` silenced, fast-tail sum `< 0.990 < 1`).
   - **Part 2B (Exact Reduced-Ratio Identity for Doubly-Positive $U_q$ Variance):** Proves in 3 lines that $\mathrm{Var}(U_q(V, \mathbf{0})) - \mathrm{Var}_{\mathrm{orth}}(U_q) = 4 \sum_{i < j,\, \max(a_{ij}, b_{ij}) \le q} \sum_{k=1}^{\lfloor q/\max(a_{ij}, b_{ij}) \rfloor} c_{q, k a_{ij}} c_{q, k b_{ij}}$, where $a_{ij} = v_j/\gcd(v_i, v_j)$, $b_{ij} = v_i/\gcd(v_i, v_j)$. Thus high $\omega(v)$ alone (**even $\omega = 7$ with 6 shared primes `{2,3,5,7,11,13}` across $10^{10}..10^{50}$!**) produces **exact `Var / Var_orth = 1.000000` (zero bump)** whenever distinct runners carry distinct large primes $> q$; $U_q$ excess variance is purely a bounded reduced-ratio detector.
3. **Theorem 3 (HYPOTHESIS — Minimal-`L2` Shift Theorem & Single-Even Odd-Majority Corollary):**
   Formalizes the minimal shift $\varepsilon = \frac{\delta}{v_0} = \frac{1}{(n+1)v_0}$ around a 1-hit base point $t_0 = a/q$: $t_0 + \varepsilon$ certifies LRC whenever $(1 + v/v_0)\delta \le \|v t_0\|_{\mathbb{R}/\mathbb{Z}}$ for all $v \in V \setminus \{v_0\}$. Immediately yields the 1-line **Single-Even Odd-Majority Corollary** (any $n$-runner set with $n-1$ odd speeds and one even speed $v_0$ satisfying $\max(V_{\text{odd}}) \le \frac{n-1}{2} v_0$ is lonely at $t = \frac{1}{2} + \frac{1}{(n+1)v_0}$), clearing PR #122's final 3 $n = 6$ sets (`t = 43/84`), $10^{50}$ single-even odd-majority sets ($n = 50$), and `LCM-Bomb` instances ($v_{10} = 232{,}792{,}560$).

---

## 2. Theorem 1 — Origin-Excised Tuned-Root Bonferroni Sieves $Q_{2d+1}$ on $G_{P\ell}$ & $F_\ell(x^*)$ (HYPOTHESIS)

### Statement (HYPOTHESIS)

Let $d \ge 1$ and let $\mathbf{r} = (r_1, \dots, r_d) \in \mathbb{Q}_{>0}^d$ be positive rational roots. Define the odd-degree tuned-root Bonferroni polynomial
$$Q_{2d+1}(M; \mathbf{r}) := (1 - M)\prod_{j=1}^d \left(1 - \frac{M}{r_j}\right)^2 = \sum_{k=0}^{2d+1} c_k(\mathbf{r})\, M_{(k)},$$
where $M_{(k)} := M(M-1)\cdots(M-k+1)$ is the $k$-th falling factorial.

1. **Universal Origin-Excised Lower Bound:** Since $Q_{2d+1}(0; \mathbf{r}) = 1$ and $Q_{2d+1}(M; \mathbf{r}) \le 0$ for every integer $M \ge 1$, for **any** modulus $q = P\ell$ ($P = P_{r_0, r} \ge p_{r+1}$, prime $\ell \ge p_{r+1}$, $P\ell \le p_{r+1}(n+1)$, $P\ell \nmid v$) and **any** fibre $F_\ell(x) \subset G_{P\ell}$:
   $$\frac{\#\{\text{lonely } a \in F_\ell(x)\}}{\ell - 1} \;\ge\; \mathbb{E}_{a \in F_\ell(x)}\!\left[Q_{2d+1}(M_V(a); \mathbf{r})\right] = \sum_{k=0}^{2d+1} c_k(\mathbf{r})\, k!\, \mathbb{E}_{F_\ell(x)}\!\left[\binom{M_V}{k}\right],$$
   and analogously over all of $G_{P\ell}$. Here $\binom{M_V(a)}{k}$ counts exact $k$-tuple mod-$\ell$ collisions of PR #121's fixed integer multiset $Z_{P,\ell}(V; x)$, and **zero origin-spike blowup occurs** because $0 \notin G_{P\ell}$.
2. **Exact Falling-Factorial Poisson Survival Thresholds:** Under $M \sim \mathrm{Poisson}(\lambda)$, $\mathbb{E}[M_{(k)}] = \lambda^k$, so $\mathbb{E}_{\mathrm{Pois}(\lambda)}[Q_{2d+1}(M; \mathbf{r})] = \sum_{k=0}^{2d+1} c_k(\mathbf{r})\,\lambda^k$. Pure-`Fraction` evaluation (Check 1, **REPRODUCED**) certifies:
   - $Q_3(M; 3)$: $> 0$ at $\lambda = 89/50 = 1.78$, $\le 0$ at $179/100$;
   - $Q_5(M; 2, 5)$: $> 0$ at $\lambda = 21/10 = 2.10$, $\le 0$ at $211/100$;
   - $Q_5(M; 3, 6)$: $> 0$ at $\lambda = 68/25 = 2.72$, $\le 0$ at $273/100$;
   - $Q_7(M; 2, 4, 7)$: $> 0$ at $\lambda = 13/5 = 2.60$, $\le 0$ at $261/100$;
   - $Q_7(M; 2, 5, 8)$: $> 0$ at $\lambda = 149/50 = 2.98$, $\le 0$ at $299/100$ (nearly $3\times$ the union bound and $+62\%$ past PR #116's Sequential Dawson–Sankoff ceiling $\Lambda^* \approx 1.835$).

**Proof:** For $M = 0$, $Q_{2d+1}(0; \mathbf{r}) = 1$. For every integer $M \ge 1$, $1 - M \le 0$ while $\prod_{j=1}^d (1 - M/r_j)^2 \ge 0$, so $Q_{2d+1}(M; \mathbf{r}) \le 0 = \mathbf{1}_{M=0}$. Averaging over $a \in F_\ell(x)$ (or $G_{P\ell}$) and expanding in the falling-factorial basis yields Part 1; substituting $\mathbb{E}_{\mathrm{Pois}(\lambda)}[M_{(k)}] = \lambda^k$ yields Part 2. $\square$

---

## 3. Theorem 2 — Beat-Note Obstruction for Multi-Runner Block Riesz Products & Exact $U_q$ Reduced-Ratio Variance Identity (HYPOTHESIS / DISPROVEN naive extensions)

### Part 2A — Lacunary Riesz Factorization vs. Intra-Decade Beat-Note Obstruction & Nested $J_1$ Peeling

1. **Exact Lacunary Factorization (HYPOTHESIS):** If $V = \{v_1 < \dots < v_B\}$ satisfies $v_{b+1} > 2 d \sum_{j=1}^b v_j$ for all $b < B$, and $K_b(t) = 1 + \sum_{1 \le |r| \le d} \widehat{K}_b(r) e^{2\pi i r v_b t} \ge 0$, then every nonzero frequency $\sum_{b=1}^B r_b v_b$ with $|r_b| \le d$ and largest active index $b^*$ satisfies $|\sum_{b=1}^{b^*} r_b v_b| \ge v_{b^*} - d\sum_{j < b^*} v_j > \frac{1}{2} v_{b^*} > 0$. Thus $\int_{\mathbb{T}} \prod_{b=1}^B K_b(t)\,dt = 1$ identically, and for $U_q(t) = \sum_{b=1}^B \cos^{2q}(\pi v_b t)$ (when $v_{b+1} > (2d + q)\sum_{j \le b} v_j$), $\int_{\mathbb{T}} (\prod_b K_b) U_q = \sum_{b=1}^B \int_{\mathbb{T}} K_b(x)\cos^{2q}(\pi x)\,dx$ with zero aliasing.
2. **Intra-Decade Beat-Note Obstruction (`DISPROVEN` naive multi-runner block factorization):** When each decade $V_b$ holds multiple close-together speeds (such as `250` prime multiples in $[10^{20}, 5\cdot 10^{20}]$ in 4-Decade `Multi-Scale Check 6B`):
   - A single-frequency factor $K_b(t) = 1 - \cos(2\pi f_b t)$ has zero Fourier overlap with $\mathbf{1}_{B_v}(t)$ for every $v \in V_b$ with $v \nmid f_b$;
   - A per-runner block product $\prod_{v \in V_b}(1 - \alpha \cos(2\pi v t))$ generates difference frequencies (beat notes) $v_i - v_j$ inside Decade 2 of size $O(10^2) \ll 10^{10}$ (`|p_b - p_a| = 36` in Check 3B!), aliasing directly into Decade 1 and destroying cross-decade factorization.
3. **Nested $J_1$ Archimedean Peeling + PR #74 Gauss–Tent (HYPOTHESIS):** If a coherent slowest decade $V_1 \subset [S_1, \alpha S_1]$ ($\alpha < n$) has size $|V_1| = n_1 > n/2$ and all remaining speeds $V_{\text{fast}} = V \setminus V_1$ satisfy $v \ge S_2$, then on the safe interval $J_1 := [\frac{\delta}{S_1}, \frac{1-\delta}{\alpha S_1}]$ of length $\varepsilon = \frac{1 - (\alpha + 1)\delta}{\alpha S_1}$, every $v \in V_1$ has **zero hits** identically, while PR #74 Theorem 1 (Gauss–Tent density $w_{\mathrm{tent}}$ on $J_1$) certifies $\operatorname{LRC}(n)$ unconditionally whenever
   $$(n - n_1)\left(2\delta + \frac{2\delta^2(1 - 2\delta)}{(1 + 2\delta)(S_2 \varepsilon)^2}\right) < 1.$$
   Check 3C verifies `< 990/1000 < 1` at `n_1 = 505`, `n - n_1 = 495`, $S_1 \sim 10^{10}$, $S_2 \sim 10^{20}$.

### Part 2B — Exact Reduced-Ratio Identity for Doubly-Positive $U_q$ Excess Variance (HYPOTHESIS)

For **any** common-start speed set $V = \{v_1, \dots, v_n\}$ and **any** integer $q \ge 1$, let $c_{q, r} := 2^{-2q}\binom{2q}{q + r}$ ($0 \le r \le q$). For each pair $i < j$, set $a_{ij} := v_j / \gcd(v_i, v_j)$ and $b_{ij} := v_i / \gcd(v_i, v_j)$. Then:
$$\mathrm{Var}\bigl(U_q(V, \mathbf{0})\bigr) - \mathrm{Var}_{\mathrm{orth}}(U_q) \;=\; 4 \sum_{\substack{1 \le i < j \le n \\ \max(a_{ij}, b_{ij}) \le q}} \sum_{k=1}^{\lfloor q / \max(a_{ij}, b_{ij}) \rfloor} c_{q, k b_{ij}}\, c_{q, k a_{ij}}.$$

**Proof (3 lines):** By Parseval's identity and even symmetry $\widehat{U_q}(-m) = \widehat{U_q}(m)$, $\mathrm{Var}(U_q) = 2\sum_{m \ge 1} \bigl(\sum_{i : v_i \mid m,\, m/v_i \le q} c_{q, m/v_i}\bigr)^2$. Expanding the square gives the diagonal $\mathrm{Var}_{\mathrm{orth}}(U_q) = 2n\sum_{r=1}^q c_{q, r}^2$ plus the off-diagonal $4\sum_{1 \le i < j \le n} \sum_{m \ge 1} c_{q, m/v_i} c_{q, m/v_j}$ over common multiples $m = r v_i = s v_j$ with $1 \le r, s \le q$. Since $r v_i = s v_j \iff (r, s) = (k a_{ij}, k b_{ij})$ for an integer $k \ge 1$, valid solutions exist iff $\max(a_{ij}, b_{ij}) \le q$ and $1 \le k \le \lfloor q/\max(a_{ij}, b_{ij}) \rfloor$. (Note $r = m/v_i = k a_{ij}$ and $s = m/v_j = k b_{ij}$; by symmetry of the product $c_{q, k a_{ij}} c_{q, k b_{ij}}$, both indexings are identical.) $\square$

**Consequence (`DISPROVEN` high-$\omega$ excess-variance bump):** $\mathrm{Var}(U_q) > \mathrm{Var}_{\mathrm{orth}}(U_q)$ holds **if and only if** some pair satisfies $\max(v_i, v_j)/\gcd(v_i, v_j) \le q$. In Check 4, a 4-decade high-$\omega$ set where **every** runner has $\omega(v) = 7$ (sharing all 6 primes $\{2, 3, 5, 7, 11, 13\}$, times distinct $10^{10}..10^{50}$ primes) achieves exact `Var / Var_orth = 1.000000` at $q = 4, 8, 16$.

---

## 4. Theorem 3 — Minimal-`L2` Shift Theorem & Single-Even Odd-Majority Corollary (HYPOTHESIS)

### Statement (HYPOTHESIS)

Suppose at a rational base point $t_0 \in \mathbb{T}$, a unique runner $v_0 \in V$ satisfies $\|v_0 t_0\|_{\mathbb{R}/\mathbb{Z}} = 0$ (i.e., $v_0 t_0 \in \mathbb{Z}$), while every other runner $v \in V \setminus \{v_0\}$ satisfies
$$\left(1 + \frac{v}{v_0}\right)\frac{1}{n+1} \;\le\; \|v t_0\|_{\mathbb{R}/\mathbb{Z}}.$$
Then $t^* := t_0 + \frac{1}{(n+1) v_0}$ is an **exact lonely witness** for $V$.

- **Corollary 3A (Single-Even Odd-Majority Closure):** If $V$ consists of $n - 1$ odd speeds and a single even speed $v_0$ satisfying $\max(V_{\text{odd}}) \le \frac{n-1}{2}\, v_0$, then taking $t_0 = \frac{1}{2}$ (where $\|v t_0\| = \frac{1}{2}$ for all odd $v$) certifies $\operatorname{LRC}(n)$ unconditionally at $t^* = \frac{1}{2} + \frac{1}{(n+1) v_0}$.

**Proof:** At $t^* = t_0 + \varepsilon$ with $\varepsilon = \frac{\delta}{v_0}$ ($\delta = \frac{1}{n+1}$), $\|v_0 t^*\| = \|v_0 t_0 + \delta\| = \delta$. For every $v \in V \setminus \{v_0\}$, the triangle inequality gives $\|v t^*\| \ge \|v t_0\| - v\varepsilon = \|v t_0\| - \frac{v}{v_0}\delta \ge \delta$. Substituting $t_0 = \frac{1}{2}$ and $\|v t_0\| = \frac{1}{2}$ gives $(1 + v/v_0)\frac{1}{n+1} \le \frac{1}{2} \iff v \le \frac{n-1}{2} v_0$. $\square$

---

## 5. Exact Verification Summary (`python3 -B -W error`, 6/6 Checks, 6.04s)

| Check | Scope | Result | Status |
|:---|:---|:---|:---|
| **Check 1** | Falling-factorial Poisson thresholds of $Q_3, Q_5, Q_7$ + $1 \le M \le 500$ nonpositivity | Certified `Q5(3,6)` $\in [2.72, 2.73)$, `Q7(2,5,8)` $\in [2.98, 2.99)$ in pure `Fraction` | **REPRODUCED** |
| **Check 2** | 4-Decade `Multi-Scale Check 6B` ($10^{10}..10^{50}$, $v_{\max}/v_{\min} > 10^{40}$, $n = 1000$) | Raw fibre-min fails `11/11`; min-F `Q5(2,5)` & `Q7(2,4,7)` pass **`11/11`** (gap `< 0.01`); full $G_q$ `Q7(2,5,8)` passes **`11/11`** | **REPRODUCED** |
| **Check 3** | Lacunary Riesz gap + Decade-2 beat note + Nested $J_1$ Gauss–Tent (`505` slow + `495` fast) | Beat note `|p_b - p_a| = 36 << 10^{10}` confirmed; $J_1$ silences `505/505`, Gauss–Tent `< 990/1000 < 1` | **REPRODUCED** |
| **Check 4** | Exact $U_q$ reduced-ratio variance identity vs. brute force ($q = 4, 8, 16$) | `0` discrepancies; `V5 = 1.6296`, High-$\omega$ ($\omega = 7$, 6 shared primes) = **`1.000000`** exact, small-ratio `> 1.75` | **REPRODUCED** |
| **Check 5** | Minimal-`L2` on PR #122's final 3 $n = 6$ sets, $10^{50}$ single-even ($n = 50$), & $n = 10$ `LCM-Bomb` | All certified in pure `Fraction` (`t = 43/84`, $t = \frac{1}{2} + \frac{1}{51 v_0}$, $t = \frac{1}{11} + \frac{1}{11 L_{22}}$) | **REPRODUCED** |
| **Check 6** | Ultra-heavy 4-decade `{2,3,5,7}` (`V_ultra`, `load = 3.28`) & `g0 = 7` (`V_g7`, `load = 5.09`) | `V_ultra`: `Q5 < 0`, **`Q7 > 0` (`+0.0404`)**, Drop-Out `H_min = 3 < 12`; `V_g7`: `Q5, Q7 < 0` at $\ell=47$, Drop-Out **`H_min = 0`** at $\ell=11$ | **OBSERVED** |

---

## 6. Honest Remaining Frontier (OPEN)

Check 2 and Check 6 together expose the exact next bridge needed to turn Theorem 1 into a **residue-free all-$n$ theorem** on `Multi-Scale Check 6B`:
- On **concrete instances**, origin-excised $Q_5 / Q_7$ on $F_\ell(x^*)$ and $G_{P\ell}$ crushes 4-decade `Multi-Scale Check 6B` across `11/11` primes with zero blowup, and Small-$\ell$ Zero-Hit Drop-Out covers ultra-heavy composite soups where $\lambda > \lambda_7^*$.
- **Open analytic step (`OPEN`):** Evaluating $\mathbb{E}_{F_\ell(x^*)}[Q_5(M_V)]$ currently computes the exact $2$-to-$5$-tuple mod-$\ell$ collision counts of $Z_{P,\ell}(V; x^*)$ on the given instance. Bounding the $k$-tuple collision counts ($k \le 5$) **analytically across the prime band $\ell \in \mathcal{L}_{r_0, r}(n)$** (or proving that the average of $\mathbb{E}_{F_\ell(x^*)}[Q_5(M_V)]$ over $\ell \in \mathcal{L}_{r_0, r}(n)$ stays strictly positive whenever $Z$ has no massive additive structure) is the exact next step toward a residue-free universal closure of the Multi-Scale Composite Soup archetype.
