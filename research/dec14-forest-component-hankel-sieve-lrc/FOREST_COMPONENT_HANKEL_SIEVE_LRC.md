# Forest-Component Hankel Sieves ($\mathcal{H}_{2k+1}^{(T)}$), Collision-Spike Collapse, and Exact $\frac{1}{2q - 1}$ Bounds for Bounded-Ratio Divisibility Chains

**Date:** 2026-12-14  
**Conventions:** $N = n + 1$ total runners; stationary reference runner $0$ and $k = n$ positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$; full Lonely Runner Conjecture (LRC) threshold $\delta_0 = \frac{1}{n + 1}$; bad-event indicators $X_v(t) = \mathbf{1}_{\{\|v t\| < \delta\}}$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with lonely Lebesgue measure $g(V; \delta) = \mathbb{P}(\forall\, v \in V,\; X_v = 0)$.

## Claim Status Summary

- **Theorem 1 (Universal Forest-Component Hankel Sieve $\mathcal{H}_{2k+1}^{(T)}$, Exactness Criterion, & Collision-Spike Collapse):** `HYPOTHESIS` (self-contained 2-line proof valid in any probability space for any spanning forest $T$; awaiting independent review; exhaustively verified on all $2^n$ binary vectors for paths, stars, and binary trees $n = 4\dots 10$).
- **Theorem 2 (Short-Range Disjointness Lemma & Exact $\frac{1}{2q - 1}$ Limit for Bounded-Ratio Divisibility Chains via Scalar $\mathcal{H}_3^{(T)}$):** `HYPOTHESIS` (self-contained analytic proof with explicit $O\!\left(\frac{Q + \log n}{n}\right)$ finite-$n$ error bounds; awaiting independent review; verified in exact `Fraction` arithmetic for $q \in \{2, 3, 4, 5\}$ up to $n = 60$, largest speed $5^{59} > 10^{41}$).
- **Theorem 3 / Checks 1–6 (Exactness Transitions on Tight Wills, 202/202 Exhaustive Scalar Certification of $\binom{9}{6} \cup \binom{10}{7}$, Large Almost-Wills up to $n = 30$, and Strict Dominance over Plain $\mathcal{H}_5(N)$):** `REPRODUCED` (exact Python stdlib `fractions.Fraction`, zero floating-point trust, zero $\pi$; verified via `python3 -W error check_forest_component_hankel_lrc.py`).
- **Literature context (snapshot date 2026-12-14):** `LITERATURE` — Wills (1967), Cusick (1973), Bienia et al. (1998), Barajas–Serra (2008), Pandey (2009), Dubickas (2011), Perarnau–Serra (2016), Tao (2018), Rosenfeld (2025) for LRC and lacunary speed sequences; Hunter (1976), Worsley (1982) for spanning-tree Bonferroni bounds; prior branches PR #36 (`bb9f97a`) for Boolean–Hankel sieves and PR #38 (`69520bf`) for signed spanning-tree degree-2 Bonferroni bounds $\mathcal{T}_2$.

---

## 1. Motivation: Unifying Spanning-Tree Sieves and Hankel Moment Sieves

Two complementary bottlenecks appeared across our prior branches:

