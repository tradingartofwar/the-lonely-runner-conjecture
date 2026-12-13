# The Farey-Bridge Representation: Exact Path-Connectivity Equivalence, Pillar Isolation, and Full-LRC Proofs for Smooth and Divisor Speed Families

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, 3, and 4 below.  
- **Exact rational verifications (`REPRODUCED` / `OBSERVED`):** All finite checks and exact rational witness certificates in [`check_farey_bridge_and_smooth_lrc.py`](check_farey_bridge_and_smooth_lrc.py) (standard library only, 100% exact `Fraction` / integer arithmetic, zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026, building on common-center deduplication (cf. Hu & Jing, `arXiv:2610.23790v1`, Oct 16, 2026, Section 3.1) and exact rational formulations of the common-start Lonely Runner Conjecture. No claim of priority or resolution of the general conjecture is made.

Run the complete exact-arithmetic verifier from the repository root:

```bash
python3 -W error research/dec13-farey-bridge-and-smooth-lrc/check_farey_bridge_and_smooth_lrc.py
```

---

## 1. Motivation: Seeing Past the Measure-Zero Blindspot

Every purely measure-theoretic approach to the Lonely Runner Conjecture (union bound, Fourier $L^2$, Riesz products, dilation spillover) attempts to prove that the lonely set $\{t \in \mathbb{T} : \min_{v \in V} \|t v\| \ge \delta\}$ has **positive Lebesgue measure**. At the conjectured threshold $\delta = \frac{1}{N}$ ($N = |V| + 1$), however, canonical tight clocks $V = \{1, 2, \dots, N - 1\}$ have lonely set of **measure zero** (finitely many isolated points $a/N$ with $\gcd(a, N) = 1$).

This note develops a complementary **combinatorial–topological** representation that:
1. Detects measure-zero singleton lonely points without loss of information;
2. Depends essentially on the common-start phase-locking $s = 0$ (which anchors all bad arcs at exact rational centers $a/q$);
3. Unites additive speed size and multiplicative divisibility inside a single Farey-determinant edge inequality — and, as an immediate payoff via lossless common-center deduplication, proves the **full $\frac{1}{N}$ Lonely Runner Conjecture** unconditionally for all $3$-smooth initial sets, all $5$-smooth initial sets, all large $B$-smooth initial sets (for any fixed prime $B \ge 3$), and broad infinite families of divisor speed sets $\operatorname{Div}(M)$ (none of which are lacunary or dissociated).

---

## 2. Theorem 1 — Exact Farey-Bridge Equivalence, Pillar Isolation, and Stepping-Stone Speed Jumps

### Setup

Let $N \ge 3$, $n = N - 1$, and $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ with $\mathrm{ML}(V) := \max_{t \in \mathbb{T}} \min_{v \in V} \|t v\|$. Define the **divisor closure** and **minimal multiple** map:
$$Q(V) \;:=\; \{q \in \mathbb{Z}_{>0} : \exists\, v \in V,\; q \mid v\}, \qquad v_q \;:=\; \min\{v \in V : q \mid v\} \quad (q \in Q(V)).$$
For each reduced rational $a/q \in [0, 1/2]$ with $q \in Q(V)$ and $\gcd(a, q) = 1$ (including $0/1$ for $q = 1$), define the **maximal open bad arc** at threshold $1/N$:
$$J_N(a/q) \;:=\; \left(\frac{a}{q} - \frac{1}{N v_q},\;\; \frac{a}{q} + \frac{1}{N v_q}\right) \subset \mathbb{R}.$$
Let $G_N(V)$ be the **Farey-Bridge Graph** whose vertices are the reduced rationals $\{a/q \in [0, 1/2] : q \in Q(V),\; \gcd(a, q) = 1\}$ and where two distinct vertices $a_1/q_1 \ne a_2/q_2$ share an edge iff $J_N(a_1/q_1) \cap J_N(a_2/q_2) \ne \emptyset$.

### Statement

1. **(Lossless common-center deduplication & exact Farey-Bridge equivalence):** At every reduced rational $a/q$, all open arcs $I_{v, a v/q}(1/N) = (\frac{a}{q} - \frac{1}{N v}, \frac{a}{q} + \frac{1}{N v})$ for $v \in V$ with $q \mid v$ are nested inside $J_N(a/q)$. Two distinct vertices $a_1/q_1 \ne a_2/q_2$ of $G_N(V)$ share an edge if and only if they satisfy the exact **Farey-determinant inequality**
   $$\gcd(q_1, q_2) \;\le\; \big|a_1 q_2 - a_2 q_1\big| \;<\; \frac{q_1 q_2}{N}\left(\frac{1}{v_{q_1}} + \frac{1}{v_{q_2}}\right).$$
   Moreover,
   $$\mathrm{ML}(V) < \frac{1}{N} \;\;\Longleftrightarrow\;\; 2 \in Q(V) \;\text{ and }\; \frac{0}{1},\; \frac{1}{2} \text{ lie in the same connected component of } G_N(V).$$
2. **(Zero-Swallowing Pillar Isolation for all $q \le N$):** For every $q \in Q(V)$ with $1 \le q \le N$ and every $a$ with $\gcd(a, q) = 1$, **no** distinct vertex $b/r \ne a/q$ in $G_N(V)$ has $a/q \in J_N(b/r)$.
3. **(Pairwise Disjointness of the $\mathcal{F}_{\lfloor N/2 \rfloor}$ Farey Skeleton):** Any two distinct vertices $a_1/q_1 \ne a_2/q_2$ with $\frac{q_1 + q_2}{\gcd(q_1, q_2)} \le N$ (in particular, all pairs with $q_1, q_2 \le \lfloor N/2 \rfloor$) have **disjoint** open arcs $J_N(a_1/q_1) \cap J_N(a_2/q_2) = \emptyset$. Consequently, in any strict counterexample ($\mathrm{ML}(V) < 1/N$, which forces $\{1, \dots, N\} \subseteq Q(V)$), all $\sum_{q=1}^{\lfloor N/2 \rfloor} \varphi(q)$ arcs at centers in the Farey sequence $\mathcal{F}_{\lfloor N/2 \rfloor}$ are pairwise disjoint, and every Farey gap between adjacent fractions $a_1/q_1 < a_2/q_2$ in $\mathcal{F}_{\lfloor N/2 \rfloor}$ with $q_1 + q_2 < N$ is nonempty and must be bridged entirely by arcs with denominator $r > \lfloor N/2 \rfloor$.
4. **(Mandatory Stepping-Stone Speed Jumps):** In any strict counterexample ($\mathrm{ML}(V) < 1/N$), for every $q \in \{1, \dots, N\}$ and $\gcd(a, q) = 1$ (with $0 < a/q < 1/2$, or right side at $0/1$ and left side at $1/2$), escaping the endpoints $\frac{a}{q} \pm \frac{1}{N v_q}$ forces vertices $b_+/r_+ > a/q$ and $b_-/r_- < a/q$ ($r_\pm \in Q(V)$) satisfying
   $$v_{r_\pm} \;\ge\; r_\pm \;>\; \left(\frac{N \gcd(q, r_\pm)}{q} - 1\right) v_q.$$
   In particular:
   - At $q = 1$: $v_{\max} \ge v_{r_+} \ge r_+ > (N - 1) v_1$ (immediately proving $\mathrm{ML}(\{1, \dots, N-1\}) \ge \frac{1}{N}$).
   - At $q = N$: for every unit fraction $a/N$ ($\gcd(a, N) = 1$), each stepping stone $b_\pm / r_\pm$ either has $r_\pm > v_N$, or satisfies $\gcd(N, r_\pm) = 1$ with $r_\pm \equiv \mp a^{-1} \pmod N$ (and if $r_\pm \notin V$, then $r_\pm > \frac{1}{2} v_N$).

### Proof

1. Since $v_q = \min\{v \in V : q \mid v\}$, the arc $J_N(a/q)$ contains $I_{v, a v/q}(1/N)$ for every $v \in V$ divisible by $q$, so $\bigcup_{v \in V} B^\circ(v; 1/N) = \bigcup_{q \in Q(V),\, \gcd(a,q)=1} J_N(a/q)$ on $\mathbb{T}$. Two open intervals $(x_1 - \rho_1, x_1 + \rho_1)$ and $(x_2 - \rho_2, x_2 + \rho_2)$ intersect iff $|x_1 - x_2| < \rho_1 + \rho_2$; substituting $x_i = a_i/q_i$, $\rho_i = \frac{1}{N v_{q_i}}$, and multiplying by $q_1 q_2$ gives the Farey-determinant inequality (since $a_1/q_1 \ne a_2/q_2$ forces $a_1 q_2 - a_2 q_1 \in \gcd(q_1, q_2)\mathbb{Z} \setminus \{0\}$).
   By symmetry $t \mapsto -t$, $\mathrm{ML}(V) < 1/N$ iff the open arcs cover the compact connected interval $[0, 1/2]$. Note $1/2 \in J_N(b/r)$ for $b/r \ne 1/2$ would give $|1/2 - b/r| = \frac{|r - 2b|}{2r} \ge \frac{1}{2r} \ge \frac{1}{N v_r}$ (for $N \ge 2$), impossible; hence covering $1/2$ requires $2 \in Q(V)$. Since $[0, 1/2]$ is connected, an open cover by intervals containing $0 \in J_N(0/1)$ and $1/2 \in J_N(1/2)$ exists iff $0/1$ and $1/2$ are connected in the intersection graph $G_N(V)$ (and conversely, the union of open intervals along any path from $0/1$ to $1/2$ is a connected subset of $\mathbb{R}$ containing $\{0, 1/2\}$, hence all of $[0, 1/2]$).

2. For any $1 \le q \le N$ and $b/r \ne a/q$, we have $|a r - b q| \ge 1$ and $v_r \ge r$, so
   $$\left|\frac{a}{q} - \frac{b}{r}\right| \;=\; \frac{|a r - b q|}{q r} \;\ge\; \frac{1}{q r} \;\ge\; \frac{1}{N r} \;\ge\; \frac{1}{N v_r},$$
   whence $a/q \notin J_N(b/r)$.

3. For distinct $a_1/q_1 \ne a_2/q_2$, using $v_{q_i} \ge q_i$,
   $$\frac{q_1 q_2}{N}\left(\frac{1}{v_{q_1}} + \frac{1}{v_{q_2}}\right) \;\le\; \frac{q_1 + q_2}{N} \;\le\; \gcd(q_1, q_2) \;\le\; |a_1 q_2 - a_2 q_1|,$$
   so the strict edge inequality in (1) fails. In any strict counterexample, covering $1/q$ ($1 \le q \le N$) forces $q \in Q(V)$ since $\|v/q\| \ge 1/q \ge 1/N$ whenever $q \nmid v$. For adjacent fractions $a_1/q_1 < a_2/q_2$ in $\mathcal{F}_{\lfloor N/2 \rfloor}$, $a_2 q_1 - a_1 q_2 = 1$, so the gap between $J_N(a_1/q_1)$ and $J_N(a_2/q_2)$ has length $\frac{1}{q_1 q_2} - \frac{1}{N v_{q_1}} - \frac{1}{N v_{q_2}} \ge \frac{N - (q_1 + q_2)}{N q_1 q_2} > 0$ whenever $q_1 + q_2 < N$.

4. Consider $t_+ := \frac{a}{q} + \frac{1}{N v_q}$ ($q \le N$). Since $t_+ \notin J_N(a/q)$, some distinct $b_+/r_+ \in G_N(V)$ must satisfy $t_+ \in J_N(b_+/r_+)$. By (2), no arc with $b/r < a/q$ can even reach $a/q < t_+$, so $b_+/r_+ > a/q$. Therefore $a/q$ and $b_+/r_+$ share an edge with $D := b_+ q - a r_+ \ge \gcd(q, r_+)$, so
   $$\gcd(q, r_+) \;\le\; D \;<\; \frac{q r_+}{N v_q} + \frac{q r_+}{N v_{r_+}} \;\le\; \frac{q r_+}{N v_q} + \frac{q}{N},$$
   which rearranges to $v_{r_+} \ge r_+ > (\frac{N \gcd(q, r_+)}{q} - 1) v_q$ (and identically for $t_- = \frac{a}{q} - \frac{1}{N v_q}$). When $q = N$: if $d := \gcd(N, r_+) \ge 2$, then $d < \frac{r_+}{v_N} + 1 \implies r_+ > (d - 1) v_N \ge v_N$; if $d = 1$ and $r_+ \le v_N$, then $1 \le b_+ N - a r_+ < \frac{r_+}{v_N} + \frac{r_+}{v_{r_+}} \le 2$, forcing $b_+ N - a r_+ = 1$ (hence $r_+ \equiv -a^{-1} \pmod N$), and if $r_+ \notin V$ then $v_{r_+} \ge 2 r_+$, forcing $1 < \frac{r_+}{v_N} + \frac{1}{2} \implies r_+ > \frac{1}{2} v_N$. $\square$

---

## 3. Theorem 2 — Lossless Deduplicated Effective-Density Bound

### Statement

For every finite set $V \subset \mathbb{Z}_{>0}$ of size $n = N - 1$, define its **deduplicated Euler sum** and **effective density**:
$$S(V) \;:=\; \sum_{q \in Q(V)} \frac{\varphi(q)}{v_q} \;\le\; n, \qquad \rho(V) \;:=\; \frac{S(V)}{n} \;\in\; (0, 1].$$
Then unconditionally (zero induction):
$$\mathrm{ML}(V) \;\ge\; \frac{1}{2\, S(V)} \;=\; \frac{1}{2 n\, \rho(V)}.$$
In particular, **whenever $S(V) \le \frac{N}{2}$, the full Lonely Runner Conjecture $\mathrm{ML}(V) \ge \frac{1}{N}$ holds for $V$** (with strict inequality $\mathrm{ML}(V) > \frac{1}{N}$ whenever $S(V) < \frac{N}{2}$). If $V$ is **divisor-closed** ($d \mid v \in V \implies d \in V$), then $Q(V) = V$, $v_q = q$, and $S(V) = \sum_{v \in V} \frac{\varphi(v)}{v}$.

### Proof

For any $0 < \delta < 1/2$, the open bad set $\bigcup_{v \in V} B^\circ(v; \delta) = \bigcup_{q \in Q(V)} \bigcup_{\gcd(a, q) = 1} (\frac{a}{q} - \frac{\delta}{v_q}, \frac{a}{q} + \frac{\delta}{v_q})$ has Lebesgue measure at most the sum of the lengths of the deduplicated arcs:
$$\mu\!\left(\bigcup_{v \in V} B^\circ(v; \delta)\right) \;\le\; \sum_{q \in Q(V)} \varphi(q) \cdot \frac{2\delta}{v_q} \;=\; 2\delta\, S(V).$$
If $\delta < \frac{1}{2 S(V)}$, the right-hand side is strictly less than $1$, so $\mathbb{T}$ is not covered and $\mathrm{ML}(V) \ge \delta$; letting $\delta \uparrow \frac{1}{2 S(V)}$ yields $\mathrm{ML}(V) \ge \frac{1}{2 S(V)}$. Moreover, at $\delta = \frac{1}{2 S(V)}$, a finite cover of the connected compact circle $\mathbb{T}$ by open arcs must have strictly positive pairwise overlap, hence total arc length strictly greater than $1$; thus $2\delta S(V) \le 1$ already implies $\mathbb{T} \not\subseteq \bigcup_{v \in V} B^\circ(v; \delta)$, i.e., $\mathrm{ML}(V) \ge \delta$. Taking $\delta = \frac{1}{N}$ gives $S(V) \le \frac{N}{2} \implies \mathrm{ML}(V) \ge \frac{1}{N}$ (and $S(V) < \frac{N}{2} \implies \mathrm{ML}(V) \ge \frac{1}{2 S(V)} > \frac{1}{N}$). $\square$

*(Benchmark on the canonical tight clock $V = \{1, \dots, n\}$: $S(V) = \sum_{q=1}^n \frac{\varphi(q)}{q} \sim \frac{6}{\pi^2} n$, so this one-line bound already yields $\mathrm{ML}(\{1, \dots, n\}) \ge \frac{\pi^2 - o(1)}{12 n} \approx \frac{0.8225}{n}$.)*

### Corollary 2.1 — Adversarial Augmentation Stability (Defeating All Missing-Prime Witnesses)

Let $V_0 \subset \mathbb{Z}_{>0}$ be any finite speed set with $S(V_0) < \frac{|V_0| + 1}{2}$, and let $W \subset \mathbb{Z}_{>0} \setminus V_0$ be **any** set of additional positive integer speeds with
$$|W| \;\le\; |V_0| + 1 - 2\, S(V_0).$$
Then $V := V_0 \sqcup W$ satisfies $S(V) \le \frac{|V| + 1}{2}$, and hence satisfies the **full Lonely Runner Conjecture** $\mathrm{ML}(V) \ge \frac{1}{|V| + 1}$ unconditionally.

**Proof.** Compute $S(V_0 \sqcup \{w\}) - S(V_0)$ directly by partitioning the divisors $q \mid w$:
- For $q \mid w$ with $q \notin Q(V_0)$: adds $\frac{\varphi(q)}{w}$.
- For $q \mid w$ with $q \in Q(V_0)$ and $w < v_q$: changes $\frac{\varphi(q)}{v_q}$ to $\frac{\varphi(q)}{w}$, increasing $S$ by $\varphi(q)(\frac{1}{w} - \frac{1}{v_q}) < \frac{\varphi(q)}{w}$.
- For $q \mid w$ with $q \in Q(V_0)$ and $w \ge v_q$: adds $0$.

Summing over all divisors $q \mid w$ gives $S(V_0 \sqcup \{w\}) - S(V_0) \le \sum_{q \mid w} \frac{\varphi(q)}{w} = 1$. Iterating over all $w \in W$ yields $S(V_0 \sqcup W) \le S(V_0) + |W|$. Hence
$$\frac{|V_0 \sqcup W| + 1}{2} - S(V_0 \sqcup W) \;\ge\; \frac{|V_0| + 1 + |W|}{2} - S(V_0) - |W| \;=\; \frac{|V_0| + 1 - 2 S(V_0) - |W|}{2} \;\ge\; 0,$$
and Theorem 2 finishes the proof. $\square$

*(Remark on missing-prime witnesses: For pure $B$-smooth sets $V_B(X)$ or pure divisor sets $\operatorname{Div}(M)$ in Theorems 3–4 below, the trivial rational witness $t_* = 1/q$ where $q$ is the least prime not dividing any element of $V$ already gives $\mathrm{ML}(V) \ge 1/q \ge 1/N$ once $N \ge q$. Corollary 2.1 shows that Theorem 2 goes strictly beyond missing-prime witnesses: adjoining **all** primes $p \le N$ — and even up to $\Omega(|V_0|)$ arbitrary adversarial speeds — destroys every missing-prime witness $1/q$ ($q \le N$) while preserving $S(V_0 \sqcup W) < \frac{N}{2}$ and hence full $\mathrm{LRC}(N)$!)*

---

## 4. Theorem 3 — Full Lonely Runner Conjecture for All $3$-Smooth, $5$-Smooth, and General $B$-Smooth Initial Speed Sets

For any prime $B \ge 3$ and any real $X \ge 1$, let
$$V_B(X) \;:=\; \{v \in \mathbb{Z}_{>0} : v \le X,\; P^+(v) \le B\}$$
be the set of all $B$-smooth positive integers up to $X$ (note $V_B(X)$ is divisor-closed, neither lacunary nor dissociated, and has $\max V_B(X) \gg |V_B(X)|^C$ for every $C$ as $X \to \infty$). Let $N(X) := |V_B(X)| + 1$.

### Statement

1. **(All $3$-smooth sets, zero exceptions):** For **every** real $X \ge 1$, $V_3(X) = \{2^a 3^b \le X\}$ satisfies the full Lonely Runner Conjecture $\mathrm{ML}(V_3(X)) \ge \frac{1}{N(X)}$, with strict inequality $\mathrm{ML}(V_3(X)) > \frac{1}{N(X)}$ for every $X \ge 18$ and $\mathrm{ML}(V_3(X)) \ge \frac{3 - o(1)}{2 N(X)}$ as $X \to \infty$.
2. **(All $5$-smooth sets, zero exceptions):** For **every** real $X \ge 1$, $V_5(X) = \{2^a 3^b 5^c \le X\}$ satisfies the full Lonely Runner Conjecture $\mathrm{ML}(V_5(X)) \ge \frac{1}{N(X)}$, with strict inequality for every $X \ge 36$ and $\mathrm{ML}(V_5(X)) \ge \frac{15 - o(1)}{8 N(X)}$ as $X \to \infty$.
3. **(All fixed $B$-smooth sets for every prime $B \ge 3$):** Put $k := \pi(B)$, $P_B := \prod_{p \le B} p$, $\alpha_B := \prod_{p \le B}(1 - \frac{1}{p}) \le \frac{1}{3}$, and $\theta_B := \left(\frac{1}{2(1 - \alpha_B)}\right)^{1/k} \in (0, 1)$. For **every** real
   $$X \;\ge\; X_0(B) \;:=\; P_B^{\frac{1 + \theta_B}{1 - \theta_B}},$$
   we have $\rho(V_B(X)) \le \frac{1}{2}$, hence the full Lonely Runner Conjecture holds for $V_B(X)$ with strict margin; and as $X \to \infty$,
   $$\mathrm{ML}\big(V_B(X)\big) \;\ge\; \frac{1 - o(1)}{2 \alpha_B\, |V_B(X)|} \;\sim\; \frac{e^\gamma \ln B}{2\, |V_B(X)|} \;\gg\; \frac{1}{|V_B(X)| + 1}.$$

### Proof

Since $V_B(X)$ is divisor-closed, Theorem 2 applies with $S(V_B(X)) = \sum_{v \in V_B(X)} \frac{\varphi(v)}{v}$.

1. **Proof of (1) ($B = 3$):** Partition $V_3(X)$ into $\{1\}$ ($\frac{\varphi}{v} = 1$), powers of $2$ ($A = \lfloor\log_2 X\rfloor$ elements, $\frac{\varphi}{v} = \frac{1}{2}$), powers of $3$ ($B_3 = \lfloor\log_3 X\rfloor$ elements, $\frac{\varphi}{v} = \frac{2}{3}$), and multiples of $6$ ($K$ elements, $\frac{\varphi}{v} = \frac{1}{3}$). Then $N = 2 + A + B_3 + K$ and
   $$\frac{N}{2} - S(V_3(X)) \;=\; \left(1 + \frac{A}{2} + \frac{B_3}{2} + \frac{K}{2}\right) - \left(1 + \frac{A}{2} + \frac{2 B_3}{3} + \frac{K}{3}\right) \;=\; \frac{K - B_3}{6}.$$
   For every $X \ge 12$, the $B_3 - 1$ numbers $2 \cdot 3^b$ ($1 \le b \le B_3 - 1$, since $2 \cdot 3^{B_3 - 1} \le \frac{2}{3} X < X$) together with $4 \cdot 3 = 12 \le X$ give at least $B_3$ distinct multiples of $6$, so $K \ge B_3$ (and for $X \ge 18$, $18 = 2 \cdot 9$ or $24 = 8 \cdot 3$ yields $K > B_3$, giving strict inequality). By Theorem 2, $\mathrm{ML}(V_3(X)) \ge \frac{1}{N}$ for all $X \ge 12$. For $1 \le X \le 11$, exact rational witnesses are certified in [`check_farey_bridge_and_smooth_lrc.py`](check_farey_bridge_and_smooth_lrc.py).

2. **Proof of (2) ($B = 5$):** Set $e(v) := \frac{\varphi(v)}{v} - \frac{1}{2}$, so $S(V_5(X)) - \frac{N}{2} = -\frac{1}{2} + \sum_{v \in V_5(X)} e(v)$. Partition $V_5(X)$ into $2$-adic fibers $F_m := \{2^a m \le X : a \ge 0\}$ indexed by odd $5$-smooth integers $m = 3^b 5^c \le X$, each of size $A_m + 1$ with $A_m := \lfloor\log_2(X/m)\rfloor \ge 0$:
   - **$m = 1$:** $e(1) = +\frac{1}{2}$ and $e(2^a) = 0$ ($a \ge 1$), canceling $-\frac{1}{2}$ identically.
   - **$m = 3^b$ ($b \ge 1$):** Each fiber has sum $e(3^b) + A_m e(6) = \frac{1 - A_m}{6}$. Only $m \in (X/2, X]$ contributes positively (at most one power of $3$, contributing $\le +\frac{1}{6}$). For every $X \ge 60$, $A_3 = \lfloor\log_2(X/3)\rfloor \ge 4$, so $F_3$ contributes $\le -\frac{3}{6} = -\frac{1}{2}$. Hence $s_3(X) \le \frac{1}{6} - \frac{1}{2} = -\frac{1}{3}$.
   - **$m = 5^c$ ($c \ge 1$):** Each fiber has sum $e(5^c) + A_m e(10) = \frac{3 - A_m}{10}$, positive only when $m \in (X/8, X]$. If some $5^c \in (X/2, X]$ (at most one, $\le +\frac{3}{10}$), then $5^{c-1} \in (X/10, X/5]$ has $A \ge 2$ ($\le +\frac{1}{10}$), and $5^{c-2} \le X/25 < X/8$ has $A \ge 4$ ($< 0$), giving $s_5(X) \le \frac{4}{10} = +\frac{2}{5}$. If no $5^c \in (X/2, X]$, then $(X/8, X/2]$ contains at most one $5^c$ (since $5 > 4$), giving $s_5(X) \le \frac{2}{10}$. In all cases, $s_5(X) \le +\frac{2}{5}$ for every $X \ge 1$.
   - **$m = 3^b 5^c$ ($b, c \ge 1$):** Each fiber has sum $e(15) + A_m e(30) = \frac{1 - 7 A_m}{30}$, positive ($+\frac{1}{30}$) only when $m \in (X/2, X]$. For each $c \ge 1$, at most one $b \ge 1$ satisfies $3^b 5^c \in (X/2, X]$. Whenever $b \ge 2$, the predecessor $m' = 3^{b-1} 5^c \in (X/6, X/3]$ satisfies $A_{m'} \ge 1$ (contributing $\le -\frac{6}{30}$), so $F_m + F_{m'} \le -\frac{5}{30} < 0$. The case $b = 1$ ($3 \cdot 5^c \in (X/2, X]$) occurs for at most one $c$ (since $5 > 2$), contributing at most $+\frac{1}{30}$. Meanwhile, for every $X \ge 60$, $m = 15$ has $A_{15} \ge 2$ (so $15 \notin (X/2, X]$ and $15$ is never a predecessor $m'$ of a $b \ge 2$ fiber unless $45 \in (X/2, X]$, in which case $45 + 15$ has sum $\le \frac{1}{30} - \frac{13}{30} = -\frac{2}{5}$ directly!). In fact, whether or not $45 \in (X/2, X]$, grouping all $b \ge 2$ positive fibers with their $3^{b-1} 5^c$ predecessors leaves $F_{15}$ with at most one $+\frac{1}{30}$ term paired onto it (if $45 \in (X/2, X]$) plus at most one $b = 1$ fiber ($+\frac{1}{30}$, which has $c \ge 2$ since $15 \le X/4$!). Thus $s_{15}(X) \le \frac{1}{30} + \frac{1}{30} - \frac{13}{30} = -\frac{11}{30}$.

   Summing all fibers for every $X \ge 60$:
   $$S(V_5(X)) - \frac{N}{2} \;=\; s_3(X) + s_5(X) + s_{15}(X) \;\le\; -\frac{1}{3} + \frac{2}{5} - \frac{11}{30} \;=\; -\frac{3}{10} \;<\; 0.$$
   For $36 \le X \le 59$, exact rational verification confirms $S(V_5(X)) < \frac{N}{2}$; for $1 \le X \le 35$, exact rational witness times $t_*$ certifying $\min_{v \in V_5(X)} \|t_* v\| \ge \frac{1}{N}$ are verified in [`check_farey_bridge_and_smooth_lrc.py`](check_farey_bridge_and_smooth_lrc.py).

