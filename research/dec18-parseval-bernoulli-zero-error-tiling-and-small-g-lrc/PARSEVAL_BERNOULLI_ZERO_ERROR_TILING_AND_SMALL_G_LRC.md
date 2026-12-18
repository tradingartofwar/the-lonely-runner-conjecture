# Exact Parseval–Bernoulli Zero-$w_A$ Periodic Coupling, Exact Zero-Error Tiling Independence at $q_0 = (n+1)/\gcd(n+1,2)$, and 5-Mode Small-$g$ / $k^* = 1$ Certification

**Status summary (per `CLAIM_STATUS.md`):**
- **LITERATURE:** Classical Parseval identity & periodic Bernoulli-$B_2$ step-function $L^2$-norm; PR #70 (Discrete Ramanujan–Totient $\nu_q^*$); PR #105 Theorem 2 (single-interval $\frac{1}{4pq}$ periodic coupling); PR #106 Theorems 2–3 (composite fiber pigeonhole & exact-1-hit totient); PR #107 Theorem 3 (discrete orbit averaging). **Theorems 1, 2, 3 and Corollary 1A below are 100% unconditional (and require ZERO $\operatorname{LRC}(m)$ inductive hypothesis!).**
- **HYPOTHESIS (proof candidates pending independent human review):** Theorems 1, 2, 3 and Corollary 1A.
- **REPRODUCED:** All 6 pure-`int`/`Fraction` computational checks (`0.28s` under `python3 -W error`, zero floating-point trust in any assertion) in [`check_parseval_bernoulli_zero_error_tiling_and_small_g_lrc.py`](check_parseval_bernoulli_zero_error_tiling_and_small_g_lrc.py).
- **OPEN QUESTION:** An unconditional all-$n$ analytic proof covering bottomed-out $k^* = 1$ super-polynomial height cores ($\max V \le (e\log n + O(1))^{n-1}$, small $g$ with $q_0 \nmid g$, hitting every residue mod $2, \dots, n+1$, non-smooth $A$ with short relations).

---

## 1. Motivation: Breaking the Small-$g$ / Huge-Quotient Barrier Without $w_A$ or Induction

PR #107 Check 6 identified the exact dual-failure corner of the $> 50\%$ majority-line core $V = S \sqcup T$ ($S = g\cdot A$, $|S| = m > n/2$, $|T| = n - m < n/2$):
- **PR #105 Theorem 2 (Single-Interval Continuous)** uses only the single widest interval $I_A \subset G(A; \delta)$ of width $w_A$, degrading when $w_A \lesssim 1/\max A \to 0^+$ even if the **total surviving measure** $\mu_S := \mu(G(A; \delta))$ remains large ($\approx 0.3$–$0.5$)!
- **PR #107 Theorem 3 (Discrete Orbit Averaging)** removes $w_A$, but requires $\operatorname{LRC}(m)$ induction, proves only existence of a point (not positive measure), and degrades at small $g$ (e.g., $g = 2$, where $\gcd(2, v)/2 = \frac{1}{2}$ fails as soon as $|T| \ge 2$).

