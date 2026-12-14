# Signed Spanning-Tree Degree-2 Bonferroni Inequality ($\mathcal{T}_2$), Exact Mersenne Dichotomy, and Pure-2-Body LRC for Smooth and Multi-Doubling Families

**Date:** 2026-12-14  
**Conventions:** $N = n + 1$ total runners; stationary reference runner $0$ and $k = n$ positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$; full Lonely Runner Conjecture (LRC) threshold $\delta_0 = \frac{1}{n + 1}$; bad-event indicators $X_v(t) = \mathbf{1}_{\{\|v t\| < \delta\}}$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with lonely Lebesgue measure $g(V; \delta) = \mathbb{P}(\forall\, v \in V,\; X_v = 0)$.

## Claim Status Summary

- **Theorem 1 (Universal Signed Spanning-Tree Degree-2 Bonferroni Inequality $\mathcal{T}_2$):** `HYPOTHESIS` (self-contained 4-line proof in any probability space; pending independent review; exhaustively verified on $\{0, 1\}^n \setminus \{\vec{0}\}$ for paths $n = 4\dots 12$ and 18 non-path rooted trees $n = 5\dots 10$).
- **Theorem 2 (Exact All-$n$ Mersenne Dichotomy for the Full Signed Degree-2 Boolean LP $\mathcal{B}_2$ on Powers of Two $V_n = \{1, 2, \dots, 2^{n-1}\}$):** `HYPOTHESIS` (self-contained analytic proof for all $n \ge 3$; pending independent review; verified in exact `Fraction` arithmetic for all 58 non-Mersenne $n \in [4, 65]$ and all 5 Mersenne $n \in \{3, 7, 15, 31, 63\}$).
- **Theorem 3 (Unconditional Pure-2-Body Full LRC for All Two-Doubling-Chain and Three-Doubling-Chain Families $L \ge 3$, Zero Mersenne Exceptions):** `HYPOTHESIS` (self-contained analytic proof for all $L \ge 3$ combining closed-form $B_2$ identities with exact `Fraction` verification of finite low-$L$ cases; pending independent review).
- **Theorem 4 (Exact Pure-2-Body $O(n^2)$ Certification of 3-Smooth and 5-Smooth Families & Independent Breakpoint Cross-Checks):** `REPRODUCED` (pure Python stdlib `fractions.Fraction`, zero floating-point trust, zero $\pi$, zero 3-body terms; verified via `python3 -W error check_signed_spanning_tree_degree2_lrc.py`).
- **Literature context (snapshot date 2026-12-14):** `LITERATURE` — Wills (1967), Cusick (1973), Bienia et al. (1998), Tao (2018), Rosenfeld (2025) for LRC; Kounias (1968), Hunter (1976), Worsley (1982) for spanning-tree Bonferroni bounds; prior branch PR #37 (`5697bde`) for the non-negative degree-2 Boolean sieve no-go theorem for all $n \ge 4$.

---

## 1. Motivation: Breaking the Degree-2 Barrier via Signed Anchors

In PR #37 (`5697bde`), Theorem 1 proved that **no non-negative degree-2 Boolean sieve**
$$f(\vec{x}) = 1 - \sum_{i=1}^n a_i x_i + \sum_{1 \le i < j \le n} b_{ij} x_i x_j \le \mathbf{1}_{\{\vec{x} = \vec{0}\}} \qquad (b_{ij} \ge 0)$$
can ever certify full LRC at $\delta_0 = \frac{1}{n + 1}$ for any $n \ge 4$ and any speed set $V \subset \mathbb{Z}_{>0}$: the universal pairwise overlap bound $\mathbb{E}[X_u X_v] \le \frac{1}{n + 1}$ ($n \ge 4$) forces every Hunter–Worsley spanning-tree bound $1 - \sum_{i=1}^n \mathbb{P}(A_i) + \sum_{e \in T} \mathbb{P}(A_e)$ to be $\le 1 - \frac{2n}{n+1} + \frac{n-1}{n+1} = 0$.

A natural question remained open: **is the non-negativity hypothesis $b_{ij} \ge 0$ merely technical, or can signed degree-2 polynomials ($b_{ij} \in \mathbb{R}$ allowed negative) strictly exceed $0$ at $\delta_0 = \frac{1}{n + 1}$?**

We resolve this completely:

