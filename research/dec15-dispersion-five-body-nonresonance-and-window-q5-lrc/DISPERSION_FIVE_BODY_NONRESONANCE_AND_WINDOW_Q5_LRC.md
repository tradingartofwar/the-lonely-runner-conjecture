# Zero-Wing Smooth-Window Degree-5 Bonferroni Dispersion Theorem, Unconditional 5-Body Non-Resonance Full-LRC Theorems (Including Flat-Ratio Non-Lacunary Sets $v_n/v_1 \to 1$), and the Structure vs. Dispersion Dichotomy

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$; $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, evaluated directly at **full LRC** $\delta_0 = \frac{1}{n + 1}$ ($\alpha = \frac{2n}{n + 1} \uparrow 2$).

## Claim Status Summary

| Claim | Status | Verification / Notes |
| --- | --- | --- |
| **Theorem 1 (Zero-Wing Smooth-Window Degree-5 Dispersion Inequality & Two-Line Elementary-Symmetric Telescoping Sandwich):** For every $n \ge 2$, every split $V = V_{\mathrm{slow}} \cup V_{\mathrm{fast}}$ ($|V_{\mathrm{fast}}| = k \le n$), and every safe gap $J$ of $V_{\mathrm{slow}}$ with probability density $W$ supported on $J$, $\int_J W(t)\,\mathbf{1}_{G_V(\delta_0)}(t)\,dt \ge \Phi_5(n, k) - \mathcal{E}_5^{W}(V_{\mathrm{fast}}; \delta_0, \eta, H_n)$ with zero wing penalty, zero dilation, exact symbolic bound $\Phi_5(n, k) > \frac{1}{30}$ for all $n \ge 2, 0 \le k \le n$, and uniform $\ell^1$ Fourier norm $A_U(\frac{1}{500}) < 8$ | `HYPOTHESIS` | Proof candidate awaiting independent review; all 21 bivariate coefficients of $\Phi_5(n, k) - \frac{1}{30}$ ($k \ge 2, n \ge k$) and all pure-rational Fourier/spline bounds verified symbolically in Check 1 (`REPRODUCED`). |
| **Theorem 2 & Corollary 2.1 (Unconditional Full-LRC for 5-Body Non-Resonant, Flat-Ratio Non-Lacunary, & Window-Separated Fast Clusters):** Every $n \ge 2$ speed set with no nonzero 5-body syzygy of height $\le H_n = \lceil 2272(n+1)^{4/3}\rceil$ satisfies $g_V(\frac{1}{n+1}) > \frac{1}{30}$ (Theorem 2A); in particular every shifted flat-ratio set $V = \{M + b_1, \dots, M + b_n\}$ with $b_{j+1} > 4 H_n b_j$ and $M > 5 H_n b_n$ satisfies $v_n / v_1 \to 1$ yet unconditionally obeys $\mathrm{ML}(V) > \frac{1}{n+1}$ (Corollary 2.1); behind arbitrary $V_{\mathrm{slow}}$ leaving safe gap $J$, any fast cluster with 5-body linear separation $\Delta_{\mathrm{lin}} \ge \frac{21 k^{5/4}}{|J|}$ satisfies $\mathrm{ML}(V) > \frac{1}{n+1}$ (Theorem 2B) | `HYPOTHESIS` | Proof candidate awaiting independent review; Corollary 2.1 (`n = 6`, $v_6/v_1 = 1 + 6.57 \times 10^{-6}$) and direct zero-wing $Q_5$ on flat-sparse sets (`v_n/v_1 < 1.005`) verified in Checks 1–2 (`REPRODUCED`). |
| **Theorem 3 (Zero-Wing Flat & Fejér-Triangle Sieves $Q_5^W, Q_7^W$ & Structure vs. Dispersion Dichotomy):** Pointwise soundness $\int_J W\,\mathbf{1}_{G_V(\delta_0)} \ge \int_J W\,Q_{2d+1}(M_{\delta_0}^{V_{\mathrm{fast}}})$ (zero wings, zero dilation), pairing with PR #51–#53's $D$-GAP unwrapping to form the full-LRC Structure vs. Dispersion dichotomy | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across 46 non-GAP sets and 2 structured resonant boundaries in Checks 3–6 (`REPRODUCED`). |
| **Theorem 4 (Exact Verification, Additive Energy Contrast, & Honest Dichotomy Boundaries):** 6/6 extreme non-GAP adversaries (`68%–96.6%` of exact lonely measure), exact $E_4$ additive energy contrast (`3.1x–13.2x` lower; up to `494x` lower off-diagonal), `40/40` reproducible non-GAP batch, plus honest failures of $Q_5$ on resonant AP (`-139.7`) and 2D-GAP (`-2.25`) anchors immediately recovered by PR #51/#52 unwrapping | `REPRODUCED` | All 6 pure-`Fraction` checks pass under `python3 -W error` in `~5.5s` (`0` floating-point trust). |
| **Literature context (snapshot 2026-12-15):** Allikvere (`arXiv:2609.02604`, Sept 2026) proves LRC for $N \le 15$; Hu–Jing (`arXiv:2610.23790`, Oct 2026) prove unconditional $\mathrm{ML}(V) > \frac{1+c}{2n}$; Barajas–Serra (2009), Dubickas (2011), Perarnau–Serra (2016) prove LRC for lacunary ratios $v_{j+1}/v_j \ge q > 1$ | `LITERATURE` | Snapshot as of 2026-12-15; general all-$V$ proof of full LRC remains open. |

