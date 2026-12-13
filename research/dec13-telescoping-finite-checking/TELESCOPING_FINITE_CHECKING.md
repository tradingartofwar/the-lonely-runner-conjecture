# A Dolph–Chebyshev telescoping Fourier proof of an $N^{\frac{3}{2} N + o(N \log N)}$ finite-checking bound for the Lonely Runner Conjecture

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1–7, Lemmas 1–4, Proposition 3, and Corollaries 5.1–5.2 below.  
- **Finite rational / pure-integer verifications (`REPRODUCED` / `OBSERVED`):** All exact checks in [`check_telescoping_finite_checking.py`](check_telescoping_finite_checking.py).  
- **Literature snapshot:** Checked December 13, 2026; no claim of priority or resolution of the general Lonely Runner Conjecture is made.

Run the complete pure-integer / exact rational verifier from the repository root (Python 3.10+, standard library only, zero uncertified floats):

```bash
python3 -W error research/dec13-telescoping-finite-checking/check_telescoping_finite_checking.py
```

---

## 1. Overview and literature comparison

Let $N \ge 4$ be the total number of runners and $k = N - 1$ be the number of nonzero real relative speeds $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$. Write
$$H(d) := \sup_{t > 0} \min_{1 \le i \le k} \|t d_i\|,$$
where $\|x\| = \min_{m \in \mathbb{Z}} |x - m|$. The Lonely Runner Conjecture $\mathrm{LRC}(N)$ asserts that $H(d) \ge \frac{1}{N}$ whenever $d_1, \dots, d_k$ are pairwise distinct positive reals.

A **finite-checking theorem** bounds the speeds of any primitive minimal counterexample $d \in \mathbb{Z}_{>0}^{N-1}$ (assuming $\mathrm{LRC}(m)$ holds for all $2 \le m \le N - 1$):

| Result | Method | Scope | Bound on primitive minimal counterexample ($N$ runners, $k = N - 1$) |
| --- | --- | --- | --- |
| Tao (2018, `arXiv:1701.02048`) | Fourier / pigeonhole | All $N$ | $\max_j d_j \le N^{O(N^2)}$ |
| Malikiosis, Santos & Schymura (2025, `arXiv:2411.06903v2`, *FMS*) | Zonotopal projections | All $N$ | $\sum_j d_j < \binom{N}{2}^{N - 2} \sim (N^2 / 2)^{N - 2} = N^{2N - O(N)}$ |
| Allikvere (Sept 2026, `arXiv:2609.02604v2`, Remark 3.9) | Projected cube + Minkowski's 2nd theorem | All $N$ | $\sum_j d_j < \frac{N!(N-1)!}{2^{N-1}} \sim \left(\frac{N^2}{2 e^2}\right)^N = N^{2N - O(N)}$ |
| Allikvere (Sept 2026, `arXiv:2609.02604v2`, Theorem 3.8) | Projected ellipsoid + KZ-flag minimization | Conditional on $\min_i \frac{c_{i+1}}{c_i} > \frac{4}{3}$ (holds for $N \le 26$, fails for $N \ge 27$) | Very sharp for $N \le 26$ (e.g., $A_{14} \approx 2.06 \times 10^{14}$ at $N = 15$) |
| **This note (Theorem 5, proof candidate)** | **Elementary Fourier (Leave-One-Out + Dolph–Chebyshev + Coalescing + Hadamard)** | **All $N \ge 4$; holds for BOTH minimal counterexamples AND tight clocks ($H(d) = 1/N$)** | **$\max_j d_j < (N-1)\!\left(\frac{\bar{z}_N + \frac{1}{2}\ln(2\bar{z}_N) + \frac{2\pi\ln(N-1)}{N-2}}{2\pi}\, N\sqrt{N-2}\right)^{N-2} = N^{\frac{3}{2} N + O(N\log\log N)}$** |

Key properties of the proof candidate below:

1. **Zero geometry of numbers:** Uses no zonotopes, no lattice reduction, and no Minkowski theorems — only a 5-line Fourier average inequality (Theorem 1), 5 lines of Chebyshev polynomial algebra (Lemma 1), a 3-line calculus bound (Lemma 2), a 12-line rational coalescing lemma (Lemma 4), Hadamard's determinant inequality, and the exact telescoping factorial identity
   $$\prod_{r=0}^{N-3} \frac{1}{\frac{1}{r+2} - \frac{1}{N}} \;=\; (N - 1)\, N^{N - 2}.$$
2. **Asymptotic exponent reduction ($2N \to \frac{3}{2} N$):** Breaks the $N^{2N}$ asymptotic barrier of Malikiosis–Santos–Schymura and Allikvere's Remark 3.9 by a full $N^{\frac{1}{2} N - o(N \log N)}$ factor.
3. **Certified universal crossovers:**
   - Strictly smaller than Malikiosis–Santos–Schymura's $\binom{N}{2}^{N-2}$ for **every $N \ge 7$** (pure-integer certified Dolph–Chebyshev for $7 \le N \le 20$, one-line Jensen-Master formula certified for $15 \le N \le 55$ plus analytical tail for all $N \ge 50$).
   - Strictly smaller than Allikvere's Remark 3.9 general bound $N!(N-1)!/2^{N-1}$ for **every $N \ge 1859$** ($1859 \le N \le 2700$ certified individually plus analytical tail for all $N \ge 2700$).
   - Note explicitly where Allikvere's Theorem 3.8 is stronger: for $N \le 26$ (where $\min_i c_{i+1}/c_i > 4/3$ holds), Allikvere's KZ-flag bound produces much smaller finite-$N$ constants (critical for $N = 14, 15$ computations). We verify in exact rational arithmetic that the hypothesis $\min_i c_{i+1}/c_i > 4/3$ holds at $n = 25$ ($N = 26$: $1.333531\ldots > 4/3$) and fails at $n = 26$ ($N = 27$: $1.318834\ldots < 4/3$).