1. **General probability theory (Theorem 1):** Allowing *paired signed anchor terms* $+(x_u x_v - x_u x_{p(v)})$ along any topological ordering of any rooted spanning tree $T$ yields a 4-line strict generalization $\mathcal{T}_2$ of the Hunter (1976) / Worsley (1982) inequality valid in **every** probability space.
2. **Exact Mersenne dichotomy (Theorem 2):** On $V_n = \{1, 2, 4, \dots, 2^{n-1}\}$ at $\delta_0 = \frac{1}{n + 1}$, the full signed degree-2 Boolean LP $\mathcal{B}_2(V_n; \delta_0)$ is **strictly positive if and only if $n + 1$ is not a power of $2$**:
   - For every non-Mersenne $n \ge 4$, $\mathcal{T}_2$ breaks the degree-2 barrier explicitly with $\mathcal{T}_2(V_n; \delta_0) = \frac{n - m - 1}{2^m (n + 1)} > 0$ ($m = \lfloor \log_2(n + 1) \rfloor$).
   - For every Mersenne $n = 2^{m+1} - 1$ ($m \ge 1$), an explicit closed-form interval probability distribution $q^{(m)}$ on $\{0, 1\}^n \setminus \{\vec{0}\}$ matches every 1-body and 2-body marginal identically, proving $\mathcal{B}_2(V_n; \delta_0) = 0$ even for arbitrary signed degree-2 polynomials.
3. **Unconditional pure-2-body LRC for multi-doubling chains and smooth sets (Theorems 3–4):** Cross-chain ratios of the form $3 \cdot 2^k$ shatter the Mersenne barrier, yielding unconditional pure-2-body all-$L \ge 3$ LRC proofs for $\{1, 3\} \cdot \{1, \dots, 2^{L-1}\}$ and $\{1, 3, 9\} \cdot \{1, \dots, 2^{L-1}\}$ (zero Mersenne exceptions) as well as $O(n^2)$ pure-`Fraction` certifications of 3-smooth sets up to $M = 384$ ($n = 31$, Mersenne) and 5-smooth sets up to $M = 120$ ($n = 36$).

---

## 2. Exact Bernoulli $B_2$ Pairwise Overlap Formula

For positive integers $u, v$ and $0 < \delta \le \frac{1}{2}$, let $g = \gcd(u, v)$, $a = u/g$, $b = v/g$ (coprime), and let $B_2(\{y\}) = \{y\}^2 - \{y\} + \frac{1}{6}$ be the 1-periodic second Bernoulli polynomial ($\{y\} = y - \lfloor y \rfloor \in [0, 1)$).

**Lemma 0 (`LITERATURE` / `REPRODUCED`).**
$$\mathbb{E}[X_u X_v] = 4\delta^2 + \frac{B_2(\{a\delta - b\delta\}) - B_2(\{a\delta + b\delta\})}{a b}.$$

*Proof.* Since $\mathbf{1}_{\{\|x\| < \delta\}} - 2\delta = B_1(\{x - \delta\}) - B_1(\{x + \delta\}) = \sum_{m \ne 0} \frac{\sin(2\pi m \delta)}{\pi m} e^{2\pi i m x}$ in $L^2(\mathbb{T})$, Parseval along the resonant lattice $a k_1 + b k_2 = 0$ ($k_1 = b m$, $k_2 = -a m$) gives
$$\mathbb{E}[X_u X_v] - 4\delta^2 = \frac{1}{ab} \sum_{m \ne 0} \frac{\sin(2\pi m a\delta)\sin(2\pi m b\delta)}{\pi^2 m^2} = \frac{1}{2ab} \sum_{m \ne 0} \frac{\cos(2\pi m (a-b)\delta) - \cos(2\pi m (a+b)\delta)}{\pi^2 m^2}.$$
Using $B_2(\{y\}) = \sum_{m \ne 0} \frac{\cos(2\pi m y)}{2\pi^2 m^2}$ gives the exact rational identity immediately. $\square$

---

## 3. Theorem 1: Universal Signed Spanning-Tree Degree-2 Bonferroni Inequality ($\mathcal{T}_2$)

