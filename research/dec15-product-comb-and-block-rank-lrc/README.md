# $S$-Lonely Product-Set Combs & Block-Matroid Rank Stratification (PR #59)

This directory closes the two sharp adversarial gaps surviving PRs #43–#58: high-multiplicity **product sets** $V = S \cdot A$ (e.g., 10–12 mutually resonant layers) and **double-syzygy block partitions** (simultaneous 100% multiplicative internal syzygies + 100% additive base syzygies), connected by a closed-loop handoff.

## Files

- [`PRODUCT_COMB_AND_BLOCK_RANK_LRC.md`](PRODUCT_COMB_AND_BLOCK_RANK_LRC.md) — Analytic derivations (`HYPOTHESIS`) of Theorem 1 (2-line product-set LRC bound + uniform $S$-Lonely Comb $\mu_{M, u_*}$ with $C = 32\gamma^{-1/4}$), Theorem 2 (Block-Matroid Rank Stratification + double-syzygy Corollaries 2.1–2.3 for all $s \ge 2, m \ge 4$), and closed-loop handoff.
- [`check_product_comb_block_rank_lrc.py`](check_product_comb_block_rank_lrc.py) — Standalone 6-check pure-`Fraction` verification suite (`REPRODUCED`, `0` floating-point trust).

## Reproducible Verification

```bash
python3 -W error research/dec15-product-comb-and-block-rank-lrc/check_product_comb_block_rank_lrc.py
python3 -W error -m unittest discover -s tests -v
```