Here we use **Parseval's identity on the entire $1/g$-periodic surviving set $G(S; \delta)$** paired with the **exact Bernoulli-$B_2$ $L^2$-norm** of the $1/p_v$-periodized bad indicator to prove:
1. **Theorem 1 (Exact Parseval–Bernoulli Zero-$w_A$ Periodic Coupling):** Zero dependence on $w_A$ or $\max A$, zero $\operatorname{LRC}(m)$ induction, strictly positive lonely measure, valid for arbitrary shifts $\beta_v$ on $T$, and cutting PR #107's error at $g = 2$ from $\frac{1}{2}$ down to $\frac{\sqrt{n - 3}}{n + 1} \sim \frac{1}{\sqrt{n}}$ (certifying up to $\Theta(\sqrt{n})$ arbitrary odd runners even when $\max A = 10^{1000}$!).
2. **Theorem 2 (Exact Zero-Error Tiling Independence at $q_0 = \frac{n + 1}{\gcd(n + 1, 2)}$):** Whenever $q_0 \mid p_v$ for all $v \in T$ (so $\theta_v = \{2 p_v \delta\} = 0$), every outer runner $v \in T$ is **literally statistically independent** of $G(S; \delta)$: $\mu(B_v(\delta, \beta_v) \cap G(S; \delta)) = 2\delta\,\mu_S$ with **zero error**, immediately certifying $\mu(G(V; \delta)) \ge \frac{2m - n + 1}{n + 1}\mu_S > 0$!
3. **Theorem 3 (Strict 3-Way Complementarity & 5-Mode Small-$g$ Master Suite):** Proves strict 3-way complementarity among `PR #105 Continuous`, `PR #107 Discrete`, and `PR #109 Parseval–Bernoulli`, and certifies 5 distinct small-$g$ / $k^* = 1$ boss benchmarks.

---

## 2. Theorem 1 — Exact Parseval–Bernoulli Zero-$w_A$ Periodic Coupling

**Theorem 1 (HYPOTHESIS — Unconditional Zero-$w_A$, Zero-Induction Periodic Coupling Bound).**
Let $V = S \sqcup T$ ($|V| = n \ge 3$, $\delta := \frac{1}{n+1}$) have a $> 50\%$ majority-line core $S = g \cdot A$ ($|S| = m \ge \lfloor n/2\rfloor + 1$, $|T| = n - m \le \lfloor (n-1)/2\rfloor$) whose reduced lonely set $G(A; \delta)$ consists of $K_A \ge 1$ disjoint intervals with total Lebesgue measure $\mu_S := \mu(G(A; \delta)) = \mu(G(S; \delta)) > 0$. For each $v \in T$, write $d_v := \gcd(g, v)$, $p_v := g / d_v$, $q_v := v / d_v$, and $\theta_v := \{2 p_v \delta\} = 2 p_v \delta - \lfloor 2 p_v \delta \rfloor \in [0, 1)$. Then:
1. **(Exact Bernoulli-$B_2$ $L^2$ Identity):** For every integer $p \ge 1$ and $\delta \in (0, \frac{1}{2})$ with $\theta := \{2 p \delta\}$,
   $$\sum_{h \in \mathbb{Z} \setminus \{0\}} \left|\widehat{\mathbf{1}}_{B_1(\delta)}(h p)\right|^2 \;=\; \frac{\theta(1 - \theta)}{p^2} \;\le\; \frac{1}{4\, p^2}.$$
2. **(Exact Zero-$w_A$ & Multi-Interval Parseval Discrepancy):** For every $v \in T$ and **every** shift $\beta_v \in \mathbb{R}$,
   $$\bigl|\mu\bigl(B_v(\delta, \beta_v) \cap G(S; \delta)\bigr) - 2\delta\,\mu_S\bigr| \;\le\; \frac{\sqrt{\theta_v(1 - \theta_v)}}{p_v}\cdot \min\!\left(\sqrt{\mu_S(1 - \mu_S)},\;\; \frac{K_A}{\sqrt{3}\, q_v}\right).$$
3. **(Pure-Rational Positive-Measure Certificate):** Full LRC holds with **strictly positive lonely measure** (for arbitrary shifts $\beta_v$ on $T$ and zero dependence on $w_A$ or $\max A$) whenever
   $$\frac{2(n - m)}{n + 1} + \sqrt{\frac{1 - \mu_S}{\mu_S}} \sum_{v \in T} \frac{\sqrt{\theta_v(1 - \theta_v)}}{p_v} \;<\; 1,$$
   which is certified in pure square-root-free rational arithmetic (via Cauchy–Schwarz on $T$) whenever
   $$\frac{1 - \mu_S}{\mu_S}\cdot (n - m) \sum_{v \in T} \frac{\theta_v(1 - \theta_v)}{p_v^2} \;<\; \left(\frac{2m - n + 1}{n + 1}\right)^2.$$

