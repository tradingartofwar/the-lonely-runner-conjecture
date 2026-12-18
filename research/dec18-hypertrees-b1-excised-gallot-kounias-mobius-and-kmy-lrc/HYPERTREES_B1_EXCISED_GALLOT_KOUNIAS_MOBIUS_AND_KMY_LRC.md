# Hypertree Failure Diagnosis, `$B_{v_1}$`-Excised Sequential Gallot–Kounias Gram Bounds, the Exact Möbius–Gallot–Kounias Zero-Slack Theorem, and KMY Prime-Anatomy Dichotomy

**Claim Status Summary**
- **Analytic theorems (Theorems 1, 2, 3A, 3B, 4, 5):** `HYPOTHESIS` (full derivations presented below; pending independent mathematical review before promotion to established results).
- **Exact computational certifications (`Check 1`–`Check 6`):** `REPRODUCED` (100% exact `int`/`Fraction` arithmetic under `python3 -W error`, zero floating-point trust).
- **Prior baseline & literature:** `LITERATURE` (Hunter 1976; Worsley 1982; Tomescu 1986; Bukh hypertrees; Gallot 1966; Kounias 1968; Dawson–Sankoff 1967; Koukoulopoulos–Maynard–Yang *Duke* 2025 & `arXiv:2602.20056v2` Dec 2026) and PRs #88, #89, #91, #92, #95.
- **Height-free 3-runner Gram relaxation for unbounded-height intermediate-GCD cores:** `OPEN QUESTION` (explicitly isolated in Section 7).

---

## 1. Research Question & Motivation

PR #95 (review of PRs #88–#93 & Literature Sweep #3) pinned down the exact surviving hard core of our Lonely Runner Conjecture (LRC) program: **all-forcing, zero-scale-jump, intermediate-GCD ($\bar{\rho}_{\gcd} \in [0.5, 0.9]$) speed sets** such as PR #91's `V_hc` ($n = 40$, $\max = 99$) and PR #92's `V_hc80` ($n = 80$, $\max = 237$), where PR #92's single-prior arc clipping (`Partial1`) succeeds (`0.9545`, `0.9592 < 1`) at height-dependent cost $O(n \sum v_i)$, while no height-free analytic theorem yet crosses `< 1`.

PR #95 proposed two immediate falsifiable checks:
1. **Check #1:** Benchmark exact height-free **Hunter–Worsley 1-trees** and **Tomescu / Bukh chordal 2-trees** on PR #91 `V_hc` and PR #92 `V_hc80` to test whether 2-trees cross `< 1`.
2. **Check #2:** Compute the **Koukoulopoulos–Maynard–Yang (KMY) prime-anatomy kernel** $L_t(u, v) = \sum_{p \mid \frac{uv}{\gcd(u,v)^2},\, p > t} \frac{1}{p}$ alongside PR #88's exact pairwise covariance across intermediate-GCD cores, Wills, and primes.

This PR carries out both checks rigorously — and uncovers a **major positive breakthrough** directly from diagnosing *why* 1-trees and 2-trees fail:

1. **Honest Negative Result on Hypertrees (`Check 1`):** Both Hunter–Worsley 1-trees and Tomescu 2-trees **fail** to drop below `1` across all 6 benchmarks (`1.4380 -> 1.3732` on `V_hc40`, `1.4370 -> 1.3956` on `V_hc80`, `1.2452 -> 1.1856` on `Wills-4p`, `1.7372 -> 1.6255` on `First 25 Primes`), because a $k$-tree restricts each runner $v_i$ to subtract only $k$ fixed prior runners.
2. **Origin-Spike Diagnosis & `$B_{v_1}$`-Excised Sequential Gallot–Kounias (`Theorem 2`, `Check 2`):** Replacing fixed $k$-tuples with the **Sequential Gallot–Kounias Gram Bound** (using *all* prior runners $j < i$ via only pairwise and triple intersections!) initially still fails (`1.1443 > 1` on `V_hc40`, `1.4928 > 1` on `First 25 Primes`) because the common-start origin spike at $t = 0$ inflates $\mathbb{E}[X_i^2 \mid B_{v_i}]$. **Excising $B_{v_1}$ first** ($B_v^\circ := B_v \setminus B_{v_1}$) immediately shatters **all 6 hard-core benchmarks**:
   - `PR #91 V_hc (n=40)`: **`0.957568 < 1`** (vs. 2-tree `1.37324`)
   - `PR #92 V_hc80 (n=80)`: **`0.964201 < 1`** (vs. 2-tree `1.39560`)
   - `Wills minus 1 prime {1..41}\{37}`: **`0.988437 < 1` (EXACT ZERO SLACK!!)** — **beating PR #92's `Partial1` (`1.0492 > 1`)!**
   - `Wills minus 4 primes (n=40)`: **`0.920623 < 1`** (exact `0.919702`; `0.00092` slack vs. `Partial1 = 0.9802`!)
   - `Even-heavy (n=35)`: **`0.962725 < 1`** (exact `0.957324`; beats `Partial1 = 0.9667`!)
   - `First 25 Primes (n=25)`: **`0.949555 < 1`** (even scalar `Seq-DS = 0.951951 < 1`!)
   - `Wills {1..40}` (`g = 0` control): **`1.000000` (EXACT ZERO SLACK!)**
