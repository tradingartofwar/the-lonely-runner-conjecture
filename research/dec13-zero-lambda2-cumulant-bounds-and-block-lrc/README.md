# Zero-$\pi$ 3-Body Cumulant Bounds, Zero-$\Lambda_2$ Matched-Pair LRC, and Degree-5 Negative-$C_2$ Immunity

This directory contains the proof note and 100% exact-arithmetic (`Fraction` / integer) verifier removing the $\Lambda_2$ barrier from our syzygy-height full Lonely Runner theorems and proving universal negative-$C_2$ immunity at degree 5.

## Files

- [`ZERO_LAMBDA2_CUMULANT_BOUNDS_AND_BLOCK_LRC.md`](ZERO_LAMBDA2_CUMULANT_BOUNDS_AND_BLOCK_LRC.md) — Self-contained proof note (`HYPOTHESIS`) covering:
  - **Theorem 1:** Exact zero-$\pi$ symmetric interval-averaging bound on the centered 3-body cumulant $|T_3(v_1, v_2, v_3; \delta)|$ with exact zero-cancellation criterion ($2\delta g_{ab} \in \mathbb{Z} \implies T_3 = 0$).
  - **Theorem 2:** Zero-$\Lambda_2$ explicit Lonely Runner theorems for matched-pair / ratio-bounded cluster sets $V = \bigsqcup_{j=1}^m \{a_j q_j, b_j q_j\}$ ($1 \le a_j < b_j \le K$, $\Lambda_2(V) = 2$ everywhere, non-2-dissociated): full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ for every even $n \ge 4$ when $\Lambda_3^{\mathrm{inter}} \ge 11 n^2$ and $D_{\mathrm{pair}} \ge 4 K n^3$, plus linear-scale bounds up to $\frac{19}{20n}$.
  - **Theorem 3:** Rational conic parametrization of exact zero-$C_2$ degree-5 sieves at $\lambda = 2$, yielding explicit witness $Z_5$ at $(u_1, u_2) = (\frac{65}{116}, -\frac{2}{29})$ with $a_2 = 0$ and constant gap $\frac{88}{841} \approx 0.10464 > \frac{1}{10}$.
  - **Theorem 4:** Sharp Newton forward-difference certificates proving universal negative-$C_2$ immunity at full LRC $\delta = \frac{1}{n + 1}$ for both $R_5$ (all $n \ge 43$, limit $\frac{2}{81}$) and $Z_5$ (all $n \ge 16$, limit $\frac{88}{841}$).
- [`check_zero_lambda2_cumulant_bounds_and_block_lrc.py`](check_zero_lambda2_cumulant_bounds_and_block_lrc.py) — Exact rational verifier (`REPRODUCED` / `OBSERVED`, zero uncertified floating-point steps).

## Reproducing the verification

```bash
python3 -W error research/dec13-zero-lambda2-cumulant-bounds-and-block-lrc/check_zero_lambda2_cumulant_bounds_and_block_lrc.py
```
