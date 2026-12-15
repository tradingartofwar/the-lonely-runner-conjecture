# Master $D$-Dimensional Anisotropic Weighted Convex Contraction Theorem & $D$-Dimensional Dilation Spillover ($\mathcal{D}_{2d+2}^{(D)'}$)

This directory contains the proof candidate note and pure-`Fraction` exact rational verifier proving the Master $D$-Dimensional Anisotropic Weighted Convex Contraction Theorem and lifting the Higher-Order Dilation Spillover sieve $\mathcal{D}_{2d+2}^{(D)}$ / $\mathcal{D}_{2d+2}^{(D)'}$ to arbitrary dimension $D \ge 1$.

## Contents

- `MASTER_D_DIM_CONVEX_CONTRACTION_LRC.md`: Full mathematical statements, 10-line self-contained proof of Theorem 1, $D$-dimensional sieve Theorems 2–3 (`HYPOTHESIS`, awaiting independent review), uniform-weight extremality note, and honest scope boundaries.
- `check_master_d_dim_convex_contraction_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions, ~1.25s runtime).

## Reproducible Verification

```bash
python3 -W error research/dec15-master-d-dim-convex-contraction-lrc/check_master_d_dim_convex_contraction_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Master $D$-Dimensional Anisotropic Weighted Convex Contraction (Theorem 1):** For *any* dimension $D \ge 1$, *any* finite family of common-basis parallelotopes $Q_i(s_1, \dots, s_D) = c_i + A\prod_{j=1}^D [-s_j r_{i,j}, s_j r_{i,j}]$, *any* positive weights $w_i > 0$, and *any* convex $\Phi : [0, \infty) \to \mathbb{R}$ with $\Phi(0) = 0$, the functional $\frac{1}{s_1 \cdots s_D}\int_{\mathbb{R}^D} \Phi(M_{\vec{s}}^{(w)}(x))\,dx$ is coordinatewise nondecreasing in every $s_j > 0$.
2. **Universal $D$-Dimensional Dilation Spillover Sieve $\mathcal{D}_{2d+2}^{(D)}$ / $\mathcal{D}_{2d+2}^{(D)'}$ (Theorem 2):** Certifies strict positive $D$-dimensional lonely volume on $\mathbb{T}^2$ (`2D Almost-Wills`, `2D Mixed 8`, `2D Primes 9` at $\alpha \in [2.0, 2.25]$) and $\mathbb{T}^3$ (`3D 7 runners` at $\alpha = \frac{56}{27} \approx 2.074 > 2$) using exact $(D+1)$-point pure-`Fraction` polynomial derivative recovery and direct finite-$s$ volume lower bounds.
3. **Dimension-Independent Universal Poisson($\alpha$) Ceiling (Theorem 3):** Under volume scaling $u = s^D$, the dissociated covering ceiling $\alpha^*(2d+2)$ is completely independent of $D \ge 1$ ($\sqrt{2}, 1.8079, 2.3264, \dots$), extending Hu–Jing's Type-II ceiling to $\frac{2^{1/(2D)}}{2 n^{1/D}}$ at $d = 0$ and clearing $\alpha = 2$ with margin $+\frac{13}{45}$ at $d = 2$ in every dimension $D$.
4. **Uniform-Weight Extremality & Honest Boundaries (Proposition 4.1):** Uniform weights $w_v \equiv 1$ are extremal among integer weights for $\mathcal{D}_2'$; Theorem 1's Fubini proof applies to common-basis parallelotopes (not independently rotated balls/polygons in $D \ge 3$).
