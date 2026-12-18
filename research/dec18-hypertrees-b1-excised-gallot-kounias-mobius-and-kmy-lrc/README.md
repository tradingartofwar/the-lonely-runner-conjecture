# Hypertrees, `$B_{v_1}$`-Excised Sequential Gallot–Kounias, Exact Möbius Zero-Slack, and KMY Dichotomy

This directory contains the analytic derivations and pure-`int`/`Fraction` exact verifier for **PR #96**, directly executing PR #95's falsifiable Checks #1–#2 on the surviving intermediate-GCD hard core (`V_hc40`, `V_hc80`, Wills-adjacent, and prime sets) and proving the Exact Möbius–Gallot–Kounias Zero-Slack Theorem.

## Contents

- [`HYPERTREES_B1_EXCISED_GALLOT_KOUNIAS_MOBIUS_AND_KMY_LRC.md`](HYPERTREES_B1_EXCISED_GALLOT_KOUNIAS_MOBIUS_AND_KMY_LRC.md) — Full mathematical note stating and proving Theorems 1, 2, 3A, 3B, and 4 (`HYPOTHESIS`), KMY $L_t$ diagnostic (`REPRODUCED`), and open height-free bridge (`OPEN QUESTION`).
- [`check_hypertrees_b1_excised_gallot_kounias_mobius_and_kmy_lrc.py`](check_hypertrees_b1_excised_gallot_kounias_mobius_and_kmy_lrc.py) — Self-contained 6-check exact verifier using only Python standard library `int` and `fractions.Fraction` (zero floating-point trust).

## Quick Reproduction

```bash
python3 -W error research/dec18-hypertrees-b1-excised-gallot-kounias-mobius-and-kmy-lrc/check_hypertrees_b1_excised_gallot_kounias_mobius_and_kmy_lrc.py
```
