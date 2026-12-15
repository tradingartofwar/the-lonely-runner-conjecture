# Master $D$-Dimensional Anisotropic Weighted Convex Contraction Theorem and the $D$-Dimensional Higher-Order Dilation Spillover Sieve ($\mathcal{D}_{2d+2}^{(D)'}$)

**Date:** 2026-12-15  
**Convention:** In dimension $D \ge 1$, $n$ distinct non-stationary runners move on the $D$-dimensional torus $\mathbb{T}^D = (\mathbb{R}/\mathbb{Z})^D$ with positive integer speed tuples $V = \{(v_{i,1}, \dots, v_{i,D})\}_{i=1}^n \subset \mathbb{Z}_{>0}^D$ relative to the stationary reference runner $0$ ($N = n + 1$ total runners starting at $0 \in \mathbb{T}^D$). At threshold $\delta \in (0, \frac{1}{2})$, runner $i$'s forbidden region is the $D$-cube $\prod_{j=1}^D \{\|v_{i,j} t_j\| < \delta\}$ of $D$-dimensional volume $(2\delta)^D$, giving mean covering density $\alpha = n(2\delta)^D$.  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3; Bezdek & Connelly (2002) Kneser–Poulsen conjecture in $\mathbb{R}^2$ | `LITERATURE` | Snapshot 2026-12-15; context for contraction monotonicity. |
| **Theorem 1:** Master $D$-Dimensional Anisotropic Weighted Convex Contraction Theorem for arbitrary common-basis parallelotopes in $\mathbb{R}^D$, arbitrary weights $w_i > 0$, and arbitrary convex $\Phi$ with $\Phi(0) = 0$ | `HYPOTHESIS` | Self-contained 10-line proof candidate awaiting independent review; verified in $\mathbb{R}$, $\mathbb{R}^2$, and $\mathbb{R}^3$ (`REPRODUCED`). |
| **Theorem 2:** Universal $D$-Dimensional Higher-Order Dilation Spillover Sieve $\mathcal{D}_{2d+2}^{(D)}$ & $\mathcal{D}_{2d+2}^{(D)'}$ + Exact $(D+1)$-Point Polynomial Derivative Recovery | `HYPOTHESIS` | Proof candidate awaiting independent review; verified in $D = 2$ ($\mathbb{T}^2$) and $D = 3$ ($\mathbb{T}^3$) at covering densities $\alpha \in [2.00, 2.37]$ (`REPRODUCED`). |
| **Theorem 3:** Dimension-Independent Universal Poisson($\alpha$) Ceiling $\alpha^*(2d+2)$ & All-$D$ Extension of Hu–Jing's Type-II Bound ($\delta_{\mathrm{dissoc}} = \frac{2^{1/(2D)}}{2 n^{1/D}}$ at $d=0$, $\alpha^*(6) \approx 2.3264$ at $d=2$) | `HYPOTHESIS` | Proof candidate awaiting independent review; exact volume-scale identity verified (`REPRODUCED`). |
| **Proposition 4.1:** Uniform-Weight Extremality for Integer-Weighted $\mathcal{D}_2'$ & Honest 2D/3D Wills Spillover Boundaries | `HYPOTHESIS` / `REPRODUCED` | Analytic note + exact verification across 1D weight bumps and tight 2D/3D Wills grids. |
| Exact rational verifications (Checks 1–6 in `check_master_d_dim_convex_contraction_lrc.py`) | `REPRODUCED` | Pure `Fraction` arithmetic, zero floating-point trust in assertions, `-W error`. |

---

## 1. Motivation: Stripping Away Runners, Circles, Weights, and Dimension 1

In the companion study on Universal Enter/Exit Contraction on $\mathbb{R}$, we proved in 6 lines that Hu & Jing's (`arXiv:2610.23790`) Lemma 4.3 requires neither runners nor periodicity on $\mathbb{T}$: it holds for *any* finite family of symmetric intervals on $\mathbb{R}$.

Removing that final layer of problem-specific scaffolding immediately reveals a far simpler, completely general geometric principle in **every** dimension $D \ge 1$:

> **Pulling any weighted collection of common-basis symmetric boxes in $\mathbb{R}^D$ radially toward a single point (shrinking all pairwise distances uniformly via $\tau = 1/s \to 0$) can only increase every convex overlap energy.**

This single principle simultaneously:
1. generalizes Hu–Jing Lemma 4.3 from unweighted intervals in $\mathbb{R}^1$ to **anisotropically scaled, arbitrarily weighted parallelotopes in $\mathbb{R}^D$ ($D \ge 1$)** and **every convex functional $\Phi$ with $\Phi(0) = 0$**;
2. lifts the entire Higher-Order Dilation Spillover hierarchy $\mathcal{D}_{2d+2}$ / $\mathcal{D}_{2d+2}'$ into **every dimension $D \ge 1$** with an **exact dimension-independent Poisson($\alpha$) covering ceiling** $\alpha^*(2d+2)$ (clearing $\alpha = 2$ at degree 6 in every dimension $D$);
3. sits directly alongside the classical **Kneser–Poulsen Conjecture** in discrete geometry (proved for $k = 1$ congruent disks in $\mathbb{R}^2$ by Bezdek & Connelly, open in general for $D \ge 3$), while holding effortlessly in **all** $D \ge 1$, **all** depths $k \ge 1$, **all** weights $w_i > 0$, and **all** convex energies $\Phi$ for radial contraction of common-basis parallelotopes.

---

## 2. Theorem 1: Master $D$-Dimensional Anisotropic Weighted Convex Contraction Theorem

Let $D \ge 1$ be any dimension, let $A \in \mathrm{GL}_D(\mathbb{R})$ be any invertible linear map, let $c_1, \dots, c_M \in \mathbb{R}^D$ be arbitrary centers, let $r_{i,j} > 0$ ($1 \le i \le M, 1 \le j \le D$) be arbitrary positive half-side lengths, and let $w_1, \dots, w_M > 0$ be arbitrary positive weights. For any positive scale vector $\vec{s} = (s_1, \dots, s_D) \in (0, \infty)^D$, define the dilated parallelotopes
$$Q_i(\vec{s}) \;:=\; c_i + A \prod_{j=1}^D \big[-s_j r_{i,j},\; s_j r_{i,j}\big] \;\subset\; \mathbb{R}^D, \qquad M_{\vec{s}}^{(w)}(x) \;:=\; \sum_{i=1}^M w_i\,\mathbf{1}_{Q_i(\vec{s})}(x).$$

### Theorem 1 (Master $D$-Dimensional Anisotropic Weighted Convex Contraction)
For **every** convex function $\Phi : [0, \infty) \to \mathbb{R}$ with $\Phi(0) = 0$, the volume-normalized convex overlap energy
$$\mathcal{E}_\Phi(s_1, \dots, s_D) \;:=\; \frac{1}{s_1 \cdots s_D}\int_{\mathbb{R}^D} \Phi\!\left(M_{\vec{s}}^{(w)}(x)\right) dx$$
is **coordinatewise nondecreasing** in every $s_j \in (0, \infty)$ ($j = 1, \dots, D$). In particular, along the isotropic diagonal $s_1 = \dots = s_D = s$:
$$s \;\longmapsto\; \frac{1}{s^D}\int_{\mathbb{R}^D} \Phi\!\left(M_{s, \dots, s}^{(w)}(x)\right) dx \qquad \text{is nondecreasing on } (0, \infty).$$

**Proof (10 lines).**
1. *Reduction to axis-aligned boxes:* Substituting $x = A y$ multiplies the integral by $|\det A| > 0$ (independent of $\vec{s}$) and replaces $c_i$ by $A^{-1} c_i$, so we may assume $A = I_D$.
2. *1D weighted threshold monotonicity:* First take $D = 1$. If $w_i = p_i / q \in \mathbb{Q}_{>0}$ with common denominator $q \in \mathbb{Z}_{>0}$, then $q\,M_s^{(w)}(t) = \sum_{i=1}^M p_i \mathbf{1}_{[c_i - s r_i, c_i + s r_i]}(t)$ is an *unweighted* multiplicity function obtained by repeating interval $i$ exactly $p_i$ times. For any rational threshold $\theta = k / q$ ($k \in \mathbb{Z}_{\ge 1}$), the 1D Enter/Exit Contraction Lemma gives that $s \mapsto \frac{1}{s}\int_{\mathbb{R}} (q M_s^{(w)} - k)_+\,dt = q\cdot \frac{1}{s}\int_{\mathbb{R}} (M_s^{(w)} - \theta)_+\,dt$ is nondecreasing. By density of $\mathbb{Q}_{>0}$ and continuity in $(w_1, \dots, w_M, \theta)$, $s \mapsto \frac{1}{s}\int_{\mathbb{R}} (M_s^{(w)}(t) - \theta)_+\,dt$ is nondecreasing for all real $w_i > 0$ and all $\theta > 0$.
3. *1D arbitrary convex $\Phi$:* Every convex $\Phi : [0, \infty) \to \mathbb{R}$ with $\Phi(0) = 0$ admits the representation $\Phi(z) = \Phi'(0^+)z + \int_0^\infty (z - \theta)_+\,d\nu(\theta)$ for a non-negative Borel measure $d\nu \ge 0$ on $(0, \infty)$. Since $\frac{1}{s}\int_{\mathbb{R}} M_s^{(w)}(t)\,dt = \sum_{i=1}^M 2 w_i r_i$ is constant in $s$, Tonelli's theorem implies $s \mapsto \frac{1}{s}\int_{\mathbb{R}} \Phi(M_s^{(w)}(t))\,dt$ is nondecreasing.
4. *Lift to arbitrary $D \ge 1$ via Fubini:* Set $\tau_j = 1/s_j$ and change variables $x_j = s_j u_j$ ($j = 1, \dots, D$), yielding
   $$\mathcal{E}_\Phi(1/\tau_1, \dots, 1/\tau_D) \;=\; \int_{\mathbb{R}^D} \Phi\!\left(\sum_{i=1}^M w_i \prod_{j=1}^D \mathbf{1}_{[\tau_j c_{i,j} - r_{i,j},\; \tau_j c_{i,j} + r_{i,j}]}(u_j)\right) du_1 \cdots du_D.$$
   Fix any axis $j$ and freeze all $\tau_\ell$ ($\ell \ne j$). For every fixed slice $u_{-j} \in \mathbb{R}^{D-1}$, the factor $\prod_{\ell \ne j} \mathbf{1}_{[\tau_\ell c_{i,\ell} - r_{i,\ell},\; \tau_\ell c_{i,\ell} + r_{i,\ell}]}(u_\ell) \in \{0, 1\}$ simply selects a subset of indices $i$, leaving a 1D weighted interval family along $u_j$. By step 3, the inner $u_j$-integral is nonincreasing in $\tau_j$ for every $u_{-j}$; integrating over $u_{-j}$ by Fubini proves $\mathcal{E}_\Phi$ is nondecreasing in $s_j$. Evaluating along $s_1 = \dots = s_D = s$ yields isotropic monotonicity. $\square$

---

## 3. Theorems 2 & 3: The $D$-Dimensional Higher-Order Dilation Spillover Sieve & Dimension-Independent Poisson($\alpha$) Law

Let $V = \{(v_{i,1}, \dots, v_{i,D})\}_{i=1}^n \subset \mathbb{Z}_{>0}^D$ on the $D$-dimensional torus $\mathbb{T}^D$, with
$$N_\delta(t) \;:=\; \sum_{i=1}^n \prod_{j=1}^D \mathbf{1}_{\{\|v_{i,j} t_j\| < \delta\}}, \qquad g_V(\delta) \;:=\; \mathrm{vol}_D\big(\{t \in \mathbb{T}^D : N_\delta(t) = 0\}\big).$$
By periodicity and Theorem 1 (applying the tiling-period limit on $[-R, R]^D$ as $R \to \infty$, just as in 1D), for every integer $k \ge 1$ and $0 < \delta_0 < s\delta_0 < \frac{1}{2}$, letting $u := s^D > 1$ denote the **$D$-dimensional volume scale**:
$$u \;\longmapsto\; \frac{1}{u}\int_{\mathbb{T}^D} \big(N_{u^{1/D}\delta_0}(t) - k\big)_+\,d\mu_D(t) \qquad \text{is nondecreasing in } u \ge 1,$$
with right derivative $S_k^{(D)}(V; \delta_0) := \left.\frac{d}{du}\right|_{u=1^+} \left(\frac{1}{u}\mathbb{E}[(N_{u^{1/D}\delta_0} - k)_+]\right) \ge 0$.

### Theorem 2 (Universal $D$-Dimensional Higher-Order Dilation Spillover Sieve)
For every dimension $D \ge 1$, every $d \ge 0$, and all $0 < \delta_0 < s\delta_0 < \frac{1}{2}$ (with $u = s^D$):
1. **Finite-$s$ Direct $D$-Volume Lower Bound:**
   $$u\, g_V(\delta_0) - g_V(s\delta_0) \;\ge\; \mathcal{D}_{2d+2}^{(D)}(V; \delta_0; s) \;:=\; (u - 1) - \Big(\mathbb{E}[\psi_{2d+2}(N_{s\delta_0})] - u\,\mathbb{E}[\psi_{2d+2}(N_{\delta_0})]\Big),$$
   and hence $g_V(\delta_0) \ge \mathcal{D}_{2d+2}^{(D)}(V; \delta_0; s) / s^D$.
2. **Infinitesimal Volume+Surface Sieve ($u \downarrow 1$):**
   $$\mathcal{D}_{2d+2}^{(D)'}(V; \delta_0) \;:=\; 1 - \left.\frac{d}{du}\right|_{u=1^+}\!\left(\frac{\mathbb{E}[\psi_{2d+2}(N_{u^{1/D}\delta_0})]}{u}\right) \;=\; \left(g_V(\delta_0) - \frac{\delta_0}{D}\,g_V'(\delta_0^+)\right) - \sum_{k=2d+2}^{n-1} \binom{k - 2}{2d} S_k^{(D)}(V; \delta_0).$$
   In particular, $\mathcal{D}_{2d+2}^{(D)'}(V; \delta_0) > 0 \implies g_V(\delta_0) > 0$.
3. **Exact $(D+1)$-Point Polynomial Derivative Recovery (Pure `Fraction`):** Whenever $\varepsilon > 0$ is small enough that no two axis breakpoints $a/v \pm \delta_0/v$ cross on any axis $j = 1, \dots, D$ for $s \in [1, 1 + \varepsilon]$, every expectation $f(s) = \mathbb{E}[\phi(N_{s\delta_0})]$ is an **exact polynomial of degree $\le D$** in $s - 1$. Consequently, the $(D+1)$-point forward finite difference on $s_r = 1 + r\frac{\varepsilon}{D}$ ($r = 0, \dots, D$) recovers $f'(1^+)$ and $\left.\frac{d}{du}\right|_{u=1^+}(f(u^{1/D})/u) = \frac{f'(1^+) - D f(1)}{D}$ with **zero truncation error** in pure `Fraction` arithmetic.

**Proof.** Integrating $\mathbf{1}_{\{a=0\}} = 1 - a + (a-1)_+$ over $\mathbb{T}^D$ gives $g_V(\delta) = 1 - n(2\delta)^D + \mathbb{E}[(N_\delta - 1)_+]$. In $u\,g_V(\delta_0) - g_V(u^{1/D}\delta_0)$, the linear-in-$u$ term $-n(2\delta_0)^D u$ cancels identically. Substituting $(a - 1)_+ = \psi_{2d+2}(a) - \sum_{k=2d+2}^{n-1} \binom{k-2}{2d}(a-k)_+$ and applying Theorem 1 proves (1)–(2). For (3), each constant-$N$ cell is a product of $D$ intervals whose side lengths are affine linear in $s - 1$, so its $D$-volume is a polynomial of degree $\le D$ in $s - 1$. $\square$

### Theorem 3 (Dimension-Independent Universal Poisson($\alpha$) Ceiling)
On dissociated / Poisson($\alpha$) $D$-dimensional covering at $\alpha = n(2\delta_0)^D$, scaling $\delta_0 \to u^{1/D}\delta_0$ maps $\alpha \to u\alpha$ **identically in every dimension $D \ge 1$**. Therefore:
$$\mathcal{D}_{2d+2}^{(D)'\,\mathrm{Pois}}(\alpha) \;=\; 1 - \sum_{m=2}^{2d+2} (-1)^m \frac{m - 1}{m!}\alpha^m \qquad \text{(independent of } D \ge 1\text{!)}.$$
In particular, in **every** dimension $D \ge 1$:
- $d = 0$ (all-$D$ generalization of Hu–Jing's quadratic spillover): $\alpha^*(2) = \sqrt{2} \implies \delta_{\mathrm{dissoc}} = \frac{2^{1/(2D)}}{2\,n^{1/D}}$;
- $d = 1$: $\alpha^*(4) \in (1.8079, 1.8080)$;
- **$d = 2$ ($\mathcal{D}_6^{(D)'}$):** $\alpha^*(6) \in (2.3264, 2.3265)$ — clearing the $2\times$ union-bound barrier $\alpha = 2$ with exact margin $+\frac{13}{45}$ (and direct finite-volume lower bound $g \ge \frac{6187}{281250}$ at $u = s^D = \frac{6}{5}$) in **every dimension $D \ge 1$**!

---

## 4. Proposition 4.1 (Uniform-Weight Extremality for $\mathcal{D}_2'$) & Honest Scope Boundaries

### Proposition 4.1 (Uniform Weights Are Extremal Among Integer Weights for $\mathcal{D}_2'$)
For any 1D (or $D$D) runner set $V$ and any integer weights $w_v \in \mathbb{Z}_{\ge 1}$, raising any weight $w_v$ from $1$ to $w_v \ge 2$ yields $M_s^{(w)}(t) \ge N_s(t)$ pointwise with $M_s^{(w)} = 0 \iff N_s = 0$, while keeping the area+perimeter ceiling $g_V(\delta_0) - \frac{\delta_0}{D} g_V'(\delta_0^+)$ unchanged. Because the quadratic penalty $\sum_{k \ge 2} S_k^{(w)} = \left.\frac{d}{du}\right|_{u=1^+}\big(\frac{1}{u}\mathbb{E}[\binom{M^{(w)}}{2} - (M^{(w)} - 1)_+]\big)$ adds strictly non-negative extra spillover terms from every pair $(v, v')$ meeting at distinct centers (whereas self-overlaps $\binom{w_v}{2}$ of a single runner are linear in $u$ and cancel), we have $\mathcal{D}_2'^{(w)}(V; \delta_0) \le \mathcal{D}_2'^{(1)}(V; \delta_0)$.

### Honest Scope Boundaries
1. **Common-Basis Parallelotopes vs. General Rotated Convex Bodies:** Theorem 1's 4-line Fubini proof applies to arbitrary common-basis parallelotopes $Q_i(s) = c_i + A\prod_{j=1}^D [-s_j r_{i,j}, s_j r_{i,j}]$ in $\mathbb{R}^D$. Extending radial contraction monotonicity to independently rotated polygons or Euclidean balls in $\mathbb{R}^D$ ($D \ge 3$) intersects the open Kneser–Poulsen problem and is NOT claimed here.
2. **Higher-Dimensional Tight Wills Spillover:** Unlike 1D Wills $\{1, \dots, n\}$ (where $S_k^{(1)} \equiv 0$ for all $k \ge 2$), on tight 2D Wills $\{1, 2, 3\}^2$ at $\delta_0 = \frac{1}{4}$ ($\alpha = 2.25$), concentric $x = 0$ intervals (3 speeds) collide with 2 distinct $y$-centers to create multiplicity $6$, giving $S_5^{(2)} = \frac{1}{6} > 0$ and $S_k^{(2)} \equiv 0$ for $k \ge 6$ — so $\mathcal{D}_4^{(2)'} = -\frac{5}{6} < 0$ while $\mathcal{D}_6^{(2)'} = 0$ is exact. Similarly, on tight 3D Wills $\{1, 2\}^3$ at $\delta_0 = \frac{1}{3}$ ($\alpha = \frac{64}{27} \approx 2.370$), $\mathcal{D}_6^{(3)'} = -\frac{7}{9} < 0$.

---

## 5. Exact Rational Verification (`REPRODUCED`)

Running `python3 -W error research/dec15-master-d-dim-convex-contraction-lrc/check_master_d_dim_convex_contraction_lrc.py` passes **all 6 pure-`Fraction` checks in `1.25s`** with zero floating-point trust:
- **Check 1:** 150/150 random rational-weighted 1D interval families × 4 exact convex functions ($x^2, x^3, (x - \frac{3}{2})_+, (x - \frac{5}{4})_+^2$): 0 violations.
- **Check 2:** Coordinatewise anisotropic & isotropic monotonicity verified in $\mathbb{R}^2$ (80 weighted families × 3 convex $\Phi$) and $\mathbb{R}^3$ (30 weighted families × 2 convex $\Phi$): 0 violations.
- **Check 3 ($D = 2$ on $\mathbb{T}^2$):** Exact 3-point derivative recovery ($\varepsilon$ vs $\varepsilon/2$ invariant), all $S_k^{(2)} \ge 0$, exact reconstruction: $\mathcal{D}_6^{(2)'}$ certifies `2D Almost-Wills` (`+0.18750` exact), `2D Mixed 8` (`+0.36806` exact), and `2D Primes 9` (`+0.11984 > 0` at $\alpha = 2.25$), and hits exact `0` on tight `2D Wills 3x3` (while $\mathcal{D}_2^{(2)'}, \mathcal{D}_4^{(2)'} < 0$ on all four).
- **Check 4 ($D = 3$ on $\mathbb{T}^3$):** Exact 4-point cubic derivative recovery ($\varepsilon$ vs $\varepsilon/2$ invariant), all $S_k^{(3)} \ge 0$: $\mathcal{D}_6^{(3)'}$ certifies `3D 7 runners` at $\alpha = \frac{56}{27} \approx 2.074 > 2$ (`+0.27572 > 0`, where $\mathcal{D}_2^{(3)'}, \mathcal{D}_4^{(3)'} < 0$), and confirms exact `g0 = 0, ap3 = 0` on tight `3D Wills 2x2x2`.
- **Check 5:** Direct finite-$s$ volume certificates $0 < \mathcal{D}_6^{(D)}(V; \delta_0; s)/s^D \le g_V(\delta_0)$ verified in $D = 2$ and $D = 3$ at $s = 1.05$, plus exact dimension-independent Poisson(2) bound $\frac{6187}{281250}$ at $u = s^D = \frac{6}{5}$.
- **Check 6:** Uniform-weight optimality verified across 26 integer weight bumps on 3 1D sets (24 strict drops, 0 improvements), and exact 2D Wills $3 \times 3$ spillover boundary ($S_5^{(2)} = \frac{1}{6}$, $\mathcal{D}_4^{(2)'} = -\frac{5}{6}$, $\mathcal{D}_6^{(2)'} = 0$) verified.

---

## 6. What Remains Open

1. **General $D$-Dimensional Type-I / Type-II Dichotomy:** Pairing $\mathcal{D}_2^{(D)'}$ or $\mathcal{D}_4^{(D)'}$ with $D$-dimensional rational-box peeling to prove an unconditional all-$V$ improvement over the trivial $D$-dimensional union bound $\frac{1}{2 n^{1/D}}$ remains open.
2. **Independent Review:** Theorems 1–3 and Proposition 4.1 are `HYPOTHESIS` proof candidates awaiting independent mathematical review.