**Theorem 1 (`HYPOTHESIS`).** *Let $A_1, \dots, A_n$ be arbitrary events in any probability space with indicators $x_i = \mathbf{1}_{A_i} \in \{0, 1\}$. Let $T$ be any rooted spanning tree on $\{1, \dots, n\}$ listed in any topological ordering $(v_1, v_2, \dots, v_n)$ (so the unique parent $p(v_r)$ of $v_r$ lies in $\{v_1, \dots, v_{r-1}\}$ for every $r \ge 2$). For each $r \in \{3, \dots, n\}$, choose any subset $S \subseteq \{3, \dots, n\}$ and for each $r \in S$ pick any earlier non-parent anchor $u_r \in \{v_1, \dots, v_{r-1}\} \setminus \{p(v_r)\}$. Then pointwise on $\{0, 1\}^n$,*
$$F_{T, S, \vec{u}}(\vec{x}) := 1 - \sum_{i=1}^n x_i + \sum_{r=2}^n x_{p(v_r)} x_{v_r} + \sum_{r \in S} \big(x_{u_r} x_{v_r} - x_{u_r} x_{p(v_r)}\big) \;\le\; \mathbf{1}_{\{\vec{x} = \vec{0}\}}.$$
*Taking expectations and optimizing $S$ and $\vec{u}$ gives the universal signed spanning-tree lower bound*
$$\mathbb{P}\!\left(\bigcap_{i=1}^n A_i^c\right) \;\ge\; \mathcal{T}_2(T, \text{order}) := 1 - \sum_{i=1}^n \mathbb{P}(A_i) + \sum_{r=2}^n \mathbb{P}(A_{p(v_r)} \cap A_{v_r}) + \sum_{r=3}^n \max\!\left(0,\; \max_{\substack{u \in \{v_1, \dots, v_{r-1}\} \\ u \ne p(v_r)}} \big(\mathbb{P}(A_u \cap A_{v_r}) - \mathbb{P}(A_u \cap A_{p(v_r)})\big)\right).$$

*Proof (4 lines).*
1. If $\vec{x} = \vec{0}$, then $F_{T, S, \vec{u}}(\vec{0}) = 1 = \mathbf{1}_{\{\vec{0} = \vec{0}\}}$.
2. Assume $\vec{x} \ne \vec{0}$. Let $H = T[\{i : x_i = 1\}]$ be the induced forest on active vertices, with $C \ge 1$ connected components. Since each component is a tree, $|V(H)| - |E(H)| = C$, so the Hunter–Worsley base satisfies
   $$1 - \sum_{i=1}^n x_i + \sum_{r=2}^n x_{p(v_r)} x_{v_r} = 1 - C.$$
3. Let $w^*$ be the **earliest** vertex in the topological ordering $(v_1, \dots, v_n)$ with $x_{w^*} = 1$. Every connected component $K$ of $H$ has a unique highest (closest-to-root) vertex $h(K)$, characterized by $x_{h(K)} = 1$ and either $h(K) = v_1$ or $x_{p(h(K))} = 0$. Clearly $w^*$ is the top vertex of its own component.
4. For any $r \in S$, the signed term $x_{u_r} x_{v_r} - x_{u_r} x_{p(v_r)} \in \{-1, 0, +1\}$ equals $+1$ if and only if $x_{u_r} = 1$, $x_{p(v_r)} = 0$, and $x_{v_r} = 1$. That simultaneously forces:
   - $v_r$ is the unique top vertex of its component of $H$ (since $x_{v_r} = 1$ and $x_{p(v_r)} = 0$), and
   - $v_r \ne w^*$ (since $u_r$ strictly precedes $v_r$ in the topological ordering and satisfies $x_{u_r} = 1$).
   Since distinct indices $r \in S$ correspond to distinct vertices $v_r$, at most $C - 1$ signed terms can equal $+1$. Therefore
   $$F_{T, S, \vec{u}}(\vec{x}) \;\le\; (1 - C) + (C - 1) \;=\; 0. \qquad \square$$

**Remark (Necessity of the topological ordering condition).** Allowing $u_r$ to be a descendant of $v_r$ violates the inequality: e.g. on path $1 - 2 - 3$ with $x = (0, 1, 1)$ ($C = 1$), $p(2) = 1$, $u_2 = 3$ gives $(1 - 1) + (x_3 x_2 - x_3 x_1) = +1 > 0$. Requiring $u_r$ to precede $v_r$ in a topological ordering eliminates this exact obstruction.

---

## 4. Theorem 2: Exact All-$n$ Mersenne Dichotomy on Powers of Two

