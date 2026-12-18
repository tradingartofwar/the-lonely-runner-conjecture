# Exact Left-Right Arc-Clipping Identity, GCD-Pruned Inclusion-Exclusion, and All-Forcing Core + Unbounded-Tail LRC (PR #92)

Widens PR #88's Left Jaw past the $\bar{\rho} = \frac{1}{2}$ barrier into all-forcing intermediate-GCD cores and pairwise-coprime primes via a 6-line exact geometric identity valid for all $n \ge 1$ and all $\delta \in (0, \frac{1}{2})$.

## Files
- [LEFT_RIGHT_ARC_CLIPPING_PRUNED_TENT_AND_ALL_FORCING_LRC.md](LEFT_RIGHT_ARC_CLIPPING_PRUNED_TENT_AND_ALL_FORCING_LRC.md): Proofs of Theorems 1A–1B, 2A–2B, and 3, exact hierarchy tables, and sharp separation diagnostics.
- [check_left_right_arc_clipping_pruned_tent_and_all_forcing_lrc.py](check_left_right_arc_clipping_pruned_tent_and_all_forcing_lrc.py): Pure-`int`/`Fraction` verifier (`6/6` checks, zero float trust).

## Headline Results
1. **Theorem 1A (Exact Left-Right Arc-Clipping Identity):** Proves an exact zero-interval-merging formula for $1 - g(V; \delta)$ valid for every $V = \{v_1 < \dots < v_n\}$ and every $\delta \in (0, \frac{1}{2})$, verified identically against independent interval-merging measure across extreme $\delta = \frac{2}{5}, \frac{7}{16}$, Wills, perturbed Wills, all-forcing cores, and primes.
2. **Theorem 1B (Monotone Swallowing Hierarchy):** $\Sigma_{\mathrm{LR}} \le \Sigma_{\mathrm{Part1}} \le \Sigma_{\mathrm{Near}} \le \Sigma_{\gcd} \le 2\delta n$. Single-prior `Partial1` alone crushes PR #91's `n = 40` all-forcing survivor (`1.3385 -> 0.9545 < 1`), a new `n = 80` all-forcing boss (`1.3161 -> 0.9592 < 1`), Wills minus 4 primes (`0.9802 < 1`), First 25 Primes (`0.9158 < 1`), and 25 high-height primes `[1009..1171]` (`0.9560 < 1`).
3. **Theorems 2A–2B & 3:** Proves exact pointwise GCD-pruned inclusion-exclusion + periodic potential $\Phi_v^{\mathrm{pruned}}$, certifies PR #91's 40-runner all-forcing core + `30` arbitrary giants up to $10^{50} + 23$ (`n = 70`, `E_tent = 0.84509 < 1`, `g >= 0.00057`), and proves the closed-form $B_1$ harvest ($\ge 3\times$ PR #88 for all $v > n + 1$).

## Reproducibility

```bash
python3 -W error research/dec18-left-right-arc-clipping-pruned-tent-and-all-forcing-lrc/check_left_right_arc_clipping_pruned_tent_and_all_forcing_lrc.py
python3 -m unittest discover -s tests
```