---

## 1. Motivation: Completing the Structure vs. Dispersion Dichotomy at Full LRC

PR #51, PR #52, and PR #53 resolved the **structured** half of full-LRC fast clusters ($D$-dimensional Generalized Arithmetic Progressions for all $D \ge 2$ via Farey / Bézout / Cubic-$B$-Spline latent-torus unwrapping) together with **tight zero-measure sets** (via exact infinitesimal left-contraction $\mathcal{L}_{2d+2}^-$). Yet PR #53 Check 5 revealed an equally striking phenomenon on the opposite side of additive combinatorics: **completely unstructured** high-speed clusters (`Rand40`, `Rand50`, `Quadratic 10k+a^2`, `Cubic 10k+a^3`, `Primes >= 10000`, `Twin-2D-GAP conflict`) — which possess no low-dimensional GAP structure and are non-lacunary ($v_{j+1}/v_j \approx 1.0005$) — still pass effortlessly on safe windows of $V_{\mathrm{slow}}$.

Here we explain and prove this **dispersion** half analytically at exact full LRC $\delta_0 = \frac{1}{n + 1}$. The key structural simplification is switching from dilated contraction ($\mathcal{D}_6^{\mathrm{loc}}$) to **zero-wing, zero-dilation, smooth-weighted odd-degree Bonferroni** $Q_5^W$:
$$\mathbf{1}_{m = 0} \;\ge\; Q_5(m) \;:=\; 1 - \sum_{r = 1}^5 (-1)^{r - 1}\binom{m}{r} \;=\; \mathbf{1}_{m = 0} - \binom{m - 1}{5}.$$
Because $Q_5$ requires **no dilation** ($s = 1$), multiplying by any smooth probability density $W$ supported strictly inside a safe gap $J$ of $V_{\mathrm{slow}}$ incurs **zero wing penalty** and **zero boundary overhang**, while still maintaining a macroscopic independent margin at full LRC $\lambda = 2$:
$$1 - 2 + \frac{2^2}{2!} - \frac{2^3}{3!} + \frac{2^4}{4!} - \frac{2^5}{5!} \;=\; +\frac{1}{15} \;>\; 0.$$

---

## 2. Theorem 1: Smooth-Window Degree-5 Dispersion Inequality & Two-Line Telescoping Sandwich

