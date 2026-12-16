# Multi-Scale Product Quadrature and Block-Bonferroni Dispersion Fusion for Full LRC

This directory contains the analytic note and exact rational verifier fusing **Multi-Scale Product Quadrature Measures** $d\mu_{\mathcal{P}, m}(t) \propto \prod_{j=1}^s S_{B_j}(t)^{2m}\,dt$ (PR #61) with **Degree-5 Block-Bonferroni Dispersion** $\Phi_5^{\mathrm{sm}}(\mathcal{G}_R; t)$ (PR #58) via the elementary pointwise inequality $\mathbf{1}_{M_V(t; \delta_0) = 0} \ge \Phi_5^{\mathrm{sm}}(\mathcal{G}_R; t) - U_B(t)$.

This fusion simultaneously eliminates both prior ceilings:
- **Zero exponential scale blowup in $s$** (unlike PR #57's $B$-spline combs, which capped $s \le 2$), because $\prod_{j=1}^s P_j(t) \ge 0$ is a probability density with $\|\widehat{\prod P_j}\|_{\ell^\infty} \le 1$ for every $s \ge 1$.
- **All remainder fractions $1 - \alpha \in [0, 1]$ simultaneously** — from $0\%$ to $95\%+$ of all runners (unlike PR #61's first-moment cap of $36.8\%$ at $m = 2$).

## Files

- [`QUADRATURE_BLOCK_BONFERRONI_FUSION_LRC.md`](QUADRATURE_BLOCK_BONFERRONI_FUSION_LRC.md):
  - **Theorem 1A & Corollary 1B** (`HYPOTHESIS`; all 10 cells certified `REPRODUCED` in pure-`Fraction` 2D Bernstein basis): Exact piecewise-linear universal simplex theorem $\Psi_5(p) \ge L_{1/2}(\Lambda)$ for all $p \in [0, \frac{1}{2}]^q$ and all $\Lambda \in [0, 2]$, yielding exact all-$\alpha$ fusion margins $\min_{\alpha \in [0, 1]}(L_{1/2}(2(1-\alpha)) - \kappa\alpha) = \min(\frac{1}{16}, \frac{1}{8} - \frac{\kappa}{4}) > 0$ for every $\kappa < \frac{1}{2}$ (`+1/48` for APs at $m=2$, `+1/16` for APs at $m=3$, `> 0.004` for 2D-GAPs at $m=3$).
  - **Lemma 2A & Theorem 2B** (`HYPOTHESIS`; certificates `REPRODUCED`): Pointwise Bernoulli-Bonferroni fusion inequality and the smooth Multi-Scale Quadrature-Dispersion Fusion Theorem using quartic-decay Cubic $B$-Spline Block Majorants on $R$ and trapezoid majorants on $B$.
  - **Corollaries 3A–3B** (`REPRODUCED`): Full pure-`Fraction` $\alpha$-sweep ($5\%$ to $95\%$ remainder $R$), an `N = 201` 10-scale AP + 4-species Block-Bonferroni cocktail blockbuster, and multi-scale $m = 3$ 2D-GAP $4 \times 4$ fusion up to `N = 201` total runners.
  - **Theorem 4** (`REPRODUCED`): Direct non-lacunary pure-`Fraction` head-to-head certification on `6 AP(40..45) + 7 doubling pairs` ($70\%$ remainder $R$, $n = 20$), where PR #61's first moment fails ($> 1.46$) while PR #62's fusion succeeds ($> +0.180 > 0$), counterchecked by an explicit rational lonely time $t_* \in \mathbb{Q}$.
  - **Honest Boundaries** (`REPRODUCED`): Block-load ceiling $p_{\max} > \frac{1}{2}$ and 2D-GAP $m = 2$ insufficiency ($\kappa = \frac{5}{6}$) motivating $m = 3$.
- [`check_quadrature_block_bonferroni_fusion_lrc.py`](check_quadrature_block_bonferroni_fusion_lrc.py):
  - Zero-float-trust pure-`Fraction` verifier covering all 6 check suites.

## Reproducible Command

```bash
python3 -W error research/dec15-quadrature-block-bonferroni-fusion-lrc/check_quadrature_block_bonferroni_fusion_lrc.py
```
