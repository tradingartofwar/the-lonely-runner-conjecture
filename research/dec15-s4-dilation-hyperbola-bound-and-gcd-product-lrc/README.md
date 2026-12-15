# PR #50: Exact $s^{-4}$ Rational-Limit Dilation Kernel, 6-Line Hyperbola Bound, and Clamped GCD-Product Energy Criterion

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`S4_DILATION_HYPERBOLA_BOUND_AND_GCD_PRODUCT_LRC.md`](S4_DILATION_HYPERBOLA_BOUND_AND_GCD_PRODUCT_LRC.md) — Complete proofs of Theorems 1–4 (general density $u w$-cancellation, exact $s^{-4}$ kernel $\widetilde{K}_1$ with rational limit $\frac{48}{7}$, 3-term Euler–Maclaurin polynomial bounds and 6-line hyperbola law $\widetilde{K}_1(x, y) \le \frac{48}{7} + \frac{6}{7 x y}$, 1-line Clamped GCD-Product Energy Criterion, all-$n \ge 4$ shifted pairwise-coprime theorem at $\alpha = 1.05$, all-large-$n$ near-coprime theorem at $\alpha = 1.01$, and honest refutation of PR #46/#47's naive height-only implication).
- [`check_s4_dilation_hyperbola_bound_and_gcd_product_lrc.py`](check_s4_dilation_hyperbola_bound_and_gcd_product_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-s4-dilation-hyperbola-bound-and-gcd-product-lrc/check_s4_dilation_hyperbola_bound_and_gcd_product_lrc.py
python3 -W error -m unittest discover -s tests -v
```
