# Exact One-Line Two-Radius Formula, Double-Pruned Scalar Dawson–Sankoff, and Unbounded-Tail Certification up to $n = 120$

This directory contains the analytic derivations and pure-`int`/`Fraction` exact verifier for **PR #97**, simplifying PR #96's matrix-solved Gram bound to a **zero-solver Double-Pruned Scalar Dawson–Sankoff** bound paired with an **exact 1-line height-free two-radius pairwise formula** and an **exact two-sided periodicity triple bound** that certifies arbitrary $10^{50}$ giant tails up to `n = 120` with zero giant arc enumeration.

## Contents

- [`TWO_RADIUS_CLOSED_FORM_DOUBLE_PRUNED_DS_AND_UNBOUNDED_GIANTS_LRC.md`](TWO_RADIUS_CLOSED_FORM_DOUBLE_PRUNED_DS_AND_UNBOUNDED_GIANTS_LRC.md) — Full mathematical note stating and proving Theorems 1, 2, 3A, and 3B (`HYPOTHESIS`), exact verification logs (`REPRODUCED`), and honest boundaries (`OPEN QUESTION`).
- [`check_two_radius_closed_form_double_pruned_ds_and_unbounded_giants_lrc.py`](check_two_radius_closed_form_double_pruned_ds_and_unbounded_giants_lrc.py) — Self-contained 6-check exact verifier using only Python standard library `int` and `fractions.Fraction` (zero floating-point trust).

## Quick Reproduction

```bash
python3 -W error research/dec18-two-radius-closed-form-double-pruned-ds-and-unbounded-giants-lrc/check_two_radius_closed_form_double_pruned_ds_and_unbounded_giants_lrc.py
```
