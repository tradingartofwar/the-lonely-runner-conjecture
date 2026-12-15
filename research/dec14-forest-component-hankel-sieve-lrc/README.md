# Forest-Component Hankel Sieves ($\mathcal{H}_{2k+1}^{(T)}$) & Exact $\frac{1}{2q - 1}$ Bounds for Divisibility Chains

This research note introduces the Forest-Component Hankel Sieve $\mathcal{H}_{2k+1}^{(T)}$, unifying Hunter–Worsley spanning-tree Bonferroni bounds ($k = 0$) and Boolean–Hankel moment sieves ($E_T = \emptyset$) by applying the Hankel positivity principle directly to the induced-forest connected-component count $C_T(\vec{x}) = \sum x_i - \sum_{e \in T} x_e$. Collapsing the $t = 0$ collision spike from $N_\delta(0) = n$ down to $C_T(0) = 1$ unlocks an all-$n$ scalar degree-3 limit $\frac{1}{2q - 1} > 0$ for bounded-ratio divisibility chains via a 1-line Short-Range Disjointness Lemma, exactness on tight Wills sets up to $n = 13$ via a $2 \times 2$ matrix, and 100% scalar certification of all 202 non-tight subsets in $\binom{9}{6} \cup \binom{10}{7}$.

## Files

- `FOREST_COMPONENT_HANKEL_SIEVE_LRC.md`: Complete proof note (Theorems 1–2, exact pure-`Fraction` verifications, and honest scope boundaries).
- `check_forest_component_hankel_lrc.py`: 100% pure-`Fraction` ($\pi$-free, zero floating-point trust, stdlib-only) verifier running 6 exact checks.

## Reproduce

```bash
python3 -W error research/dec14-forest-component-hankel-sieve-lrc/check_forest_component_hankel_lrc.py
python3 -W error -m unittest tests/test_checker.py
```

## Claim Status

- Analytic Theorems 1 and 2 (and Lemmas 2a–2b): `HYPOTHESIS` (proof candidates awaiting independent review).
- Computational Checks 1–6: `REPRODUCED` (exact pure-`Fraction` arithmetic within stated scopes).