3. **Proof of (3) (general fixed prime $B \ge 3$):** List the $k = \pi(B)$ primes $p_1 < \dots < p_k = B$. The map $(e_1, \dots, e_k) \mapsto \prod_{i=1}^k p_i^{e_i}$ identifies $V_B(X)$ with the lattice points $\mathbb{Z}_{\ge 0}^k$ in the simplex $\Delta(L) := \{x \in \mathbb{R}_{\ge 0}^k : \sum_{i=1}^k x_i \ln p_i \le L\}$ with $L := \ln X$. Assigning each lattice point $e \in \Delta(L)$ its unit hypercube $e + [0, 1)^k$: their union contains $\Delta(L)$ and is contained in $\Delta(L + \sum_{i=1}^k \ln p_i) = \Delta(L + \ln P_B)$. Comparing $k$-dimensional volumes yields the exact sandwich
   $$\frac{(\ln X)^k}{k! \prod_{i=1}^k \ln p_i} \;\le\; \big|V_B(X)\big| \;\le\; \frac{(\ln X + \ln P_B)^k}{k! \prod_{i=1}^k \ln p_i} \qquad (\forall\, X \ge 1).$$
   Since $\{v \in V_B(X) : P_B \mid v\} = P_B \cdot V_B(X / P_B)$ has cardinality $|V_B(X / P_B)|$ and every element in it has $\frac{\varphi(v)}{v} = \alpha_B$ (while all other elements have $\frac{\varphi(v)}{v} \le 1$), for every $X > P_B$:
   $$\frac{|V_B(X / P_B)|}{|V_B(X)|} \;\ge\; \left(\frac{\ln X - \ln P_B}{\ln X + \ln P_B}\right)^k, \qquad \rho\big(V_B(X)\big) \;\le\; 1 - (1 - \alpha_B)\left(\frac{\ln X - \ln P_B}{\ln X + \ln P_B}\right)^k.$$
   The right-hand side is $\le \frac{1}{2}$ whenever $\frac{\ln X - \ln P_B}{\ln X + \ln P_B} \ge \theta_B = \left(\frac{1}{2(1 - \alpha_B)}\right)^{1/k}$, i.e., $X \ge P_B^{(1 + \theta_B)/(1 - \theta_B)} = X_0(B)$, proving $\mathrm{ML}(V_B(X)) \ge \frac{1}{|V_B(X)|} > \frac{1}{N(X)}$ by Theorem 2. Letting $X \to \infty$ gives $\rho(V_B(X)) \to \alpha_B$, whence $\mathrm{ML}(V_B(X)) \ge \frac{1 - o(1)}{2\alpha_B |V_B(X)|}$ (and $\alpha_B \sim \frac{e^{-\gamma}}{\ln B}$ by Mertens' theorem). $\square$

---

## 5. Theorem 4 — Exact Euler Product & Full Lonely Runner Conjecture for Divisor Speed Sets $\operatorname{Div}(M)$

### Statement

For every positive integer $M = \prod_{i=1}^r p_i^{e_i}$, let $\operatorname{Div}(M) := \{d \in \mathbb{Z}_{>0} : d \mid M\}$ ($n = d(M) = \prod_{i=1}^r (e_i + 1)$). Then:
1. **(Exact Euler-product factorization):**
   $$\rho\big(\operatorname{Div}(M)\big) \;=\; \prod_{p^e \| M} \left(1 - \frac{e}{p(e + 1)}\right), \qquad \mathrm{ML}\big(\operatorname{Div}(M)\big) \;\ge\; \frac{1}{2\, d(M) \prod_{p^e \| M} \left(1 - \frac{e}{p(e + 1)}\right)}.$$
2. **(Infinite full-LRC families):** The full Lonely Runner Conjecture $\mathrm{ML}(\operatorname{Div}(M)) \ge \frac{1}{d(M) + 1}$ holds unconditionally via Theorem 2 for:
   - Every $M = 2^a 3^b$ with $a \ge 1$ and $b \ge 0$ (exact equality $S = \frac{N}{2}$ for $a = 1$ or $b = 0$; strict inequality for all $a \ge 2, b \ge 1$);
   - Every multiple $M$ of any integer $M_0$ satisfying $\rho(\operatorname{Div}(M_0)) \le \frac{1}{2}$ — in particular, **every positive multiple of $72$, $120$, $180$, or $2310$**!

### Proof

Since $\operatorname{Div}(M)$ is divisor-closed and $d \mapsto \frac{\varphi(d)}{d}$ is multiplicative,
$$S\big(\operatorname{Div}(M)\big) \;=\; \sum_{d \mid M} \frac{\varphi(d)}{d} \;=\; \prod_{p^e \| M} \left(1 + e\left(1 - \frac{1}{p}\right)\right) \;=\; d(M) \prod_{p^e \| M} \left(1 - \frac{e}{p(e + 1)}\right).$$
Part (1) follows immediately from Theorem 2. For (2):
- For $M = 2^a 3^b$ ($a \ge 1, b \ge 0$), $S(\operatorname{Div}(M)) = \frac{a + 2}{2}\cdot\frac{2b + 3}{3} = \frac{2ab + 3a + 4b + 6}{6} \le \frac{3ab + 3a + 3b + 6}{6} = \frac{(a + 1)(b + 1) + 1}{2} = \frac{d(M) + 1}{2}$, since $b \le ab$ for all $a \ge 1$ (strict for $a \ge 2, b \ge 1$).
- Since $f(p, e) := 1 - \frac{e}{p(e + 1)} \in (0, 1)$ is strictly decreasing in $e$ and strictly $< 1$ for every prime $p$, $M_0 \mid M \implies \rho(\operatorname{Div}(M)) \le \rho(\operatorname{Div}(M_0))$. Direct rational evaluation gives $\rho(\operatorname{Div}(72)) = \frac{35}{72}$, $\rho(\operatorname{Div}(120)) = \frac{15}{32}$, $\rho(\operatorname{Div}(180)) = \frac{7}{15}$, and $\rho(\operatorname{Div}(2310)) = \frac{351}{704}$, all strictly $< \frac{1}{2}$, so $S(\operatorname{Div}(M)) < \frac{d(M)}{2} < \frac{d(M) + 1}{2}$ for every multiple $M$ of any of these four integers. $\square$
