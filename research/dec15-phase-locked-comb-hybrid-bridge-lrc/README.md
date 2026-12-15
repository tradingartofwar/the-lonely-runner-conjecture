# Phase-Locked Comb Dispersion & Hybrid Structure–Dispersion Bridge (PR #57)

This directory directly attacks **Open Bridge B** (PR #56) by fusing **Pillar III** (structured $D$-GAP / arbitrary dense-cluster peeling) and **Pillar IV** (zero-wing degree-5 dispersion + matroid-rank stratification) at full LRC $\delta_0 = \frac{1}{n+1}$ via the **Phase-Locked Periodic Cubic $B$-Spline Comb** $\mu_{\mathbf{M}}(t) = W_I(t)\prod_{s=1}^m \chi_{w_s, \theta_s}(M_s t)$.

## Files

- [`PHASE_LOCKED_COMB_HYBRID_BRIDGE_LRC.md`](PHASE_LOCKED_COMB_HYBRID_BRIDGE_LRC.md) — Complete analytic derivation (`HYPOTHESIS`) of Theorems 1–3, exact comb $\ell^1$ norm $\frac{8}{3w}$, 1-comb ($C = 38$) and 2-comb ($C = 58$) constants, resonant base $m$-runner LRC shift ($M_2 = 2 M_1 \to \frac{1}{3}$-comb), unconditional flat-ratio hybrid infinite families (all $n \ge 5$), three-regime arbitrary-step AP peeling, and honest failure boundary.
- [`check_phase_locked_comb_hybrid_lrc.py`](check_phase_locked_comb_hybrid_lrc.py) — Standalone 6-check pure-`Fraction` verification suite (`REPRODUCED`, `0` floating-point trust).

## Reproducible Verification

```bash
python3 -W error research/dec15-phase-locked-comb-hybrid-bridge-lrc/check_phase_locked_comb_hybrid_lrc.py
python3 -W error -m unittest discover -s tests -v
```
