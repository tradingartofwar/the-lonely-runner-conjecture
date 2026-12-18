# $C^1$ Local Notch Excision, Sharp Zone-2 Bohr Core Widths, and the Universal Subharmonic Measure Budget

This directory directly attacks the super-exponential exterior-growth and global mass-collapse wall isolated in PR #84 (Check 6) by replacing global frequency-1 zero lifting $Z_{\pm \alpha}$ with **compactly supported $C^1$ piecewise-cubic local notch excision** $N_{\pm \alpha, \eta}^{(1)}$, proving a $2\times$-sharpened Zone-2 Bohr spike core-width decay lemma, and establishing universal $O(n^{-2}) / O(n^{-3/2}) / O(n^{-1})$ excised measure budgets across all exploding Zone-2 Bohr spikes and all their exploding subharmonic echoes.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` Pure-`int`/`Fraction` Checks)

1. **Theorems 1A & 1B (Global Mass-Collapse Wall vs. $C^1$ Cubic Local Notch Excision):**
   - Any frequency-1 degree-$2p$ global lift $Z_{\pm \alpha}^{(p)}$ obeys the exact Cauchy–Schwarz/Beta cap $\max_\alpha \int_0^1 Z_{\pm \alpha}^{(p)}\,dt = \frac{16^p}{(4p+1)\binom{4p}{2p}}$ ($\frac{128}{315} < 0.4064$ at $p = 2$), collapsing mass exponentially as $\lesssim (0.406)^L$ across $L$ lifts while still leaking exterior tails.
   - Replacing $Z_{\pm \alpha}$ by the pure-rational $C^1$ piecewise-cubic local notch $N_{\pm \alpha, \eta}^{(1)}$ yields **exact zero exterior tail leak** on $\|t \pm \alpha\| \le \eta$ (for arbitrarily large $d$ and $R_{2d+1}^{\mathrm{skip}}(n)$), **linear mass loss** $\le 6\sum_{j=1}^L \eta_j$, and **exact closed-form $O(k^{-3})$ Fourier decay**.
2. **Theorem 2 (Sharp Zone-2 Bohr Spike Core-Width & Non-Wrapping Decay Lemma):**
   - For all $n \ge 5$, $H < \frac{1}{2}(n+2)^2$, $q \in (n+1, 2n+1]$, $\gcd(a, q) = 1$, and every offset $0 < |h| \le \frac{1}{q(n+1)}$, exact cancellation between the $+\frac{1}{q}$ and $-\frac{1}{q}$ residue classes proves
     $$M_{S_{q, a}}\!\left(\frac{a}{q} + h\right) \le \left\lceil \frac{\delta - 1/q}{q|h|} \right\rceil + \left\lceil \frac{\delta + 1/q}{q|h|} \right\rceil \le \left\lceil \frac{2}{q(n+1)|h|} \right\rceil + 1$$
     ($2\times$ sharper than the naive two-class bound; certified across `576` exact full-cluster offsets with `1`-runner sharpness `40 <= 41`).
3. **Theorem 3 (Universal Excised Measure Budgets Across All $n = 13..1000$):**
   - Combining PR #84's balanced threshold $K_{\mathrm{bal}} \ge 2\sqrt{n}$ ($L \le \lfloor \sqrt{n} \rfloor$) with Cauchy–Schwarz on pairwise overlaps $|S_i \cap S_j| \le 2$ proves $\sum_{j=1}^L M_j < 2n$ and $\sum_{j=1}^L M_j^2 < 2n^2$.
   - Using the exact odd-number subharmonic sum $\sum_{c=1}^{C_j} (2c - 1) = C_j^2$, total $C^1$-notch measure obeys:
     - **Tight primary cores:** $O(n^{-2})$ (`5.82e-04` at $n=100$ $\to$ `5.98e-06` at $n=1000$);
     - **Full primary cores:** $< \frac{6}{n^{3/2}}$ (`5.82e-03` at $n=100$ $\to$ `1.85e-04` at $n=1000$);
     - **Primary + ALL exploding $c$-subharmonic echoes:** $< \frac{4}{n}$ (`2.64e-02` at $n=100$ $\to$ `3.01e-03` at $n=1000$, retaining `99.70%` vs. $\le 7.51 \times 10^{-11}\%$ for global lifting!).
4. **Theorems 4A & 4B (Multi-Giant Fortresses & True Continuous Lebesgue Proof):**
   - **4-Giant 12-Barrier Peak-Aligned Fortress ($n = 100$):** Base $W_{12}^{\mathrm{top}} + P_{11}^{\mathrm{skip}}$ crashes `-80..-419`; 4 global lifts retain `3.458%` mass, while 4 $C^1$ local notches retain `92.982%` (`26.9x` advantage), flip all 4 grids positive, and prove the **true continuous Lebesgue integral** $\int_0^1 W_{\mathrm{notch}} P_{11}^{\mathrm{skip}}(M_V)\,dt \ge +2.7248 \times 10^{-3} > 0$ (`14,180` pure-integer cells, `0` subharmonic notches).
   - **6-Giant + 2-Medium Super-Fortress ($n = 200$):** 6 $C^1$ local notches + $P_{15}^{\mathrm{skip}}$ retain `98.129%` mass (`33.9x` over 6 global lifts), absorb both unlifted medium spikes with zero notches, and flip all 8 exact grids positive.
   - **Check 6 (Honest Monster Spike Boundary, $M = 88$ at `5/103`):** Certifies the exact `c = 1..4` subharmonic echo spectrum (`17` pairs, exact $C^1$ measure `36/10403 = 0.00346 < 96/10403 < 4/100`), flipping all 4 grids from `-1.54e+05` to `+0.51..+0.88`, while isolating the remaining open bridge (analytic moment control on unstructured Zone-3 spikes outside $\mathcal{E}$).

## Files

- `LOCAL_NOTCH_EXCISION_BOHR_WIDTH_AND_SUBHARMONIC_BUDGET_LRC.md` — full proofs (`HYPOTHESIS`), verified tables (`REPRODUCED`), literature context (`LITERATURE`), and honest open bridge (`OPEN QUESTION`).
- `check_local_notch_excision_bohr_width_and_subharmonic_budget_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks, `26.54s`, zero float trust).

## Reproduce

```bash
python3 -W error research/dec18-local-notch-excision-bohr-width-and-subharmonic-budget-lrc/check_local_notch_excision_bohr_width_and_subharmonic_budget_lrc.py
python3 -m unittest discover -s tests
```