4. **Tight instances and rationality:** Because Theorem 1 produces **strict** openings ($> 1/N$), Theorem 5 bounds **every** real clock with $H(d) \le 1/N$ (both minimal counterexamples and tight instances), and automatically proves that every such real clock is a real scalar multiple of a primitive integer vector satisfying the same bound.
5. **Companion parity & modular theorems (Section 6):** Keeping odd-weight relations inside the $J_1(u) = 1 + \cos(2\pi u)$ leave-one-out inequality gives an **Exact Relation Parity Balance Inequality** (Theorem 6) and a **Discrete Leave-One-Out Modular Theorem** (Theorem 7) forcing odd-weight $\{-1, 0, +1\}$ congruences on $\mathbb{Z}_{2N-1}$ for every $N \ge 5$ and on $\mathbb{Z}_{2N}$ for every $N \ge 4$.

---

## 2. Theorem 1 — The Five-Line Leave-One-Out Kernel Engine

Let $N \ge 3$, $k = N - 1$, $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$, and $\mathbb{E}_t[f(t)] := \lim_{T \to \infty} \frac{1}{T} \int_0^T f(t)\,dt$.

### Statement

Let $J(u) = \sum_{|n| \le M} c_n e^{2\pi i n u}$ be a $1$-periodic trigonometric polynomial of degree at most $M \ge 1$ such that:
1. $J(u) \ge 0$ for all $u \in \mathbb{R}$;
2. $c_n \ge 0$ for all $|n| \le M$, with $c_0 = 1$.

For $\delta \in (0, 1/2)$, define $\eta(J, \delta) := \sup_{\|u\| \ge \delta} J(u)$. Suppose there exists $y = (y_1, \dots, y_k) \in \mathbb{R}^k$ such that:
- $\min_{1 \le i \le k} \|y_i\| \ge \frac{1}{N} + \delta$,
- $k \cdot \eta(J, \delta) < 1$, and
- every integer vector $m \in [-M, M]^k$ with $m \cdot d = 0$ satisfies $m \cdot y \in \mathbb{Z}$.

Then there exists $t > 0$ with strict clearance $\min_{1 \le i \le k} \|t d_i\| > \frac{1}{N}$.

### Proof

Suppose for contradiction that $\min_{1 \le i \le k} \|t d_i\| \le \frac{1}{N}$ for all $t \in \mathbb{R}$ (note $\|{-t d_i}\| = \|t d_i\|$ and $\|0\| = 0$). Set
$$W(x) = \prod_{i=1}^k J(x_i - y_i), \qquad W_{\setminus j}(x) = \prod_{i \ne j} J(x_i - y_i) \quad (1 \le j \le k).$$
For every $t \in \mathbb{R}$, pick $\ell = \ell(t)$ with $\|t d_\ell\| \le \frac{1}{N}$. By the triangle inequality on $\mathbb{R}/\mathbb{Z}$, $\|t d_\ell - y_\ell\| \ge \|y_\ell\| - \|t d_\ell\| \ge \delta$, so $J(t d_\ell - y_\ell) \le \eta(J, \delta)$. Since every $W_{\setminus j} \ge 0$,
$$W(t d) = J(t d_\ell - y_\ell) W_{\setminus \ell}(t d) \;\le\; \eta(J, \delta) \sum_{j=1}^k W_{\setminus j}(t d) \qquad (\forall\, t \in \mathbb{R}).$$
Expanding $W(td)$ and applying $\mathbb{E}_t[e^{2\pi i \omega t}] = \mathbf{1}_{\omega = 0}$, every surviving frequency $m \in [-M, M]^k$ has $m \cdot d = 0$, hence $m \cdot y \in \mathbb{Z}$ and $e^{-2\pi i m \cdot y} = 1$:
$$\mathbb{E}_t[W(t d)] = \sum_{\substack{m \in [-M, M]^k \\ m \cdot d = 0}} \prod_{i=1}^k c_{m_i} \;\ge\; c_0^k = 1.$$
For each $j \in \{1, \dots, k\}$, the frequencies of $W_{\setminus j}$ are $\{m \in [-M, M]^k : m_j = 0\}$ with the identical nonnegative coefficients (since $c_0 = 1$), so $\mathbb{E}_t[W_{\setminus j}(t d)] \le \mathbb{E}_t[W(t d)]$. Averaging the pointwise bound over $t$ gives
$$\mathbb{E}_t[W(t d)] \;\le\; \eta(J, \delta) \sum_{j=1}^k \mathbb{E}_t[W_{\setminus j}(t d)] \;\le\; k \cdot \eta(J, \delta)\, \mathbb{E}_t[W(t d)].$$
Dividing by $\mathbb{E}_t[W(t d)] \ge 1$ gives $1 \le k \cdot \eta(J, \delta) < 1$, a contradiction. $\square$

---

## 3. The Dolph–Chebyshev Kernel

For $\delta \in (0, 1/2)$ and integer $M \ge 1$, set $x_0 := \frac{1}{\cos(\pi \delta)} > 1$ and define the squared Dolph–Chebyshev kernel
$$P_M(u) := T_M(x_0 \cos(\pi u))^2, \qquad C_0(M, \delta) := \int_0^1 P_M(u)\,du, \qquad J_M^{\mathrm{Ch}}(u) := \frac{P_M(u)}{C_0(M, \delta)},$$
where $T_M$ is the $M$-th Chebyshev polynomial of the first kind ($T_M(\cos\theta) = \cos(M\theta)$ and $T_M(\cosh\beta) = \cosh(M\beta)$).

### Lemma 1 (Nonnegative Fourier coefficients and $1$-periodicity)