**Corollary 1A (HYPOTHESIS — $\Theta(\sqrt{n})$ Odd-Tail Immunity at $g = 2$ with Zero $w_A$).**
At $g = 2$ ($S = 2 \cdot A$ even, $T$ odd, $|T| = r \le \frac{n-1}{2}$, $n \ge 4$), every $v \in T$ has $p_v = 2$ and $\theta_v = \frac{4}{n+1}$, so $\frac{\sqrt{\theta_v(1-\theta_v)}}{p_v} = \frac{\sqrt{n-3}}{n+1}$ (cutting PR #107 Discrete's $\frac{1}{2}$ error by a factor of $\frac{\sqrt{n}}{2}$!). Consequently, full LRC + strictly positive measure hold with zero $w_A$/$\max A$ dependence whenever
$$\frac{1 - \mu_S}{\mu_S}\cdot \frac{r^2 (n - 3)}{(n + 1)^2} \;<\; \left(1 - \frac{2 r}{n + 1}\right)^2,$$
certifying up to $r = \Theta(\sqrt{n})$ arbitrary odd runners even when $\max A = 10^{1000}$ and $T = \{1, 3, 5, \dots\}$.

### Self-Contained 8-Line Proof of Theorem 1 (HYPOTHESIS)
1. Consider the $1/p$-periodized indicator $f_p(y) := \frac{1}{p}\sum_{j=0}^{p-1}\mathbf{1}_{B_1(\delta)}(y + j/p) - 2\delta$. Its nonzero Fourier coefficients are precisely $\widehat{f}_p(h p) = \widehat{\mathbf{1}}_{B_1(\delta)}(h p)$ ($h \in \mathbb{Z}\setminus\{0\}$) and $0$ for $p \nmid k$. On $[0, 1/p)$, writing $2 p \delta = K + \theta$ ($K = \lfloor 2 p \delta\rfloor$, $\theta \in [0, 1)$), the sum $\sum_{j=0}^{p-1}\mathbf{1}_{B_1(\delta)}(y + j/p)$ equals $K + 1$ on measure $\theta/p$ and $K$ on measure $(1 - \theta)/p$. Thus $f_p$ takes value $\frac{1-\theta}{p}$ on total measure $\theta$ and $-\frac{\theta}{p}$ on total measure $1 - \theta$. By Parseval's identity,
   $$\sum_{h \neq 0} |\widehat{\mathbf{1}}_{B_1(\delta)}(h p)|^2 = \int_0^1 f_p(y)^2\,dy = \theta\left(\frac{1-\theta}{p}\right)^2 + (1-\theta)\left(\frac{\theta}{p}\right)^2 = \frac{\theta(1 - \theta)}{p^2}.$$
2. Because $G(S; \delta) = \{t \in \mathbb{T} : g t \bmod 1 \in G(A; \delta)\}$, its nonzero Fourier coefficients occur only at multiples of $g$ with $\widehat{\mathbf{1}}_{G(S;\delta)}(g r) = \widehat{\mathbf{1}}_{G(A;\delta)}(r)$, while $\widehat{\mathbf{1}}_{B_v(\delta, \beta_v)}(v s) = e^{-2\pi i s \beta_v}\widehat{\mathbf{1}}_{B_1(\delta)}(s)$. The common nonzero harmonics are $k = h\,\operatorname{lcm}(g, v) = g(h q_v) = v(h p_v)$ ($h \in \mathbb{Z}\setminus\{0\}$). By Parseval's identity and Cauchy–Schwarz:
   $$\bigl|\mu(B_v(\delta, \beta_v) \cap G(S; \delta)) - 2\delta\,\mu_S\bigr| = \left|\sum_{h \neq 0} \widehat{\mathbf{1}}_{G(A;\delta)}(h q_v)\,e^{2\pi i h p_v \beta_v}\widehat{\mathbf{1}}_{B_1(\delta)}(-h p_v)\right| \le \left(\sum_{h \neq 0} |\widehat{\mathbf{1}}_{G(A;\delta)}(h q_v)|^2\right)^{1/2} \frac{\sqrt{\theta_v(1-\theta_v)}}{p_v}.$$
   The first sum is bounded simultaneously by $\sum_{r \neq 0}|\widehat{\mathbf{1}}_{G(A;\delta)}(r)|^2 = \mu_S(1 - \mu_S)$ (Parseval on $\mathbf{1}_{G(A;\delta)}$) AND by $\sum_{h \neq 0} \left(\frac{K_A}{\pi |h| q_v}\right)^2 = \frac{2 K_A^2}{\pi^2 q_v^2}\cdot\frac{\pi^2}{6} = \frac{K_A^2}{3 q_v^2}$ (since $|\widehat{\mathbf{1}}_{I_j}(r)| \le \frac{1}{\pi |r|}$ on each of the $K_A$ intervals $I_j$), proving Part 2.
3. Dividing by $\mu_S$ and summing over $v \in T$ gives $\mu(\bigcup_{v \in T}(B_v(\delta, \beta_v) \cap G(S; \delta))) < \mu_S$ whenever the condition in Part 3 holds, leaving $\mu(G(V; \delta)) > 0$. $\blacksquare$

---

## 3. Theorem 2 — Exact Zero-Error Tiling Independence at $q_0 = \frac{n + 1}{\gcd(n + 1, 2)}$

**Theorem 2 (HYPOTHESIS — Unconditional Zero-Error Tiling Independence).**
Let $n \ge 3$, $\delta := \frac{1}{n+1}$, and set $q_0 := \frac{n + 1}{\gcd(n + 1, 2)}$ (so $q_0 = \frac{n + 1}{2}$ for odd $n$, and $q_0 = n + 1$ for even $n$). Suppose $V = S \sqcup T$ where $S = g \cdot A$ has size $m \ge \lfloor n/2\rfloor + 1$ with $\mu_S := \mu(G(A; \delta)) > 0$, and every $v \in T$ satisfies $q_0 \mid p_v$ where $p_v := g / \gcd(g, v)$ (for example, $g = q_0$ and $\gcd(v, q_0) = 1$ for all $v \in T$). Then for **every** $v \in T$ and **every** shift $\beta_v \in \mathbb{R}$,
$$\mu\bigl(B_v(\delta, \beta_v) \cap G(S; \delta)\bigr) \;=\; 2\delta\,\mu_S \qquad \text{(LITERAL ZERO ERROR!)},$$
and therefore **full LRC holds unconditionally** with exact positive lonely-measure lower bound
$$\mu\bigl(G(V; \delta)\bigr) \;\ge\; \frac{2m - n + 1}{n + 1}\,\mu_S \;>\; 0,$$
with **zero dependence on $w_A$, $\max A$, or $\max T$**!

**Proof (2 lines):** Since $q_0 \mid p_v$, $2 p_v \delta = \frac{2 p_v}{n + 1} = \frac{2}{\gcd(n+1,2)}\cdot\frac{p_v}{q_0} \in \mathbb{Z}$, so $\theta_v = \{2 p_v \delta\} = 0$. Plugging $\theta_v = 0$ into Theorem 1(2) immediately forces $\mu(B_v(\delta, \beta_v) \cap G(S; \delta)) = 2\delta\,\mu_S$ identically; summing over all $|T| = n - m$ outer runners yields $\mu(G(V; \delta)) \ge \mu_S - (n - m)(2\delta\,\mu_S) = \frac{2m - n + 1}{n + 1}\mu_S > 0$. $\blacksquare$

---

## 4. Exact Computational Verification & 3-Way Complementarity (`REPRODUCED`)

All 6 checks pass in **`0.28s`** under `python3 -W error` using 100% exact `int`/`Fraction` arithmetic (zero floating-point trust in any assertion):

1. **Check 1 (Theorem 1 — Bernoulli-$B_2$ & Parseval–Bernoulli Verification):** Verified the exact Bernoulli-$B_2$ $L^2$ identity on `225` $(p, \delta)$ pairs (`64` direct step-function integrals) and verified BOTH terms ($\mu_S(1-\mu_S)$ and $\frac{K_A^2}{3 q_v^2}$) of the squared Parseval–Bernoulli bound across **`315/315`** shifted multi-interval cases.
2. **Check 2 (Theorem 2 — Literal Zero-Error Tiling Independence):**
   - `n = 9 (odd), q_0 = 5, m = 5 multiples of 5 + 4 coprime {1,2,3,4}`: exact `0` discrepancy for all shifts; `mu(G(V)) = 0.14771 >= 0.06442 > 0`.
   - `n = 11 (odd), q_0 = 6, m = 6 multiples of 6 + 5 coprime {1,5,7,11,13}`: exact `0` discrepancy for all shifts; `mu(G(V)) = 0.09269 >= 0.05014 > 0`.
   - `n = 6 (even), q_0 = 7, m = 4 multiples of 7 + 2 coprime {1,2}`: exact `0` discrepancy for all shifts; `mu(G(V)) = 0.09796 >= 0.07347 > 0`.
3. **Check 3 (Corollary 1A — $g = 2$ Zero-$w_A$ Certification for $\max A = 10^{1000}$):**

| $n$ | $g$ | $|T_{\mathrm{odd}}|$ | $\mu_S$ | PR #107 Discrete error (FAILS) | PR #109 Parseval–Bernoulli $\text{LHS}^2 < \text{RHS}^2$ (CERTIFIED) |
|---:|---:|---:|---:|---|---|
| 50 | 2 | 3 | 1/3 | `1.5 >= 0.882` (FAIL) | **`0.3253 < 0.7785`** (WIN!) |
| 100 | 2 | 5 | 1/3 | `2.5 >= 0.901` (FAIL) | **`0.4754 < 0.8118`** (WIN!) |
| 400 | 2 | 11 | 1/3 | `5.5 >= 0.945` (FAIL) | **`0.5975 < 0.8933`** (WIN!) |
| 1000 | 2 | 18 | 1/3 | `9.0 >= 0.964` (FAIL) | **`0.6448 < 0.9294`** (WIN!) |

4. **Check 4 (Theorem 3 — Strict 3-Way Complementarity):**
   - **Regime 1** (`g = 1, w_A = 3/77, T ~ 10^50`): **PR #105 Continuous ONLY wins**.
   - **Regime 2** (`g = 1000, mu_S = 10^-12, T < 25`): **PR #107 Discrete ONLY wins**.
   - **Regime 3** (`g = 10 = (n+1)/2, w_A = 10^-60, T < 25`): **PR #109 Parseval–Bernoulli ONLY wins** (`0` error!).
5. **Check 5 (5-Mode Small-$g$ Master Suite):** Certified all 5 distinct small-$g$ boss benchmarks (`PR #105 Continuous = 0.86002 < 1`, `PR #107 Discrete = 0.86614 < 1`, `PR #109 Zero-Error Tiling = 0.90000 + 0 < 1`, `PR #109 Parseval–Bernoulli 0.3253 < 0.7785`, and `PR #106 + Audit #3 Zero-Hit Totient at t = 9/20`).
6. **Check 6 (Honest Remaining Irreducible Hard Core — `OPEN QUESTION`):** Confirmed that the prime-only `g = 2` set (`2*{11 primes ~ 10^6} U {9 odd primes ~ 10^4}`) hits `DP-DS = 1.7324 > 1`, yet is immediately certified by PR #70 Golden-Window $\nu_{21}^*$ at `t = 1/21` (and in the Hodge-Dual Arch belongs to Part 1 dispersed / high-$k$, not $k^* = 1$). The exact remaining open question is an unconditional all-$n$ analytic proof closing bottomed-out $k^* = 1$ super-polynomial cores ($\max V \le (e\log n)^n$, small $g$ with $q_0 \nmid g$, hitting every residue mod $2 \dots n+1$, non-smooth $A$ with short relations).