3. **Exact Closed-Form Möbius–Gallot–Kounias Zero-Slack Theorem (`Theorems 3A–3B`, `Checks 3–4`):** We prove analytically for **all $N \ge 2$** *why* Sequential Gallot–Kounias has **literal zero slack** on Wills $\{1, \dots, N\}$ (using explicit Möbius integer weights $w_j^{(v)}$ and **only** PR #88's pairwise intersections!), and prove that $B_1$-excision extends exact zero slack up to $v \le n + 1$ for every divisor-closed subset $V \subset \{1, \dots, n+1\}$ of size $n$ (including every `Wills minus 1 upper-half prime` $\{1, \dots, n+1\} \setminus \{p\}$ for $p > \frac{n+1}{2}$!).
4. **KMY $L_t$ Dichotomy & Honest Independence Ceiling (`Checks 5–6`):** Exact KMY $L_t(u, v)$ computation cleanly separates the **GCD-active regime** (`mean L_2 ≈ 0.308–0.321`, `ab <= n` fraction `21%–36%`, `sum Cov = +1.20..+1.98`, where `$B_{v_1}$`-Excised `Seq-GK < 1` succeeds) from the **high-height coprime regime** (`mean L_2 = 0.0019`, `ab <= n` `0%`, `sum Cov ≈ 0`, where `Seq-DS` and `Seq-GK` hit their exact independent ceilings $\frac{19}{18} \approx 1.0556$ and $\ln(3) \approx 1.0986$, while PR #89/#91 already certify full LRC unconditionally!).

---

## 2. Theorem 1: Hypertree Upper Bounds & Honest Failure Diagnosis (`HYPOTHESIS` / `REPRODUCED`)

Let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{\ge 1}$, $\delta = \frac{1}{n+1}$, and $B_v = \{t \in \mathbb{T} : \|v t\| < \delta\}$ ($\mu(B_v) = 2\delta$).

- **Hunter–Worsley 1-Tree (1976/1982):** For any spanning tree $T = (V, E_T)$,
  $$\mu\!\left(\bigcup_{v \in V} B_v\right) \le \sum_{v \in V} \mu(B_v) - \sum_{(u,v) \in E_T} \mu(B_u \cap B_v).$$
- **Tomescu / Bukh Chordal 2-Tree (1986):** For any chordal 2-tree built by starting from one edge $(u_0, v_0)$ and iteratively attaching each remaining vertex $w$ to an existing edge $(u, v)$ (forming triangle $(u, v, w) \in \Delta$ and adding edges $(u, w), (v, w) \in E$),
  $$\mu\!\left(\bigcup_{v \in V} B_v\right) \le \sum_{v \in V} \mu(B_v) - \sum_{(u,v) \in E} \mu(B_u \cap B_v) + \sum_{(u,v,w) \in \Delta} \mu(B_u \cap B_v \cap B_w).$$

**Structural Reason for Failure on Hard-Core & Prime Sets:** At step $i$ of a $k$-tree, runner $v_i$ only subtracts $\mu(B_{v_i} \cap (B_{j_1} \cup \dots \cup B_{j_k}))$ for **$k$ fixed prior runners**. On `V_hc40`, `V_hc80`, and prime sets, the overlap of $B_{v_i}$ with $\bigcup_{j < i} B_{v_j}$ is distributed across *many* distinct prior runners (different prior runners clip different arcs of $B_{v_i}$). Consequently, 2-trees only shave `0.041–0.112` off 1-trees, leaving every single benchmark between `1.186` and `1.626 > 1` (Check 1).

---

## 3. Theorem 2: `$B_{v_1}$`-Excised Sequential Gallot–Kounias Gram Inequality (`HYPOTHESIS`)

### Theorem 2 (Exact Rational-Weight Sequential Gram Certificate)
Let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{\ge 1}$, $\delta \in (0, \frac{1}{2})$, and set $B_v^\circ := B_v \setminus B_{v_1}$ for $v \in \{v_2, \dots, v_n\}$. For each $i \in \{3, \dots, n\}$, define the $(i-2)$-vector $\mathbf{p}_i$ and $(i-2) \times (i-2)$ Gram matrix $M_i$ by
$$(\mathbf{p}_i)_j := \mu(B_{v_i}^\circ \cap B_{v_j}^\circ), \qquad (M_i)_{jk} := \mu(B_{v_i}^\circ \cap B_{v_j}^\circ \cap B_{v_k}^\circ) \qquad (2 \le j, k < i).$$
Then for **any** choice of real (or rational) weight vectors $\mathbf{w}_i \in \mathbb{R}^{i-2}$ with $\mathbf{w}_i^\top M_i \mathbf{w}_i > 0$,
$$\mu\!\left(\bigcup_{i=1}^n B_{v_i}\right) \;\le\; \mu(B_{v_1}) + \mu(B_{v_2}^\circ) + \sum_{i=3}^n \left(\mu(B_{v_i}^\circ) - \frac{(\mathbf{w}_i^\top \mathbf{p}_i)^2}{\mathbf{w}_i^\top M_i \mathbf{w}_i}\right).$$

*Proof.* Disjointly decompose $\bigcup_{i=1}^n B_{v_i} = B_{v_1} \sqcup B_{v_2}^\circ \sqcup \bigsqcup_{i=3}^n (B_{v_i}^\circ \setminus \bigcup_{2 \le j < i} B_{v_j}^\circ)$. For each $i \ge 3$, put $E_j := B_{v_i}^\circ \cap B_{v_j}^\circ$ ($2 \le j < i$), $U_i := \bigcup_{2 \le j < i} E_j$, and $X_i(t) := \sum_{2 \le j < i} (\mathbf{w}_i)_j \mathbf{1}_{E_j}(t)$. Since $X_i(t) = 0$ outside $U_i$, Cauchy–Schwarz gives
$$(\mathbf{w}_i^\top \mathbf{p}_i)^2 = \left(\int_{U_i} X_i(t)\,dt\right)^2 \le \mu(U_i) \int_{\mathbb{T}} X_i(t)^2\,dt = \mu(U_i)\,(\mathbf{w}_i^\top M_i \mathbf{w}_i).$$
Hence $\mu(U_i) \ge \frac{(\mathbf{w}_i^\top \mathbf{p}_i)^2}{\mathbf{w}_i^\top M_i \mathbf{w}_i}$, and subtracting from $\mu(B_{v_i}^\circ)$ gives $\mu(B_{v_i}^\circ \setminus U_i) \le \mu(B_{v_i}^\circ) - \frac{(\mathbf{w}_i^\top \mathbf{p}_i)^2}{\mathbf{w}_i^\top M_i \mathbf{w}_i}$. Summing over $i$ completes the proof. $\square$

**Remark (Zero Floating-Point Trust & Why $B_{v_1}$-Excision Is Decisive):**
1. Any numerical solver may propose $\mathbf{w}_i$, which is then rounded to $\mathbb{Q}^{i-2}$; because Theorem 2 holds for **every** $\mathbf{w}_i$, evaluating $\frac{(\mathbf{w}_i^\top \mathbf{p}_i)^2}{\mathbf{w}_i^\top M_i \mathbf{w}_i}$ in exact `Fraction` arithmetic produces a 100% rigorous certificate with zero floating-point trust.
2. Without excising $B_{v_1}$, all $i - 1$ prior runners collide simultaneously on the origin arc $(-\frac{\delta}{v_i}, \frac{\delta}{v_i}) \subset B_{v_1}$, creating a rank-mismatch spike that pushes unexcised `Pure Seq-GK` above `1` (`1.1443` on `V_hc40`, `1.0314` on `Wills-1p`, `1.4928` on `First 25 Primes`). Excising $B_{v_1}$ removes the entire origin spike cleanly before forming $M_i$, immediately pushing all 6 hard-core benchmarks strictly below `1` (Check 2).

---

## 4. Theorems 3A–3B: Exact Closed-Form Möbius–Gallot–Kounias Zero-Slack Theorems (`HYPOTHESIS`)

### Theorem 3A (Exact Closed-Form Möbius–Gallot–Kounias Identity on Wills $\{1, \dots, N\}$)
Let $N \ge 2$, $\delta = \frac{1}{N+1}$, and $V = \{1, 2, \dots, N\}$. For every $v \in \{2, \dots, N\}$, define the explicit integer weight vector $w^{(v)} \in \mathbb{Z}^{v-1}$ by
$$w_j^{(v)} := \begin{cases} 1 - \varphi(v) - \mu(v) & j = 1, \\ 1 & 2 \le j < v,\; \gcd(j, v) = 1, \\ -\mu(v/j) & 2 \le j < v,\; j \mid v, \\ 0 & \text{otherwise.} \end{cases}$$
Then for **every** $v \in \{2, \dots, N\}$:
1. **Pointwise Exactness:** $\sum_{j=1}^{v-1} w_j^{(v)} \mathbf{1}_{B_j}(t) = \mathbf{1}_{\bigcup_{j=1}^{v-1} B_j}(t)$ for almost every $t \in B_v$.
2. **Zero-Slack Gram Equality:** $(w^{(v)})^\top \mathbf{p}_v = (w^{(v)})^\top M_v w^{(v)} = \mu\!\left(B_v \cap \bigcup_{j=1}^{v-1} B_j\right)$, so Sequential Gallot–Kounias achieves **literal zero slack** (`Fraction(1)`) on Wills $\{1, \dots, N\}$ for all $N \ge 2$.
3. **Purely Pairwise Closed Form:** Using only PR #88 Theorem 1's height-free pairwise measure $\mu(B_v \cap B_j)$,
   $$\mu\!\left(B_v \setminus \bigcup_{j=1}^{v-1} B_j\right) = \frac{2}{N+1} - \sum_{j=1}^{v-1} w_j^{(v)} \mu(B_v \cap B_j).$$

*Proof.* Take any $t \in B_v$, lying in arc $k \in \{0, 1, \dots, v-1\}$ ($|vt - k| < \delta = \frac{1}{N+1}$). Suppose $j \in \{1, \dots, v-1\}$ satisfies $t \in B_j$, i.e. $|jt - a| < \delta$ for some $a \in \mathbb{Z}$. Then
$$|a v - k j| = |v(a - jt) - j(k - vt)| < (v + j)\delta \le \frac{2N - 1}{N + 1} < 2 \implies a v - k j \in \{-1, 0, +1\}.$$
Split by $d := \gcd(k, v)$:
- **Case 1 ($d = \gcd(k, v) \ge 2$, including $k = 0$ where $d = v$):** Put $q := v / d \in \{1, \dots, v-1\}$. Since $d \mid (a v - k j)$ and $|a v - k j| < 2$, we must have $a v - k j = 0$, i.e. **$q \mid j$**. Conversely, every $j \in \{1, \dots, v-1\}$ with $q \mid j$ satisfies $|jt - \frac{jk}{v}| = \frac{j}{v}|vt - k| < \delta$, so $B_j$ covers **100%** of arc $k$!
  - If $q > 1$: every $j < v$ with $q \mid j$ has $\gcd(j, v) \ge q > 1$, so the only nonzero weights among multiples of $q$ are proper divisors $r \mid v$ with $q \mid r < v$, where $w_r^{(v)} = -\mu(v/r)$. By Möbius inversion,
    $$\sum_{\substack{q \mid j < v}} w_j^{(v)} = \sum_{\substack{q \mid r \mid v \\ r < v}} (-\mu(v/r)) = -\left(\sum_{s \mid (v/q)} \mu(s) - \mu(1)\right) = 1.$$
  - If $q = 1$ (arc $k = 0$): all $j \in \{1, \dots, v-1\}$ cover arc $0$, and
    $$\sum_{j=1}^{v-1} w_j^{(v)} = w_1^{(v)} + (\varphi(v) - 1) + \sum_{\substack{1 < r \mid v \\ r < v}} (-\mu(v/r)) = (1 - \varphi(v) - \mu(v)) + (\varphi(v) - 1) + (1 + \mu(v)) = 1.$$
- **Case 2 ($d = \gcd(k, v) = 1$, primitive arcs):**
  - No $j \ge 2$ with $\gcd(j, v) > 1$ can touch arc $k$ (since $\gcd(j, v) \mid (a v - k j)$ and $|a v - k j| < 2$ would force $a v = k j$, contradicting $\gcd(k, v) = 1$ and $j < v$).
  - For $j = 1$: since $v \le N$, the left endpoint of arc $1$ is $\frac{1 - \delta}{v} \ge \frac{1 - \delta}{N} = \delta$, so $B_1 = (-\delta, \delta)$ is disjoint from every non-origin arc $k \in \{1, \dots, v-1\}$ (up to endpoints of measure zero).
  - For $2 \le j < v$ with $\gcd(j, v) = 1$: $a v - k j = \pm 1$ admits at most two solutions $j_+, j_- \in \{1, \dots, v-1\}$ ($j_+ + j_- = v$, $k j_+ \equiv -1$, $k j_- \equiv +1 \pmod v$). Writing $t = \frac{k}{v} + h$ ($|h| < \frac{\delta}{v}$), $t \in B_{j_+} \implies h > \frac{1/v - \delta}{j_+} > 0$ while $t \in B_{j_-} \implies h < -\frac{1/v - \delta}{j_-} < 0$ (as $\frac{1}{v} > \frac{1}{N+1} = \delta$). Thus $B_{j_+}$ and $B_{j_-}$ are **disjoint** on arc $k$, and since both carry weight $w_j^{(v)} = 1$, $\sum_{j=1}^{v-1} w_j^{(v)} \mathbf{1}_{B_j}(t) = \mathbf{1}_{\bigcup B_j}(t)$ holds a.e. on arc $k$.

Squaring and integrating $\sum w_j^{(v)} \mathbf{1}_{B_j} = \mathbf{1}_{\bigcup B_j}$ over $B_v$ yields $(w^{(v)})^\top \mathbf{p}_v = (w^{(v)})^\top M_v w^{(v)} = \mu(B_v \cap \bigcup_{j<v} B_j)$. $\square$

### Theorem 3B (`$B_1$`-Excised Extension to $v \le n + 1$ on Divisor-Closed Subsets)
Let $V \subset \{1, \dots, n+1\}$ be any **divisor-closed** set of size $|V| = n$ (for example, $V = \{1, \dots, n+1\} \setminus \{p\}$ for any prime $p \in (\frac{n+1}{2}, n]$) with $\delta = \frac{1}{n+1}$. After excising $B_1$, define for every $v \in V \setminus \{1\}$ and $u \in V$ with $1 < u < v$:
$$\tilde{w}_u^{(v)} := \begin{cases} 1 & \gcd(u, v) = 1, \\ -\mu(v/u) & u \mid v, \\ 0 & \text{otherwise.} \end{cases}$$
Then $\sum_{1 < u < v} \tilde{w}_u^{(v)} \mathbf{1}_{B_u^\circ}(t) = \mathbf{1}_{\bigcup_{1 < u < v} B_u^\circ}(t)$ holds a.e. on $B_v^\circ$, giving **exact zero slack** all the way up to $v = n + 1$!

*Proof.* At $v = n + 1$, $B_1$ overlaps arcs $k = 1, n$ of $B_{n+1}$ (breaking unexcised $w_1$), **but** excising $B_1$ removes $B_1$ completely. For every remaining pair $1 < u < v \le n + 1$, we still have $u + v \le n + (n + 1) = 2n + 1 < 2(n + 1)$, so $|a v - k u| < 2 \implies a v - k u \in \{-1, 0, +1\}$. At $v = n + 1$, $\frac{1}{v} - \delta = 0$, so $B_{u_+}$ lies in $h > 0$ and $B_{u_-}$ lies in $h < 0$ — **still strictly disjoint!** Since $V$ is divisor-closed, all proper divisors $1 < d \mid v$ lie in $V$, so Möbius inversion remains exact on every non-primitive arc $q > 1$ (while $q = 1$, i.e. $k = 0$, was excised with $B_1$). $\square$

This analytically explains why `$B_1$`-Excised `Seq-GK` achieves exact `0.988437 < 1` (zero slack!) on `{1..41}\{37}`, defeating PR #92's `Partial1` (`1.0492 > 1`).

---

## 5. KMY Prime-Anatomy Kernel $L_t(u, v)$ vs. Pairwise Covariance Dichotomy (`REPRODUCED` / `HYPOTHESIS`)

Computing Koukoulopoulos–Maynard–Yang's prime-anatomy kernel $L_t(u, v) = \sum_{p \mid \frac{uv}{\gcd(u,v)^2},\, p > t} \frac{1}{p}$ alongside PR #88's exact pairwise covariance $\operatorname{Cov}(B_u, B_v)$ and the small-quotient fraction $|\{(u,v) : \frac{uv}{\gcd(u,v)^2} \le n\}| / \binom{n}{2}$ across all 6 benchmarks (Check 5) reveals a sharp two-regime dichotomy:

| Benchmark | $n$ | mean $L_2$ | mean $L_{\sqrt{n}}$ | $ab \le n$ frac | $\sum \operatorname{Cov}$ | pos / neg | `$B_{v_1}$`-Excised `Seq-GK` |
|---|---:|---:|---:|---:|---:|---:|---:|
| PR #91 `V_hc` | 40 | `0.3139` | `0.0749` | `0.2526` | `+1.20394` | `512 / 229` | **`0.95757 < 1`** |
| PR #92 `V_hc80` | 80 | `0.3209` | `0.0485` | `0.2070` | `+1.97698` | `2238 / 870` | **`0.96420 < 1`** |
| Even-heavy | 35 | `0.3076` | `0.0655` | `0.3647` | `+1.80626` | `400 / 175` | **`0.96273 < 1`** |
| Wills $\{1..40\}$ | 40 | `0.3078` | `0.0737` | `0.2962` | `+1.73502` | `535 / 245` | **`1.00000` (exact)** |
| First 25 Primes | 25 | `0.1042` | `0.0616` | `0.0200` | `+0.04448` | `136 / 140` | **`0.94956 < 1`** |
| High-height 25 Primes | 25 | `0.0019` | `0.0019` | `0.0000` | `-0.00000` | `144 / 156` | `1.04577 > 1` (closed by PR #89/#91) |

**Diagnostic Insight:** For unpruned $B_v$, PR #88's pairwise covariance decays as $O(\frac{1}{ab}) = O(\frac{\gcd(u,v)^2}{uv})$, controlled primarily by the `ab <= n` fraction rather than large-prime $L_t$; meanwhile `mean L_2` and `ab <= n` jointly cleanly separate the **GCD-active regime** (`mean L_2 > 0.30`, `ab <= n > 20%`, `sum Cov > 1`, where `$B_{v_1}$`-Excised `Seq-GK` shines) from the **coprime/sparse regime** (`mean L_2 < 0.11`, `ab <= n < 5%`, `sum Cov < 0.10`, where PR #89/#91 coprime and Poisson $P_5^{\mathrm{skip}}$ engines already apply!).

---

## 6. Honest Independence Ceiling ($\frac{19}{18}$ & $\ln 3$) & Remaining Open Bridge (`HYPOTHESIS` / `OPEN QUESTION`)

### Theorem 4 (Independent-Event Asymptotic Ceiling)
For $n$ independent events of probability $p = \frac{2}{n+1}$ as $n \to \infty$,
$$\lim_{n\to\infty} \text{Seq-DS} = \int_0^1 \!\left(1 - x + \frac{x^2}{2}\right)dx + \int_1^2 \!\left(1 - \frac{2}{3}x + \frac{x^2}{6}\right)dx = \frac{2}{3} + \frac{7}{18} = \frac{19}{18} \approx 1.055556 > 1,$$
$$\lim_{n\to\infty} \text{Seq-CS} = \lim_{n\to\infty} \text{Seq-GK} = \int_0^2 \frac{dx}{1 + x} = \ln 3 \approx 1.098612 > 1.$$

Check 6 confirms this wall directly on **High-Height 25 Primes `[1009..1171]`**: `Exact = 0.862824 < 1 < Seq-GK = 1.045768 <= Seq-DS = 1.048491 <= Seq-CS = 1.084817`. This is completely complementary to PR #89 & PR #91 (which unconditionally certify all pairwise-coprime sets up to $\frac{n-1}{2} C_n \sim \frac{n}{2} e^{n/2}$).

### Remaining Open Bridge (`OPEN QUESTION`)
1. **Height-free 3-runner Gram relaxation:** `$B_{v_1}$`-Excised `Seq-GK` beats `1` on every intermediate-GCD hard-core boss (`V_hc40`, `V_hc80`, `Wills-1p`, `Wills-4p`, `Even-heavy`, `First 25 Primes`), and uses *only* pairwise and triple intersections — **however**, exact computation of $(M_i)_{jk} = \mu(B_{v_i}^\circ \cap B_{v_j}^\circ \cap B_{v_k}^\circ)$ still inspects arcs of $B_{v_i}^\circ$. Finding a height-free closed-form upper bound $M_i^{\mathrm{HF}} \succeq M_i$ (e.g., via reduced-triple $\gcd(v_i, v_j, v_k)$ scaling plus bounded-rank Möbius-like weights on high-GCD neighbors) is the cleanest next step toward a fully height-free all-$n$ theorem for the intermediate-GCD hard core.

---

## 7. Reproducible Verification Log (`REPRODUCED`)

Command:
```bash
python3 -W error research/dec18-hypertrees-b1-excised-gallot-kounias-mobius-and-kmy-lrc/check_hypertrees_b1_excised_gallot_kounias_mobius_and_kmy_lrc.py
```

Verified highlights (100% exact `int`/`Fraction` arithmetic, `48.09s`):
- **Check 1:** Certified honest failure of both Hunter–Worsley 1-trees and greedy Tomescu 2-trees on all `6/6` benchmarks (`V_hc40`: `1.43798 -> 1.37324`; `V_hc80`: `1.43699 -> 1.39560`; `Wills-4p`: `1.24517 -> 1.18559`; `Even-heavy`: `1.24218 -> 1.18705`; `First 25 Primes`: `1.73718 -> 1.62550`; `Wills {1..40}`: `1.28941 -> 1.24001`).
- **Check 2:** Certified unexcised origin-spike failure (`Pure Seq-GK = 1.144349` on `V_hc40`, `1.031388` on `Wills-1p`, `1.492805` on `First 25 Primes`) AND **`B_{v1}`-Excised `Seq-GK < 1`** across all `6/6` hard-core sets (`V_hc40 = 0.957568`, `V_hc80 = 0.964201`, `Wills-1p = 0.988437` zero slack, `Wills-4p = 0.920623`, `Even-heavy = 0.962725`, `First 25 Primes = 0.949555`, `Wills {1..40} = 1.000000`).
- **Check 3:** Verified Theorem 3A closed-form Möbius weights (`w^T p == w^T M w == PR#88 pairwise sum` and total `== Fraction(1)`, zero linear solver!) across **all `300` steps** of Wills $N = 2..25$.
- **Check 4:** Verified Theorem 3B `$B_1$`-Excised Möbius exact zero slack up to $v = n + 1$ on `{1..11}\{7}` (`0.917539`), `{1..21}\{17}` (`0.966315`), `{1..31}\{23}` (`0.971592`), and `{1..41}\{37}` (`0.988437 < 1`).
- **Check 5:** Certified KMY $L_t(u, v)$ vs. PR #88 pairwise covariance separation across all `6/6` benchmarks.
- **Check 6:** Certified exact independent limits `19/18` (`Seq-DS`) and `ln(3)` (`Seq-GK`) and honest boundary on High-Height 25 Primes `[1009..1171]` (`Exact = 0.862824 < 1 < Seq-GK = 1.045768 <= Seq-DS = 1.048491 <= Seq-CS = 1.084817`).