Let $V_n = \{1, 2, 4, \dots, 2^{n-1}\}$, $D = n + 1$, $\delta_0 = \frac{1}{D}$, and let $\mathcal{B}_2(V; \delta)$ denote the optimum of the **full signed degree-2 Boolean linear program**:
$$\mathcal{B}_2(V; \delta) := \sup\!\left\{\mathbb{E}[f(X)] : f(\vec{x}) = c_0 + \sum_{i=1}^n c_i x_i + \sum_{1 \le i < j \le n} b_{ij} x_i x_j \le \mathbf{1}_{\{\vec{x} = \vec{0}\}} \;\forall \vec{x} \in \{0, 1\}^n\right\},$$
where all coefficients $c_0, c_i, b_{ij} \in \mathbb{R}$ are completely unconstrained in sign. By finite LP duality,
$$\mathcal{B}_2(V; \delta) = 0 \;\Longleftrightarrow\; \exists\, \text{probability distribution } q \text{ on } \{0, 1\}^n \setminus \{\vec{0}\} \text{ matching } \mathbb{E}_q[Y_i] = \mathbb{E}[X_i],\; \mathbb{E}_q[Y_i Y_j] = \mathbb{E}[X_i X_j].$$

**Theorem 2 (`HYPOTHESIS`).** *For every integer $n \ge 3$ and $V_n = \{1, 2, \dots, 2^{n-1}\}$ at $\delta_0 = \frac{1}{n + 1}$:*
1. *(Non-Mersenne positivity — breaks PR #37's barrier for all non-Mersenne $n \ge 4$):* *If $n + 1$ is not a power of $2$, let $m = \lfloor \log_2(n + 1) \rfloor \ge 2$ (so $2^m < n + 1 < 2^{m+1}$). Then*
   $$g(V_n; \delta_0) \;\ge\; \mathcal{B}_2(V_n; \delta_0) \;\ge\; \mathcal{T}_2(V_n; \delta_0) \;\ge\; \frac{n - m - 1}{2^m (n + 1)} \;>\; 0.$$
2. *(Exact Mersenne barrier):* *If $n + 1 = 2^{m+1}$ is a power of $2$ ($n = 2^{m+1} - 1$, $m \ge 1$), then*
   $$\mathcal{B}_2(V_n; \delta_0) \;=\; 0 \qquad \text{identically.}$$

*Proof.*
**Part 1 (Non-Mersenne $2^m < D < 2^{m+1}$, $m \ge 2$).** Note $n = D - 1 \ge 2^m \ge m + 2$, so $n - m - 1 \ge 1$. Along the doubling path $v_r = 2^{r-1}$ ($r = 1, \dots, n$), adjacent pairs satisfy $v_r / v_{r-1} = 2$ and $\mathbb{E}[X_{2^{r-2}} X_{2^{r-1}}] = \delta_0 = \frac{1}{D}$, so the Hunter–Worsley base vanishes:
$$1 - n \cdot \frac{2}{D} + (n - 1) \cdot \frac{1}{D} = 0.$$
Now apply Lemma 0 with $a = 1$, $A = \delta_0 = \frac{1}{D}$, and $b = 2^m$ vs. $b = 2^{m+1}$:
- For $b = 2^m$: set $B_m = \frac{2^m}{D} \in (\frac{1}{2}, 1)$. Since $D \ge 2^m + 1$, both $B_m - A = \frac{2^m - 1}{D} \in (0, 1)$ and $B_m + A = \frac{2^m + 1}{D} \in (0, 1]$, and $B_2(\{1\}) = B_2(0) = B_2(1) = \frac{1}{6}$, so
  $$B_2(\{B_m - A\}) - B_2(\{B_m + A\}) = (B_m - A)^2 - (B_m + A)^2 - \big((B_m - A) - (B_m + A)\big) = 2A(1 - 2B_m).$$
  Dividing by $2^m$ cancels $4A^2$ identically:
  $$\mathbb{E}[X_1 X_{2^m}] = 4A^2 + \frac{2A(1 - 2 \cdot 2^m A)}{2^m} = \frac{2A}{2^m} = \frac{2}{2^m D}.$$
- For $b = 2^{m+1}$: write $B_{m+1} = \frac{2^{m+1}}{D} = 1 + y$ with $y = \frac{2^{m+1} - D}{D}$. Since $2^m + 1 \le D \le 2^{m+1} - 1$, we have $y - A = \frac{2^{m+1} - D - 1}{D} \in [0, 1)$ and $y + A = \frac{2^{m+1} - D + 1}{D} \le \frac{2^m}{D} < 1$. Hence $\{B_{m+1} \pm A\} = y \pm A$, and
  $$B_2(\{B_{m+1} - A\}) - B_2(\{B_{m+1} + A\}) = 2A(1 - 2y) = 2A\left(3 - \frac{2^{m+2}}{D}\right).$$
  Dividing by $2^{m+1}$ again cancels $4A^2$ identically:
  $$\mathbb{E}[X_1 X_{2^{m+1}}] = 4A^2 + \frac{2A(3 - 2^{m+2} A)}{2^{m+1}} = \frac{3A}{2^m} = \frac{3}{2^m D}.$$

Subtracting gives the exact positive jump
$$\mathbb{E}[X_1 X_{2^{m+1}}] - \mathbb{E}[X_1 X_{2^m}] = \frac{1}{2^m D} = \frac{1}{2^m (n + 1)}.$$
By scale invariance of $\mathbb{E}[X_{2^u} X_{2^v}]$, for each $r \in \{m + 2, \dots, n\}$ (there are $n - m - 1 \ge 1$ such indices) we may pick earlier non-parent anchor $u_r = v_{r - m - 1} = 2^{r - m - 2}$ (preceding $p(v_r) = 2^{r - 2}$ since $m \ge 2$). Each such $r$ contributes $\frac{1}{2^m (n + 1)}$ to $\mathcal{T}_2$, proving Part 1.

**Part 2 (Mersenne $D = 2^{m+1}$, $n = 2^{m+1} - 1$, $m \ge 1$).** Set $\delta_0 = 2^{-(m+1)}$, so $p = 2\delta_0 = 2^{-m}$. For $0 \le i \le j \le n - 1$ with lag $d = j - i$, Lemma 0 yields:
- If $0 \le d \le m$: $B_d = 2^d \delta_0 = 2^{d - m - 1} \le \frac{1}{2}$, so $\{B_d \pm A\} = B_d \pm A \in [0, 1)$ (or $B_0 - A = 0$), giving $B_2(B_d - A) - B_2(B_d + A) = 2A(1 - 2 B_d)$ and hence $\mathbb{E}[X_{2^i} X_{2^j}] = 4A^2 + \frac{2A}{2^d} - 4A^2 = 2^{-m - d}$.
- If $d \ge m + 1$: $B_d = 2^{d - m - 1} \in \mathbb{Z}$, so $\{B_d - A\} = 1 - A$ and $\{B_d + A\} = A$; by $B_2(1 - z) = B_2(z)$, $B_2(\{B_d - A\}) - B_2(\{B_d + A\}) = 0$, giving $\mathbb{E}[X_{2^i} X_{2^j}] = 4\delta_0^2 = 2^{-2m}$.

Thus $F(i, j) := \mathbb{E}[X_{2^i} X_{2^j}] = g(j - i)$ where $g(d) = 2^{-m - \min(d, m)}$ for all $d \ge 0$. Notice that $g$ is both **non-increasing** and **discrete-convex** on $\mathbb{Z}_{\ge 0}$:
- $-\Delta g(d) = g(d) - g(d + 1) = 2^{-m - d - 1} > 0$ for $0 \le d \le m - 1$, and $0$ for $d \ge m$;
- $\Delta^2 g(d) = g(d) - 2 g(d + 1) + g(d + 2) = 2^{-m - d - 2} > 0$ for $0 \le d \le m - 2$, $2^{-2m} > 0$ for $d = m - 1$, and $0$ for $d \ge m$.

Now define weights $q^{(m)}_{a, b}$ on the $\binom{n + 1}{2}$ nonempty interval indicators $\vec{1}_{[a, b]} \in \{0, 1\}^n \setminus \{\vec{0}\}$ ($0 \le a \le b \le n - 1$) by the 2D mixed second difference (setting $F(i, j) = 0$ outside $0 \le i \le j \le n - 1$):
$$q^{(m)}_{a, b} := F(a, b) - F(a - 1, b) - F(a, b + 1) + F(a - 1, b + 1).$$
Checking all four boundary cases:
- Interior ($1 \le a \le b \le n - 2$): $q^{(m)}_{a, b} = \Delta^2 g(b - a) \ge 0$;
- Left boundary ($a = 0, b \le n - 2$): $q^{(m)}_{0, b} = -\Delta g(b) \ge 0$;
- Right boundary ($a \ge 1, b = n - 1$): $q^{(m)}_{a, n - 1} = -\Delta g(n - 1 - a) \ge 0$;
- Full interval ($a = 0, b = n - 1$): $q^{(m)}_{0, n - 1} = g(n - 1) = 2^{-2m} > 0$.

Hence $q^{(m)}_{a, b} \ge 0$ for all $0 \le a \le b \le n - 1$. By 2D telescoping, for every $0 \le i \le j \le n - 1$,
$$\sum_{a = 0}^{i} \sum_{b = j}^{n - 1} q^{(m)}_{a, b} = F(i, j) = \mathbb{E}[X_{2^i} X_{2^j}],$$
and summing over all intervals gives the total mass
$$\sum_{0 \le a \le b \le n - 1} q^{(m)}_{a, b} = \sum_{i = 0}^{n - 1} F(i, i) - \sum_{i = 0}^{n - 2} F(i, i + 1) = n \cdot 2^{-m} - (n - 1) \cdot 2^{-(m + 1)} = \frac{n + 1}{2^{m + 1}} = 1.$$
Therefore $q^{(m)}$ is an exact probability distribution on $\{0, 1\}^n \setminus \{\vec{0}\}$ reproducing every 1-body and 2-body marginal of $X$. By LP duality, $\mathcal{B}_2(V_n; \delta_0) = 0$. $\square$

---

## 5. Theorem 3: Unconditional Pure-2-Body Full LRC for All Two- and Three-Doubling-Chain Families ($L \ge 3$, Zero Mersenne Exceptions)

For integer $L \ge 3$, define the two-chain and three-chain geometric families:
$$V_{2, L} := \{1, 3\} \cdot \{1, 2, \dots, 2^{L - 1}\} \;\; (n = 2L), \qquad V_{3, L} := \{1, 3, 9\} \cdot \{1, 2, \dots, 2^{L - 1}\} \;\; (n = 3L).$$

**Theorem 3 (`HYPOTHESIS`).** *For every integer $L \ge 3$, both $V_{2, L}$ and $V_{3, L}$ satisfy full LRC strictly via the pure 2-body signed spanning-tree inequality:*
$$g\!\left(V_{2, L};\, \frac{1}{2L + 1}\right) \;\ge\; \mathcal{T}_2\!\left(V_{2, L};\, \frac{1}{2L + 1}\right) \;>\; 0, \qquad g\!\left(V_{3, L};\, \frac{1}{3L + 1}\right) \;\ge\; \mathcal{T}_2\!\left(V_{3, L};\, \frac{1}{3L + 1}\right) \;>\; 0.$$

*Proof.*
**Case A: Two chains $V_{2, L}$ ($n = 2L$, $D = 2L + 1$).**
Since $D = 2L + 1$ is odd, $D$ is **never** a power of $2$; thus $2^m < D < 2^{m+1}$ where $m = \lfloor \log_2(2L + 1) \rfloor$ and $2^m \le 2L$.
- For $L = 3$ ($n = 6$), Check 3 certifies $\mathcal{T}_2^{\mathrm{greedy}}(V_{2, 3}; \frac{1}{7}) = \frac{1}{21} > 0$.
- For $L = 4, 5$, Check 3 certifies canonical $\mathcal{T}_2(V_{2, 4}; \frac{1}{9}) = \frac{1}{27} > 0$ and $\mathcal{T}_2(V_{2, 5}; \frac{1}{11}) = \frac{5}{88} > 0$.
- For all $L \ge 6$: build the canonical spanning tree concatenating chain $1$ ($1 - 2 - \dots - 2^{L-1}$), bridge edge $(1, 3)$, and chain $2$ ($3 - 6 - \dots - 3 \cdot 2^{L-1}$). Every doubling edge has exact overlap $\delta_0 = \frac{1}{D}$, while the single ratio-3 bridge $(1, 3)$ has overlap $\mathbb{E}[X_1 X_3] = \frac{2}{3D}$ (by Lemma 0 for $D \ge 4$: $B_3 = \frac{3}{D}$, $B_3 + A = \frac{4}{D} \le 1$, giving $4A^2 + \frac{2A(1 - 6A)}{3} = \frac{2A}{3}$). Thus the Hunter–Worsley tree base equals $-\frac{1}{3D}$. Inside *each* chain of length $L$, the $L - m - 1$ vertices at indices $k \ge m + 1$ receive the exact intra-chain doubling bonus $\frac{1}{2^m D}$ from Theorem 2 Part 1, giving
  $$\mathcal{T}_2(V_{2, L}; \delta_0) \;\ge\; \frac{2(L - m - 1)}{2^m D} - \frac{1}{3D} \;=\; \frac{6(L - m - 1) - 2^m}{3 \cdot 2^m D}.$$
  Since $2^m \le 2L$, the numerator is at least $4L - 6(m + 1)$.
  - For $m = 3$ ($L \in \{6, 7\}$): $6(L - 4) - 8 = 6L - 32 \ge 4 > 0$.
  - For all $m \ge 4$ ($L \ge 8$): $2L \ge 2^m \ge 16 > 15 = 3(4 + 1)$, and $2^{m+1} - 3(m + 2) = (2^m - 3(m+1)) + (2^m - 3) > 0$ inductively, so $4L - 6(m + 1) \ge 2 \cdot 2^m - 6(m + 1) > 0$.

**Case B: Three chains $V_{3, L}$ ($n = 3L$, $D = 3L + 1$).**
- For $L = 3$ ($n = 9$), Check 3 certifies $\mathcal{T}_2^{\mathrm{greedy}}(V_{3, 3}; \frac{1}{10}) = \frac{1}{15} > 0$.
- For $4 \le L \le 21$ (including Mersenne $L = 5, n = 15$ with $\mathcal{T}_2 = \frac{31}{576}$ and Mersenne $L = 21, n = 63$ with $\mathcal{T}_2 = \frac{1255}{9216}$), Check 3 certifies canonical $\mathcal{T}_2 > 0$ in exact `Fraction` arithmetic.
- Use the canonical spanning tree concatenating chains $1, 3, 9$ via bridges $(1, 3)$ and $(3, 9)$. Both ratio-3 bridges contribute $\frac{2}{3D}$, so the Hunter–Worsley tree base equals $-\frac{2}{3D}$.
  - **Subcase B1 (Non-Mersenne $L \ge 22$):** Here $2^m < D < 2^{m+1}$ with $m \ge 6$ and $2^m \le 3L$. Intra-chain doubling bonuses across all 3 chains yield
    $$\mathcal{T}_2(V_{3, L}; \delta_0) \;\ge\; \frac{3(L - m - 1)}{2^m D} - \frac{2}{3D} \;=\; \frac{9(L - m - 1) - 2 \cdot 2^m}{3 \cdot 2^m D} \;\ge\; \frac{3L - 9(m + 1)}{3 \cdot 2^m D} \;\ge\; \frac{2^m - 9(m + 1)}{3 \cdot 2^m D} \;>\; 0$$
    because $2^6 = 64 > 63 = 9(6 + 1)$ and $2^{m+1} - 9(m+2) = (2^m - 9(m+1)) + (2^m - 9) > 0$ for all $m \ge 6$.
  - **Subcase B2 (Mersenne $D = 3L + 1 = 2^{m+1}$ with $m \ge 7$ odd):** Here $\delta_0 = 2^{-(m+1)}$. By Lemma 0 with $a = 1$:
    - At $b = 3 \cdot 2^{m-1}$: $B = \frac{3}{4}$ and $A = 2^{-(m+1)} \le \frac{1}{8}$, so $\{B \pm A\} = \frac{3}{4} \pm A \in (\frac{1}{2}, 1)$ and $B_2(\frac{3}{4} - A) - B_2(\frac{3}{4} + A) = -A$, giving $\mathbb{E}[X_1 X_{3 \cdot 2^{m-1}}] = 4A^2 - \frac{2A}{3 \cdot 2^m}$.
    - At $b = 3 \cdot 2^m$: $B = \frac{3}{2}$, so $\{B \pm A\} = \frac{1}{2} \pm A$ and $B_2(\frac{1}{2} - A) - B_2(\frac{1}{2} + A) = 0$, giving $\mathbb{E}[X_1 X_{3 \cdot 2^m}] = 4A^2$.
    Subtracting yields the exact cross-chain jump
    $$\mathbb{E}[X_1 X_{3 \cdot 2^m}] - \mathbb{E}[X_1 X_{3 \cdot 2^{m-1}}] = \frac{2}{3 \cdot 2^m D}.$$
    In the canonical topological ordering (chain $1$ before chain $2$ before chain $3$), every vertex $v = 3 \cdot 2^j$ ($m \le j \le L - 1$, $L - m$ vertices) can choose earlier anchor $u = 2^{j - m}$ in chain $1$, and every vertex $v = 9 \cdot 2^j$ ($m \le j \le L - 1$, $L - m$ vertices) can choose earlier anchor $u = 3 \cdot 2^{j - m}$ in chain $2$. Each of these $2(L - m)$ vertices contributes $\frac{2}{3 \cdot 2^m D}$, giving
    $$\mathcal{T}_2(V_{3, L}; \delta_0) \;\ge\; 2(L - m) \cdot \frac{2}{3 \cdot 2^m D} - \frac{2}{3D} \;=\; \frac{2}{3 \cdot 2^m D}\big(2L - 2m - 2^m\big) \;=\; \frac{2}{9 \cdot 2^m D}\big(2^m - 6m - 2\big) \;>\; 0$$
    since $2^7 = 128 > 44 = 6(7) + 2$ and $2^m > 6m + 2$ for all $m \ge 7$. $\square$

---

## 6. Theorem 4: Pure-2-Body $O(n^2)$ Smooth-Set Certification & Honest Scope Boundaries (`REPRODUCED`)

All computational results below are certified strictly in Python stdlib `fractions.Fraction` (`check_signed_spanning_tree_degree2_lrc.py`, total runtime `7.07s`, zero warnings under `-W error`, zero floating-point trust):

| Family | Tested Scope | Certified $\mathcal{T}_2 > 0$ | Highlight Exact Values | Honest Boundaries ($\mathcal{T}_2 \le 0$) |
| :--- | :--- | :---: | :--- | :--- |
| Powers of 2 $\{1..2^{n-1}\}$ | $n = 3\dots 65$ | **58 / 58** non-Mersenne | Exact $\frac{n - m - 1}{2^m (n + 1)}$ | Mersenne $n \in \{3, 7, 15, 31, 63\}$ ($\mathcal{B}_2 = 0$ exact) |
| 2-chain $\{1, 3\}\cdot\{1..2^{L-1}\}$ | $L = 3\dots 25$ ($n = 6\dots 50$) | **23 / 23** (all $L \ge 3$ analytic) | $L = 3$: $+\frac{1}{21}$; $L = 4$: $+\frac{1}{27}$ | $L = 2$ ($\{1, 2, 3, 6\}$): $\mathcal{T}_2 = 0$ |
| 3-chain $\{1, 3, 9\}\cdot\{1..2^{L-1}\}$ | $L = 3\dots 23$ ($n = 9\dots 69$) | **21 / 21** (all $L \ge 3$ analytic) | Mersenne $L = 5$: $+\frac{31}{576}$; $L = 21$: $+\frac{1255}{9216}$ | $L = 2$ ($\{1, 2, 3, 6, 9, 18\}$): $\mathcal{T}_2 = 0$ |
| 3-smooth $\{2^a 3^b \le M\}$ | $M \in \{8, 12, \dots, 384\}$ ($n = 6\dots 31$) | **19 / 19** (incl. Mersenne $n = 15, 31$) | $M = 48$ ($n=15$): $+0.069444$; $M = 384$ ($n=31$): $+0.123939$ | $M = 6$ ($n=5$): $-0.027778$; $M = 9$ ($n=7$): $0$ |
| 5-smooth $\{2^a 3^b 5^c \le M\}$ | $M \in \{20, \dots, 120\}$ ($n = 14\dots 36$) | **9 / 9** (incl. Mersenne $n = 15$) | $M = 24$ ($n=15$): $+0.039583$; $M = 120$ ($n=36$): $+0.063534$ | $M = 15$ ($n=11$): $-0.023148$ |
| Signed 2D box $\{1, 2, 6, 12\}$ | $n = 4, \delta_0 = 1/5$ | **1 / 1** | Exact $+\frac{1}{15}$ (true $g(1/5) = \frac{1}{5}$) | — |

### What Remains Uncertain / Explicit Scope Boundaries

1. **Doubling-rich scope of $\mathcal{T}_2$:** $\mathcal{T}_2$ relies on spanning-tree edges with pairwise overlap close to $\delta_0$ (primarily ratio-$2$ edges, which uniquely achieve $\mathbb{E}[X_u X_v] = \delta_0$ for $n \ge 5$). For doubling-free or dense arithmetic sets (e.g., Wills $\{1, \dots, n\}$, powers of $3$, or dissociated/Sidon sets), the spanning-tree defect dominates the signed 2-body bonuses and $\mathcal{T}_2 \le 0$; those regimes require higher-order sieves such as the Phase–Boolean Hybrid Operator (PR #37) or Multi-Runner Boolean–Hankel Sieves (PR #36).
2. **Sharpness of $\mathcal{T}_2$ vs. full $\mathcal{B}_2$ on general sets:** Theorem 2 establishes exactness of the positivity threshold on $V_n = \{1, 2, \dots, 2^{n-1}\}$, but on non-geometric sets $\mathcal{B}_2$ can strictly exceed $\mathcal{T}_2$ (for example, signed 4-cycles and higher-genus subgraphs not captured by a single spanning tree).
3. **Independent review:** Theorems 1, 2, and 3 are currently `HYPOTHESIS` (unreviewed proof candidates) and require independent human mathematical verification before promotion.
