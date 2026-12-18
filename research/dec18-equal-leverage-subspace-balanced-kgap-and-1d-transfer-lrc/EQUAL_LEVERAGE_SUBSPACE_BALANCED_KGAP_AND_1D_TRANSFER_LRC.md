# Equal-Leverage Scaling for Subspace-Balanced $k$-D GAPs, Constructive 1D Diophantine Transfer, and the Subspace-Splitting Dichotomy

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1A, 1B, 2A, 2B, and 3 (Analytic Proofs):** `HYPOTHESIS` — complete self-contained elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact `Fraction` verification (`python3 -W error`, zero floating-point arithmetic even during Sinkhorn/Barthe weight scaling!) passing all `6/6` checks in `1.36s` alongside all `25/25` existing repository unit tests (`1.369s`).
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973); N. Alon, M. Bucić & J. Davies, *Hadwiger–Nelson problem for typical norms*, `arXiv:2609.36220v1` (Sep 28, 2026, Matrix Integer-Avoidance Theorem 3 & Equal-Leverage Lemma 7); F. Barthe (1998) & J. Forster (2002) radial isotropic position; D. Poliakova, *More (shifted) runners, less loneliness*, `arXiv:2609.23952` (Sep 20, 2026); *Upper Bounds on Covering Minima of Convex Bodies*, `arXiv:2601.15173` (Jan 21, 2026, Reis–Rothvoss subspace splitting); and prior repository milestones (PR #52, PR #78, PR #81, PR #86).
- **Tight-Scale 1D Bridge:** `OPEN QUESTION` — bridging the gap between multi-scale $k$-D embeddings (solved here even with arbitrary shifts) and tightly coupled 1D dense speed sets where small-scale transfer perturbations exceed $\frac{k}{2n} - \frac{1}{n+1}$ (isolated in Check 6).

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners move on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with distinct positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, optional shifts $b = (b_1, \dots, b_n) \in \mathbb{R}^n$ (common start $b = 0$ for standard LRC), and target loneliness gap $\delta = \frac{1}{n+1}$.

Prior GAP results in this repository (PR #52, PR #78 Theorem 4) relied on rectangular grids, coprime-step box geometry, or signed polynomial sieves. Alon, Bucić, and Davies (`arXiv:2609.36220v1`, Sep 28, 2026) proved a **completely polynomial-free** Matrix Integer-Avoidance Theorem via Equal-Leverage Variational Scaling: for full-spark $a_1, \dots, a_n \in \mathbb{R}^k$ and arbitrary shifts $b \in \mathbb{R}^n$, $\sup_{x \in \mathbb{R}^k} \min_i \|a_i^\top x - b_i\| \ge \frac{k}{2n}$.

Here we establish four sharper, self-contained results tailored directly to Lonely Runner:
1. **Constructive Local-Descent Rational Certificate (Theorem 1A):** Any positive rational weight vector $w \in \mathbb{Q}_{>0}^n$ yields a finite-termination greedy integer descent converging to an exact rational witness $x^* \in \mathbb{Q}^k$ with $\|a_j^\top x^* - b_j\| \ge \frac{\lambda_j(w)}{2}$ (zero irrationals, zero global optimization needed).
2. **Strictly Beyond Full Spark via 6-Line Abel Summation (Theorem 1B):** Exact equal leverage $\lambda_i = \frac{k}{n}$ holds under the much weaker **subspace-balance** condition $\max_{\dim U = d} n_U < \frac{d n}{k}$ ($1 \le d < k$) — in 2D allowing up to $\lfloor \frac{n-1}{2} \rfloor$ collinear AP vectors on one line!
3. **Constructive 1D Diophantine Transfer (Theorems 2A–2B):** Explicit 1D rational time formulas transferring $x^* \in \mathbb{Q}^k$ to $t^* \in \mathbb{Q}$ with quadratic scale jump $d_{\max} > \frac{1}{2} n(n+1) Q_{\min}$ at $k = 2$, dropping to a **linear** scale jump $B_r = O(n Q / (k - 2))$ for arbitrary divisibility chains at $k \ge 3$!
4. **Sharp Subspace-Splitting Dichotomy (Theorem 3):** Whenever a 2D set fails subspace balance ($n_U \ge n/2$ on a line $U$), Equal Leverage is provably impossible, **and** the off-line complement $V_{\text{off}} = V \setminus V_U$ automatically has $|V_{\text{off}}| \le \lfloor n/2 \rfloor$ (unconditional mean $< 1$), handing off seamlessly to PR #86's BBMST sequential distortion engine!

---

## 2. Theorems 1A & 1B: Exact Perturbation Descent & Subspace-Balanced Equal Leverage (`HYPOTHESIS`)

### Theorem 1A (Exact Weighted-$L^2$ Perturbation Identity & Finite-Termination Rational Descent)
Let $a_1, \dots, a_n \in \mathbb{Z}^k \setminus \{0\}$ span $\mathbb{R}^k$, let $w \in \mathbb{Q}_{>0}^n$ be any positive rational weights, let $M := \sum_{i=1}^n w_i a_i a_i^\top \in \mathbb{Q}^{k \times k}$, and define the leverage scores $\lambda_i := w_i a_i^\top M^{-1} a_i \in (0, 1]$ ($\sum_{i=1}^n \lambda_i = k$). For any shifts $b \in \mathbb{Q}^n$, define
$$\Phi(x, m) := \sum_{i=1}^{n} w_i \left(a_i^\top x - b_i - \frac{1}{2} - m_i\right)^2 \qquad (x \in \mathbb{R}^k,\; m \in \mathbb{Z}^n).$$
1. *(Exact 6-Line Perturbation Identity)* If $(x, m) \in \mathbb{Q}^k \times \mathbb{Z}^n$ satisfies the normal equation $M x = \sum_{i=1}^n w_i (b_i + \frac{1}{2} + m_i) a_i$, with residuals $r_i := a_i^\top x - b_i - \frac{1}{2} - m_i$, then for every $j \in \{1, \dots, n\}$ and $\sigma \in \{-1, +1\}$, setting $\Delta x := \sigma w_j M^{-1} a_j$ gives
   $$\Phi(x + \Delta x,\, m + \sigma e_j) - \Phi(x, m) = w_j\bigl(1 - \lambda_j - 2 \sigma r_j\bigr).$$
2. *(Finite-Termination Constructive Certificate)* Starting from any $m^{(0)} \in \mathbb{Z}^n$, repeating (i) solve $M x = \sum w_i(b_i + \frac{1}{2} + m_i)a_i$ and (ii) if some $j$ has $|r_j| > \frac{1 - \lambda_j}{2}$, update $m_j \leftarrow m_j + \operatorname{sign}(r_j)$, strictly decreases $\Phi$ at every step and terminates in finitely many steps at an exact rational witness $x^* \in \mathbb{Q}^k$ satisfying
   $$\|a_j^\top x^* - b_j\|_{\mathbb{R}/\mathbb{Z}} \ge \frac{\lambda_j}{2} \qquad \text{for ALL } j \in \{1, \dots, n\}.$$

**Proof.**
1. Expanding $\Phi(x + \Delta x, m + \sigma e_j) - \Phi(x, m)$ yields
   $$\sum_{i=1}^{n} w_i\bigl(2 r_i(a_i^\top \Delta x) + (a_i^\top \Delta x)^2\bigr) - 2 w_j \sigma (r_j + a_j^\top \Delta x) + w_j \sigma^2.$$
   By the normal equation $\sum_{i=1}^n w_i r_i a_i = 0$, the first cross-sum vanishes identically. Moreover $\sum_{i=1}^n w_i (a_i^\top \Delta x)^2 = \Delta x^\top M \Delta x = w_j^2 a_j^\top M^{-1} a_j = w_j \lambda_j$, while $-2 w_j \sigma (a_j^\top \Delta x) = -2 w_j \lambda_j$ and $w_j \sigma^2 = w_j$. Combining gives $w_j(1 - \lambda_j - 2\sigma r_j)$.
2. Whenever $|r_j| > \frac{1 - \lambda_j}{2}$, picking $\sigma = \operatorname{sign}(r_j)$ makes $w_j(1 - \lambda_j - 2|r_j|) < 0$. Re-solving $M x_{\text{next}} = \sum w_i (b_i + \frac{1}{2} + m_i') a_i$ can only decrease $\Phi$ further, so $\Phi$ strictly decreases at every step. Since $\Phi(x + z, m + A z) = \Phi(x, m)$ for all $z \in \mathbb{Z}^k$, reducing $x \bmod \mathbb{Z}^k$ maps every step into a compact sublevel set containing only finitely many equivalence classes of $m \in \mathbb{Z}^n$, guaranteeing finite termination. At termination, $|r_j| \le \frac{1 - \lambda_j}{2} < \frac{1}{2}$ for every $j$, hence $\|a_j^\top x^* - b_j\|_{\mathbb{R}/\mathbb{Z}} = \frac{1}{2} - |r_j| \ge \frac{\lambda_j}{2}$. $\square$

### Theorem 1B (Self-Contained 6-Line Abel-Summation Proof of Subspace-Balanced Equal Leverage)
Let $k \ge 2$ and let $a_1, \dots, a_n \in \mathbb{R}^k \setminus \{0\}$ satisfy the **strict subspace-balance condition**: for every proper linear subspace $U \subsetneq \mathbb{R}^k$ of dimension $d \in \{1, \dots, k - 1\}$,
$$n_U := \bigl|\{i \in [n] : a_i \in U\}\bigr| < \frac{d n}{k}.$$
(In particular, this holds for every full-spark set with $n > k$, and at $k = 2$ it holds iff no line through the origin contains $\ge \frac{n}{2}$ vectors.) Then there exist positive weights $w^* \in \mathbb{R}_{>0}^n$ with exact equal leverage $\lambda_i(w^*) = \frac{k}{n}$ for all $i \in [n]$. Consequently, for every $a_1, \dots, a_n \in \mathbb{Z}^k \setminus \{0\}$ obeying strict subspace balance and every shift vector $b \in \mathbb{R}^n$,
$$\max_{x \in \mathbb{T}^k} \min_{1 \le i \le n} \|a_i^\top x - b_i\|_{\mathbb{R}/\mathbb{Z}} \ge \frac{k}{2n} > \frac{1}{n + 1}.$$

**Proof.** On the hyperplane $H_0 := \{t \in \mathbb{R}^n : \sum_{i=1}^n t_i = 0\}$, consider the smooth convex objective
$$F(t) := \log \det\!\left(\sum_{i=1}^{n} e^{t_i} a_i a_i^\top\right) = \log \det M(t).$$
Note $\frac{\partial F}{\partial t_i} = \operatorname{tr}(M(t)^{-1} e^{t_i} a_i a_i^\top) = \lambda_i(e^t)$, so any critical point of $F$ on $H_0$ satisfies $\lambda_1 = \dots = \lambda_n = \frac{k}{n}$ (since $\sum \lambda_i = k$).

To prove coercivity on $H_0$, fix any $t \in H_0$ and relabel indices so $t_1 \ge t_2 \ge \dots \ge t_n$. Greedily choose a basis $1 = r_1 < r_2 < \dots < r_k$ where $r_s$ is the smallest index with $a_{r_s} \notin \operatorname{span}\{a_{r_1}, \dots, a_{r_{s-1}}\}$. Write $\Delta_p := t_p - t_{p+1} \ge 0$ ($1 \le p \le n - 1$), so $t_i = t_n + \sum_{p=i}^{n-1} \Delta_p$. From $0 = \sum_{i=1}^n t_i = n t_n + \sum_{p=1}^{n-1} p \Delta_p$ we get $k t_n = -\sum_{p=1}^{n-1} \frac{k p}{n} \Delta_p$, and Abel summation gives
$$\sum_{s=1}^{k} t_{r_s} = k t_n + \sum_{p=1}^{n-1} \#\{s : r_s \le p\}\, \Delta_p = \sum_{p=1}^{n-1} \left(\#\{s : r_s \le p\} - \frac{k p}{n}\right) \Delta_p.$$
For each $p \in \{1, \dots, n - 1\}$, let $d := \#\{s : r_s \le p\} \in \{1, \dots, k\}$:
- If $d = k$: $d - \frac{k p}{n} = \frac{k(n - p)}{n} \ge \frac{k}{n} \ge \frac{1}{n}$.
- If $1 \le d \le k - 1$: since $r_{d+1} > p$, all $p$ vectors $a_1, \dots, a_p$ lie in $U_d := \operatorname{span}\{a_{r_1}, \dots, a_{r_d}\}$ ($\dim U_d = d$). Strict subspace balance gives $p \le n_{U_d} < \frac{d n}{k} \implies d n - k p \ge 1 \implies d - \frac{k p}{n} \ge \frac{1}{n}$.

Hence every coefficient of $\Delta_p \ge 0$ is at least $\frac{1}{n}$, yielding
$$\sum_{s=1}^{k} t_{r_s} \ge \frac{1}{n} \sum_{p=1}^{n-1} \Delta_p = \frac{t_1 - t_n}{n} \ge \frac{\|t\|_\infty}{n}.$$
Let $c_{\min} > 0$ be the minimum nonzero $|\det(A_S)|$ over all bases $S \subset [n]$ ($c_{\min} \ge 1$ for $a_i \in \mathbb{Z}^k$). By Cauchy–Binet,
$$F(t) \ge \log\!\left(e^{\sum_{s=1}^k t_{r_s}} \det(A_{\{r_1, \dots, r_k\}})^2\right) \ge \log(c_{\min}^2) + \frac{\|t\|_\infty}{n} \longrightarrow +\infty \quad \text{as } \|t\|_\infty \to \infty.$$
Thus $F$ attains a global minimum $t^* \in H_0$ with equal leverage $\lambda_i(e^{t^*}) = \frac{k}{n}$, and Theorem 1A (applied to rational approximations arbitrarily close to $e^{t^*}$ on the compact torus $\mathbb{T}^k$) yields $\max_{x \in \mathbb{T}^k} \min_i \|a_i^\top x - b_i\| \ge \frac{k}{2n}$. $\square$

---

## 3. Theorems 2A & 2B: Constructive 1D Lonely Runner Transfer (`HYPOTHESIS`)

### Theorem 2A (2D Coprime Two-Scale Transfer — Zero Box / Coprime-Step Assumptions)
Let $a_1, \dots, a_n \in \mathbb{Z}^2 \setminus \{0\}$ satisfy strict 2D subspace balance ($\max_{\text{line } U} n_U < \frac{n}{2}$), and let $d = (d_1, d_2) \in \mathbb{Z}_{>0}^2$ with $\gcd(d_1, d_2) = 1$, $d_{\max} := \max(d_1, d_2)$, and $Q_{\min} := \max_{1 \le i \le n} |a_{i, \min}|$ (where $\min$ indexes the smaller of $d_1, d_2$). Let $v_i := a_{i,1} d_1 + a_{i,2} d_2$. If
$$d_{\max} > \frac{1}{2}\, n(n + 1)\, Q_{\min},$$
then for **every** shift vector $b \in \mathbb{R}^n$ (in particular common start $b = 0$), taking $x^* \in \mathbb{T}^2$ from Theorem 1B and choosing $m^* \in \{0, \dots, d_{\max} - 1\}$ minimizing $\|d_{\min} \frac{x_{\max}^* + m}{d_{\max}} - x_{\min}^*\|$ gives an explicit 1D time $t^* := \frac{x_{\max}^* + m^*}{d_{\max}}$ satisfying
$$\min_{1 \le i \le n} \|v_i t^* - b_i\|_{\mathbb{R}/\mathbb{Z}} \ge \frac{1}{n} - \frac{Q_{\min}}{2 d_{\max}} > \frac{1}{n + 1}.$$

**Proof.** WLOG assume $d_2 = d_{\max} \ge d_1$. For $t_m = \frac{x_2^* + m}{d_2}$, we have $d_2 t_m \equiv x_2^* \pmod 1$ identically, while as $m$ runs over $\{0, \dots, d_2 - 1\}$, $d_1 t_m = \frac{d_1 x_2^*}{d_2} + \frac{d_1 m}{d_2} \pmod 1$ traverses $d_2$ equally spaced points of step $\frac{1}{d_2}$ (since $\gcd(d_1, d_2) = 1$). Picking the closest $m^*$ achieves $\|d_1 t_{m^*} - x_1^*\| \le \frac{1}{2 d_2}$, and the triangle inequality yields $\|v_i t_{m^*} - b_i\| \ge \|a_i^\top x^* - b_i\| - |a_{i,1}|\,\|d_1 t_{m^*} - x_1^*\| \ge \frac{1}{n} - \frac{Q_{\min}}{2 d_2} > \frac{1}{n+1}$. $\square$

### Theorem 2B ($k \ge 3$ Divisibility-Chain Linear-Scale Transfer)
Let $k \ge 3$, let $a_1, \dots, a_n \in \mathbb{Z}^k \setminus \{0\}$ satisfy strict subspace balance (Theorem 1B), and let $d_1 \mid d_2 \mid \dots \mid d_k$ be any divisibility chain of positive integers with step ratios $B_r := d_{r+1} / d_r \ge 2$ ($1 \le r \le k - 1$). Put $v_i := \sum_{r=1}^k a_{i, r} d_r$. If
$$\max_{1 \le i \le n} \sum_{r=1}^{k-1} \frac{|a_{i, r}|}{2 B_r} < \frac{k}{2n} - \frac{1}{n + 1} = \frac{(k - 2)n + k}{2n(n + 1)}$$
(requiring only a **linear** scale jump $B_r > \frac{n + 1}{k - 2} \max_i \sum_{r=1}^{k-1} |a_{i, r}|$!), then for **every** shift vector $b \in \mathbb{R}^n$, inductively choosing $m_{k-1}, \dots, m_1$ in $t^* := \frac{x_k^*}{d_k} + \sum_{r=1}^{k-1} \frac{m_r}{d_{r+1}}$ guarantees $\|d_k t^* - x_k^*\| = 0$, $\|d_r t^* - x_r^*\| \le \frac{1}{2 B_r}$ ($1 \le r \le k - 1$), and full shifted LRC $\min_i \|v_i t^* - b_i\| > \frac{1}{n + 1}$.

**Proof.** Multiplying $t^*$ by $d_s$ makes every term $\frac{d_s m_r}{d_{r+1}}$ with $r < s$ an integer (since $d_{r+1} \mid d_s$). Thus $d_k t^* \equiv x_k^* \pmod 1$ identically; and descending from $s = k - 1$ to $1$, after $m_{k-1}, \dots, m_{s+1}$ are fixed, the choice of $m_s \in \{0, \dots, B_s - 1\}$ shifts $d_s t^*$ by $\frac{m_s}{B_s} \pmod 1$, achieving $\|d_s t^* - x_s^*\| \le \frac{1}{2 B_s}$. The triangle inequality finishes the proof. $\square$

---

## 4. Theorem 3: Sharp Subspace-Splitting Dichotomy (`HYPOTHESIS`)

**Theorem 3.** For any $n$ nonzero vectors $a_1, \dots, a_n \in \mathbb{Z}^2 \setminus \{0\}$ spanning $\mathbb{R}^2$, let $m := \max_{\text{line } U} |\{i \in [n] : a_i \in U\}|$:
1. *(Subspace-Balanced Regime, $m < \frac{n}{2}$)* Exact equal leverage $\lambda_i = \frac{2}{n}$ exists unconditionally (Theorem 1B), giving $\max_{x \in \mathbb{T}^2} \min_i \|a_i^\top x - b_i\| \ge \frac{1}{n} > \frac{1}{n+1}$.
2. *(Line-Concentrated Regime, $m \ge \frac{n}{2}$)* For **every** positive weight vector $w \in \mathbb{R}_{>0}^n$, the line $U$ obeys the trace bound $\sum_{a_i \in U} \lambda_i(w) \le \dim U = 1$, forcing $\min_{a_i \in U} \lambda_i(w) \le \frac{1}{m} \le \frac{2}{n}$ (strictly $< \frac{2}{n+1}$ whenever $m > \frac{n+1}{2}$), so Equal Leverage cannot beat $\frac{1}{n+1}$. Simultaneously, splitting $V = V_U \sqcup V_{\text{off}}$ isolates a 1D common-direction core $V_U$ of size $m \ge \frac{n}{2}$, leaving $|V_{\text{off}}| = n - m \le \lfloor \frac{n}{2} \rfloor$ off-line runners whose unconditional mean $\frac{2|V_{\text{off}}|}{n+1} \le \frac{n}{n+1} < 1$ is immediately eligible for PR #86's degree-1 BBMST conditioning!

**Proof.** Part 1 is Theorem 1B. For Part 2, let $P_U$ be the orthogonal projection onto the 1D subspace $M^{-1/2} U$. Because $M^{-1/2} (\sum_{a_i \in U} w_i a_i a_i^\top) M^{-1/2} \preceq I_2$ and has rank $1$ supported on $M^{-1/2} U$, its trace satisfies $\sum_{a_i \in U} \lambda_i(w) \le \operatorname{tr}(P_U) = 1$, so $\min_{a_i \in U} \lambda_i(w) \le \frac{1}{m}$. The off-line cardinality bound $|V_{\text{off}}| = n - m \le \lfloor \frac{n}{2} \rfloor$ is immediate. $\square$

---

## 5. Reproduced 100% Pure-`Fraction` Certificates (`REPRODUCED`)

Running `python3 -W error research/dec18-equal-leverage-subspace-balanced-kgap-and-1d-transfer-lrc/check_equal_leverage_subspace_balanced_kgap_and_1d_transfer_lrc.py` certifies all `6/6` checks in **`1.36s`** with **zero floating-point arithmetic anywhere** (even during weight discovery!), alongside `25/25` repo unit tests (`1.369s`):

| Check | Instance | Pure-`Fraction` Scaling / Descent | Certified Gap vs. Full LRC $\frac{1}{n+1}$ |
|---|---|---|---|
| **Check 1** (Thm 1A) | Shifted 2D full-spark ($n = 15$, nonzero $b_i$) | `6` scaling iters, `11` descent steps (exact identity on all 11!) | `min(lam)/2 = 0.065459`, actual `0.076253 > 1/16 = 0.062500` |
| **Check 2A** (Thm 1B) | **2D Non-Full-Spark** ($n = 30$, `10` collinear AP!) | `28` scaling iters, `42` descent steps | `min(lam)/2 = 0.033261`, actual `0.053206 > 1/31 = 0.032258` |
| **Check 2B** (Thm 1B) | **3D Non-Full-Spark** ($n = 36$, `10` line + `20` plane) | `25` scaling iters, `89` descent steps | `min(lam)/2 = 0.041178`, actual `0.053774 > 1/37 = 0.027027` |
| **Check 2C** (Thm 1B) | **4D Subspace-Balanced** ($n = 40$) | `6` scaling iters, `0` descent steps | `min(lam)/2 = 0.049515`, actual `0.169699 > 1/41 = 0.024390` |
| **Check 3** (Thm 2A) | 2D Non-Full-Spark 1D Transfer ($n = 30$, $d=(17, 5003)$) | Unshifted & arbitrary shifts | 1D `min_dist = 0.053493` (unshifted) & `0.079489` (shifted) `> 1/31` |
| **Check 4A** (Thm 2B) | 3D Linear-Scale Chain ($n = 40$, $B = 1200$) | `err_ub = 0.00792 < surplus 0.01311` | 1D `min_dist = 0.062214 > 1/41 = 0.024390` |
| **Check 4B** (Thm 2B) | 4D Non-Constant Chain ($n = 50$, $B=(850, 900, 950)$) | `err_ub = 0.01534 < surplus 0.02039` | 1D `min_dist = 0.162163 > 1/51 = 0.019608` |
| **Check 5** (Thm 3) | Sharp 2D Dichotomy ($n = 20$): $m=9$ vs $m=12$ | $m=9$: EL `0.0488 > 1/21`; $m=12$: `sum_U = 0.8995 <= 1` | BBMST Handoff (`V_U -> V_off`, $|V_{\text{off}}|=8$): `E = 0.76617 < 1`, `g(V) >= 0.01588 > 0`! |

---

## 6. Honest Exact Boundaries (`OPEN QUESTION`, Check 6)

1. **$k = 1$ Collapse (Poliakova Litmus Check, Check 6A):** In 1D ($k = 1$), $\sum_{i=1}^n \lambda_i = 1 \implies \min_i \lambda_i \le \frac{1}{n}$, recovering only $\frac{1}{2n}$ — fully consistent with Poliakova's Shift-Invariance Barrier (`arXiv:2609.23952`) because Theorem 1 holds for arbitrary shifts $b \in \mathbb{R}^n$.
2. **Small-Scale 2D Transfer Limit (Check 6B):** When $d = (1, 10)$ on a 2D set with $Q_{\min} = 10$ ($n = 30$), the 1D transfer error $\frac{Q_{\min}}{2 d_2} = 0.500$ overwhelms the 2D surplus $\frac{1}{30 \cdot 31} \approx 0.00108$. Genuinely 1D tightly coupled dense speed sets remain governed by common-start ($s_i = 0$) 1D tools (PR #81 Prime-Ceiling + PR #86 BBMST Sequential Distortion).

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-equal-leverage-subspace-balanced-kgap-and-1d-transfer-lrc/check_equal_leverage_subspace_balanced_kgap_and_1d_transfer_lrc.py
python3 -m unittest discover -s tests
```