1. **Plain uniform Hankel sieves $\mathcal{H}_{2k+1}(N_\delta)$** (using the raw active-runner count $N_\delta(t) = \sum_{v \in V} X_v(t)$) suffer severely from the **origin collision spike**: at $t = 0$, all $n$ runners collide simultaneously ($N_\delta(0) = n$), inflating high moments $\mathbb{E}[N_\delta^{2k+1}]$ and preventing even degree-5 $\mathcal{H}_5(N_\delta)$ from being exact on tight sets like `Wills {1..5}` (`-0.00324`), `Wills {1..6}` (`-0.00831`), or `Sporadic {1, 3, 4, 7}` (`-0.00194`).
2. **Spanning-tree degree-2 Bonferroni bounds** (Hunter–Worsley and PR #38's signed $\mathcal{T}_2$) collapse the origin spike to $1$, but hit an exact Mersenne barrier $\mathcal{B}_2 = 0$ on powers of two $n = 2^{m+1} - 1$ and fail on non-doubling families such as powers of $3$, primes, and dense sets.

Applying the Hankel positivity principle **directly to the spanning-forest connected-component count**
$$C_T(\vec{x}) \;:=\; \sum_{i=1}^n x_i - \sum_{(u, v) \in E(T)} x_u x_v \;\in\; \mathbb{Z}_{\ge 0}$$
unifies both frameworks into a single operator $\mathcal{H}_{2k+1}^{(T)}$ that:
- collapses the $t = 0$ spike from $N_\delta(0) = n$ down to **$C_T(0) = 1$** identically for every $n$ and every spanning tree $T$;
- lowers the effective mean from $\mathbb{E}[N_{\delta_0}] = \frac{2n}{n+1} \approx 2$ to $\mathbb{E}[C_T] < 2$, unlocking **strict positivity already at scalar degree 3** ($\mathcal{H}_3^{(T)}$);
- achieves exactness $\mathcal{H}_{2k+1}^{(T)} = g(V; \delta)$ whenever $\max_t C_T(t) \le k + 1$; and
- proves an explicit all-$n$ asymptotic floor $\lim_{n \to \infty} \mathcal{H}_3^{(T)}(\{1, q, \dots, q^{n-1}\}; \frac{1}{n+1}) = \frac{1}{2q - 1} > 0$ for **every** integer $q \ge 2$ (and every bounded-ratio divisibility chain $2 \le v_i / v_{i-1} \le Q$).

---

## 2. Theorem 1: Universal Forest-Component Hankel Sieve ($\mathcal{H}_{2k+1}^{(T)}$)

**Theorem 1 (`HYPOTHESIS`).** *Let $A_1, \dots, A_n$ be arbitrary events in any probability space with indicators $x_i = \mathbf{1}_{A_i} \in \{0, 1\}$, and let $T = (\{1, \dots, n\}, E_T)$ be any acyclic graph (spanning forest). Define the induced-forest component count*
$$C_T(\vec{x}) \;:=\; \sum_{i=1}^n x_i - \sum_{(u, v) \in E_T} x_u x_v.$$
*Then:*
1. *(Zero-set equivalence & spike collapse):* $C_T(\vec{x}) \in \mathbb{Z}_{\ge 0}$ equals the number of connected components of the induced subforest $T[\{i : x_i = 1\}]$. In particular, $C_T(\vec{x}) = 0 \iff \vec{x} = \vec{0}$, and if $T$ is a spanning tree then $C_T(1, \dots, 1) = 1$.
2. *(Universal Hankel hierarchy):* *For every integer $k \ge 0$,*
   $$\mathcal{H}_{2k+1}^{(T)} \;:=\; \sup_{\substack{Q \in \mathbb{R}_k[c] \\ Q(0) = 1}} \mathbb{E}\!\left[(1 - C_T)\, Q(C_T)^2\right] \;\le\; \mathbb{P}(\vec{x} = \vec{0}).$$
   *This recovers Hunter–Worsley (1976/1982) at $k = 0$ and the uniform Boolean–Hankel sieve $\mathcal{H}_{2k+1}(N)$ at $E_T = \emptyset$.*
3. *(Closed-form scalar $k = 1$ formula):* *Writing $m_j = \mathbb{E}[C_T^j]$,*
   $$\mathcal{H}_3^{(T)} \;=\; \begin{cases} 1 - m_1 & \text{if } m_3 = m_2 \text{ (i.e., } C_T \in \{0, 1\} \text{ a.s.)}, \\[4pt] (1 - m_1) + \dfrac{(m_2 - m_1)^2}{m_3 - m_2} & \text{if } m_3 > m_2. \end{cases}$$
   *More generally, writing $b_i = m_{i+2} - m_{i+1}$ and $A_{ij} = m_{i+j+3} - m_{i+j+2}$ ($0 \le i, j < k$), $A \succeq 0$ is the $k \times k$ Hankel matrix of the non-negative measure $C_T^2(C_T - 1)\,d\mathbb{P}$, and when $A \succ 0$ the optimum is $(1 - m_1) + b^T A^{-1} b$.*
4. *(Exactness criterion):* *If $\operatorname{ess\,sup} C_T \le k + 1$, then $\mathcal{H}_{2k+1}^{(T)} = \mathbb{P}(\vec{x} = \vec{0})$ identically.*

*Proof.*
1. Every induced subgraph of an acyclic graph $T$ is a forest, so $|V(T[\vec{x}])| - |E(T[\vec{x}])| = C_T(\vec{x})$ is the exact number of connected components of $T[\vec{x}]$. Hence $C_T(\vec{x}) \in \mathbb{Z}_{\ge 0}$, $C_T(\vec{x}) = 0 \iff V(T[\vec{x}]) = \emptyset \iff \vec{x} = \vec{0}$, and $C_T(\vec{1}) = 1$ whenever $T$ is connected.
2. For any $Q \in \mathbb{R}_k[c]$ with $Q(0) = 1$, $(1 - c) Q(c)^2 = 1$ at $c = 0$ and $(1 - c) Q(c)^2 \le 0$ for every integer $c \ge 1$. Taking expectations gives $\mathbb{E}[(1 - C_T) Q(C_T)^2] \le \mathbb{P}(C_T = 0) = \mathbb{P}(\vec{x} = \vec{0})$.
3. Expanding $Q(c) = 1 + \sum_{j=1}^k a_j c^j$ gives $\mathbb{E}[(1 - C_T) Q(C_T)^2] = (1 - m_1) + 2 b^T a - a^T A a$ since $C_T^2(C_T - 1) \ge 0$ pointwise on $\mathbb{Z}_{\ge 0}$. At $k = 1$, maximizing the concave quadratic $(1 - m_1) + 2(m_2 - m_1) a_1 - (m_3 - m_2) a_1^2$ yields $(1 - m_1) + (m_2 - m_1)^2 / (m_3 - m_2)$ when $m_3 > m_2$.
4. If $C_T \in \{0, 1, \dots, k + 1\}$ a.s., choose $Q(c) = \prod_{j=2}^{k+1} (1 - c / j) \in \mathbb{R}_k[c]$. Then $Q(0) = 1$ and $(1 - c) Q(c)^2 = \mathbf{1}_{\{c = 0\}}$ on $\{0, 1, \dots, k + 1\}$, so $\mathcal{H}_{2k+1}^{(T)} \ge \mathbb{E}[(1 - C_T) Q(C_T)^2] = \mathbb{P}(C_T = 0) \ge \mathcal{H}_{2k+1}^{(T)}$. $\square$

---

## 3. Theorem 2: Short-Range Disjointness & Exact $\frac{1}{2q - 1}$ Limit for Bounded-Ratio Divisibility Chains

Let $V_n = \{v_1, v_2, \dots, v_n\} \subset \mathbb{Z}_{>0}$ be any **divisibility chain** $v_1 \mid v_2 \mid \dots \mid v_n$ with integer step ratios $q_i := v_i / v_{i-1} \in [2, Q]$ ($i = 2, \dots, n$) for a fixed bound $Q \ge 2$, and take $T$ to be the chain $v_1 - v_2 - \dots - v_n$ at full LRC threshold $\delta_0 = \frac{1}{n + 1}$ ($n \ge Q$). Rewrite the component count as a sum of binary indicators:
$$C_T \;=\; \sum_{i=1}^n Y_i, \qquad Y_1 := X_{v_1}, \qquad Y_i := (1 - X_{v_{i-1}}) X_{v_i} \in \{0, 1\} \quad (2 \le i \le n).$$

**Lemma 2a (Exact Short-Range Disjointness — `HYPOTHESIS`).** *For every $1 \le i < j \le n$ satisfying $v_j / v_i \le \frac{n + 1}{2}$,*
$$Y_i(t)\, Y_j(t) \;=\; 0 \qquad \text{for all } t \in \mathbb{T}.$$

*Proof.* Suppose $X_{v_i}(t) = 1$ and $X_{v_j}(t) = 1$, and let $M := v_j / v_i \in \mathbb{Z}_{\ge 2}$. Pick the unique representative $s \in (-\delta_0, \delta_0)$ with $s \equiv v_i t \pmod 1$. Because $M \delta_0 = \frac{M}{n + 1} \le \frac{1}{2}$ and $|s| < \delta_0$, we have $|M s| < \frac{1}{2}$, so there is no wraparound modulo $1$: $\|v_j t\| = \|M s\| = |M s| < \delta_0$. Dividing by $q_j = v_j / v_{j-1} \ge 2$ gives $|(M / q_j) s| < \frac{\delta_0}{q_j} < \delta_0$. Since $M / q_j = v_{j-1} / v_i \in \mathbb{Z}_{\ge 1}$, we obtain $\|v_{j-1} t\| = |(M / q_j) s| < \delta_0$, so $X_{v_{j-1}}(t) = 1$ and hence $Y_j(t) = (1 - X_{v_{j-1}}(t)) X_{v_j}(t) = 0$. $\square$

**Lemma 2b (Exact Interval Equidistribution — `HYPOTHESIS`).** *Assume $n \ge Q$, and write $\mu_i := \mathbb{E}[Y_i]$. Then $\mu_1 = 2\delta_0$, $\mu_i = 2(1 - \frac{1}{q_i})\delta_0$ for $2 \le i \le n$, and for every $1 \le i < j \le n$ and every measurable event $E$ determined by $v_{j-1} t \bmod 1$,*
$$\left|\mathbb{P}(Y_i = 1,\; E) - \mu_i\, \mathbb{P}(E)\right| \;\le\; \frac{v_i}{v_{j-1}}\, \mathbb{P}(E).$$

*Proof.* Since $q_i \le Q \le n$, we have $\delta_0 = \frac{1}{n + 1} \le \frac{1}{q_i + 1}$, so $\frac{1 - \delta_0}{q_i} \ge \delta_0$. Writing $u = v_{i-1} t \bmod 1$ (for $i \ge 2$), the event $Y_i = 1 \iff \|u\| \ge \delta_0,\; \|q_i u\| < \delta_0$ is the disjoint union of $q_i - 1$ open intervals $I_{i, r} = (\frac{r}{q_i} - \frac{\delta_0}{q_i}, \frac{r}{q_i} + \frac{\delta_0}{q_i})$ ($r = 1, \dots, q_i - 1$), each of length $\frac{2\delta_0}{q_i}$, giving $\mu_i = 2(1 - \frac{1}{q_i})\delta_0$.

For any interval $I = (a, b) \subset \mathbb{T}$ and any integer $m \ge 1$, writing $m(b - a) = K + \theta$ ($K \in \mathbb{Z}_{\ge 0}$, $\theta \in [0, 1)$), the scaled image $m I$ wraps $K$ full times around $\mathbb{T}$ plus one remainder interval $J$ of length $\theta$. Since $0 \le \operatorname{meas}(J \cap E) \le \min(\theta, \mathbb{P}(E)) \le \mathbb{P}(E)$ and $0 \le \theta\,\mathbb{P}(E) \le \mathbb{P}(E)$, we have $|\operatorname{meas}(J \cap E) - \theta\,\mathbb{P}(E)| \le \mathbb{P}(E)$, and dividing by $m$ gives
$$\left|\mathbb{P}(u \in I,\; m u \in E) - |I|\,\mathbb{P}(E)\right| \;\le\; \frac{1}{m}\,\mathbb{P}(E).$$
For $i = 1$, $Y_1 = 1$ is a single interval of length $2\delta_0$ in $v_1 t$ and $m = v_{j-1} / v_1$, giving error $\le \frac{v_1}{v_{j-1}}\mathbb{P}(E)$. For $i \ge 2$, summing over the $q_i - 1$ disjoint intervals $I_{i, r}$ with $m = v_{j-1} / v_{i-1}$ gives error at most
$$\frac{q_i - 1}{v_{j-1} / v_{i-1}}\, \mathbb{P}(E) \;=\; \frac{q_i - 1}{q_i}\, \frac{v_i}{v_{j-1}}\, \mathbb{P}(E) \;<\; \frac{v_i}{v_{j-1}}\, \mathbb{P}(E). \qquad \square$$

**Theorem 2 (`HYPOTHESIS`).** *Let $V_n = \{v_1, \dots, v_n\}$ be any divisibility chain with $v_1 \mid v_2 \mid \dots \mid v_n$ and $2 \le q_i = v_i / v_{i-1} \le Q$ ($n \ge Q$), and let $\lambda_n := \mathbb{E}[C_T] = 2 - \frac{2}{n + 1}\left(1 + \sum_{i=2}^n \frac{1}{q_i}\right) \le 2 - \frac{2}{Q} + \frac{2}{Q(n+1)}$. Then as $n \to \infty$ (with fixed $Q$),*
$$\mathbb{E}[C_T(C_T - 1)] \;=\; \lambda_n^2 + O\!\left(\frac{Q + \log n}{n}\right), \qquad \mathbb{E}[C_T^2(C_T - 1)] \;=\; \lambda_n^2(\lambda_n + 2) + O\!\left(\frac{Q + \log n}{n}\right),$$
*and consequently the scalar degree-3 Forest-Component Hankel Sieve satisfies*
$$g\!\left(V_n;\, \frac{1}{n + 1}\right) \;\ge\; \mathcal{H}_3^{(T)}\!\left(V_n;\, \frac{1}{n + 1}\right) \;=\; \frac{2 - \lambda_n}{\lambda_n + 2} + O\!\left(\frac{Q + \log n}{n}\right) \;\ge\; \frac{1}{2Q - 1} - O\!\left(\frac{Q + \log n}{n}\right).$$
*In particular, for every fixed integer $q \ge 2$ and geometric progression $V_n = \{1, q, q^2, \dots, q^{n-1}\}$,*
$$\lim_{n \to \infty} \mathcal{H}_3^{(T)}\!\left(\{1, q, \dots, q^{n-1}\};\; \frac{1}{n + 1}\right) \;=\; \frac{1}{2q - 1} \;>\; 0.$$

*Proof.*
Let $L_n := \lfloor \log_2(\frac{n + 1}{2}) \rfloor$. Since $v_j / v_i \ge 2^{j - i}$, every short-range pair ($v_j / v_i \le \frac{n + 1}{2}$) satisfies $j - i \le L_n$.

1. **Second factorial moment $\mathbb{E}[C_T(C_T - 1)] = 2 \sum_{1 \le i < j \le n} \mathbb{E}[Y_i Y_j]$:**
   - First, $2 \sum_{i < j} \mu_i \mu_j = \lambda_n^2 - \sum_{i=1}^n \mu_i^2$, where $0 \le \sum \mu_i^2 \le n (2\delta_0)^2 < \frac{4}{n + 1}$.
   - On short-range pairs ($v_j / v_i \le \frac{n + 1}{2}$), Lemma 2a gives $\mathbb{E}[Y_i Y_j] = 0$, while $2 \sum_{\text{short}} \mu_i \mu_j \le 2 n L_n (2\delta_0)^2 \le \frac{8 L_n}{n + 1}$.
   - On long-range pairs ($v_j / v_i > \frac{n + 1}{2}$), fix $j$ and let $i_0(j)$ be the largest $i < j$ with $v_j / v_i > \frac{n + 1}{2}$. For $i \le i_0(j)$, $v_i / v_{j-1} = q_j (v_i / v_j) \le \frac{2 Q}{n + 1} \cdot 2^{-(i_0(j) - i)}$, so $\sum_{i \le i_0(j)} \frac{v_i}{v_{j-1}} \le \frac{4 Q}{n + 1}$. Applying Lemma 2b with $E = \{Y_j = 1\}$ gives
     $$2 \sum_{i < j,\; \text{long}} \left|\mathbb{E}[Y_i Y_j] - \mu_i \mu_j\right| \;\le\; 2 \sum_{j=1}^n \frac{4 Q}{n + 1} \mu_j \;=\; \frac{8 Q \lambda_n}{n + 1} \;\le\; \frac{16 Q}{n + 1}.$$
   Combining all three pieces yields $\left|\mathbb{E}[C_T(C_T - 1)] - \lambda_n^2\right| \le \frac{16 Q + 8 L_n + 4}{n + 1}$.

2. **Third factorial moment $\mathbb{E}[C_T(C_T - 1)(C_T - 2)] = 6 \sum_{1 \le i < j < k \le n} \mathbb{E}[Y_i Y_j Y_k]$:**
   - First, $6 \sum_{i < j < k} \mu_i \mu_j \mu_k = \lambda_n^3 + O(\frac{1}{n})$.
   - If $v_j / v_i \le \frac{n + 1}{2}$ or $v_k / v_j \le \frac{n + 1}{2}$, Lemma 2a forces $Y_i Y_j Y_k = 0$, and the omitted $\mu_i \mu_j \mu_k$ mass is at most $6 \cdot 2 n^2 L_n (2\delta_0)^3 \le \frac{96 L_n}{n + 1}$.
   - On triples with both gaps long-range, Lemma 2b applied first to $Y_i$ with $E = \{Y_j Y_k = 1\}$ (measurable in $v_{j-1} t$) and then to $Y_j$ with $E = \{Y_k = 1\}$ gives
     $$\left|\mathbb{E}[Y_i Y_j Y_k] - \mu_i \mu_j \mu_k\right| \;\le\; \frac{v_i}{v_{j-1}}\, \mathbb{E}[Y_j Y_k] + \mu_i\, \frac{v_j}{v_{k-1}}\, \mu_k.$$
     Summing over all long-range triples:
     - First sum: $6 \sum_{j < k} \mathbb{E}[Y_j Y_k] \sum_{i \le i_0(j)} \frac{v_i}{v_{j-1}} \le \frac{12 Q}{n + 1}\, \mathbb{E}[C_T(C_T - 1)] = O(\frac{Q}{n})$.
     - Second sum: $6 \left(\sum_i \mu_i\right) \sum_{j < k,\; \text{long}} \frac{v_j}{v_{k-1}} \mu_k \le 6 \lambda_n \cdot \frac{4 Q \lambda_n}{n + 1} \le \frac{96 Q}{n + 1}$.
   Hence $\mathbb{E}[C_T^2(C_T - 1)] = \mathbb{E}[C_T(C_T - 1)(C_T - 2)] + 2\,\mathbb{E}[C_T(C_T - 1)] = \lambda_n^2(\lambda_n + 2) + O(\frac{Q + \log n}{n})$.

3. **Evaluation of $\mathcal{H}_3^{(T)}$:** Note that $\lambda_n = 2 - \frac{2}{n+1}(1 + \sum_{i=2}^n \frac{1}{q_i}) \ge 2 - \frac{2}{n+1}(1 + \frac{n-1}{2}) = 1 - \frac{1}{n+1}$, so $\lambda_n^2(\lambda_n + 2)$ is bounded strictly away from $0$ (at least $2$ for $n \ge 5$). Substituting into Theorem 1(3) gives
   $$\mathcal{H}_3^{(T)}(V_n; \delta_0) = (1 - \lambda_n) + \frac{\lambda_n^4}{\lambda_n^2(\lambda_n + 2)} + O\!\left(\frac{Q + \log n}{n}\right) = \frac{2 - \lambda_n}{\lambda_n + 2} + O\!\left(\frac{Q + \log n}{n}\right).$$
   Since $\lambda_n \le 2 - \frac{2}{Q} + \frac{2}{Q(n+1)}$ and $\frac{2 - x}{x + 2}$ is decreasing in $x > 0$, we obtain $\frac{2 - \lambda_n}{\lambda_n + 2} \ge \frac{1}{2Q - 1} - O(\frac{1}{n})$. When $q_i \equiv q$, $\lambda_n = 2 - \frac{2}{q} + \frac{2}{q(n+1)} \to 2 - \frac{2}{q}$, giving exact limit $\frac{2/q}{4 - 2/q} = \frac{1}{2q - 1}$. $\square$

---

## 4. Exact Pure-`Fraction` Verifications & Empirical Discoveries (`REPRODUCED`)

All computational results below are certified strictly in Python stdlib `fractions.Fraction` (`check_forest_component_hankel_lrc.py`, zero floating-point trust, zero $\pi$, zero warnings under `-W error`):

1. **Exactness Transitions on Tight Benchmarks (Check 3):**
   - `Sporadic {1, 3, 4, 7}`: $\max_t C_T(t) = 2 \implies$ scalar $\mathcal{H}_3^{(T)} = 0$ **exact** (whereas plain $\mathcal{H}_5(N) = -0.00194 < 0$).
   - `Wills {1..n}` for $3 \le n \le 9$: $\max_t C_T(t) \le 2 \implies$ scalar $\mathcal{H}_3^{(T)} = 0$ **exact**.
   - `Wills {1..n}` for $10 \le n \le 13$: $\max_t C_T(t) = 3 \implies$ $2 \times 2$ $\mathcal{H}_5^{(T)} = 0$ **exact** (extending degree-5 exactness two dimensions beyond PR #36's $(n+1)\times(n+1)$ matrix $\mathcal{M}_5$, which broke at $n = 12$).
   - `Wills {1..14}`: honest transition ($\max_t C_T(t) = 4$, $\mathcal{H}_5^{(T)} = -0.000112$), restored to exact $0$ by $3 \times 3$ $\mathcal{H}_7^{(T)}$.

2. **100% Scalar Certification of Exhaustive $\binom{9}{6} \cup \binom{10}{7}$ (Check 4):**
   - $\binom{9}{6} = 84$ subsets of $\{1..9\}$ (1 tight, 83 non-tight): **83/83 (100%)** strictly positive via scalar $\mathcal{H}_3^{(T)}$ (exact `== g` on **46/83**, minimum `+0.007937`); **$2 \times 2$ $\mathcal{H}_5^{(T)}$ hits exact `== g` on 83/83 (100%)**.
   - $\binom{10}{7} = 120$ subsets of $\{1..10\}$ (1 tight, 119 non-tight): **119/119 (100%)** strictly positive via scalar $\mathcal{H}_3^{(T)}$ (exact `== g` on **21/119**, minimum `+0.004403`); **$2 \times 2$ $\mathcal{H}_5^{(T)}$ hits exact `== g` on 116/119 (97.5%)**.

3. **Exact Convergence $\mathcal{H}_3^{(T)}(\{1, q, \dots, q^{n-1}\}; \frac{1}{n+1}) \to \frac{1}{2q - 1}$ (Check 2):**
   Computed in exact `Fraction` via $O(q^2)$-per-triple interval tracking (verified identically against independent breakpoints on $(2, 7), (3, 5), (4, 4), (5, 5)$):
   - $q = 2$ (limit $\frac{1}{3} = 0.3333$): $n = 10 \to 0.2221$, $n = 20 \to 0.2783$, $n = 40 \to 0.3006$, $n = 60 \to 0.3140$.
   - $q = 3$ (limit $\frac{1}{5} = 0.2000$): $n = 10 \to 0.1465$, $n = 20 \to 0.1760$, $n = 40 \to 0.1818$, $n = 60 \to 0.1893$.
   - $q = 4$ (limit $\frac{1}{7} = 0.1429$): $n = 10 \to 0.1235$, $n = 20 \to 0.1307$, $n = 40 \to 0.1362$, $n = 60 \to 0.1403$.
   - $q = 5$ (limit $\frac{1}{9} = 0.1111$): $n = 10 \to 0.1077$, $n = 20 \to 0.1108$, $n = 40 \to 0.1090$, $n = 60 \to 0.1102$ (largest speed $5^{59} > 10^{41}$).

4. **Large Almost-Wills & Diverse Benchmarks (Checks 5–6):**
   - `Almost-Wills [1..n-1, n+1]`: scalar $\mathcal{H}_3^{(T)}$ exact for $n \le 10$ and $> 0$ at $n = 12$; $2 \times 2$ $\mathcal{H}_5^{(T)} > 0$ up to $n = 25$ (`+0.004184`); honest boundary at $n = 30$ (`-0.002912`), restored to **`+0.000977`** (85.3% of true `g = 0.001145`) by $3 \times 3$ $\mathcal{H}_7^{(T)}$.
   - Diverse suite (13/13 including Mersenne powers of 2, 3-smooth $M = 6, 9$, 5-smooth $M = 15$, primes `{2..13}` and `{2..17}`, Sidon `{1, 5, 19, 43}`, powers of 3/4/5): **13/13 certified $> 0$ by scalar $\mathcal{H}_3^{(T)}$**, and $\mathcal{H}_5^{(T)} \ge \mathcal{H}_5(N)$ on 13/13 (strictly larger on 12/13, equal at exact $g$ on $\{1, 2, 4\}$).

---

## 5. Honest Scope Boundaries & What Remains Uncertain

1. **Dependence on $k$ as $\max_t C_T(t)$ grows:** While collapsing $N_\delta(0) = n \mapsto C_T(0) = 1$ dramatically reduces the effective maximum on dense sets (`Wills` up to $n = 13$ has $\max C_T \le 3$), $\max_t C_T(t)$ still grows slowly with $n$ (`Almost-Wills n = 30` has $\max C_T = 7$, requiring $3 \times 3$ $\mathcal{H}_7^{(T)}$). Proving an all-$n$ bound for general dense non-divisibility sets without growing $k$ remains open.
2. **Non-divisibility lacunary sequences:** Theorem 2 uses divisibility $v_{i-1} \mid v_i$ to get exact interval structure for $Y_i$ and exact short-range disjointness. Extending the short-range disjointness / equidistribution proof to non-divisibility lacunary sequences $v_{i+1} / v_i \ge q$ is an open next step.
3. **Independent review:** Analytic Theorems 1 and 2 remain labeled `HYPOTHESIS` pending independent human verification.
