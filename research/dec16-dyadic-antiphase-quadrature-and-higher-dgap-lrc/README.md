# Dyadic Anti-Phase Odd Quadrature Kernels, Exact Sign-Locking Identities, and Multi-Scale 2D/3D/4D-GAP & Sparse-Flat Full LRC

This directory contains the analytic write-up and zero-float-trust exact rational verifier for **Dyadic Anti-Phase Odd Quadrature Kernels** $D_J(x) = \sum_{j=0}^{J-1} (-1)^j c_j \sin(2\pi \cdot 2^j x)$ and their application to multi-scale 1D–4D GAPs and sparse ($12\%$–$30\%$-dense) random flat blocks for the full Lonely Runner Conjecture ($\delta_0 = \frac{1}{n+1}$).

## Contents

- [DYADIC_ANTIPHASE_QUADRATURE_HIGHER_DGAP_LRC.md](DYADIC_ANTIPHASE_QUADRATURE_HIGHER_DGAP_LRC.md) — Complete proofs (`HYPOTHESIS`), exact verified tables (`REPRODUCED`), honest boundaries, preserved negative findings, and open questions (`OPEN QUESTION`).
- [check_dyadic_antiphase_quadrature_lrc.py](check_dyadic_antiphase_quadrature_lrc.py) — Standalone stdlib pure-integer/`fractions.Fraction` verifier (6 checks; runs in $\approx 3.0\text{s}$ under `python3 -W error`).

## Key Results

1. **Theorem 1 (Exact All-Flat-Set Dyadic Path-Graph Identities at $m = 1$, `HYPOTHESIS` / `REPRODUCED`):** Zero-error identities for $D_2(x) = \sin(2\pi x) - \sin(4\pi x)$ on every $\frac{5}{4}$-flat set and $D_3(x) = c_0\sin(2\pi x) - c_1\sin(4\pi x) + c_2\sin(8\pi x)$ on every $\frac{9}{8}$-flat set in terms of exact linear-relation counts $(A_3, B_{1,2;3}, B_{1,3;4}, B_{1,4;5})$, certifying 1D-APs ($0.640 < 1$) and $80\%$-dense random flat sets ($0.947 < 1$) at **degree $m = 1$**.
2. **Theorem 2 (Odd vs. Even Sign-Locking Dichotomy, `HYPOTHESIS` / `REPRODUCED`):** Proves algebraically why alternating dyadic **odd** kernels lock all $A_3(V)$ terms constructively ($2c_1 + c_2 + c_4 \approx 8\delta$), while the **even** cosine analogue $E_2(x) = \cos(2\pi x) - \cos(4\pi x)$ suffers exact cancellation ($2c_1 - c_2 - c_4 \approx 0$).
3. **Theorem 3 (Universal $D_3(5,-7,5)$ at $m = 2$ + Multi-Scale Fusion, `HYPOTHESIS` / `REPRODUCED`):**
   - Slashes 1D-AP $\kappa_2$ by $7.1\times$ (`0.4191` $\to$ `0.0587`), certifying **$5$ lacunary 1D-AP scales $+$ $46.5\%$ completely arbitrary high-frequency $R$** (pure first-moment, $N=188$, $\mathbb{E}[M_V] \le 0.9618 < 1$).
   - Drops **2D-GAP $5 \times 5$** to $\kappa_2 = 0.2394 < 0.50$ at $m=2$, **3D-GAP $3\times 3\times 3$** to $\kappa_2 = 0.4312 < 0.50$ (unlocking first-ever multi-scale 3D-GAP + all-$\alpha \in [0.10, 0.90]$ Block-Bonferroni fusion up to $N = 271$ and an $N = 217$ 4-species cocktail!), **4D-GAP $3\times 3\times 2\times 2$** to $\kappa_2 = 0.8226 < 1$ (certifying 5-scale 4D-GAP $+$ arbitrary $R$, $N = 191$), and **$70\%$/$88\%$-deleted random flat blocks** to $\kappa_2 = 0.3817 < 0.50$ / $0.9082 < 1$!

## Reproduce

```bash
python3 -W error research/dec16-dyadic-antiphase-quadrature-and-higher-dgap-lrc/check_dyadic_antiphase_quadrature_lrc.py
```
