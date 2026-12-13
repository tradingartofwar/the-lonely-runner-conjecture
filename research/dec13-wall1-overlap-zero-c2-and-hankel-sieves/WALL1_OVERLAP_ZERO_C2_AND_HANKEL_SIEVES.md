# Wall-1 Overlap Anatomy, the Zero-$C_2$ Quadratic Sieve $Q_{m^*}$, and the Hankel–Stieltjes Moment Sieve Hierarchy

## Claim status

- **Theorems 1–4 (new analytic results):** `HYPOTHESIS` (unreviewed proof candidates; awaiting independent human mathematical review).
- **Exact rational / integer verifications in `check_wall1_overlap_zero_c2_and_hankel_sieves.py`:** `REPRODUCED` / `OBSERVED` (100% pure Python `Fraction` / integer arithmetic, zero uncertified floating-point steps).
- **Cited prior work:** `LITERATURE` (snapshot as of December 13, 2026).

---

## Notation and convention

Consistent with PR #22–#25 and the recent dilation-spillover literature (Hu–Jing, October 2026; Perarnau–Serra, 2025), we write $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ for the **$n$ distinct positive moving speeds** relative to a stationary reference runner at speed $0$ (`k = N - 1` in the `N`-total-runner convention, full Lonely Runner threshold $\mathrm{ML}(V) \ge \frac{1}{n + 1}$).

For $\delta \in (0, 1/2)$, $B(v; \delta) := \{x \in \mathbb{T} : \|vx\|_{\mathbb{T}} < \delta\}$, $N_\delta(x) := \sum_{v \in V} \mathbf{1}_{B(v; \delta)}(x)$ is the raw Bohr multiplicity, $M_\delta(x)$ is the deduplicated Farey-arc multiplicity (keeping only the widest arc at each reduced rational center $a/q \in \mathbb{T}$), and
$$
g(\delta) := \mu\big(\{x \in \mathbb{T} : N_\delta(x) = 0\}\big) = \mu\big(\{x \in \mathbb{T} : M_\delta(x) = 0\}\big).
$$
The total excess overlap is $L_{\mathrm{tot}}(V; \delta) := 2n\delta - (1 - g(\delta)) = \int_{\mathbb{T}} (N_\delta(x) - 1)_+\, dx$, and the Type-I (shared-center deduplication) loss is $L_{\mathrm{I}}(V; \delta) := 2n\delta - \int_{\mathbb{T}} M_\delta(x)\, dx = 2\delta L(V)$, where
$$
L(V) := \sum_{v \in V} S(v), \qquad S(v) := \frac{1}{v} \sum_{q \in D(v)} \varphi(q), \qquad D(v) := \{q \mid v : \exists u \in V,\; u < v,\; q \mid u\}.
$$

---

## Motivation: Diagnosing Wall 1 and Lifting Moment Sieves Beyond Pairwise Correlations

