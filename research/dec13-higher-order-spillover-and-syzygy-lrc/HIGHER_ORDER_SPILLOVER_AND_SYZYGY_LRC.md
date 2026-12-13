# Higher-Order Discrete-Convex Dilation Spillover, the Quadratic Sieve $Q_4$, and Explicit Syzygy-Height Full Lonely Runner Theorems

## Claim status

- **Theorems 1–4 (new analytic results):** `HYPOTHESIS` (unreviewed proof candidates; awaiting independent human mathematical review).
- **Exact rational / integer verifications in `check_higher_order_spillover_and_syzygy_lrc.py`:** `REPRODUCED` / `OBSERVED` (all identities, LP-duality certificates, finite-$n$ monotonicities, exact sweep-line profiles, and explicit constants verified in pure Python `Fraction` / integer arithmetic with zero uncertified floating-point steps).
- **Cited prior work:** `LITERATURE` (snapshot as of December 13, 2026).

---

## Notation and convention

To keep algebraic formulas aligned with the recent dilation-spillover literature (Hu–Jing, October 2026; Perarnau–Serra, 2025), we write $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ for the **$n$ distinct positive moving speeds** relative to a stationary reference runner at speed $0$. In the repository's default total-runner convention (`N` total runners and `k = N - 1` moving runners), our $n$ corresponds to `k = N - 1`, so the full Lonely Runner Conjecture threshold is
$$
\mathrm{ML}(V) \ge \frac{1}{n + 1}.
$$

For $\delta \in (0, 1/2)$ and $v \in \mathbb{Z}_{>0}$, define the open Bohr set
$$
B(v; \delta) := \{x \in \mathbb{T} : \|v x\|_{\mathbb{T}} < \delta\} = \bigcup_{j=0}^{v-1} \left(\frac{j}{v} - \frac{\delta}{v},\; \frac{j}{v} + \frac{\delta}{v}\right) \subset \mathbb{T} = \mathbb{R}/\mathbb{Z},
$$
the raw multiplicity $N_\delta(x) := \sum_{v \in V} \mathbf{1}_{B(v; \delta)}(x)$, the deduplicated Farey-arc multiplicity $M_\delta(x)$ obtained by keeping only the widest arc (smallest denominator $v$) at each reduced rational center $j/v \in \mathbb{T}$, and the lonely-time measure
$$
g(\delta) := \mu\big(\{x \in \mathbb{T} : N_\delta(x) = 0\}\big) = \mu\big(\{x \in \mathbb{T} : M_\delta(x) = 0\}\big).
$$
Clearly $g(\delta) > 0 \implies \mathrm{ML}(V) > \delta$, and $g$ is nonincreasing on $(0, 1/2)$. We write $a^{\underline{r}} := a(a-1)\cdots(a-r+1)$ for the falling factorial and $(u)_+ := \max(u, 0)$.

---

## Motivation: Breaking the $\frac{1}{\sqrt{2}\,n}$ Pairwise Spillover Wall

