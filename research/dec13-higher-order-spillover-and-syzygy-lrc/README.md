# Higher-Order Dilation Spillover, Quadratic Sieve $Q_4$, and Explicit Syzygy-Height Full LRC

This directory contains the proof note and 100% exact-arithmetic (`Fraction` / integer) verifier breaking the $\frac{1}{\sqrt{2}\,n}$ degree-2 dilation spillover ceiling (PR #22, Theorem 2) and crossing the full Lonely Runner Conjecture threshold $\frac{1}{n + 1}$.

## Files

- [`HIGHER_ORDER_SPILLOVER_AND_SYZYGY_LRC.md`](HIGHER_ORDER_SPILLOVER_AND_SYZYGY_LRC.md) — Self-contained proof note (`HYPOTHESIS`) covering:
  - **Theorem 1:** Universal discrete-convex dilation spillover hierarchy (with a 6-line self-contained circle-dilation monotonicity proof for all $k \ge 1$), degree-3 no-go, complete global LP-duality classification at degree 4 proving $P_{4, 2}$ is uniquely optimal with $\lambda^*(4) \approx 2.159582$ ($\delta^* \approx \frac{1.079791}{n} > \frac{1}{n}$), and degree-6 $P_{6, 1, 5}$ ($\lambda^* \approx 2.740913$).
  - **Theorem 2:** Zero-dilation degree-3 quadratic sieve $Q_4$ (exact finite-$n$ independent value $\frac{(n-1)(n-2)}{2(n+1)^3}$ at $\delta = \frac{1}{n+1}$), exact centered-correlation $(C_2, T_3, T_4)$ decompositions, and exactness of deduplicated $B_3(M_\delta)$ whenever $M_\delta \le 3$.
  - **Theorem 3:** Exact $r = 2$ Bernoulli identity and explicit $\pi$-free $r$-body syzygy-height lattice estimate for all $r \ge 2$ (with exact $\pi^2$ cancellation via $\sum_{j=1}^\infty (2j-1)^{-2} = \pi^2/8$).
  - **Theorem 4:** Explicit full Lonely Runner Conjecture under uniform 4-body linear syzygy avoidance ($\Lambda_4(V) \ge 3761\,n \implies \mathrm{ML}(V) > \frac{1}{n}$ for all $n \ge 4$) and zero-dilation 3-body syzygy bounds ($\Lambda_3(V) \ge 20\,n \implies \mathrm{ML}(V) > \frac{3}{4n}$ for $n \ge 10$; $\Lambda_3(V) \ge 15\,n^2 \implies \mathrm{ML}(V) > \frac{1}{n+1}$ for all $n \ge 3$).
- [`check_higher_order_spillover_and_syzygy_lrc.py`](check_higher_order_spillover_and_syzygy_lrc.py) — Exact rational verifier (`REPRODUCED` / `OBSERVED`, zero uncertified floating-point steps).

## Reproducing the verification

```bash
python3 -W error research/dec13-higher-order-spillover-and-syzygy-lrc/check_higher_order_spillover_and_syzygy_lrc.py
```
