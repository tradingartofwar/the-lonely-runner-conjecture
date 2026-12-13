# Infinitesimal Dilation Spillover and the Inverse-Cube Harmonic Kernel

**Date:** December 13, 2026  
**Status:** Proof candidates (`HYPOTHESIS`) awaiting independent review, paired with 100% exact integer / `Fraction` finite verifications (`REPRODUCED` / `OBSERVED`).

## Contents

- [`INFINITESIMAL_SPILLOVER_AND_HARMONIC_KERNEL.md`](INFINITESIMAL_SPILLOVER_AND_HARMONIC_KERNEL.md) — Proofs of Theorems 1–4:
  - **Theorem 1:** Exact infinitesimal spillover identity $\Phi_{u, v}(\delta) = \frac{m_b(m_b+1) - m_a(m_a+1)}{H L}$, exact Farey-partition tightness $\Phi_{[1..n]}(\frac{1}{n+1}) \equiv 2$, and the $\mathcal{L}(V)$ quadratic lower bound.
  - **Theorem 2:** Sharp $M \ge 8$ no-go barrier for pure pairwise dilation averaging against any Borel probability measure on $[1, \infty)$.
  - **Theorem 3:** Exact harmonic cancellation ($T_j = 4/j$) and unimodal master bound for the extremal inverse-cube kernel $K_r(\delta) \propto \delta^{-3}$.
  - **Theorem 4:** Explicit, effective-for-all-$n \ge 4$ Compact-Box Density Theorem forcing $> 2.39\%$ of all ordered pairs into $\frac{10}{7} n < H + L < 16.31 n$ and $L < 4.00 n$ whenever $\mathrm{ML}(V) \le \frac{1}{2 n}$ (and $> 0.65\%$ into $1.38 n < H + L < 16.76 n$, $L < 4.11 n$ whenever $\mathrm{ML}(V) \le \frac{0.515}{n}$).
- [`check_infinitesimal_spillover_and_harmonic_kernel.py`](check_infinitesimal_spillover_and_harmonic_kernel.py) — Reproducible standard-library exact verifier (`Fraction` / integer arithmetic, outward-rounded Mercator bounds for $\ln r$, cross-checked against `lonely_runner.checker.feasible_intervals`).

## Reproduce

```bash
python3 -W error research/dec13-infinitesimal-spillover-and-harmonic-kernel/check_infinitesimal_spillover_and_harmonic_kernel.py
```
