# Divisibility-Poset Covering Squeeze, Erdős–Hooley $\Delta$-Sum Floor, Sharp Universal Primorial Hit Cap, and Asymmetric Missing-$m$ Witness for the Lonely Runner Conjecture

- **Date:** 2026-12-19
- **Status Summary (`CLAIM_STATUS.md`):**
  - **Theorems 1, 2, 3 & Corollaries 1A, 2A, 2B:** `HYPOTHESIS` (complete elementary analytic derivations, pending independent human review)
  - **Exact `int`/`Fraction` Verification Suite (Checks 1–6):** `REPRODUCED` / `OBSERVED` (all 6/6 checks pass in `4.96s` under `python3 -W error` with zero floating-point trust in assertions)
  - **External References (Hooley 1979, Hall–Tenenbaum 1988, Wigert 1907, Tao 2018, Beck–Everett 2026, `hexagon:2612.01658v1` Dec 2026):** `LITERATURE`
  - **Surviving Balanced-Composite Boss #2 Regime & Overlap-Deduplicated Primorial Sieving:** `OPEN QUESTION`

---

## 1. Research Question and Frontier Context

Following PR #114 (which closed all $g \ge 3$ majority-line tails past $50\%$ and lifted $g = 2$ to $43.1\%$ via the Universal Sharp $g$-Orbit Union Coupling Theorem), the remaining open frontier of the general Lonely Runner Conjecture ($\operatorname{LRC}(n)$: for every $n$-element speed set $V \subset \mathbb{Z}_{\ge 1}$, there exists $t \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $\min_{v \in V}\|vt\|_{\mathbb{T}} \ge \delta := \frac{1}{n+1}$) splits into two irreducible archetypes:

1. **Frontier #1 (Narrow $g = 2$ Sliver):** $g = 2$ majority-line cores with huge quotients and a $43\%$–$49\%$ odd tail.
2. **Frontier #2 (General $g = 1$, Bottomed-Out $k^* = 1$ Super-Polynomial Cores):** Arbitrary-height speed sets $V$ with $\gcd(V) = 1$, no $50\%$ prime majority, covering every divisor $r \in \{1, \dots, n+1\}$ (blocking $t = 1/r$), and avoiding easy GCD overlap (where Dual-Family DP-DS in PR #97/#100 hits its $\frac{19}{18}$ independence ceiling).

This note directly attacks **Frontier #2** from two complementary arithmetic sides — the **divisibility poset** $\{1, \dots, n+1\}$ and the **primorial reduced-residue sets** $R_q$ ($P_r \mid q \le p_{r+1}(n+1)$) — establishing three unconditional elementary structural theorems that squeeze any surviving counterexample from below (small-prime density & Erdős–Hooley divisor concentration), from above (exponential height & compression), and on missing-integer prefixes up to quadratic height $2mn$.

---

## 2. Theorem 1 & Corollary 1A: Erdős–Hooley $\Delta$-Sum Floor, Antichain-Quotient Compression Law, and Exact $m$-Dichotomy (`HYPOTHESIS`)

Let $n \ge 2$, $\delta = \frac{1}{n+1}$, and define the upper-half divisibility antichain
$$\mathcal{M}_{n+1} := \bigl\{ M_0, M_0 + 1, \dots, n + 1 \bigr\}, \qquad M_0 := \left\lfloor \frac{n+1}{2} \right\rfloor + 1, \qquad S := |\mathcal{M}_{n+1}| = \left\lceil \frac{n+1}{2} \right\rceil.$$
Notice that for every $n \ge 2$, $2 M_0 > n + 1$, so $\mathcal{M}_{n+1} \subset [M_0, 2 M_0)$ is a strict half-open dyadic interval and an antichain under divisibility.

Recall the **Erdős–Hooley $\Delta$-function** (Hooley 1979; Hall–Tenenbaum 1988, `LITERATURE`):
$$\Delta(N; u) := \bigl|\{ d \mid N : u \le d < 2u \}\bigr|, \qquad \Delta(N) := \sup_{u > 0} \Delta(N; u) = \max_{d_0 \mid N} \bigl|\{ d \mid N : d_0 \le d < 2 d_0 \}\bigr|,$$
and define the exact minimum-compression sequence
$$A(s) := \min \bigl\{ L \in \mathbb{Z}_{\ge 1} : \Delta(L) \ge s \bigr\} \qquad (s \ge 1).$$

