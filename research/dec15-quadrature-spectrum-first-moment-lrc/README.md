# Quadrature-Spectrum Measures and Multi-Scale First-Moment Full LRC

This directory contains the analytic note and exact rational verifier for **Quadrature-Spectrum Measures** $d\mu_{S, m}(t) \propto S_V(t)^{2m}\,dt$ and their multi-scale products $d\mu_{\mathcal{P}, m}(t) \propto \prod_{j=1}^s S_{B_j}(t)^{2m}\,dt$ for the general Lonely Runner Conjecture (LRC) at full threshold $\delta_0 = \frac{1}{n+1}$ ($N = n + 1$ total runners, $k = n$ nonzero positive integer relative speeds $V$).

## Files

- [`QUADRATURE_SPECTRUM_FIRST_MOMENT_LRC.md`](QUADRATURE_SPECTRUM_FIRST_MOMENT_LRC.md):
  - **Theorem 1** (`HYPOTHESIS`, exact identities verified `REPRODUCED`): Exact all-$V$ $m = 1$ identity in terms of $(D_h, A_h)$ (explaining the $+T_3^{\mathrm{ord}}/n$ sum-rich barrier and octave $A_3$-bonus), exact flat-band all-$m$ master identity in terms of $(E_{2m}, R_{m+r, m-r})$, and the exact nonnegative Phase-Defect Integral Identity for $\mathcal{K}_m(A)$.
  - **Theorem 2** (`HYPOTHESIS`, polynomials & inequalities verified `REPRODUCED`): Exact closed-form AP polynomials $E_4(n), R_{3,3}(n), R_{4,4}(n)$, all-$n \ge 23$ ($m = 1$) and all-$n \ge 5$ ($m = 2$, limit $\frac{5}{12}$) flat-AP thresholds, 2D-GAP limit $\frac{5}{6}$, and universal Cauchy–Schwarz bound $R_{4,4}(V) \le n E_4(V)$.
  - **Theorem 3** (`HYPOTHESIS`, verified `REPRODUCED` up to $s = 10$ scales / $N = 201$ runners): Multi-Scale Product Quadrature-Spectrum Theorem via the elementary trapezoid majorant $T_{\delta_0, \varepsilon}$ and nonnegative-density Fourier bound $|\widehat{\prod P_j}(k)| \le 1$, proving full LRC $g_V(\frac{1}{n+1}) > 0$ across **arbitrarily many scales $s \ge 1$** plus up to **$36.8\%$ completely arbitrary remainders $R$** (at $m = 2$, zero combs, zero $Q_5$, zero exponential blowup in $s$).
  - **Theorem 4** (`REPRODUCED`): Pure-`Fraction` unpartitioned single-measure $S_V^{2m}$ full-LRC certifications on wide-ratio multi-scale hybrids (up to $5270\times$ span), $100\%$ doubling pairs, and $100\%$ 4-quadruplets where single-band and $1/q$ baselines fail.
  - **Honest Boundaries**: Sum-rich tight sets (Wills $\{1,\dots,n\}$, $T_3 > 0$, $g_V(\delta_0) = 0$), low-energy Sidon/sparse sets ($E_4 = O(n^2)$), and the explicit single-octave triviality guardrail ($t = \frac{1}{3\min V}$).
- [`check_quadrature_spectrum_first_moment_lrc.py`](check_quadrature_spectrum_first_moment_lrc.py):
  - Zero-float-trust exact integer and `fractions.Fraction` interval verifier covering all 6 check suites (exact Laurent identities, AP polynomials, Theorem 3 multi-scale trapezoid certificates up to $s = 10$ / $N = 201$, Theorem 4 wide-ratio unpartitioned certifications, independent rational lonely-time witness counterchecks, and honest boundaries).

## Reproducible Command

```bash
python3 -W error research/dec15-quadrature-spectrum-first-moment-lrc/check_quadrature_spectrum_first_moment_lrc.py
```
