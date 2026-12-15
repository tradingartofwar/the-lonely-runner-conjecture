# PR #52: Latent-Torus $\mathbb{T}^D$ Unwrapping Theorem for $D$-Dimensional Generalized Arithmetic Progressions at Full LRC

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`LATENT_TORUS_GAP_UNWRAPPING_AND_MULTIDIM_LRC.md`](LATENT_TORUS_GAP_UNWRAPPING_AND_MULTIDIM_LRC.md) — Complete proofs of Theorems 1–4: the 5-line Universal $D$-Dimensional Latent-Torus Unwrapping Theorem (exact nested carry spacing $\Delta_{\min}(t)$ forcing $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le \lceil \frac{2 s\delta_0}{\Delta_{\min}(t)} \rceil$), Bézout Phase-Locked Exact Degree-6 Band for arbitrary-size 2D-GAPs independent of $L_1, L_2$ (certified up to `n = 104` at full LRC $\delta_0 = \frac{1}{105}$), Wide $L_1$-Class Farey Band for $L_1 \le 6$ 2D-GAPs, and exact 3D-GAP (`3x3x4`, `n = 37`) verification.
- [`check_latent_torus_gap_unwrapping_and_multidim_lrc.py`](check_latent_torus_gap_unwrapping_and_multidim_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-latent-torus-gap-unwrapping-and-multidim-lrc/check_latent_torus_gap_unwrapping_and_multidim_lrc.py
python3 -W error -m unittest discover -s tests -v
```
