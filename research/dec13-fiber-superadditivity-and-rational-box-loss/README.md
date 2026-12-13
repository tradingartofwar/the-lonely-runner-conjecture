# Universal Type-I Loss Superadditivity & Zero-Sieve Rational-Box Bounds

**Date:** December 13, 2026  
**Status:** Proof candidates (`HYPOTHESIS`) awaiting independent review, paired with 100% exact integer / `Fraction` finite verifications (`REPRODUCED` / `OBSERVED`).

## Contents

- [`FIBER_SUPERADDITIVITY_AND_RATIONAL_BOX_LOSS.md`](FIBER_SUPERADDITIVITY_AND_RATIONAL_BOX_LOSS.md) — Proofs of Theorems 1–3:
  - **Theorem 1:** Unconditional disjoint-partition superadditivity $L_{\mathrm{I}}(V) \ge \sum_j L_{\mathrm{I}}(V_j)$, dilation invariance $L_{\mathrm{I}}(c V) = L_{\mathrm{I}}(V)$, and identical direct/reciprocal fiber lower bounds $\sum_{j=2}^r \frac{\gcd(s_{j-1}, s_j)}{s_j} \ge \sum_{j=2}^r \frac{1}{s_j}$.
  - **Theorem 2:** Explicit, zero-sieve, zero-matching Type-I loss bound on every density-$\theta$ subset of $[1, A]$ and every density-$\theta$ rational box $U \subseteq \xi \cdot \frac{[A]}{[B_0]}$ (handling both $A \ge B_0$ and $B_0 > A$ identically), with certified finite thresholds for $\theta = 1/2$ ($\mathrm{ML} > \frac{0.5018}{n}$ for $M_{\max} \ge 500$, $> \frac{0.5057}{n}$ for $M_{\max} \ge 5000$, approaching $\frac{0.50698 - o(1)}{n}$) and $\theta = 1/3$.
  - **Theorem 3:** Exact optimality of exponential-in-$1/\theta$ decay for pure Type-I loss via $P$-rough extremizers $W_P(A)$, paired with dichotomy escape to $\frac{1 - o(1)}{\sqrt{2}\, |W_P(A)|}$ via PR #22's infinitesimal spillover.
- [`check_fiber_superadditivity_and_rational_box_loss.py`](check_fiber_superadditivity_and_rational_box_loss.py) — Reproducible standard-library exact verifier (`Fraction` / integer arithmetic, outward-rounded logarithm bounds).

## Reproduce

```bash
python3 -W error research/dec13-fiber-superadditivity-and-rational-box-loss/check_fiber_superadditivity_and_rational_box_loss.py
```