For every integer $M \ge 1$ and every real $x_0 \ge 1$:
1. $T_M(x_0 \cos\theta) = \sum_{|n| \le M} \alpha_n e^{i n \theta}$ satisfies $\alpha_n \ge 0$ for all $|n| \le M$, with $\alpha_n = 0$ whenever $n \not\equiv M \pmod 2$.
2. Consequently, $J_M^{\mathrm{Ch}}(u)$ is a $1$-periodic trigonometric polynomial of degree at most $M$ satisfying $J_M^{\mathrm{Ch}}(u) \ge 0$, all Fourier coefficients $c_m \ge 0$, $c_0 = 1$, and
   $$\eta(J_M^{\mathrm{Ch}}, \delta) \;\le\; \frac{1}{C_0(M, \delta)}.$$

### Proof

1. For every integer $n \ge 1$, multiplying by $2\sin\theta$ and telescoping gives the identity
   $$\frac{\sin(n\theta)}{\sin\theta} = \sum_{\substack{0 \le j \le n-1 \\ j \equiv n-1 \pmod 2}} \varepsilon_j \cos(j\theta), \qquad \varepsilon_0 = 1,\;\; \varepsilon_j = 2\ (j \ge 1).$$
   Since $T_n'(\cos\theta) = \frac{n \sin(n\theta)}{\sin\theta}$ and $T_j(\cos\theta) = \cos(j\theta)$, this is the polynomial identity
   $$T_n'(x) = n \sum_{\substack{0 \le j \le n-1 \\ j \equiv n-1 \pmod 2}} \varepsilon_j T_j(x)$$
   with strictly positive coefficients $n \varepsilon_j > 0$. By immediate induction on $k \ge 0$, every derivative $T_M^{(k)}(x)$ is a nonnegative linear combination of $\{T_j(x) : 0 \le j \le M - k\}$, so $T_M^{(k)}(\cos\theta)$ has all nonnegative Fourier coefficients in $e^{i n \theta}$. Since $\cos^k\theta = 2^{-k}(e^{i\theta} + e^{-i\theta})^k$ also has all nonnegative Fourier coefficients and $x_0 - 1 \ge 0$, the exact finite Taylor expansion at $x_0 = 1$,
   $$T_M(x_0 \cos\theta) = \sum_{k=0}^M \frac{(x_0 - 1)^k}{k!}\, T_M^{(k)}(\cos\theta)\, \cos^k\theta,$$
   is a nonnegative sum of products of trigonometric polynomials with nonnegative Fourier coefficients, proving $\alpha_n \ge 0$ for all $|n| \le M$. Moreover, $T_M(-x) = (-1)^M T_M(x)$ gives $T_M(x_0 \cos(\theta + \pi)) = (-1)^M T_M(x_0 \cos\theta)$, so $\alpha_n = 0$ unless $n \equiv M \pmod 2$.
2. Squaring $T_M(x_0 \cos(\pi u)) = \sum_{|n| \le M} \alpha_n e^{i \pi n u}$ gives
   $$P_M(u) = \sum_{|n_1|, |n_2| \le M} \alpha_{n_1} \alpha_{n_2} e^{i \pi (n_1 + n_2) u}.$$
   Since every nonzero term has $n_1 \equiv n_2 \equiv M \pmod 2$, $n_1 + n_2 = 2 m$ is even with $|m| \le M$, so $P_M(u) = \sum_{|m| \le M} C_m e^{2\pi i m u}$ is $1$-periodic of degree at most $M$, with $C_m = \sum_{n_1 + n_2 = 2m} \alpha_{n_1}\alpha_{n_2} \ge 0$ and $C_0 = \sum_n \alpha_n^2 = \int_0^1 P_M(u)\,du > 0$. Finally, whenever $\|u\| \ge \delta$, $|\cos(\pi u)| \le \cos(\pi\delta) = 1/x_0$, so $|x_0 \cos(\pi u)| \le 1$, hence $P_M(u) = T_M(x_0 \cos(\pi u))^2 \le 1$, giving $\eta(J_M^{\mathrm{Ch}}, \delta) \le 1 / C_0(M, \delta)$. $\square$

*(Remark: For $M = 1$ and $\delta_0 = \frac{1}{2} - \frac{1}{N}$, $x_0 = \frac{1}{\sin(\pi/N)}$ and $J_1^{\mathrm{Ch}}(u) = 1 + \cos(2\pi u) = 2\cos^2(\pi u)$, recovering the $r = 1$ cosine-power kernel as the $M = 1$ case.)*

### Lemma 2 (Lower bound on the hyperbolic phase)

For every $\delta \in (0, 1/2)$ and every $u \in [0, \delta]$,
$$\operatorname{arccosh}\!\left(\frac{\cos(\pi u)}{\cos(\pi \delta)}\right) \;\ge\; \pi \sqrt{\delta^2 - u^2}.$$

### Proof

Define $g(u) := \frac{\cos(\pi u)}{\cosh(\pi \sqrt{\delta^2 - u^2})}$ on $[0, \delta]$. For $u \in (0, \delta)$, using $\tan(\pi u) > \pi u$ (for $\pi u \in (0, \pi/2)$) and $\tanh(x) < x$ (for all $x > 0$),
$$(\ln g(u))' = -\pi \tan(\pi u) + \pi u \frac{\tanh\!\left(\pi \sqrt{\delta^2 - u^2}\right)}{\sqrt{\delta^2 - u^2}} \;<\; -\pi^2 u + \pi^2 u \;=\; 0.$$
Thus $g$ is strictly decreasing on $[0, \delta]$, so $g(u) \ge g(\delta) = \cos(\pi\delta)$ for all $u \in [0, \delta]$, which rearranges to $\frac{\cos(\pi u)}{\cos(\pi\delta)} \ge \cosh(\pi \sqrt{\delta^2 - u^2})$. $\square$

### Proposition 3 (Closed-form Dolph–Chebyshev degree bound)

