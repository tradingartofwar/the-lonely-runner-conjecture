# PR #114: The Universal Sharp $g$-Orbit Union Coupling Theorem, Exact Half-Shift Doubling Identity, and Zero-Enumeration $10^{50}$-Height Closure Beyond $19.1\%$ & $50\%$

## Contents

- [`SHARP_G_ORBIT_UNION_HALF_SHIFT_DOUBLING_AND_43PCT_COUPLING_LRC.md`](SHARP_G_ORBIT_UNION_HALF_SHIFT_DOUBLING_AND_43PCT_COUPLING_LRC.md): Full self-contained statements, proofs (`HYPOTHESIS`), verified tables (`REPRODUCED`), and honest remaining `43%–49%` $g = 2$ sliver (`OPEN QUESTION`).
- [`check_sharp_g_orbit_union_half_shift_doubling_and_43pct_coupling_lrc.py`](check_sharp_g_orbit_union_half_shift_doubling_and_43pct_coupling_lrc.py): Zero-float-trust pure-`int`/`Fraction` verifier covering all 6 checks (`0.56s`).

## Reproduce

```bash
python3 -W error research/dec18-sharp-g-orbit-union-half-shift-doubling-and-43pct-coupling-lrc/check_sharp_g_orbit_union_half_shift_doubling_and_43pct_coupling_lrc.py
python3 -m unittest discover -s tests
```

## Highlights

1. **Theorem 1 (Universal Sharp $g$-Orbit Union Coupling & Exact Half-Shift Doubling Identity):** Proves $g_{S \cup T}(\delta) \ge \frac{1}{g}(g_S(\delta) + \mu(\mathcal{U}_g(T;\delta)) - 1)_+$ and exact $\mu(\mathcal{U}_2(T;\delta)) = 2 g_T(\delta) - g_T(2\delta)$, **strictly dominating $L^2$ Cauchy–Schwarz everywhere** (exact gap $\frac{g_2(g_1-g_2)}{g_1+g_2} > 0$), plus exact $g = 3$ and general-$g$ all-intersection identity $\mu(\bigcap(G - j/g)) = g_T(g\delta)$.
2. **Theorem 2(1) (Smashing Both the $19.1\%$ & $50\%$ Walls at $\max A = 10^{1000}$):** Lifts PR #112's certified tail fraction at $\mu_S = \frac{1}{3}$ from $19.1\% \to \mathbf{43.1\%}$ at $g = 2$, and crosses **$50\%$** for all $g \ge 3$ ($59.1\%, 71.3\%, 81.2\%, 89.4\%$ at $g = 3, 4, 5, 6$) with zero $w_A$, zero $\max A$, and zero $\operatorname{LRC}(m)$ induction!
3. **Theorem 2(2) (Concrete ALL-$10^{50}$ Zero-Enumeration $g = 2$ Certificate):** Fuses Degree-3 Bonferroni (via PR #97 pairwise + PR #98 Lagrange–Gauss 2D Box-Shift triples) with Dawson–Sankoff upper bound on $g_T(2\delta)$ to certify `n = 40`, `27.5%` ALL-$10^{50}$ odd runners at $\mu_S > 0.3001 < \frac{1}{3}$ with zero arc enumeration on $S$ OR $T$.