Fix $n \ge 2$, $\delta_0 := \frac{1}{n + 1}$, $\eta := \frac{1}{500}$, $\varepsilon_{\mathrm{tail}} := \frac{1}{500}$, and $H_n := \lceil 2272\,(n + 1)^{4/3}\rceil$.

### 4-Fold Boxcar Spline Sandwich
Let $B_3(t; w) := (\frac{1}{w}\mathbf{1}_{[-w/2, w/2]})^{*3}(t)$ with $w := \frac{\eta\delta_0}{3}$, so $\operatorname{supp}(B_3) = [-\frac{\eta\delta_0}{2}, \frac{\eta\delta_0}{2}]$, $B_3 \ge 0$, and $\int B_3 = 1$. Define on $\mathbb{T}$:
$$S^+(x) \;:=\; \big(\mathbf{1}_{[-(\delta_0 + \eta\delta_0/2),\; \delta_0 + \eta\delta_0/2]} * B_3\big)(x), \qquad S^-(x) \;:=\; \big(\mathbf{1}_{[-(\delta_0 - \eta\delta_0/2),\; \delta_0 - \eta\delta_0/2]} * B_3\big)(x).$$
Then pointwise on $\mathbb{T}$:
$$0 \;\le\; S^-(x) \;\le\; \mathbf{1}_{[-\delta_0, \delta_0]}(x) \;\le\; S^+(x) \;\le\; 1,$$
with exact Fourier coefficients $\widehat{S}^\pm(0) = (2 \pm \eta)\delta_0$ and, for $m \ne 0$,
$$\widehat{S}^\pm(m) \;=\; \frac{\sin(\pi m (2 \pm \eta)\delta_0)}{\pi m}\left(\frac{\sin(\pi m \eta\delta_0 / 3)}{\pi m \eta\delta_0 / 3}\right)^3, \qquad |\widehat{S}^\pm(m)| \;\le\; \frac{27}{\pi^4 \eta^3 \delta_0^3 m^4}.$$
Truncating at $|m| \le H_n$, define the **band-limited trigonometric polynomials**:
$$U_v(t) \;:=\; S_{\le H_n}^+(v t) + \varepsilon_{\mathrm{tail}}\,\delta_0, \qquad L_v(t) \;:=\; S_{\le H_n}^-(v t) - \varepsilon_{\mathrm{tail}}\,\delta_0, \qquad D_v(t) \;:=\; U_v(t) - L_v(t).$$

### Theorem 1 (Zero-Wing Smooth-Window Dispersion Inequality & Symbolic Positivity)
Let $V = V_{\mathrm{slow}} \cup V_{\mathrm{fast}}$ ($|V| = n \ge 2$, $|V_{\mathrm{fast}}| = k \le n$), and let $W \ge 0$ be any probability density on $\mathbb{T}$ supported strictly inside a safe gap $J$ of $V_{\mathrm{slow}}$ (or $W \equiv 1$ on $\mathbb{T}$ when $V_{\mathrm{slow}} = \emptyset$). Then:
1. **Pointwise Band-Limited Sandwich & Uniform $\ell^1$ Norm:** For every $v \in V_{\mathrm{fast}}$ and every $t \in \mathbb{T}$,
   $$L_v(t) \;\le\; \mathbf{1}_{B(v; \delta_0)}(t) \;\le\; U_v(t), \qquad 0 \;\le\; U_v(t) - \mathbf{1}_{B(v; \delta_0)}(t) \;\le\; D_v(t),$$
   with $0$-th Fourier modes $u_0 := \widehat{U}_v(0) = (2 + \eta + \varepsilon_{\mathrm{tail}})\delta_0 = \frac{501}{250(n + 1)}$ and $d_{\mathrm{gap}} := \widehat{D}_v(0) = (2\eta + 2\varepsilon_{\mathrm{tail}})\delta_0 = \frac{2}{250(n + 1)}$, and scale-invariant $\ell^1$ Fourier bounds (uniform in $n \ge 2$):
   $$A_U \;:=\; \sum_{|m| \le H_n} |\widehat{U}_v(m)| \;<\; 8, \qquad A_D \;:=\; \sum_{|m| \le H_n} |\widehat{D}_v(m)| \;\le\; 2 A_U \;<\; 16.$$