### Theorem 1 (`HYPOTHESIS`)
Let $V \subset \mathbb{Z}_{\ge 1}$ with $|V| = n \ge 2$ be any counterexample to $\operatorname{LRC}(n)$. For each $v \in V$, let $F(v) := \{ r \in \mathcal{M}_{n+1} : r \mid v \}$ and $s(v) := |F(v)|$. Then:

1. **Universal Upper-Half Covering & Erdős–Hooley $\Delta$-Sum Floor:** Every $r \in \{1, \dots, n+1\}$ divides at least one $v \in V$. For every $v \in V$,
   $$s(v) \le \min\Bigl(\Delta(v; M_0),\; \Delta\bigl(v; \tfrac{v}{n+1}\bigr)\Bigr) \le \Delta(v),$$
   and consequently
   $$\sum_{v \in V} \Delta(v) \;\ge\; \sum_{v \in V} \Delta\bigl(v; \tfrac{v}{n+1}\bigr) \;\ge\; \sum_{v \in V} s(v) \;\ge\; \left\lceil \frac{n+1}{2} \right\rceil.$$

2. **Antichain-Quotient Compression Law:** If $v \in V$ covers $s = s(v) \ge 1$ elements $r_1 > r_2 > \dots > r_s$ of $\mathcal{M}_{n+1}$ with quotients $q_i := v / r_i$ ($1 \le q_1 < \dots < q_s$), then:
   - $q_s < 2 q_1$, forcing $q_1 \ge s$, $q_s \ge 2s - 1$, and
     $$v \;\ge\; (2s - 1) M_0 \;=\; (2s - 1)\left(\left\lfloor \frac{n+1}{2} \right\rfloor + 1\right).$$
   - Defining $g_F := \gcd(r_1, \dots, r_s)$ and $L_F := \operatorname{lcm}(q_1, \dots, q_s)$, we have the exact factorization
     $$v = g_F \cdot L_F \qquad \text{with} \qquad L_F \ge A(s) = \min\bigl\{\operatorname{lcm}(q_1, \dots, q_s) : 1 \le q_1 < \dots < q_s < 2 q_1\bigr\}.$$
   Both inequalities are sharp with zero slack (e.g., $s=2, n=5, F=\{4,6\}, v = 12 = 3 M_0, L_F = 6 = A(2)$; $s=3, n=22, F=\{12,15,20\}, v = 60 = 5 M_0, L_F = 60 = A(3)$).

3. **Exact Upper-Half LCM Identity:** For all $n \ge 2$,
   $$\operatorname{lcm}(\mathcal{M}_{n+1}) = L_{n+1} := \operatorname{lcm}(1, 2, \dots, n + 1).$$

### Proof of Theorem 1
1. *(Elementary covering)* For any $r \in \{1, \dots, n+1\}$, evaluating $t = 1/r$ in a counterexample $V$ yields $v \in V$ with $\|v/r\|_{\mathbb{T}} < \frac{1}{n+1} \le \frac{1}{r}$; since $\|v/r\|_{\mathbb{T}} \in \{0\} \cup [\frac{1}{r}, \frac{1}{2}]$, necessarily $r \mid v$. Every $r \in F(v)$ lies in $[M_0, n+1] \subset [M_0, 2 M_0)$, giving $s(v) \le \Delta(v; M_0)$. Dually, the quotient $q = v/r$ divides $v$ and satisfies $\frac{v}{n+1} \le q \le \frac{v}{M_0} < \frac{2v}{n+1}$ (since $M_0 = \lfloor\frac{n+1}{2}\rfloor + 1 > \frac{n+1}{2}$ strictly), giving $s(v) \le \Delta(v; \frac{v}{n+1}) \le \Delta(v)$. Summing over $v \in V$ counts each element of $\mathcal{M}_{n+1}$ at least once, yielding $\sum_{v \in V} s(v) \ge |\mathcal{M}_{n+1}| = \lceil\frac{n+1}{2}\rceil$.
2. Since $M_0 \le r_s < \dots < r_1 \le n+1 < 2 M_0$, we have $q_s / q_1 = r_1 / r_s < 2$, so $q_s \le 2 q_1 - 1$. Because $q_1 < \dots < q_s$ are $s$ distinct integers, $q_1 + (s - 1) \le q_s \le 2 q_1 - 1$, forcing $q_1 \ge s$ and $q_s \ge 2s - 1$, hence $v = q_s r_s \ge (2s - 1) M_0$. For each prime $p$, $v_p(g_F) = \min_i v_p(v/q_i) = v_p(v) - \max_i v_p(q_i) = v_p(v) - v_p(L_F)$, proving $v = g_F L_F$ identically. Finally, $\{q_1, \dots, q_s\}$ are $s$ divisors of $L_F$ in $[q_1, 2 q_1)$, so $\Delta(L_F) \ge s$ and $L_F \ge A(s)$. Conversely, any $L$ achieving $\Delta(L) \ge s$ has $s$ divisors $q_1 < \dots < q_s < 2 q_1$ whose LCM $L' \mid L$ also satisfies $\Delta(L') \ge s$, so at the minimum $L = A(s)$ necessarily $L' = L$.
3. For any $r \in \{1, \dots, \lfloor\frac{n+1}{2}\rfloor\}$, let $a \ge 1$ be minimal with $2^a r > \lfloor\frac{n+1}{2}\rfloor$. Then $2^{a-1} r \le \lfloor\frac{n+1}{2}\rfloor$, so $M_0 \le 2^a r \le 2\lfloor\frac{n+1}{2}\rfloor \le n+1$, meaning $2^a r \in \mathcal{M}_{n+1}$ and $r \mid \operatorname{lcm}(\mathcal{M}_{n+1})$. Thus $\operatorname{lcm}(\mathcal{M}_{n+1}) = L_{n+1}$. $\square$

