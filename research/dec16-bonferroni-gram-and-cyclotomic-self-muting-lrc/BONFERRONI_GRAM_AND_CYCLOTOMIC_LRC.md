# Exact Toeplitz–Hankel Bonferroni-Gram Matrices $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta_0)$ and the Universal 3-Cosine Cyclotomic Self-Muting Measure $d\nu_{12}$

**Date:** 2026-12-16  
**Branch:** `research/dec16-bonferroni-gram-and-cyclotomic-self-muting-lrc`  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) target $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t; \delta) = 0\}$.

---

## Claim Status Summary

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| **Theorem 1** (Exact Toeplitz–Hankel Bonferroni-Gram Matrix $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta)$ & Szegő–Fejér–Riesz Completeness) | `HYPOTHESIS` (unreviewed analytic proof; exact algebraic identity `REPRODUCED` in Check 1A) | Holds for **all** finite $V, \mathcal{F} \subset \mathbb{Z}_{>0}$, $\delta \in (0, \frac{1}{2})$, $b > 0$. Strictly strengthens PR #63's $Q_{\mathcal{F}}$ by replacing $1 - M_V$ with $P_5^{(b)}(M_V)$. |
| **Theorem 2** (Universal $V$-Independent 3-Cosine Cyclotomic Measure $d\nu_{q_*}$ & Simultaneous 6th-Order Divisor-Rational Spike Annihilation) | `HYPOTHESIS` (unreviewed analytic proof; exact trigonometric identity & spike bound $\le 2.35\times 10^{-14}$ `REPRODUCED` in Checks 1B & 2) | Holds for **all** $V \subset \mathbb{Z}_{>0}$: $d\nu_{12}(t) = \frac{16}{5}\sin^6(12\pi t)\,dt$ has degree only $36$ (3 cosines) yet annihilates every collision spike at $a/q$ ($q \mid 12$: $0, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \frac{1}{6}, \frac{1}{12}$) to 6th order. |
| **Theorem 3** (Pure-Integer Certification of All 12 Unpartitioned Families Under ONE Fixed $V$-Independent Measure $d\nu_{12}$) | `REPRODUCED` (zero-float-trust pure-`int` certification in `2.62s`, Check 3; independent witnesses Check 5) | **One** fixed 3-cosine measure $d\nu_{12} + P_5^{(8)}$ certifies **12/12** unpartitioned families simultaneously (`AP`, `2D/3D/4D-GAP`, `Rand 6%`, **`10 AP(210)+10 Wills`**, `Tangled`, `4-Quads`, `Doubling`, `Lacunary 2^k`, **`Primes (25)`**, and **`Almost-Wills {1..19, 21}`**!). |
| **Theorem 4** (Canonical-Bank $\mathbf{B}_V^{(8)}$ Spectral Certifications on $\mathcal{F} = V$ Alone) | `REPRODUCED` (pure-`int` Rayleigh certifications in Check 4; witnesses Check 5) | Certifies **all 12/12** families strictly $> 0$ on the canonical bank $\mathcal{F} = V$ alone (boosting margins $3\times$–$8\times$ over $d\nu_{12}$, up to $+0.484$ on AP and $+0.432$ on Primes, with zero sumset/expanded bank search!). |
| **Honest Boundaries & Open Questions** | `REPRODUCED` (Check 6) / `OPEN QUESTION` | Preserves tight `Wills {1..15}` and `{1..20}` ($< 0$, $g = 0$), high-$n$ `Almost-Wills {1..29, 31}` boundary ($< 0$ at fixed $q_*=12$ / bank $V$), and $q_*=60$ small-$t$ overshoot (`-1.101`). |

---

## 1. Motivation: Removing $V$-Dependent Frequency Explosion and Upgrading $Q_{\mathcal{F}}$ to $\mathbf{B}_{\mathcal{F}}^{(b)}$