For every integer $k \ge 3$ and every $\delta \in (0, 1/2)$, set $y := \frac{2 e k}{\delta}$ and
$$M_{\mathrm{Ch}}(k, \delta) \;:=\; \left\lceil \frac{\ln y + \frac{1}{2} \ln(2 \ln y)}{2 \pi \delta} \right\rceil.$$
Then $C_0(M_{\mathrm{Ch}}(k, \delta), \delta) > k$, and therefore $k \cdot \eta(J_{M_{\mathrm{Ch}}(k, \delta)}^{\mathrm{Ch}}, \delta) < 1$.

### Proof

Let $M = M_{\mathrm{Ch}}(k, \delta)$ and $x := 2 \pi M \delta$. Since $k \ge 3$ and $\delta < 1/2$, we have $y > 12 e > e^3$, so $z := \ln y > 3$ and $x \ge x_0 := z + \frac{1}{2}\ln(2z) > 3 > 1$. Set $\tau := \sqrt{\frac{\delta}{2 \pi M}} = \frac{\delta}{\sqrt{x}} \in (0, \delta)$. On $u \in [0, \tau]$, Lemma 2 gives $T_M(\frac{\cos(\pi u)}{\cos(\pi \delta)}) \ge \cosh(M \pi \sqrt{\delta^2 - u^2}) > \frac{1}{2} \exp(M \pi \sqrt{\delta^2 - \tau^2})$. Using the elementary inequality $\sqrt{\delta^2 - \tau^2} \ge \delta - \frac{\tau^2}{\delta}$ (valid for all $0 \le \tau \le \delta$, since squaring yields $\tau^4/\delta^2 \le \tau^2$), we get $2 \pi M \sqrt{\delta^2 - \tau^2} \ge 2 \pi M \delta - 2 \pi M \frac{\tau^2}{\delta} = x - 1$, and hence
$$C_0(M, \delta) = 2 \int_0^{1/2} P_M(u)\,du \;>\; 2 \int_0^\tau \frac{1}{4} e^{2\pi M \sqrt{\delta^2 - \tau^2}}\,du \;\ge\; \frac{\tau}{2 e} e^x \;=\; \frac{\delta}{2 e} \frac{e^x}{\sqrt{x}}.$$
Because $t \mapsto e^t / \sqrt{t}$ is strictly increasing on $t \ge 1/2$ and $x \ge x_0 > 3$:
$$\frac{e^x}{\sqrt{x}} \;\ge\; \frac{e^{x_0}}{\sqrt{x_0}} \;=\; y \sqrt{\frac{2 z}{z + \frac{1}{2}\ln(2z)}} \;>\; y \;=\; \frac{2 e k}{\delta},$$
where the strict inequality holds because $\frac{1}{2}\ln(2z) < z \iff 2z < e^{2z}$ (true for all $z > 0$). Multiplying by $\frac{\delta}{2e}$ yields $C_0(M, \delta) > k$. $\square$

---

## 4. Lemma 4 — Elementary Coalescing Lemma

*(Prior related statements: Yi–Gill–Bu `arXiv:2610.40694v2` Lemma 11.2 on subtori, and Giri–Kravitz `arXiv:2603.24784` Lemma 3.3 / Allikvere `arXiv:2609.02604v2` Lemma 3.3 on separated points of rational subspaces. The self-contained 12-line rational-collision proof below makes our theorem independent of external lemmas.)*

### Statement

Let $k \ge 2$ and let $U \subseteq \mathbb{R}^k$ be a rational subspace of codimension $s$ ($0 \le s \le k - 1$) containing at least one nowhere-zero real vector $d \in U \cap (\mathbb{R} \setminus \{0\})^k$. Then $U$ contains an integer vector $w \in U \cap (\mathbb{Z} \setminus \{0\})^k$ whose absolute values $\{|w_1|, \dots, |w_k|\}$ take at most $s + 1$ distinct positive values.

### Proof

Since $U$ is defined over $\mathbb{Q}$ and no coordinate hyperplane $\{x_i = 0\}$ contains $U$ (as $d \in U$ has all $d_i \ne 0$), the finite union of proper $\mathbb{Q}$-subspaces $\bigcup_{i=1}^k (U \cap \mathbb{Q}^k \cap \{x_i = 0\})$ cannot cover $U \cap \mathbb{Q}^k$; thus $U \cap (\mathbb{Q} \setminus \{0\})^k$ is nonempty. Choose $w \in U \cap (\mathbb{Q} \setminus \{0\})^k$ minimizing the number $p$ of distinct positive values $0 < \alpha_1 < \dots < \alpha_p$ in $\{|w_1|, \dots, |w_k|\}$.

Suppose for contradiction that $p \ge s + 2$. Partition $\{1, \dots, k\}$ into $E_t := \{i : |w_i| = \alpha_t\}$ ($1 \le t \le p$), let $\sigma_i := \operatorname{sgn}(w_i) \in \{-1, +1\}$, and set
$$V_w := \{x \in U : \sigma_i x_i = \sigma_j x_j \text{ for all } 1 \le t \le p \text{ and all } i, j \in E_t\}.$$
Enforcing equality of $\sigma_i x_i$ across each $E_t$ imposes $\sum_{t=1}^p (|E_t| - 1) = k - p$ linear equations on $U$, so $\dim(V_w) \ge (k - s) - (k - p) = p - s \ge 2$. Since $w \in V_w \cap \mathbb{Q}^k$, pick $z \in V_w \cap \mathbb{Q}^k$ linearly independent of $w$. Let $\beta_t \in \mathbb{Q}$ be the common value of $\sigma_i z_i$ on $E_t$, and set $q_t := \beta_t / \alpha_t \in \mathbb{Q}$. Because $z$ is not a multiple of $w$, $q_{t_{\min}} := \min_t q_t < \max_t q_t =: q_{t_{\max}}$ for some $t_{\min} \ne t_{\max}$.

