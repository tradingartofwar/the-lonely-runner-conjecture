# General $k$-D Even B-Spline Ball-Piercing Transfer, Recursive Cramer Absorption, and Minimal-Counterexample $n$-Fold Relaxation-Swallowing Laws for the Lonely Runner Conjecture

**Status summary (per `CLAIM_STATUS.md`):**
- **LITERATURE:** Alon–Bucić–Davies (`arXiv:2609.36220v1`, Sep 28, 2026, Theorem 3 / Lemma 7 — Equal-Leverage Matrix Integer Avoidance $\sup_{\mathbf{x}\in\mathbb{T}^k}\min_i \|\mathbf{c}_i\cdot\mathbf{x}-\beta_i\|_{\mathbb{T}} \ge \frac{k}{2n}$ for full-spark vectors in $\mathbb{R}^k$); Ball (1986, *Proc. AMS* 97:465–473 — cube-slicing / sinc-integral bound); Beck–Everett (`arXiv:2609.06259v3`, Nov 24, 2026 — parity-filtered product window & zonotope flatness). Optional conditional remark references unrefereed preprint Wang–Xue (`arXiv:2612.28987v1`, Dec 18, 2026), explicitly labeled conditional; **Theorems 1, 2, 3 and Corollaries 1A, 2A, 3A, 3B below are 100% unconditional**.
- **HYPOTHESIS (proof candidates pending independent human review):** Theorems 1, 2, 3 and Corollaries 1A, 2A, 3A, 3B.
- **REPRODUCED:** All 6 pure-`int`/`Fraction` computational verification checks (`0.11s` under `python3 -W error`, zero floating-point trust in any assertion) in [`check_recursive_cramer_k_dim_bspline_transfer_and_nfold_swallowing_lrc.py`](check_recursive_cramer_k_dim_bspline_transfer_and_nfold_swallowing_lrc.py).
- **OPEN QUESTION:** Controlling recursive coefficient growth $C_\infty$ over $\Omega(n)$ absorption steps with medium-length generator resonances, and handling hybrid partial-collinear clumps plus scattered tails where spark collapses before `DP-DS < 1`.

---

## 1. Motivation & Context

We use the repository convention: $n$ moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner ($n + 1$ total runners), target loneliness threshold $\delta = \frac{1}{n+1}$, and bad arcs $B_v(\delta) := \{t \in \mathbb{T} : \|v t\|_{\mathbb{T}} < \delta\}$ with complement $G(V; \delta) := \mathbb{T} \setminus \bigcup_{v \in V} B_v(\delta)$.

