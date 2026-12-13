# Zero-$\pi$ 3-Body Cumulant Bounds, Zero-$\Lambda_2$ Matched-Pair Lonely Runner Theorems, and Degree-5 Negative-$C_2$ Immunity

## Claim status

- **Theorems 1–4 (new analytic results):** `HYPOTHESIS` (unreviewed proof candidates; awaiting independent human mathematical review).
- **Exact rational / integer verifications in `check_zero_lambda2_cumulant_bounds_and_block_lrc.py`:** `REPRODUCED` / `OBSERVED` (100% pure Python `Fraction` / integer arithmetic, zero uncertified floating-point steps).
- **Cited prior work:** `LITERATURE` (snapshot as of December 13, 2026).

---

## Notation and convention

Consistent with PR #22–#26 and the recent dilation-spillover literature (Hu–Jing, October 2026; Perarnau–Serra, 2025), we write $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ for the **$n$ distinct positive moving speeds** relative to a stationary reference runner at speed $0$ (`k = N - 1` in the `N`-total-runner convention, full Lonely Runner threshold $\mathrm{ML}(V) \ge \frac{1}{n + 1}$).

For $\delta \in (0, 1/2)$, set $p := 2\delta$, $X_i(x) := \mathbf{1}_{B(v_i; \delta)}(x)$, $Y_i(x) := X_i(x) - p$, $N_\delta := \sum_{i=1}^n X_i$, and $g(\delta) := \mu(\{N_\delta = 0\})$. We write
$$
C_2 := \sum_{i \ne j} \mathbb{E}[Y_i Y_j], \qquad T_3(V; \delta) := \sum_{\text{distinct } i,j,k} \mathbb{E}[Y_i Y_j Y_k] = 6 \sum_{1 \le i < j < k \le n} T_3(v_i, v_j, v_k;\; \delta),
$$
where $T_3(v_1, v_2, v_3;\; \delta) := \int_{\mathbb{T}} Y_1(x) Y_2(x) Y_3(x)\, dx$ is the centered 3-body cumulant.

---

## Motivation: Removing the $\Lambda_2$ Barrier and Annihilating $C_2$ at Full LRC

PR #25 Theorem 4 and PR #26 Theorem 4 proved explicit full Lonely Runner theorems under uniform $r$-body syzygy avoidance $\Lambda_r(V) \ge C n$, which implies $\Lambda_2(V) \ge C n$ and thus breaks immediately if even a single pair satisfies $v_2 = 2 v_1$ ($\Lambda_2(V) = 2$). Likewise, Bedert's Riesz-product theorem (`arXiv:2511.16636`, Nov 2025) requires full 2-dissociativity (no $\{-2, -1, 0, 1, 2\}$-linear relations of any length, which is violated by any ratio-2 pair $2 v_1 - v_2 = 0$).

PR #26 Theorem 2 showed that the zero-$C_2$ quadratic sieve $Q_{m^*}$ eliminates all pairwise correlations $C_2$ identically, leaving only the centered 3-body cumulant $T_3(V; \delta)$. This note exploits that reduction in four steps:

1. **Theorem 1** proves a completely elementary, **$\pi$-free** symmetric interval-averaging bound on $|T_3(v_1, v_2, v_3;\; \delta)|$ that handles arbitrary low-height pairs (such as $v_2 = 2 v_1$) and yields an exact zero-cancellation criterion ($2\delta g_{ab} \in \mathbb{Z} \implies T_3 = 0$).
2. **Theorem 2** combines $Q_{m^*}$ with Theorem 1 and PR #25's 3-body lattice bound to prove explicit **zero-$\Lambda_2$** Lonely Runner theorems for arbitrary matched-pair / ratio-bounded cluster sets $V = \bigsqcup_{j=1}^m \{a_j q_j, b_j q_j\}$ ($1 \le a_j < b_j \le K$, $\Lambda_2(V) = 2$ everywhere, non-2-dissociated):
   - **Full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ for every even $n \ge 4$** whenever $\Lambda_3^{\mathrm{inter}}(V) \ge 11\, n^2$ and $D_{\mathrm{pair}}(V) \ge 4 K n^3$ (e.g., coprime $q_j \gtrsim \sqrt{K}\, n^{3/2}$);
   - **Linear-scale bounds smashing $\frac{1}{\sqrt{2}\,n}$** ($\mathrm{ML}(V) > \frac{3}{4n}, \frac{4}{5n}, \frac{9}{10n}, \frac{19}{20n}$) at linear inter-block height $\Lambda_3^{\mathrm{inter}}(V) \ge C_3(\alpha)\, n$ and $D_{\mathrm{pair}}(V) \ge C_p(\alpha)\, K n^2$ (coprime $q_j \gtrsim \sqrt{K}\, n$).