- **Case 1 ($t_{\max} < t_{\min}$, so $\alpha_{t_{\max}} < \alpha_{t_{\min}}$):** Set $z^* := z - q_{t_{\min}} w \in V_w \cap \mathbb{Q}^k$, so on $E_t$, $\sigma_i z^*_i = \alpha_t r_t$ with $r_t := q_t - q_{t_{\min}} \ge 0$, $r_{t_{\min}} = 0$, and $r_{t_{\max}} > 0$. Setting $\tau_* := \frac{\alpha_{t_{\min}} - \alpha_{t_{\max}}}{\alpha_{t_{\max}} r_{t_{\max}}} \in \mathbb{Q}_{>0}$ and $w' := w + \tau_* z^* \in V_w \cap \mathbb{Q}^k$, every coordinate satisfies $\sigma_i w'_i = \alpha_t (1 + \tau_* r_t) \ge \alpha_t > 0$ (hence no coordinate vanishes), while $E_{t_{\max}}$ and $E_{t_{\min}}$ both attain absolute value $\alpha_{t_{\min}}$, reducing the number of distinct absolute values to at most $p - 1$ — contradiction.
- **Case 2 ($t_{\min} < t_{\max}$, so $\alpha_{t_{\min}} < \alpha_{t_{\max}}$):** Symmetrically set $z^* := q_{t_{\max}} w - z$ (so $r_t := q_{t_{\max}} - q_t \ge 0$, $r_{t_{\max}} = 0$, $r_{t_{\min}} > 0$) and $\tau_* := \frac{\alpha_{t_{\max}} - \alpha_{t_{\min}}}{\alpha_{t_{\min}} r_{t_{\min}}} \in \mathbb{Q}_{>0}$; then $w' = w + \tau_* z^*$ is nowhere-zero and merges $E_{t_{\min}}$ and $E_{t_{\max}}$ — contradiction.

Hence $p \le s + 1$. Clearing denominators gives the desired integer vector $w \in U \cap (\mathbb{Z} \setminus \{0\})^k$. $\square$

---

## 5. Theorem 5 — Telescoping Dolph–Chebyshev Finite-Checking Theorem

### Statement

Let $N \ge 4$ and $k = N - 1$. Assume $\mathrm{LRC}(m)$ holds for all runner counts $2 \le m \le N - 1$. Let $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$ be any real relative-speed vector with **no strict opening** at $1/N$, i.e., $H(d) \le \frac{1}{N}$ (this includes both any minimal counterexample and any tight instance). For each $r \in \{0, 1, \dots, N - 3\}$, define
$$\delta_r := \frac{1}{r + 2} - \frac{1}{N} = \frac{N - r - 2}{N(r + 2)},$$
and let $M_r \ge 1$ be any integer satisfying $C_0(M_r, \delta_r) > N - 1$ (in particular, $M_r = M_{\mathrm{Ch}}(N - 1, \delta_r)$ from Proposition 3).

Then:
1. **(Full-rank short relation basis & automatic rationality):** $d$ satisfies $N - 2$ linearly independent integer relations $m^{(1)}, \dots, m^{(N-2)} \in \mathbb{Z}^k$ with $\|m^{(r+1)}\|_\infty \le M_r$ for $r = 0, \dots, N - 3$. In particular, $d$ is a real scalar multiple of a primitive integer vector $d^{\mathrm{prim}} \in (\mathbb{Z} \setminus \{0\})^k$.
2. **(Product bound):** Every primitive integer representative $d \in (\mathbb{Z} \setminus \{0\})^k$ ($\gcd(d_1, \dots, d_k) = 1$) satisfies
   $$\max_{1 \le j \le N - 1} |d_j| \;\le\; (N - 2)^{\frac{N - 2}{2}} \prod_{r=0}^{N-3} M_r.$$
3. **(Closed-form Jensen-Master bound):** With $\bar{z}_N := \ln(2 e N (N - 1)) + \frac{\ln(N - 1)}{N - 2}$,
   $$\max_{1 \le j \le N - 1} |d_j| \;<\; B_{\mathrm{Jensen}}(N) \;:=\; (N - 1) \left(\frac{\bar{z}_N + \frac{1}{2} \ln(2 \bar{z}_N) + \frac{2\pi \ln(N - 1)}{N - 2}}{2 \pi}\, N \sqrt{N - 2}\right)^{N - 2} \;=\; N^{\frac{3}{2} N + O(N \log\log N)}.$$

### Proof

1. **Inductive construction of $m^{(1)}, \dots, m^{(N-2)}$:** Suppose for some $r \in \{0, \dots, N - 3\}$ we have constructed linearly independent integer relations $m^{(1)}, \dots, m^{(r)} \in \mathbb{Z}^k$ orthogonal to $d$ (empty for $r = 0$). Let $U_r := \{x \in \mathbb{R}^k : m^{(a)} \cdot x = 0 \text{ for } 1 \le a \le r\}$, a rational subspace of codimension $r$ containing the nowhere-zero vector $d$. By Lemma 4, there exists $w \in U_r \cap (\mathbb{Z} \setminus \{0\})^k$ whose absolute values take $q \le r + 1$ distinct positive integer values $u_1 < \dots < u_q$. Since $1 \le q \le r + 1 \le N - 2$, we have $2 \le q + 1 \le N - 1$, so by hypothesis $\mathrm{LRC}(q + 1)$ yields $\tau > 0$ with $\min_{1 \le j \le q} \|\tau u_j\| \ge \frac{1}{q + 1} \ge \frac{1}{r + 2}$. Set $y := \tau w \in U_r$; then $\min_{1 \le i \le k} \|y_i\| = \min_j \|\tau u_j\| \ge \frac{1}{r + 2} = \frac{1}{N} + \delta_r$, and every $m \in \operatorname{span}_{\mathbb{R}}(m^{(1)}, \dots, m^{(r)})$ satisfies $m \cdot y = 0 \in \mathbb{Z}$.

   If every integer relation $m \in [-M_r, M_r]^k$ with $m \cdot d = 0$ belonged to $\operatorname{span}_{\mathbb{R}}(m^{(1)}, \dots, m^{(r)})$, then Lemma 1 ($k \cdot \eta(J_{M_r}^{\mathrm{Ch}}, \delta_r) \le (N - 1)/C_0(M_r, \delta_r) < 1$) and Theorem 1 would produce $t > 0$ with $\min_i \|t d_i\| > \frac{1}{N}$, contradicting $H(d) \le \frac{1}{N}$. Thus there exists $m^{(r+1)} \in [-M_r, M_r]^k \setminus \operatorname{span}_{\mathbb{R}}(m^{(1)}, \dots, m^{(r)})$ with $m^{(r+1)} \cdot d = 0$.