2. **Zero-Wing Degree-5 Dispersion Bound:**
   $$\int_J W(t)\,\mathbf{1}_{G_V(\delta_0)}(t)\,dt \;\ge\; \Phi_5(n, k) \;-\; \mathcal{E}_5^{W}(V_{\mathrm{fast}};\; \delta_0, \eta, H_n),$$
   where the pure-polynomial independent main term
   $$\Phi_5(n, k) \;:=\; 1 - \sum_{r = 1}^5 (-1)^{r - 1}\binom{k}{r} u_0^r \;-\; \sum_{r \in \{2, 4\}} r\binom{k}{r} d_{\mathrm{gap}}\,u_0^{r - 1}$$
   satisfies **$\Phi_5(n, k) > \frac{1}{30}$ for EVERY $n \ge 2$ and EVERY $0 \le k \le n$**, and the band-limited 5-body dispersion error is
   $$\mathcal{E}_5^{W}(V_{\mathrm{fast}};\; \delta_0, \eta, H_n) \;:=\; \sum_{r = 1}^5 \sum_{1 \le i_1 < \dots < i_r \le k} \sum_{h \in [-H_n, H_n]^r \setminus \{0\}} \left(\prod_{a = 1}^r |\widehat{U}(h_a)|\right)\left|\widehat{W}\!\left(\sum_{a = 1}^r h_a v_{i_a}\right)\right|$$
   $$+\; \sum_{r \in \{2, 4\}} \sum_{1 \le i_1 < \dots < i_r \le k} \sum_{b = 1}^r \sum_{h \in [-H_n, H_n]^r \setminus \{0\}} \left(|\widehat{D}(h_b)|\prod_{a \ne b} |\widehat{U}(h_a)|\right)\left|\widehat{W}\!\left(\sum_{a = 1}^r h_a v_{i_a}\right)\right|.$$

**Proof.**
**(1) Tail truncation and $\ell^1$ norm:** Using $\pi > \frac{157}{50} \implies \pi^4 > 97.21 > 96 \implies \frac{18}{\pi^4} < \frac{3}{16}$,
$$\|S^\pm - S_{\le H_n}^\pm\|_\infty \;\le\; \sum_{|m| > H_n} |\widehat{S}^\pm(m)| \;\le\; \frac{54}{\pi^4 \eta^3 \delta_0^3}\int_{H_n}^\infty \frac{du}{u^4} \;=\; \frac{18}{\pi^4 \eta^3 (\delta_0 H_n)^3} \;<\; \frac{3}{16\,\eta^3 (\delta_0 H_n)^3} \;\le\; \varepsilon_{\mathrm{tail}}\,\delta_0$$
for $H_n = \lceil 2272\,(n + 1)^{4/3}\rceil$ (since $\frac{3}{16}\cdot 500^4 = 1.171875 \times 10^{10} < 2272^3 = 1.172802 \times 10^{10}$). Thus $L_v \le S^- \le \mathbf{1}_{B(v;\delta_0)} \le S^+ \le U_v$ pointwise, and $D_v = U_v - L_v \ge U_v - \mathbf{1}_{B(v;\delta_0)} \ge 0$.

