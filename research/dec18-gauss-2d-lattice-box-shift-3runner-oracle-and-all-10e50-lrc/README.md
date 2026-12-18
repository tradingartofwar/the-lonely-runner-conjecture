# Exact Lagrange–Gauss 2D Lattice 3-Runner Oracle, Box-Shift Sandwich, and ALL-$10^{50}$ Multi-Scale Certification

This directory contains the analytic derivations and pure-`int`/`Fraction` exact verifier for **PR #98**, breaking the 3-runner height barrier with an exact $O(K + \log \max V)$ Lagrange–Gauss Arithmetic-Series + 3-Line Geometric Box-Shift Sandwich oracle and certifying 2-, 3-, and 4-scale ALL-$10^{50}$ zero-scale-gap speed sets ($\min V > 10^{50}$, $\gcd(V) = 1$) with **zero arc enumeration on any runner**.

## Contents

- [`GAUSS_2D_LATTICE_BOX_SHIFT_3RUNNER_ORACLE_AND_ALL_10E50_LRC.md`](GAUSS_2D_LATTICE_BOX_SHIFT_3RUNNER_ORACLE_AND_ALL_10E50_LRC.md) — Full mathematical note stating and proving Theorems 1, 2, 3, 4A, and 4B (`HYPOTHESIS`), exact computational logs (`REPRODUCED`), and open bridges (`OPEN QUESTION`).
- [`check_gauss_2d_lattice_box_shift_3runner_oracle_and_all_10e50_lrc.py`](check_gauss_2d_lattice_box_shift_3runner_oracle_and_all_10e50_lrc.py) — Self-contained 6-check exact verifier using only Python standard library `int` and `fractions.Fraction` (zero floating-point trust).

## Quick Reproduction

```bash
python3 -W error research/dec18-gauss-2d-lattice-box-shift-3runner-oracle-and-all-10e50-lrc/check_gauss_2d_lattice_box_shift_3runner_oracle_and_all_10e50_lrc.py
```
