# Block-Union Sieves, Closed-Form $\pi$-Free $r$-Block Lattice Estimates, and Full Lonely Runner Theorems for Arbitrary Structured Blocks

## Claim status

- **Theorems 1–4 (new analytic results):** `HYPOTHESIS` (unreviewed proof candidates; awaiting independent human mathematical review).
- **Exact rational / integer verifications in `check_block_union_sieves_and_multi_scale_lrc.py`:** `REPRODUCED` / `OBSERVED` (100% pure Python `Fraction` / integer arithmetic, zero uncertified floating-point steps).
- **Cited prior work:** `LITERATURE` (snapshot as of December 13, 2026).

---

## Notation and convention

Consistent with PR #22–#27 and the recent dilation-spillover literature (Hu–Jing, October 2026; Perarnau–Serra, 2025), we write $V \subset \mathbb{Z}_{>0}$ with $|V| = n$ for the **$n$ distinct positive moving speeds** relative to a stationary reference runner at speed $0$ (`k = N - 1` in the `N`-total-runner convention, full Lonely Runner threshold $\mathrm{ML}(V) \ge \frac{1}{n + 1}$).

Suppose $V = B_1 \sqcup B_2 \sqcup \dots \sqcup B_m$ is partitioned into $m$ arbitrary finite blocks of the form $B_j = q_j A_j$, where $q_j \in \mathbb{Z}_{>0}$ is a block scale and $A_j \subset \mathbb{Z}_{>0}$ is an **arbitrary** finite pattern (for example, a tight Wills clock $\{1, 2, \dots, b\}$, a $P$-rough rational box $W_P(M)$ from PR #23/#24, a set of primes, or powers of $2$). For $\delta \in (0, 1/2)$, define the **block-union indicator** and **block-union multiplicity**:
$$
U_j(x) := \mathbf{1}_{\bigcup_{v \in B_j} B(v; \delta)}(x) = F_j(q_j x) \in \{0, 1\}, \qquad \widetilde{N}_\delta(x) := \sum_{j=1}^m U_j(x) \in \{0, 1, \dots, m\},
$$
where $F_j(y) := \mathbf{1}_{\bigcup_{a \in A_j} B(a; \delta)}(y)$ is $1$-periodic on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with Lebesgue measure
$$
\mu_j := \mathbb{E}[U_j] = \int_{\mathbb{T}} F_j(y)\, dy = 2 |A_j| \delta - L_{\mathrm{tot}}(A_j; \delta) \le 2 |A_j| \delta,
$$
and circle connected-component count $I_j(\delta) \le \Phi(A_j) := \#\{\text{distinct reduced fractions } r/a \in [0, 1) : a \in A_j\} \le \sum_{a \in A_j} a$. Crucially, $\{\widetilde{N}_\delta = 0\} = \{N_\delta = 0\}$, so $\mathbb{P}(\widetilde{N}_\delta = 0) = g(\delta)$, while **every intra-block syzygy of every order $r \ge 2$ disappears identically** because each block $B_j$ is collapsed into a single $\{0, 1\}$ random variable $U_j$.

---

## Motivation: Lifting Moment Sieves from Single Runners to Arbitrary Multi-Runner Blocks

PR #25–#27 established explicit full Lonely Runner theorems for:
- individual runners with uniform 4- or 5-body syzygy avoidance ($\Lambda_4 \ge 3761 n$ in PR #25; $\Lambda_5 \ge 122 n$ in PR #26), and
- matched-pair clusters $V = \bigsqcup_{j=1}^m \{a_j q_j, b_j q_j\}$ of block size $b = 2$ (PR #27).

Both approaches break down as soon as a block contains $b \ge 3$ tightly structured runners (such as a Wills block $q_j \{1, 2, \dots, b\}$ where $\Lambda_2 = 2$ and $\Lambda_3 = \Lambda_4 = \Lambda_5 = 1$, or a dense rational box $q_j W_P(M)$ from PR #24), because intra-block shared centers inflate raw 3-body cumulants $T_3$. Passing to the **block-union multiplicity $\widetilde{N}_\delta = \sum_{j=1}^m U_j$** solves this completely in four theorems:

1. **Theorem 1 (Multi-Scale Block-Product Full LRC):** Zero-Fourier, zero-$\pi$ exact error bound on $\big|g(\delta) - \prod_{j=1}^m (1 - \mu_j)\big|$ for arbitrary multi-scale block unions $V = \bigsqcup_{j=1}^m q_j A_j$ (certifying full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ on arbitrary hybrids of Wills clocks, $P$-rough Wall-1 boxes, and primes).
2. **Theorem 2 (Zero-$\pi$ 2-Block Covariance & Closed-Form $\pi$-Free $r$-Block Lattice Estimate):** Generalizes both parts of PR #25 Theorem 3 from single runners ($I_j = 1$) to arbitrary $I_j$-component blocks while simultaneously **sharpening** the $r$-body lattice bound: leaving the $r$-th block unsmoothed and choosing the closed-form optimal width $\eta = \frac{1}{2h}$ eliminates all $\eta$-tuning and all division by $\mu_j$.
3. **Theorem 3 (Global Coordinatewise Monotonicity of $R_5^{\mathrm{indep}}$):** Proves in 4 lines of pure integer arithmetic that for every $m \ge 5$, $\frac{\partial}{\partial \mu_j} R_5^{\mathrm{indep}}(\mu_1, \dots, \mu_m) \le -\frac{877}{10125} < 0$ on the entire cube $[0, \frac{2}{m}]^m$ — so any intra-block overlap $L_{\mathrm{tot}}(B_j; \delta) > 0$ can only *increase* $R_5^{\mathrm{indep}}$.
4. **Theorem 4 (Same-Scale Arbitrary-Block Full LRC at $C_{\mathrm{blk}} = 105$):** Combines $R_5(\widetilde{N}_\delta)$ with Theorems 2–3 to prove that for **every** $m \ge 5$, **every** block size $b \ge 1$, **every** choice of arbitrary block patterns $A_1, \dots, A_m$ ($|A_j| \le b$, zero intra-block syzygy restrictions!), and **every** $m$ distinct scales $q_1 < \dots < q_m$ (which may all lie in the same polynomial interval $[Q, 2Q]$!):
   $$
   \Lambda_5(q_1, \dots, q_m) \ge \mathbf{105}\, m\, I_{\max} \quad \Longrightarrow \quad \mathrm{ML}\!\left(\bigsqcup_{j=1}^m q_j A_j\right) > \frac{1}{m b} \ge \frac{1}{n} > \frac{1}{n + 1}.
   $$
   At $b = 1$ ($I_{\max} = 1$, $m = n$), this also sharpens PR #26 Theorem 4's single-runner constant from $C_5 = 122$ down to **$C_5 = 105$**.

---

## Theorem 1 (`HYPOTHESIS`): Exact Multi-Scale Block-Product Full LRC

Let $V = \bigsqcup_{j=1}^m q_j A_j$ ($m \ge 2$) be any disjoint union of arbitrary finite blocks with scales $q_1, \dots, q_m \in \mathbb{Z}_{>0}$, and let $\delta \in (0, 1/2)$ be such that $\mu_j := \mu(\bigcup_{a \in A_j} B(a; \delta)) \in (0, 1)$ for all $j = 1, \dots, m$. Then
$$
\left|g(\delta) - \prod_{j=1}^m (1 - \mu_j)\right| \;\le\; \sum_{k=2}^m \frac{\mu_k(1 - \mu_k)}{q_k} \left(\sum_{j=1}^{k-1} q_j I_j(\delta)\right) \prod_{r = k + 1}^m (1 - \mu_r).
$$
In particular, whenever every block has $|A_j| \le \frac{n}{2}$ (guaranteeing $\mu_j \le \frac{n}{n + 1} < 1$ at $\delta = \frac{1}{n + 1}$) and
$$
\sum_{k=2}^m \frac{\mu_k}{q_k \prod_{j=1}^{k-1} (1 - \mu_j)} \sum_{j=1}^{k-1} q_j I_j\!\left(\frac{1}{n + 1}\right) < 1,
$$
strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ holds unconditionally.

### Proof of Theorem 1

Set $W_0(x) \equiv 1$ and $W_k(x) := \prod_{j=1}^k (1 - U_j(x))$ for $1 \le k \le m$, so $g(\delta) = \int_{\mathbb{T}} W_m(x)\, dx$. For each $k \ge 1$, write
$$
W_k(x) = (1 - \mu_k) W_{k-1}(x) - W_{k-1}(x)\big(U_k(x) - \mu_k\big).
$$
Setting $E_k := \int_{\mathbb{T}} W_k(x)\, dx - \prod_{j=1}^k (1 - \mu_j)$, we have $E_1 = 0$ and $E_k = (1 - \mu_k) E_{k-1} - \int_{\mathbb{T}} W_{k-1}(x)(U_k(x) - \mu_k)\, dx$. Induction gives $|E_m| \le \sum_{k=2}^m \left|\int_{\mathbb{T}} W_{k-1}(x)(U_k(x) - \mu_k)\, dx\right| \prod_{r=k+1}^m (1 - \mu_r)$.

Now fix $k \ge 2$. Since $U_j(x) = F_j(q_j x)$ is the indicator of $q_j I_j(\delta)$ open intervals on $\mathbb{T}$, its complement $\{1 - U_j = 1\}$ has at most $q_j I_j(\delta)$ connected components. Every left endpoint of a connected component of $\{W_{k-1} = 1\} = \bigcap_{j=1}^{k-1} \{1 - U_j = 1\}$ must be a left endpoint of one of $\{1 - U_j = 1\}$, so $\{W_{k-1} = 1\}$ is a disjoint union of at most $\sum_{j=1}^{k-1} q_j I_j(\delta)$ intervals on $\mathbb{T}$. Meanwhile, $U_k(x) - \mu_k = F_k(q_k x) - \mu_k$ is $\frac{1}{q_k}$-periodic with mean $0$ and positive-part integral $\frac{\mu_k(1 - \mu_k)}{q_k}$ on each period $[0, \frac{1}{q_k})$, so its antiderivative oscillates over a range of at most $\frac{\mu_k(1 - \mu_k)}{q_k}$. Thus for every interval $I \subset \mathbb{T}$, $\left|\int_I (U_k(x) - \mu_k)\, dx\right| \le \frac{\mu_k(1 - \mu_k)}{q_k}$. Summing over the components of $\{W_{k-1} = 1\}$ completes the proof. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Zero-$\pi$ 2-Block Covariance and Closed-Form $\pi$-Free $r$-Block Lattice Estimate

### Part A (Zero-$\pi$ 2-block covariance bound)

For any two blocks $B_1 = q_1 A_1$, $B_2 = q_2 A_2$ and any $\delta \in (0, 1/2)$, set $g_{12} := \gcd(q_1, q_2)$ and $q'_j := q_j / g_{12}$ ($\gcd(q'_1, q'_2) = 1$). Then
$$
\big|\operatorname{Cov}(U_1, U_2)\big| = \big|\mathbb{E}[U_1 U_2] - \mu_1 \mu_2\big| \;\le\; \min\!\left(\frac{I_1 I_2}{4\, q'_1 q'_2},\;\; \frac{I_1 \mu_2}{q'_2},\;\; \frac{I_2 \mu_1}{q'_1}\right).
$$
(For single runners $A_1 = A_2 = \{1\}$, $I_1 = I_2 = 1$ and $\mu_j = 2\delta$, recovering PR #25 Theorem 3(1) identically.)

### Part B (Closed-form $\pi$-free $r$-block syzygy-height lattice estimate, no $\eta$-tuning)

Let $B_1 = q_1 A_1, \dots, B_r = q_r A_r$ ($r \ge 2$) be $r$ blocks with distinct positive scales ordered so $q_1 < q_2 < \dots < q_r$, scale syzygy height $R(q_1, \dots, q_r) := \min\{\|\vec{k}\|_\infty : \vec{k} \in \mathbb{Z}^r \setminus \{0\},\; \sum_{j=1}^r k_j q_j = 0\}$, and $h := \frac{R(q_1, \dots, q_r)}{r - 1} > 1$. Set $\epsilon_j := \frac{I_j(\delta)}{h}$ ($1 \le j \le r - 1$). Then:
1. **Exact componentwise upper bound (no smoothing on the $r$-th block):**
   $$
   \mathbb{E}\!\left[\prod_{j=1}^r U_j\right] \;\le\; \mu_r \prod_{j=1}^{r-1} \left(\mu_j + \frac{2 I_j(\delta)}{h}\right).
   $$
2. **Uniform symmetric discrepancy bounds:** If $\mu_j \le M$ for all $1 \le j \le r$ and $\epsilon := \frac{\max_{1 \le j \le r-1} I_j(\delta)}{h} \le M$, then
   $$
   \mathbb{E}\!\left[\prod_{j=1}^r U_j\right] - \prod_{j=1}^r \mu_j \;\le\; M \Big[(M + 2\epsilon)^{r - 1} - M^{r - 1}\Big],
   $$
   $$
   \prod_{j=1}^r \mu_j - \mathbb{E}\!\left[\prod_{j=1}^r U_j\right] \;\le\; M \Big[(M + \epsilon)^{r - 1} - (M - \epsilon)^{r - 1}\Big].
   $$

### Proof of Theorem 2

**Part A.** Rescaling $x \mapsto g_{12} x$ replaces $(q_1, q_2)$ by $(q'_1, q'_2)$ with $\gcd(q'_1, q'_2) = 1$. Averaging $\int_{\mathbb{T}} (F_1(q'_1 x) - \mu_1)(F_2(q'_2 x) - \mu_2)\, dx$ over $q'_1$-shifts $x \mapsto x + \frac{s}{q'_1}$ replaces $F_2(q'_2 x) - \mu_2$ by $h_{2, q'_1}(q'_2 x)$, where $h_{2, q'_1}(y) := \frac{1}{q'_1} \sum_{s=0}^{q'_1 - 1} (F_2(y + \frac{s}{q'_1}) - \mu_2)$. Writing $F_2$ as the sum of $I_2$ disjoint interval indicators of lengths $L_{2, 1}, \dots, L_{2, I_2}$ (with $\sum_t L_{2, t} = \mu_2$), each interval averages under $\frac{1}{q'_1}$-shifts to a function whose antiderivative on one period oscillates by at most $\frac{\{q'_1 L_{2, t}\}(1 - \{q'_1 L_{2, t}\})}{(q'_1)^2} \le \min(\frac{L_{2, t}}{q'_1}, \frac{1}{4 (q'_1)^2})$. Summing over $t = 1, \dots, I_2$ and rescaling by $q'_2$ bounds $\left|\int_I h_{2, q'_1}(q'_2 x)\, dx\right| \le \min(\frac{\mu_2}{q'_1 q'_2}, \frac{I_2}{4 (q'_1)^2 q'_2})$ for every interval $I \subset \mathbb{T}$. Since both $F_1(q'_1 x)$ and $h_{2, q'_1}(q'_2 x)$ are $\frac{1}{q'_1}$-periodic and $F_1(q'_1 x)$ consists of $I_1$ intervals on $[0, \frac{1}{q'_1})$, integrating over $[0, \frac{1}{q'_1})$ and multiplying by $q'_1$ gives $|\operatorname{Cov}(U_1, U_2)| \le \min(\frac{I_1 I_2}{4 q'_1 q'_2}, \frac{I_1 \mu_2}{q'_2})$. Swapping $1 \leftrightarrow 2$ yields the symmetric third entry $\frac{I_2 \mu_1}{q'_1}$.

**Part B.** Set $\eta := \frac{1}{2h} \in (0, \frac{1}{2})$ and let $K_\eta := \frac{1}{2\eta}\mathbf{1}_{(-\eta, \eta)}$ on $\mathbb{T}$. For each $j \in \{1, \dots, r - 1\}$, write $F_j = \mathbf{1}_{\bigcup_{s=1}^{I_j} J_{j, s}}$ as a disjoint union of $I_j$ open intervals on $\mathbb{T}$.
- **Upper envelope:** Let $F_j^+ := \mathbf{1}_{\bigcup_{s=1}^{I_j} (J_{j, s} + (-\eta, \eta))}$ (at most $I_j$ disjoint intervals, measure $\mu_j^+ \le \mu_j + 2 I_j \eta = \mu_j + \frac{I_j}{h}$) and $\varphi_{j, +} := F_j^+ * K_\eta \ge F_j$.
- **Lower envelope:** Let $F_j^- := \mathbf{1}_{\bigcup_{|J_{j, s}| > 2\eta} J_{j, s}^-}$ where $J_{j, s}^-$ shrinks $J_{j, s}$ by $\eta$ on both ends (at most $I_j$ disjoint intervals, measure $\mu_j^- \in [(\mu_j - \frac{I_j}{h})_+, \mu_j]$) and $\varphi_{j, -} := F_j^- * K_\eta \in [0, F_j]$.

For every $k \ne 0$, $|\widehat{F_j^\pm}(k)| \le \frac{I_j}{\pi |k|}$ and $|\widehat{K_\eta}(k)| \le \frac{1}{2\pi |k| \eta}$, so $|\widehat{\varphi_{j, \pm}}(k)| \le \frac{I_j}{2\pi^2 \eta k^2} = \frac{I_j h}{\pi^2 k^2}$. Because $\prod_{j=1}^{r-1} \varphi_{j, \pm}(q_j x)$ has an absolutely summable Fourier series and $F_r(q_r x) \in L^\infty(\mathbb{T})$ satisfies $|\widehat{F_r}(k_r)| \le \widehat{F_r}(0) = \mu_r$ without smoothing,
$$
\int_{\mathbb{T}} \left(\prod_{j=1}^{r-1} \varphi_{j, \pm}(q_j x)\right) F_r(q_r x)\, dx = \mu_r \prod_{j=1}^{r-1} \mu_j^\pm + \sum_{\vec{k} \in \mathcal{L} \setminus \{0\}} \left(\prod_{j=1}^{r-1} \widehat{\varphi_{j, \pm}}(k_j)\right) \widehat{F_r}(k_r).
$$
As in PR #25 Theorem 3(2), dropping $k_r$ projects $\mathcal{L} := \{\vec{k} \in \mathbb{Z}^r : \sum k_j q_j = 0\}$ injectively onto an $h$-separated subset of $\mathbb{Z}^{r-1}$ (since $q_1 < \dots < q_r$). Partitioning $\mathbb{R}^{r-1}$ into $h$-boxes $B_{\vec{q}}$ (each containing at most one point of $\pi(\mathcal{L})$, with $\vec{0} \in B_{\vec{0}}$) and summing $\sum_{q \ne 0} \frac{I_j h}{\pi^2 ((|q| - \frac{1}{2}) h)^2} = \frac{I_j}{\pi^2 h} \cdot \pi^2 = \frac{I_j}{h}$ bounds the nonzero tail by $\mu_r \big[\prod_{j=1}^{r-1}(\mu_j^\pm + \frac{I_j}{h}) - \prod_{j=1}^{r-1} \mu_j^\pm\big]$.
- For the **upper bound**, adding the main term gives $\mathbb{E}[\prod U_j] \le \mu_r \prod_{j=1}^{r-1}(\mu_j^+ + \frac{I_j}{h}) \le \mu_r \prod_{j=1}^{r-1}(\mu_j + \frac{2 I_j}{h})$. Subtracting $\prod_{j=1}^r \mu_j$ leaves a polynomial in $\mu_1, \dots, \mu_r$ with all nonnegative coefficients, maximized at $\mu_j = M$ by $M[(M + 2\epsilon)^{r-1} - M^{r-1}]$.
- For the **lower bound**, subtracting the tail from $\mu_r \prod_{j=1}^{r-1} \mu_j^-$ gives
  $$
  \prod_{j=1}^r \mu_j - \mathbb{E}\!\left[\prod_{j=1}^r U_j\right] \le \mu_r \left[\left(\prod_{j=1}^{r-1} \mu_j - \prod_{j=1}^{r-1} \mu_j^-\right) + \left(\prod_{j=1}^{r-1}\left(\mu_j^- + \frac{I_j}{h}\right) - \prod_{j=1}^{r-1} \mu_j^-\right)\right].
  $$
  By telescoping using $\mu_j^- \ge (\mu_j - \epsilon)_+$ and $\mu_j \le M$, the first bracket is at most $M^{r-1} - (M - \epsilon)^{r-1}$; by nonnegativity of coefficients and $\mu_j^- \le M$, the second bracket is at most $(M + \epsilon)^{r-1} - M^{r-1}$. Adding the two cancels $M^{r-1}$ and yields $M[(M + \epsilon)^{r-1} - (M - \epsilon)^{r-1}]$. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Global Coordinatewise Monotonicity of $R_5^{\mathrm{indep}}$

Let $R_5(a) := -\frac{1}{324}(a - 1)(a - 3)^2(a - 6)^2 \le \mathbf{1}_{a = 0}$ be the integer-root degree-5 Hankel witness from PR #26 Theorem 3, and for $\vec{\mu} = (\mu_1, \dots, \mu_m) \in [0, 1]^m$ let $R_5^{\mathrm{indep}}(\vec{\mu}) := \mathbb{E}[R_5(\sum_{j=1}^m Z_j)]$ for independent $Z_j \sim \mathrm{Bernoulli}(\mu_j)$. Then for **every** integer $m \ge 5$, every $j \in \{1, \dots, m\}$, and every $\vec{\mu} \in [0, \frac{2}{m}]^m$,
$$
\frac{\partial}{\partial \mu_j} R_5^{\mathrm{indep}}(\vec{\mu}) \;\le\; -\frac{877}{10125} \;<\; 0.
$$
Consequently,
$$
R_5^{\mathrm{indep}}(\mu_1, \dots, \mu_m) \;\ge\; R_5^{\mathrm{indep}}\!\left(\frac{2}{m}, \dots, \frac{2}{m}\right) \qquad \forall\, (\mu_1, \dots, \mu_m) \in \left[0,\; \frac{2}{m}\right]^m.
$$

### Proof of Theorem 3

Let $S^{(-j)} := \sum_{i \ne j} Z_i$. Conditioning on $Z_j$ gives $\frac{\partial}{\partial \mu_j} R_5^{\mathrm{indep}}(\vec{\mu}) = \mathbb{E}[\Delta_+ R_5(S^{(-j)})]$, where $\Delta_+ R_5(a) := R_5(a + 1) - R_5(a)$. Direct evaluation gives $\Delta_+ R_5(0) = -1$, $\Delta_+ R_5(1) = -\frac{4}{81}$, $\Delta_+ R_5(2) = +\frac{4}{81}$, $\Delta_+ R_5(3) = -\frac{1}{27}$, $\Delta_+ R_5(4) = -\frac{1}{81}$, $\Delta_+ R_5(5) = +\frac{4}{81}$; and for all $a \ge 6$, all three factors $(a - 1)$, $(a - 3)^2$, $(a - 6)^2$ are positive and strictly increasing, so $\Delta_+ R_5(a) < 0$. Hence for every integer $a \ge 0$, $\Delta_+ R_5(a) \le \frac{4}{81} - \frac{85}{81}\mathbf{1}_{a = 0}$. Taking expectations gives
$$
\frac{\partial}{\partial \mu_j} R_5^{\mathrm{indep}}(\vec{\mu}) \le \frac{4}{81} - \frac{85}{81} \prod_{i \ne j} (1 - \mu_i) \le \frac{4}{81} - \frac{85}{81}\left(1 - \frac{2}{m}\right)^{m - 1} \le \frac{4}{81} - \frac{85}{81}\left(\frac{3}{5}\right)^4 = -\frac{877}{10125} < 0,
$$
since $m \mapsto (1 - \frac{2}{m})^{m - 1}$ is strictly increasing for $m \ge 3$: setting $x := \frac{2}{m} \in (0, \frac{2}{3})$, the derivative of $(m - 1)\ln(1 - \frac{2}{m})$ with respect to $m$ is $\ln(1 - x) + \frac{x(1 - x/2)}{1 - x} = \sum_{k=3}^\infty x^k(\frac{1}{2} - \frac{1}{k}) > 0$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Same-Scale Arbitrary-Block Full Lonely Runner Conjecture ($C_{\mathrm{blk}} = 105$)

Let $m \ge 5$ and $b \ge 1$ be arbitrary integers, let $A_1, \dots, A_m \subset \mathbb{Z}_{>0}$ be **arbitrary** finite speed sets with $|A_j| \le b$ (no restriction whatsoever on intra-block syzygies of any order), and let $q_1 < q_2 < \dots < q_m$ be $m$ distinct positive scales such that the $m$ blocks $B_j := q_j A_j$ are pairwise disjoint, with total runner count $n := \sum_{j=1}^m |A_j| \le m b$. Let $I_{\max} := \max_{1 \le j \le m} I_j(\frac{1}{m b}) \le \max_{1 \le j \le m} \Phi(A_j)$. Then
$$
\Lambda_5(q_1, \dots, q_m) \;\ge\; \mathbf{105}\, m\, I_{\max} \qquad \Longrightarrow \qquad \mathrm{ML}\!\left(\bigsqcup_{j=1}^m q_j A_j\right) \;>\; \frac{1}{m b} \;\ge\; \frac{1}{n} \;>\; \frac{1}{n + 1}.
$$

**Immediate corollaries:**
1. **Single-runner sharpening ($b = 1$, $I_{\max} = 1$, $m = n$):** $\Lambda_5(V) \ge 105\, n \implies \mathrm{ML}(V) > \frac{1}{n} > \frac{1}{n + 1}$ for **every** $n \ge 5$ (improving PR #26's $C_5 = 122$ and PR #25's $C_4 = 3761$).
2. **Same-scale Wills blocks ($A_j = \{1, 2, \dots, b\}$, $\Lambda_2 = 2$, $\Lambda_3 = \Lambda_4 = \Lambda_5 = 1$ inside every block):** Since $I_j \le \Phi([1..b]) \le \frac{b(b + 1)}{2}$, $\Lambda_5(q_1, \dots, q_m) \ge 53(b + 1)\, n$ (linear in $n$ for fixed $b$!) certifies full LRC $\mathrm{ML}(V) > \frac{1}{n}$.
3. **Same-scale Wall-1 $P$-rough boxes ($A_j = W_P(M)$):** Breaks Wall 1 on same-scale multi-box dilates with zero dependence on $P$-roughness!

### Proof of Theorem 4

Evaluate $g(\delta) \ge \mathbb{E}[R_5(\widetilde{N}_\delta)]$ at $\delta := \frac{1}{m b}$, where $R_5(a) = 1 - a + c_2 a^{\underline{2}} + c_3 a^{\underline{3}} + c_4 a^{\underline{4}} + c_5 a^{\underline{5}}$ with $(c_2, c_3, c_4, c_5) = (\frac{77}{162}, -\frac{23}{162}, \frac{1}{36}, -\frac{1}{324})$. Every block satisfies $\mu_j \le 2 |A_j| \delta \le \frac{2}{m} =: M$. By Theorem 3, the independent main term satisfies
$$
R_5^{\mathrm{indep}}(\mu_1, \dots, \mu_m) \ge R_5^{\mathrm{indep}}\!\left(\frac{2}{m}, \dots, \frac{2}{m}\right) = \frac{1}{9} - \frac{14}{81 m} - \frac{68}{81 m^2} + \frac{184}{81 m^3} - \frac{64}{27 m^4}.
$$
For $C_{\mathrm{blk}} = 105$ and each $r \in \{3, 4, 5\}$, $h_r = \frac{\Lambda_5}{r - 1} \ge \frac{105 m I_{\max}}{r - 1} > 1$, and $\epsilon_r := \frac{I_{\max}}{h_r} \le \tau_r M$ where $\tau_r := \frac{r - 1}{2 C_{\mathrm{blk}}} < 1$ is independent of $m$, $b$, and $I_{\max}$. Bounding $r = 2$ via Theorem 2A ($|\operatorname{Cov}(U_i, U_j)| \le \frac{I_{\max} M}{\Lambda_2} \le \frac{2}{C_{\mathrm{blk}} m^2}$) and $r = 3, 4, 5$ via Theorem 2B (upper for $c_3, c_5 < 0$; symmetric lower deficit for $c_4 > 0$), summing over $m^{\underline{r}} = p_r(m) m^r$ ordered $r$-tuples gives
$$
\mathrm{Err}(m) \le p_2(m) e_2 + p_3(m) e_3 + p_4(m) e_4 + p_5(m) e_5,
$$
where $e_2 = \frac{2 c_2}{C_{\mathrm{blk}}}$, $e_3 = 8(-c_3)[(1 + 2\tau_3)^2 - 1]$, $e_4 = 16 c_4[(1 + \tau_4)^3 - (1 - \tau_4)^3]$, and $e_5 = 32(-c_5)[(1 + 2\tau_5)^4 - 1]$. In `check_block_union_sieves_and_multi_scale_lrc.py`, pure `Fraction` arithmetic certifies:
- for **all $m \ge 50$**: $\frac{1}{9} - \frac{14}{81 \cdot 50} - \frac{68}{81 \cdot 50^2} - \frac{64}{27 \cdot 50^4} - (e_2 + e_3 + e_4 + e_5) \ge 0.000554 > 0$;
- for **each $m \in \{5, 6, \dots, 49\}$**: $R_5^{\mathrm{indep}}(\frac{2}{m}, \dots, \frac{2}{m}) - \mathrm{Err}(m) \ge 0.010830 > 0$.

Hence $g(\frac{1}{m b}) > 0$ for every $m \ge 5$, completing the proof. $\blacksquare$

---

## Literature context and open frontier (as of December 13, 2026)

- **Relation to PR #23–#27, Bedert (`arXiv:2511.16636`, Nov 2025), and Hu–Jing (`arXiv:2610.23790v1`, Oct 2026):** Passing from individual runners to **block-union indicators $U_j = \mathbf{1}_{\bigcup_{v \in B_j} B(v; \delta)}$** lifts the entire moment-sieve framework past arbitrary intra-block structure (Wills clocks, $P$-rough Wall-1 boxes, dense rational boxes) without requiring 2-dissociativity or $\Lambda_2 \ge C n$. Moreover, removing smoothing on the $r$-th block and setting $\eta = \frac{1}{2h}$ simultaneously generalizes and sharpens PR #25 Theorem 3 and PR #26 Theorem 4 (dropping $C_5$ from $122$ to $105$).
- **Open frontier:**
  1. Connecting PR #24's explicit rational-box extraction directly to block-union sieves (Theorem 1 & Theorem 4) when an arbitrary speed set $V$ splits into $m$ extracted rational boxes plus a low-GCD residual set — the missing ingredient is handling *overlapping / correlated* block scales $q_1, \dots, q_m$ (i.e., when $\Lambda_5(q_1, \dots, q_m) < 105 m I_{\max}$, which forces a low-height syzygy among the block scales themselves and therefore merges two or more blocks into a single larger block!).
  2. Formalizing that **recursive block-merging descent** (merge blocks whenever $\Lambda_5(q_1, \dots, q_m)$ fails, tracking how $m$ and $I_{\max}$ evolve) as a potential structural path toward the general Lonely Runner Conjecture.