### Corollary 1A: Exact Compression–Height $m$-Dichotomy (`HYPOTHESIS`)
Let $V_{\mathrm{cov}} \subseteq V$ be any subset of size $m \in \{1, \dots, n\}$ covering $\mathcal{M}_{n+1}$, and partition $\mathcal{M}_{n+1}$ disjointly among $V_{\mathrm{cov}}$ with part sizes $s_1, \dots, s_m \ge 1$ ($\sum_{j=1}^m s_j = S = \lceil\frac{n+1}{2}\rceil$). Then simultaneously:
1. $L_{n+1} \mid \operatorname{lcm}(V_{\mathrm{cov}}) \mid \prod_{v \in V_{\mathrm{cov}}} v$, forcing
   $$\max(V) \;\ge\; \max\!\Bigl(\bigl\lceil L_{n+1}^{1/m} \bigr\rceil,\; \bigl(2\lceil S/m \rceil - 1\bigr) M_0,\; A\bigl(\lceil S/m \rceil\bigr)\Bigr),$$
   where $\lceil L_{n+1}^{1/m} \rceil = e^{(1+o(1))n/m}$ by the Prime Number Theorem (`LITERATURE`).
2. Every speed set satisfies the simultaneous product floor
   $$\prod_{v \in V_{\mathrm{cov}}} v \;\ge\; \max\!\left(L_{n+1},\; M_0^m \prod_{j=1}^m (2 s_j - 1)\right) \;\ge\; \max\!\bigl(L_{n+1},\; M_0^m (2S - 2m + 1)\bigr).$$

*(Proof: $L_{n+1} = \operatorname{lcm}(\mathcal{M}_{n+1}) \mid \operatorname{lcm}(V_{\mathrm{cov}}) \mid \prod_{v \in V_{\mathrm{cov}}} v \le (\max V)^m$; by pigeonhole some $v_j$ has $s_j \ge \lceil S/m \rceil$, triggering Theorem 1(2); and strict concavity of $\ln(2s - 1)$ on $s \ge 1$ minimizes $\prod_{j=1}^m (2 s_j - 1)$ over $s_j \ge 1, \sum s_j = S$ at the extreme partition $(S - m + 1, 1, \dots, 1)$.)* $\square$

**Remark on Super-Polynomial Growth of $A(s)$ (`LITERATURE`):** By Wigert (1907) and Hall–Tenenbaum (1988), $\Delta(L) \le \tau(L) \le 2^{(1+o(1))\ln L / \ln\ln L}$, so $A(s)$ grows super-polynomially in $s$. Exact values verified in Check 1 (`REPRODUCED`):

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $A(s)$ | 1 | 6 | 60 | 120 | 360 | 840 | 2520 | 2520 | 5040 | 10080 | 15120 | 27720 | 27720 |

---

## 3. Theorem 2 & Corollaries 2A–2B: Sharp Universal Primorial Hit Cap and Unconditional Small-Prime Density Floor (`HYPOTHESIS`)