In PR #63 (`research/dec16-spectral-odd-quadrature-and-sumrich-fusion-lrc`), the Odd-Quadrature Gram matrix $Q_{\mathcal{F}}(V; \delta_0)$ characterized $g_V(\delta_0) > 0$ via $\lambda_{\min}(Q_{\mathcal{F}}) < 1$, which failed on $\mathcal{F} = V$ for sparse, random, lacunary, 3D/4D-GAP, doubling, and Almost-Wills sets. In PR #65 (`research/dec16-tuned-root-bonferroni-and-self-muting-quadrature-lrc`), unweighted self-muting quadrature $d\mu_{\sin^3, V} + P_5^{(8)}$ certified 12 unpartitioned families, but still used a $V$-dependent measure with $O(n^2)$ harmonics and failed on `10 AP(210)+10 Wills` and `Almost-Wills {1..19, 21}`.

Here we introduce two complementary objects that close **every** one of those remaining 12 unpartitioned benchmarks simultaneously:
1. The **Exact Toeplitz–Hankel Bonferroni-Gram Matrix** $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta_0)$, which directly maximizes $\mathbb{E}_{\mu_{w,1}}[P_5^{(b)}(M_V)]$ over odd trigonometric weights $w \in \mathbb{R}^{|\mathcal{F}|}$ and works on $\mathcal{F} = V$ alone across all 12 families.
2. The **Universal $V$-Independent 3-Cosine Cyclotomic Measure** $d\nu_{12}(t) = \frac{16}{5}\sin^6(12\pi t)\,dt$, which uses **zero** $V$-dependent weights, has **only 3 cosines** ($k = 12, 24, 36$), annihilates every small-denominator rational collision spike $a/q$ ($q \mid 12$) to 6th order, and certifies all 12 families strictly $> 0$ in `2.62s` of pure integer arithmetic!

---

## 2. Theorem 1: Exact Toeplitz–Hankel Bonferroni-Gram Matrix $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta)$ (`HYPOTHESIS`)

Fix any finite $V, \mathcal{F} \subset \mathbb{Z}_{>0}$, $\delta \in (0, \frac{1}{2})$, and $b > 0$. Let $f_b(t) := P_5^{(b)}(M_V(t; \delta)) = \frac{(1-M_V)(2-M_V)(3-M_V)(b-M_V)^2}{6b^2} \le \mathbf{1}_{M_V = 0}$.

Since $M_V(-t; \delta) = M_V(t; \delta)$ is even and piecewise-constant on $\mathbb{T}$, $f_b$ is even and piecewise-constant on $\mathbb{T}$, with exact cosine Fourier coefficients $\widehat{f_b}(k) := \int_{\mathbb{T}} f_b(t)\cos(2\pi k t)\,dt$. Define the real symmetric $|\mathcal{F}| \times |\mathcal{F}|$ **Bonferroni-Gram Matrix**:
$$\big(\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta)\big)_{u, v} := \widehat{f_b}(|u - v|) - \widehat{f_b}(u + v) \qquad (u, v \in \mathcal{F}).$$

### Theorem 1 (Exact Even-Symmetry Fourier Formula, Rayleigh–Ritz Certificate, and Szegő Completeness)
1. **Exact Half-Interval Fourier Formula:** Let $0 < x_1 < \dots < x_r < \frac{1}{2}$ be the jump points of $f_b$ strictly inside $(0, \frac{1}{2})$ with jump heights $\Delta f_b(x_j) := f_b(x_j^+) - f_b(x_j^-)$. Then
   $$\widehat{f_b}(0) = f_b(\tfrac{1}{2}^-) - 2\sum_{j=1}^r \Delta f_b(x_j)\,x_j, \qquad \widehat{f_b}(k) = -\frac{1}{\pi k}\sum_{j=1}^r \Delta f_b(x_j)\sin(2\pi k x_j) \quad (k \ge 1).$$
2. **Exact Rayleigh–Ritz Identity & Pure-Integer Certificate:** For every $w \in \mathbb{R}^{|\mathcal{F}|} \setminus \{0\}$ with $S_w(t) = \sum_{u \in \mathcal{F}} w_u \sin(2\pi u t)$ and $d\mu_{w,1} = \frac{2}{\|w\|_2^2}S_w^2\,dt$,
   $$\mathbb{E}_{\mu_{w,1}}\!\Big[P_5^{(b)}\big(M_V(\cdot; \delta)\big)\Big] = \frac{w^\top \mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta)\,w}{\|w\|_2^2}.$$
   In particular, any integer vector $w \in \mathbb{Z}^{|\mathcal{F}|} \setminus \{0\}$ with $w^\top \mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta_0)\,w > 0$ certifies $g_V(\delta_0) > 0$.
