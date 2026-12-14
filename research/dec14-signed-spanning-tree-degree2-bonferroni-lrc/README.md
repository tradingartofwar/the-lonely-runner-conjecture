# Signed Spanning-Tree Degree-2 Bonferroni Inequality ($\mathcal{T}_2$) & Mersenne Dichotomy

This research note introduces a 4-line signed generalization $\mathcal{T}_2$ of the Hunter–Worsley spanning-tree Bonferroni inequality valid in any probability space, breaks PR #37's non-negative degree-2 no-go barrier for every non-Mersenne $n \ge 4$, establishes an exact all-$n$ Mersenne dichotomy for the full signed degree-2 Boolean LP $\mathcal{B}_2$ on powers of two $V_n = \{1, 2, \dots, 2^{n-1}\}$, and proves pure-2-body full LRC for two- and three-doubling-chain families ($L \ge 3$, zero Mersenne exceptions) alongside exact $O(n^2)$ `Fraction` certifications of 3-smooth and 5-smooth sets.

## Files

- `SIGNED_SPANNING_TREE_DEGREE2_LRC.md`: Complete proof note (Theorems 1–4, claim status summary, and scope boundaries).
- `check_signed_spanning_tree_degree2_lrc.py`: 100% pure-`Fraction` ($\pi$-free, zero floating-point trust, stdlib-only) verifier running 6 exact checks including exhaustive truth tables, Mersenne interval duals, multi-chain and smooth-set certifications, and independent breakpoint cross-checks.

## Reproduce

```bash
python3 -W error research/dec14-signed-spanning-tree-degree2-bonferroni-lrc/check_signed_spanning_tree_degree2_lrc.py
python3 -W error -m unittest tests/test_checker.py
```

## Claim Status

- Analytic Theorems 1, 2, and 3: `HYPOTHESIS` (proof candidates awaiting independent review).
- Computational Checks 1–6 (Theorem 4): `REPRODUCED` (exact pure-`Fraction` arithmetic within stated scopes).
