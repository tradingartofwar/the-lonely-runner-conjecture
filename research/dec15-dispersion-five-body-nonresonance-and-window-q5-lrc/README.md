# PR #54: Zero-Wing Smooth-Window Degree-5 Bonferroni Dispersion Theorem, Unconditional 5-Body Non-Resonance Full-LRC Theorems (Including Flat-Ratio Non-Lacunary Sets $v_n/v_1 \to 1$), and the Structure vs. Dispersion Dichotomy

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`DISPERSION_FIVE_BODY_NONRESONANCE_AND_WINDOW_Q5_LRC.md`](DISPERSION_FIVE_BODY_NONRESONANCE_AND_WINDOW_Q5_LRC.md) — Complete proofs of Theorems 1–4:
  - **Theorem 1:** Zero-Wing Smooth-Window Degree-5 Bonferroni Dispersion Inequality via 4-fold boxcar spline sandwich $S_{\delta_0, \eta\delta_0}^\pm$, two-line elementary-symmetric telescoping $0 \le e_r(U) - \binom{M}{r} \le \sum_j D_j e_{r-1}(U_{\setminus j})$ (zero repeated indices!), exact bivariate symbolic polynomial proof that $\Phi_5(n, k) > \frac{1}{30}$ for **all** $n \ge 2$ and **all** $0 \le k \le n$ (`21/21` strictly positive coefficients!), and uniform scale-invariant $\ell^1$ Fourier norm bound $A_U(\frac{1}{500}) < 8$;
  - **Theorem 2 & Corollary 2.1:** Unconditional Full-LRC Theorem for all 5-body $H_n$-non-resonant speed sets ($H_n = \lceil 2272(n+1)^{4/3}\rceil$, Theorem 2A), explicit **non-lacunary, non-GAP flat-ratio** infinite family $V = \{M + b_1, \dots, M + b_n\}$ with $v_n / v_1 \to 1$ satisfying $\mathrm{ML}(V) > \frac{1}{n+1}$ unconditionally (Corollary 2.1), and Windowed 5-Body Dispersion behind arbitrary slow sets $V_{\mathrm{slow}}$ on any safe gap $J$ whenever $\Delta_{\mathrm{lin}} \ge \frac{21 k^{5/4}}{|J|}$ (Theorem 2B);
  - **Theorem 3:** Zero-Wing Exact Flat & Fejér-Triangle Window Sieves ($Q_5^W, Q_7^W$) and the explicit **Structure ($D$-GAP Unwrapping, PR #51–#53) vs. Dispersion ($Q_5^W$, PR #54) Full-LRC Dichotomy**;
  - **Theorem 4:** 6 pure-`Fraction` verification checks (`5.53s`, 0 floating-point trust) including symbolic positivity, Corollary 2.1 flat-ratio sets, `6/6` extreme non-GAP adversaries (`68%–96.6%` of exact lonely measure), exact additive 4-body energy contrast (`3.1x–13.2x` lower; up to `494x` lower off-diagonal), `40/40` reproducible non-GAP batch, and honest dichotomy boundaries where structured AP / 2D-GAP clusters break $Q_5$ (`-139.7`, `-2.25`) and are immediately recovered by PR #51/#52 unwrapping.
- [`check_dispersion_five_body_nonresonance_and_window_q5_lrc.py`](check_dispersion_five_body_nonresonance_and_window_q5_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, `~5.5s`, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-dispersion-five-body-nonresonance-and-window-q5-lrc/check_dispersion_five_body_nonresonance_and_window_q5_lrc.py
python3 -W error -m unittest discover -s tests -v
```