3. **Szegő–Fejér–Riesz Completeness Converse:** For $\mathcal{F}_K := \{1, 2, \dots, K\}$,
   $$\lim_{K \to \infty} \lambda_{\max}\!\Big(\mathbf{B}_{\mathcal{F}_K}^{(b)}(V; \delta)\Big) = \operatorname*{ess\,sup}_{t \in \mathbb{T}} P_5^{(b)}\big(M_V(t; \delta)\big) = \begin{cases} 1 & \text{if } g_V(\delta) > 0, \\ \le 0 & \text{if } g_V(\delta) = 0. \end{cases}$$

*Proof.* By evenness, $\widehat{f_b}(k) = 2\int_0^{1/2} f_b(t)\cos(2\pi k t)\,dt$. Integrating piecewise on each subinterval $(x_j, x_{j+1})$ using $\int \cos(2\pi k t)\,dt = \frac{\sin(2\pi k t)}{2\pi k}$ and summing by parts — noting $\sin(0) = \sin(\pi k) = 0$ — gives (1). Identity (2) follows from $2\sin(2\pi u t)\sin(2\pi v t) = \cos(2\pi(u-v)t) - \cos(2\pi(u+v)t)$ and $\int_{\mathbb{T}} 2 S_w^2 = \|w\|_2^2$. For (3), since $f_b \le \mathbf{1}_{M_V=0} \le 1$, $\lambda_{\max}(\mathbf{B}_{\mathcal{F}_K}^{(b)}) \le 1$, and $\le 0$ whenever $g_V(\delta) = 0$. Conversely, if $g_V(\delta) > 0$, let $Z_+ := \{t \in (0, \frac{1}{2}) : M_V(t; \delta) = 0\}$ ($\operatorname{meas}(Z_+) = \frac{1}{2}g_V(\delta) > 0$) and $h := \mathbf{1}_{Z_+} - \mathbf{1}_{-Z_+} \in L^2_{\mathrm{odd}}(\mathbb{T})$. Then $\int_{\mathbb{T}} f_b h^2 / \|h\|_2^2 = 1$; since $f_b$ is bounded on $\mathbb{T}$ and partial Fourier sine sums $S_{w^{(K)}} \to h$ in $L^2(\mathbb{T})$, $\int f_b S_{w^{(K)}}^2 / \|S_{w^{(K)}}\|_2^2 \to 1$. $\square$

---

## 3. Theorem 2: Universal $V$-Independent 3-Cosine Cyclotomic Measure $d\nu_{q_*}$ (`HYPOTHESIS` + `REPRODUCED`)

For any integer $q_* \ge 1$, define the $V$-independent 3-cosine probability measure on $\mathbb{T}$:
$$d\nu_{q_*}(t) := \frac{16}{5}\sin^6(\pi q_* t)\,dt = \left(1 - \frac{3}{2}\cos(2\pi q_* t) + \frac{3}{5}\cos(4\pi q_* t) - \frac{1}{10}\cos(6\pi q_* t)\right) dt.$$

### Theorem 2 (Exact 3-Term Antiderivative, 6th-Order Divisor-Rational Annihilation, and Fixed-Degree Non-Resonance)
1. **Exact 3-Cosine Evaluation:** With $F_{q_*}(x) := x - \frac{3\sin(2\pi q_* x)}{4\pi q_*} + \frac{3\sin(4\pi q_* x)}{20\pi q_*} - \frac{\sin(6\pi q_* x)}{60\pi q_*}$,
   $$\mathbb{E}_{\nu_{q_*}}\big[f_b(M_V)\big] = f_b(\tfrac{1}{2}^-) - 2 \sum_{x \in (0, 1/2)} \Delta f_b(x)\,F_{q_*}(x).$$
2. **Simultaneous 6th-Order Annihilation of Every Divisor Rational:** For **every** rational $t_0 = \frac{a}{q}$ with $q \mid q_*$ (for $q_* = 12$: $0, \frac{1}{2}, \frac{1}{3}, \frac{2}{3}, \frac{1}{4}, \frac{3}{4}, \frac{1}{6}, \frac{5}{6}$, and all $\frac{a}{12}$!), since $q_* t_0 \in \mathbb{Z}$ we have $|\sin(\pi q_*(t_0 + u))| = |\sin(\pi q_* u)| \le \pi q_* |u|$, so on $[t_0 - h, t_0 + h]$:
   $$\nu_{q_*}\big([t_0 - h, t_0 + h]\big) \le \frac{32}{35}(\pi q_*)^6 h^7.$$
