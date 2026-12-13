# Universal Hermite–Block-KZ Finite Checking & Bernoulli–Spillover Linear Cancellation

- **Proof document:** [BLOCK_KZ_AND_BERNOULLI_SPILLOVER.md](BLOCK_KZ_AND_BERNOULLI_SPILLOVER.md)
- **Pure-integer / exact rational verifier:** [check_block_kz_and_bernoulli_spillover.py](check_block_kz_and_bernoulli_spillover.py)

## Quick verification

Run from repository root:

```bash
python3 -W error research/dec13-block-kz-and-bernoulli-spillover/check_block_kz_and_bernoulli_spillover.py
```

## Summary of claim statuses

- **Theorems 1–3 & Corollaries 1.1, 3.1–3.3:** `HYPOTHESIS` (self-contained proof candidates awaiting independent human mathematical review).
- **Exact rational & pure-integer certifications (Scale $10^{20}$, zero uncertified floats):** `REPRODUCED` / `OBSERVED` across $N \in [14, 150]$ (closing the $N = 27 \dots 132$ gap beyond Allikvere's $N = 26$ KZ-flag wall), 3,312 exact rational tests of the Bernoulli–ramp pair-overlap identity, and certified prime / prime-square spillover lower bounds beating $\frac{1}{2n}$.
