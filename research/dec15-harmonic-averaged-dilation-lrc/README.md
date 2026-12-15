# Harmonic-Averaged Infinitesimal Dilation ($\overline{\mathcal{D}}_2'$), Exact $s^{-3}$ Cancellation Identity, Universal $(x+y)$-Uniform Decay, and Refutation & Recovery of PR #45

This directory contains the proof candidate note and 6-check pure-`Fraction` verifier for the $s^{-3}$-averaged infinitesimal dilation sieve $\overline{\mathcal{D}}_2'(V; \delta_0; 2)$, its exact 1-line Harmonic-Average representation, universal $(x+y)$-uniform harmonic decay (eliminating the $u = 1$ divisibility pathology of PRs #44–#45), the 1-line Universal Zero-Zone Theorem for all $\alpha$, and explicit pure-`Fraction` refutation + recovery of PR #45's $\alpha = 1.05$ open question.

## Contents

- `HARMONIC_AVERAGED_DILATION_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and explicit open frontier question.
- `check_harmonic_averaged_dilation_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions).

## Reproducible Verification

```bash
python3 -W error research/dec15-harmonic-averaged-dilation-lrc/check_harmonic_averaged_dilation_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Exact $s^{-3}$ Cancellation & 1-Line Harmonic-Average Representation (Theorem 1):** Averaging $\mathcal{D}_2'(V; \delta)$ against $\frac{8}{3}\delta_0^2 \delta^{-3}\,d\delta$ on $[\delta_0, 2\delta_0]$ cancels $u w$ identically per mode, yielding $\widetilde{K}_2(x, y) = \frac{1}{2 x y}\int_{y - x}^{y + x} z\,h(z)\,dz$ with $h(z) = \frac{32}{3}\sum_{\lceil z \rceil \le m \le \lfloor 2 z \rfloor} \frac{1}{m}$.
2. **3-Line Telescoping Proof & Universal $(x+y)$-Uniform Decay (Theorem 2):** $D(r + 1) - D(r) = \frac{1}{16 r^2 (r+1)^2 (2r+1)} > 0$ proves $0 \le \widetilde{K}_2(x, y) \le \frac{32}{3}(H_{2k-1} - H_{k-1})$ for **all** $0 < x \le y$ with $x + y \ge k$ (no $x \cdot y$ denominator — completely eliminating the $u = 1$ divisibility pathology).
3. **1-Line Universal Zero-Zone Theorem & Linear-Height Coupling (Theorem 3):** For every $\alpha > 0$ ($\frac{\alpha}{n} \le \frac{1}{3}$), $p_{\mathrm{zero}}(V; \frac{\alpha}{n}) \ge 1 - \frac{3}{4\alpha^2} \implies \mathrm{ML}(V) > \frac{\alpha}{2n}$ (certifying `Wills`, `7-smooth`, and `divisors of 7560 / 55440` at $\alpha = 1.20$ in one line!). At $\alpha = 1.01$, failure forces $p_{\mathrm{red}}(u + w < 28 n) > 0.08279 + 2.46408\,p_{\mathrm{zero}}$.
4. **Honest Refutation & Full Recovery (Theorem 4):** Reproduces 3 exact multiplicative-shell counterexamples refuting PR #45 at $\alpha = 1.05$ (`S = 3/2` and `S = 2`), recovers all 3 under $\overline{\mathcal{D}}_2'$ at $\alpha = 1.01..1.03$, and documents the honest $\alpha = 1.02$ boundary (`2-layer 17-adic box`, passing at $\alpha = 1.01$).
