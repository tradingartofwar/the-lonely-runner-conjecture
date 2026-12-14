# Universal Toeplitz Spectral Tilting, Parity Block-Diagonalization, and Automatic Eigenvector-Tilted Hankel Sieves

- **Date:** 2026-12-14
- **Branch:** `research/dec14-toeplitz-spectral-tilt-and-inverse-lrc`
- **Status:** `HYPOTHESIS` (analytic theorems awaiting independent review); `REPRODUCED` (exact pure-integer interval computations).

## Files

- [`TOEPLITZ_SPECTRAL_TILT_AND_INVERSE_LRC.md`](TOEPLITZ_SPECTRAL_TILT_AND_INVERSE_LRC.md): Self-contained proof note covering:
  - **Theorem 1 (`HYPOTHESIS`):** Exact spectral–variational duality ($\mathrm{ML}(V) > \delta \iff \inf_{\mathcal{K}} \lambda_{\min}(T_{\mathcal{K}}(V; \delta)) = 0 \iff \exists \mathcal{K}: \lambda_{\min}(T_{\mathcal{K}}) < 1$), exact parity block-diagonalization $T_{\mathcal{K}} \cong T_+ \oplus T_-$, and the two-axis spectral–Hankel certification hierarchy.
  - **Theorem 2 (`HYPOTHESIS`):** Single-Mode Toeplitz No-Go Theorem ($|\widehat{N_{1/(n+1)}}(k)| < \frac{n-1}{n+1}$ for all $n \ge 3$, every $V$, every $k \ge 1$) and necessary multi-mode inverse obstructions from $T_\pm(V; \delta) \succeq I$.
  - **Theorem 3 (`HYPOTHESIS`):** Exact Star-of-Triangles spectrum on primitive 3-term-divisibility-free sets and the $\sqrt{2n}\times$ asymptotic tilted-$\mathcal{H}_3$ amplification theorem ($\mathcal{H}_3(N_{1/(n+1)}; w_{\mathrm{star}}^*) = \frac{1}{\sqrt{2n}} + O(1/n)$ vs. uniform $\frac{1}{2n}$).
  - **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Self-certified pure-integer interval certification (`S = 10^18`, Machin $\pi$, alternating Taylor series, exact rational breakpoint summation-by-parts) across 15 canonical benchmarks (13/13 non-tight PASS, 2/2 tight Wills exact), 10 Almost-Wills perturbations (10/10 PASS), 15 seeded random sets (15/15 PASS), plus an explicit $n = 20$ `Almost-Wills [1..19, 21]` failure of degree-3 tilted $Q_m$ and its exact recovery by degree-5 tilted $R_5$ on the same `EVEN` ground state.
- [`check_toeplitz_spectral_tilt_and_inverse_lrc.py`](check_toeplitz_spectral_tilt_and_inverse_lrc.py): Self-contained pure-Python exact integer interval verifier (zero floating-point certification assertions).

## Reproducible Verification

```bash
python3 -W error research/dec14-toeplitz-spectral-tilt-and-inverse-lrc/check_toeplitz_spectral_tilt_and_inverse_lrc.py
python3 -W error -m unittest discover -s tests
```
