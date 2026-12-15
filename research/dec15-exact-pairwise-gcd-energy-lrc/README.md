# Exact Pairwise Dilation Identity, Universal Active GCD-Product Energy Theorem, & Face-2 Inverse Dichotomy

This directory contains the proof candidate note and pure-`Fraction` exact rational verifier establishing the exact closed-form pairwise overlap identity, the Master Active GCD-Product Energy Theorem past $\frac{1}{2n}$, an $O(n^2)$ arbitrary-magnitude certifier, and the explicit Face-2 inverse dichotomy.

## Contents

- `EXACT_PAIRWISE_GCD_ENERGY_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and honest scope boundaries.
- `check_exact_pairwise_gcd_energy_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions, ~8.6s runtime).

## Reproducible Verification

```bash
python3 -W error research/dec15-exact-pairwise-gcd-energy-lrc/check_exact_pairwise_gcd_energy_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Exact Pairwise Overlap & Arithmetic Defect Identity (Theorem 1):** For coprime $u < w$, $\mathbb{E}[X_u(\delta) X_w(\delta)] = \frac{2\delta}{w} + 4\delta^2 - \frac{\Delta(u, w; \delta)}{uw}$ with $\Delta = (B - A) + \beta^2 - \alpha^2 = 2\delta u + (\alpha - \beta)(1 - \alpha - \beta) \in (0, 4\delta u)$, yielding exact $O(1)$ infinitesimal kernel $K(u, w; \delta_0) = \frac{(B-A)(B+A+1)}{uw} < \frac{k}{k-1}\cdot 4\delta_0^2$ ($u \ge \frac{k}{2\delta_0}$), universal finite-$s$ ceiling $4 s^2 \delta_0^2$, and the Master Pairwise GCD-Product Bound $\le 4s(s-1)\delta_0^2 + \min(\frac{s+1}{4uw}, \frac{4s\delta_0}{w})$.
2. **Master Active GCD-Product Energy Theorem (Theorem 2):** Proves $s\,g_V(\delta_0) - g_V(s\delta_0) \ge (s - 1)(1 - 2s n(n-1)\delta_0^2) - \mathcal{E}_{\mathrm{gcd}}(V; \delta_0, s)$ using zero Fourier analysis; certifies 9/9 large-$n$ / huge-speed families (up to $> 10^{68}$) strictly past $\frac{1}{2n}$ via the pure 8-line analytic bound alone, and yields unconditional corollaries for all large prime sets $P_n$ ($\to \frac{\sqrt{2}}{2n}$) and divisibility-tolerant lacunary sets ($\lambda \ge 38$).
3. **Exact Face-2 Inverse Dichotomy (Theorem 3):** Failure of Theorem 2 at $\alpha \in (1, \sqrt{2})$ forces $> \frac{c(\alpha, s)}{4 s^2 \alpha^2} n^2$ active pairs with $\frac{v_i v_j}{\gcd(v_i, v_j)^2} \le R n^2$ (e.g., $> n^2 / 360$ pairs with reduced product $\le 22.5 n^2$ at $\alpha = 1.20, s = \frac{5}{4}$).
4. **Exact $O(n^2)$ Arbitrary-Magnitude Certifier (Theorem 4):** Certifies 11/11 diverse large-$n$ families strictly past $\frac{1}{2n}$ up to $\alpha = 1.35$ (including `First 300 primes` and `Powers of 10` up to $10^{49}$) in $O(n^2)$ pure-`Fraction` time.
