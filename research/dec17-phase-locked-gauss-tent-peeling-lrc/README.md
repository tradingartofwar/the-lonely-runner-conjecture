# Phase-Locked Gauss–Tent ($B_2$) Peeling & Smooth-Kernel Peak-Density Dichotomy

This research package upgrades PR #72's flat phase-locked modular-interval peeling to second-order **Gauss–Tent ($B_2$) peeling** and maps the higher-order $C^{k-1}$ kernel hierarchy (`Beta(3, 3)` and Cubic $B$-Spline $B_4$).

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`):** On any phase-locked interval $[t_0, t_0 + \varepsilon]$ ($r t_0 \in \mathbb{Z}$, $u := r\varepsilon > 0$), weighting by the symmetric tent density $w_{\mathrm{tent}}$ and integrating by parts twice yields the exact identity
  $$\mathbb{E}_{w_{\mathrm{tent}}}\big[B_r(\delta)\big] = 2\delta + \frac{4}{u^2}\Big(\Phi_2(u) - 2\Phi_2(u/2)\Big) \le 2\delta + \frac{2\delta^2(1 - 2\delta)}{(1 + 2\delta)\, u^2},$$
  attained with **zero slack** at $u = 2m \pm \frac{2\delta}{1+2\delta}$, and exact sub-period identity $\mathbb{E}_{w_{\mathrm{tent}}}[B_r(\delta)] = \frac{2\delta^2}{u^2}$ on $2\delta \le u \le 1-\delta$.
- **Theorems 2 & 4 (`HYPOTHESIS` / `REPRODUCED`):** Replaces PR #72's divergent harmonic tail $\sum_{r \in R_q} r^{-1}$ with a convergent $\delta^2 \sum_{r \in R_q} r^{-2}$ bound and exact telescoping distinct-multiple cap $\sum_{j=m_1}^{m_1+s-1} j^{-2} < (m_1 - \frac{1}{2})^{-1}$ (independent of $s$), certifying zero- and negative-scale-gap interleaved benchmarks ($n = 100, q \in \{2, 3, 5, 101\}$) where flat peeling fails (`1.28–2.60` $\to$ `0.73–0.90 < 1`).
- **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`):** Establishes the sub-period gains of `Beta(3, 3)` (`20.5x` smaller than Tent at $u = 1, \delta = \frac{1}{101}$) and Cubic $B_4$ (`1,913x` smaller), alongside the sharp **Peak-Density Dichotomy $w(\frac{1}{2}) \le 2$** at $u = 2$ (`B_4` overshoots $2\delta$ by $+\frac{2}{3}\delta$; `Tent` equals $2\delta$; `Beta(3, 3)` stays strictly below $2\delta$) and demonstrates three-way separation benchmarks where `Tent`, `Beta(3, 3)`, and `B_4` each win in their respective regimes.
- **Honest Boundaries (`REPRODUCED` / `OPEN QUESTION`):** Very slow multiples ($r\varepsilon < 2\delta$, e.g., $r = 2$ on Tight Wills `{1..20}`) force $\mathbb{E}_w[B_r] \to 1$ for every continuous kernel on $[t_0, t_0 + \varepsilon]$, requiring discrete Ramanujan–totient measures $\nu_q^*$ (PR #70).

## Files

- [`PHASE_LOCKED_GAUSS_TENT_PEELING_LRC.md`](PHASE_LOCKED_GAUSS_TENT_PEELING_LRC.md) — Complete analytic derivations, verified tables, and open boundaries.
- [`check_phase_locked_gauss_tent_peeling_lrc.py`](check_phase_locked_gauss_tent_peeling_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite (`6/6` checks, zero floats in math).

## Run Verification

```bash
python3 -W error research/dec17-phase-locked-gauss-tent-peeling-lrc/check_phase_locked_gauss_tent_peeling_lrc.py
python3 -m unittest discover -s tests
```