2. **Cofactor vector and Hadamard bound:** Let $R \in \mathbb{Z}^{(k-1) \times k}$ be the rank-$(k - 1)$ matrix with rows $m^{(1)}, \dots, m^{(k-1)}$, and define the integer cofactor vector $v_j := (-1)^{j - 1} \det(R_{\setminus j})$ ($1 \le j \le k$). Since $\operatorname{rank}(R) = k - 1$, $v \ne 0$, and by Laplace expansion $R v = 0$. Because $\dim(\ker R) = 1$ and $R d = 0$, $v = \lambda d$ for some $\lambda \in \mathbb{R} \setminus \{0\}$, proving rationality. If $d \in (\mathbb{Z} \setminus \{0\})^k$ is primitive, then $\lambda \in \mathbb{Z} \setminus \{0\}$, so $|d_j| \le |v_j| = |\det(R_{\setminus j})|$. Applying Hadamard's inequality to the rows of the $(k - 1) \times (k - 1)$ matrix $R_{\setminus j}$ (each entry in $[-M_r, M_r]$ gives Euclidean row norm $\le \sqrt{k - 1}\, M_r = \sqrt{N - 2}\, M_r$) yields
   $$|d_j| \;\le\; \prod_{r=0}^{N-3} \left(\sqrt{N - 2}\, M_r\right) \;=\; (N - 2)^{\frac{N - 2}{2}} \prod_{r=0}^{N-3} M_r.$$

3. **Exact telescoping factorial identity and Jensen-Master closure:** Take $M_r = M_{\mathrm{Ch}}(N - 1, \delta_r)$ from Proposition 3, writing $z_r := \ln\!\left(\frac{2 e (N - 1)}{\delta_r}\right)$. Using $\lceil x \rceil < x + 1$,
   $$M_r \;<\; \frac{z_r + \frac{1}{2}\ln(2 z_r) + 2\pi \delta_r}{2\pi \delta_r}.$$
   The product of reciprocals telescopes identically:
   $$\prod_{r=0}^{N-3} \frac{1}{\delta_r} \;=\; \prod_{r=0}^{N-3} \frac{N(r + 2)}{N - r - 2} \;=\; N^{N - 2} \frac{2 \cdot 3 \cdots (N - 1)}{(N - 2) \cdot (N - 3) \cdots 1} \;=\; (N - 1)\, N^{N - 2}.$$
   For the numerator product, AM–GM on $N - 2$ positive factors followed by Jensen's inequality for the concave function $z \mapsto \frac{1}{2}\ln(2 z)$ gives
   $$\left(\prod_{r=0}^{N-3} \left(z_r + \frac{1}{2}\ln(2 z_r) + 2\pi \delta_r\right)\right)^{\frac{1}{N - 2}} \;\le\; \bar{z}_N + \frac{1}{2}\ln(2 \bar{z}_N) + \frac{2\pi}{N - 2} \sum_{r=0}^{N-3} \delta_r,$$
   where by the same telescoping identity,
   $$\bar{z}_N := \frac{1}{N - 2} \sum_{r=0}^{N-3} z_r = \ln(2 e (N - 1)) + \frac{\ln((N - 1) N^{N - 2})}{N - 2} = \ln(2 e N (N - 1)) + \frac{\ln(N - 1)}{N - 2},$$
   and $\sum_{r=0}^{N-3} \delta_r = \sum_{j=2}^{N-1} \frac{1}{j} - \frac{N - 2}{N} < \sum_{j=2}^{N-1} \frac{1}{j} < \int_1^{N-1} \frac{dx}{x} = \ln(N - 1)$. Substituting into part (2) gives $B_{\mathrm{Jensen}}(N)$. $\square$

### Corollary 5.1 (Comparison with Malikiosis–Santos–Schymura for all $N \ge 7$)

For **every $N \ge 7$**, the Dolph–Chebyshev bound of Theorem 5 is strictly smaller than Malikiosis–Santos–Schymura's $\binom{N}{2}^{N - 2}$:
- For $7 \le N \le 20$: certified directly via exact big-integer comparison $(N - 2)^{N - 2} (\prod_r M_r)^2 < \binom{N}{2}^{2(N - 2)}$ using pure-integer outward-rounded right-endpoint Riemann lower bounds on $C_0(M_r, \delta_r)$ (and even the full speed-sum bound $(N - 1)\max_j |d_j| < \binom{N}{2}^{N - 2}$ holds for $12 \le N \le 20$).
- For $15 \le N \le 55$: certified directly via pure-integer outward-rounded enclosures of $\ln B_{\mathrm{Jensen}}(N) < (N - 2)\ln \binom{N}{2}$.
- For **all $N \ge 50$**: $(N - 1)^{1/(N - 2)} \le 49^{1/48} < 1.1$, $\bar{z}_N < 2\ln N + 2$, $\frac{1}{2}\ln(2\bar{z}_N) < \ln N$, and $\frac{2\pi\ln(N - 1)}{N - 2} < 1$, so taking $(N - 2)$-th roots reduces $B_{\mathrm{Jensen}}(N) < \binom{N}{2}^{N - 2}$ to $3.3(\ln N + 1) < \pi \sqrt{N - 1}$, which holds at $N = 50$ (pure-integer certified) and for all $N \ge 50$ because $\frac{d}{dx}(\pi\sqrt{x - 1} - 3.3(\ln x + 1)) = \frac{\pi}{2\sqrt{x-1}} - \frac{3.3}{x} > 0$ for all $x \ge 5$.