For $A_U$: split $|m|$ at $M_a := \lfloor \frac{1}{2\delta_0} \rfloor$ and $M_b := \lfloor \frac{3}{\pi\eta\delta_0} \rfloor$. Since $n \ge 2 \implies \frac{1}{2\delta_0} \ge \frac{3}{2}$, we have $M_a \ge 1$ and $M_a \ge \frac{1}{4\delta_0}$ (using $\lfloor x \rfloor \ge x/2$ for $x \ge 1$), while $\frac{3}{\pi\eta\delta_0} > 1432 \implies M_b \ge \frac{99}{100}\frac{3}{\pi\eta\delta_0}$. Summing the four ranges:
- $m = 0$: $u_0 \le \frac{501}{750}$;
- $1 \le |m| \le M_a$: $\le 2 M_a (2 + \eta)\delta_0 \le 2 + \eta$;
- $M_a < |m| \le M_b$: $\le \frac{2}{\pi}\sum_{m=M_a+1}^{M_b}\frac{1}{m} < \frac{2}{\pi}\ln\frac{M_b}{M_a} \le \frac{2}{\pi}\ln\frac{12}{\pi\eta} < \frac{16}{\pi}$ (since $e^8 > 2980 > \frac{6000}{\pi}$);
- $|m| > M_b$: $\le \frac{18}{\pi^4\eta^3 (\delta_0 M_b)^3} \le \frac{2}{3\pi}(\frac{100}{99})^3$.

Using $\pi > \frac{157}{50}$, the sum is $\le 7.98435 < 8$, and $A_D \le A_U + A_L \le 2 A_U < 16$ (Check 1).

**(2) Two-line elementary-symmetric telescoping & symbolic positivity:** Set $y_i := \mathbf{1}_{B(v_i;\delta_0)}(t) \in \{0, 1\}$, $u_i := U_{v_i}(t) \ge y_i \ge 0$, and $d_i := D_{v_i}(t) \ge u_i - y_i \ge 0$. For every $1 \le r \le 5$ and every $r$-tuple $i_1 < \dots < i_r$:
$$0 \;\le\; u_{i_1}\cdots u_{i_r} - y_{i_1}\cdots y_{i_r} \;=\; \sum_{b=1}^r y_{i_1}\cdots y_{i_{b-1}}(u_{i_b} - y_{i_b}) u_{i_{b+1}}\cdots u_{i_r} \;\le\; \sum_{b=1}^r d_{i_b}\prod_{a \ne b} u_{i_a}.$$
Summing over $1 \le i_1 < \dots < i_r \le k$ gives $0 \le e_r(U) - \binom{M_{\delta_0}}{r} \le \sum_{j=1}^k D_{v_j} e_{r-1}(U_{\setminus j})$ — with **zero repeated runner indices**. Substituting upper bounds $\binom{M}{r} \le e_r(U)$ for odd $r \in \{1, 3, 5\}$ and lower bounds $\binom{M}{r} \ge e_r(U) - \sum_j D_{v_j} e_{r-1}(U_{\setminus j})$ for even $r \in \{2, 4\}$ into $\mathbf{1}_{M = 0} \ge Q_5(M)$, multiplying by $W(t) \ge 0$, and expanding each band-limited product in Fourier series separates the $h = 0$ main term $\Phi_5(n, k)$ from the $h \ne 0$ dispersion error $\mathcal{E}_5^W$.

Finally, for $k = 0$, $\Phi_5(n, 0) = 1 > \frac{1}{30}$; for $k = 1$ ($n \ge 2$), $\Phi_5(n, 1) \ge 1 - \frac{501}{750} = \frac{83}{250} > \frac{1}{30}$; and for all $k \ge 2, n \ge k$, setting $k = 2 + j$ ($j \ge 0$) and $n + 1 = 3 + j + m$ ($m \ge 0$) expresses $(\Phi_5(n, k) - \frac{1}{30})(n + 1)^5$ as a degree-5 bivariate polynomial in $(j, m)$ whose **all 21 coefficients are strictly positive** (verified in pure `Fraction` in Check 1, minimum coefficient $+0.005235 > 0$). $\square$

---

## 3. Theorem 2: Unconditional Full-LRC Dispersion Theorems & Flat-Ratio Non-Lacunary Family

