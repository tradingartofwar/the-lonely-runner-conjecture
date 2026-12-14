# Positive-$M_4$ Zero-$C_2$ Degree-5 Sieves ($Z_5^+$), Quadratic-Schur Full LRC, and Arbitrary-Fraction Tilted $R_5$

- **Date:** December 13, 2026
- **Status:** Theorems 1–4 are `HYPOTHESIS` (unreviewed proof candidates); exact rational computations in [`check_quadratic_schur_and_tilted_r5_lrc.py`](check_quadratic_schur_and_tilted_r5_lrc.py) are `REPRODUCED` / `OBSERVED`.

## Contents

- [`QUADRATIC_SCHUR_AND_TILTED_R5_LRC.md`](QUADRATIC_SCHUR_AND_TILTED_R5_LRC.md): Self-contained proofs of Theorems 1–4:
  1. **Theorem 1 (`HYPOTHESIS`):** 1-line rational parametrization $u_2(s) = \frac{s + 8}{4 s^2 + 58 s + 209},\; u_1(s) = s\, u_2(s)$ of the zero-$C_2$ degree-5 conic; exact finite-$n$ 4-body sign-flip identity $a_{M_4}(n) = -u_2(2 u_1 + 19 u_2) + \frac{50 u_2^2}{n + 1}$; positive-$M_4$ witness $Z_5^+$ ($s = -16$, $u_1 = \frac{128}{305}, u_2 = -\frac{8}{305}$, peak Schur capacity $\frac{3487}{54432}\, n^2$); and universal Newton forward-difference certificates for all $n \ge 5$.
  2. **Theorem 2 (`HYPOTHESIS`):** Exact $r$-fold Irwin–Hall convolution formula for unit-height $r$-body syzygy lines ($r = 2, 3, 4, 5$), guaranteed positivity of symmetric 4-body syzygy lines, and universal $\pi$-free upper bound $\frac{(2\delta)^{r - 2}}{3 a_{r-1} a_r}$.
  3. **Theorem 3 (`HYPOTHESIS`):** Explicit **full LRC** ($\mathrm{ML}(V) > \frac{1}{n + 1}$) in three regimes: (A) Quadratic-Schur ($\lfloor n^2 / 50 \rfloor$), Cubic-Quadruple ($\lfloor n^3 / 40 \rfloor$ arbitrary 4-body relations), and Quartic-5-Tuple ($\lfloor n^4 / 1000 \rfloor$) full LRC for all $n \ge 20$; (B) Arbitrary-fraction 2D GAP core ($0 \le n_1 \le n$) + dispersed tail via tilted $R_5$ (all $n \ge 12$); and (C) Arbitrary-size 1D arithmetic progression core $q \cdot \{1, \dots, m\}$ ($m \le \lfloor 3n / 4 \rfloor$) + dispersed tail via tilted $R_5$ (all $n \ge 12$).
  4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Live uniform exact sweep-line evaluation of $Z_5^+$ across 8 hard Schur-dense benchmarks where $Q_{m^*}$ and $Z_5$ fail on 8/8 and $R_5$ fails on 6/8, while $Z_5^+$ strictly certifies full LRC on all 8/8.
- [`check_quadratic_schur_and_tilted_r5_lrc.py`](check_quadratic_schur_and_tilted_r5_lrc.py): 100% pure `fractions.Fraction` and integer verifier covering Checks 1–4.

## Reproduce

```bash
python3 -W error research/dec13-quadratic-schur-and-tilted-r5-lrc/check_quadratic_schur_and_tilted_r5_lrc.py
```
