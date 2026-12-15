# Centered-Cumulant Stability of $P_5^*$, Non-Divisibility Lacunary Measure Theorem ($\lambda \ge 69$), & Multiscale Antipodal Cluster Closure

This research note develops two complementary all-$n$ theorems aimed at a three-pillar structural dichotomy for the Lonely Runner Conjecture:

1. **Exact Centered-Cumulant Stability of $P_5^*$ & Non-Divisibility Lacunary Measure Theorem (Theorems 1–2):** Expands the universal degree-5 polynomial $P_5^*(N) = (1 - N)(1 - \frac{1}{2}N + \frac{1}{18}N^2)^2$ exactly into its dissociated baseline ($> \frac{1}{9}$ for all $n \ge 4$) plus $O(1)$-weighted centered $s$-body joint moments $\Gamma_J$ ($s = 2\dots 5$), and uses an elementary 5-line total-variation recursion (zero divisibility, zero Fourier series, zero $\pi$) to prove $g(V; \frac{1}{n+1}) \ge \mathbb{E}[P_5^*(N_{\delta_0})] > 0$ for every $n \ge 3$ and every sequence with $v_{i+1}/v_i \ge 69$ ($\ge 47$ for $n \ge 10$, $\ge 36$ asymptotically).
2. **Multiscale Antipodal Cluster Closure (Theorem 3):** Closes the opposite high-additive-energy extreme (separated unions of shifted arithmetic progressions and multiscale GAPs, including cases such as $\{1..5\} \cup \{61..65\}$ where $P_5^*$ fails negatively) via nested closed rational antipodal intervals $I_1 \supseteq \dots \supseteq I_m$.

## Files

- `P5_CUMULANT_STABILITY_AND_MULTISCALE_CLUSTERS_LRC.md`: Complete proof note (Theorems 1–3, Lemmas 2a–2b, exact verifications, and honest scope boundaries).
- `check_p5_cumulant_stability_and_clusters_lrc.py`: 100% pure-`Fraction` ($\pi$-free, zero floating-point trust, stdlib-only) verifier running 6 exact checks.

## Reproduce

```bash
python3 -W error research/dec14-p5-cumulant-stability-and-multiscale-clusters-lrc/check_p5_cumulant_stability_and_clusters_lrc.py
python3 -W error -m unittest tests/test_checker.py
```

## Claim Status

- Analytic Theorems 1, 2, and 3 (and Lemmas 2a–2b): `HYPOTHESIS` (proof candidates awaiting independent review).
- Computational Checks 1–6: `REPRODUCED` (exact pure-`Fraction` arithmetic within stated scopes).
