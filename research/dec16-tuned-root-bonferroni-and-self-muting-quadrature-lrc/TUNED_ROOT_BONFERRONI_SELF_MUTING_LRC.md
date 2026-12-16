# Tuned-Root Bonferroni Polynomials $P_5^{(b)}(m)$, Exact Universal Simplex Envelopes, and Unified Self-Muting Odd-Quadrature Full LRC

**Date:** 2026-12-16  
**Branch:** `research/dec16-tuned-root-bonferroni-and-self-muting-quadrature-lrc`  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) target $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t; \delta) = 0\}$.

---

## Claim Status Summary

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| **Theorem 1** (Exact Tuned-Root Bonferroni Family $P_5^{(b)}(m)$, $\operatorname{Poisson}(2)$ Optimum at $b = 6$, and $3\times$–$4\times$ Amplified 5-Body Syzygy Tolerance) | `HYPOTHESIS` (unreviewed analytic proof; exact algebraic & binomial identities `REPRODUCED` in Check 1) | Holds for all $m \in \mathbb{Z}_{\ge 0}$ and all $b > 0$. Maximizes $\mathbb{E}_{\mathrm{Pois}(2)}[P_5^{(b)}] = \frac{(b-4)(12-b)}{3b^2}$ uniquely at $b = 6$ ($\frac{1}{9}$, $+66.7\%$ over classical $\Psi_5$'s $\frac{1}{15}$) and boosts 5-body syzygy tolerance by $3.0\times$ ($b=6$) and $4.0\times$ ($b=8$). |
| **Theorem 2** (Exact Pure-`Fraction` 2D Bernstein Universal Simplex Theorem for $P_5^{(b)}$ on $[0, \frac{1}{2}]^q$, $b \in \{5, 6, 7, 8\}$) | `HYPOTHESIS` (analytic reduction; all 40 raw-degree $(5,4)$ 2D Bernstein cells `REPRODUCED` with zero subdivision in Check 2) | Establishes $P_5^{(b)}(p) \ge L_{1/2}^{(b)}(\Lambda)$ on $[0, \frac{1}{2}]^q$ for all $q \ge 1$, $\Lambda \in [0, 2]$, $b \in \{5,6,7,8\}$, with sharp upper cutoff at $b = 9$ (Check 6A). Preserves the exact $\kappa < \frac{1}{2}$ all-$\alpha$ fusion threshold of PR #62–#64. |
| **Theorem 3** (Self-Muting Odd-Quadrature Origin- & Half-Turn-Spike Annihilation) | `HYPOTHESIS` (unreviewed analytic proof; exact `Fraction` spike-reduction bounds `REPRODUCED` in Check 3) | Holds for **all** $V \subset \mathbb{Z}_{>0}$: $4\sin^3(2\pi x)$ and $16\sin^5(2\pi x)$ vanish to order $3$ and $5$ at both $0$ and $\frac{1}{2}$, slashing the 4D-GAP ($n=36$) origin spike from $-65.97$ to $\le 3.06\times 10^{-3}$ ($\sin^3$) and $\le 1.36\times 10^{-6}$ ($\sin^5$, $4.85\times 10^7\times$ reduction!). |
| **Theorem 4** (Unified Single-Formula Pure-Integer Certifications Across 13 Unpartitioned Speed Families) | `REPRODUCED` (zero-float-trust exact integer summation-by-parts in Check 4; independent rational witnesses in Check 5) | **One** fixed degree-$m=1$ formula $\mathbb{E}_{\mu_{\sin^3}}[P_5^{(8)}(M_V)] > 0$ certifies 12 completely diverse unpartitioned families simultaneously (1D-AP, 2D/3D/4D-GAPs, $50\%$ / $20\%$ / $6\%$-dense random sets, tangled 3-layer, 4-quads, wide doubling pairs, lacunary $2^k, 3^k$), plus `Primes (25)` under $\sin^5 + P_5^{(6)}$. |
| **Honest Boundaries & Open Questions** | `REPRODUCED` (Check 6) / `OPEN QUESTION` | Preserves $b = 9$ simplex failure, tight `Wills {1..15}` ($< 0$, $g = 0$), and `10 AP(210)+10 Wills` ($< 0$ under unweighted $\sin^3$, needing PR #63 spectral weights). Analytic all-$V$ proof that $\mathbb{E}_{\mu_{\sin^5}}[P_5^{(b)}] > 0$ without case splits remains open. |

---

## 1. Motivation: Unifying Structured Quadrature and Sparse Dispersion Into One Formula

Across PRs #61–#64, two separate mechanisms handled opposite ends of the speed-set spectrum:
- **Structured / high-energy regime:** odd quadrature measures $d\mu_{D_3, m}$ proved $\mathbb{E}_\mu[M_V] < 1$ on APs, 2D/3D/4D-GAPs, and $12\%$–$100\%$-dense flat sets, but stalled below $12\%$ density (e.g., `Rand 6%-dense` stayed $> 1.11$ in PR #64).
- **Sparse / low-energy regime:** the classical degree-5 Bonferroni polynomial $\Psi_5(m) = \sum_{j=0}^5 (-1)^j \binom{m}{j} = \mathbf{1}_{m=0} - \binom{m-1}{5}\mathbf{1}_{m\ge 6}$ worked in the independent Poisson(2) limit ($+\frac{1}{15}$), but **failed catastrophically** under Lebesgue measure on almost every concrete finite speed set (`-3.8` to `-75.4`!) because of the $-\binom{m-1}{5}$ collision spikes at $t = 0$, $t = \frac{1}{2}$, and $t = \frac{1}{q}$.

In this note we attack **both** defects at their root simultaneously:
1. Replace classical $\Psi_5(m)$ with the **Tuned-Root Bonferroni Family** $P_5^{(b)}(m) = \frac{(1-m)(2-m)(3-m)(b-m)^2}{6b^2}$, which **increases** the independent Poisson(2) margin by up to $+66.7\%$ while slashing the 5-body collision penalty by $3\times$–$5\times$ and damping high-$m$ tails by $6\times$–$70\times$.
2. Integrate $P_5^{(b)}(M_V)$ against the **Self-Muting Odd Quadrature Measure** $d\mu_{\sin^{2r+1}, V}(t) \propto (\sum_{v \in V} \sin^{2r+1}(2\pi v t))^2\,dt$, whose $(2r+1)$-order zeros at **both** $x \in \mathbb{Z}$ and $x \in \mathbb{Z} + \frac{1}{2}$ cause colliding clusters to mute themselves to $O(n^{-(4r+2)})$, annihilating origin and half-turn collision spikes automatically for **all** $V \subset \mathbb{Z}_{>0}$.

---

## 2. Theorem 1: Exact Tuned-Root Bonferroni Family $P_5^{(b)}(m)$ (`HYPOTHESIS` + `REPRODUCED`)

For any real parameter $b > 0$ and integer $m \ge 0$, define
$$P_5^{(b)}(m) := \frac{(1 - m)(2 - m)(3 - m)(b - m)^2}{6 b^2}.$$

### Theorem 1 (Pointwise Bound, Exact Basis Decomposition, and $3\times$–$4\times$ Syzygy Tolerance)
1. **Pointwise Lower Bound:** $P_5^{(b)}(0) = 1$, $P_5^{(b)}(1) = P_5^{(b)}(2) = P_5^{(b)}(3) = P_5^{(b)}(b) = 0$, and $P_5^{(b)}(m) \le \mathbf{1}_{m = 0}$ for **every** $m \in \mathbb{Z}_{\ge 0}$ and every $b > 0$.
2. **Exact Classical-Bonferroni and Binomial Decompositions:** Writing $\Psi_k(m) := \sum_{j=0}^k (-1)^j \binom{m}{j}$,
   $$P_5^{(b)}(m) = \frac{20}{b^2}\,\Psi_5(m) + \frac{4(2b - 9)}{b^2}\,\Psi_4(m) + \frac{(b - 4)^2}{b^2}\,\Psi_3(m) = 1 - \binom{m}{1} + \binom{m}{2} - \binom{m}{3} + \frac{8(b - 2)}{b^2}\binom{m}{4} - \frac{20}{b^2}\binom{m}{5}.$$
3. **Exact Independent Bernoulli and Poisson Expectations:**
   - For independent $X_a \sim \operatorname{Bernoulli}(p_a)$ with $M = \sum_{a=1}^q X_a$ and elementary symmetric polynomials $e_j(p)$,
     $$\mathbb{E}\big[P_5^{(b)}(M)\big] = 1 - e_1(p) + e_2(p) - e_3(p) + \frac{8(b - 2)}{b^2}\,e_4(p) - \frac{20}{b^2}\,e_5(p).$$
   - For $M \sim \operatorname{Poisson}(\Lambda)$,
     $$\mathbb{E}_{\mathrm{Pois}(\Lambda)}\big[P_5^{(b)}(M)\big] = 1 - \Lambda + \frac{\Lambda^2}{2} - \frac{\Lambda^3}{6} + \frac{b - 2}{3 b^2}\,\Lambda^4 - \frac{1}{6 b^2}\,\Lambda^5.$$
   - At the LRC boundary $\Lambda = 2$, this simplifies identically to
     $$\mathbb{E}_{\mathrm{Pois}(2)}\big[P_5^{(b)}(M)\big] = \frac{(b - 4)(12 - b)}{3 b^2} > 0 \quad \Longleftrightarrow \quad b \in (4, 12),$$
     with **unique global maximum** $\frac{1}{9} = 0.11111\dots$ at $b = 6$ ($+66.7\%$ above classical $\Psi_5$'s $\frac{1}{15}$).
4. **3x–4x Amplified 5-Body Syzygy Tolerance:** The ratio $\frac{\mathbb{E}_{\mathrm{Pois}(2)}[P_5^{(b)}]}{20/b^2} = \frac{(b - 4)(12 - b)}{60}$ measures how much 5-body resonance error $e_5$ the sieve can absorb relative to classical $\Psi_5$ ($\frac{1/15}{1} = \frac{1}{15}$):
   - At $b = 6$: $\frac{1/9}{5/9} = \frac{1}{5} = \mathbf{3.00\times}$ classical $\Psi_5$.
   - At $b = 8$ (exact global maximum of $(b-4)(12-b)$!): $\frac{1/12}{5/16} = \frac{4}{15} = \mathbf{4.00\times}$ classical $\Psi_5$!

*Proof.* For $m \in \{1, 2, 3\}$, $(1-m)(2-m)(3-m) = 0$; for $m \ge 4$, $(1-m)(2-m)(3-m) < 0$ while $(b-m)^2 \ge 0$, proving (1). The quadratic identity $(b - m)^2 = (4 - m)(5 - m) + (2b - 9)(4 - m) + (b - 4)^2$ (verified identically at $m = 4, 5$ and leading coefficient $1$) multiplied by $\frac{(1-m)(2-m)(3-m)}{6b^2}$ immediately gives the $\Psi_5, \Psi_4, \Psi_3$ expansion because $\Psi_k(m) = \frac{1}{k!}\prod_{r=1}^k (r - m)$; collecting $\binom{m}{j}$ coefficients gives $1 - \binom{m}{1} + \binom{m}{2} - \binom{m}{3} + \frac{20 + 4(2b-9)}{b^2}\binom{m}{4} - \frac{20}{b^2}\binom{m}{5}$, which simplifies to $\frac{8(b-2)}{b^2}\binom{m}{4} - \frac{20}{b^2}\binom{m}{5}$. Taking expectations with $\mathbb{E}[\binom{M}{j}] = e_j(p)$ (Bernoulli) and $\frac{\Lambda^j}{j!}$ (Poisson) yields (3) and (4). $\square$

---

## 3. Theorem 2: Exact Universal Simplex Envelopes $L_{1/2}^{(b)}(\Lambda)$ on $[0, \frac{1}{2}]^q$ for $b \in \{5, 6, 7, 8\}$ (`HYPOTHESIS` + `REPRODUCED`)

Define $L_{1/2}^{(b)}(\Lambda)$ on $\Lambda \in [0, 2]$ to be the piecewise-linear function interpolating the five vertices:
$$(0, 1),\qquad \left(\tfrac{1}{2}, \tfrac{1}{2}\right),\qquad \left(1, \tfrac{1}{4}\right),\qquad \left(\tfrac{3}{2}, \tfrac{1}{8}\right),\qquad \left(2, \tfrac{b - 2}{2 b^2}\right).$$

### Theorem 2 (Exact Raw-Degree 2D Bernstein Simplex Lower Bound)
For every $b \in \{5, 6, 7, 8\}$, every $q \ge 1$, and every $p \in [0, \frac{1}{2}]^q$ with $\sum_{a=1}^q p_a = \Lambda \in [0, 2]$,
$$P_5^{(b)}(p) := 1 - e_1(p) + e_2(p) - e_3(p) + \frac{8(b - 2)}{b^2}e_4(p) - \frac{20}{b^2}e_5(p) \ge L_{1/2}^{(b)}(\Lambda).$$
In particular, replacing $\Psi_5$ by $P_5^{(6)}$ ($v_4 = \frac{1}{18}$) or $P_5^{(8)}$ ($v_4 = \frac{3}{64}$) in PR #62–#64's Block-Bonferroni fusion preserves the **exact same $\kappa < \frac{1}{2}$ threshold** on all $\alpha \in [0, 1]$ while slashing degree-5 tail errors by $\frac{5}{9}$ or $\frac{5}{16}$!

*Proof Sketch & Certificate.* By multilinearity and symmetry on the compact polytope $\{p \in [0, \frac{1}{2}]^q : \sum p_a = \Lambda\}$ (same Karamata/extremal reduction as PR #62 Theorem 1A), the global minimum on each interval $\Lambda \in [\frac{k+j}{2}, \frac{k+j+1}{2}]$ ($0 \le k + j \le 3$) is attained at $p = \big((\frac{1}{2})^k, (r/m)^m\big)$ with $m \ge 1$ and $r = \Lambda - \frac{k}{2} \in [\frac{j}{2}, \frac{j+1}{2}]$. Setting $w = \frac{1}{m} \in [0, \frac{1}{5}]$ (plus discrete $m = 2, 3, 4$) expresses $P_5^{(b)} - L_{1/2}^{(b)}$ as an exact bivariate polynomial of degree $(5, 4)$ on $[0, 1]^2$. Check 2 (`REPRODUCED`) certifies in pure `Fraction` arithmetic that **all 10 cells** for **every** $b \in \{5, 6, 7, 8\}$ (40 cells total) have nonnegative 2D Bernstein coefficients at raw degree $(5, 4)$ with **zero subdivision and zero degree elevation**. At $b = 9$, Check 6A confirms the raw-degree Bernstein bound fails on cell $(k=3, j=0)$ (`min coeff = -0.003858 < 0`), proving $b = 8$ is the exact integer upper endpoint. $\square$

---

## 4. Theorem 3: Self-Muting Odd-Quadrature Origin- & Half-Turn-Spike Annihilation (`HYPOTHESIS` + `REPRODUCED`)

Define the compact self-muting odd kernels
$$\phi_{\mathrm{sm}, 3}(x) := 4\sin^3(2\pi x) = 3\sin(2\pi x) - \sin(6\pi x), \qquad \phi_{\mathrm{sm}, 5}(x) := 16\sin^5(2\pi x) = 10\sin(2\pi x) - 5\sin(6\pi x) + \sin(10\pi x),$$
and the degree-$m = 1$ probability measures $d\mu_{\phi, V}(t) := \frac{S_{\phi, V}(t)^2\,dt}{\|S_{\phi, V}\|_2^2}$ where $S_{\phi, V}(t) := \sum_{v \in V} \phi(v t)$.

### Theorem 3 (Universal Origin & Half-Turn Spike Annihilation)
For **every** finite $V \subset \mathbb{Z}_{>0}$ and $r \in \{1, 2\}$ (order $d = 2r + 1 \in \{3, 5\}$, amplitude $C_3 = 32, C_5 = 512$):
1. For every $x \in \mathbb{R}$, $|\phi_{\mathrm{sm}, d}(x)| \le C_d \pi^d \min_{k \in \mathbb{Z}} |x - \frac{k}{2}|^d$. In particular, every runner $v \in V$ colliding near $t = 0$ (or $t = \frac{1}{2}$) with $\|2v t\| < 2\delta_0$ contributes $O(\delta_0^d) = O(n^{-d})$ to $S_{\phi_{\mathrm{sm}, d}, V}(t)$.
2. On the full origin collision zone $|t| \le x_{\mathrm{orig}} := \frac{\delta_0}{\max V}$ where $M_V(t; \delta_0) = n$,
   $$\mu_{\phi_{\mathrm{sm}, d}, V}\big([-x_{\mathrm{orig}}, x_{\mathrm{orig}}]\big) \le \frac{2}{(2d + 1)\|S_{\phi_{\mathrm{sm}, d}, V}\|_2^2}\left(C_d \pi^d \sum_{v \in V} v^d\right)^2 x_{\mathrm{orig}}^{2d + 1}.$$
   Consequently, for $d = 5$ ($\sin^5(2\pi x)$), $\big|P_5^{(b)}(n)\big|\,\mu_{\phi_{\mathrm{sm}, 5}, V}([-x_{\mathrm{orig}}, x_{\mathrm{orig}}]) = O\!\left(\frac{1}{b^2 n^5 \max V}\right) \to 0$ (and identically around $t = \frac{1}{2}$!).

*Proof.* Immediate from $|\sin(2\pi v t)| \le 2\pi v |t|$ (and $|\sin(2\pi v(\frac{1}{2} + u))| = |\sin(2\pi v u)| \le 2\pi v |u|$ for every integer $v$!), followed by integrating $|S_{\phi_{\mathrm{sm}, d}, V}(t)|^2 \le (C_d \pi^d \sum_{v \in V} v^d)^2 |t|^{2d}$ over $[-x_{\mathrm{orig}}, x_{\mathrm{orig}}]$. $\square$

In Check 3 (`REPRODUCED`), on the 36-runner 4D-GAP (`[200..267]`):
- Classical Lebesgue $\Psi_5$ origin spike: **`-65.97`**
- $\sin^3(2\pi x)$ $+$ $P_5^{(8)}$ origin spike: **`<= 3.06e-03`** (**$21{,}500\times$ reduction**)
- $\sin^5(2\pi x)$ $+$ $P_5^{(8)}$ origin spike: **`<= 1.36e-06`** (**$4.85 \times 10^7\times$ reduction!**)

---

## 5. Theorem 4: Unified Single-Formula Pure-Integer Certifications Across 13 Unpartitioned Families (`REPRODUCED`)

Using zero-float-trust exact integer fixed-point interval arithmetic (scaled by $10^{12}$ with 13th-order alternating Taylor bounds) and exact summation by parts over the rational jump points of $M_V(t; \delta_0)$, **ONE single fixed degree-$m=1$ formula** $\mathbb{E}_{\mu_{\sin^3}}[P_5^{(8)}(M_V(\cdot; \delta_0))] > 0$ certifies full LRC blindly (zero partitioning, zero labels, zero combs) across **12 completely diverse unpartitioned speed families**, plus `Primes (25)` under $\sin^5 + P_5^{(6)}$ (Checks 4–5, `REPRODUCED`):

| Unpartitioned Speed Family $V$ | $n$ | Plain Lebesgue $\Psi_5$ | **Certified Unified Functional (Pure `int`/`Fraction`)** | Independent Witness $t_*$ |
| --- | --- | --- | --- | --- |
| `AP {100..115}` ($p = 1.00$) | $16$ | $-3.8084$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.61222, +0.61222]} > 0$ | $1/24$ ($\min = 1/6$) |
| `2D-GAP 5x5` | $25$ | $-14.3293$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.43127, +0.43129]} > 0$ | $1/31$ ($\min = 3/31$) |
| `3D-GAP 3x3x3` | $27$ | $-18.7660$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.35511, +0.35515]} > 0$ | $1/31$ ($\min = 2/31$) |
| `4D-GAP 3x3x2x2` | $36$ | $-75.3958$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.16901, +0.16922]} > 0$ | $1/39$ ($\min = 5/39$) |
| `Rand p = 0.50` | $24$ | $-19.2252$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.34675, +0.34677]} > 0$ | $6/31$ ($\min = 2/31$) |
| `Rand p = 0.20` | $24$ | $-14.2946$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.25320, +0.25322]} > 0$ | $1/30$ ($\min = 1/15$) |
| **`Rand p = 0.06`** ($94\%$ deleted!) | $24$ | $-6.1607$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.13565, +0.13569]} > 0$ | $3/29$ ($\min = 2/29$) |
| `Tangled 3-layer [10..60]` | $20$ | $-22.5997$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.35186, +0.35186]} > 0$ | $1/31$ ($\min = 2/31$) |
| `4-Quads 4 scales` | $16$ | $-5.3137$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.27404, +0.27404]} > 0$ | $5/18$ ($\min = 1/9$) |
| `Doubling 8 wide pairs` | $16$ | $-2.7982$ (FAIL) | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.26639, +0.26639]} > 0$ | $2/19$ ($\min = 2/19$) |
| `Lacunary 2^k` | $10$ | $+0.0366$ | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.17672, +0.17672]} > 0$ | $3/11$ ($\min = 1/11$) |
| `Lacunary 3^k` | $7$ | $+0.1910$ | $\sin^3 + P_5^{(8)} \in \mathbf{[+0.16267, +0.16267]} > 0$ | $1/8$ ($\min = 1/8$) |
| `Primes (25)` | $25$ | $-43.0000$ (FAIL) | $\sin^5 + P_5^{(6)} \in \mathbf{[+0.03526, +0.03530]} > 0$ | $1/26$ ($\min = 1/26$) |