In degree-2 dilation spillover (Hu–Jing, `arXiv:2610.23790v1`, Proposition 4.4; and the infinitesimal analysis in PR #22, Theorem 2), monotonicity of $\frac{1}{\delta}\int_{\mathbb{T}} (N_\delta - 1)_+\, dx$ bounds $g(\delta)$ using only first and second moments via $P_2(a) = 1 - a + \frac{1}{2}a^{\underline{2}}$. For independent Poisson coverage of mean $\lambda = 2n\delta$, the derivative of $\frac{1}{\lambda}(1 - \lambda + \frac{1}{2}\lambda^2)$ vanishes at $\lambda^*(2) = \sqrt{2}$, imposing a **hard ceiling** at
$$
\delta^*(2) = \frac{1}{\sqrt{2}\,n} \approx \frac{0.7071}{n} < \frac{1}{n + 1} \qquad (n \ge 3).
$$
No degree-2 dilation argument can ever cross $\frac{1}{\sqrt{2}\,n}$ on generic (nearly independent) speed sets, let alone reach the full Lonely Runner Conjecture threshold $\frac{1}{n + 1}$.

This note breaks that wall in four steps:

1. **Theorem 1** constructs the general discrete-convex dilation spillover hierarchy of arbitrary even degree $d = 2\ell$, proves the underlying circle-dilation monotonicity from scratch in 6 elementary lines (via lifting to $\mathbb{R}$ and greedy $k$-partitioning), proves a degree-3 no-go result, classifies **all** admissible degree-4 spillover polynomials on $(0, \infty)$ via exact LP duality, and establishes that $P_{4, 2}(a) = 1 - a + \frac{1}{2}a^{\underline{2}} - \frac{1}{9}a^{\underline{3}} + \frac{1}{72}a^{\underline{4}}$ is the **unique global degree-4 optimum**, pushing the Poisson ceiling across full LRC to $\lambda^*(4) \approx 2.159582$ ($\delta^* \approx \frac{1.079791}{n} > \frac{1}{n}$). At degree 6, $P_{6, 1, 5}$ reaches $\lambda^* \approx 2.740913$ ($\delta^* \approx \frac{1.370457}{n}$).
2. **Theorem 2** develops the zero-dilation degree-3 quadratic sieve $Q_4(a) = 1 - a + \frac{3}{8}a^{\underline{2}} - \frac{1}{16}a^{\underline{3}} \le \mathbf{1}_{a=0}$ (whose Poisson threshold hits exact $\lambda = 2$, $\delta = \frac{1}{n}$, and whose exact finite-$n$ independent value at $\delta = \frac{1}{n+1}$ is $\frac{(n-1)(n-2)}{2(n+1)^3} > 0$), derives exact centered-correlation $(C_2, T_3, T_4)$ decompositions for $Q_4$ and $P_{4, 2}$, and shows that deduplicated third-order Bonferroni $B_3(M_\delta)$ is exact whenever $M_\delta \le 3$ everywhere.
3. **Theorem 3** proves an exact Bernoulli identity for $r = 2$ and a completely explicit, **$\pi$-free** $r$-body syzygy-height lattice estimate for $\mu\big(\bigcap_{i=1}^r B(v_i; \delta)\big)$ (all $r \ge 2$), where $\pi^2$ cancels identically via $\sum_{j=1}^\infty (2j - 1)^{-2} = \pi^2/8$.
4. **Theorem 4** combines Theorems 1–3 to prove explicit, pure-rational full Lonely Runner theorems under uniform 4-body and 3-body linear syzygy avoidance:
   - $\Lambda_4(V) \ge 3761\,n \implies \mathrm{ML}(V) > \frac{1}{n} > \frac{1}{n + 1}$ for **every** $n \ge 4$ (via $\mathcal{D}_{4, 2}$);
   - $\Lambda_3(V) \ge 20\,n \implies \mathrm{ML}(V) > \frac{3}{4n}$ ($n \ge 10$) and up to $\frac{0.98}{n}$ at $314\,n$ ($n \ge 300$), using **only** 3-body syzygies and zero dilation (via $Q_4$);
   - $\Lambda_3(V) \ge 15\,n^2 \implies \mathrm{ML}(V) > \frac{1}{n + 1}$ for **every** $n \ge 3$ (and $12\,n^2$ for every $n \ge 4$), again with 3-body syzygies alone and zero dilation.

---

## Theorem 1 (`HYPOTHESIS`): Universal Discrete-Convex Dilation Spillover and Exact Global Optimality of $P_{4, 2}$

### Lemma 1.1 (Self-contained circle-dilation monotonicity for all $k \ge 1$)

Let $\mathcal{A}(\delta) = \{I_j(\delta)\}_{j=1}^M$ be any finite family of open arcs $I_j(\delta) = (c_j - \delta r_j, c_j + \delta r_j) \bmod 1$ on $\mathbb{T}$ with fixed centers $c_j \in \mathbb{T}$ and positive weights $r_j > 0$, and let $N_\delta(x) := \sum_{j=1}^M \mathbf{1}_{I_j(\delta)}(x)$. Then for every integer $k \ge 1$, the functional
$$
\Phi_k(\delta) := \frac{1}{\delta} \int_{\mathbb{T}} \big(N_\delta(x) - k\big)_+\, dx
$$
is **nondecreasing** on $\big(0,\; (2 \max_j r_j)^{-1}\big)$.

#### Proof

Since $(a - k)_+ = a - \min(k, a)$ for all $a \in \mathbb{Z}_{\ge 0}$ and $\int_{\mathbb{T}} N_\delta\, dx = 2\delta \sum_{j=1}^M r_j$, we have
$$
\Phi_k(\delta) = 2 \sum_{j=1}^M r_j - \frac{1}{\delta} \int_{\mathbb{T}} \min\big(k, N_\delta(x)\big)\, dx.
$$
Fix $0 < \delta_0 < \delta_1 < (2 \max_j r_j)^{-1}$ and set $\lambda := \delta_1 / \delta_0 > 1$. It suffices to show that
$$
\int_{\mathbb{T}} \min\big(k, N_{\delta_1}(x)\big)\, dx \le \lambda \int_{\mathbb{T}} \min\big(k, N_{\delta_0}(x)\big)\, dx.
$$

For any integer $L \ge 2$, lift $\mathcal{A}(\delta)$ to the finite family of $LM$ intervals on $\mathbb{R}$,
$$
\widetilde{\mathcal{A}}_L(\delta) := \big\{I_{j, m}(\delta) := (m + c_j - \delta r_j,\; m + c_j + \delta r_j) : 1 \le j \le M,\; 0 \le m \le L - 1\big\},
$$
with multiplicity $\widetilde{N}_{L, \delta}(x) := \sum_{e \in E} \mathbf{1}_{I_e(\delta)}(x)$, where $E := \{1, \dots, M\} \times \{0, \dots, L - 1\}$. Because $\delta r_j < 1/2$ for both $\delta \in \{\delta_0, \delta_1\}$, we have $\widetilde{N}_{L, \delta}(x) = N_\delta(x \bmod 1)$ for all $x \in [1, L - 1]$, while $\widetilde{N}_{L, \delta}$ vanishes outside $[-1, L + 1]$. Hence
$$
\int_{\mathbb{R}} \min\big(k, \widetilde{N}_{L, \delta}(x)\big)\, dx = L \int_{\mathbb{T}} \min\big(k, N_\delta(x)\big)\, dx + O_k(1) \qquad (L \to \infty).
$$

**Step 1 (Greedy $k$-partition at radius $\delta_1$).** Order $E$ in nondecreasing order of the left endpoints $l_e(\delta_1)$ of $I_e(\delta_1)$. Partition $E = S_1 \sqcup \dots \sqcup S_k$ greedily: maintain for each class $t \in \{1, \dots, k\}$ the maximum right endpoint $R_t$ of intervals already assigned to $S_t$ (initially $-\infty$), and assign each $e \in E$ to a class $t^*$ minimizing $R_t$. We claim that
$$
\sum_{t=1}^k \mathbf{1}_{\bigcup_{e \in S_t} I_e(\delta_1)}(x) = \min\big(k, \widetilde{N}_{L, \delta_1}(x)\big) \qquad (\forall x \in \mathbb{R}).
$$
The inequality $\le$ holds pointwise for every partition. If strict inequality held at some $x \in \mathbb{R}$, then some class $t_0$ would fail to cover $x$ while (by pigeonhole) some class $t_1$ would contain two distinct intervals $e_a, e_b \in S_{t_1}$ covering $x$, with $e_a$ processed before $e_b$. At the moment $e_b$ was processed, $e_a$ was already in $S_{t_1}$, so $R_{t_1} \ge r_{e_a}(\delta_1) > x$. Because the greedy rule chose $t_1$ over $t_0$, we had $R_{t_0} \ge R_{t_1} > x$ at that moment; hence $S_{t_0}$ already contained an interval $e_c$ processed before $e_b$ (so $l_{e_c}(\delta_1) \le l_{e_b}(\delta_1) < x$) with $r_{e_c}(\delta_1) = R_{t_0} > x$, contradicting that $t_0$ does not cover $x$.

**Step 2 (Componentwise $\lambda$-dilation for each class).** Fix $t \in \{1, \dots, k\}$ and decompose the open set $U_t(\delta_0) := \bigcup_{e \in S_t} I_e(\delta_0)$ into its finitely many disjoint open connected components $J_1, \dots, J_q$, where $J_s = (a_s, b_s)$ has midpoint $m_s = (a_s + b_s)/2$ and length $L_s = b_s - a_s$. Every $I_e(\delta_0) = (c - \rho, c + \rho)$ ($e \in S_t$, $\rho = \delta_0 r_e$) lies inside a unique component $J_s$, whence $a_s \le c - \rho$, $c + \rho \le b_s$, and $2\rho \le L_s$. Therefore
$$
(c + \lambda \rho) - m_s = (c + \rho - m_s) + (\lambda - 1)\rho \le \frac{L_s}{2} + (\lambda - 1)\frac{L_s}{2} = \frac{\lambda L_s}{2},
$$
and symmetrically $m_s - (c - \lambda \rho) \le \lambda L_s / 2$. Thus $I_e(\delta_1) \subset (m_s - \frac{\lambda L_s}{2}, m_s + \frac{\lambda L_s}{2}) =: \lambda \cdot J_s$. Taking the union over $e \in S_t$ yields
$$
\mu\!\left(\bigcup_{e \in S_t} I_e(\delta_1)\right) \le \sum_{s=1}^q \mu(\lambda \cdot J_s) = \lambda \sum_{s=1}^q L_s = \lambda\, \mu\big(U_t(\delta_0)\big).
$$

**Step 3 (Summation and $L \to \infty$).** Summing over $t = 1, \dots, k$ and applying the pointwise upper bound $\sum_{t=1}^k \mathbf{1}_{U_t(\delta_0)} \le \min(k, \widetilde{N}_{L, \delta_0})$ gives
$$
\int_{\mathbb{R}} \min\big(k, \widetilde{N}_{L, \delta_1}\big)\, dx = \sum_{t=1}^k \mu\!\left(\bigcup_{e \in S_t} I_e(\delta_1)\right) \le \lambda \sum_{t=1}^k \mu\big(U_t(\delta_0)\big) \le \lambda \int_{\mathbb{R}} \min\big(k, \widetilde{N}_{L, \delta_0}\big)\, dx.
$$
Dividing by $L$ and letting $L \to \infty$ completes the proof. $\blacksquare$

---

### Statement of Theorem 1

Let $P(a) = 1 - a + \sum_{r=2}^d c_r a^{\underline{r}}$ be a degree-$d$ polynomial ($d \ge 2$). Define its discrete-convex layer weights
$$
w_1 := 2 c_2 - 1, \qquad w_k := \Delta^2 P(k) = P(k + 1) - 2 P(k) + P(k - 1) = \sum_{r=2}^d r(r - 1) c_r (k - 1)^{\underline{r - 2}} \quad (k \ge 2).
$$
Call $P$ **admissible** if $w_1 \ge 0$ and $w_k \ge 0$ for all integers $k \ge 2$.

1. **Universal spillover monotonicity.** For every admissible $P$ and every $a \in \mathbb{Z}_{\ge 0}$,
   $$
   P(a) - \mathbf{1}_{a = 0} = w_1 (a - 1)_+ + \sum_{k=2}^{\infty} w_k (a - k)_+.
   $$
   Consequently, for any finite arc family $\mathcal{A}(\delta)$ with $\delta \max_j r_j < 1/2$ (including both raw $N_\delta$ and deduplicated $M_\delta$), the functional
   $$
   \mathcal{H}_P(\mathcal{A}; \delta) := \widetilde{\mathcal{H}}_P(\mathcal{A}; \delta) - \frac{g(\delta)}{\delta}, \qquad \widetilde{\mathcal{H}}_P(\mathcal{A}; \delta) := \frac{1}{\delta}\left[1 - \int_{\mathbb{T}} N_\delta + \sum_{r=2}^d c_r \int_{\mathbb{T}} N_\delta^{\underline{r}}\right],
   $$
   is **nondecreasing** in $\delta$. In particular, for any $0 < \delta_0 < \delta_1 < (2 \max_j r_j)^{-1}$,
   $$
   g(\delta_0) \ge \delta_0 \Big(\widetilde{\mathcal{H}}_P(\mathcal{A}; \delta_0) - \widetilde{\mathcal{H}}_P(\mathcal{A}; \delta_1)\Big).
   $$
2. **Degree-3 no-go.** For $d = 3$, admissibility forces $c_2 \ge 1/2$ and $c_3 \ge 0$, so for the Poisson functional $H_P(\lambda) := \frac{1}{\lambda}\big(1 - \lambda + \sum_{r=2}^d c_r \lambda^r\big)$ we have $H'_P(\lambda) = -\lambda^{-2} + c_2 + 2 c_3 \lambda \ge -\lambda^{-2} + \frac{1}{2}$. Thus degree 3 cannot improve upon the sharp degree-2 Poisson ceiling $\lambda^*(2) = \sqrt{2}$ ($\delta^* = \frac{1}{\sqrt{2}\,n}$).
3. **Complete global classification at degree 4.** For every integer $m \ge 1$, the extremal polynomial
   $$
   P_{4, m}(a) := 1 - a + \frac{1}{2} a^{\underline{2}} - \frac{1}{3(m + 1)} a^{\underline{3}} + \frac{1}{12 m(m + 1)} a^{\underline{4}}
   $$
   is admissible with $w_1 = 0$ and $w_k = \frac{(k - 1 - m)(k - 2 - m)}{m(m + 1)} \ge 0$ ($\forall k \ge 2$). For every $m \ge 1$, every $\lambda \in \big[\frac{4(m - 1)}{3}, \frac{4m}{3}\big]$, and every admissible degree-4 polynomial $P$, the exact LP-duality identity
   $$
   H'_P(\lambda) - H'_{4, m}(\lambda) = \frac{3\lambda^2 - 8m\lambda + 6m(m + 1)}{12 m(m + 1)}\, w_1 + \frac{\lambda(4m - 3\lambda)}{12 m}\, w_{m + 1} + \frac{\lambda(3\lambda - 4(m - 1))}{12(m + 1)}\, w_{m + 2} \ge 0
   $$
   holds (with strictly positive $w_1$-coefficient for all $\lambda \in \mathbb{R}$, since its discriminant is $-8m^2 - 72m < 0$). Moreover:
   - For all $m \ge 3$ and $\lambda \in [\frac{4(m-1)}{3}, \frac{4m}{3}]$, $H'_{4, m}(\lambda) > 0$, so **no** admissible degree-4 polynomial has $H'_P(\lambda) \le 0$ for any $\lambda \ge \frac{8}{3}$.
   - For $m = 2$, $P_{4, 2}(a) = 1 - a + \frac{1}{2}a^{\underline{2}} - \frac{1}{9}a^{\underline{3}} + \frac{1}{72}a^{\underline{4}}$ satisfies $H''_{4, 2}(\lambda) > 0$ on all of $(0, \infty)$ and $H'_{4, 2}(2) = -\frac{1}{36} < 0$. Hence **$P_{4, 2}$ is the unique global degree-4 optimum on $(0, \infty)$**, attaining the exact degree-4 Poisson ceiling
     $$
     \lambda^*(4) = \lambda^*(P_{4, 2}) \in (2.1595,\; 2.1596) \quad (\approx 2.159582), \qquad \delta^*(4) \approx \frac{1.079791}{n} > \frac{1}{n}.
     $$
4. **Degree-6 extension.** Setting $w_1 = 0$ and $w_k = \frac{(u-1)(u-2)(u-5)(u-6)}{60}$ ($u = k - 1$) yields the admissible degree-6 polynomial $P_{6, 1, 5}$ with $(c_2, c_3, c_4, c_5, c_6) = (\frac{1}{2}, -\frac{1}{6}, \frac{1}{24}, -\frac{1}{150}, \frac{1}{1800})$, satisfying $H'_{6, 1, 5}(2) = -\frac{77}{900} < 0$ and $\lambda^*(P_{6, 1, 5}) \in (2.7409, 2.7410)$ ($\delta^* \approx \frac{1.370457}{n}$). In general, truncating $e^{-a}$ at any even degree $2\ell$ gives $H_{2\ell}(\lambda) \to e^{-\lambda}/\lambda$ and $\lambda^*(2\ell) \to \infty$ as $\ell \to \infty$.

#### Proof of Theorem 1

**Part 1.** Set $f(a) := P(a) - \mathbf{1}_{a = 0}$. Then $f(0) = f(1) = 0$. For any sequence on $\mathbb{Z}_{\ge 0}$ with $f(0) = f(1) = 0$, summation by parts gives $f(a) = \sum_{k=1}^{a-1} (f(k+1) - 2f(k) + f(k-1))(a - k)_+$. For $k = 1$, $f(2) - 2f(1) + f(0) = P(2) = 2c_2 - 1 = w_1$; for $k \ge 2$, $\mathbf{1}_{a=0}$ vanishes on $\{k-1, k, k+1\}$, so $f(k+1) - 2f(k) + f(k-1) = \Delta^2 P(k) = w_k$. Integrating over $\mathbb{T}$ and dividing by $\delta$ yields $\mathcal{H}_P(\mathcal{A}; \delta) = w_1 \Phi_1(\delta) + \sum_{k=2}^\infty w_k \Phi_k(\delta)$, which is nondecreasing by Lemma 1.1. The lower bound on $g(\delta_0)$ follows from $\mathcal{H}_P(\delta_0) \le \mathcal{H}_P(\delta_1)$ and $g(\delta_1) \ge 0$.

**Part 2.** For $d = 3$, $w_k = 2c_2 + 6 c_3 (k - 1) \ge 0$ for all $k \ge 2$ implies $c_3 \ge 0$ (letting $k \to \infty$), and $w_1 = 2c_2 - 1 \ge 0$ gives $c_2 \ge 1/2$.

**Part 3.** For $d = 4$, $w_k = 2c_2 + 6 c_3 (k - 1) + 12 c_4 (k - 1)(k - 2)$. Direct substitution verifies that $P_{4, m}$ has $w_1 = 0$ and $w_k = \frac{(k-1-m)(k-2-m)}{m(m+1)} \ge 0$ (since the numerator is the product of two consecutive integers for every $k \in \mathbb{Z}$). Comparing coefficients of $c_2, c_3, c_4$ and the constant term in
$$
a_1 (2c_2 - 1) + a_m \big(2c_2 + 6 c_3 m + 12 c_4 m(m-1)\big) + a_{m+1} \big(2c_2 + 6 c_3 (m+1) + 12 c_4 (m+1)m\big)
$$
with $H'_P(\lambda) - H'_{4, m}(\lambda)$ yields the unique solution $a_m = \frac{\lambda(4m - 3\lambda)}{12m}$, $a_{m+1} = \frac{\lambda(3\lambda - 4(m-1))}{12(m+1)}$, and $a_1 = \frac{1}{2} - a_m - a_{m+1} = \frac{3\lambda^2 - 8m\lambda + 6m(m+1)}{12 m(m+1)}$, whose signs prove $H'_P(\lambda) \ge H'_{4, m}(\lambda)$ on $[\frac{4(m-1)}{3}, \frac{4m}{3}]$.

For $m \ge 3$ and $\lambda \in [\frac{4(m-1)}{3}, \frac{4m}{3}]$, the convex quadratic $\frac{1}{2} - \frac{2\lambda}{3(m+1)} + \frac{\lambda^2}{4m(m+1)}$ attains its global minimum at $\lambda = \frac{4m}{3}$ with value $\frac{m + 9}{18(m + 1)}$, while $\lambda^{-2} \le \frac{9}{16(m-1)^2}$. At $m = 3$, $\frac{1}{6} > \frac{9}{64}$; at $m = 4$, $\frac{13}{90} > \frac{1}{16}$; and for all $m \ge 5$, $\frac{m+9}{18(m+1)} > \frac{1}{18} > \frac{9}{256} \ge \frac{9}{16(m-1)^2}$. Hence $H'_{4, m}(\lambda) > 0$ for all $m \ge 3$ and $\lambda \ge 8/3$.

For $m = 2$, $H''_{4, 2}(\lambda) = \frac{2}{\lambda^3} - \frac{2}{9} + \frac{\lambda}{12}$. By four-term AM–GM,
$$
\frac{2}{\lambda^3} + 3 \cdot \frac{\lambda}{36} \ge 4 \left(\frac{2}{36^3}\right)^{1/4} > \frac{2}{9},
$$
since $4^4 \cdot 2 \cdot 9^4 = 3{,}359{,}232 > 16 \cdot 36^3 = 746{,}496$. Thus $H'_{4, 2}$ is strictly increasing on $(0, \infty)$ with a unique root $\lambda^*(4) \in (2.1595, 2.1596)$ (checked directly in rational arithmetic).

**Part 4.** Direct evaluation of $w_k$ and $H'_{6, 1, 5}(\lambda)$ (verified in `check_higher_order_spillover_and_syzygy_lrc.py`). $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): The Zero-Dilation Quadratic Sieve $Q_4$, Centered-Correlation Identities, and Deduplicated $B_3(M_\delta)$

1. **Universal degree-3 quadratic sieve.** For every integer $m \ge 2$, the polynomial
   $$
   Q_m(a) := 1 - a + \frac{2(m - 1)}{m^2} a^{\underline{2}} - \frac{1}{m^2} a^{\underline{3}} \equiv -\frac{1}{m^2}(a - 1)(a - m)^2
   $$
   satisfies $Q_m(a) \le \mathbf{1}_{a = 0}$ for all $a \in \mathbb{Z}_{\ge 0}$, with equality at $a \in \{0, 1, m\}$. At $m = 4$,
   $$
   Q_4(a) = 1 - a + \frac{3}{8} a^{\underline{2}} - \frac{1}{16} a^{\underline{3}} \le \mathbf{1}_{a = 0}
   $$
   has Poisson value $Q_4^{\mathrm{Pois}}(\lambda) = \frac{(2 - \lambda)((\lambda - 2)^2 + 4)}{16} > 0$ for all $\lambda \in [0, 2)$ (reaching exact full LRC $\delta = 1/n$ with zero dilation), and exact finite-$n$ independent value at $\delta = \frac{1}{n + 1}$ given by
   $$
   Q_4^{\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) = \frac{(n - 1)(n - 2)}{2(n + 1)^3} > 0 \qquad (\forall n \ge 3).
   $$
   For fixed $\lambda = 2n\delta \in (0, 2)$, $Q_4^{\mathrm{indep}}(n, \frac{\lambda}{2n}) = Q_4^{\mathrm{Pois}}(\lambda) + \frac{3\lambda^2(\lambda - 2)}{16 n} - \frac{\lambda^3}{8 n^2}$ is strictly increasing in $n$.

2. **Exact centered-correlation decompositions.** Let $X_i := \mathbf{1}_{B(v_i; \delta)}$, $p := 2\delta$, $Y_i := X_i - p$, and define the centered correlation sums
   $$
   C_2 := \sum_{i \ne j} \mathbb{E}[Y_i Y_j], \qquad T_3 := \sum_{\text{distinct } i,j,k} \mathbb{E}[Y_i Y_j Y_k], \qquad T_4 := \sum_{\text{distinct } i,j,k,l} \mathbb{E}[Y_i Y_j Y_k Y_l].
   $$
   Then
   $$
   g(\delta) \ge \mathbb{E}[Q_4(N_\delta)] = Q_4^{\mathrm{indep}}(n, \delta) + \frac{3\big(2 - (n - 2)p\big)}{16}\, C_2 - \frac{1}{16}\, T_3,
   $$
   which at $\delta = \frac{1}{n + 1}$ simplifies to $g(\frac{1}{n+1}) \ge \frac{(n-1)(n-2)}{2(n+1)^3} + \frac{9}{8(n+1)} C_2 - \frac{1}{16} T_3$ (strictly positive $C_2$-coefficient!). Likewise, for $P_{4, 2}$,
   $$
   \mathbb{E}[P_{4, 2}(N_\delta)] = P_{4, 2}^{\mathrm{indep}}(n, \delta) + \left(\frac{1}{2} - \frac{(n-2)p}{3} + \frac{(n-2)(n-3)p^2}{12}\right) C_2 + \left(-\frac{1}{9} + \frac{(n-3)p}{18}\right) T_3 + \frac{1}{72} T_4,
   $$
   so at $\delta = \frac{1}{n}$ the $T_3$-coefficient cancels to $-\frac{1}{3n} = O(1/n)$.

3. **Exactness of deduplicated $B_3(M_\delta)$.** For the third-order Bonferroni polynomial $B_3(a) := 1 - a + \frac{1}{2}a^{\underline{2}} - \frac{1}{6}a^{\underline{3}}$,
   $$
   \mathbb{E}[B_3(M_\delta)] = g(\delta) - \int_{\mathbb{T}} \binom{M_\delta(x) - 1}{3}\, dx \le g(\delta),
   $$
   with **exact equality** $\mathbb{E}[B_3(M_\delta)] = g(\delta)$ whenever $M_\delta(x) \le 3$ everywhere on $\mathbb{T}$.

#### Proof of Theorem 2

**Part 1.** Expanding $-\frac{1}{m^2}(a - 1)(a - m)^2$ in the falling-factorial basis $\{1, a, a^{\underline{2}}, a^{\underline{3}}\}$ gives $1 - a + \frac{2(m-1)}{m^2}a^{\underline{2}} - \frac{1}{m^2}a^{\underline{3}}$ identically on $\mathbb{R}$. At $a = 0$ the value is $+1 = \mathbf{1}_{a=0}$; for $a \ge 1$ the factor $(a - 1)(a - m)^2 \ge 0$ makes $Q_m(a) \le 0 = \mathbf{1}_{a=0}$. Substituting $p = \frac{2}{n+1}$ into $1 - np + \frac{3}{8}n(n-1)p^2 - \frac{1}{16}n(n-1)(n-2)p^3$ simplifies identically to $\frac{(n-1)(n-2)}{2(n+1)^3}$.

**Part 2.** Follows immediately from the exact factorial-moment expansions $\mathbb{E}[N_\delta^{\underline{2}}] = n^{\underline{2}} p^2 + C_2$, $\mathbb{E}[N_\delta^{\underline{3}}] = n^{\underline{3}} p^3 + 3(n-2)p C_2 + T_3$, and $\mathbb{E}[N_\delta^{\underline{4}}] = n^{\underline{4}} p^4 + 6(n-2)(n-3)p^2 C_2 + 4(n-3)p T_3 + T_4$.

**Part 3.** By the binomial identity $\sum_{r=0}^3 (-1)^r \binom{a}{r} = \mathbf{1}_{a = 0} - \binom{a - 1}{3}$ for all $a \in \mathbb{Z}_{\ge 0}$ (with the convention $\binom{b}{3} = 0$ for $b < 3$). $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Exact $r = 2$ Bernoulli Identity and $\pi$-Free $r$-Body Syzygy-Height Lattice Estimate

For distinct positive integers $v_1 < v_2 < \dots < v_r$ ($r \ge 2$), define the **$r$-body linear syzygy height**
$$
R(v_1, \dots, v_r) := \min\!\left\{\|\vec{k}\|_\infty : \vec{k} \in \mathbb{Z}^r \setminus \{0\},\; \sum_{i=1}^r k_i v_i = 0\right\}.
$$

1. **Exact $r = 2$ Bernoulli identity.** For $r = 2$, write $v_i = g u_i$ with $g = \gcd(v_1, v_2)$ and $1 \le u_1 < u_2$ coprime, so $R(v_1, v_2) = u_2$. Then for all $\delta \in (0, 1/2)$,
   $$
   \mu\big(B(v_1; \delta) \cap B(v_2; \delta)\big) - (2\delta)^2 = \frac{B_2\big(\{(u_2 - u_1)\delta\}\big) - B_2\big(\{(u_2 + u_1)\delta\}\big)}{u_1 u_2},
   $$
   where $B_2(t) := t^2 - t + \frac{1}{6}$, and consequently
   $$
   \Big|\mu\big(B(v_1; \delta) \cap B(v_2; \delta)\big) - (2\delta)^2\Big| \le \min\!\left(\frac{2\delta}{R(v_1, v_2)},\; \frac{1}{4 u_1 u_2}\right) \le \frac{2\delta}{R(v_1, v_2)}.
   $$
2. **Explicit $\pi$-free $r$-body bound (all $r \ge 2$).** Set $h := \frac{R(v_1, \dots, v_r)}{r - 1}$. For any $\delta \in (0, 1/2)$ and $\eta \in (0, 1/2]$ with $\delta_+ := (1 + \eta)\delta < 1/2$ and $\delta_- := (1 - \eta)\delta > 0$,
   $$
   (2\delta_-)^r \left[2 - \left(1 + \frac{1}{4\eta \delta \delta_- h^2}\right)^{r - 1}\right] \;\le\; \mu\!\left(\bigcap_{i=1}^r B(v_i; \delta)\right) \;\le\; (2\delta_+)^r \left(1 + \frac{1}{4\eta \delta \delta_+ h^2}\right)^{r - 1}.
   $$

#### Proof of Theorem 3

**Part 1.** Rescaling $x \mapsto gx$ preserves Lebesgue measure on $\mathbb{T}$, so we may replace $(v_1, v_2)$ by $(u_1, u_2)$. Since $\widehat{\mathbf{1}_{B(u_i; \delta)}}(k)$ equals $\frac{\sin(2\pi a \delta)}{\pi a}$ if $k = a u_i$ and $0$ otherwise, Parseval's identity gives
$$
\mu\big(B(u_1; \delta) \cap B(u_2; \delta)\big) - (2\delta)^2 = 2 \sum_{m=1}^\infty \frac{\sin(2\pi m u_2 \delta)\sin(2\pi m u_1 \delta)}{\pi^2 m^2 u_1 u_2}.
$$
Using $2\sin A \sin B = \cos(A - B) - \cos(A + B)$ and $\sum_{m=1}^\infty \frac{\cos(2\pi m x)}{\pi^2 m^2} = B_2(\{x\})$ yields the exact identity. Because $B_2(\{x\})$ is $1$-Lipschitz on $\mathbb{T}$ with total oscillation $\frac{1}{6} - (-\frac{1}{12}) = \frac{1}{4}$, and $\|(u_2 + u_1)\delta - (u_2 - u_1)\delta\|_{\mathbb{T}} \le 2 u_1 \delta$, the discrepancy bound follows immediately.

**Part 2.** Let $\mathcal{L} := \{\vec{k} \in \mathbb{Z}^r : \sum_{i=1}^r k_i v_i = 0\}$ and let $\pi : \mathbb{Z}^r \to \mathbb{Z}^{r-1}$ drop the last coordinate $k_r$. If $\vec{m} \in \mathcal{L} \setminus \{0\}$, then since $0 < v_1 < \dots < v_r$,
$$
|m_r| v_r = \left|\sum_{i=1}^{r-1} m_i v_i\right| \le \|\pi(\vec{m})\|_\infty \sum_{i=1}^{r-1} v_i < (r - 1) v_r \|\pi(\vec{m})\|_\infty,
$$
so $R(v_1, \dots, v_r) \le \|\vec{m}\|_\infty = \max(\|\pi(\vec{m})\|_\infty, |m_r|) \le (r - 1) \|\pi(\vec{m})\|_\infty$. Thus $\pi|_{\mathcal{L}}$ is injective and any two distinct points of $\pi(\mathcal{L})$ satisfy $\|\pi(\vec{k}) - \pi(\vec{k}')\|_\infty \ge h = \frac{R(v_1, \dots, v_r)}{r - 1}$.

Define the boxcar kernel $K_{\eta\delta} := \frac{1}{2\eta\delta}\mathbf{1}_{(-\eta\delta, \eta\delta)}$ on $\mathbb{T}$ and the continuous trapezoidal envelopes $\varphi_\pm := \mathbf{1}_{(-\delta_\pm, \delta_\pm)} * K_{\eta\delta}$. Since $\delta_+ - \eta\delta = \delta = \delta_- + \eta\delta$ and $\delta_+ < 1/2$, we have $0 \le \varphi_- \le \mathbf{1}_{(-\delta, \delta)} \le \varphi_+$ pointwise on $\mathbb{T}$, with $\widehat{\varphi_\pm}(0) = 2\delta_\pm$ and, for $m \ne 0$,
$$
\frac{|\widehat{\varphi_\pm}(m)|}{2\delta_\pm} = \left|\frac{\sin(2\pi m \delta_\pm)}{2\pi m \delta_\pm}\right| \cdot \left|\frac{\sin(2\pi m \eta\delta)}{2\pi m \eta\delta}\right| \le \min\!\left(1,\; \frac{1}{4\pi^2 \eta \delta \delta_\pm m^2}\right).
$$
Because $\sum_{m \in \mathbb{Z}} |\widehat{\varphi_\pm}(m)| < \infty$, the Fourier series of $\prod_{i=1}^r \varphi_\pm(v_i x)$ converges uniformly and absolutely on $\mathbb{T}$, so term-by-term integration gives
$$
\int_{\mathbb{T}} \prod_{i=1}^r \varphi_\pm(v_i x)\, dx = (2\delta_\pm)^r + \sum_{\vec{k} \in \mathcal{L} \setminus \{0\}} \prod_{i=1}^r \widehat{\varphi_\pm}(k_i).
$$
Partition $\mathbb{R}$ into half-open $h$-intervals $I_0 := (-h/2, h/2)$, $I_q := [qh - h/2, qh + h/2)$ ($q > 0$), $I_q := (qh - h/2, qh + h/2]$ ($q < 0$), and form the boxes $B_{\vec{q}} := \prod_{i=1}^{r-1} I_{q_i}$ for $\vec{q} \in \mathbb{Z}^{r-1}$. Every box has $\ell^\infty$-diameter $< h$, so each $B_{\vec{q}}$ contains at most one point of $\pi(\mathcal{L})$; since $\vec{0} \in \pi(\mathcal{L}) \cap B_{\vec{0}}$, $B_{\vec{0}}$ contains no point of $\pi(\mathcal{L} \setminus \{0\})$. For any $\vec{u} \in B_{\vec{q}}$, every nonzero coordinate $q_i \ne 0$ satisfies $|u_i| \ge (|q_i| - \frac{1}{2}) h$. Bounding $\frac{|\widehat{\varphi_\pm}(k_r)|}{2\delta_\pm} \le 1$ and $\frac{|\widehat{\varphi_\pm}(u_i)|}{2\delta_\pm} \le 1$ when $q_i = 0$ yields
$$
\frac{1}{(2\delta_\pm)^r} \left|\sum_{\vec{k} \in \mathcal{L} \setminus \{0\}} \prod_{i=1}^r \widehat{\varphi_\pm}(k_i)\right| \le \sum_{\vec{q} \in \mathbb{Z}^{r-1} \setminus \{\vec{0}\}} \prod_{\substack{i=1 \\ q_i \ne 0}}^{r-1} \frac{1}{4\pi^2 \eta \delta \delta_\pm h^2 (|q_i| - \frac{1}{2})^2} = \left(1 + \frac{1}{4\pi^2 \eta \delta \delta_\pm h^2} \sum_{q \ne 0} \frac{1}{(|q| - \frac{1}{2})^2}\right)^{r-1} - 1.
$$
Finally, $\sum_{q \ne 0} (|q| - \frac{1}{2})^{-2} = 8 \sum_{j=1}^\infty (2j - 1)^{-2} = 8 \cdot \frac{\pi^2}{8} = \pi^2$, canceling $\pi^2$ identically. Substituting into $\int \prod \varphi_- \le \mu(\bigcap B(v_i; \delta)) \le \int \prod \varphi_+$ gives the claimed bounds. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Explicit Full Lonely Runner Conjecture from Uniform 4-Body and 3-Body Syzygy Avoidance

For any finite speed set $V \subset \mathbb{Z}_{>0}$ with $|V| = n \ge r$, define the uniform $r$-body syzygy height
$$
\Lambda_r(V) := \min_{\substack{v_1 < \dots < v_r \\ v_i \in V}} R(v_1, \dots, v_r).
$$
Notice that padding any $s$-term relation ($s < r$) with zeros shows $\Lambda_2(V) \ge \Lambda_3(V) \ge \dots \ge \Lambda_r(V)$.

### Part A (Full LRC from linear 4-body syzygy avoidance via $\mathcal{D}_{4, 2}$)

For **every** $n \ge 4$ and **every** $n$-element speed set $V \subset \mathbb{Z}_{>0}$:
- $\Lambda_4(V) \ge 3761\, n \implies \mathrm{ML}(V) > \dfrac{1}{n} > \dfrac{1}{n + 1}$ (full Lonely Runner Conjecture, strictly above $\frac{1}{n}$);
- $\Lambda_4(V) \ge 1316\, n \implies \mathrm{ML}(V) > \dfrac{0.95}{n}$;
- $\Lambda_4(V) \ge 632\, n \implies \mathrm{ML}(V) > \dfrac{0.90}{n}$;
- $\Lambda_4(V) \ge 219\, n \implies \mathrm{ML}(V) > \dfrac{0.80}{n}$.

### Part B (Zero-dilation bounds from 3-body syzygy avoidance alone via $Q_4$)

1. **Linear 3-body thresholds beyond $\frac{1}{\sqrt{2}\,n}$:** Using **only** $\Lambda_3(V)$ and zero dilation,
   - $\Lambda_3(V) \ge 20\, n \implies \mathrm{ML}(V) > \frac{3}{4n} = \frac{0.75}{n}$ for all $n \ge 10$;
   - $\Lambda_3(V) \ge 26\, n \implies \mathrm{ML}(V) > \frac{0.80}{n}$ for all $n \ge 15$;
   - $\Lambda_3(V) \ge 58\, n \implies \mathrm{ML}(V) > \frac{0.90}{n}$ for all $n \ge 40$;
   - $\Lambda_3(V) \ge 122\, n \implies \mathrm{ML}(V) > \frac{0.95}{n}$ for all $n \ge 100$;
   - $\Lambda_3(V) \ge 314\, n \implies \mathrm{ML}(V) > \frac{0.98}{n}$ for all $n \ge 300$.
2. **Quadratic 3-body full LRC:** Using **only** $\Lambda_3(V)$ and zero dilation,
   - $\Lambda_3(V) \ge 15\, n^2 \implies \mathrm{ML}(V) > \dfrac{1}{n + 1}$ for **every** $n \ge 3$;
   - $\Lambda_3(V) \ge 12\, n^2 \implies \mathrm{ML}(V) > \dfrac{1}{n + 1}$ for **every** $n \ge 4$.

#### Proof of Theorem 4

**Part A.** Apply Theorem 1(1) to $P_{4, 2}$ on raw $N_\delta$ with $\delta_0 = \frac{\lambda_0}{2n}$ and $\delta_1 = \frac{\lambda_1}{2n}$, where $\lambda_1 = \frac{54}{25} = 2.16$ and $\lambda_0 \in \{2, \frac{19}{10}, \frac{9}{5}, \frac{8}{5}\}$. Dividing $\widetilde{\mathcal{H}}_{4, 2}(\delta_0) - \widetilde{\mathcal{H}}_{4, 2}(\delta_1)$ by $2n$ decomposes the normalized lower bound on $\frac{g(\delta_0)}{2n\delta_0}$ into the pure independent gap
$$
\Delta(n) := H_{4, 2}(n; \lambda_0) - H_{4, 2}(n; \lambda_1) = D_0 + t\,(D_1 + D_2 t + D_3 t^2), \qquad t := \frac{1}{n},
$$
minus the discrepancy contributions of orders $r = 2, 3, 4$, where $p_r(n) := n^{\underline{r}}/n^r < 1$. Because $D_3 > 0$ and the convex quadratic $D_1 + D_2 t + D_3 t^2$ is strictly positive on $[0, \frac{1}{5}]$ (verified in exact `Fraction` arithmetic at $0, \frac{1}{5}$, and its vertex), we have $\Delta(n) \ge D_0$ for **all** $n \ge 5$.

When $\Lambda_4(V) \ge C n$, we also have $\Lambda_2(V) \ge \Lambda_3(V) \ge C n$. Notice that $\delta h_r = \frac{\lambda}{2n} \cdot \frac{C n}{r - 1} = \frac{\lambda C}{2(r - 1)}$ is **completely independent of $n$**. Applying Theorem 3(1) for $r = 2$ (both signs) and Theorem 3(2) for $r = 3$ (upper at $\lambda_0$, lower at $\lambda_1$, since $c_3 = -1/9 < 0$) and $r = 4$ (lower at $\lambda_0$, upper at $\lambda_1$, since $c_4 = 1/72 > 0$) gives a uniform upper bound on the normalized error valid for every $n \ge 5$:
$$
\mathrm{Err}(n) \le \frac{p_2(n)}{C} + \frac{p_3(n)}{9}\Big(\lambda_0^2 U_3(\lambda_0, C, \eta_{3,0}) + \lambda_1^2 L_3(\lambda_1, C, \eta_{3,1})\Big) + \frac{p_4(n)}{72}\Big(\lambda_0^3 L_4(\lambda_0, C, \eta_{4,0}) + \lambda_1^3 U_4(\lambda_1, C, \eta_{4,1})\Big).
$$
With the explicit rational parameters in `check_higher_order_spillover_and_syzygy_lrc.py` (satisfying $(1 + \eta)\delta_1 < 1/2$ for all $n \ge 4$), exact `Fraction` arithmetic certifies $\mathrm{Err}(\infty) < D_0$ (hence $\Delta(n) - \mathrm{Err}(n) > 0$ for all $n \ge 5$) and separately certifies $\Delta(4) - \mathrm{Err}(4) > 0$ using $p_2(4) = \frac{3}{4}, p_3(4) = \frac{3}{8}, p_4(4) = \frac{3}{32}$. Thus $g(\delta_0) > 0$ for every $n \ge 4$.

**Part B1.** Apply Theorem 2(1) to $Q_4(N_\delta)$ at $\delta = \frac{\alpha}{n} = \frac{\lambda}{2n}$ ($\lambda = 2\alpha < 2$). By Theorem 2(1), $Q_4^{\mathrm{indep}}(n, \frac{\lambda}{2n})$ is strictly increasing in $n$, so for all $n \ge n_0$ it is at least $Q_4^{\mathrm{indep}}(n_0, \frac{\lambda}{2n_0})$. Bounding $\int N_\delta^{\underline{2}}$ from below via Theorem 3(1) and $\int N_\delta^{\underline{3}}$ from above via Theorem 3(2) (with $n$-independent $\delta h_3 = \lambda C_3 / 4$) gives
$$
g(\delta) \ge Q_4^{\mathrm{indep}}\!\left(n_0, \frac{\lambda}{2n_0}\right) - \frac{3\lambda}{8 C_3} - \frac{\lambda^3}{16} U_3(\lambda, C_3, \eta_3),
$$
certified strictly positive in exact `Fraction` arithmetic for each listed $(\alpha, n_0, C_3, \eta_3)$.

**Part B2.** Evaluate $\mathbb{E}[Q_4(N_\delta)]$ at $\delta = \frac{1}{n + 1}$ with $\Lambda_3(V) \ge C_q n^2$ and $\eta = \frac{1}{k n}$. Dividing the error terms by the exact pure value $Q_4^{\mathrm{indep}}(n, \frac{1}{n+1}) = \frac{(n-1)(n-2)}{2(n+1)^3}$ yields
$$
\frac{\mathrm{err}_2}{\mathrm{Pure}} \le \frac{3(n+1)^2}{2 n(n-2) C_q}, \qquad \frac{\mathrm{err}_3}{\mathrm{Pure}} \le n \left[\left(1 + \frac{1}{k n}\right)^3 \left(1 + \frac{1}{4\eta(1+\eta)(\delta h_3)^2}\right)^2 - 1\right].
$$
For $n \ge n_0 \ge 3$, $\frac{(n+1)^2}{n(n-2)} = 1 + \frac{4n+1}{n(n-2)}$ is strictly decreasing in $n$. Meanwhile $\delta h_3 \ge \frac{C_q n^2}{2(n+1)}$, so $4\eta(1+\eta)(\delta h_3)^2 \ge \frac{C_q^2}{k} \frac{n^3}{(n+1)^2} \ge \frac{C_q^2 \rho_0}{k} n$ where $\rho_0 := \big(\frac{n_0}{n_0+1}\big)^2$. Setting $B := \frac{k}{C_q^2 \rho_0}$, the upper bound $n\big[(1 + \frac{1}{kn})^3(1 + \frac{B}{n})^2 - 1\big]$ is a polynomial in $1/n$ with strictly positive coefficients, hence strictly decreasing on $[n_0, \infty)$. A single exact `Fraction` evaluation at $n = n_0$ certifies $\frac{\mathrm{err}_2 + \mathrm{err}_3}{\mathrm{Pure}} < 1$ for all $n \ge n_0$ (at $(n_0, C_q, k) = (3, 15, 14)$: $\le 0.994555 < 1$; at $(4, 12, 12)$: $\le 0.927413 < 1$). $\blacksquare$

---

## Exact computational evidence (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-higher-order-spillover-and-syzygy-lrc/check_higher_order_spillover_and_syzygy_lrc.py` completes in `< 1s` with pure `Fraction` / integer arithmetic and reproduces:

| Test family at $\delta_0 = \frac{1}{n + 1}$ | Exact $g(\delta_0)$ | $D_2$ (5% dil.) | $\mathcal{D}_{4, 2}$ (5% dil.) | $\mathcal{D}_{6, 1, 5}$ (5% dil.) | $B_3(M_{\delta_0})$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Wills $[1..6]$ (tight) | $0$ | $\le 0$ | $0$ | $0$ | $0$ (exact) |
| Wills $T_1 = [1, 3, 4, 7]$ (tight) | $0$ | $\le 0$ | $\le 0$ | $0$ | $0$ (exact) |
| $T_2 = [1, 2, 3, 5, 6]$ | $0.08889$ | fail | **pass** | **pass** | **pass** |
| Almost-Wills $[1, 2, 3, 4, 5, 7]$ | $0.01633$ | fail | fail | **pass** | **pass** (exact) |
| Primes $n = 6$ | $0.08106$ | fail | **pass** | **pass** | **pass** |
| Primes $n = 8$ | $0.05858$ | fail | **pass** | **pass** | **pass** |
| Powers of 2 ($n = 6$) | $0.23214$ | **pass** | **pass** | **pass** | **pass** (exact) |
| Lacunary $[1, 3, 10, 31, 97, 293]$ | $0.13409$ | **pass** | **pass** | **pass** | **pass** |
| 2-rough $[1, 3, 5, 7, 9, 11]$ | $0.11936$ | fail | **pass** | **pass** | **pass** (exact) |
| 5-rough $[1, 7, 11, 13, 17, 19]$ | $0.14463$ | fail | **pass** | **pass** | **pass** |
| Shifted AP $[3..8]$ | $0.14966$ | fail | **pass** | **pass** | **pass** (exact) |

- **Spillover progression at $\delta = \frac{1}{n+1}$:** $D_2$ certifies 2/9 non-tight sets; $\mathcal{D}_{4, 2}$ certifies 8/9 (only Almost-Wills resists); $\mathcal{D}_{6, 1, 5}$ certifies 9/9 while respecting exact $0$ on both tight families.
- **Deduplicated $B_3(M_\delta)$:** certifies 10/10 non-tight sets (including Primes $n = 10$), with exact equality $B_3(M_\delta) = g(\delta)$ on 7/12 sets where $M_\delta \le 3$ everywhere.

---

## Literature context and honest structural scope (as of December 13, 2026)

- **Relation to Hu & Jing (`arXiv:2610.23790v1`, Oct 16, 2026):** Their dilation spillover (Proposition 4.4) uses only degree $d = 2$ (hitting the $\frac{1}{\sqrt{2}\,n}$ ceiling) paired with Green–Walker (`arXiv:2012.02078`, 2021) to improve Tao's $\frac{1}{2n}$ gap. Theorems 1–4 break that $\frac{1}{\sqrt{2}\,n}$ ceiling via degree-4/6 discrete-convex spillover ($\mathcal{D}_{4, 2}$, $\mathcal{D}_{6, 1, 5}$), the zero-dilation degree-3 sieve $Q_4$, and $\pi$-free $r$-body syzygy-height lattice bounds.
- **Relation to Bedert (`arXiv:2511.16636`, Nov 2025) and Perarnau–Serra (`arXiv:2409.20160`, 2025):** Bedert resolves full $2$-dissociated sets (forbidding nontrivial $\{-1, 0, 1\}$-linear relations of *arbitrary* length) via Riesz products. Theorem 4A places **no restriction whatsoever** on $r$-term relations for $r \ge 5$ (and applies to polynomial-size non-lacunary sets inside $[X, 2X]$), requiring only 2-, 3-, and 4-body linear syzygy height $\ge 3761\, n$.
- **Open obstruction (uniform vs. average-case syzygy avoidance):** Theorem 4 requires a *uniform* lower bound on $\Lambda_4(V)$ (or $\Lambda_3(V)$) over all 4-tuples (resp. 3-tuples). Unlike $r = 2$ (where positive-defect pairs have bounded error $O(\delta)$ and cancel in Type-I), a single degenerate 3- or 4-tuple (such as a low-height relation $v_1 + v_2 = v_3$) can have intersection measure $\Theta(\delta)$ or $\Theta(\delta^2) \gg (2\delta)^4$. Extending Theorem 4 from uniform syzygy avoidance to a *density-based* (average-case) 4-body structural dichotomy for arbitrary speed sets $V$—and pairing $\mathcal{D}_{4, 2}(M_\delta)$ or $B_3(M_\delta)$ with the rational-box reduction of PR #23/#24—remains an open problem.