### Corollary 5.2 (Comparison with Allikvere Remark 3.9 for all $N \ge 1859$)

For **every $N \ge 1859$**, $B_{\mathrm{Jensen}}(N) < \frac{N!(N - 1)!}{2^{N - 1}}$:
- For $1859 \le N \le 2700$: certified directly for every integer $N$ by pure-integer outward-rounded arithmetic.
- For **all $N \ge 2700$**: Stirling's lower bound $N! > \sqrt{2\pi N}(N/e)^N$ gives $\frac{N!(N - 1)!}{2^{N - 1}} > \frac{\pi N^4}{e^4} \left(\frac{N^2}{2 e^2}\right)^{N - 2}$. Since $N - 1 < \frac{\pi N^4}{e^4}$ for all $N \ge 4$ and, for $N \ge 2700$, $\bar{z}_N + \frac{1}{2}\ln(2\bar{z}_N) + \frac{2\pi\ln(N - 1)}{N - 2} < 2.5 \ln N + 2$ (using $4\ln N + 3.4 < \sqrt{N}$, certified at $N = 2700$), the $(N - 2)$-th root ratio is bounded by $\frac{(2.5 \ln N + 2) e^2}{\pi \sqrt{N}} < 1$ (certified at $N = 2700$ and strictly decreasing for all $N \ge 140$).

---

## 6. Companion Results — Exact Relation Parity Balance & Discrete Leave-One-Out

### Theorem 6 (Exact Relation Parity Balance Inequality)

Let $k = N - 1 \ge 2$, $d \in (\mathbb{R} \setminus \{0\})^k$, suppose $H(d) \le \lambda \in (0, 1/2)$, and set $\eta := 2 \sin^2(\pi \lambda)$. Writing $w(m) := \|m\|_1 = |\{i : m_i \ne 0\}|$ for $m \in \{-1, 0, 1\}^k$, we have the exact inequality
$$\sum_{\substack{m \in \{-1, 0, 1\}^k,\, m \cdot d = 0 \\ w(m)\text{ even}}} \big(1 - (k - w(m))\eta\big) 2^{-w(m)} \;\le\; \sum_{\substack{m \in \{-1, 0, 1\}^k,\, m \cdot d = 0 \\ w(m)\text{ odd}}} \big(1 - (k - w(m))\eta\big) 2^{-w(m)}.$$
In particular, defining the even and odd $\{-1, 0, 1\}$-relation energies $E_{\mathrm{even}}(d) := \sum_{m \cdot d = 0,\, w\text{ even}} 2^{-w(m)} \ge 1$ and $E_{\mathrm{odd}}(d) := \sum_{m \cdot d = 0,\, w\text{ odd}} 2^{-w(m)} \ge 0$,
$$(1 - k \eta)\, E_{\mathrm{even}}(d) \;\le\; E_{\mathrm{odd}}(d), \qquad H(d) \;\ge\; \frac{1}{\pi} \arcsin\!\left(\sqrt{\frac{\max(0,\, E_{\mathrm{even}}(d) - E_{\mathrm{odd}}(d))}{2(N - 1)\, E_{\mathrm{even}}(d)}}\right).$$

### Proof

Apply the pointwise leave-one-out bound $W(t d) \le \eta \sum_{j=1}^k W_{\setminus j}(t d)$ with $J_1(u) = 1 + \cos(2\pi u) = \frac{1}{2} e^{-2\pi i u} + 1 + \frac{1}{2} e^{2\pi i u}$ at $y = (1/2, \dots, 1/2)$ (so $\sup_{\|u\| \ge 1/2 - \lambda} J_1(u) = 2\sin^2(\pi\lambda) = \eta$). In the ergodic average $\mathbb{E}_t[\cdot]$, each $m \in \{-1, 0, 1\}^k$ with $m \cdot d = 0$ has phase $e^{-2\pi i m \cdot y} = (-1)^{\sum m_i} = (-1)^{w(m)}$ and appears in $\mathbb{E}_t[W(t d)]$ with coefficient $(-1)^{w(m)} 2^{-w(m)}$, while appearing in precisely $k - w(m)$ of the leave-one-out averages $\mathbb{E}_t[W_{\setminus j}(t d)]$ (those $j$ with $m_j = 0$). Separating even and odd $w(m)$ yields the exact balance inequality; using $1 - (k - w)\eta \ge 1 - k\eta$ on the left and $1 - (k - w)\eta \le 1$ on the right gives $(1 - k\eta) E_{\mathrm{even}}(d) \le E_{\mathrm{odd}}(d)$, and rearranging for $\lambda$ gives the lower bound on $H(d)$. $\square$

*(Interpretation: For $N \ge 19$ and $H(d) \le 1/N$, $1 - k\eta = 1 - 2(N-1)\sin^2(\pi/N) = 1 - O(1/N)$, forcing $E_{\mathrm{odd}}(d) \ge (1 - O(1/N)) E_{\mathrm{even}}(d)$ — i.e., even- and odd-weight $\{-1,0,1\}$ relation energies must balance to $O(1/N)$ relative accuracy.)*

### Theorem 7 (Discrete Leave-One-Out Modular Theorem on $\mathbb{Z}_D$)

Let $N \ge 4$, $k = N - 1$, $D \ge 2$ be an integer modulus, $r_D := \lceil D / N \rceil - 1$, and $\eta_D := 2 \sin^2(\pi r_D / D)$. If an integer vector $d \in \mathbb{Z}^k$ has **no** modular witness $a \in \mathbb{Z}_D$ with $\min_{1 \le i \le k} \|a d_i / D\| \ge \frac{1}{N}$, then the exact parity balance inequality of Theorem 6 holds with $m \cdot d = 0$ replaced by $m \cdot d \equiv 0 \pmod D$ and $\eta$ replaced by $\eta_D$.

