# Upper-Half Wills Replacement Obstruction and Exact Coprime Totient Collars

This directory contains the analytic derivation and pure-`int`/`Fraction` exact verifier for **PR #94**, resolving the upper-half $R \subset (\frac{N}{2}, N]$ common-start replacement frontier left open by PR #93 on Wills $\{1, \dots, N\}$ and Doubled Wills $\{2, 4, \dots, 2N\}$.

## Contents

- [`UPPER_HALF_WILLS_REPLACEMENT_OBSTRUCTION_AND_TOTIENT_COLLARS_LRC.md`](UPPER_HALF_WILLS_REPLACEMENT_OBSTRUCTION_AND_TOTIENT_COLLARS_LRC.md) — Full mathematical note stating and proving Theorems 1A–1D, 2A–2B, 3, 4, and 5 (`HYPOTHESIS`), plus honest boundaries (`OPEN QUESTION`) and exact computational certifications (`REPRODUCED`).
- [`check_upper_half_wills_replacement_obstruction_and_totient_collars_lrc.py`](check_upper_half_wills_replacement_obstruction_and_totient_collars_lrc.py) — Self-contained 6-check exact verifier using only Python standard library `int` and `fractions.Fraction` (zero floating-point trust).

## Quick Reproduction

```bash
python3 -W error research/dec18-upper-half-wills-replacement-obstruction-and-totient-collars-lrc/check_upper_half_wills_replacement_obstruction_and_totient_collars_lrc.py
```
