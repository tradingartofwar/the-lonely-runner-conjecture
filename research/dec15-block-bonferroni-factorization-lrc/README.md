# Universal Block-Bonferroni Factorization & Multi-Species Comb Fusion (PR #58)

This directory lifts zero-wing degree-5 dispersion from individual runners to **arbitrary heterogeneous block partitions** $V = B_1 \sqcup \dots \sqcup B_m$, absorbing internal multiplicative, Wills, and arithmetic-progression syzygies into single block indicators $X_j = \mathbf{1}_{\bigcup_{v \in B_j} B_v(\delta_0)}$ while fusing with PR #57's Phase-Locked Comb for giant blocks ($p_j > \frac{1}{2}$).

## Files

- [`BLOCK_BONFERRONI_FACTORIZATION_LRC.md`](BLOCK_BONFERRONI_FACTORIZATION_LRC.md) — Complete analytic derivation (`HYPOTHESIS`) of the Universal Block-Bonferroni Simplex Theorem ($\min \Psi_5 = \frac{1}{16}$ on $[0, \frac{1}{2}]^m$, $\frac{1}{15}$ on $[0, \frac{2}{5}]^m$, $\frac{1}{8}$ for $\Lambda \le \frac{3}{2}$, smoothed $> \frac{1}{25}$), commensurable & general block dispersion, unconditional full-LRC corollaries for 100% doubling pairs ($n \ge 2$), 100% dyadic chains / $s$-Wills blocks, and 100% $s$-APs ($n \ge 4s$), plus honest failure boundaries.
- [`check_block_bonferroni_factorization_lrc.py`](check_block_bonferroni_factorization_lrc.py) — Standalone 6-check pure-`Fraction` verification suite (`REPRODUCED`, `0` floating-point trust).

## Reproducible Verification

```bash
python3 -W error research/dec15-block-bonferroni-factorization-lrc/check_block_bonferroni_factorization_lrc.py
python3 -W error -m unittest discover -s tests -v
```