Let $P_r := \prod_{i=1}^r p_i$ be the $r$-th primorial ($P_1 = 2, P_2 = 6, P_3 = 30, P_4 = 210, P_5 = 2310, P_6 = 30030$), let $p_{r+1}$ be the $(r+1)$-st prime, and for any modulus $q \ge 2$ let $R_q := \{ a/q : 1 \le a \le q,\; \gcd(a, q) = 1 \}$ ($|R_q| = \varphi(q)$). Recall from PR #70 and PR #111 that for a runner $v \in \mathbb{Z}_{\ge 1}$ with $g := \gcd(v, q) < q$, the exact number of points in $R_q$ killed by $v$ (i.e., $\|va/q\|_{\mathbb{T}} < \frac{1}{n+1}$) is
$$H_q(g) = \frac{\varphi(q)}{\varphi(q/g)} \cdot 2\,\phi_{q/g}(k), \qquad k := \left\lfloor \frac{q/g - 1}{n+1} \right\rfloor = \left\lfloor \frac{q - 1}{g(n+1)} \right\rfloor,$$
where $\phi_{q'}(k) := |\{1 \le c \le k : \gcd(c, q') = 1\}|$ (and $H_q(q) = \varphi(q)$).

### Theorem 2: Sharp Universal Primorial Hit Cap (`HYPOTHESIS`)
Let $r \ge 1$, $n \ge 2$, and let $q \in \mathbb{Z}_{\ge 2}$ satisfy
$$P_r \mid q \qquad \text{and} \qquad q \le p_{r+1}(n+1).$$
Then for every proper divisor $1 \le g < q$:
1. **Coprime Cap:** $H_q(1) \le 2$ (with equality iff $q > n+1$).
2. **Sharp Active-Divisor Cap:** For every $1 < g < p_{r+1}$ dividing $q$,
   $$H_q(g) \;\le\; 2(p_{r+1} - 1),$$
   and this bound is **sharp with zero slack** (e.g., $r = 4, p_5 = 11, q = 2100, n = 200, g = 10 \implies H_{2100}(10) = 20 = 2(11-1)$).
3. **High-GCD Zero-Hit Law:** For every proper divisor $g \mid q$ with $p_{r+1} \le g < q$,
   $$H_q(g) = 0.$$

