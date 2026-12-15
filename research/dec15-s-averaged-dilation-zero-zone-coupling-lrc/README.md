# $s$-Averaged Dilation Spillover ($\overline{\mathcal{D}}_2$), Zero-Zone Credit, Algebraic Zero-Zone Coupling, & Divisibility $K_{r, s}$-Free Obstruction

This directory contains the proof candidate note and true-$O(1)$-per-pair pure-`Fraction` verifier for $s$-averaged quadratic dilation spillover $\overline{\mathcal{D}}_2(V; \delta_0; S)$, Zero-Zone Credit compensation, the 100% algebraically proved Zero-Zone Coupling Inequality, and the Divisibility Red-Zone $K_{r, s}$-Free Obstruction Theorem.

## Contents

- `S_AVERAGED_DILATION_ZERO_ZONE_COUPLING_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and explicit open frontier question.
- `check_s_averaged_dilation_zero_zone_coupling_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions, true $O(1)$ per-pair evaluation).

## Reproducible Verification

```bash
python3 -W error research/dec15-s-averaged-dilation-zero-zone-coupling-lrc/check_s_averaged_dilation_zero_zone_coupling_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Exact $O(1)$ Pure-`Fraction` $K_{\mathrm{bar}}(x, y; S)$ & Universal Bounds (Theorem 1):** Splitting $[A_1 + 1, B_S]$ at $B_1 = \lfloor x+y \rfloor$ and $A_S = \lfloor S(y-x) \rfloor$ computes $K_{\mathrm{bar}}(x, y; S)$ exactly in $O(1)$ time (independent of $\max(V)$), satisfying $K_{\mathrm{bar}} \le \frac{4(2S+1)}{3} + \frac{S+3}{4(S-1)xy}$, $K_{\mathrm{bar}} < \frac{8(S^2+S+1)}{3(S-1)}$, $K_{\mathrm{bar}} \equiv 0$ on $x + y \le \frac{1}{S}$, and exact ridge law $K_{\mathrm{bar}}(x, 1-x; S) = \frac{2}{x(1-x)}$.
2. **Zero-Zone Credit vs. Red-Zone Excess (Theorem 2):** Certifies 10/10 diverse families (`Wills`, `3/5/7-smooth`, `All 64 divisors of 7560`, `Shifted`, `Product`, `Primes`, `Powers of 2`, and `Resonant {1..15}U57*{1..15}`) strictly past $\frac{1}{2n}$ at $\alpha = 1.05$ under both $S = \frac{3}{2}$ and $S = 2$.
3. **100% Algebraic Zero-Zone Coupling Inequality & 1-Line Corollary (Theorem 3):** At $S = 2, \alpha = \frac{21}{20}$, failure $\overline{\mathcal{D}}_2 \le 0$ forces $p_{\mathrm{red}} > \frac{65}{2581} + \frac{1405}{2581} p_{\mathrm{zero}}$ (with $u w \le \frac{200}{13} n^2$). In particular, **every** speed set with $p_{\mathrm{zero}} \ge \frac{1258}{1993} \approx 63.1\%$ automatically satisfies $\mathrm{ML}(V) > \frac{1.05}{2n}$.
4. **Divisibility $K_{r, s}$-Free Obstruction (Theorem 4):** 3-line $\operatorname{lcm}(A)$ proof that $G_{\mathrm{div}}(V; W)$ has no $K_{r, s}$ whenever $r s > W$, and zero active length-2 divisibility paths in $[\frac{1}{2\delta_0}, \frac{1}{\delta_0}]$.
