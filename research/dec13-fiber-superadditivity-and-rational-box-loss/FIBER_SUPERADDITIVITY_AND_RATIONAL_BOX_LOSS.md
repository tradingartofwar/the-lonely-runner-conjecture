# Universal Partition Superadditivity of Type-I Loss, Explicit Zero-Sieve Rational-Box Bounds, and the $P$-Rough Extremizer Dichotomy

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, and 3 below.  
- **Exact rational verifications (`REPRODUCED` / `OBSERVED`):** All finite checks, exact primorial discrepancies, outward-rounded finite-threshold certificates, and $P$-rough benchmarks in [`check_fiber_superadditivity_and_rational_box_loss.py`](check_fiber_superadditivity_and_rational_box_loss.py) (standard library only, 100% exact integer / `Fraction` arithmetic, zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026, relating to Hu & Jing (`arXiv:2610.23790v1`, Oct 16, 2026, Section 5 rational-box Type-I loss), Bohman & Peng (2022) and Pomerance (2022) on linearly bounded speeds $V \subseteq [1, 2n]$, and companion repository PRs #20 and #22. No claim of priority or resolution of the general conjecture is made.

Run the complete exact-arithmetic verifier from the repository root:

```bash
python3 -W error research/dec13-fiber-superadditivity-and-rational-box-loss/check_fiber_superadditivity_and_rational_box_loss.py
```

---

## 1. Overview: Closing the Type-I Side of the Rational-Box Dichotomy Explicitly

For any finite speed set $V \subset \mathbb{Z}_{>0}$ of size $n$, let $Q(V) := \{q \in \mathbb{Z}_{>0} : \exists\, v \in V,\; q \mid v\}$, $v_q(V) := \min\{v \in V : q \mid v\}$, and define its **deduplicated Euler sum** and **Type-I common-center loss** (cf. Hu & Jing `arXiv:2610.23790v1`, Section 3.1; PR #20 Theorem 2):
$$S(V) \;:=\; \sum_{q \in Q(V)} \frac{\varphi(q)}{v_q(V)}, \qquad L_{\mathrm{I}}(V) \;:=\; |V| - S(V) \;=\; \sum_{u \in V} \lambda_V(u), \qquad \lambda_V(u) \;:=\; \sum_{\substack{q \mid u \\ v_q(V) < u}} \frac{\varphi(q)}{u} \;\in\; [0, 1).$$
By lossless common-center deduplication (PR #20 Theorem 2),
$$\mathrm{ML}(V) \;\ge\; \frac{1}{2 S(V)} \;=\; \frac{1}{2\big(1 - L_{\mathrm{I}}(V)/|V|\big)\, |V|}.$$

In Hu & Jing (`arXiv:2610.23790v1`, Section 5), converting a dense rational box $U \subseteq \xi \cdot \{a/b : 1 \le a \le A,\, 1 \le b \le B_0\}$ into a uniform Type-I loss lower bound $L_{\mathrm{I}}(V) \ge \kappa |U|$ proceeds via a GCD-graph matching argument. Here we establish a **completely elementary, zero-sieve, zero-matching** replacement with explicit closed-form rational constants and explicit finite-size thresholds:

1. **Unconditional Partition Superadditivity & Reciprocal Symmetry (Theorem 1):** The Type-I loss $L_{\mathrm{I}}(V)$ is **superadditive over every disjoint partition** $V = \bigsqcup_{j=1}^r V_j$ ($L_{\mathrm{I}}(V) \ge \sum_j L_{\mathrm{I}}(V_j)$), dilation-invariant ($L_{\mathrm{I}}(c V) = L_{\mathrm{I}}(V)$), and obeys the **identical** lower bound $\sum_{j=2}^r \frac{\gcd(s_{j-1}, s_j)}{s_j} \ge \sum_{j=2}^r \frac{1}{s_j}$ on both a set $F = \{s_1 < \dots < s_r\}$ and its reciprocal $\{M/s : s \in F\}$.
2. **Explicit Zero-Sieve Rational-Box & Bounded-Density Type-I Loss (Theorem 2):** Partitioning a density-$\theta$ rational box $U \subseteq \xi \cdot \frac{[A]}{[B_0]}$ along its longer side $M_{\max} := \max(A, B_0) \ge \sqrt{|U|/\theta}$ into $B$-smooth fibers yields an explicit closed-form rational lower bound $\frac{L_{\mathrm{I}}(U)}{|U|} \ge \Lambda(\theta; B, K) - O_B\big(\frac{(\ln M_{\max})^{\pi(B)}}{M_{\max}}\big)$ that is strictly positive for **every** $\theta \in (0, 1]$ and completely effective in $M_{\max}$. For density $\theta = 1/2$ (including every $n$-element subset of $\{1, \dots, 2n\}$ and every density-$1/2$ rational box), just two primes ($B = 3, K = 12$) already certify $\mathrm{ML}(V) > \frac{0.5018}{n}$ for every $M_{\max} \ge 500$ and $\mathrm{ML}(V) > \frac{0.5057}{n}$ for every $M_{\max} \ge 5000$ (and $B = 5, K = 15$ reaches $\frac{0.50698 - o(1)}{n}$).
3. **Exact Sharpness of Exponential-in-$1/\theta$ Decay & Dichotomy Escape (Theorem 3):** On the divisor-closed $P$-rough sets $W_P(A) := \{1 \le v \le A : P^-(v) > P\}$ of density $\theta \sim \frac{e^{-\gamma}}{\ln P}$, the true Type-I loss decays as $\theta e^\gamma \exp(-e^{-\gamma}/\theta)$, proving that the exponential-in-$1/\theta$ scaling of Theorem 2 is **structurally unavoidable** for pure Type-I loss — while precisely on those $P$-rough extremizers, PR #22's infinitesimal spillover immediately escapes to $\mathrm{ML}(W_P(A)) \ge \frac{1 - o(1)}{\sqrt{2}\, |W_P(A)|}$.

---

## 2. Theorem 1 — Universal Partition Superadditivity, Dilation Invariance, and Direct/Reciprocal Fiber Bounds

### Statement

Let $V \subset \mathbb{Z}_{>0}$ be any finite set.

1. **(Unconditional Partition Superadditivity):** For **every** partition $V = \bigsqcup_{j=1}^r V_j$ into pairwise disjoint subsets,
   $$L_{\mathrm{I}}(V) \;\ge\; \sum_{j = 1}^{r} L_{\mathrm{I}}(V_j).$$
   In particular, $L_{\mathrm{I}}$ is monotone under inclusion: $U \subseteq V \implies L_{\mathrm{I}}(V) \ge L_{\mathrm{I}}(U)$.
2. **(Exact Dilation Invariance):** For every $c \in \mathbb{Z}_{>0}$, $S(c V) = S(V)$ and $L_{\mathrm{I}}(c V) = L_{\mathrm{I}}(V)$.
3. **(Identical Direct & Reciprocal Fiber Lower Bounds):** Let $F = \{s_1 < s_2 < \dots < s_r\} \subset \mathbb{Z}_{>0}$ ($r \ge 1$) and let $M \in \mathbb{Z}_{>0}$ be any common multiple of $F$. Set $F_{\mathrm{rec}} := \{M / s : s \in F\}$. Then
   $$L_{\mathrm{I}}(F) \;\ge\; \sum_{j = 2}^{r} \frac{\gcd(s_{j-1}, s_j)}{s_j} \;\ge\; \sum_{j = 2}^{r} \frac{1}{s_j} \qquad \text{and} \qquad L_{\mathrm{I}}(F_{\mathrm{rec}}) \;\ge\; \sum_{j = 2}^{r} \frac{\gcd(s_{j-1}, s_j)}{s_j} \;\ge\; \sum_{j = 2}^{r} \frac{1}{s_j}.$$
   If $F = \{p^{a_1} < p^{a_2} < \dots < p^{a_r}\}$ is a $p$-adic chain for a prime $p$, then $L_{\mathrm{I}}(F) = L_{\mathrm{I}}(F_{\mathrm{rec}}) = \sum_{j=2}^r p^{-(a_j - a_{j-1})}$ identically.

### Proof

1. Since $V_j \subseteq V$, for every $q \in Q(V_j)$ we have $v_q(V) = \min\{v \in V : q \mid v\} \le \min\{v \in V_j : q \mid v\} = v_q(V_j)$. Hence for every $j$ and every $u \in V_j$, $\{q \mid u : v_q(V_j) < u\} \subseteq \{q \mid u : v_q(V) < u\}$, giving the pointwise inequality $\lambda_V(u) \ge \lambda_{V_j}(u)$. Summing over all $u \in V = \bigsqcup_{j=1}^r V_j$ yields $L_{\mathrm{I}}(V) \ge \sum_{j=1}^r L_{\mathrm{I}}(V_j)$.

2. Notice $\lambda_{c V}(c u)$ equals $\frac{1}{c u} \sum_{q \mid c u,\, v_q(c V) < c u} \varphi(q)$. For any $w \in V$, $q \mid c w$ and $q \mid c u$ iff $q \mid c \gcd(w, u)$; more directly, as shown by the $c$-periodicity of bad sets on $\mathbb{T}$, $q \mapsto \frac{\varphi(q)}{v_q}$ splits at each prime $p \mid c$: if $p^e \| c$ and $v_q$ is minimal for $q$, replacing $V$ by $p V$ replaces each $q$ ($p \nmid q$) by $\{q, p q\}$ with $\frac{\varphi(q)}{p v_q} + \frac{(p-1)\varphi(q)}{p v_q} = \frac{\varphi(q)}{v_q}$, and shifts each $p^a q$ ($a \ge 1$) to $p^{a+1} q$ with $\frac{\varphi(p^{a+1} q)}{p v_{p^a q}} = \frac{p \varphi(p^a q)}{p v_{p^a q}} = \frac{\varphi(p^a q)}{v_{p^a q}}$. Induction over prime factors of $c$ gives $S(c V) = S(V)$ and $L_{\mathrm{I}}(c V) = L_{\mathrm{I}}(V)$.

3. For $F = \{s_1 < \dots < s_r\}$ and each $j \in \{2, \dots, r\}$, every divisor $q \mid \gcd(s_{j-1}, s_j)$ divides both $s_{j-1}$ and $s_j$ with $s_{j-1} < s_j$, so $v_q(F) \le s_{j-1} < s_j$. Hence
   $$\lambda_F(s_j) \;\ge\; \sum_{q \mid \gcd(s_{j-1}, s_j)} \frac{\varphi(q)}{s_j} \;=\; \frac{\gcd(s_{j-1}, s_j)}{s_j} \;\ge\; \frac{1}{s_j},$$
   and summing over $j = 2, \dots, r$ proves the first inequality.
   For $F_{\mathrm{rec}}$, write $u_i := M / s_i$, so the elements in increasing order are $u_r < u_{r-1} < \dots < u_1$. For each $i \in \{1, \dots, r - 1\}$, we have $u_{i+1} < u_i$, so every divisor $q \mid \gcd(u_{i+1}, u_i)$ satisfies $v_q(F_{\mathrm{rec}}) \le u_{i+1} < u_i$. Using $\gcd(M / s_{i+1}, M / s_i) = M / \mathrm{lcm}(s_{i+1}, s_i)$,
   $$\lambda_{F_{\mathrm{rec}}}(u_i) \;\ge\; \frac{\gcd(u_{i+1}, u_i)}{u_i} \;=\; \frac{M / \mathrm{lcm}(s_{i+1}, s_i)}{M / s_i} \;=\; \frac{s_i}{\mathrm{lcm}(s_{i+1}, s_i)} \;=\; \frac{\gcd(s_{i+1}, s_i)}{s_{i+1}} \;\ge\; \frac{1}{s_{i+1}}.$$
   Summing over $i = 1, \dots, r - 1$ (putting $j = i + 1$) yields $\sum_{j=2}^r \frac{\gcd(s_{j-1}, s_j)}{s_j} \ge \sum_{j=2}^r \frac{1}{s_j}$. When $s_j = p^{a_j}$, the only divisors of $p^{a_j}$ with smaller multiple in $F$ are $1, p, \dots, p^{a_{j-1}}$, whose totients sum to $p^{a_{j-1}}$, giving exact equality $\lambda_F(p^{a_j}) = p^{-(a_j - a_{j-1})}$; and $F_{\mathrm{rec}}$ is a dilation of $\{p^{a_r - a_j}\}$, whose consecutive exponent gaps are identical in reverse order. $\square$

---

## 3. Theorem 2 — Explicit Zero-Sieve Type-I Loss on Bounded-Density Sets and Rational Boxes

For any prime $B \ge 2$, define
$$P_B \;:=\; \prod_{p \le B} p, \qquad \alpha_B \;:=\; \prod_{p \le B}\!\left(1 - \frac{1}{p}\right), \qquad Z_2(B) \;:=\; \prod_{p \le B}\!\left(1 - \frac{1}{p^2}\right)^{-1},$$
$$R_B(X) \;:=\; \big|\{1 \le m \le X : \gcd(m, P_B) = 1\}\big|, \qquad D_B \;:=\; \max_{0 \le r < P_B}\!\big(R_B(r) - \alpha_B r\big) \;<\; \varphi(P_B),$$
and for any integer $K \ge 1$, let $S_B(K) := \{1 \le s \le K : P^+(s) \le B\}$ be the $B$-smooth integers up to $K$, and set
$$\Lambda(\theta;\, B, K) \;:=\; \frac{1}{\theta}\left[\frac{\theta - \alpha_B}{K} - \alpha_B\!\left(\frac{1}{K}\!\left(\frac{1}{\alpha_B} - \sum_{s \in S_B(K)} \frac{1}{s}\right) - \left(Z_2(B) - \sum_{s \in S_B(K)} \frac{1}{s^2}\right)\right)\right].$$

### Statement

Let $U \subset \mathbb{Z}_{>0}$ be any finite set contained in a rational box
$$U \;\subseteq\; \left\{\xi \cdot \frac{a}{b} \;:\; 1 \le a \le A,\;\; 1 \le b \le B_0\right\} \qquad (\xi \in \mathbb{Q}_{>0},\;\; A, B_0 \in \mathbb{Z}_{\ge 1})$$
of box density $\theta := \frac{|U|}{A B_0} \in (0, 1]$, and set $M_{\max} := \max(A, B_0) \ge \sqrt{|U| / \theta}$.

1. **(Explicit Finite-$M_{\max}$ Type-I Loss Bound):** For **every** prime $B \ge 2$ and **every** integer $K \ge 1$,
   $$\frac{L_{\mathrm{I}}(U)}{|U|} \;\ge\; \Lambda(\theta;\, B, K) \;-\; \frac{D_B}{\theta K} \cdot \frac{|V_B(M_{\max})|}{M_{\max}} \;\ge\; \Lambda(\theta;\, B, K) \;-\; \frac{D_B}{\theta K} \cdot \frac{(\ln M_{\max} + \ln P_B)^{\pi(B)}}{\pi(B)!\, M_{\max} \prod_{p \le B} \ln p},$$
   where $V_B(M) := \{1 \le s \le M : P^+(s) \le B\}$ and the rightmost error term is **strictly decreasing for all $M_{\max} \ge 2$**.

2. **(Universal Positivity for Every Density $\theta \in (0, 1]$):** For **every** $\theta \in (0, 1]$, choosing any prime $B$ with $\alpha_B \le \theta/2$ and any integer $K \ge 1$ with $\alpha_B \sum_{s > K,\, P^+(s) \le B} \frac{1}{s} \le \theta/4$ guarantees $\Lambda(\theta; B, K) > \frac{1}{4 K} > 0$. Consequently, whenever $U \subseteq V$,
   $$L_{\mathrm{I}}(V) \;\ge\; L_{\mathrm{I}}(U) \;\ge\; \left(\Lambda(\theta;\, B, K) - O_{B, K, \theta}\!\left(\frac{(\ln M_{\max})^{\pi(B)}}{M_{\max}}\right)\right) |U|.$$

3. **(Certified Benchmarks for Density $\theta = 1/2$ and $\theta = 1/3$):**
   - **Density $\theta = 1/2$** (every $n$-element subset $V \subseteq \{1, \dots, 2 n\}$ and every density-$1/2$ rational box):
     - With $B = 3, K = 12$ ($D_3 = \frac{2}{3}$, $\Lambda(\frac{1}{2}; 3, 12) = \frac{101}{7776} \approx 1.2989\%$): every instance with $M_{\max} \ge 500$ satisfies $\frac{L_{\mathrm{I}}(U)}{|U|} > 0.36\%$ (giving $\mathrm{ML}(U) > \frac{0.5018}{|U|}$), and every instance with $M_{\max} \ge 5000$ satisfies $\frac{L_{\mathrm{I}}(U)}{|U|} > 1.14\%$ ($\mathrm{ML}(U) > \frac{0.5057}{|U|}$).
     - With $B = 5, K = 15$ ($D_5 = \frac{14}{15}$, $\Lambda(\frac{1}{2}; 5, 15) = \frac{3347}{243000} \approx 1.3774\%$): every instance with $M_{\max} \ge 2000$ satisfies $\frac{L_{\mathrm{I}}(U)}{|U|} > 0.24\%$ ($\mathrm{ML}(U) > \frac{0.5012}{|U|}$), and every instance with $M_{\max} \ge 10000$ satisfies $\frac{L_{\mathrm{I}}(U)}{|U|} > 1.03\%$ ($\mathrm{ML}(U) > \frac{0.5052}{|U|}$), approaching $\mathrm{ML}(U) \ge \frac{0.50698 - o(1)}{|U|}$.
   - **Density $\theta = 1/3$** (every $n$-element subset $V \subseteq \{1, \dots, 3 n\}$ and every density-$1/3$ rational box): with $B = 7, K = 80$ ($D_7 = \frac{53}{35}$), $\Lambda(\frac{1}{3}; 7, 80) > 0.1519\%$, giving $\mathrm{ML}(U) \ge \frac{0.50076 - o(1)}{|U|}$.

### Proof

**Step 1 (Single 1D subset — direct or reciprocal).** Let $M \in \mathbb{Z}_{\ge 1}$, let $\mathcal{A} \subseteq \{1, 2, \dots, M\}$ be any subset, and let $W$ be either $\mathcal{A}$ itself or a reciprocal set $\{L / a : a \in \mathcal{A}\}$ (for any common multiple $L$ of $\mathcal{A}$). Factor each $a \in \mathcal{A}$ uniquely as $a = m \cdot s$ with $\gcd(m, P_B) = 1$ ($B$-rough) and $P^+(s) \le B$ ($B$-smooth). This partitions $W = \bigsqcup_{1 \le m \le M,\, \gcd(m, P_B) = 1} W_m$ where $W_m$ is a dilation of $F_m := \{s : m s \in \mathcal{A}\} \subseteq V_B(\lfloor M / m \rfloor)$ (in the direct case) or a dilation of $\{L_m / s : s \in F_m\}$ (in the reciprocal case).

By Theorem 1(1)–(3), for every $m$ with $F_m = \{s_1 < \dots < s_r\}$ ($r = |F_m| \ge 0$), putting $c := 1/K$:
$$L_{\mathrm{I}}(W_m) \;\ge\; \sum_{j = 2}^{r} \frac{1}{s_j} \;=\; c\, r \;-\; c\,\mathbf{1}_{r \ge 1} \;+\; \sum_{j = 2}^{r} \left(\frac{1}{s_j} - c\right) \;\ge\; c\, |F_m| \;-\; c \;-\; \sum_{\substack{s \in F_m \\ s > K}} \left(c - \frac{1}{s}\right),$$
since every $s \le K$ satisfies $\frac{1}{s} - c \ge 0$ and dropping $j = 1$ (if $s_1 > K$) only subtracts a non-negative quantity $c - \frac{1}{s_1}$. Summing over all $R_B(M)$ $B$-rough integers $m \le M$ and using $\sum_m |F_m| = |\mathcal{A}|$:
$$L_{\mathrm{I}}(W) \;\ge\; \sum_m L_{\mathrm{I}}(W_m) \;\ge\; c\, |\mathcal{A}| \;-\; c\, R_B(M) \;-\; \sum_{\substack{K < s \le M \\ P^+(s) \le B}} \left(c - \frac{1}{s}\right) R_B\!\left(\left\lfloor \frac{M}{s} \right\rfloor\right).$$
For every integer $X \ge 1$, writing $X = q P_B + r$ ($0 \le r < P_B$) gives $R_B(X) = q \varphi(P_B) + R_B(r) = \alpha_B X + (R_B(r) - \alpha_B r) \le \alpha_B X + D_B$. Substituting this bound (and bounding the finite smooth sums over $K < s \le M$ by the full convergent tails $\sum_{s > K,\, P^+(s) \le B} \frac{1}{s} = \frac{1}{\alpha_B} - \sum_{s \in S_B(K)} \frac{1}{s}$ and $\sum_{s > K,\, P^+(s) \le B} \frac{1}{s^2} = Z_2(B) - \sum_{s \in S_B(K)} \frac{1}{s^2}$, noting $c - \frac{1}{s} > 0$ for all $s > K$):
$$L_{\mathrm{I}}(W) \;\ge\; c\, |\mathcal{A}| \;-\; M\left[c\, \alpha_B + \alpha_B\!\left(c\!\left(\frac{1}{\alpha_B} - \sum_{s \in S_B(K)} \frac{1}{s}\right) - \left(Z_2(B) - \sum_{s \in S_B(K)} \frac{1}{s^2}\right)\right)\right] \;-\; \frac{D_B}{K}\Big(1 + |V_B(M)| - |S_B(K)|\Big).$$
Since $1 \in S_B(K)$, $1 + |V_B(M)| - |S_B(K)| \le |V_B(M)|$.

**Step 2 (Rational box via longer side $M_{\max} = \max(A, B_0)$).** Assign each $u \in U$ a unique pair $(a_u, b_u) \in [A] \times [B_0]$ with $u = \xi a_u / b_u$.
- If $A \ge B_0$ ($M_{\max} = A$): partition $U = \bigsqcup_{b = 1}^{B_0} R_b$ by denominator $b_u = b$. Each $R_b$ is a rational dilation of a direct subset $\mathcal{A}_b \subseteq [A]$.
- If $B_0 > A$ ($M_{\max} = B_0$): partition $U = \bigsqcup_{a = 1}^{A} C_a$ by numerator $a_u = a$. Each $C_a$ is a rational dilation of a reciprocal subset $\{L / b : b \in \mathcal{B}_a\}$ with $\mathcal{B}_a \subseteq [B_0]$.

In both cases, there are $N_{\mathrm{slices}} := \min(A, B_0)$ disjoint slices, each living over $[M_{\max}]$, with $\sum_{\text{slices}} |\text{slice}| = |U| = \theta\, N_{\mathrm{slices}} M_{\max}$. Applying Theorem 1(1)–(2) and summing the linear Step 1 bound over all $N_{\mathrm{slices}}$ slices, then dividing by $|U| = \theta N_{\mathrm{slices}} M_{\max}$, yields the first inequality of Part (1).

**Step 3 (Simplex upper bound and monotonicity).** Identifying $V_B(M)$ with lattice points $e \in \mathbb{Z}_{\ge 0}^{\pi(B)}$ satisfying $\sum_{i=1}^{\pi(B)} e_i \ln p_i \le \ln M$, the disjoint unit hypercubes $e + [0, 1)^{\pi(B)}$ all lie inside the shifted simplex $\sum_i x_i \ln p_i \le \ln M + \ln P_B$, whose volume is $\frac{(\ln M + \ln P_B)^{\pi(B)}}{\pi(B)!\, \prod_{p \le B} \ln p}$; hence $|V_B(M)|$ is bounded by that volume. Differentiating $f(M) = \frac{(\ln M + \ln P_B)^k}{M}$ ($k = \pi(B)$) gives $f'(M) = \frac{(\ln M + \ln P_B)^{k - 1}}{M^2}(k - \ln M - \ln P_B) < 0$ for all $M \ge 2$ (since $\ln 2 + \ln 2 > 1$ for $B = 2$, $\ln 2 + \ln 6 > 2$ for $B = 3$, and $\ln P_B > \pi(B)$ already for all $B \ge 5$).

Part (2) follows immediately from $\alpha_B \to 0$ as $B \to \infty$ and $\sum_{s > K,\, P^+(s) \le B} \frac{1}{s} \to 0$ as $K \to \infty$, giving $\Lambda(\theta; B, K) > \frac{\theta/2 - \theta/4}{\theta K} = \frac{1}{4 K} > 0$. Part (3) is certified with outward-rounded rational logarithm bounds in [`check_fiber_superadditivity_and_rational_box_loss.py`](check_fiber_superadditivity_and_rational_box_loss.py). $\square$

---

## 4. Theorem 3 — Exact Sharpness via $P$-Rough Extremizers and Dichotomy Escape via PR #22

### Statement

For any prime $P \ge 2$ and real $A \ge 1$, let $W_P(A) := \{1 \le v \le A : P^-(v) > P\}$ be the $P$-rough integers up to $A$ (density $\theta_P := \alpha_P = \prod_{p \le P}(1 - \frac{1}{p}) \sim \frac{e^{-\gamma}}{\ln P}$).

1. **(Exact Exponential-in-$1/\theta$ Upper Bound on Pure Type-I Loss):** The set $W_P(A)$ is divisor-closed, so $S(W_P(A)) = \sum_{v \in W_P(A)} \frac{\varphi(v)}{v}$, and as $A \to \infty$,
   $$\lim_{A \to \infty} \frac{L_{\mathrm{I}}\big(W_P(A)\big)}{\big|W_P(A)\big|} \;=\; 1 - \prod_{p > P}\!\left(1 - \frac{1}{p^2}\right) \;<\; \sum_{p > P} \frac{1}{p^2} \;<\; \frac{1}{P}.$$
   As $P \to \infty$ (with $\theta_P \sim \frac{e^{-\gamma}}{\ln P}$), this equals $\frac{1 + o(1)}{P \ln P} = (1 + o(1))\,\theta_P\, e^\gamma \exp\!\left(-\frac{e^{-\gamma}}{\theta_P}\right)$, proving that the exponential-in-$1/\theta$ decay rate of Theorem 2 is **unavoidable** for pure Type-I loss over density-$\theta$ subsets of $[1, A]$.

2. **(Dichotomy Escape via Infinitesimal Spillover, PR #22):** On the same $P$-rough family $W_P(A)$ ($n = |W_P(A)| \sim \alpha_P A$, $C_P := 1 / \alpha_P \sim e^\gamma \ln P$), for every fixed $Y > 0$, the fraction of ordered pairs $(u, v) \in W_P(A)^2$ with $L(u, v) < Y n$ satisfies
   $$\limsup_{A \to \infty} \frac{\big|\{(u, v) \in W_P(A)^2 : u \ne v,\; L(u, v) < Y n\}\big|}{n(n - 1)} \;\le\; \frac{2 Y}{C_P} + C_P^2 \sum_{p > P} \frac{1}{p^2} \;\longrightarrow\; 0 \qquad (P \to \infty).$$
   Consequently, by PR #22 Theorem 3–4 (inverse-cube infinitesimal spillover with $r \downarrow 1^+$),
   $$\liminf_{P \to \infty}\; \liminf_{A \to \infty}\; \big|W_P(A)\big|\, \mathrm{ML}\big(W_P(A)\big) \;\ge\; \frac{1}{\sqrt{2}} \;\approx\; 0.7071.$$

### Proof

1. If $v \in W_P(A)$ and $d \mid v$, then $d \le v \le A$ and every prime factor of $d$ divides $v$, hence exceeds $P$; so $W_P(A)$ is divisor-closed and $S(W_P(A)) = \sum_{v \in W_P(A)} \frac{\varphi(v)}{v}$. By Möbius inversion $\frac{\varphi(v)}{v} = \sum_{d \mid v} \frac{\mu(d)}{d}$,
   $$\sum_{v \in W_P(A)} \frac{\varphi(v)}{v} \;=\; \sum_{\substack{d \le A \\ P^-(d) > P}} \frac{\mu(d)}{d} R_P\!\left(\left\lfloor \frac{A}{d} \right\rfloor\right) \;=\; \alpha_P A \sum_{\substack{d \ge 1 \\ P^-(d) > P}} \frac{\mu(d)}{d^2} + O_P(\ln A) \;=\; \alpha_P A \prod_{p > P}\!\left(1 - \frac{1}{p^2}\right) + O_P(\ln A),$$
   while $|W_P(A)| = \alpha_P A + O_P(1)$. Dividing gives $1 - \prod_{p > P}(1 - \frac{1}{p^2}) < \sum_{p > P} \frac{1}{p^2} < \sum_{k > P} \frac{1}{k(k - 1)} = \frac{1}{P}$ (and $\sum_{p > P} \frac{1}{p^2} = \frac{1 + o(1)}{P \ln P}$ by the Prime Number Theorem).

2. Any ordered pair $(u, v)$ in $W_P(A)$ with $L(u, v) = \min(u, v)/\gcd(u, v) < Y n$ satisfies either:
   - $\min(u, v) < Y n$: there are $R_P(\lfloor Y n \rfloor) = \alpha_P Y n + O_P(1) = \frac{Y}{C_P} n + O_P(1)$ such elements, participating in at most $\frac{2 Y}{C_P} n^2 + O_P(n)$ ordered pairs; or
   - $\min(u, v) \ge Y n$ and $\gcd(u, v) > 1$: then some prime $p > P$ divides both $u$ and $v$. For each $p > P$, at most $\lfloor A / p \rfloor$ elements of $W_P(A)$ are divisible by $p$, giving at most $\sum_{p > P} (A / p)^2 = C_P^2 n^2 \sum_{p > P} \frac{1}{p^2} + O_P(n)$ ordered pairs.

   Dividing by $n(n - 1)$ proves the density bound. Since $C_P \sim e^\gamma \ln P \to \infty$ while $C_P^2 \sum_{p > P} \frac{1}{p^2} = O(\frac{\ln P}{P}) \to 0$, for any fixed $r > 1$ and $Y > 0$, PR #22 Theorem 3 bounds the average of $\mathcal{I}_r(H\delta_1, L\delta_1)$ over all pairs by $A(r) + \frac{4}{Y} + o_{P \to \infty}(1)$. Letting $P \to \infty$, then $Y \to \infty$, then $r \downarrow 1^+$ ($A(r) \to 4$) yields $\liminf |W_P(A)|\, \mathrm{ML}(W_P(A)) \ge \sqrt{2 / 4} = \frac{1}{\sqrt{2}}$. $\square$

---

## 5. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-fiber-superadditivity-and-rational-box-loss/check_fiber_superadditivity_and_rational_box_loss.py` certifies in $0.86$ seconds (100% exact integer / `Fraction` arithmetic):

| Check | Exact Scope Certified | Result |
|---|---|---|
| Check 1 (Thm 1) | 60 random 3-way partition superadditivity checks; 6 dilation checks; 40 direct & reciprocal fiber checks; exact $p$-adic direct/reciprocal identities ($p = 2, 3, 5$) | All pass identically |
| Check 2 (Thm 2) | Exact $D_B$ ($B = 2, 3, 5, 7, 11$); $\Lambda(\frac{1}{2}; 3, 12) = \frac{101}{7776}$, $\Lambda(\frac{1}{2}; 5, 15) = \frac{3347}{243000}$, $\Lambda(\frac{1}{3}; 7, 80) > 0.1519\%$; outward-rounded finite thresholds at $M = 500, 2000, 5000, 10000$; odd-set ($M = 1200$) & reciprocal box benchmarks | All pass; $B = 3, K = 12$ certifies $\mathrm{ML} > 0.5018/n$ ($M \ge 500$) and $> 0.5057/n$ ($M \ge 5000$); $B = 5, K = 15$ certifies $> 0.5052/n$ ($M \ge 10000$) |
| Check 3 (Thm 3) | Exact Type-I loss on $W_P(A)$ for $P \in \{2, 3, 5, 7, 11\}$ ($A \le 6000$) + exact PR #22 $\Phi(0.65/n) < 2$ escape check on $W_{11}(1500)$ ($n = 313$) | Exact Type-I loss drops from $18.93\%$ ($P=2$) to $2.23\%$ ($P=11$, $< 1/P$); on $W_{11}(1500)$ exact $\Phi(0.65/n) = 1.6423 < 2$ certifies $\mathrm{ML} > 0.65/n$ |