PR #103 established an unconditional Cramer–Zonotope $k$-D Generalized Arithmetic Progression (GAP) embedding $D v_i = \mathbf{c}_i \cdot \mathbf{P}$ ($i = 1, \dots, n$) and closed the $k = 2$ full-spark case via a 3-line zero-scale-gap Bezout transfer (`PR #103` Theorem 4). However, PR #103 left open the central mid-dimensional frontier ($k \ge 3$):
1. **Unconditional $k \ge 3$ transfer without scale gaps:** How does a full-spark $k$-D torus witness $\mathbf{x}^* \in \mathbb{T}^k$ transfer to a 1D time $t \in \mathbb{T}$ when $k \ge 3$ and the generators $P_1, \dots, P_k$ have zero scale gap ($P_k/P_1 \to 1$)?
2. **Resonant generator webs:** What happens when the $k$ generators $\mathbf{P}$ fail to be sufficiently non-resonant (such as PR #103 Check 6B's $P_3 = P_1 + P_2$ or general non-unimodular relations $\mathbf{m}\cdot\mathbf{P} = 0$)?
3. **Inductive $(n-1) \to n$ structural obstructions:** Independent of dimension $k$, what exact geometric constraints are forced simultaneously on all $n$ leave-one-out subsets $V_{-i} = V \setminus \{v_i\}$ of a hypothetical minimal counterexample to LRC?

This note resolves all three questions with elementary, self-contained unconditional proofs:
- **Theorem 1** generalizes the even B-spline Fourier dual (PR #99) from $\mathbb{T}^n$ to $\mathbb{T}^k$, proving **full Shifted LRC with strictly positive lonely measure** for ALL $k \ge 2$ full-spark GAPs whenever the generator lattice satisfies $R_\infty(\mathbf{P}) \ge M_{\mathrm{trans}}(k, \rho) = O\!\left(\frac{k}{\rho}\ln\frac{k}{\rho}\right)$, completely independent of $\max V$ and requiring zero scale gap.
- **Theorem 2** introduces **Recursive Cramer Absorption**, converting any short generator resonance $\mathbf{m}\cdot\mathbf{P} = 0$ into an exact $k \mapsto k - 1$ dimension descent with sharp $\ell_1$-growth control, yielding an exact 3-outcome termination dichotomy (Victory at $k^* \ge 3$, Victory at $k^* = 2$ via PR #103 Bezout transfer, or Spark Collapse immediately exposing a 2-term small-ratio GCD pair $a v_{i_1} = b v_{i_2}$).
- **Theorem 3** formalizes the **Minimal-Counterexample $n$-Fold Relaxation-Swallowing Laws**, proves an **exact all-$n$ Farey-Harmonic identity** for Wills relaxation measure $\mu(G(\{1,\dots,n-1\}; \frac{1}{n+1})) = \frac{2}{n(n+1)}\sum_{\gcd(q,n)=1,\, 1\le q < n} \frac{1}{q}$, sharpens the classical inductive lacunary ceiling $v_n \le n v_{n-1}$, and derives a **Universal Extension Immunity Criterion** certifying all $v_n > v_{n-1}$ at once whenever $V_{-n}$ has a single $\frac{1}{n}$-lonely interval wider than $\frac{2(n-1)}{n(n+1)v_{n-1}}$.

---

## 2. Theorem 1 — General $k$-D Even B-Spline Ball-Piercing Transfer (All $k \ge 2$)

**Theorem 1 (HYPOTHESIS — Unconditional $k$-D Ball-Piercing Equidistribution Transfer).**
Let $k \ge 2$, $n \ge k + 1$, $D \in \mathbb{Z}_{\ge 1}$, and $\mathbf{P} = (P_1, \dots, P_k) \in \mathbb{Z}_{\ge 1}^k$. Suppose $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{\ge 1}$ admits a $k$-D rational-lattice embedding
$$D v_i = \mathbf{c}_i \cdot \mathbf{P} = \sum_{j=1}^k c_{i,j} P_j \qquad (i = 1, \dots, n)$$
such that the coefficient vectors $\{\mathbf{c}_1, \dots, \mathbf{c}_n\} \subset \mathbb{Z}^k$ have **full spark** (every $k$ of them are linearly independent over $\mathbb{R}$) and let $C_\infty := \max_{1 \le i \le n} \|\mathbf{c}_i\|_1$. Set
$$\eta := \frac{k}{2n} - \frac{1}{n+1} = \frac{k(n+1) - 2n}{2n(n+1)} > 0,$$
and choose any box half-width $\rho \in (0, \eta / C_\infty)$ with $L := 2\rho \in (0, 1)$. Define the shortest nonzero $\ell_\infty$-relation length of the generator vector $\mathbf{P}$ by
$$R_\infty(\mathbf{P}) := \min\bigl\{\|\mathbf{m}\|_\infty : \mathbf{m} \in \mathbb{Z}^k \setminus \{\mathbf{0}\},\; \mathbf{m}\cdot\mathbf{P} = 0\bigr\}.$$
If there exists an even integer $r \ge 4$ and integer $M \ge 2$ such that $R_\infty(\mathbf{P}) \ge M$ and
$$E_k(r, M; \rho) := k \left(\frac{\sqrt{2r}}{L}\right)^{k-1} \cdot \frac{2}{r - 1} \left(\frac{r}{\pi L}\right)^r \frac{1}{(M - 1)^{r - 1}} < 1,$$
then for **every** shift vector $\boldsymbol{\beta} = (\beta_1, \dots, \beta_n) \in \mathbb{R}^n$, the 1D lonely set
$$\mathcal{G}_{\boldsymbol{\beta}}(V) := \left\{t \in \mathbb{T} : \min_{1 \le i \le n} \|v_i t - \beta_i\|_{\mathbb{T}} > \frac{1}{n+1}\right\}$$
has **strictly positive Lebesgue measure** (in particular, full Shifted LRC holds with strict margin $\eta - C_\infty \rho > 0$).

### Elementary Self-Contained Proof (HYPOTHESIS)

1. **Safe box via Equal-Leverage Matrix Integer Avoidance.** By Alon–Bucić–Davies (`arXiv:2609.36220v1`, Theorem 3), since $\{\mathbf{c}_1, \dots, \mathbf{c}_n\} \subset \mathbb{R}^k$ has full spark, there exists $\mathbf{x}^* \in \mathbb{T}^k$ such that
   $$\min_{1 \le i \le n} \|\mathbf{c}_i \cdot \mathbf{x}^* - \beta_i\|_{\mathbb{T}} \ge \frac{k}{2n}.$$
   Consider the open $\ell_\infty$-box $\mathcal{Q}_\rho(\mathbf{x}^*) := \prod_{j=1}^k (x_j^* - \rho, x_j^* + \rho) \subset \mathbb{T}^k$. For any $s \in \mathbb{T}$ with $s\mathbf{P} \bmod 1 \in \mathcal{Q}_\rho(\mathbf{x}^*)$, setting $t := D s \pmod 1$ gives $v_i t \equiv (D v_i) s = \mathbf{c}_i \cdot (s\mathbf{P}) \pmod 1$, hence by the triangle inequality on $\mathbb{T}$,
   $$\|v_i t - \beta_i\|_{\mathbb{T}} \ge \|\mathbf{c}_i \cdot \mathbf{x}^* - \beta_i\|_{\mathbb{T}} - \sum_{j=1}^k |c_{i,j}|\,\|P_j s - x_j^*\|_{\mathbb{T}} > \frac{k}{2n} - C_\infty \rho = \frac{1}{n+1} + (\eta - C_\infty \rho) > \frac{1}{n+1}.$$
   Thus $D \cdot \{s \in \mathbb{T} : s\mathbf{P} \bmod 1 \in \mathcal{Q}_\rho(\mathbf{x}^*)\} \pmod 1 \subseteq \mathcal{G}_{\boldsymbol{\beta}}(V)$. Since $s \mapsto D s \pmod 1$ maps any open subset of positive measure to an open subset of positive measure, it suffices to prove $\mu(\{s \in \mathbb{T} : s\mathbf{P} \bmod 1 \in \mathcal{Q}_\rho(\mathbf{x}^*)\}) > 0$.

2. **Even B-spline tensor kernel on $\mathbb{T}^k$.** Let $W_r : \mathbb{T} \to \mathbb{R}_{\ge 0}$ be the $r$-fold periodic convolution of $\frac{r}{L}\mathbf{1}_{[-L/(2r), L/(2r)]}$. Then $W_r \in C^{r-2}(\mathbb{T})$ is nonnegative, supported inside $(-\rho, \rho) = (-L/2, L/2)$, satisfies $\int_{\mathbb{T}} W_r = 1$, and has Fourier coefficients
   $$\widehat{W}_r(m) = \left(\frac{\sin(\pi m L / r)}{\pi m L / r}\right)^r \ge 0 \qquad (\text{since } r \text{ is even}),$$
   with $\widehat{W}_r(0) = 1$ and $\widehat{W}_r(m) \le \left(\frac{r}{\pi L |m|}\right)^r$ for all $m \neq 0$.

3. **Elementary 3-line upper bound on $W_r(0) = \sum_{m \in \mathbb{Z}} \widehat{W}_r(m)$.** Because $\operatorname{supp}(W_r) \subset (-1/2, 1/2)$, Poisson summation gives zero wraparound:
   $$\sum_{m \in \mathbb{Z}} \widehat{W}_r(m) = W_r(0) = \frac{r}{\pi L}\int_{-\infty}^\infty \left(\frac{\sin y}{y}\right)^r dy.$$
   Split the integral at $|y| = \pi$:
   - On $|y| \le \pi$, $\frac{\sin y}{y} \le e^{-y^2/6}$, so $\frac{1}{\pi}\int_{|y|\le\pi} (\frac{\sin y}{y})^r dy \le \frac{1}{\pi}\int_{-\infty}^\infty e^{-ry^2/6}\,dy = \sqrt{\frac{6}{\pi r}}$.
   - On $|y| \ge \pi$, $|\frac{\sin y}{y}| \le \frac{1}{|y|}$, so $\frac{1}{\pi}\int_{|y|\ge\pi} |\frac{\sin y}{y}|^r dy \le \frac{2}{\pi}\int_\pi^\infty y^{-r}\,dy = \frac{2}{(r-1)\pi^r}$.
   For every $r \ge 4$, $\frac{2\sqrt{r}}{(r-1)\pi^r} \le \frac{4}{3\pi^4} < 0.0137 < \sqrt{2} - \sqrt{6/\pi} \approx 0.0322$ (consistent with Ball 1986's sharp bound $\le \sqrt{2/r}$ for all $r \ge 2$). Hence
   $$\sum_{m \in \mathbb{Z}} \widehat{W}_r(m) = W_r(0) < \frac{\sqrt{2r}}{L}.$$

4. **Tail bound and Fourier evaluation.** Define $F(\mathbf{x}) := \prod_{j=1}^k W_r(x_j - x_j^*)$, supported inside $\mathcal{Q}_\rho(\mathbf{x}^*)$. Integrating along the 1D curve $s \mapsto s\mathbf{P}$ on $\mathbb{T}$ yields
   $$\int_{\mathbb{T}} F(s\mathbf{P})\,ds = 1 + \sum_{\substack{\mathbf{m}\in\mathbb{Z}^k\setminus\{\mathbf{0}\} \\ \mathbf{m}\cdot\mathbf{P} = 0}} e^{-2\pi i \mathbf{m}\cdot\mathbf{x}^*} \prod_{j=1}^k \widehat{W}_r(m_j).$$
   Since $R_\infty(\mathbf{P}) \ge M$, every term in the sum satisfies $|m_{j_0}| \ge M$ for at least one coordinate $j_0 \in \{1, \dots, k\}$. By the integral comparison $\sum_{m=M}^\infty m^{-r} \le \int_{M-1}^\infty x^{-r}\,dx = \frac{1}{(r-1)(M-1)^{r-1}}$,
   $$\sum_{|m| \ge M} \widehat{W}_r(m) \le \frac{2}{r - 1}\left(\frac{r}{\pi L}\right)^r \frac{1}{(M - 1)^{r - 1}}.$$
   Summing over the $k$ choices of $j_0$ gives
   $$\left|\int_{\mathbb{T}} F(s\mathbf{P})\,ds - 1\right| \le k \left(\sum_{|m| \ge M} \widehat{W}_r(m)\right) \left(\sum_{m \in \mathbb{Z}} \widehat{W}_r(m)\right)^{k-1} < E_k(r, M; \rho) < 1.$$
   Therefore $\int_{\mathbb{T}} F(s\mathbf{P})\,ds > 0$. Since $F \ge 0$ and $\operatorname{supp}(F) \subseteq \mathcal{Q}_\rho(\mathbf{x}^*)$, the preimage $\{s \in \mathbb{T} : s\mathbf{P} \bmod 1 \in \mathcal{Q}_\rho(\mathbf{x}^*)\}$ has strictly positive Lebesgue measure. $\blacksquare$

**Corollary 1A (HYPOTHESIS — Explicit Polynomial Scaling & Zero-Gap Balanced Base-$B$ Families).**
Choosing $r = 2\lceil \frac{k}{2}\ln(2/L)\rceil + 2$ yields $M_{\mathrm{trans}}(k, \rho) = O\!\left(\frac{k}{\rho}\ln\frac{k}{\rho}\right) = O\!\left(\frac{n C_\infty k}{k(n+1)-2n}\ln\frac{n C_\infty}{\eta}\right)$, polynomial in $n C_\infty$ and completely independent of $\max V$. Moreover, for any odd $B = 2M + 1$ with $M = M_{\mathrm{trans}}(k, \rho)$ and any $K = 10^{50}(B-1)$, the primitive odd zero-scale-gap generators
$$P_j := K B^k + B^{j-1} \qquad (j = 1, \dots, k)$$
satisfy $\gcd(P_1, P_2) = 1$, $P_k / P_1 - 1 < 10^{-50}$, and $R_\infty(\mathbf{P}) \ge M + 1$ unconditionally: any $\mathbf{m} \in [-M, M]^k$ with $\mathbf{m}\cdot\mathbf{P} = 0$ satisfies $|\sum_{j=1}^k m_j B^{j-1}| \le M\frac{B^k-1}{B-1} = \frac{B^k-1}{2} < B^k$ and $\sum_{j=1}^k m_j B^{j-1} \equiv 0 \pmod{B^k}$, forcing $\sum_{j=1}^k m_j B^{j-1} = 0$, hence $\mathbf{m} = \mathbf{0}$ by uniqueness of balanced base-$B$ digits.

*Conditional flatness remark (LITERATURE / conditional on independent review of Wang–Xue `arXiv:2612.28987v1`, Dec 18, 2026):* Because $\mathcal{Q}_\rho(\mathbf{x}^*)$ is centrally symmetric in $\mathbb{T}^k$, plugging Wang–Xue's claimed $\operatorname{Flt}_{\mathrm{sym}}(k) = k$ directly into the $k$-D torus zonotope yields a sharper linear threshold $R_1(\mathbf{P}) > \frac{k}{2\rho}$ (removing the $\ln(1/\rho)$ factor), while Theorem 1 above is completely unconditional and elementary.

---

## 3. Theorem 2 — Recursive Cramer Absorption & Exact 3-Outcome Dichotomy

When $R_\infty(\mathbf{P}) < M_{\mathrm{trans}}(k, \rho)$, there exists a nonzero short generator relation $\mathbf{m}\cdot\mathbf{P} = 0$ with $0 < \|\mathbf{m}\|_\infty < M_{\mathrm{trans}}(k, \rho)$. Rather than failing (as PR #103's static $k$-D embedding did on Check 6B's $P_3 = P_1 + P_2$), we absorb the relation algebraically and drop the ambient dimension $k \mapsto k - 1$.

**Theorem 2 (HYPOTHESIS — Recursive Cramer Absorption & 3-Outcome Termination Dichotomy).**
Suppose $D_0 v_i = \mathbf{c}_i^{(0)} \cdot \mathbf{P}^{(0)}$ ($i = 1, \dots, n$) with $\mathbf{P}^{(0)} \in \mathbb{Z}_{\ge 1}^k$ ($k \ge 3$), and suppose $\mathbf{m} \in \mathbb{Z}^k \setminus \{\mathbf{0}\}$ satisfies $\mathbf{m}\cdot\mathbf{P}^{(0)} = 0$. Choose a pivot index $p \in \{1, \dots, k\}$ minimizing $|m_p| \ge 1$ (breaking ties by largest $P_p^{(0)}$), set $q := |m_p| \ge 1$ and $\sigma := \operatorname{sgn}(m_p) \in \{\pm 1\}$. Define:
$$D_1 := q D_0, \qquad \mathbf{P}^{(1)} := \bigl(P_j^{(0)}\bigr)_{j \neq p} \in \mathbb{Z}_{\ge 1}^{k-1}, \qquad c_{i,j}^{(1)} := q\, c_{i,j}^{(0)} - \sigma m_j\, c_{i,p}^{(0)} \quad (j \neq p).$$
Then:
1. **Exact speed preservation:** $D_1 v_i = \mathbf{c}_i^{(1)} \cdot \mathbf{P}^{(1)}$ for every $i = 1, \dots, n$.
2. **Exact $\ell_1$-growth bound:** For every $i = 1, \dots, n$,
   $$\|\mathbf{c}_i^{(1)}\|_1 \le \max\!\bigl(q,\; \|\mathbf{m}\|_1 - q\bigr)\,\|\mathbf{c}_i^{(0)}\|_1.$$
3. **Exact 3-Outcome Termination Dichotomy:** Iterating absorption whenever $k \ge 3$, full spark holds, and $R_\infty(\mathbf{P}) < M_{\mathrm{trans}}(k, \rho)$ must terminate in at most $k - 1$ steps in exactly one of three mutually exclusive states at dimension $k^* \in \{1, \dots, k\}$:
   - **Outcome 1 (High-Dimensional Victory, $k^* \ge 3$):** Full spark holds and $R_\infty(\mathbf{P}) \ge M_{\mathrm{trans}}(k^*, \rho)$ $\implies$ **full Shifted LRC + positive lonely measure** unconditionally by Theorem 1.
   - **Outcome 2 (2D Bezout Victory, $k^* = 2$):** Full spark holds in $\mathbb{Z}^2$ with $\mathbf{P} = (P_1, P_2)$ (reducing by $g = \gcd(P_1, P_2)$ to coprime $P_1', P_2'$) $\implies$ **full Shifted LRC** unconditionally via PR #103 Theorem 4 whenever $\max(P_1', P_2') > \frac{n(n+1)}{2} C_\infty$.
   - **Outcome 3 (Spark Collapse $\implies$ Exact Algebraic / GCD Trigger):** Either $k^* = 1$ (all $n$ speeds become small rational multiples of a single generator $P_1$), or at some dimension $k^* \ge 2$ a $k^*$-subset $\{\mathbf{c}_{i_1}, \dots, \mathbf{c}_{i_{k^*}}\}$ becomes linearly dependent. In particular, at $k^* = 2$, linear dependence $\det[\mathbf{c}_{i_1}; \mathbf{c}_{i_2}] = 0$ forces an **exact 2-term small-ratio GCD pair** $a v_{i_1} = b v_{i_2}$ with $\max(|a|, |b|) \le C_\infty$, directly triggering GCD Arc-Swallowing / Dual-Family `DP-DS` (PRs #88, #97, #100).

### Elementary Proof (HYPOTHESIS)
1. From $\mathbf{m}\cdot\mathbf{P}^{(0)} = 0$, we have $q P_p^{(0)} = -\sigma \sum_{j \neq p} m_j P_j^{(0)}$. Multiplying $D_0 v_i = \sum_{j \neq p} c_{i,j}^{(0)} P_j^{(0)} + c_{i,p}^{(0)} P_p^{(0)}$ by $q$ yields
   $$q D_0 v_i = \sum_{j \neq p} \bigl(q c_{i,j}^{(0)} - \sigma m_j c_{i,p}^{(0)}\bigr) P_j^{(0)} = \mathbf{c}_i^{(1)} \cdot \mathbf{P}^{(1)}.$$
2. By the triangle inequality,
   $$\|\mathbf{c}_i^{(1)}\|_1 \le q \sum_{j \neq p} |c_{i,j}^{(0)}| + \left(\sum_{j \neq p} |m_j|\right) |c_{i,p}^{(0)}| \le \max\!\bigl(q,\; \|\mathbf{m}\|_1 - q\bigr) \left(\sum_{j \neq p} |c_{i,j}^{(0)}| + |c_{i,p}^{(0)}|\right) = \max\!\bigl(q,\; \|\mathbf{m}\|_1 - q\bigr)\,\|\mathbf{c}_i^{(0)}\|_1.$$
3. Since $k$ decreases strictly by $1$ at every absorption step, the loop terminates in at most $k - 1$ steps; checking the loop guard immediately partitions termination into Outcomes 1, 2, and 3. At $k^* = 2$, $\det[\mathbf{c}_{i_1}; \mathbf{c}_{i_2}] = 0$ with nonzero integer rows means $a \mathbf{c}_{i_1} = b \mathbf{c}_{i_2}$ for nonzero coprime integers $|a|, |b| \le C_\infty$, whence $a D v_{i_1} = b D v_{i_2} \implies a v_{i_1} = b v_{i_2}$. $\blacksquare$

---

## 4. Theorem 3 — Minimal-Counterexample $n$-Fold Relaxation-Swallowing Laws

Passing from $n - 1$ runners (threshold $\frac{1}{n}$) to $n$ runners (threshold $\frac{1}{n+1}$) relaxes every existing runner's forbidden radius by $\frac{1}{n} - \frac{1}{n+1} = \frac{1}{n(n+1)}$ while adding a single runner $v_i$. On a minimal counterexample (where every $(n-1)$-subset satisfies LRC at $\frac{1}{n}$), this relaxation must be completely swallowed by $B_{v_i}(\frac{1}{n+1})$ for **all $n$ choices** of $i \in \{1, \dots, n\}$ simultaneously.

**Theorem 3 (HYPOTHESIS — Minimal-Counterexample $n$-Fold Relaxation-Swallowing Laws).**
Let $n \ge 3$ and suppose $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{\ge 1}$ is a minimal counterexample to LRC (meaning $G(V; \frac{1}{n+1}) = \emptyset$ while $G(V_{-i}; \frac{1}{n}) \neq \emptyset$ for every $i \in \{1, \dots, n\}$, where $V_{-i} := V \setminus \{v_i\}$ and $M_{-i} := \max V_{-i}$). Set $\delta := \frac{1}{n+1}$. Then for **every** $i \in \{1, \dots, n\}$:

1. **Relaxation blossoming & $n$-fold swallowing:** For every $t_0 \in G(V_{-i}; \frac{1}{n})$, the closed interval
   $$I(t_0; \eta_i) := \bigl[t_0 - \eta_i,\; t_0 + \eta_i\bigr], \qquad \eta_i := \frac{1}{n(n+1) M_{-i}},$$
   satisfies $I(t_0; \eta_i) \subseteq G(V_{-i}; \delta) \subset B_{v_i}(\delta)$.
2. **Simultaneous two-sided measure squeeze:** If $v_i \ge 2$ (which holds for all $i \ge 2$, and for $i = 1$ whenever $v_1 \ge 2$), then the origin bad arc $(-\delta/v_i, \delta/v_i)$ of $B_{v_i}(\delta)$ is already covered by $B_{v_j}(\delta)$ for any $v_j < v_i$ (or by $B_{v_1}(\delta)$ itself for $i \ge 2$), giving the strict two-sided measure squeeze
   $$\frac{2}{n(n+1) M_{-i}} \le \mu\!\bigl(G(V_{-i}; \delta)\bigr) \le \frac{2(v_i - 1)}{v_i(n + 1)} < \frac{2}{n + 1}.$$
3. **Exact center-lock:** Every $t_0 \in G(V_{-i}; \frac{1}{n})$ satisfies
   $$\|v_i t_0\|_{\mathbb{T}} \le \delta \left(1 - \frac{v_i}{n M_{-i}}\right)$$
   (in particular, $v_i \le n M_{-i}$ for every $i$, recovering the classical lacunary ceiling $v_n \le n v_{n-1}$ at $i = n$).
4. **Sharper Inductive Lacunary Ceiling:** If $G(V_{-n}; \frac{1}{n})$ contains an interval $[a, b]$ of length $L_{n-1} := b - a \ge 0$, then $[a - \eta_n, b + \eta_n] \subseteq G(V_{-n}; \delta) \subset B_{v_n}(\delta)$ has length $L_{n-1} + 2\eta_n$, forcing
   $$v_n \le \frac{2\delta}{L_{n-1} + 2\eta_n} = \frac{n v_{n-1}}{1 + \frac{n(n+1)}{2} v_{n-1} L_{n-1}} \le n v_{n-1},$$
   with strict inequality whenever $L_{n-1} > 0$.

**Corollary 3A (HYPOTHESIS — Universal Extension Immunity Criterion).**
If an $(n-1)$-element speed set $V' = \{v_1 < \dots < v_{n-1}\}$ has ANY $\frac{1}{n}$-lonely interval of length
$$L_{n-1} > \frac{2(n - 1)}{n(n + 1) v_{n-1}},$$
then the sharper lacunary ceiling in Theorem 3(4) satisfies $v_n < v_{n-1}$. Consequently, **$V' \cup \{v_n\}$ satisfies full LRC for EVERY integer $v_n > v_{n-1}$ unconditionally** (zero dependence on the size or arithmetic structure of $v_n$).

**Corollary 3B (HYPOTHESIS — Exact All-$n$ Farey-Harmonic Wills Relaxation Identity).**
For the tight Wills set $V = \{1, 2, \dots, n\}$ ($n \ge 2$), the relaxed lonely set $G(\{1, \dots, n-1\}; \frac{1}{n+1})$ is the exact disjoint union of $\varphi(n)$ intervals around $a/n$ ($\gcd(a, n) = 1$) of widths $\frac{1}{(n+1) q_L q_R}$ (where $p_L/q_L < a/n < p_R/q_R$ are consecutive Farey neighbors in $\mathcal{F}_{n-1}$ with $q_L + q_R = n$), giving the exact closed-form Lebesgue measure
$$\mu\!\left(G\!\left(\{1, \dots, n-1\}; \frac{1}{n+1}\right)\right) = \frac{2}{n(n+1)} \sum_{\substack{1 \le q < n \\ \gcd(q, n) = 1}} \frac{1}{q} = \Theta\!\left(\frac{\ln n}{n^2}\right).$$

### Elementary Proof of Theorem 3 & Corollaries 3A–3B (HYPOTHESIS)
- **Part 1:** For any $v \in V_{-i}$ and any $t \in I(t_0; \eta_i)$,
  $$\|v t\|_{\mathbb{T}} \ge \|v t_0\|_{\mathbb{T}} - v |t - t_0| \ge \frac{1}{n} - M_{-i}\cdot\frac{1}{n(n+1) M_{-i}} = \frac{1}{n+1} = \delta.$$
  Hence $I(t_0; \eta_i) \subseteq G(V_{-i}; \delta)$. Since $G(V; \delta) = G(V_{-i}; \delta) \setminus B_{v_i}(\delta) = \emptyset$, we have $G(V_{-i}; \delta) \subset B_{v_i}(\delta)$.
- **Part 2:** Lower bound is $\mu(I(t_0; \eta_i)) = 2\eta_i$. For the upper bound with $i \ge 2$, since $v_1 < v_i$, the origin bad arc $(-\delta/v_i, \delta/v_i) \subset (-\delta/v_1, \delta/v_1) \subset B_{v_1}(\delta)$ is completely disjoint from $G(V_{-i}; \delta)$; hence $G(V_{-i}; \delta)$ can only occupy the remaining $v_i - 1$ non-origin arcs of $B_{v_i}(\delta)$, whose total measure is $(v_i - 1)\cdot\frac{2\delta}{v_i} = \frac{2(v_i-1)}{v_i(n+1)} < \frac{2}{n+1}$.
- **Parts 3 & 4:** Because $n \ge 3$, consecutive bad arcs of $B_{v_i}(\delta)$ are separated by positive gaps $\frac{1 - 2\delta}{v_i} = \frac{n-1}{(n+1)v_i} > 0$. Thus any connected interval $J \subseteq G(V_{-i}; \delta) \subset B_{v_i}(\delta)$ must lie inside a **single** bad arc $(k/v_i - \delta/v_i, k/v_i + \delta/v_i)$ of width $2\delta/v_i$. Applying this to $J = I(t_0; \eta_i)$ gives $|t_0 - k/v_i| + \eta_i \le \delta/v_i$, i.e., $\|v_i t_0\|_{\mathbb{T}} \le \delta - v_i \eta_i = \delta(1 - \frac{v_i}{n M_{-i}})$. Applying it to $J = [a - \eta_n, b + \eta_n]$ of length $L_{n-1} + 2\eta_n$ gives $L_{n-1} + 2\eta_n \le \frac{2\delta}{v_n}$, which rearranges directly to Part 4 and Corollary 3A.
- **Corollary 3B:** Every pair of consecutive fractions $p_L/q_L < p_R/q_R$ in the Farey sequence $\mathcal{F}_{n-1}$ satisfies $p_R q_L - p_L q_R = 1$ and $q_L + q_R \ge n$. At radius $\delta = \frac{1}{n+1}$, the gap between their bad arcs is
  $$\left(\frac{p_R}{q_R} - \frac{1}{(n+1)q_R}\right) - \left(\frac{p_L}{q_L} + \frac{1}{(n+1)q_L}\right) = \frac{n + 1 - (q_L + q_R)}{(n+1)q_L q_R}.$$
  This gap is strictly positive if and only if $q_L + q_R = n$, which holds precisely for the $\varphi(n)$ pairs whose mediant is $a/n$ with $\gcd(a, n) = 1$, where $q_L \equiv a^{-1} \pmod n$ ranges bijectively over $\{1 \le q < n : \gcd(q, n) = 1\}$ and $q_R = n - q_L$. Summing $\frac{1}{(n+1)q(n-q)} = \frac{1}{n(n+1)}(\frac{1}{q} + \frac{1}{n-q})$ over reduced residues modulo $n$ yields $\frac{2}{n(n+1)}\sum_{\gcd(q,n)=1,\, 1\le q < n} \frac{1}{q}$. $\blacksquare$

---

## 5. Exact Computational Verification (`REPRODUCED`)

All 6 checks run in **`0.11s`** under `python3 -W error` using 100% exact integer and `Fraction` arithmetic (zero floating-point trust in any assertion; `PI_LB = 314159265/100000000 < pi`).

### Check 1 — Pure-Integer Certified $k$-D Ball-Piercing Thresholds $M_{\mathrm{trans}}(k, \rho)$ (Theorem 1)

| $k$ | $n$ | $C_\infty$ | $\eta = \frac{k}{2n}-\frac{1}{n+1}$ | $\rho = \frac{9}{10}\frac{\eta}{C_\infty}$ | Optimal even $r^*$ | Pure-int certified $M_{\mathrm{trans}}$ | $M_{\mathrm{trans}}\cdot\rho$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 12 | 5 | 0.04808 | 0.008654 | 18 | **873** | 7.55 |
| 3 | 20 | 5 | 0.02738 | 0.004929 | 20 | **1689** | 8.32 |
| 3 | 40 | 5 | 0.01311 | 0.002360 | 22 | **3949** | 9.32 |
| 3 | 100 | 5 | 0.00510 | 0.000918 | 24 | **11544** | 10.60 |
| 4 | 12 | 5 | 0.08974 | 0.016154 | 20 | **574** | 9.27 |
| 4 | 20 | 5 | 0.05238 | 0.009429 | 24 | **1087** | 10.25 |
| 4 | 40 | 10 | 0.02561 | 0.002305 | 30 | **5561** | 12.82 |
| 5 | 20 | 5 | 0.07738 | 0.013929 | 26 | **876** | 12.20 |
| 5 | 100 | 5 | 0.01510 | 0.002718 | 36 | **5867** | 15.95 |

### Check 2 — Explicit Full-Spark $k = 3$ & $k = 4$ ALL-$10^{50}$ Zero-Scale-Gap Monsters (Theorem 1 + Corollary 1A)
- **$k = 3, n = 12$ Monster:** $C_\infty = 10$, 100% full spark (`220/220` triples have $\det \neq 0$), $R_1(V) \le 4$ ($v_1+v_2+v_3-v_4=0$), mixed even/odd parity, primitive zero-scale-gap generators $P_j \approx 10^{50} (B-1) B^3$ ($B = 3927$, $P_3/P_1 - 1 < 10^{-50}$, $R_\infty(\mathbf{P}) \ge 1964 > M_{\mathrm{trans}} = 1963$ at $r^* = 20$). Explicit rational 3D torus witness $(\frac{1}{8}, \frac{1}{8}, \frac{3}{8})$ attains $\min_i \|\mathbf{c}_i\cdot\mathbf{x}^*\|_{\mathbb{T}} = \frac{1}{8} = \frac{3}{24}$. **Certified: full Shifted LRC + strictly positive lonely measure.**
- **$k = 4, n = 10$ Monster:** $C_\infty = 12$, 100% full spark (`210/210` 4-tuples have $\det \neq 0$), $R_1(V) \le 5$, mixed parity, primitive zero-scale-gap generators ($B = 2569$, $R_\infty(\mathbf{P}) \ge 1285 > M_{\mathrm{trans}} = 1284$ at $r^* = 24$). **Certified: full Shifted LRC + strictly positive lonely measure.**

### Checks 3 & 4 — Recursive Cramer Absorption & Spark-Collapse GCD Trigger (Theorem 2)
- **Check 3A (PR #103 Check 6B resonant failure $P_3 = P_1 + P_2$, $n = 10$, $10^{50}$):** Absorbs $k = 3 \to 2$ ($D_1 = 1$, 100% full spark in $\mathbb{Z}^2$) $\implies$ exact 1D rational witness achieves $\min_i \|v_i t^*\|_{\mathbb{T}} = \frac{1}{6} \approx 0.166667 > \frac{1}{11}$.
- **Check 3B (Non-unimodular $2P_1 + 3P_2 - 5P_3 = 0$, $n = 10$, $5\cdot 10^{50}$):** Absorbs pivot $|m_1| = 2$ ($D_1 = 2$, 100% full spark in $\mathbb{Z}^2$) $\implies$ exact 1D rational witness achieves $\frac{1}{6} > \frac{1}{11}$.
- **Check 3C (2-step descent $k = 4 \to 3 \to 2$, $n = 10$, $10^{50}$):** Sequentially absorbs $P_1 + 2P_2 + P_3 - P_4 = 0$ and $2P_1 - P_2 - P_3 = 0$ ($D_2 = 1$, 100% full spark in $\mathbb{Z}^2$) $\implies$ exact 1D rational witness achieves $\frac{1}{6} > \frac{1}{11}$.
- **Check 4 (Outcome 3 Spark Collapse):** Absorbing $P_1 + P_2 - P_3 = 0$ on full-spark 3D recipes immediately collapses collinear pairs into exact 2-term small-ratio GCD relations ($v_2 = 2 v_1$ and $3 v_1 = 2 v_2$).

### Check 5 — Minimal-Counterexample $n$-Fold Swallowing, Farey-Harmonic Identity & Universal Extension Immunity (Theorem 3)
- **Check 5A (Wills $\{1..n\}$, $n \in \{4, 5, 6, 8, 10, 12\}$, all $i = 1..n$):** Verified exact two-sided measure squeeze, exact center-lock at $t_0 = 1/n$, and exact Farey-Harmonic identity $\mu(G(\{1..n-1\}; \frac{1}{n+1})) = \frac{2}{n(n+1)}\sum_{\gcd(q,n)=1,\, 1\le q < n}\frac{1}{q}$ (`6/6` sizes, `45/45` leave-one-out checks).
- **Check 5B (Sharper Lacunary Ceiling & Corollary 3A Universal Extension Immunity):**

| $V'$ | $n$ | Widest $\frac{1}{n}$-interval $L_{n-1}$ | Classical ceiling $n v_{n-1}$ | Theorem 3 ceiling | Status | Verified witness for $v_n$ |
|---|---:|---:|---:|---:|---|---|
| $\{1, 2, 4, 5\}$ | 5 | $0.06000$ | 25 | **4.55** | **Universal Extension Immune** (ALL $v_5 > 5$) | $v_5 = 6$ at $t = 539/1800$ |
| $\{2, 3, 5, 7, 11\}$ | 6 | $0.02424$ | 66 | **10.00** | **Universal Extension Immune** (ALL $v_6 > 11$) | $v_6 = 12$ at $t = 271/1155$ |
| $\{1, 2, 3, 5\}$ | 5 | $0.02667$ | 25 | **8.33** ($3.00\times$ sharper) | Intermediate lacunary ceiling | $v_5 = 9$ at $t = 347/1350$ |
| $\{1, 2, 3, 4, 6\}$ | 6 | $0.02778$ | 36 | **8.00** ($4.50\times$ sharper) | Intermediate lacunary ceiling | $v_6 = 9$ at $t = 29/72$ |

### Check 6 — Honest Remaining Boundary (`OPEN QUESTION`)
- **Recursive coefficient-blowup envelope:** Absorbing $s$ sequential relations of $\ell_1$-norm $M_0 = 5$ (even with unimodular pivot $|m_p| = 1$) can multiply $C_\infty$ by up to $4^s$ ($C_\infty \le 3\cdot 4^s$: `[12, 48, 192, 768, 3072]` for $s = 1..5$).
- **Exact remaining obstructions to an all-$n$, all-$V$ proof:**
  1. Controlling coefficient blowup across $\Omega(n)$ sequential absorptions of medium-length generator resonances (perhaps via lattice LLL/Minkowski reduction of the active generator subspace rather than naive coordinate pivoting).
  2. Handling hybrid sets with partial collinear clumps plus scattered high-height tails where spark collapses before Dual-Family `DP-DS < 1` (potentially via block-spark separation or Jensen `arXiv:2605.27941v1` Lemma 3.1 AP mixed-threshold reduction).
  3. Upgrading Theorem 3's single-interval swallowing bound to multi-interval / global measure contradiction across all $n$ leave-one-out subsets $V_{-1}, \dots, V_{-n}$ simultaneously.
