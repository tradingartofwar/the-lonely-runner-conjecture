# Product-Window Even B-Spline Fourier Dual, $O(n \ln n)$ Inverse Relation Forcing Law, and Full Shifted-LRC Beyond Exponential Height Ceilings

**Claim Status Summary**
- **Analytic lemma & theorems (Lemma 1, Theorems 1, 2, 3):** `HYPOTHESIS` (full elementary proofs included below; pending independent mathematical review before promotion to established results).
- **Exact computational certifications (`Check 1`–`Check 6`):** `REPRODUCED` (100% exact `int`/`Fraction` arithmetic under `python3 -W error`, zero floating-point trust).
- **Prior baseline & literature:** `LITERATURE` (Bochner / Fourier product dual; classical Eulerian / Irwin–Hall B-splines; Ball 1986 cube-slice constant; Poliakova `arXiv:2609.23952` Sep 2026) and PRs #89, #91, #93, #95, #96–#98.
- **Short-relation ($R_\infty(\mathbf{v}) < M^*(n)$) intermediate-height & consecutive-prime regimes:** `OPEN QUESTION` (complementarity with PRs #88–#98 documented explicitly in Section 5 and Check 6).

---

## 1. Research Question & Breakthrough

PR #95 (Section 3.5) proposed attacking the opposite frontier from PRs #88–#98 via the **Product-Window Fourier Dual**
$$\int_{\mathbb{T}} \prod_{j=1}^n W(v_j t + s_j)\,dt \;=\; 1 + \sum_{\substack{\mathbf{m} \in \mathbb{Z}^n \setminus \{\mathbf{0}\} \\ \mathbf{m} \cdot \mathbf{v} = 0}} \prod_{j=1}^n \widehat{W}(m_j)\,e^{2\pi i m_j s_j},$$
where $W : \mathbb{T} \to \mathbb{R}_{\ge 0}$ is supported on $[\delta, 1 - \delta]$ ($\delta = \frac{1}{n+1}$) with $\widehat{W}(0) = 1$.

A fixed-order window (e.g. a tent $W_2$) suffers an apparent $2^n$ exponential penalty because *every* continuous window vanishing at $0$ satisfies $\|W\|_{A(\mathbb{T})} = \sum_{m \in \mathbb{Z}} |\widehat{W}(m)| \ge 2$. **The key breakthrough of PR #99 is letting the symmetric even B-spline order $r = 2k$ scale adaptively with $n$ ($r \asymp \frac{1}{2} n \ln n$):** because $\|W_r\|_{A(\mathbb{T})} = W_r(\frac{1}{2}) \le \frac{\sqrt{2r}}{1 - 2\delta}$ grows only as $\sqrt{r}$ while the Fourier tail decays as $(r/(\pi(1-2\delta)M))^r$, taking the $(r - 1)$-th root **collapses the exponential $2^n$ wall all the way down to near-linear $O(n \ln n)$**!

Specifically, defining the shortest orthogonal integer relation
$$R_\infty(\mathbf{v}) := \min\left\{\|\mathbf{m}\|_\infty : \mathbf{m} \in \mathbb{Z}^n \setminus \{\mathbf{0}\},\;\; \mathbf{m} \cdot \mathbf{v} = 0\right\},$$
this PR establishes:
1. **Lemma 1 (4-Line Elementary B-Spline Peak Bound):** Proves $B_r(0) \le \sqrt{2/r}$ (hence $W_r(\frac{1}{2}) \le \frac{\sqrt{2r}}{1 - 2\delta}$) for **all** even $r \ge 2$ using only Euler's product for $\sin t / t$ (`Check 1`: verified to exact rational equality across all 40 even orders $r = 2..80$).
2. **Theorem 1 ($O(n \ln n)$ Product-Window Shifted-LRC Theorem & Universal Inverse Forcing Law):** Proves that **every** speed vector $\mathbf{v} \in \mathbb{Z}_{\ge 1}^n$ with $R_\infty(\mathbf{v}) \ge M^*(n)$ satisfies the **FULL SHIFTED LONELY RUNNER CONJECTURE** ($g(V, \mathbf{s}; \frac{1}{n+1}) > 0$ for **all** $\mathbf{s} \in \mathbb{T}^n$, with explicit positive measure floor) — where pure-integer certification gives:
   - $M^*(10) = \mathbf{24}$, $M^*(20) = \mathbf{47}$, $M^*(40) = \mathbf{101}$, $M^*(100) = \mathbf{287}$, $M^*(1000) = \mathbf{3{,}932}$,
   - bounded cleanly by $M^*(n) \le \lceil 0.65\,n\ln n + 12 \rceil$ across all tested $n \in [3, 1000]$ and asymptotically $\frac{e}{2\pi}\,n\ln n\,(1 + o(1)) \approx 0.4326\,n\ln n$ (`Check 2`).
   - **Contrapositive (Inverse Relation Forcing Law):** Every counterexample (shifted or unshifted) to the Lonely Runner Conjecture for $n$ moving runners **must** admit a nonzero integer relation $\mathbf{m} \cdot \mathbf{v} = 0$ with $\|\mathbf{m}\|_\infty < M^*(n) = O(n \ln n)$.
3. **Theorem 2 (Deterministic Zero-Scale-Gap Shifted-LRC Family Far Beyond PR #91):** For every $n \ge 3$, $B = 2 M^*(n) + 1$, and $K \ge 1$, the explicit zero-scale-gap set $v_j := K B^{n+1} + B^j + 1$ ($j = 1, \dots, n$) has $v_{\max}/v_{\min} < 1 + \frac{1}{K B}$ (arbitrarily close to `1`), exceeds PR #91's exponential coprime ceiling by $> 10^{125}\times$ at $n = 40$, and satisfies $R_\infty(\mathbf{v}) \ge M^*(n)$ in 4 lines by uniqueness of balanced base-$B$ representation — hence satisfies **full Shifted LRC for all $\mathbf{s} \in \mathbb{T}^n$** (`Checks 3 & 5`).
4. **Theorem 3 (Generic Density Theorem):** For every $n \ge 3$ and every $X \gg (2 M^*(n))^n$, at least $1 - \frac{(2 M^*(n) - 1)^n}{X}$ of all speed vectors in $\{1, \dots, X\}^n$ (or $[X, 2X]^n$, zero scale gap!) satisfy **full Shifted LRC** (`Check 4`: uncertified fraction $< 6.6 \times 10^{-25}$ at $n = 100, X = 10^{300}$!).

---

## 2. Lemma 1: Exact Wiener Norm & 4-Line Elementary Peak Bound (`HYPOTHESIS`)

For any $n \ge 3$, put $\delta := \frac{1}{n+1}$ and $L := 1 - 2\delta = \frac{n - 1}{n + 1}$. For any even integer $r = 2k \ge 2$, let $a := L / r$ and define $W_r : \mathbb{T} \to \mathbb{R}_{\ge 0}$ as the $r$-fold convolution of the uniform probability density $\frac{1}{a}\mathbf{1}_{[-a/2, a/2]}$, shifted to center at $\frac{1}{2}$:
$$\operatorname{supp}(W_r) = \left[\frac{1}{2} - \frac{r a}{2},\;\; \frac{1}{2} + \frac{r a}{2}\right] = [\delta,\; 1 - \delta], \qquad \widehat{W}_r(m) = (-1)^m \left(\frac{\sin(\pi m a)}{\pi m a}\right)^r \quad (m \in \mathbb{Z}).$$

### Lemma 1 (Exact $\ell^1$ Fourier Norm & Elementary Upper Bound)
For every even integer $r = 2k \ge 2$:
1. **Exact Alternating-Sign Wiener Norm:** $\sum_{m \in \mathbb{Z}} |\widehat{W}_r(m)| = W_r\!\left(\frac{1}{2}\right) = \frac{r}{L}\,B_r(0)$, where $B_r(0) = \int_{-\infty}^\infty \left(\frac{\sin(\pi x)}{\pi x}\right)^r dx = \frac{1}{(r-1)!}\sum_{j=0}^{k-1}(-1)^j\binom{r}{j}(k-j)^{r-1} \in \mathbb{Q}_{>0}$.
2. **4-Line Elementary Upper Bound:** $B_r(0) \le \sqrt{\frac{2}{r}}$ for all even $r \ge 2$ (equality at $r = 2$), hence
   $$\sum_{m \in \mathbb{Z}} |\widehat{W}_r(m)| \;=\; W_r\!\left(\frac{1}{2}\right) \;\le\; \frac{\sqrt{2 r}}{L}.$$

*Proof.*
1. Because $r$ is even, $\left(\frac{\sin(\pi m a)}{\pi m a}\right)^r \ge 0$, so $|\widehat{W}_r(m)| = (-1)^m \widehat{W}_r(m)$. Since $W_r \in C^{r-2}(\mathbb{T})$ (continuous for $r \ge 2$) has absolutely convergent Fourier series, evaluating $W_r(x) = \sum_{m \in \mathbb{Z}} \widehat{W}_r(m) e^{2\pi i m x}$ at $x = \frac{1}{2}$ gives $\sum_{m \in \mathbb{Z}} |\widehat{W}_r(m)| = W_r(\frac{1}{2})$. By scaling by $a = L/r$, $W_r(\frac{1}{2}) = \frac{1}{a} B_r(0) = \frac{r}{L} B_r(0)$.
2. At $r = 2$, $B_2(0) = 1 = \sqrt{2/2}$ holds identically. For all even $r \ge 4$, substitute $t = \pi x$:
   $$B_r(0) = \frac{2}{\pi} \int_0^\infty \left|\frac{\sin t}{t}\right|^r dt = \frac{2}{\pi} \int_0^\pi \left(\frac{\sin t}{t}\right)^r dt + \frac{2}{\pi} \int_\pi^\infty \left|\frac{\sin t}{t}\right|^r dt.$$
   On $(0, \pi)$, Euler's sine product gives $\ln\!\left(\frac{\sin t}{t}\right) = \sum_{j=1}^\infty \ln\!\left(1 - \frac{t^2}{j^2 \pi^2}\right) \le -\sum_{j=1}^\infty \frac{t^2}{j^2 \pi^2} = -\frac{t^2}{6}$, so $(\frac{\sin t}{t})^r \le e^{-r t^2 / 6}$. On $[\pi, \infty)$, $|\frac{\sin t}{t}|^r \le t^{-r}$. Therefore
   $$B_r(0) \le \frac{2}{\pi} \int_0^\infty e^{-r t^2/6}\,dt + \frac{2}{\pi} \int_\pi^\infty t^{-r}\,dt = \sqrt{\frac{6}{\pi r}} + \frac{2}{(r - 1)\pi^r}.$$
   Multiplying by $\sqrt{r}$ gives $\sqrt{\frac{6}{\pi}} + \frac{2\sqrt{r}}{(r - 1)\pi^r}$, which is strictly decreasing in $r \ge 4$; at $r = 4$ it equals $\sqrt{\frac{6}{\pi}} + \frac{4}{3\pi^4} < 1.3957 < \sqrt{2}$ (certified in exact `Fraction` arithmetic in Check 1). Thus $B_r(0) \le \sqrt{2/r}$ for all even $r \ge 2$. $\square$

---

## 3. Theorem 1: Product-Window Shifted-LRC Theorem & $O(n \ln n)$ Inverse Relation Forcing Law (`HYPOTHESIS`)

### Theorem 1 (Adaptive Even B-Spline Product-Window Criterion)
Let $n \ge 3$, $\delta = \frac{1}{n+1}$, $L = \frac{n - 1}{n + 1}$, and let $r \ge 4$ be any even integer and $M \ge 2$ an integer satisfying
$$E(n, r, M) \;:=\; n \cdot \left(\frac{\sqrt{2 r}}{L}\right)^{n - 1} \cdot \frac{2}{r - 1} \cdot \left(\frac{r}{\pi L}\right)^r \cdot \frac{1}{(M - 1)^{r - 1}} \;<\; 1.$$
Then for **every** speed vector $\mathbf{v} = (v_1, \dots, v_n) \in \mathbb{Z}_{\ge 1}^n$ with $R_\infty(\mathbf{v}) \ge M$ and **every** shift vector $\mathbf{s} = (s_1, \dots, s_n) \in \mathbb{T}^n$:
$$\int_{\mathbb{T}} \prod_{j=1}^n W_r(v_j t + s_j)\,dt \;\ge\; 1 - E(n, r, M) \;>\; 0, \qquad g\!\left(V, \mathbf{s};\; \frac{1}{n+1}\right) \;\ge\; \frac{1 - E(n, r, M)}{\bigl(\sqrt{2 r}/L\bigr)^n} \;>\; 0.$$
In particular, optimizing $r = 2\lceil \frac{n \ln n}{4}\rceil$ yields the asymptotic threshold $M^*(n) \le \left(\frac{e}{2\pi} + o(1)\right) n \ln n \approx 0.4326\,n \ln n$.

*Proof.* Because $W_r$ has absolutely convergent Fourier series and vanishes identically on $(-\delta, \delta)$, the nonnegative function $H(t) := \prod_{j=1}^n W_r(v_j t + s_j)$ is supported inside the shifted lonely set $G(V, \mathbf{s}; \delta) := \{t \in \mathbb{T} : \min_j \|v_j t + s_j\| \ge \delta\}$ and integrates term-by-term to
$$\int_{\mathbb{T}} H(t)\,dt = 1 + \sum_{\substack{\mathbf{m} \in \mathbb{Z}^n \setminus \{\mathbf{0}\} \\ \mathbf{m} \cdot \mathbf{v} = 0}} \prod_{j=1}^n \widehat{W}_r(m_j)\,e^{2\pi i m_j s_j}.$$
Since $R_\infty(\mathbf{v}) \ge M$, every $\mathbf{m}$ in the sum satisfies $\|\mathbf{m}\|_\infty \ge M$, so at least one coordinate $j^* \in \{1, \dots, n\}$ satisfies $|m_{j^*}| \ge M$. By the union bound over $j^* \in \{1, \dots, n\}$ and Lemma 1,
$$\sum_{\substack{\mathbf{m} \cdot \mathbf{v} = 0 \\ \mathbf{m} \neq \mathbf{0}}} \prod_{j=1}^n |\widehat{W}_r(m_j)| \;\le\; n \cdot \left(\sum_{m \in \mathbb{Z}} |\widehat{W}_r(m)|\right)^{n - 1} \cdot \sum_{|m| \ge M} |\widehat{W}_r(m)| \;\le\; n \cdot \left(\frac{\sqrt{2 r}}{L}\right)^{n - 1} \cdot 2 \sum_{m = M}^{\infty} \left(\frac{r}{\pi L m}\right)^r.$$
Using $\sum_{m = M}^\infty m^{-r} \le \int_{M-1}^\infty x^{-r}\,dx = \frac{1}{(r - 1)(M - 1)^{r - 1}}$ gives $\le E(n, r, M) < 1$. Since $0 \le H(t) \le W_r(\frac{1}{2})^n \mathbf{1}_{G(V, \mathbf{s}; \delta)}(t) \le (\sqrt{2r}/L)^n \mathbf{1}_{G(V, \mathbf{s}; \delta)}(t)$, dividing gives the explicit measure lower bound. For the asymptotic rate, choosing $r = 2\lceil \frac{n \ln n}{4} \rceil \sim \frac{1}{2} n \ln n$ makes $(2r)^{\frac{n-1}{2(r-1)}} \to e$ and $\frac{r}{\pi L} \cdot e \sim \frac{e}{2\pi} n \ln n$. $\square$

---

## 4. Theorems 2 & 3: Deterministic Zero-Scale-Gap Family & Generic Density (`HYPOTHESIS`)

### Theorem 2 (Deterministic Zero-Scale-Gap Shifted-LRC Family Beyond All Height Ceilings)
Let $n \ge 3$, $M \ge M^*(n)$, $B := 2 M + 1$, and let $K \ge 1$ be any integer. Define
$$v_j := K B^{n+1} + B^j + 1 \qquad (j = 1, 2, \dots, n).$$
Then:
1. $1 < \frac{v_n}{v_1} < 1 + \frac{1}{K B}$ (arbitrarily close to `1` — **zero scale gap**);
2. $R_\infty(\mathbf{v}) \ge M \ge M^*(n)$;
3. Consequently, **full Shifted LRC holds**: $g(V, \mathbf{s}; \frac{1}{n+1}) > 0$ for **all** $\mathbf{s} \in \mathbb{T}^n$.

*Proof.* Suppose $\sum_{j=1}^n m_j v_j = 0$ with $|m_j| < M = \frac{B - 1}{2}$ for all $j$. Then
$$\left(\sum_{j=1}^n m_j\right)(K B^{n+1} + 1) + \sum_{j=1}^n m_j B^j = 0.$$
Since $\left|\sum_{j=1}^n m_j B^j\right| \le \frac{B - 1}{2} \sum_{j=1}^n B^j = \frac{B^{n+1} - B}{2} < K B^{n+1} + 1$, we must have $\sum_{j=1}^n m_j = 0$ and $\sum_{j=1}^n m_j B^j = 0$. Because $|m_j| \le \frac{B-1}{2}$, uniqueness of balanced base-$B$ representation forces $m_1 = \dots = m_n = 0$. Hence $R_\infty(\mathbf{v}) \ge M$, and Theorem 1 applies. $\square$

### Theorem 3 (Generic Density in $[X, 2X]^n$)
For every $n \ge 3$ and every integer $X \ge 1$, the fraction of speed vectors $\mathbf{v} \in \{X + 1, \dots, 2X\}^n$ (zero scale gap $v_{\max}/v_{\min} < 2$!) that fail Theorem 1's Shifted-LRC certificate is at most
$$\frac{(2 M^*(n) - 1)^n - 1}{X} \;<\; \frac{(2 M^*(n))^n}{X} \;\xrightarrow{X \to \infty}\; 0.$$

*Proof.* Each nonzero vector $\mathbf{m} \in \mathbb{Z}^n$ with $\|\mathbf{m}\|_\infty < M^*(n)$ defines a hyperplane $\mathbf{m} \cdot \mathbf{v} = 0$ containing at most $X^{n - 1}$ points of $\{X+1, \dots, 2X\}^n$ (once the $n - 1$ coordinates other than a nonzero coordinate $m_{j^*}$ are fixed, $v_{j^*}$ is uniquely determined). There are at most $(2 M^*(n) - 1)^n - 1$ such nonzero vectors $\mathbf{m}$. Dividing by $X^n$ completes the proof. $\square$

---

## 5. Honest Boundaries & Complementarity with PRs #88–#98 (`OPEN QUESTION`)

Because Theorem 1 is **shift-invariant**, Poliakova's Shift-Invariance Barrier (`arXiv:2609.23952`, PR #93) guarantees that it *cannot* close speed sets with short relations $R_\infty(\mathbf{v}) = 1$. Check 6 explicitly documents three such families:
1. **Wills $\{1, \dots, n\}$:** $1 + 2 - 3 = 0 \implies R_\infty = 1$ (closed by common-start PRs #93, #94, #96, #97).
2. **Poliakova Doubled Wills $\{2, \dots, 2N\}$:** $2 + 4 - 6 = 0 \implies R_\infty = 1$ (exact consistency with Poliakova's barrier!).
3. **High-Height 25 Consecutive Primes `[1009..1171]`:** gap collision $1019 - 1013 - 1039 + 1033 = 0 \implies R_\infty = 1$ (closed by PR #89 & PR #91's exponential coprime theorem!).

Together, PRs #88–#99 form a sharp three-way pincer on arbitrary speed sets:
- **High-GCD / multi-scale (even ALL-$10^{50}$!):** PR #88 + PRs #96–#98 (Double-Pruned `DS` + Universal Gauss/Box-Shift 3-Runner Oracle);
- **Low-height / consecutive pairwise-coprime ($v_{\max} \le \frac{n-1}{2} C_n$):** PR #89 + PR #91;
- **Arbitrary high-height sparse-relation ($R_\infty(\mathbf{v}) \ge M^*(n) = O(n \ln n)$, zero scale gap, all shifts!):** **PR #99**.

The exact remaining open bridge (`OPEN QUESTION`) is the **intermediate-height, short-relation ($R_\infty < M^*(n)$), low-GCD regime** above $\frac{n-1}{2} C_n$ — e.g. consecutive primes above $e^{n/2}$ that have additive gap collisions ($p_a - p_b = p_c - p_d$) yet zero divisor structure.

---

## 6. Reproducible Verification Log (`REPRODUCED`)

Command:
```bash
python3 -W error research/dec18-product-window-bspline-fourier-dual-shifted-lrc-and-nlogn-forcing/check_product_window_bspline_fourier_dual_shifted_lrc_and_nlogn_forcing.py
```

Verified highlights (100% exact `int`/`Fraction` arithmetic, **`0.32s`**):
- **Check 1:** Verified exact $r \cdot B_r(0)^2 \le 2$ across all **`40` even orders** $r = 2..80$ (and $< 6/\pi$ for all $r \ge 4$), and certified Lemma 1's 4-line proof at $r = 4$ in exact `Fraction` arithmetic (`1.395665 < sqrt(2)`).
- **Check 2:** Pure-integer power certification of $M^*(n)$ across `16/16` values from $n = 3$ to $n = 1000$:
  - `n = 5 -> 15`, `n = 10 -> 24`, `n = 20 -> 47`, `n = 40 -> 101`, `n = 100 -> 287`, `n = 200 -> 635`, `n = 500 -> 1801`, `n = 1000 -> 3932` (`0.56922 * n ln n`), all $\le \lceil 0.65\,n\ln n + 12 \rceil$.
- **Check 3:** Certified deterministic zero-scale-gap Shifted-LRC family ($v_{\max}/v_{\min} - 1 < 10^{-50}$, exceeding PR #91's lcm ceiling by $> 10^{63}\times$ to $> 10^{125}\times$) at `n = 10, 20, 40`, plus an explicit **pairwise-coprime** (`45/45` pairs $\gcd = 1$) zero-gap instance at `n = 10` (`M0 ~ 10^68`).
- **Check 4:** Certified generic density bounds: uncertified fraction $\le 5.26 \times 10^{-9}$ at $n=10, X=10^{25}$; $\le 2.34 \times 10^{-11}$ at $n=20, X=10^{50}$; $\le 1.34 \times 10^{-28}$ at $n=40, X=10^{120}$; $\le 6.54 \times 10^{-25}$ at $n=100, X=10^{300}$.
- **Check 5:** Verified explicit lonely rational witnesses ($\min_j \|v_j t + s_j\| \ge \frac{1}{6}$) across **`10/10` adversarial shift vectors** on our `n = 5` zero-gap family ($v_{\max}/v_{\min} = 1.03226$, $R_\infty \ge 15$).
- **Check 6:** Certified exact $R_\infty = 1$ short-relation boundaries on Wills $\{1..40\}$, Poliakova's $\{2..192\}$ baseline, and High-Height 25 Primes `[1009..1171]` ($1019 - 1013 - 1039 + 1033 = 0$).