### Theorem 2A (Pure-Circle 5-Body Non-Resonance Full-LRC Theorem)
Let $n \ge 2$ and $H_n := \lceil 2272\,(n + 1)^{4/3}\rceil$. If $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ has **no** nonzero 5-body integer syzygy
$$\sum_{a = 1}^r h_a v_{i_a} \;=\; 0 \qquad (1 \le r \le 5,\;\; 1 \le i_1 < \dots < i_r \le n,\;\; h \in [-H_n, H_n]^r \setminus \{0\}),$$
then
$$g_V\!\left(\frac{1}{n + 1}\right) \;>\; \frac{1}{30} \quad\Longrightarrow\quad \mathrm{ML}(V) \;>\; \frac{1}{n + 1}.$$

**Proof.** Apply Theorem 1 with $V_{\mathrm{slow}} = \emptyset$ and $W \equiv 1$ on $\mathbb{T}$. Since $\widehat{W}(\xi) = \mathbf{1}_{\xi = 0}$, every term in $\mathcal{E}_5^1$ vanishes identically, leaving $g_V(\frac{1}{n + 1}) \ge \Phi_5(n, n) > \frac{1}{30}$. $\square$

### Corollary 2.1 (Unconditional Full-LRC for Arbitrarily Flat Non-Lacunary, Non-GAP Sets $v_n/v_1 \to 1$)
For any $n \ge 2$, choose any positive integers $b_1 < \dots < b_n$ with $b_{j + 1} > 4 H_n b_j$ ($1 \le j \le n - 1$) and any shift $M > 5 H_n b_n$, and set
$$V \;:=\; \{M + b_1,\; M + b_2,\; \dots,\; M + b_n\}.$$
Then $1 < \frac{v_n}{v_1} < 1 + \frac{1}{5 H_n} \to 1$ (evading all lacunary ratio theorems and low-dimensional GAPs), yet $V$ has **zero** 5-body syzygies up to height $H_n$ and unconditionally satisfies $g_V(\frac{1}{n + 1}) > \frac{1}{30}$ and $\mathrm{ML}(V) > \frac{1}{n + 1}$.

**Proof.** Suppose $\sum_{a=1}^r h_a(M + b_{i_a}) = 0$ with $1 \le r \le 5$ and $h \in [-H_n, H_n]^r \setminus \{0\}$. Since $|\sum_{a=1}^r h_a b_{i_a}| \le 5 H_n b_n < M$, we must have $\sum_{a=1}^r h_a = 0$ and hence $\sum_{a=1}^r h_a b_{i_a} = 0$. Letting $m = \max\{a : h_a \ne 0\}$ gives $b_{i_m} \le |h_m| b_{i_m} = |\sum_{a=1}^{m-1} h_a b_{i_a}| \le 4 H_n b_{i_m - 1} < b_{i_m}$, contradiction. Theorem 2A concludes. $\square$

### Theorem 2B (Windowed 5-Body Dispersion Behind Arbitrary Slow Sets $V_{\mathrm{slow}}$)
Let $V = V_{\mathrm{slow}} \cup V_{\mathrm{fast}}$ ($|V| = n \ge 2$, $|V_{\mathrm{fast}}| = k \le n$), and suppose $V_{\mathrm{slow}}$ leaves a disjoint safe gap $J = (L, R)$ of width $|J| > 0$. If every nonzero 5-body linear combination of $V_{\mathrm{fast}}$ of height $\le H_n$ satisfies
$$\left|\sum_{a = 1}^r h_a v_{i_a}\right| \;\ge\; \Delta_{\mathrm{lin}} \;\ge\; \frac{21\,k^{5/4}}{|J|} \qquad (1 \le r \le 5,\;\; 1 \le i_1 < \dots < i_r \le k,\;\; h \in [-H_n, H_n]^r \setminus \{0\}),$$
then equipping $J$ with the cubic $B$-spline density $W_J(t) := (\frac{4}{|J|}\mathbf{1}_{[-|J|/8, |J|/8]})^{*4}(t - \frac{L + R}{2})$ yields $\int_J W_J(t)\,\mathbf{1}_{G_V(\delta_0)}(t)\,dt > 0$ and hence $\mathrm{ML}(V) > \frac{1}{n + 1}$.

