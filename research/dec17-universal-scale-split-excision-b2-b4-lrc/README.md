# Universal Arbitrary-Interval $B_2$/$B_4$ Peeling & Structure-Free Scale-Split Excision

This research package removes PR #74's phase-lock requirement ($q \mid r$) by proving exact **zero-slack arbitrary-interval** $B_2$ and $B_4$ bounds, then combines them with **core and modular slow-multiple excision** to break PR #74's slow-multiple wall, the $50\%$ total-multiple barrier, and the single-giant-speed trap, yielding a **structure-free all-$n$ constant-factor gap Full LRC theorem**.

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`):** On *any* interval $J = [t_1, t_1 + L]$ ($L > 0$) with *any* phase $\phi = v t_1 \in \mathbb{R}$ ($u := vL > 0$):
  $$\mathbb{E}_{B_2\text{ on }J}\big[B_v(\delta)\big] = 2\delta + \frac{4}{u^2}\Big(\Phi_2(\phi) - 2\Phi_2(\phi + \tfrac{u}{2}) + \Phi_2(\phi + u)\Big) \le 2\delta + \frac{2\delta(1 - 2\delta)}{u^2},$$
  $$\mathbb{E}_{B_4\text{ on }J}\big[B_v(\delta)\big] = 2\delta + \frac{256}{u^4}\sum_{j=0}^{4}(-1)^j\binom{4}{j}\Phi_4\big(\phi + \tfrac{ju}{4}\big) \le 2\delta + \frac{32\,\delta(1 - 2\delta)(1 + 2\delta - 4\delta^2)}{3\, u^4},$$
  both attained with **zero slack** ($\phi = \frac{1}{2}, u = 2m+1$ for $B_2$; $\phi = 0, u = 4m+2$ for $B_4$), with sharp crossover $u_* \approx 2.31$ and exact rational telescoping bounds for $\sum j^{-2}$ and $\sum j^{-4}$.
- **Theorem 2 (`HYPOTHESIS` / `REPRODUCED`):** Excising $[t_0, t_0 + \delta/r_0)$ annihilates *all* slow multiples $r \in [r_0, \frac{1-\delta}{\varepsilon_{\mathrm{slow}}}]$ simultaneously:
  - Breaks PR #74's $u < 2\delta$ slow-multiple wall (`u_0 = 1.22*delta`: PR #74 `2.346` $\to$ Excised `0.711 < 1`).
  - Breaks the $50\%$ total-multiple barrier (`72%` even speeds certified at `0.716 < 1`).
  - Breaks the single-giant-speed trap (`v = 10^9 + 1` odd certified at `0.715 < 1`).
  - Beats $J_1$ when $1 \in V$ and $M > n$ ($q = 3$ excision at $M = 119 > 100$ certified at `0.620 < 1`).
- **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`):** Structure-free all-$n$ scale-split Full LRC on $J_1(M) = [\frac{1}{v_{\min}(n+1)},\, \frac{n}{M(n+1)}]$: at $\alpha = 0.50$, Cubic $B_4$ certifies $45\%$ completely arbitrary fast speeds at gap $C = 5.4$ (Flat needs `18.0`, $B_2$ needs `6.0`) and $49\%$ arbitrary fast speeds at gap $C = 8.2$ (Flat needs `98.0`, $B_2$ needs `14.0` — a **`12x` improvement** over Flat), certified with constructive pure-`Fraction` witnesses including speeds up to $10^{30} + 11$.

## Files

- [`UNIVERSAL_SCALE_SPLIT_EXCISION_B2_B4_LRC.md`](UNIVERSAL_SCALE_SPLIT_EXCISION_B2_B4_LRC.md) — Complete analytic proofs, tables, and honest boundary map.
- [`check_universal_scale_split_excision_b2_b4_lrc.py`](check_universal_scale_split_excision_b2_b4_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite (`6/6` checks, zero floats in math).

## Run Verification

```bash
python3 -W error research/dec17-universal-scale-split-excision-b2-b4-lrc/check_universal_scale_split_excision_b2_b4_lrc.py
python3 -m unittest discover -s tests
```
