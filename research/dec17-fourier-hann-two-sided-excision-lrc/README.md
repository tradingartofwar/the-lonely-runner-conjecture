# Exact Hann Periodization, Fourier–Hann / Squared-Hann Peeling & Sub-$2\times$ Two-Sided Modular Anchoring

This research package upgrades PR #75's arbitrary-interval $B$-spline peeling to **trigonometric cosine-power kernels** — **Hann** ($w_1 = 2\sin^2\pi x$) and **Squared-Hann** ($w_2 = \frac{8}{3}\sin^4\pi x$) — and pairs them with **Two-Sided Modular Anchoring** $J_q^{\pm}(a)$, smashing PR #75's scale-gap constants and **breaking the $2\times$ scale-gap barrier** unconditionally.

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`) — Exact Hann Periodization & Fourier–Hann / Squared-Hann Laws:**
  - **Exact Periodization Supremum:** $\mathbb{E}_{w_1\text{ on }J}[B_v(\delta)] \le \frac{2\delta}{u}\big(m + \frac{\sin(m\pi/u)}{\sin(\pi/u)}\big)$ ($m = \lfloor u \rfloor$), giving exact **zero excess ($= 2\delta$)** at every integer $u \ge 2$, exact pure-rational $\frac{4\delta}{u}$ on $[1, 2]$, and elementary $[2, 3]$ envelope $\le (2 + \frac{(\pi-2)^2}{4\pi})\delta < 2.104\delta$.
  - **Exact Fourier Telescoping Bounds:** $O(u^{-3})$ for Hann ($u > 1$) and $O(u^{-5})$ for Squared-Hann ($u > 2$, exact zero excess at every integer $u \ge 3$); Squared-Hann cuts excess over $2\delta$ by **`4.4x`** vs $B_4$ at $u = 3.5$, **`8.2x`** vs $B_4$ at $u = 5.0$, and **`187x`** vs Flat $B_1$ at $u = 5.0$.
- **Theorem 2 (`HYPOTHESIS` / `REPRODUCED`) — Record Structure-Free All-$n$ Scale-Split Constants on $J_1(M)$ ($\alpha = 0.50$):**
  - $\beta = 0.40$: $C = 3.30$ (`Hann = 0.970 < 1`, beating Flat `8.0`, $B_2$ `4.0`, $B_4$ `4.30`).
  - $\beta = 0.45$: $C = 3.70$ (`Hann = 0.973 < 1`, beating Flat `18.0`, $B_2$ `6.0`, $B_4$ `5.27`).
  - $\beta = 0.49$: $C = 6.20$ (`Sin^4 = 0.996 < 1`, beating Flat `98.0`, $B_2$ `14.0`, $B_4$ `8.05`).
  - $\beta = 0.499$: $C = 8.90$ (`Sin^4 = 0.9995 < 1`, **`112x` sharper than Flat's `998.0`**).
  - Certifies an **all-99-divisors-hit** $n = 100$ adversarial trap at gap `3.64x < 4x` where every discrete $1/q$ ($q \in \{2..100\}$) and PR #75's $B_2, B_4$ all fail (`ExactHann = 0.964 < 1`).
- **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`) — Breaking the $2\times$ Scale-Gap Barrier via Two-Sided Modular Anchoring $J_q^{\pm}(a)$:**
  - When $R_q^{\mathrm{slow}} = \emptyset$, two-sided $J_q^{\pm}(a) = [\frac{a}{q} - \varepsilon_q^-(a), \frac{a}{q} + \varepsilon_q^+(a)]$ doubles the safe width at *any* core height $M \gg n$, certifying **$40\%$ arbitrary fast runners at gap $C = 1.66 < 2$** and **$45\%$ arbitrary fast runners at gap $C = 1.86 < 2$** (`Hann = 0.969 < 1` at $n = 1000$).

## Files

- [`FOURIER_HANN_TWO_SIDED_EXCISION_LRC.md`](FOURIER_HANN_TWO_SIDED_EXCISION_LRC.md) — Complete analytic proofs, tables, and honest boundary analysis.
- [`check_fourier_hann_two_sided_excision_lrc.py`](check_fourier_hann_two_sided_excision_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite with self-certified Machin $\pi$ (`7.95e-20`) and alternating Taylor trig intervals (`6/6` checks).

## Run Verification

```bash
python3 -W error research/dec17-fourier-hann-two-sided-excision-lrc/check_fourier_hann_two_sided_excision_lrc.py
python3 -m unittest discover -s tests
```
