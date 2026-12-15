# Unified Type-I Height-Density Identity ($\rho(V)$), Stripped Harmonic-Averaged Dilation ($\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$), & Simultaneous Type-I / Type-II Vise

This directory contains the proof candidate note and 6-check pure-`Fraction` verifier unifying Type-I same-center overlap $R_V(\delta_0) = 2\delta_0\,\rho(V)$ and Type-II harmonic-averaged spillover $\overline{\mathcal{D}}_2'$ on the single scale-invariant pairwise height graph $w_{ij} = H(v_i, v_j)$, introducing the exact stripped $M_\delta$ harmonic sieve $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$, and establishing explicit algebraic height-to-$\rho(V)$ bridges.

## Contents

- `UNIFIED_TYPE1_HEIGHT_DENSITY_AND_STRIPPED_DILATION_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and explicit open frontier question.
- `check_unified_type1_height_density_and_stripped_dilation_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions).

## Reproducible Verification

```bash
python3 -W error research/dec15-unified-type1-height-density-and-stripped-dilation-lrc/check_unified_type1_height_density_and_stripped_dilation_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Exact Scale-Invariant Height-Density Identity (Theorem 1):** $R_V(\delta_0) = 2\delta_0\,\rho(V)$ where $\rho(V) = \sum_{j=2}^n \mathrm{dens}(\bigcup_{i<j} w_{ij}\mathbb{Z})$ depends purely on pairwise heights $w_{ij} = H(v_i, v_j)$; pure Type-I alone crushes **all 4** counterexamples from PR #45 and PR #46 (`alpha >= 1.119` to `1.476`).
2. **Exact Stripped $M_\delta$ Sieve & Dominance Law (Theorem 2):** Stripping nested Type-I intervals before $s^{-3}$ harmonic averaging yields an exact distinct-center interval-pair sieve $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}} \ge \overline{\mathcal{D}}_2'$, delivering gains up to `+0.51` on 2-layer rational boxes at $\alpha = 1.20$.
3. **Height-to-$\rho(V)$ Bridges & General-$\Lambda$ Harmonic Representation (Theorem 3):** Exact Paley–Zygmund / Smith GCD-form lower bound on $\tau(v_j)$, 5-line Vertex-Floor obstruction ($N_{\mathrm{in}}(K) \le K\,\rho(V)$), and general-$\Lambda \in (1, 2]$ harmonic-average representation + Universal Zero-Zone Theorem.
4. **Simultaneous Type-I / Type-II Vise & Stripped Recovery (Theorem 4):** Zero combined counterexamples found up to $\alpha = 1.08$ (`L = 3/2`) across integer & rational-space climbers; honest raw boundary at $\alpha = 1.10, L = \frac{3}{2}$ (`T1 = -0.0143`, `raw T2 = -0.0170`) immediately recovered to `+0.106666 > 0` by exact stripped $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$.
