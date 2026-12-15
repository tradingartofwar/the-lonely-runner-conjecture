# Universal Enter/Exit Contraction on $\mathbb{R}$, Exact Box-Peeled Local Dilation, and 2D $(t, \delta)$-Spacetime Smoothing

This directory contains the proof candidate note and pure-`Fraction` exact rational verifier extending higher-order dilation spillover $\mathcal{D}_{2d+2}$ / $\mathcal{D}_{2d+2}'$ to arbitrary finite interval families on $\mathbb{R}$, slow–fast peeled boxes $B \subset \mathbb{T}$, and 2D $(t, \delta)$ light-cone spacetime smoothing.

## Contents

- `BOX_PEELED_DILATION_AND_2D_SPACETIME_LRC.md`: Full mathematical statements, proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-14`), and honest scope boundaries.
- `check_box_peeled_dilation_and_2d_spacetime_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions).

## Reproducible Verification

```bash
python3 -W error research/dec14-box-peeled-dilation-and-2d-spacetime-lrc/check_box_peeled_dilation_and_2d_spacetime_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Universal Contraction Lemma & Exact Enter/Exit Midpoint Formula on $\mathbb{R}$:** A self-contained 6-line proof that $s \mapsto \frac{1}{s}\int_{\mathbb{R}} (M_s(t) - k)_+\,dt$ is nondecreasing for *any* finite interval family $\{[c_i - s r_i, c_i + s r_i]\}$ on $\mathbb{R}$, with exact spillover derivative $S_k = \sum_{J=(a,b) \in \pi_0(\{M_1 \ge k+1\})}(\sum_{\mathrm{Exit}} c_j - \sum_{\mathrm{Enter}} c_i) \ge 0$.
2. **Exact Finite-$s$ Box-Peeled Local Dilation Measure Bound:** Peeling slow light cones onto an unlit box $B = [a, b]$ yields $g_{V, B}(\delta_0) \ge \mathcal{D}_{2d+2}(\mathcal{I}_B(s); B; s)/s - 2(s+1)\delta_0/\min(V_{\mathrm{fast}})$, conquering slow–fast nested clusters (`{1..6}U{101..106}`, `{1..7}U{101..107}`, 3-cluster `{1..4}U{61..64}U{3001..3004}`) and demonstrating strict triple separation at $\alpha_{\mathrm{fast}} > \sqrt{2}$ (where global $\mathcal{D}_2', \mathcal{D}_4', \mathcal{D}_6'$ and box-peeled $\mathcal{D}_2$ all fail, while box-peeled $\mathcal{D}_4$ and $\mathcal{D}_6$ certify $g_{V, B}(\delta_0) > 0$).
3. **2D $(t, \delta)$-Spacetime Piecewise-Constant Law & Dual-Resonance Sublattice:** $\mathcal{D}_{2d+2}'(V; \delta)$ is piecewise constant between Pair-Sum/Diff collision heights $\delta = \frac{m}{u \pm v}$, obeys exact smooth vertical integration-by-parts bounds certifying $\mathrm{ML}(V) > \delta_0$, and localizes $m$-body Fourier correlations onto the Dual-Resonance Sublattice ($\sum k_j v_j = 0$ and $\sum \sigma_j k_j = 0$), with zero 2-body dual resonances and minimal 3-body dual resonances characterized by 3-term arithmetic progressions.