Notably, `Rand p = 0.06` ($94\%$-deleted random set!) **closes PR #64's sparse $6\%$-dense failure**, while `Tangled 3-layer`, `4-Quads`, and `Doubling 8 wide pairs` all fail naive probes and PR #61 uniform $S_V^4$ yet certify strictly $> 0$ here with zero eigenvectors and zero frequency-bank tuning!

---

## 6. Honest Boundaries, Preserved Limitations, and Open Questions

1. **Sharp Upper Simplex Cutoff (`REPRODUCED`, Check 6A):** At $b = 9$, $P_5^{(9)}$ fails the raw-degree piecewise-linear Bernstein bound on $[0, \frac{1}{2}]^q$ at cell $(k=3, j=0)$ (`-0.003858 < 0`), confirming $b \in \{5, 6, 7, 8\}$ is the exact integer range for Theorem 2.
2. **Tight Zero-Measure Boundary (`REPRODUCED`, Check 6B):** On tight `Wills {1..15}` ($g_V(\frac{1}{16}) = 0$), $\mathbb{E}_{\mu_{\sin^3}}[P_5^{(8)}] \in [-0.04075, -0.04075] < 0$, consistent with $P_5^{(8)} \le \mathbf{1}_{M_V=0}$ and $g_V = 0$.
3. **Unweighted Wills-Poison Limitation (`REPRODUCED`, Check 6C):** On `10 AP(210) + 10 Wills{1..10}`, unweighted $\sin^3 + P_5^{(8)}$ remains negative (`-0.24649`), because at $t \approx \frac{1}{437}$ all 10 Wills runners $\{1..10\}$ still collide while the 10 AP runners $\{210..219\}$ sit near $v t \approx 0.48$; this set requires PR #63's spectral eigenvector weights (`0.811 < 1`).
4. **Open Question (`OPEN QUESTION`):** Can one prove analytically (via a 5-body Fourier expansion of $\mathbb{E}_{\mu_{\sin^5}}[P_5^{(b)}(M_V)]$ or a spectral-weighted version $\mathbb{E}_{\mu_{w}}[P_5^{(b)}(M_V)]$) a general non-lacunary theorem showing when $\mathbb{E}_{\mu}[P_5^{(b)}(M_V)] > 0$ for arbitrary $V$?

---

## 7. Reproducibility

```bash
python3 -W error research/dec16-tuned-root-bonferroni-and-self-muting-quadrature-lrc/check_tuned_root_bonferroni_self_muting_lrc.py
```

All 6 checks execute in pure Python standard library (`int`, `fractions.Fraction`) with zero external dependencies and zero floating-point trust (full 13-family exact integer summation-by-parts certification runs in $\approx 7$ minutes).
