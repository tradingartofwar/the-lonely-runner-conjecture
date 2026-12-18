# Product-Window Even B-Spline Fourier Dual, $O(n \ln n)$ Inverse Forcing, and Zero-Scale-Gap Shifted LRC

This directory contains the analytic derivations and pure-`int`/`Fraction` exact verifier for **PR #99**, proving that adaptive-order symmetric even B-spline windows ($r \asymp \frac{1}{2} n \ln n$) collapse the Product-Window Fourier Dual threshold from $2^n$ to **$O(n \ln n)$**, certifying full Shifted LRC far beyond PR #91's exponential height ceiling with zero scale gaps.

## Contents

- [`PRODUCT_WINDOW_BSPLINE_FOURIER_DUAL_SHIFTED_LRC_AND_NLOGN_FORCING.md`](PRODUCT_WINDOW_BSPLINE_FOURIER_DUAL_SHIFTED_LRC_AND_NLOGN_FORCING.md) — Full mathematical note stating and proving Lemma 1 and Theorems 1, 2, and 3 (`HYPOTHESIS`), exact computational certifications (`REPRODUCED`), and honest short-relation boundaries (`OPEN QUESTION`).
- [`check_product_window_bspline_fourier_dual_shifted_lrc_and_nlogn_forcing.py`](check_product_window_bspline_fourier_dual_shifted_lrc_and_nlogn_forcing.py) — Self-contained 6-check exact verifier using only Python standard library `int` and `fractions.Fraction` (zero floating-point trust; runs in `0.32s`).

## Quick Reproduction

```bash
python3 -W error research/dec18-product-window-bspline-fourier-dual-shifted-lrc-and-nlogn-forcing/check_product_window_bspline_fourier_dual_shifted_lrc_and_nlogn_forcing.py
```