### Proof of Theorem 2 (3 Lines)
Write $q' = q / g \ge 2$ and $k = \lfloor \frac{q - 1}{g(n+1)} \rfloor$.
- **Line 1:** Since $q \le p_{r+1}(n+1)$, we have $k \le \lfloor \frac{p_{r+1}(n+1) - 1}{g(n+1)} \rfloor < \frac{p_{r+1}}{g}$, hence $g k \le p_{r+1} - 1$. In particular, if $g \ge p_{r+1}$ then $k = 0$ and $H_q(g) = 0$, proving (3).
- **Line 2:** When $g = 1$, $q' = q$ is divisible by $P_r$ and $k \le p_{r+1} - 1$. Every integer $c \in \{2, \dots, p_{r+1}-1\}$ has a prime factor $\le p_r$, hence $\gcd(c, q) > 1$. Therefore $\phi_q(k) \le 1$, proving $H_q(1) = 2\phi_q(k) \le 2$ (1).
- **Line 3:** For any $g \mid q$, $\frac{\varphi(q)}{\varphi(q/g)} = g \prod_{p \mid q,\, p \nmid (q/g)} (1 - \frac{1}{p}) \le g$ and $\phi_{q'}(k) \le k$. Combining with Line 1 gives
  $$H_q(g) = \frac{\varphi(q)}{\varphi(q/g)} \cdot 2\,\phi_{q'}(k) \le 2 g k \le 2(p_{r+1} - 1),$$
  proving (2). Sharpness holds whenever $v_p(q) \ge v_p(g) + 1$ for all $p \mid g$, $k = 1$, and $g = p_{r+1} - 1$ (e.g., $q = 2100, g = 10, n = 200$: $q' = 210$, $k = 1$, $\frac{\varphi(2100)}{\varphi(210)} = 10$, $\phi_{210}(1) = 1$, $H_{2100}(10) = 20$). $\square$

### Corollary 2A: Unconditional Small-Prime Density Floor on Boss #2 (`HYPOTHESIS`)
Let $P_r \mid q \le p_{r+1}(n+1)$ with $\varphi(q) > 2n$ (which exists for all $n \ge 76$ at $r = 4$ by PR #111 Corollary 2A, since $C_r := \frac{p_{r+1}}{2}\frac{\varphi(P_r)}{P_r} = \frac{44}{35} > 1$ at $r = 4$ and $C_r \sim \frac{e^{-\gamma}}{2}\frac{p_{r+1}}{\ln p_r} \to \infty$). Let
$$k_{\mathrm{comp}}(r) := \bigl|\{ v \in V : \gcd(v, P_r) > 1 \}\bigr|, \qquad H_{\max}(q, n) := \max_{\substack{1 < g < p_{r+1} \\ g \mid q}} H_q(g) \le 2(p_{r+1} - 1).$$
Then every counterexample $V$ to $\operatorname{LRC}(n)$ satisfies **either**:
1. **(Full-$q$ Divisibility):** $q \mid v$ for some $v \in V$ (forcing $\max(V) \ge q$ and $P_r \mid v$), **or**
2. **(Unconditional Linear Small-Prime Density Floor):**
   $$k_{\mathrm{comp}}(r) \;\ge\; k_{\mathrm{act}}(q) := \bigl|\{ v \in V : 1 < \gcd(v, q) < p_{r+1} \}\bigr| \;\ge\; \left\lceil \frac{\varphi(q) - 2n}{H_{\max}(q, n) - 2} \right\rceil \;\ge\; \left\lceil \frac{\varphi(q) - 2n}{2(p_{r+1} - 2)} \right\rceil.$$

*(Proof: Every integer $1 < g < p_{r+1}$ has a prime factor $\le p_r$, so $k_{\mathrm{act}}(q) \le k_{\mathrm{comp}}(r)$. If no $v \in V$ is divisible by $q$, covering $R_q$ requires $\varphi(q) \le \sum_{v \in V} H_q(\gcd(v, q)) \le 2(n - k_{\mathrm{act}}(q)) + H_{\max}(q, n)\, k_{\mathrm{act}}(q) = 2n + (H_{\max}(q, n) - 2)\, k_{\mathrm{act}}(q)$, where Theorem 2(3) ensures $H_q(g) = 0 \le 2$ for all $p_{r+1} \le g < q$.)* $\square$

**Remark (Multi-Prime Dodge Obstruction):** Let $\mathcal{L}_r(n)$ be the set of primes $\ell > p_r$ with $2n < \varphi(P_r)(\ell - 1)$ and $P_r \ell \le p_{r+1}(n+1)$. If $V$ dodges Case (2) for *every* modulus $q_\ell = P_r \ell$ ($\ell \in \mathcal{L}_r(n)$) via Case (1), then its subset $V_{P_r} := \{v \in V : P_r \mid v\}$ of size $m_r := |V_{P_r}| \ge 1$ must satisfy $P_r \prod_{\ell \in \mathcal{L}_r(n)} \ell \mid \operatorname{lcm}(V_{P_r})$, forcing $\max(V) \ge \bigl(P_r \prod_{\ell \in \mathcal{L}_r(n)} \ell\bigr)^{1/m_r}$ (e.g., at $r = 4, n = 2000$, $\mathcal{L}_4(2000) = \{89, 97, 101, 103\}$, forcing $\max(V) \ge 1.886 \times 10^{10}$ if $m_4 = 1$, and exponential height $e^{\Omega(n/\varphi(P_r))}$ for any $m_r = O(1)$).

### Corollary 2B: Exact Prime-Density LP Dual & 2-Way Primorial vs. Sharp $g$-Orbit Squeeze (`HYPOTHESIS`)
When $q \nmid v$ for all $v \in V$ and $P_r \mid q \le p_{r+1}(n+1)$, write $x_g := \frac{1}{n}|\{v \in V : \gcd(v, q) = g\}|$ and $w_g := H_q(g) - 2$ for $1 < g < p_{r+1}$, and let $k_p := |\{v \in V : p \mid v\}|$. Then:
1. **Exact Unconditional Lower Bound:**
   $$\sum_{\substack{1 < g < p_{r+1} \\ g \mid q}} w_g\, x_g \;-\; 2 \sum_{\substack{p_{r+1} \le g < q \\ g \mid q}} x_g \;\ge\; \frac{\varphi(q)}{n} - 2.$$
2. **Zero-Slack Prime-Density Dual Certificates:** For any non-negative prime weights $(c_p)_{p \le p_r}$ satisfying $\sum_{p \mid g} c_p \ge w_g$ for all $g \mid q$ with $1 < g < p_{r+1}$, every counterexample avoiding multiples of $q$ must satisfy
   $$\sum_{p \le p_r} c_p \frac{k_p}{n} \;\ge\; \frac{\varphi(q)}{n} - 2.$$
   Exact verified zero-slack duals (`REPRODUCED` in Check 4):
   - **$(q = 1050, n = 100)$:** $4\frac{k_2}{n} + 6\frac{k_3}{n} + 8\frac{k_5}{n} + 10\frac{k_7}{n} \ge \frac{2}{5} = 0.400$ (tight on $g \in \{2, 3, 5, 7\}$).
   - **$(q = 2100, n = 200)$:** $6\frac{k_2}{n} + 6\frac{k_3}{n} + 12\frac{k_5}{n} + 10\frac{k_7}{n} \ge \frac{2}{5} = 0.400$ (tight on $g \in \{3, 4, 7, 10\}$).
   - **$(q = 60060, n = 3600)$:** $10\frac{k_2}{n} + 6\frac{k_3}{n} + 8\frac{k_5}{n} + 12\frac{k_7}{n} + 18\frac{k_{11}}{n} + 22\frac{k_{13}}{n} \ge \frac{6}{5} = 1.200$ (tight on $g \in \{3, 4, 11, 13, 14, 15\}$).
3. **Two-Way Coupling Box:** Pairing Corollary 2B's unconditional lower bound with PR #114's Universal Sharp $g$-Orbit Union Coupling Theorem (which eliminates any $d$-majority $S_d = \{v \in V : d \mid v\}$ satisfying $g_{S_d}(\delta) + \mu(\mathcal{U}_d(V \setminus S_d; \delta)) > 1$, capping independent-like tails at $k_2/n < 0.569, k_3/n < 0.409, k_4/n < 0.287, k_5/n < 0.188, k_6/n < 0.106$ at $\mu_S = \frac{1}{3}$) boxes every surviving Boss #2 GCD signature from both below and above.

---

## 4. Theorem 3: Universal Asymmetric Missing-$m$ Shifted-Origin Witness & 4-Line Closure of ALL $V \subset \{1, \dots, n+1\}$ (`HYPOTHESIS`)

### Theorem 3 (`HYPOTHESIS`)
Let $n \ge 2$ and $\delta = \frac{1}{n+1}$.

1. **Asymmetric Quadratic-Height Missing-$m$ Witness:** Let $V \subset \mathbb{Z}_{\ge 1}$ have $|V| = n$, and suppose some integer $m \in \{1, \dots, \lfloor\frac{n+1}{2}\rfloor\}$ does **not** belong to $V$ ($m \notin V$). If
   $$\max_{\substack{v \in V \\ m \nmid v}} v \;\le\; 2(n + 1 - m) \qquad \text{and} \qquad \max_{\substack{v \in V \\ m \mid v}} v \;\le\; 2 m n,$$
   then the single explicit rational time
   $$t^* := \frac{1}{m} - \frac{1}{2m(n+1)} = \frac{2n + 1}{2m(n+1)}$$
   satisfies $\min_{v \in V} \|v t^*\|_{\mathbb{T}} \ge \frac{1}{n+1}$ unconditionally (with literal equality at both endpoints $v = 2m$ and $v = 2mn$).
   In particular, every counterexample $V$ to $\operatorname{LRC}(n)$ with $\max(V) = M$ must contain the entire integer prefix
   $$\left\{ 1, 2, \dots, \min\!\left(\left\lfloor\frac{n+1}{2}\right\rfloor,\; n + 1 - \left\lceil\frac{M}{2}\right\rceil\right) \right\} \;\subseteq\; V.$$

2. **4-Line Prime-Free Closure of ALL $n$-Element Subsets $V \subset \{1, \dots, n+1\}$:** Every $n$-element subset $V = \{1, \dots, n+1\} \setminus \{m\}$ ($m \in \{1, \dots, n+1\}$) satisfies $\operatorname{LRC}(n)$ for all $n \ge 2$, certified by:
   - $t^* = \frac{1}{m}$ if $m > \frac{n+1}{2}$;
   - $t^* = \frac{2n+1}{2m(n+1)}$ if $1 \le m \le \frac{n+1}{2}$.

3. **5-Line Prime-Free Floor for Even $n$:** Combining Part (1) with Theorem 1(2), every counterexample $V$ to $\operatorname{LRC}(n)$ for even $n \ge 2$ satisfies $\max(V) \ge n + 3$ (and $\max(V) \ge n + 2$ for odd $n \ge 3$) without invoking Bertrand's postulate or primes.

### Proof of Theorem 3
1. Take $t^* = \frac{1}{m} - \frac{1}{2m(n+1)}$.
   - If $m \mid v$, then since $m \notin V$ and $v \ge 1$ we have $2m \le v \le 2mn$. Thus $v t^* \equiv -\frac{v}{2m(n+1)} \pmod 1$, where
     $$\frac{1}{n+1} = \frac{2m}{2m(n+1)} \le \frac{v}{2m(n+1)} \le \frac{2mn}{2m(n+1)} = 1 - \frac{1}{n+1},$$
     so $\|v t^*\|_{\mathbb{T}} \ge \frac{1}{n+1}$.
   - If $m \nmid v$ (only possible when $m \ge 2$), write $v = qm + r$ with $1 \le r \le m - 1$. Then $v t^* \equiv \frac{r}{m} - \frac{v}{2m(n+1)} \pmod 1$. Since $1 \le v \le 2(n+1-m) \le 2r(n+1) - 2m$,
     $$\frac{r}{m} - \frac{v}{2m(n+1)} \ge \frac{r}{m} - \frac{2r(n+1) - 2m}{2m(n+1)} = \frac{1}{n+1},$$
     while $\frac{r}{m} - \frac{v}{2m(n+1)} < \frac{m-1}{m} = 1 - \frac{1}{m} \le 1 - \frac{2}{n+1} < 1 - \frac{1}{n+1}$ (using $2m \le n+1$). Thus $\|v t^*\|_{\mathbb{T}} \ge \frac{1}{n+1}$.
   Setting $\max(V) = M$, any $m \le \lfloor\frac{n+1}{2}\rfloor$ with $M \le 2(n+1-m) \iff m \le n + 1 - \lceil M/2 \rceil$ automatically satisfies $M \le 2mn$ as well, forcing $m \in V$.
2. If $m > \frac{n+1}{2}$, the only multiple of $m$ in $\{1, \dots, n+1\}$ is $m \notin V$, so $\|v/m\|_{\mathbb{T}} \ge \frac{1}{m} \ge \frac{1}{n+1}$ for all $v \in V$. If $1 \le m \le \frac{n+1}{2}$, then $\max(V) \le n + 1 \le 2(n + 1 - m) \le 2mn$, so Part (1) applies directly.
3. For even $n = 2k$ ($n+1 = 2k+1$, $M_0 = k+1$), suppose $\max(V) \le n + 2 = 2k + 2$. Since $n + 2 < 3(k+1) = 3 M_0$ for all $k \ge 1$, Theorem 1(2) forces $s(v) \le 1$ for every $v \in V$, so all $k+1$ elements of $\mathcal{M}_{n+1} = \{k+1, \dots, 2k+1\}$ require $k+1$ distinct runners in $V$ strictly exceeding $k$. Meanwhile Part (1) at $M = 2k+2$ forces $\{1, \dots, (2k+1) - (k+1)\} = \{1, \dots, k\} \subseteq V$. Hence $|V| \ge k + (k+1) = n + 1 > n$, contradiction. $\square$

**Explicit Literature Attribution (`LITERATURE`):** Unconditional bounded-height speed bounds substantially stronger than $n+3$ (reaching $\sim 2n$ and slightly above $2n$) are already established in the literature — notably Tao (2018) and `hexagon:2612.01658v1` (Dec 2026), alongside PR #81's prime-ceiling bound $\max(V) \ge p_{\min}(n+1)$. Theorem 3(3) is **not** claimed as a new height record; what is distinctive in Theorem 3(1)–(2) is (i) the completely prime-free 4-line explicit rational witness closing every $V \subset \{1, \dots, n+1\}$, and (ii) the **asymmetric quadratic-height ceiling** allowing multiples of a missing $m \le \lfloor\frac{n+1}{2}\rfloor$ to reach $2mn \le n^2$ (e.g., $10{,}000$ at $n = 100, m = 50$) while non-multiples stay $\le 2(n+1-m)$.

---

## 5. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Script: [`check_divisibility_poset_erdos_hooley_and_primorial_density_floor_lrc.py`](check_divisibility_poset_erdos_hooley_and_primorial_density_floor_lrc.py), executed under `python3 -W error` (100% pure `int`/`Fraction`, zero float assertions, total runtime `4.96s`):

| Check | Scope Verified | Exact Outcome (`REPRODUCED`) |
|---|---|---|
| **Check 1** | Theorem 1(1)–(2): exact $A(1..13)$, equivalence with dyadic-quotient min-LCM ($s=1..5$), exhaustive $s \in \{2,3\}$ subsets of $\mathcal{M}_{n+1}$ ($n \in \{10,14,20\}$) | **PASS** — `339/339` exhaustive subsets satisfy all inequalities & exact identity $v = g_F L_F$; sharp zero-slack witnesses at $s=2$ ($v=12$) & $s=3$ ($v=60$) |
| **Check 2** | Theorem 1(3) & Cor 1A: $\operatorname{lcm}(\mathcal{M}_{n+1}) = L_{n+1}$ ($n=2..150$), exact binary-search $\lceil L_{n+1}^{1/m}\rceil$ & product floors ($n \in \{20,40,100,200\}$) | **PASS** — `149/149` exact LCM identities; at $n=100$, $L_{101}$ has 43 digits ($7.04 \times 10^{42}$), forcing $22/11/6$-digit heights at $m=2/4/8$ |
| **Check 3** | Theorem 2 & Cor 2A: formula vs. brute-force $H_q(g)$ across all proper divisors of $q \in \{420, 1050, 2100, 2310, 4620\}$ + formula for $q=60060$; Multi-Prime Dodge at $n=2000$ | **PASS** — `254/254` proper divisors (`0` discrepancies); literal zero-slack $H_{2100}(10) = 20 = 2(11-1)$; at $(60060, 3600)$: `4.00%` universal / `5.47%` exact floor; $\mathcal{L}_4(2000)=\{89,97,101,103\}$ |
| **Check 4** | Cor 2B: concrete `Pack-4` Boss #2 padded with $10^{50}$ coprimes ($n \in \{40,100,200\}$) + zero-slack prime-density LP duals at $q \in \{1050, 2100, 60060\}$ | **PASS** — all 3 `Pack-4` Boss #2 sets certified with explicit exact rational witnesses in $R_q$; zero-slack LP duals tight on $\ge 4$ active divisors each |
| **Check 5** | Theorem 3: exhaustive $V = \{1..n+1\}\setminus\{m\}$ ($n=2..30$, all $m$), 5 quadratic-height asymmetric tests up to $2mn = 10{,}000$, even-$n$ floor ($n \le 50$) | **PASS** — `493/493` exhaustive subsets certified; `5/5` asymmetric quadratic-height witnesses exact with zero slack at $2m$ and $2mn$ |
| **Check 6** | Honest Boss #2 stress-test at $n = 40$ across 3 archetypes (`Spread-40`, `Pack4-40`, `Balanced-Boss2-40`) | **PASS** — `Spread-40` closed by Thm 3 ($t^* = 81/82$); `Pack4-40` closed by Thm 2 ($66 < 96$ hits on $R_{420}$); `Balanced-Boss2-40` exposes honest frontier (`R_420` union $= 140 \ge 96$, DP-DS $= 1.8584 > 1$) |

---

## 6. Honest Remaining Frontier & Next Open Questions (`OPEN QUESTION`)

Check 6 constructs an explicit concrete instance (`Balanced-Boss2-40`: $n = 40$, $k_2 = 16 = 40\%$, $k_3 = 13 = 32.5\%$, $k_5 = 4$, $k_7 = 3$, covering all of $\{1, \dots, 41\}$, avoiding multiples of $420$, with each runner multiplied by a distinct $10^{12}$ prime) that cleanly isolates the exact remaining Boss #2 frontier:

1. **Surviving Analytic Boss #2 Parameter Box (`OPEN QUESTION`):** Speed sets $V$ with:
   - $\gcd(V) = 1$, covering all of $\{1, \dots, n+1\}$ via $m = \Theta(n)$ runners ($s(v) = O(1)$),
   - balanced small-prime densities satisfying Corollary 2B's lower floor ($\sum c_p k_p / n \ge \varphi(q)/n - 2$) while staying strictly below PR #114's $g$-orbit majority caps ($k_2 < 0.569 n$, $k_3 < 0.409 n$, $k_5 < 0.188 n$, etc.),
   - large pairwise-coprime scaling factors (defeating DP-DS's $\frac{19}{18}$ independence wall) combined with short additive relations (defeating PR #99 / Beck–Everett dispersion).
2. **High-Signal Empirical Discovery from Check 6 (`OBSERVED` $\to$ `OPEN QUESTION`):** On `Balanced-Boss2-40`, even though the **union bound** on $R_{420}$ failed badly ($140 \ge 96 = \varphi(420)$) and DP-DS failed ($1.8584 > 1$), **$R_{420}$ STILL contained an exact lonely witness $t^* = \frac{13}{420}$** because runners sharing a prime factor $p \mid 420$ (e.g. the $k_2 = 16$ evens and $k_3 = 13$ multiples of $3$) suffer massive **discrete hit-set overlap** on $R_{420}$! Developing a **Discrete Overlap-Deduplicated Primorial Sieve on $R_q$** (combining Theorem 2's bounded hit counts with discrete pairwise/Dawson–Sankoff or second-moment overlap subtraction on $(\mathbb{Z}/q\mathbb{Z})^\times$) directly targets the exact gap exposed by `Balanced-Boss2-40`.
