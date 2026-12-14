# Universal Pairwise Overlap Bound, Degree-2 Boolean Sieve No-Go Theorem, and Unified Phase–Boolean Hybrid Operator $\mathcal{S}_{\mathrm{hyb}, +}$

- **Date:** 2026-12-14
- **Branch:** `research/dec14-pairwise-nogo-and-hybrid-phase-boolean-lrc`
- **Status:** `HYPOTHESIS` (analytic theorems awaiting independent review); `REPRODUCED` (exact pure-`Fraction` and pure-integer interval certifications across 114 non-tight and 5 tight sets).

## Files

- [`PAIRWISE_NOGO_AND_HYBRID_PHASE_BOOLEAN_LRC.md`](PAIRWISE_NOGO_AND_HYBRID_PHASE_BOOLEAN_LRC.md): Self-contained proof note covering:
  - **Theorem 1 (`HYPOTHESIS`):** Universal Pairwise Overlap Bound ($\mathbb{E}[X_u X_v] \le \frac{1}{n+1}$ for all $n \ge 4$ and distinct $u < v$, equality for $n \ge 5$ iff $v = 2u$) and the 3-line **Universal Degree-2 Non-Negative Boolean Sieve No-Go Theorem** (no degree-2 Boolean sieve with $b_{ij} \ge 0$, including all Hunter–Worsley spanning-tree bounds, can certify full LRC for any $n \ge 4$; sharp at $n = 3$ via $V = \{1, 5, 25\}$ hitting $+\frac{1}{10}$).
  - **Theorem 2 (`HYPOTHESIS`):** Unified Phase–Boolean Hybrid Operator $\mathcal{S}_{\mathrm{hyb}, +}(V; \delta) = A_0 + B D^+ B^T$, proving simultaneous strict dominance $\lambda_{\max}(\mathcal{S}_{\mathrm{hyb}, +}) \ge \max(\lambda_{\max}(\mathcal{S}_{+, 1}), \mathcal{M}_5)$ — combining the non-decaying $\frac{1}{9}$ dissociated floor (all $n \ge 3$), zero critical threshold gap ($\varepsilon_{\mathrm{crit}} = 0$) near $\mathbf{A}_2$-exact tight sets, and phase resolution on razor-thin near-tight families.
  - **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`):** 100% pure-integer interval certification (`S = 10^18`, zero float trust) of zero-gap synergy on `Sporadic [1, 3, 4, 7]` at $\delta = \frac{1}{5} - 10^{-5}$ (strictly beating BOTH PR #35 and PR #36!), 20 canonical/extreme benchmarks (`16/16` PASS and **16/16 strictly beat PR #35 $\mathcal{S}_{+, 1}$**, up to `+0.1142` gain!), exhaustive $\binom{9}{6} = 84$ (`83/83` PASS, `1/1` tight), and `15/15` seeded random sets.
- [`check_pairwise_nogo_and_hybrid_phase_boolean_lrc.py`](check_pairwise_nogo_and_hybrid_phase_boolean_lrc.py): Self-contained pure-Python exact verifier.

## Reproducible Verification

```bash
python3 -W error research/dec14-pairwise-nogo-and-hybrid-phase-boolean-lrc/check_pairwise_nogo_and_hybrid_phase_boolean_lrc.py
python3 -W error -m unittest discover -s tests
```
