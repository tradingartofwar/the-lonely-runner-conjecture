# Universal Hankel–Stieltjes Poisson Law ($\mathcal{H}_{2k + 1}$), Multi-Chamber Inductive Block Tilting, and Degree-7 Sieves

- **Date:** December 13, 2026
- **Status:** Theorems 1–4 are `HYPOTHESIS` (unreviewed proof candidates); exact rational computations in [`check_multi_chamber_bohr_and_degree7_sieves.py`](check_multi_chamber_bohr_and_degree7_sieves.py) are `REPRODUCED` / `OBSERVED`.

## Contents

- [`MULTI_CHAMBER_BOHR_AND_DEGREE7_SIEVES.md`](MULTI_CHAMBER_BOHR_AND_DEGREE7_SIEVES.md): Self-contained proofs of Theorems 1–4:
  1. **Theorem 1 (`HYPOTHESIS`):** Universal 6-line generating-function / shifted-Charlier proof of $\mathcal{H}_{2k + 1}(\mathrm{Pois}(\lambda)) = \frac{k + 1 - \lambda}{\sum_{j=0}^k \frac{k + 1 - j}{j!}\lambda^j}$ for **all $k \ge 1$ and all $\lambda > 0$**, exact closed-form optimal polynomials $r_k^*(a; \lambda)$, and degree-7 $R_7$ ($\frac{3}{23} = 96.4\%$ of $e^{-2}$, exact $a_{M_4} = 0$).
  2. **Theorem 2 (`HYPOTHESIS`):** Multi-chamber product tilting for $K \ge 2$ progressions (exact $(K - 1)$-cancellation giving $R(q_1, \dots, q_K) \ge 2\sqrt{2(K - 1)}(n + 1)$, and $R(q_1, q_2) \ge \frac{6}{5}(n + 1)$ at $K = 2$) plus **inductive multi-block full LRC** for arbitrary blocks $A_j$ satisfying LRC (unconditional for all $|A_j| \le 7$ via Rosenfeld 2025), and $2^K$-chamber sign freedom.
  3. **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`):** Three live exact 2-chamber piecewise-quadratic Simpson certifications (two Wills progressions $11 \cdot [1..6] \sqcup 17 \cdot [1..6]$ where all of $Q_{m^*}, R_5, Z_5^+$ fail; two progressions + 5-prime tail using opposite-sign chamber $(\frac{1}{8}, -\frac{1}{8})$; and two scaled copies of tight $T_1 = [1, 3, 4, 7]$).
  4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Breaking `Almost-Wills [1..9, 11]` (20 Schurs, 46 quadruples) via $\mathcal{H}_7$ ($+0.00590$) and integer-root degree-7 witnesses $W_{7, (2, 6, 10)}$ ($+0.00236$) and $W_{7, (3, 6, 10)}$ ($+0.00025$), certifying all five hard benchmarks tested.
- [`check_multi_chamber_bohr_and_degree7_sieves.py`](check_multi_chamber_bohr_and_degree7_sieves.py): 100% pure `fractions.Fraction` and integer verifier covering Checks 1–4.

## Reproduce

```bash
python3 -W error research/dec13-multi-chamber-bohr-and-degree7-sieves/check_multi_chamber_bohr_and_degree7_sieves.py
```