**Proof.** By $\pi^4 > (157/50)^4 > 96$, $|\widehat{W}_J(\xi)| = |\frac{\sin(\pi\xi |J|/4)}{\pi\xi |J|/4}|^4 \le \frac{256}{\pi^4 |J|^4 |\xi|^4} < \frac{8}{3 |J|^4 |\xi|^4}$ for all $\xi \ne 0$. Applying Theorem 1(1)–(2) with $A_U < 8$, $A_D < 16$, and $\binom{k}{r} \le \frac{k^r}{r!}$:
$$\mathcal{E}_5^{W_J} \;<\; \frac{8}{3\,|J|^4 \Delta_{\mathrm{lin}}^4}\left(\sum_{r=1}^5 \frac{(8 k)^r}{r!} + \sum_{r \in \{2, 4\}} \frac{2 r\,(8 k)^r}{r!}\right) \;\le\; \frac{8}{3\,|J|^4 \Delta_{\mathrm{lin}}^4}\cdot \frac{10312}{5}\,k^5 \;<\; \frac{1}{30} \;<\; \Phi_5(n, k)$$
whenever $\Delta_{\mathrm{lin}} \ge \frac{21\,k^{5/4}}{|J|}$ (since $30 \cdot \frac{8}{3} \cdot \frac{10312}{5} = 164992 < 21^4 = 194481$, verified in Check 1). $\square$

---

## 4. Theorem 3: Zero-Wing Exact Window Sieves $Q_5^W, Q_7^W$ & Structure vs. Dispersion Dichotomy

