# Bernoulli Syzygy Lines, $\pi$-Free Brion–Green Residuals, and Schur-Tolerant Lonely Runner Theorems

- **Date:** December 13, 2026
- **Status:** Theorems 1–4 are `HYPOTHESIS` (unreviewed proof candidates); exact rational computations in [`check_bernoulli_syzygy_lines_and_schur_lrc.py`](check_bernoulli_syzygy_lines_and_schur_lrc.py) are `REPRODUCED` / `OBSERVED`.

## Contents

- [`BERNOULLI_SYZYGY_LINES_AND_SCHUR_LRC.md`](BERNOULLI_SYZYGY_LINES_AND_SCHUR_LRC.md): Self-contained proofs of Theorems 1–4:
  1. **Theorem 1 (`HYPOTHESIS`):** Exact $B_3$ formula for the 1D syzygy-line cumulant $T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)$, unified Heron-like formula $\frac{4ab - ((a + b - c)_+)^2}{abc}\delta^2 - 8\delta^3$ when $(a + b + c)\delta \le 1$, unconditional $\pi$-free global Schur $(1, 1, 1)$ maximality for all $\delta \in (0, 1/5]$, and exact negative-cumulant sign flip when $c \ge \frac{1}{2\delta}$.
  2. **Theorem 2 (`HYPOTHESIS`):** Exact $\pi$-free 2D integration-by-parts (Brion–Green) bound on $|T_3(v_1, v_2, v_3; \delta) - T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)|$ for every reduced triple and every $\delta \in (0, 1/2)$, simplifying to $\frac{2\max(2\delta, 1 - 2\delta)}{3 w_1 w_2}$ for Schur triples.
  3. **Theorem 3 (`HYPOTHESIS`):** Explicit full LRC ($\mathrm{ML}(V) > \frac{1}{n + 1}$, all $n \ge 12$) tolerating up to $\lfloor n/4 \rfloor$ Schur triples ($\Lambda_3(V) = 1$) or $\lfloor n/3 \rfloor$ 3-APs ($\Lambda_3(V) = 2$) with zero restrictions on $\Lambda_2$ or $r \ge 4$-body relations, plus linear-scale LRC ($\frac{3}{4n}, \frac{4}{5n}, \frac{9}{10n}$) tolerating quadratically many $\Omega(n^2)$ Schur triples.
  4. **Theorem 4 (`HYPOTHESIS`):** Sharp asymptotic Schur/3-AP capacities of $Q_{m^*}$ ($\frac{4}{9} n$ Schur and $\frac{2}{3} n$ 3-AP at full LRC; $\frac{(1 - \alpha)(2\alpha^2 + 5\alpha + 1)}{18\alpha^2} n^2$ at $\frac{\alpha}{n}$) plus live exact sweep-line full-LRC certifications on six non-$2$-dissociated speed sets.
- [`check_bernoulli_syzygy_lines_and_schur_lrc.py`](check_bernoulli_syzygy_lines_and_schur_lrc.py): 100% pure `fractions.Fraction` and integer verifier covering Checks 1–4.

## Reproduce

```bash
python3 -W error research/dec13-bernoulli-syzygy-lines-and-schur-lrc/check_bernoulli_syzygy_lines_and_schur_lrc.py
```