In particular, for **$D = 2 N - 1$ (every $N \ge 5$)** and for **$D = 2 N$ (every $N \ge 4$)**, we have $r_D = 1$ and $k \cdot \eta_D = 2(N - 1)\sin^2(\pi / D) < 1$, so any integer tuple $d \in \mathbb{Z}^{N-1}$ failing to achieve clearance $\ge 1/N$ on $\mathbb{Z}_D$ must satisfy a nonzero **odd-weight $\{-1, 0, +1\}$ congruence** $\sum_{i=1}^{N-1} m_i d_i \equiv 0 \pmod D$, with
$$E_{\mathrm{odd}}^{(D)}(d) \;\ge\; \left(1 - 2(N - 1)\sin^2\!\left(\frac{\pi}{D}\right)\right) E_{\mathrm{even}}^{(D)}(d).$$

### Proof

Replace $\mathbb{E}_t[\cdot]$ by the discrete average $\frac{1}{D} \sum_{a=0}^{D-1} f(a / D)$ in Theorem 6. Failing $\min_i \|a d_i / D\| \ge 1/N$ at every $a \in \mathbb{Z}_D$ forces some $i$ to satisfy $\|a d_i / D\| \le r_D / D$, hence $J_1(a d_i / D - 1/2) \le 2\sin^2(\pi r_D / D) = \eta_D$. Discrete orthogonality $\frac{1}{D}\sum_{a=0}^{D-1} e^{2\pi i (m \cdot d) a / D} = \mathbf{1}_{m \cdot d \equiv 0 \pmod D}$ reproduces the exact balance inequality modulo $D$. For $D = 2N - 1$ ($N \ge 5$) and $D = 2N$ ($N \ge 4$), $\lceil D / N \rceil = 2$ gives $r_D = 1$; $2(N-1)\sin^2(\pi/(2N-1)) < 1$ is certified for $N = 5$ by pure-integer arithmetic and holds for all $N \ge 6$ via $2(N-1)\sin^2(\pi/(2N-1)) < \frac{2\pi^2(N-1)}{(2N-1)^2} \le \frac{10\pi^2}{121} < 1$, while for $D = 2N$ at $N = 4$, $6\sin^2(\pi/8) < 1$ is certified directly. $\square$

---

## 7. Certified summary tables (`check_telescoping_finite_checking.py`)

All values below are reproduced from `python3 -W error research/dec13-telescoping-finite-checking/check_telescoping_finite_checking.py` (exact `Fraction` and pure-integer $10^{18}$-scaled outward-rounded enclosures):

### Table A — Exact big-integer certified Dolph–Chebyshev bound vs. MSS ($N = 6 \dots 20$)

| $N$ | $\log_{10} \binom{N}{2}^{N-2}$ (MSS) | $\log_{10}$ Dolph–Chebyshev (certified) | Improvement $\log_{10}(\mathrm{MSS}/\mathrm{Cheb})$ |
| ---: | ---: | ---: | ---: |
| $6$ | $4.70$ | $4.75$ | $-0.05$ |
| **$7$** | **$6.61$** | **$6.47$** | **$+0.15$** |
| $8$ | $8.68$ | $8.44$ | $+0.24$ |
| $10$ | $13.23$ | $12.67$ | $+0.55$ |
| $12$ | $18.20$ | $17.14$ | $+1.06$ |
| $14$ | $23.51$ | $21.83$ | $+1.67$ |
| $15$ | $26.28$ | $24.39$ | $+1.89$ |
| $18$ | $34.96$ | $32.11$ | $+2.84$ |
| $20$ | $41.02$ | $37.20$ | $+3.82$ |

### Table B — One-line Jensen-Master bound vs. MSS and Allikvere Remark 3.9 ($N = 50 \dots 2700$)

| $N$ | $\log_{10} \binom{N}{2}^{N-2}$ (MSS) | $\log_{10} \frac{N!(N-1)!}{2^{N-1}}$ (Allikvere Rem. 3.9) | $\log_{10} B_{\mathrm{Jensen}}(N)$ (ours, certified upper) |
| ---: | ---: | ---: | ---: |
| $50$ | $148.23$ | $112.52$ | $136.31$ |
| $100$ | $362.07$ | $284.14$ | $325.78$ |
| $200$ | $851.17$ | $687.59$ | $754.66$ |
| $500$ | $2537.83$ | $2115.26$ | $2218.95$ |
| $1000$ | $5687.14$ | $4831.48$ | $4931.94$ |
| **$1859$** | **$11582.66$** | **$9981.96$** | **$9981.79$** |
| $2000$ | $12589.02$ | $10865.98$ | $10841.61$ |
| $2700$ | $17703.03$ | $15372.49$ | $15204.29$ |

### Remaining open boundary (`OPEN`)

1. **Tight clocks vs. counterexamples:** Theorem 5 bounds **both** tight instances ($H = 1/N$) and minimal counterexamples ($H < 1/N$) simultaneously; distinguishing boundary contact from strict failure inside the high-rank short-relation regime remains open.
2. **Can the exponent $3/2$ be pushed further?** Notice that $\prod_{r=0}^{N-3} \delta_r^{-1} = (N-1) N^{N-2}$ contributes $N^N$, while Hadamard's inequality contributes $(N-2)^{(N-2)/2} = N^{\frac{1}{2} N}$. In the lattice-flag framework (`arXiv:2609.02604v2`), extending Allikvere's KZ-flag minimization past $N = 26$ (where $\min_i c_{i+1}/c_i < 4/3$) to all $N$ via block-KZ inequalities is an interesting parallel problem, while breaking below $N^{\frac{3}{2} N}$ in the Fourier framework would require replacing row-wise Hadamard bounds with joint orthogonality or sharper $\ell_2$ relation norms.