For any safe gap $J = (L, R)$ of $V_{\mathrm{slow}}$, any probability density $W \ge 0$ supported on $J$ (in particular flat $W = \frac{1}{|J|}\mathbf{1}_J$ or Fejér triangle $\Lambda_J(t) = \frac{2}{|J|}(1 - \frac{2|t - t_J|}{|J|})$), and any odd $2d + 1 \ge 5$:
$$\int_J W(t)\,\mathbf{1}_{G_V(\delta_0)}(t)\,dt \;\ge\; Q_{2d+1}^W(V_{\mathrm{fast}};\; J;\; \delta_0) \;:=\; \int_J W(t)\,Q_{2d+1}\!\big(M_{\delta_0}^{V_{\mathrm{fast}}}(t)\big)\,dt,$$
with **zero wing penalty** and **zero dilation**. Combined with PR #51–#53, this establishes a concrete full-LRC dichotomy for fast clusters $V_{\mathrm{fast}}$:
- **Structured Half (High Additive Energy $E_4$, APs / $D$-GAPs):** Resonant anchors break $Q_5^W$, while Farey / Bézout / Cubic-$B$-Spline latent-torus unwrapping (PR #51–#53) collapses $M_{s\delta_0} \le 6$ and makes $\mathcal{D}_6^{\mathrm{loc}}$ bit-exact.
- **Dispersed Half (Low Additive Energy $E_4$, Polynomial / Prime / Random / Flat-Sparse):** No low-dimensional GAP anchor exists, while zero-wing $Q_5^W$ (and Theorems 1–2) certifies $\mathrm{ML}(V) > \frac{1}{n + 1}$ directly.

---

## 5. Theorem 4: Pure-`Fraction` Verification & Honest Dichotomy Boundaries (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_dispersion_five_body_nonresonance_and_window_q5_lrc.py` pass under `python3 -W error` in `~5.5s` with zero floating-point trust:

- **Check 1 (Symbolic Positivity & All Pure-Rational Constants):** Verified all `21/21` bivariate coefficients of $(\Phi_5(n, k) - \frac{1}{30})(n + 1)^5$ strictly positive (`min = +0.005235`) for all $k \ge 2, n \ge k$, plus $\frac{18}{\pi^4} < \frac{3}{16}$, $\frac{256}{\pi^4} < \frac{8}{3}$, $A_U(\frac{1}{500}) \le 7.98435 < 8$, and $164992 < 21^4$.
- **Check 2 (Corollary 2.1 Flat-Ratio Sets & Direct $Q_5$):** Verified Corollary 2.1 at `n = 6` (`H_6 = 30424`, $v_6/v_1 = 1 + 6.57 \times 10^{-6} < 1.00001$) and direct zero-wing flat + Fejér-triangle $Q_5$ on concrete flat-sparse sets (`n = 8` ratio `< 1.002`: `+0.023176`; `n = 12` ratio `< 1.005`: `+0.283901`).
- **Check 3 (Zero-Wing $Q_5$ & Fejér-Triangle $Q_5^{\Lambda_J}$ on 6 Extreme Non-GAP Adversaries):** `6/6` pass strictly at full LRC with zero wings & zero dilation, recovering `68%–96.6%` of exact lonely measure (`Rand40`: `Q5 = +0.12026 / g = 0.15778`; `Rand50`: `+0.10648 / 0.15558`; `Quadratic 10k+a^2`: `+0.12429 / 0.15349`; `Cubic 10k+a^3`: `+0.15849 / 0.17183`; `Primes >= 10000`: `+0.15426 / 0.15972`; `Twin-2D-GAP conflict`: `+0.12489 / 0.13527`).
- **Check 4 (Additive 4-Body Energy Contrast $E_4$, $k = 40$):** Exact `E_4(AP) = 42680` vs `Primes = 13564` (`3.1x` lower), `Quadratic = 4564` (`9.4x` lower; `28x` lower off-diagonal), and `Cubic = 3240` (`13.2x` lower; `494x` lower off-diagonal).
- **Check 5 (40-Case Non-GAP Batch):** `40/40` reproducible random/quadratic/two-cloud/prime fast clusters pass strictly under **both** flat $Q_5$ and Fejér-triangle $Q_5^{\Lambda_J}$ on interior safe sub-windows (avoiding exact $t = \frac{1}{2}$ parity resonance).
- **Check 6 (Honest Dichotomy Boundaries & Unwrapping Recoveries):**
  - **Boundary A:** Resonant AP `1 + {1000 + 29k : k = 0..18}` at `2/29` breaks $Q_5$ sharply (`flat = -139.69`, `tri = -276.11`, `maxM = 19`) — immediately recovered by PR #51 Farey AP band (`D6 = +0.000046`, `maxM = 4 <= 4`).
  - **Boundary B:** Resonant 2D-GAP `1 + {5000 + 17a + 71b : 7x6}` at `1/17` breaks $Q_5$ (`flat = -2.25`, `tri = -1.49`, `maxM = 13`) — immediately recovered by PR #52 Bézout band at `34/71` (`D6 = +0.0000052`, `maxM = 6 <= 6`).

---

## 6. Sharp Open Frontier Question

> **Open Question (Bridging Quantitative Additive Energy $E_4 / E_5$ Directly to $\mathcal{E}_5^{W_J}$):** Theorem 2A/2B currently requires **zero** nonzero 5-body syzygies (or separation $\Delta_{\mathrm{lin}} \ge \frac{21 k^{5/4}}{|J|}$) up to height $H_n = \lceil 2272(n+1)^{4/3}\rceil$, whereas Checks 3–5 show empirically that $Q_5^{W_J} > 0$ already holds whenever $V_{\mathrm{fast}}$ merely has **small** 4-/5-body additive energy (like squares, cubes, primes, or random sets, which do have many low-height linear relations). Can an inverse theorem (Freiman–Ruzsa / Balog–Szemerédi–Gowers applied to the 5-body correlation sum $\mathcal{E}_5^{W_J}$) prove that **every** fast cluster failing $Q_5^{W_J} > 0$ across all safe shifts must contain a large dense $D$-GAP amenable to PR #52/#53 latent-torus unwrapping?
