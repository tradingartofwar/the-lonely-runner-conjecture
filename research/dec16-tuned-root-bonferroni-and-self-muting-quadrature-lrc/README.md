# Tuned-Root Bonferroni Polynomials $P_5^{(b)}(m)$, Exact Universal Simplex Envelopes, and Unified Self-Muting Odd-Quadrature Full LRC

This directory contains the analytic write-up and zero-float-trust exact integer/rational verifier for **Tuned-Root Degree-5 Bonferroni Polynomials** $P_5^{(b)}(m) = \frac{(1-m)(2-m)(3-m)(b-m)^2}{6b^2}$ paired with **Self-Muting Odd Quadrature Measures** $d\mu_{\sin^{2r+1}, V}(t) \propto (\sum_{v \in V} \sin^{2r+1}(2\pi v t))^2\,dt$ for the full Lonely Runner Conjecture ($\delta_0 = \frac{1}{n+1}$).

## Contents

- [TUNED_ROOT_BONFERRONI_SELF_MUTING_LRC.md](TUNED_ROOT_BONFERRONI_SELF_MUTING_LRC.md) — Complete proofs (`HYPOTHESIS`), exact verified tables (`REPRODUCED`), honest boundaries, preserved limitations, and open questions (`OPEN QUESTION`).
- [check_tuned_root_bonferroni_self_muting_lrc.py](check_tuned_root_bonferroni_self_muting_lrc.py) — Standalone stdlib pure-integer/`fractions.Fraction` verifier (6 checks; zero floats in certification; full 13-family exact integer summation-by-parts runs in $\approx 7$ minutes under `python3 -W error`).

## Key Results

1. **Theorem 1 (Tuned-Root Bonferroni Family & $3\times$–$4\times$ Syzygy Tolerance, `HYPOTHESIS` / `REPRODUCED`):** $P_5^{(b)}(m) = 1 - \binom{m}{1} + \binom{m}{2} - \binom{m}{3} + \frac{8(b-2)}{b^2}\binom{m}{4} - \frac{20}{b^2}\binom{m}{5} \le \mathbf{1}_{m=0}$ achieves exact $\mathbb{E}_{\mathrm{Pois}(2)}[P_5^{(b)}] = \frac{(b-4)(12-b)}{3b^2}$, uniquely maximized at $b = 6$ ($\frac{1}{9}$, $+66.7\%$ over classical $\Psi_5$'s $\frac{1}{15}$, $3.0\times$ 5-body syzygy tolerance) and achieving $4.0\times$ 5-body syzygy tolerance at $b = 8$ ($\frac{1}{12}$, $e_5$ weight $\frac{5}{16}$).
2. **Theorem 2 (Exact Raw-Degree 2D Bernstein Universal Simplex Theorem, `HYPOTHESIS` / `REPRODUCED`):** Certifies $P_5^{(b)}(p) \ge L_{1/2}^{(b)}(\Lambda)$ on $[0, \frac{1}{2}]^q$ across all 10 cells at raw degree $(5, 4)$ with zero subdivision for every $b \in \{5, 6, 7, 8\}$ (sharp cutoff at $b = 9$), preserving PR #62–#64's exact $\kappa < \frac{1}{2}$ fusion threshold.
3. **Theorem 3 (Universal Self-Muting Origin- & Half-Turn-Spike Annihilation, `HYPOTHESIS` / `REPRODUCED`):** $4\sin^3(2\pi x)$ and $16\sin^5(2\pi x)$ slash the 36-runner 4D-GAP origin spike from $-65.97$ to $\le 3.06\times 10^{-3}$ ($\sin^3$) and $\le 1.36\times 10^{-6}$ ($\sin^5$, $4.85\times 10^7\times$ reduction).
4. **Theorem 4 (Unified Single-Formula Certification Across 13 Unpartitioned Families, `REPRODUCED`):** **One** fixed degree-$m=1$ formula $\mathbb{E}_{\mu_{\sin^3}}[P_5^{(8)}(M_V)] > 0$ certifies 12 unpartitioned families simultaneously (`AP`, `2D-GAP`, `3D-GAP`, `4D-GAP`, `Rand 50%/20%/6%-dense`, `Tangled 3-layer`, `4-Quads`, `Doubling 8 wide`, `Lacunary 2^k/3^k`, closing PR #64's $6\%$-dense boundary!), plus `Primes (25)` under $\sin^5 + P_5^{(6)}$, all counterchecked with independent rational lonely times.

## Reproduce

```bash
python3 -W error research/dec16-tuned-root-bonferroni-and-self-muting-quadrature-lrc/check_tuned_root_bonferroni_self_muting_lrc.py
```