PR #23–#24 identified two structural walls separating pairwise methods from the full Lonely Runner Conjecture:
- **Wall 2** (the $\frac{1}{\sqrt{2}\,n}$ pairwise spillover ceiling) was broken in PR #25 via optimal degree-4/6 discrete-convex dilation spillover ($\mathcal{D}_{4, 2}$, $\mathcal{D}_{6, 1, 5}$), the degree-3 quadratic sieve $Q_4$, and $\pi$-free $r$-body syzygy-height bounds.
- **Wall 1** is the exponential-in-$1/\theta$ collapse of pure Type-I overlap on density-$\theta$ subsets $A \subseteq \{1, \dots, M\}$, witnessed sharply by $P$-rough sets $W_P(M)$ (PR #23, Theorem 3).

This note dissects Wall 1 completely and introduces two new exact sieve families that require **zero dilation**:

1. **Theorem 1 (Wall-1 Overlap Anatomy):** Proves an elementary, $\pi$-free 4-line Cube-GCD $\leftrightarrow$ Type-I inequality $\sum_{u < v} (\frac{\gcd(u,v)}{\max(u,v)})^3 \le \frac{4}{3} L(V)$; proves that **even full single-box overlap $L_{\mathrm{tot}}(V_j; \delta)$** collapses identically to $L_{\mathrm{I}}(V_j; \delta)$ whenever $\delta \le \frac{1}{2M}$ (so breaking Wall 1 across multi-box partitions *must* use inter-box / global Type-II overlap); establishes the exact **two-term overlap floor** $L_{\mathrm{tot}}(V; \delta) \ge L_{\mathrm{I}}(V; \delta) + \frac{(\mathbb{E}[M_\delta^{\underline{2}}])^2}{2\mathbb{E}[M_\delta^{\underline{2}}] + \mathbb{E}[M_\delta^{\underline{3}}]}$ (jumping to $\frac{1}{3}$ on $P$-rough sets where $L_{\mathrm{I}} \to 0$); and notes the classical elementary linear-in-$\theta$ prime-modulus escape on standalone dense boxes.
2. **Theorem 2 (Zero-$C_2$ Quadratic Sieve $Q_{m^*}$):** Shows that choosing the continuous real root $m^*(\delta) := 1 + 3(n - 2)\delta$ in $Q_m(a) = -\frac{1}{m^2}(a-1)(a-m)^2 \le \mathbf{1}_{a=0}$ **identically cancels the entire pairwise correlation sum $C_2$**, yielding the exact full-LRC 3-body cumulant criterion (valid for every $n \ge 4$ and every $V$ regardless of $C_2$):
   $$
   g\!\left(\frac{1}{n + 1}\right) \ge \frac{(n - 1)(8n - 25)}{(n + 1)(4n - 5)^2} - \left(\frac{n + 1}{4n - 5}\right)^2 T_3\!\left(V;\; \frac{1}{n + 1}\right).
   $$
3. **Theorem 3 (Hankel–Stieltjes Moment Sieve Hierarchy $\mathcal{H}_{2k+1}$):** Derives the universal $k \times k$ Hankel lower bound on $\mathbb{P}(X = 0)$ via excess-weighted moments $s_j = \mathbb{E}[X^j(X - 1)]$, obtaining exact closed-form Poisson laws $\mathcal{H}_3(\mathrm{Pois}(\lambda)) = \frac{2-\lambda}{\lambda+2}$ and $\mathcal{H}_5(\mathrm{Pois}(\lambda)) = \frac{2(3-\lambda)}{\lambda^2+4\lambda+6}$ (reaching $+\frac{1}{9}$ at $\lambda = 2$ and crossing $0$ at $\lambda = 3$, i.e. $\delta = \frac{3}{2n}$ with zero dilation), together with the exact integer-root degree-5 witness $R_5(a) = -\frac{1}{324}(a-1)(a-3)^2(a-6)^2 \le \mathbf{1}_{a=0}$. On deduplicated $M_\delta$ at $\delta = \frac{1}{n+1}$, $\mathcal{H}_5(M_\delta)$ captures **94.6%–100.0%** of true $g(\frac{1}{n+1})$ across all 13 canonical speed families.
4. **Theorem 4 (Zero-Dilation Explicit 5-Body Full LRC & Beyond $\frac{1}{n}$):** Combines $R_5$ (and its $\lambda$-optimal Hankel witnesses) with the $\pi$-free $r$-body syzygy-height lattice bounds of PR #25 to certify $\Lambda_5(V) \ge 122\,n \implies \mathrm{ML}(V) > \frac{1}{n}$ for **every** $n \ge 5$ (a **30.8×** reduction from PR #25's $C_4 = 3761$, with zero dilation!), and pushes strictly beyond $\frac{1}{n}$ to $\frac{1.10}{n}$ ($197\,n$, $n \ge 5$), $\frac{1.25}{n}$ ($514\,n$, $n \ge 8$), and $\frac{1.35}{n}$ ($1002\,n$, $n \ge 15$).

---

## Theorem 1 (`HYPOTHESIS`): Wall-1 Overlap Anatomy

Let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ and $\delta \in (0, 1/2)$.

1. **Exact Cube-GCD $\leftrightarrow$ Type-I inequality (and general $\alpha > 2$).**
   $$
   \sum_{\substack{u, v \in V \\ u < v}} \left(\frac{\gcd(u, v)}{\max(u, v)}\right)^3 \;\le\; \frac{4}{3}\, L(V) \;=\; \frac{2}{3\delta}\, L_{\mathrm{I}}(V; \delta).
   $$
   More generally, for every real $\alpha > 2$,
   $$
   \sum_{\substack{u, v \in V \\ u < v}} \left(\frac{\gcd(u, v)}{\max(u, v)}\right)^\alpha \;\le\; \left(\frac{1}{2} + \frac{1}{\alpha - 2}\right) \sum_{v \in V} S(v)^{\alpha - 2}.
   $$
   In particular, at $\alpha = 4$, $\sum_{u < v} (\frac{\gcd(u, v)}{\max(u, v)})^4 \le \sum_{v \in V} S(v)^2 \le L(V)$.

2. **Exact single-box small-$\delta$ obstruction (sharpening Wall 1 to full $L_{\mathrm{tot}}$).** If $A \subseteq \{1, 2, \dots, M\}$ and $\delta \le \frac{1}{2M}$, then all arcs of the deduplicated family at distinct reduced Farey centers $a/q$ ($q \le M$) are pairwise disjoint; hence $M_{A, \delta}(x) \le 1$ everywhere on $\mathbb{T}$ and
   $$
   L_{\mathrm{tot}}(A; \delta) \;\equiv\; L_{\mathrm{I}}(A; \delta) \qquad (\forall\, \delta \le \tfrac{1}{2M}).
   $$
   Consequently, if $V = \bigsqcup_{j=1}^K q_j A$ is a disjoint union of $K$ dilates of a $P$-rough subset $A = W_P(M)$ of density $\theta = |A|/M$ with $K \ge \frac{1}{2\theta}$ (so $\delta = \frac{1}{2|V|} = \frac{1}{2 K \theta M} \le \frac{1}{2M}$), then **every** single-box superadditive overlap bound $\sum_{j=1}^K L_{\mathrm{tot}}(q_j A; \delta) = \sum_{j=1}^K L_{\mathrm{I}}(q_j A; \delta)$ still collapses to $\exp(-C/\theta)$.

3. **Exact two-term overlap decomposition and Paley–Zygmund Type-II floor.** For every $V$ and every $\delta \in (0, 1/2)$,
   $$
   L_{\mathrm{tot}}(V; \delta) \;=\; L_{\mathrm{I}}(V; \delta) + \int_{\mathbb{T}} \big(M_\delta(x) - 1\big)_+\, dx \;\ge\; L_{\mathrm{I}}(V; \delta) + \frac{\big(\mathbb{E}[M_\delta^{\underline{2}}]\big)^2}{2\,\mathbb{E}[M_\delta^{\underline{2}}] + \mathbb{E}[M_\delta^{\underline{3}}]},
   $$
   with the second term interpreted as $0$ if $M_\delta \le 1$ a.e.

4. **Elementary linear-in-$\theta$ escape on standalone dense boxes.** If $A \subseteq \{1, \dots, M\}$ has size $n = \theta M$, set $k := \lceil \frac{1}{2\theta} \rceil + 1$ (so $2(k - 1)n \ge M$) and let $q$ be any prime with $q \ge 2(k - 1)n + 2$. Then there exists $a \in \{1, \dots, q - 1\}$ with $\min_{v \in A} \|a v / q\|_{\mathbb{T}} \ge \frac{k}{q}$, giving $\mathrm{ML}(A) \ge \frac{k}{q} = \frac{1 + (2 - o(1))\theta}{2n}$ as $n \to \infty$ (via prime gaps $q = (1 + o(1)) 2(k - 1)n$).

### Proof of Theorem 1

**Part 1.** Fix $v \in V$ with $D(v) \ne \emptyset$ (so $S(v) \in (0, 1)$). For every $g \in D(v)$, every divisor $q \mid g$ also lies in $D(v)$, so $\frac{g}{v} = \frac{1}{v}\sum_{q \mid g} \varphi(q) \le \frac{1}{v}\sum_{q \in D(v)} \varphi(q) = S(v)$. Writing $v' := v/g \in \mathbb{Z}_{\ge 2}$, we have $v' \ge M := \max(2, \lceil 1/S(v) \rceil)$, so $1/M \le S(v)$ in both cases ($M = 2 \iff S(v) \ge 1/2$, and $M = \lceil 1/S(v) \rceil \ge 3 \implies 1/M \le S(v)$). For a fixed $g \in D(v)$, every $u \in V$ with $u < v$ and $\gcd(u, v) = g$ has the form $u = g u'$ with $1 \le u' < v/g$ and $\gcd(u', v/g) = 1$, so there are at most $\varphi(v/g) \le v/g$ such $u$. Therefore, for every $\alpha > 2$,
$$
\sum_{\substack{u \in V \\ u < v}} \left(\frac{\gcd(u, v)}{v}\right)^\alpha \le \sum_{g \in D(v)} \varphi\!\left(\frac{v}{g}\right) \left(\frac{g}{v}\right)^\alpha \le \sum_{\substack{v' \mid v \\ v' \ge M}} \frac{1}{(v')^{\alpha - 1}} \le \sum_{m = M}^{\infty} \frac{1}{m^{\alpha - 1}}.
$$
- For $\alpha = 3$, telescoping gives $\sum_{m=M}^\infty \frac{1}{m^2} < \sum_{m=M}^\infty \frac{1}{(m - 1/2)(m + 1/2)} = \frac{1}{M - 1/2} = \frac{M}{M - 1/2} \cdot \frac{1}{M} \le \frac{4}{3} S(v)$ (since $\frac{M}{M - 1/2} \le \frac{2}{3/2} = \frac{4}{3}$ for all $M \ge 2$). Summing over $v \in V$ yields $\sum_{u < v} (\frac{\gcd(u,v)}{\max(u,v)})^3 \le \frac{4}{3} L(V)$.
- For general $\alpha > 2$, the integral test gives $\sum_{m=M}^\infty m^{1-\alpha} \le M^{1-\alpha} + \int_M^\infty x^{1-\alpha}\,dx = (M^{-1} + (\alpha-2)^{-1}) M^{2-\alpha} \le (\frac{1}{2} + \frac{1}{\alpha-2}) S(v)^{\alpha - 2}$.

**Part 2.** For any two distinct reduced fractions $\frac{a_1}{q_1} \ne \frac{a_2}{q_2}$ with $1 \le q_1, q_2 \le M$, their circular distance is at least $\frac{1}{q_1 q_2}$, while the sum of their arc half-widths is $\delta(\frac{1}{q_1} + \frac{1}{q_2}) = \frac{\delta(q_1 + q_2)}{q_1 q_2} \le \frac{2M\delta}{q_1 q_2} \le \frac{1}{q_1 q_2}$ whenever $\delta \le \frac{1}{2M}$. Because the arcs are open, they are pairwise disjoint, so $M_{A, \delta} \le 1$ everywhere and $\mu(\bigcup_{v \in A} B(v; \delta)) = \int_{\mathbb{T}} M_{A, \delta}\,dx$. Thus $L_{\mathrm{tot}}(A; \delta) = 2|A|\delta - \int M_{A, \delta} = L_{\mathrm{I}}(A; \delta)$. Dilation invariance $L_{\mathrm{tot}}(q_j A; \delta) = L_{\mathrm{tot}}(A; \delta)$ and $L_{\mathrm{I}}(q_j A; \delta) = L_{\mathrm{I}}(A; \delta)$ gives the multi-box consequence.

**Part 3.** Because $\{M_\delta = 0\} = \{N_\delta = 0\}$, $1 - g(\delta) = \int \mathbf{1}_{M_\delta \ge 1}\,dx = \int M_\delta\,dx - \int (M_\delta - 1)_+\,dx$, giving the exact identity $L_{\mathrm{tot}}(V; \delta) = L_{\mathrm{I}}(V; \delta) + \int (M_\delta - 1)_+\,dx$. Applying Cauchy–Schwarz to $(M_\delta - 1)_+ = (M_\delta - 1)\mathbf{1}_{M_\delta \ge 1}$ (see Theorem 3 below) yields $\int (M_\delta - 1)_+\,dx \ge \frac{(\mathbb{E}[M_\delta(M_\delta - 1)])^2}{\mathbb{E}[M_\delta^2(M_\delta - 1)]} = \frac{(\mathbb{E}[M_\delta^{\underline{2}}])^2}{2\mathbb{E}[M_\delta^{\underline{2}}] + \mathbb{E}[M_\delta^{\underline{3}}]}$.

**Part 4.** Since $q > M$ is prime, every $v \in A$ is coprime to $q$, so $a \mapsto a v \bmod q$ permutes $\{1, \dots, q - 1\}$ and has exactly $2(k - 1)$ solutions to $\|av/q\|_{\mathbb{T}} < k/q$. By the union bound, at most $2(k - 1)n < q - 1$ residues $a \in \{1, \dots, q - 1\}$ fail for some $v \in A$. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): The Zero-$C_2$ Quadratic Sieve $Q_{m^*}$ and 3-Body Cumulant Reduction of Full LRC

For any real $m \ne 0$, define $Q_m(a) := -\frac{1}{m^2}(a - 1)(a - m)^2 = 1 - a + \frac{2(m - 1)}{m^2} a^{\underline{2}} - \frac{1}{m^2} a^{\underline{3}}$. Let $X_i := \mathbf{1}_{B(v_i; \delta)}$, $p := 2\delta$, $Y_i := X_i - p$, and define the centered correlation sums $C_2 := \sum_{i \ne j} \mathbb{E}[Y_i Y_j]$ and $T_3(V; \delta) := \sum_{\text{distinct } i,j,k} \mathbb{E}[Y_i Y_j Y_k]$.

1. **Universal zero-$C_2$ cancellation.** For every integer $n \ge 3$, every speed set $V$ of size $n$, and every $\delta \in (0, 1/2)$, $Q_m(a) \le \mathbf{1}_{a = 0}$ for all $a \in \mathbb{Z}_{\ge 0}$ and all $m \in \mathbb{R} \setminus \{0\}$. Setting the continuous parameter
   $$
   m^*(\delta) := 1 + \frac{3}{2}(n - 2) p = 1 + 3(n - 2)\delta > 1
   $$
   annihilates the $C_2$-coefficient identically, giving
   $$
   g(\delta) \;\ge\; \mathbb{E}\big[Q_{m^*}(N_\delta)\big] \;=\; Q_{m^*}^{\mathrm{indep}}(n, \delta) \;-\; \frac{1}{\big(1 + 3(n - 2)\delta\big)^2}\, T_3(V; \delta).
   $$
2. **Exact full-LRC 3-body cumulant criterion ($\delta = \frac{1}{n + 1}$).** At $\delta = \frac{1}{n + 1}$, $m^* = \frac{4n - 5}{n + 1}$, and for **every** $n \ge 4$ and **every** speed set $V$ with $|V| = n$,
   $$
   g\!\left(\frac{1}{n + 1}\right) \;\ge\; \frac{(n - 1)(8n - 25)}{(n + 1)(4n - 5)^2} \;-\; \left(\frac{n + 1}{4n - 5}\right)^2 T_3\!\left(V;\; \frac{1}{n + 1}\right).
   $$
   In particular, $T_3(V; \frac{1}{n + 1}) < \frac{(n - 1)(8n - 25)}{(n + 1)^3}$ — and a fortiori $T_3(V; \frac{1}{n + 1}) \le 0$ — unconditionally implies strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$, with **zero** hypothesis on pairwise GCDs or $C_2$.
3. **Sub-LRC Poisson limit ($\delta = \frac{\alpha}{n}$, $\alpha \in [0, 1)$).** Setting $m = 1 + 3\alpha$ yields
   $$
   Q_{1 + 3\alpha}^{\mathrm{Pois}}(2\alpha) = \frac{(1 - \alpha)(2\alpha^2 + 5\alpha + 1)}{(1 + 3\alpha)^2} > 0 \qquad (\forall\, \alpha \in [0, 1)).
   $$

### Proof of Theorem 2

For any real $m \ne 0$, $Q_m(0) = -\frac{1}{m^2}(-1)(-m)^2 = 1$, while for every integer $a \ge 1$, $(a - 1) \ge 0$ and $(a - m)^2 \ge 0$, so $Q_m(a) \le 0 = \mathbf{1}_{a = 0}$. Substituting the exact factorial-moment expansions $\mathbb{E}[N_\delta^{\underline{2}}] = n^{\underline{2}}p^2 + C_2$ and $\mathbb{E}[N_\delta^{\underline{3}}] = n^{\underline{3}}p^3 + 3(n - 2)p C_2 + T_3$ gives
$$
\mathbb{E}[Q_m(N_\delta)] = Q_m^{\mathrm{indep}}(n, \delta) + \frac{2(m - 1) - 3(n - 2)p}{m^2}\, C_2 - \frac{1}{m^2} T_3.
$$
Setting $m = m^*(\delta) = 1 + \frac{3}{2}(n - 2)p$ forces $2(m - 1) - 3(n - 2)p = 0$. At $p = \frac{2}{n + 1}$, $m^* = \frac{4n - 5}{n + 1}$ and direct rational simplification yields
$$
1 - \frac{2n}{n + 1} + \frac{6(n - 2)(n + 1)}{(4n - 5)^2} \cdot \frac{4 n(n - 1)}{(n + 1)^2} - \frac{(n + 1)^2}{(4n - 5)^2} \cdot \frac{8 n(n - 1)(n - 2)}{(n + 1)^3} = \frac{(n - 1)(8n - 25)}{(n + 1)(4n - 5)^2},
$$
which is strictly positive for all $n \ge 4$. Substituting $m = 1 + 3\alpha$ and $\lambda = 2\alpha$ into $1 - \lambda + \frac{2(m-1)}{m^2}\lambda^2 - \frac{1}{m^2}\lambda^3$ gives $\frac{(1 - \alpha)(2\alpha^2 + 5\alpha + 1)}{(1 + 3\alpha)^2}$. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): The Hankel–Stieltjes Moment Sieve Hierarchy ($\mathcal{H}_3$, $\mathcal{H}_5$, and $R_5$)

Let $X$ be any $\mathbb{Z}_{\ge 0}$-valued random variable with finite moments of order $2k + 1$ ($k \ge 1$). Define the excess-weighted moments $s_j := \mathbb{E}[X^j (X - 1)]$ ($j \ge 1$), the $k \times k$ Hankel matrix $H^{(k)}_{i, j} := s_{i + j}$ ($1 \le i, j \le k$), and $\vec{b}^{(k)} := (s_1, \dots, s_k)^T$.

1. **Universal Hankel lower bound.** For every polynomial $r(a) = 1 - \sum_{j=1}^k u_j a^j$, the degree-$(2k + 1)$ polynomial $P_r(a) := -(a - 1) r(a)^2$ satisfies $P_r(a) \le \mathbf{1}_{a = 0}$ for all $a \in \mathbb{Z}_{\ge 0}$, and
   $$
   \mathbb{E}[P_r(X)] = 1 - \mathbb{E}[X] + 2 \vec{u}^T \vec{b}^{(k)} - \vec{u}^T H^{(k)} \vec{u}.
   $$
   Whenever $H^{(k)}$ is positive definite, maximizing over $\vec{u} \in \mathbb{R}^k$ gives the unique optimal bound
   $$
   \mathbb{P}(X = 0) \;\ge\; \mathcal{H}_{2k + 1}(X) \;:=\; 1 - \mathbb{E}[X] + \big(\vec{b}^{(k)}\big)^T \big(H^{(k)}\big)^{-1} \vec{b}^{(k)},
   $$
   with **exact equality** $\mathcal{H}_{2k + 1}(X) = \mathbb{P}(X = 0)$ whenever $|\mathrm{supp}(X) \cap \mathbb{Z}_{\ge 2}| \le k$ (interpreting $(\vec{b}^{(k)})^T (H^{(k)})^{-1} \vec{b}^{(k)}$ via the pseudoinverse when $H^{(k)}$ is singular of rank $< k$, in which case $\mathcal{H}_{2k + 1}(X)$ already equals $\mathbb{P}(X = 0)$).
2. **Closed-form $k = 1$ ($\mathcal{H}_3 = Q_{\mathrm{opt}}$) and $k = 2$ ($\mathcal{H}_5$) sieves.**
   $$
   \mathcal{H}_3(X) = 1 - \mathbb{E}[X] + \frac{s_1^2}{s_2} = \sup_{m \ne 0} \mathbb{E}[Q_m(X)], \qquad \mathcal{H}_5(X) = 1 - \mathbb{E}[X] + \frac{s_1^2 s_4 - 2 s_1 s_2 s_3 + s_2^3}{s_2 s_4 - s_3^2}.
   $$
   On a Poisson($\lambda$) random variable ($\lambda > 0$),
   $$
   \mathcal{H}_3\big(\mathrm{Pois}(\lambda)\big) = \frac{2 - \lambda}{\lambda + 2} \quad (\text{root } \lambda = 2), \qquad \mathcal{H}_5\big(\mathrm{Pois}(\lambda)\big) = \frac{2(3 - \lambda)}{\lambda^2 + 4\lambda + 6} \quad (\text{root } \lambda = 3).
   $$
3. **Exact integer-root degree-5 witness at full LRC ($\lambda = 2$).** At $\lambda = 2$, the $\mathcal{H}_5$-optimal parameters are $(u_1, u_2) = (\frac{1}{2}, -\frac{1}{18})$, yielding the integer-root polynomial
   $$
   R_5(a) := -\frac{1}{324}(a - 1)(a - 3)^2(a - 6)^2 = 1 - a + \frac{77}{162} a^{\underline{2}} - \frac{23}{162} a^{\underline{3}} + \frac{1}{36} a^{\underline{4}} - \frac{1}{324} a^{\underline{5}} \le \mathbf{1}_{a = 0},
   $$
   which attains $\mathbb{E}[R_5(\mathrm{Pois}(2))] = \frac{1}{9}$ (82.1% of $e^{-2}$) with **zero dilation**.

### Proof of Theorem 3

**Part 1.** Since $r(0) = 1$, $P_r(0) = -(0 - 1) \cdot 1^2 = 1$; for every integer $a \ge 1$, $a - 1 \ge 0$ and $r(a)^2 \ge 0$, so $P_r(a) \le 0 = \mathbf{1}_{a = 0}$. Rewriting $P_r(a) = 1 - a + (a - 1)(1 - r(a)^2)$ for all $a \in \mathbb{Z}_{\ge 0}$ (note that at $a = 0$, $1 - 0 + (-1)(1 - 1) = 1$) and expanding $1 - r(a)^2 = 2\sum_{j=1}^k u_j a^j - \sum_{i, j=1}^k u_i u_j a^{i+j}$ gives $\mathbb{E}[P_r(X)] = 1 - \mathbb{E}[X] + 2 \vec{u}^T \vec{b}^{(k)} - \vec{u}^T H^{(k)} \vec{u}$. Since $H^{(k)}$ is the Gram matrix of $\{X, X^2, \dots, X^k\}$ under the nonnegative measure $(X - 1)\mathbf{1}_{X \ge 2}\, d\mathbb{P}$, it is positive semidefinite; when positive definite, its unique maximizer is $\vec{u}^* = (H^{(k)})^{-1} \vec{b}^{(k)}$. If $\mathrm{supp}(X) \cap \mathbb{Z}_{\ge 2} = \{a_1, \dots, a_m\}$ with $m \le k$, choosing $r(a) = \prod_{t=1}^m (1 - a/a_t)$ vanishes on all of $\mathrm{supp}(X) \cap \mathbb{Z}_{\ge 2}$, so $P_r(X) = \mathbf{1}_{X = 0}$ almost surely.

**Parts 2–3.** Using the exact Stirling identities $a(a-1) = a^{\underline{2}}$, $a^2(a-1) = a^{\underline{3}} + 2a^{\underline{2}}$, $a^3(a-1) = a^{\underline{4}} + 5a^{\underline{3}} + 4a^{\underline{2}}$, and $a^4(a-1) = a^{\underline{5}} + 9a^{\underline{4}} + 19a^{\underline{3}} + 8a^{\underline{2}}$, we obtain for $X \sim \mathrm{Pois}(\lambda)$: $s_1 = \lambda^2$, $s_2 = \lambda^3 + 2\lambda^2$, $s_3 = \lambda^4 + 5\lambda^3 + 4\lambda^2$, $s_4 = \lambda^5 + 9\lambda^4 + 19\lambda^3 + 8\lambda^2$. Direct algebra yields $\det H^{(2)} = s_2 s_4 - s_3^2 = \lambda^5(\lambda^2 + 4\lambda + 6)$, $\mathcal{H}_5(\mathrm{Pois}(\lambda)) = \frac{2(3 - \lambda)}{\lambda^2 + 4\lambda + 6}$, and at $\lambda = 2$, $(u_1, u_2) = (\frac{1}{2}, -\frac{1}{18})$, where $1 - \frac{a}{2} + \frac{a^2}{18} = \frac{1}{18}(a - 3)(a - 6)$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Zero-Dilation Explicit Full LRC and Beyond $\frac{1}{n}$ via Degree-5 Hankel Sieves

Let $\Lambda_5(V) := \min_{v_1 < \dots < v_5 \in V} R(v_1, \dots, v_5)$ be the uniform 5-body linear syzygy height of $V$ (noting $\Lambda_2 \ge \Lambda_3 \ge \Lambda_4 \ge \Lambda_5$). Combining the $\lambda$-optimal degree-5 Hankel witnesses $P_{r_\lambda}(a) \le \mathbf{1}_{a = 0}$ (Theorem 3, with zero dilation) with the exact $r = 2$ Bernoulli bound and $\pi$-free $r$-body syzygy-height lattice bounds ($r = 3, 4, 5$, PR #25 Theorem 3):

- **Full LRC ($\mathrm{ML}(V) > \frac{1}{n} > \frac{1}{n + 1}$) for every $n \ge 5$:**
  $$
  \Lambda_5(V) \ge 122\, n \implies \mathrm{ML}(V) > \frac{1}{n} \qquad (\text{via } R_5,\; a_0 = \tfrac{1}{9},\; \mathbf{30.8\times}\text{ sharper than PR \#25's } C_4 = 3761).
  $$
- **Strictly beyond $\frac{1}{n}$ (all zero dilation):**
  - $\Lambda_5(V) \ge 197\, n \implies \mathrm{ML}(V) > \frac{1.10}{n}$ for **every** $n \ge 5$ ($a_0 = \frac{40}{491}$);
  - $\Lambda_5(V) \ge 514\, n \implies \mathrm{ML}(V) > \frac{1.25}{n}$ for **every** $n \ge 8$ ($a_0 = \frac{4}{89}$);
  - $\Lambda_5(V) \ge 1002\, n \implies \mathrm{ML}(V) > \frac{1.35}{n}$ for **every** $n \ge 15$ ($a_0 = \frac{20}{803}$).

### Proof of Theorem 4

For each target $\lambda \in \{2, \frac{11}{5}, \frac{5}{2}, \frac{27}{10}\}$, let $P_{r_\lambda}(a) = 1 - a + c_2 a^{\underline{2}} + c_3 a^{\underline{3}} + c_4 a^{\underline{4}} + c_5 a^{\underline{5}} \le \mathbf{1}_{a = 0}$ be the $\mathcal{H}_5$-optimal degree-5 witness at Poisson mean $\lambda$ (satisfying $c_2 > 0, c_3 < 0, c_4 > 0, c_5 < 0$). At $\delta = \frac{\lambda}{2n}$, the independent expectation is a degree-4 polynomial in $t := 1/n$, $P^{\mathrm{indep}}(n; \lambda) = a_0 + \sum_{k=1}^4 a_k t^k$, which for all $n \ge N_0$ is bounded below by the exact rational constant $a_0 + \sum_{a_k < 0} a_k N_0^{-k}$.

Because $\delta h_r = \frac{\lambda}{2n} \cdot \frac{C_5 n}{r - 1} = \frac{\lambda C_5}{2(r - 1)}$ is independent of $n$, bounding $r = 2$ from below via the exact Bernoulli bound $\frac{2\delta}{\Lambda_2}$, $r = 3, 5$ from above via $U_r(\lambda, C_5, \eta_r)$, and $r = 4$ from below via $L_4(\lambda, C_5, \eta_4)$ yields a uniform upper bound $\mathrm{Err}(\infty)$ valid for every $n \ge N_0$ (using $p_r(n) < 1$), and exact finite-$n$ bounds $\mathrm{Err}(n)$ for each $n \in [n_{\min}, N_0 - 1]$. All margins (and $(1 + \eta_r)\delta < 1/2$) are certified strictly positive in 100% pure `Fraction` arithmetic in `check_wall1_overlap_zero_c2_and_hankel_sieves.py`. $\blacksquare$

---

## Exact computational evidence (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-wall1-overlap-zero-c2-and-hankel-sieves/check_wall1_overlap_zero_c2_and_hankel_sieves.py` completes in `1.31s` with pure `Fraction` / integer arithmetic:

| Test family at $\delta = \frac{1}{n + 1}$ | Exact $g(\delta)$ | $\mathcal{H}_3(M_\delta)$ | $\mathcal{H}_5(M_\delta)$ | $\mathcal{H}_5(M_\delta)/g(\delta)$ |
| :--- | :---: | :---: | :---: | :---: |
| Wills $[1..6]$ (tight) | $0$ | $0$ | $0$ | **100.0% (exact)** |
| Wills $T_1 = [1, 3, 4, 7]$ (tight) | $0$ | $-0.012333$ | $0$ | **100.0% (exact)** |
| $T_2 = [1, 2, 3, 5, 6]$ | $0.088889$ | $0.088889$ | $0.088889$ | **100.0% (exact)** |
| Almost-Wills $[1, 2, 3, 4, 5, 7]$ | $0.016327$ | $0.016327$ | $0.016327$ | **100.0% (exact)** |
| Powers of 2 ($n = 6$) | $0.232143$ | $0.232143$ | $0.232143$ | **100.0% (exact)** |
| 2-rough $[1, 3, 5, 7, 9, 11]$ | $0.119357$ | $0.102795$ | $0.119357$ | **100.0% (exact)** |
| Shifted AP $[3..8]$ | $0.149660$ | $0.142133$ | $0.149660$ | **100.0% (exact)** |
| 5-rough $[1, 7, 11, 13, 17, 19]$ | $0.144632$ | $0.112737$ | $0.143913$ | **99.5%** |
| Primes $n = 6$ | $0.081062$ | $0.053170$ | $0.080055$ | **98.8%** |
| Lacunary $[1, 3, 10, 31, 97, 293]$ | $0.134086$ | $0.083656$ | $0.130528$ | **97.3%** |
| Primes $n = 8$ | $0.058578$ | $0.023959$ | $0.056781$ | **96.9%** |
| Primes $n = 10$ | $0.075744$ | $0.032631$ | $0.072483$ | **95.7%** |
| Big-gap coprime | $0.131957$ | $0.064436$ | $0.124805$ | **94.6%** |

---

## Literature context and open frontier (as of December 13, 2026)

- **Bounded-speed / dense-box frontier:** Tao (2018) proved full LRC for $\max V \le 1.2 n$; Bohman–Peng (2022) reached $2n - \exp(C(\log\log n)^2)$; Pomerance improved this to $2n - c(\log n)^2$; and a December 2026 preprint (`hexagonmath.org/pdf/2612.01658v1`) extends full LRC to $(2 + \varepsilon)n$ via non-effective compactness. Theorem 1(4) is the classical elementary prime-modulus argument noted for comparison against Wall 1's $\exp(-C/\theta)$ barrier.
- **Relation to PR #23–#25 and Hu–Jing (`arXiv:2610.23790v1`, Oct 2026):** Theorem 1(2) proves why any single-box superadditive decomposition (PR #23/#24) cannot escape $\exp(-C/\theta)$ when boxes are evaluated at $\delta \le \frac{1}{2M}$, while Theorems 1(3), 2, and 3 provide global deduplicated and zero-$C_2$ moment sieves ($\mathcal{H}_3, \mathcal{H}_5, Q_{m^*}$) that bypass pairwise GCD energy altogether.
- **Open problems remaining:**
  1. Bounding $T_3(V; \frac{1}{n + 1})$ directly in Theorem 2 using *irreducible* (full-support) 3-body syzygies $k_1 v_1 + k_2 v_2 + k_3 v_3 = 0$ ($k_1 k_2 k_3 \ne 0$) without any hypothesis on $\Lambda_2(V)$.
  2. Combining the global two-term overlap floor $L_{\mathrm{I}}(V; \delta) + \mathrm{PZ}(M_\delta)$ or $\mathcal{H}_5(M_\delta)$ with an average-case 3-body/5-body structural dichotomy to obtain a large, non-exponential unconditional constant $c$ in $\mathrm{ML}(V) > \frac{1 + c}{2n}$ (and push toward full LRC).
