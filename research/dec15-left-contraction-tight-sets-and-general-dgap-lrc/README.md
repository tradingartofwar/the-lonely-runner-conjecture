# PR #53: Exact Infinitesimal Left-Contraction $\mathcal{L}_{2d+2}^-$ Breaking Tight Zero-Measure Sets, General $D$-GAP Cubic $B$-Spline Dual Non-Resonance Existence (All $D \ge 2$), and Unified Selector $\mathcal{S}_6^{\mathrm{GAP},-}$ at Full LRC

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`LEFT_CONTRACTION_TIGHT_SETS_AND_GENERAL_DGAP_LRC.md`](LEFT_CONTRACTION_TIGHT_SETS_AND_GENERAL_DGAP_LRC.md) — Complete proofs of Theorems 1–4:
  - **Theorem 1:** 6-line Exact Infinitesimal Left-Contraction Theorem $\mathcal{L}_{2d+2}^-(V; \delta_0) \le g_V(\delta_0) + \delta_0(-g_V'(\delta_0^-))$ breaking the zero-measure tight-set obstruction directly (plus **Corollary 1.1**, an all-$n \ge 1$ degree-2 exact closed form $\mathcal{L}_2^-(\{1, \dots, n\}; \frac{1}{n+1}) = \sum_{\gcd(a,n+1)=1}\frac{1}{q_L(a)q_R(a)} > 0$ for tight Wills sets);
  - **Theorem 2:** General $D$-dimensional carry-clearance band formula (Theorem 2A) and 5-line Cubic $B$-Spline Fourier Dual Non-Resonance Existence Theorem for **all** $D \ge 2$ (Theorem 2B + 3-line geometric-step infinite family Corollary 2.1), verified bit-exact on 3D-GAP (`n = 82`) and 4D-GAPs (`n = 55, 82`);
  - **Theorem 3:** Soundness of the Unified Full-LRC Selector $\mathcal{S}_6^{\mathrm{GAP},-}(V)$ combining global left-contraction, scale-gap / micro-window peeling, and $D$-GAP latent-torus unwrapping;
  - **Theorem 4:** 6 pure-`Fraction` checks covering tight sets, 3D/4D-GAPs, 12 canonical hard benchmarks, 6 extreme non-GAP adversaries (quadratic, cubic, random `[10k,100k]`, primes, twin-GAP conflict), a 55-case reproducible batch, and 2 honest boundaries with immediate recoveries.
- [`check_left_contraction_tight_sets_and_general_dgap_lrc.py`](check_left_contraction_tight_sets_and_general_dgap_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, `~6.8s`, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-left-contraction-tight-sets-and-general-dgap-lrc/check_left_contraction_tight_sets_and_general_dgap_lrc.py
python3 -W error -m unittest discover -s tests -v
```
