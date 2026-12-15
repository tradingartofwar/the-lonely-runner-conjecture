# PR #51: Farey-Modular Diophantine Multiplicity Theorem, Doubled-Diameter $q = 2$ Exactness at Anchor $\frac{1}{2}$, and General Multi-Scale Safe-Window Selector at Full LRC

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`FAREY_MODULAR_DIOPHANTINE_PEELING_AND_GENERAL_SELECTOR_LRC.md`](FAREY_MODULAR_DIOPHANTINE_PEELING_AND_GENERAL_SELECTOR_LRC.md) — Complete proofs of Theorems 1–4: the 6-line General Farey-Modular Diophantine Multiplicity Theorem (arbitrary modulus $q$, arbitrary anchor $\frac{p}{q}$, exact AP fast clusters of arbitrary step $d$ with universal disjointness $S < d \le n + 1 - 4 S$), Doubled-Diameter $q = 2$ Exact Degree-6 Contraction at anchor $\frac{1}{2}$ (width $D \le 2(n - 2)$, slow-set disjointness $S \le \frac{n - 1}{3}$), Soundness of the General Multi-Scale Safe-Window Selector $\mathcal{S}_6(V)$ at full LRC $\delta_0 = \frac{1}{n + 1}$, and exact verification + honest boundaries.
- [`check_farey_modular_diophantine_peeling_and_general_selector_lrc.py`](check_farey_modular_diophantine_peeling_and_general_selector_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-farey-modular-diophantine-peeling-and-general-selector-lrc/check_farey_modular_diophantine_peeling_and_general_selector_lrc.py
python3 -W error -m unittest discover -s tests -v
```