3. **Theorem 3** solves the exact rational conic $a_2(u_1, u_2) = 0$ at degree 5 ($\lambda = 2$, $\delta = \frac{1}{n}$), obtaining the explicit rational zero-$C_2$ degree-5 witness $Z_5$ at $(u_1, u_2) = (\frac{65}{116}, -\frac{2}{29})$ with a **constant** Poisson gap $\frac{88}{841} \approx 0.10464 > \frac{1}{10}$ at exact $\delta = \frac{1}{n}$ (compared to $Q_{m^*}$'s $O(1/n)$ gap at $\frac{1}{n + 1}$).
4. **Theorem 4** proves via exact Newton forward-difference polynomial certificates that at exact full LRC $\delta = \frac{1}{n + 1}$, both $R_5$ (for **every** $n \ge 43$) and $Z_5$ (for **every** $n \ge 16$) are **unconditionally immune to arbitrarily negative pairwise correlations $C_2 \ge -np(1 - p)$**, maintaining $a_2(n) > 0$ and a strictly positive floor (limiting to $\frac{2}{81}$ for $R_5$ and $\frac{88}{841}$ for $Z_5$) for **every** speed set $V$ in existence.

---

## Theorem 1 (`HYPOTHESIS`): Exact Zero-$\pi$ Interval-Averaging Bound on $T_3(v_1, v_2, v_3;\; \delta)$

Let $\{v_1, v_2, v_3\} \subset \mathbb{Z}_{>0}$ be three distinct positive integers and $\delta \in (0, 1/2)$. Rescale by $g_{123} := \gcd(v_1, v_2, v_3)$ so that $\gcd(v_1, v_2, v_3) = 1$. For any permutation $\{a, b, c\} = \{1, 2, 3\}$, set
$$
g_{ab} := \gcd(v_a, v_b), \qquad u_a := \frac{v_a}{g_{ab}}, \qquad u_b := \frac{v_b}{g_{ab}},
$$
and let $N_{ab}(\delta)$ denote the number of connected open intervals of $B(u_a; \delta) \cap B(u_b; \delta)$ on $\mathbb{T}$. Then:

1. **Exact interval-count bound:**
   $$
   N_{ab}(\delta) \;\le\; \min\!\Big(u_a + u_b,\;\; 2\delta \max(u_a, u_b) + (1 + 2\delta)\min(u_a, u_b)\Big).
   $$
2. **Exact symmetric zero-$\pi$ cumulant bound:**
   $$
   \big|T_3(v_1, v_2, v_3;\; \delta)\big| \;\le\; \min_{\{a, b, c\} = \{1, 2, 3\}} \left[\Big(N_{ab}(\delta) + 2\delta(u_a + u_b)\Big) \cdot \frac{\{2\delta g_{ab}\}\big(1 - \{2\delta g_{ab}\}\big)}{g_{ab}\, v_c}\right].
   $$
   In particular, using $\{x\}(1 - \{x\}) \le \min(x, \frac{1}{4})$ for all $x \ge 0$,
   $$
   \big|T_3(v_1, v_2, v_3;\; \delta)\big| \;\le\; (1 + 2\delta)(u_a + u_b) \cdot \min\!\left(\frac{2\delta}{v_c},\;\; \frac{1}{4 g_{ab} v_c}\right).
   $$
3. **Exact zero-cancellation criterion:** Whenever $2\delta g_{ab} \in \mathbb{Z}$ for some pairing $\{a, b\}$, we have $\{2\delta g_{ab}\} = 0$ and therefore $T_3(v_1, v_2, v_3;\; \delta) = 0$ identically.

### Proof of Theorem 1

Since $x \mapsto g_{123} x$ preserves Lebesgue measure on $\mathbb{T}$, we may assume $\gcd(v_1, v_2, v_3) = 1$, whence $\gcd(g_{ab}, v_c) = 1$. Fix a pairing $\{a, b, c\} = \{1, 2, 3\}$ and write $g := g_{ab}$.

**Step 1 (Period averaging).** Write $Y_a(x) Y_b(x) = F(g x)$, where $F(y) := (\mathbf{1}_{B(u_a; \delta)}(y) - 2\delta)(\mathbf{1}_{B(u_b; \delta)}(y) - 2\delta)$ is $1$-periodic, so $F(g x)$ is $\frac{1}{g}$-periodic. Averaging $T_3 = \int_{\mathbb{T}} F(g x) Y_c(x)\, dx$ over the $g$ shifts $x \mapsto x + \frac{r}{g}$ ($r = 0, \dots, g - 1$) leaves $F(g x)$ invariant and replaces $Y_c(x)$ by
$$
\overline{Y_c}^{(g)}(x) := \frac{1}{g} \sum_{r=0}^{g-1} \left(\mathbf{1}_{(-\delta, \delta)}\!\left(v_c x + \frac{v_c r}{g}\right) - 2\delta\right) = h_g(v_c x),
$$
where $h_g(y) := \frac{1}{g} \sum_{r=0}^{g-1} (\mathbf{1}_{(-\delta, \delta)}(y + \frac{r}{g}) - 2\delta)$ (using $\gcd(g, v_c) = 1$ to permute residues mod $g$).

**Step 2 (Exact oscillation of the antiderivative of $h_g(v_c x)$).** Write $2\delta g = m + \theta$ with $m \in \mathbb{Z}_{\ge 0}$ and $\theta := \{2\delta g\} \in [0, 1)$. On each period $[0, \frac{1}{g})$ of $h_g$, the function $h_g(y)$ takes the value $\frac{1 - \theta}{g}$ on a single interval of length $\frac{\theta}{g}$ and $-\frac{\theta}{g}$ on the complementary interval of length $\frac{1 - \theta}{g}$, with zero integral over the period. Thus its antiderivative $H_g(t) := \int_0^t h_g(v_c x)\, dx$ is $\frac{1}{g v_c}$-periodic and oscillates over a total range of exactly $\frac{\theta}{g v_c} \cdot \frac{1 - \theta}{g} = \frac{\theta(1 - \theta)}{g^2 v_c}$. Consequently, for **every** interval $I \subset \mathbb{T}$,
$$
\left|\int_I h_g(v_c x)\, dx\right| \le \frac{\theta(1 - \theta)}{g^2 v_c}.
$$

**Step 3 (Interval decomposition on one $\frac{1}{g}$-period).** Because both $F(g x)$ and $h_g(v_c x)$ are $\frac{1}{g}$-periodic,
$$
T_3(v_1, v_2, v_3;\; \delta) = g \int_0^{1/g} \Big(\mathbf{1}_{B(u_a; \delta)}(g x)\mathbf{1}_{B(u_b; \delta)}(g x) - 2\delta \mathbf{1}_{B(u_a; \delta)}(g x) - 2\delta \mathbf{1}_{B(u_b; \delta)}(g x) + (2\delta)^2\Big) h_g(v_c x)\, dx.
$$
The constant term $(2\delta)^2$ integrates to $0$. On $[0, 1/g)$, the indicators $\mathbf{1}_{B(u_a; \delta)}(gx)$ and $\mathbf{1}_{B(u_b; \delta)}(gx)$ consist of $u_a$ and $u_b$ intervals respectively, and their product consists of $N_{ab}(\delta)$ disjoint intervals. Applying Step 2 to each interval and multiplying by $g$ yields
$$
\big|T_3(v_1, v_2, v_3;\; \delta)\big| \le \big(N_{ab}(\delta) + 2\delta(u_a + u_b)\big) \cdot \frac{\theta(1 - \theta)}{g v_c}.
$$
Finally, to bound $N_{ab}(\delta)$, assume WLOG $u_a \le u_b$: (i) every connected component of $B(u_a; \delta) \cap B(u_b; \delta)$ has its left endpoint equal to a left endpoint of either $B(u_a; \delta)$ or $B(u_b; \delta)$, so $N_{ab}(\delta) \le u_a + u_b$; and (ii) each of the $u_a$ arcs of $B(u_a; \delta)$ overlaps an arc $(j/u_b - \delta/u_b, j/u_b + \delta/u_b)$ iff $j$ lies in an open interval of length $2\delta(u_b/u_a + 1)$, which contains at most $2\delta(u_b/u_a + 1) + 1$ integers; summing over $u_a$ arcs gives $N_{ab}(\delta) \le 2\delta u_b + (1 + 2\delta)u_a$. Taking the minimum over all three pairings completes the proof. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Zero-$\Lambda_2$ Explicit Lonely Runner Theorems for Matched-Pair Cluster Speeds

Let $K \ge 2$ and let $V = \bigsqcup_{j=1}^m \{a_j q_j,\; b_j q_j\} \subset \mathbb{Z}_{>0}$ be any $n = 2m$-element speed set consisting of $m$ disjoint ratio-bounded pairs with $\gcd(a_j, b_j) = 1$ and $1 \le a_j < b_j \le K$ (i.e., $q_j = \gcd(a_j q_j, b_j q_j)$; for example, $V = \bigsqcup_{j=1}^m \{q_j, 2 q_j\}$, where **$\Lambda_2(V) = 2$ everywhere** and $V$ is non-2-dissociated). Define:
- the **inter-block 3-body syzygy height** $\Lambda_3^{\mathrm{inter}}(V) := \min R(v_1, v_2, v_3)$ over all triples $\{v_1, v_2, v_3\}$ taking one element from each of three distinct pairs $B_{j_1}, B_{j_2}, B_{j_3}$;
- the **reduced inter-pair scale**
  $$
  D_{\mathrm{pair}}(V) := \min_{\substack{1 \le j \ne k \le m \\ v_c \in B_k}} \frac{q_j v_c}{\gcd(q_j, v_c)^2}.
  $$
(Note that whenever $q_1, \dots, q_m$ are pairwise coprime and $\gcd(q_j, a_k b_k) = 1$, we have $D_{\mathrm{pair}}(V) \ge \min_{j \ne k} q_j q_k \ge q_{\min}^2$.)

### Part A (Full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ for every even $n \ge 4$, with $\Lambda_2(V) = 2$ everywhere)

For **every** even integer $n = 2m \ge 4$:
$$
\Lambda_3^{\mathrm{inter}}(V) \ge 11\, n^2 \quad \text{and} \quad D_{\mathrm{pair}}(V) \ge 4 K\, n^3 \quad \Longrightarrow \quad \mathrm{ML}(V) > \frac{1}{n + 1}.
$$
(For $n = 4$, i.e. $m = 2$, there are zero inter-block triples, so $D_{\mathrm{pair}}(V) \ge 4 K \cdot 4^3 = 256 K$ alone suffices.)

### Part B (Linear-scale bounds smashing $\frac{1}{\sqrt{2}\,n}$, with $\Lambda_2(V) = 2$ everywhere)

For every even $n = 2m \ge n_0$:
$$
\Lambda_3^{\mathrm{inter}}(V) \ge C_3(\alpha)\, n \quad \text{and} \quad D_{\mathrm{pair}}(V) \ge C_p(\alpha)\, K\, n^2 \quad \Longrightarrow \quad \mathrm{ML}(V) > \frac{\alpha}{n},
$$
with exact pure-`Fraction`-certified constants:
- $\alpha = \frac{3}{4}$ ($n \ge 10$): $C_3 = 42$, $C_p = 9$;
- $\alpha = \frac{4}{5}$ ($n \ge 14$): $C_3 = 47$, $C_p = 10$;
- $\alpha = \frac{9}{10}$ ($n \ge 30$): $C_3 = 87$, $C_p = 13$;
- $\alpha = \frac{19}{20}$ ($n \ge 60$): $C_3 = 167$, $C_p = 22$.

### Proof of Theorem 2

Apply the zero-$C_2$ quadratic sieve $Q_{m^*}$ (PR #26 Theorem 2), which eliminates $C_2$ identically regardless of the $m$ low-height pairs $\{a_j q_j, b_j q_j\}$. Every unordered triple $\{v_1, v_2, v_3\} \subset V$ is either:
- an **inter-block triple** (at most $\frac{n(n-2)(n-4)}{6}$ unordered, hence $\le n(n-2)(n-4)$ ordered triples, and $0$ when $n = 4$): by PR #25 Theorem 3(1)–(2) applied to $T_3(v_1, v_2, v_3) = [\mu(B_1 \cap B_2 \cap B_3) - (2\delta)^3] - 2\delta \sum_{i < j} [\mu(B_i \cap B_j) - (2\delta)^2]$, each ordered inter-block triple satisfies
  $$
  T_3(v_1, v_2, v_3;\; \delta) \le (2\delta)^3\, U_3(\delta, \Lambda_3^{\mathrm{inter}}, \eta) + \frac{12 \delta^2}{\Lambda_3^{\mathrm{inter}}};
  $$
- a **pair-block triple** $\{a_j q_j, b_j q_j, v_c\}$ with $v_c \in B_k$ ($k \ne j$, exactly $\frac{n(n-2)}{2}$ unordered, hence $3n(n-2)$ ordered triples): since $\gcd(a_j, b_j) = 1$, we have $\gcd(a_j q_j, b_j q_j) = q_j$ and $g_{123} = \gcd(q_j, v_c)$, so $g_{ab} v'_c = \frac{q_j}{g_{123}} \cdot \frac{v_c}{g_{123}} = \frac{q_j v_c}{\gcd(q_j, v_c)^2} \ge D_{\mathrm{pair}}(V)$ and $a_j + b_j \le 2K - 1 < 2K$. Theorem 1(2) gives
  $$
  \big|T_3(a_j q_j, b_j q_j, v_c;\; \delta)\big| \le (1 + 2\delta)(a_j + b_j) \cdot \frac{1}{4 D_{\mathrm{pair}}(V)} \le \frac{(1 + 2\delta) K}{2 D_{\mathrm{pair}}(V)},
  $$
  so the total contribution of all $3n(n-2)$ ordered pair-block triples is at most $\frac{3}{2} n(n - 2)(1 + 2\delta) \frac{K}{D_{\mathrm{pair}}(V)}$.

**Part A ($\delta = \frac{1}{n + 1}$).** By PR #26 Theorem 2, $g(\frac{1}{n + 1}) > 0$ follows from $T_3(V; \frac{1}{n + 1}) < B_{\mathrm{full}}(n) := \frac{(n-1)(8n-25)}{(n+1)^3}$. At $n = 4$, inter-block triples vanish and $\frac{T_3^{\mathrm{pair}}}{B_{\mathrm{full}}(4)} \le \frac{25}{16 C_p} = \frac{25}{64} < 1$. For all $n \ge 6$:
- $\frac{n(n-2)(n-4)}{(n-1)(8n-25)} < \frac{n}{8}$ (since $(n-1)(8n-25) - 8(n-2)(n-4) = 15n - 39 > 0$ for all $n \ge 3$), so with $\eta = \frac{1}{8n}$ and $\rho_6 = (\frac{6}{7})^2$, the inter-block ratio $\frac{T_3^{\mathrm{inter}}}{B_{\mathrm{full}}(n)}$ is bounded by a decreasing polynomial in $1/n$ whose value at $n = 6$ is certified strictly below $0.75$;
- $\frac{T_3^{\mathrm{pair}}}{B_{\mathrm{full}}(n)} \le \frac{3}{2 C_p} \frac{n-2}{n-1} \frac{n+3}{n} \frac{n+1}{n} \frac{n+1}{8n-25} \le \frac{3}{2 C_p} \cdot 1 \cdot \frac{3}{2} \cdot \frac{7}{6} \cdot \frac{7}{23}$, certified in exact `Fraction` arithmetic so that the sum of both ratios is $\le 0.93459 < 1$ for all $n \ge 6$.

**Part B ($\delta = \frac{\alpha}{n}$).** By PR #26 Theorem 2, $g(\frac{\alpha}{n}) > 0$ follows from $T_3(V; \frac{\alpha}{n}) < B_{\mathrm{lin}}(n, \alpha) = c_0(\alpha) + c_1(\alpha) n^{-1} + c_2(\alpha) n^{-2}$, which for $n \ge n_0$ is bounded below by $c_0 + \min(0, c_1/n_0) + \min(0, c_2/n_0^2)$. Both $T_3^{\mathrm{inter}}$ (with $n$-independent $\delta h_3 = \alpha C_3 / 2$) and $T_3^{\mathrm{pair}} \le \frac{3}{2}(1 + \frac{2\alpha}{n_0})/C_p$ are certified strictly below this lower bound in exact `Fraction` arithmetic. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Rational Conic of Exact Zero-$C_2$ Degree-5 Sieves at Full LRC ($\lambda = 2$)

Consider the degree-5 Hankel sieve family $P_r(a) := -(a - 1)(1 - u_1 a - u_2 a^2)^2 \le \mathbf{1}_{a = 0}$. At Poisson mean $\lambda = 2$ (full LRC scale $\delta = \frac{1}{n}$), the $C_2$-coefficient $a_2(u_1, u_2) = c_2 + 6 c_3 + 24 c_4 + 80 c_5$ vanishes identically along the quadratic curve
$$
-8 u_1^2 + (2 - 116 u_2) u_1 + (16 u_2 - 418 u_2^2) = 0,
$$
whose discriminant factors over $\mathbb{Z}$ as $4(1 + 2 u_2)(1 + 10 u_2)$. Consequently, the rational parametrization
$$
u_2(t) := \frac{t^2 - 1}{10 - 2 t^2}, \qquad u_1(t) := \frac{2 - 116 u_2(t) - \frac{8t}{5 - t^2}}{16} \qquad (t \in \mathbb{Q} \cap (0, 1))
$$
generates an infinite family of exact rational zero-$C_2$ degree-5 sieves at $\lambda = 2$. In particular, at $t = \frac{3}{5}$, the explicit rational witness
$$
Z_5(a) := -(a - 1)\left(1 - \frac{65}{116} a + \frac{2}{29} a^2\right)^2 \le \mathbf{1}_{a = 0}
$$
satisfies $a_2(Z_5;\; \lambda = 2) = 0$ identically and achieves the **constant** full-LRC Poisson gap
$$
\mathbb{E}\big[Z_5(\mathrm{Pois}(2))\big] = \frac{88}{841} \approx 0.104637 > \frac{1}{10} \qquad (\text{vs. } 0 \text{ for degree-3 } Q_{m^*} \text{ at } \lambda = 2).
$$

*(Remark, `OBSERVED`: Numerically scanning all real roots of $a_3(u_1, u_2) = 0$ shows that forcing both $a_2 = 0$ and $a_3 = 0$ simultaneously at degree 5 yields negative Poisson values at $\lambda \in \{1.5, 2.0, 2.5\}$.)*

### Proof of Theorem 3

Substituting the Stirling conversions $c_2 = 2u_1 + 4u_2 - 2u_1^2 - 8u_1 u_2 - 8u_2^2$, $c_3 = 2u_2 - u_1^2 - 10u_1 u_2 - 19u_2^2$, $c_4 = -2u_1 u_2 - 9u_2^2$, $c_5 = -u_2^2$ into $a_2 = c_2 + 6c_3 + 24c_4 + 80c_5 = 0$ yields $-8u_1^2 + (2 - 116 u_2)u_1 + (16 u_2 - 418 u_2^2) = 0$, with discriminant $(2 - 116 u_2)^2 + 32(16 u_2 - 418 u_2^2) = 4 + 48 u_2 + 80 u_2^2 = 4(1 + 2u_2)(1 + 10 u_2)$. Setting $u_2 = \frac{t^2 - 1}{10 - 2t^2}$ gives $1 + 2u_2 = \frac{4}{5 - t^2}$ and $1 + 10 u_2 = \frac{4t^2}{5 - t^2}$, so the discriminant equals $(\frac{8t}{5 - t^2})^2$. Direct rational substitution at $t = \frac{3}{5}$ yields $(u_1, u_2) = (\frac{65}{116}, -\frac{2}{29})$, $a_2 = 0$, and $a_0 = \frac{88}{841}$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Universal Negative-$C_2$ Immunity of $R_5$ and $Z_5$ at Full LRC

For **every** finite speed set $V$ of size $n$ and every $\delta \in (0, 1/2)$,
$$
C_2 = \operatorname{Var}(N_\delta) - n p(1 - p) \ge -n p(1 - p).
$$
Evaluating the centered decomposition $\mathbb{E}[P_r(N_\delta)] = P_r^{\mathrm{indep}}(n, \delta) + a_2(n) C_2 + a_3(n) T_3 + a_4(n) T_4 + a_5(n) T_5$ at exact full LRC $\delta = \frac{1}{n + 1}$ ($p = \frac{2}{n + 1}$):

1. **For $R_5$ ($(u_1, u_2) = (\frac{1}{2}, -\frac{1}{18})$):** For **every** integer $n \ge 43$ and **every** speed set $V$ with $|V| = n$,
   $$
   a_2(n) > 0 \qquad \text{and} \qquad R_5^{\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) + a_2(n)\, C_2 \;>\; 0 \quad \left(\longrightarrow \frac{2}{81} \approx 0.024691\right).
   $$
2. **For $Z_5$ ($(u_1, u_2) = (\frac{65}{116}, -\frac{2}{29})$):** For **every** integer $n \ge 16$ and **every** speed set $V$ with $|V| = n$,
   $$
   a_2(n) > 0 \qquad \text{and} \qquad Z_5^{\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) + a_2(n)\, C_2 \;>\; 0 \quad \left(\longrightarrow \frac{88}{841} \approx 0.104637\right).
   $$

Both threshold integers ($n_0 = 43$ for $R_5$, $n_0 = 16$ for $Z_5$) are sharp (the worst-case floor is $\le 0$ at $n_0 - 1$).

### Proof of Theorem 4

Since $C_2 = \mathbb{E}[(N_\delta - np)^2] - np(1 - p) \ge -np(1 - p)$, whenever $a_2(n) > 0$ we have $P_r^{\mathrm{indep}}(n, \frac{1}{n+1}) + a_2(n) C_2 \ge \mathrm{floor}(n) := P_r^{\mathrm{indep}}(n, \frac{1}{n+1}) - a_2(n) n p(1 - p)$. Clearing denominators, $Q(n) := (n + 1)^5 \mathrm{floor}(n)$ is a polynomial of degree $\le 5$ in $n$, and $A_2(n) := (n + 1)^3 a_2(n)$ is a polynomial of degree $\le 3$ in $n$. Writing $Q(n_0 + m) = \sum_{j=0}^5 (\Delta^j Q)(n_0) \binom{m}{j}$ and $A_2(n_0 + m) = \sum_{j=0}^3 (\Delta^j A_2)(n_0) \binom{m}{j}$, `check_zero_lambda2_cumulant_bounds_and_block_lrc.py` certifies in exact `Fraction` arithmetic that $(\Delta^j Q)(n_0) > 0$ for all $0 \le j \le 5$ and $(\Delta^0 A_2)(n_0) > 0$, $(\Delta^j A_2)(n_0) \ge 0$ for all $0 \le j \le 3$ (at $n_0 = 43$ for $R_5$ and $n_0 = 16$ for $Z_5$), proving positivity for every integer $n \ge n_0$. $\blacksquare$

---

## Literature context and open frontier (as of December 13, 2026)

- **Relation to Bedert (`arXiv:2511.16636`, Nov 2025) and PR #25–#26:** Bedert settles full 2-dissociated speed sets via Riesz products (forbidding $\{-2, -1, 0, 1, 2\}$-relations of any length), and PR #25–#26 Theorem 4 required $\Lambda_2(V) \ge C n$. Theorem 2 breaks that $\Lambda_2$ barrier completely, proving explicit full LRC (and linear-scale bounds up to $\frac{19}{20n}$) on matched-pair cluster sets where **100% of runners satisfy $2 v_1 - v_2 = 0$** ($\Lambda_2(V) = 2$ everywhere).
- **Open problems remaining:**
  1. Extending Theorem 2 from matched pairs (block size $b = 2$) to larger structured blocks $B_j = q_j A_j$ ($b \ge 3$) by applying $Q_{m^*}$ or $\mathcal{H}_5$ to the **deduplicated** Farey multiplicity $M_\delta$ (so intra-block shared centers do not inflate $T_3$).
  2. Combining the negative-$C_2$ immunity of $Z_5$ (Theorem 4, valid for all $n \ge 16$ with gap $\to \frac{88}{841} > \frac{1}{10}$) with 3-, 4-, and 5-body cumulant bounds to remove the quadratic scaling in Theorem 2A and push matched-pair full LRC down to linear scale.