3. **Fixed-Degree Non-Resonance Corollary:** Because $\operatorname{deg}(d\nu_{q_*}) = 3 q_*$ ($= 36$ for $q_* = 12$, completely independent of $V$ and $n$!), any Block-Bonferroni family $V = \bigsqcup_{a=1}^q u_a \cdot S_a$ satisfying $u_1 > 3 q_*$ and $u_{a+1} > H_R \sum_{i \le a} u_i + 3 q_*$ is **100% orthogonal** to all nonzero harmonics of $d\nu_{q_*}$, yielding $\mathbb{E}_{\nu_{q_*}}[P_5^{(b)}(M_V)] \ge L_{1/2}^{(b)}(\Lambda) - E_{\mathrm{tail}}$ for $b \in \{5, 6, 7, 8\}$ (via PR #65 Theorem 2) without any $V$-dependent frequency blowup.

*Proof.* Immediate from $\sin^6(\theta) = \frac{10 - 15\cos(2\theta) + 6\cos(4\theta) - \cos(6\theta)}{32}$, $F_{q_*}(\frac{1}{2}) = \frac{1}{2}$, and integrating $\frac{16}{5}(\pi q_* |u|)^6$ over $[-h, h]$. $\square$

In Check 2 (`REPRODUCED`), on the 36-runner 4D-GAP ($h = \frac{1}{37 \cdot 267}$), at **every** $a/q$ with $q \mid 12$:
$$\nu_{12}\big([t_0 - h, t_0 + h]\big) \le \mathbf{2.93 \times 10^{-19}}, \qquad \big|P_5^{(8)}(36)\big|\cdot \nu_{12}\big([t_0 - h, t_0 + h]\big) \le \mathbf{2.35 \times 10^{-14}}!$$

---

## 4. Theorems 3 & 4: Pure-Integer Certifications Across All 12 Unpartitioned Families (`REPRODUCED`)

Certified strictly in pure Python `int` and `fractions.Fraction` interval arithmetic (`python3 -W error`, zero floating-point trust; all 12 families under $d\nu_{12}$ run in `2.62s` total! Checks 3–5):

| Unpartitioned Speed Family $V$ | $n$ | **Fixed 3-Cosine $d\nu_{12} + P_5^{(8)}$ (Zero Tuning!)** | **Canonical-Bank $\mathbf{B}_V^{(8)}$ ($\mathcal{F} = V$ Alone!)** | Independent Witness $t_*$ |
| --- | --- | --- | --- | --- |
| `AP {100..115}` | $16$ | $\mathbf{[+0.060484, +0.060484]} > 0$ | $\mathbf{[+0.484335, +0.484337]} > 0$ | $1/24$ ($\min = 1/6$) |
| `2D-GAP 5x5` | $25$ | $\mathbf{[+0.094583, +0.094583]} > 0$ | $\mathbf{[+0.297911, +0.297918]} > 0$ | $1/31$ ($\min = 3/31$) |
| `3D-GAP 3x3x3` | $27$ | $\mathbf{[+0.099072, +0.099072]} > 0$ | $\mathbf{[+0.285453, +0.285463]} > 0$ | $1/31$ ($\min = 2/31$) |
| `4D-GAP 3x3x2x2` | $36$ | $\mathbf{[+0.072779, +0.072780]} > 0$ | $\mathbf{[+0.273027, +0.273078]} > 0$ | $1/39$ ($\min = 5/39$) |
| `Rand n=24 p=0.06` ($94\%$ deleted!) | $24$ | $\mathbf{[+0.093105, +0.093105]} > 0$ | $\mathbf{[+0.178868, +0.178879]} > 0$ | $1/26$ ($\min = 1/13$) |
| **`10 AP(210)+10 Wills`** | $20$ | $\mathbf{[+0.077074, +0.077074]} > 0$ | $\mathbf{[+0.402764, +0.402767]} > 0$ | $15/32$ ($\min = 1/16$) |
| `Tangled 3-layer [10..60]` | $20$ | $\mathbf{[+0.094383, +0.094383]} > 0$ | $\mathbf{[+0.464088, +0.464089]} > 0$ | $1/31$ ($\min = 2/31$) |
| `4-Quads 4 scales` | $16$ | $\mathbf{[+0.113755, +0.113755]} > 0$ | $\mathbf{[+0.434751, +0.434752]} > 0$ | $5/18$ ($\min = 1/9$) |
| `Doubling 8 wide pairs` | $16$ | $\mathbf{[+0.151331, +0.151331]} > 0$ | $\mathbf{[+0.399020, +0.399020]} > 0$ | $2/19$ ($\min = 2/19$) |
| `Lacunary 2^k` | $10$ | $\mathbf{[+0.166425, +0.166426]} > 0$ | $\mathbf{[+0.375717, +0.375718]} > 0$ | $3/11$ ($\min = 1/11$) |
| **`Primes (25)`** | $25$ | $\mathbf{[+0.097503, +0.097503]} > 0$ | $\mathbf{[+0.431943, +0.431946]} > 0$ | $1/26$ ($\min = 1/26$) |
| **`Almost-Wills {1..19, 21}`** | $20$ | $\mathbf{[+0.003735, +0.003735]} > 0$ | $\mathbf{[+0.000764, +0.000765]} > 0$ | $22/63$ ($\min = 1/21$) |

Notably, **both** `10 AP(210)+10 Wills` (which failed PR #65's unweighted $\sin^3$) **and** `Almost-Wills {1..19, 21}` (which failed PR #63 on $\mathcal{F} = V$ and PR #65) certify strictly $> 0$ under BOTH the fixed 3-cosine measure $d\nu_{12}$ AND canonical-bank $\mathbf{B}_V^{(8)}$ ($\mathcal{F} = V$ alone)!

---

## 5. Honest Boundaries, Preserved Limitations, and Open Questions

1. **Tight Zero-Measure Converse (`REPRODUCED`, Check 6A):** Both tight `Wills {1..15}` (`dnu_12 <= -0.000184`, `B_V^(8) <= -0.000039`) and tight `Wills {1..20}` (`dnu_12 <= -0.005986`, `B_V^(8) <= -0.003771`) stay strictly $< 0$, matching Theorem 1's Szegő converse with razor-sharp precision.
2. **High-$n$ Almost-Wills Boundary (`REPRODUCED`, Check 6B):** `Almost-Wills {1..29, 31}` ($n = 30$) stays negative under fixed $d\nu_{12}$ (`<= -0.01094`) and canonical bank $\mathbf{B}_V^{(8)}$ (`<= -0.04573`), reflecting that as a sequence approaches a tight set ($g_V \to 0$), resolving the shrinking lonely pocket requires expanding the bank $\mathcal{F}_K$ (as quantified by Theorem 1(3)).
3. **Goldilocks Cyclotomic Trade-Off (`REPRODUCED`, Check 6C):** Raising $q_* = 12$ to $q_* = 60$ fails on `10 AP(210)+10 Wills` (`-1.1011 < -1`), because $(60\pi t)^6 = 5^6(12\pi t)^6$ amplifies the small-$t$ Wills cluster near $t \approx \frac{1}{420}$ by $15{,}625\times$.
4. **Open Question (`OPEN QUESTION`):** Can one prove an unconditional all-$V$ analytic lower bound on $\mathbb{E}_{\nu_{q_*}}[P_5^{(8)}(M_V)]$ (for a small $V$-adapted $q_*$ or fixed $q_* = 12$) by bounding the 3-frequency Fourier correlations at $k \in \{q_*, 2q_*, 3q_*\}$ directly via additive/divisibility energy?

---

## 6. Reproducibility

```bash
python3 -W error research/dec16-bonferroni-gram-and-cyclotomic-self-muting-lrc/check_bonferroni_gram_and_cyclotomic_lrc.py
```

All 6 checks execute in $\approx 57\text{s}$ (`2.6\text{s}` for all 12 families under $d\nu_{12}$) in pure Python standard library (`int`, `fractions.Fraction`) with zero external dependencies and zero floating-point trust in certification.
