# Wall-1 Overlap Anatomy, Zero-$C_2$ Quadratic Sieve $Q_{m^*}$, and Hankel–Stieltjes Moment Sieves

This directory contains the proof note and 100% exact-arithmetic (`Fraction` / integer) verifier dissecting **Wall 1** (the exponential-in-$1/\theta$ collapse of single-box Type-I overlap on $P$-rough sets) and introducing two zero-dilation moment sieve breakthroughs: the exact **zero-$C_2$ sieve $Q_{m^*}$** and the **Hankel–Stieltjes hierarchy** ($\mathcal{H}_3 = Q_{\mathrm{opt}}$, $\mathcal{H}_5$, and the integer-root witness $R_5$).

## Files

- [`WALL1_OVERLAP_ZERO_C2_AND_HANKEL_SIEVES.md`](WALL1_OVERLAP_ZERO_C2_AND_HANKEL_SIEVES.md) — Self-contained proof note (`HYPOTHESIS`) covering:
  - **Theorem 1:** Exact 4-line $\pi$-free Cube-GCD $\leftrightarrow$ Type-I inequality $\sum_{u < v} (\frac{\gcd(u,v)}{\max(u,v)})^3 \le \frac{4}{3} L(V)$; exact single-box small-$\delta$ obstruction ($L_{\mathrm{tot}} \equiv L_{\mathrm{I}}$ for $\delta \le \frac{1}{2M}$); two-term Paley–Zygmund overlap floor $L_{\mathrm{tot}} \ge L_{\mathrm{I}} + \frac{(\mathbb{E}[M_\delta^{\underline{2}}])^2}{2\mathbb{E}[M_\delta^{\underline{2}}] + \mathbb{E}[M_\delta^{\underline{3}}]}$; and elementary linear-in-$\theta$ standalone dense-box escape.
  - **Theorem 2:** Zero-$C_2$ quadratic sieve $Q_{m^*}$ ($m^* = 1 + 3(n - 2)\delta$) identically annihilating all pairwise correlations $C_2$, yielding the exact full-LRC 3-body cumulant criterion $g(\frac{1}{n+1}) \ge \frac{(n-1)(8n-25)}{(n+1)(4n-5)^2} - (\frac{n+1}{4n-5})^2 T_3(V; \frac{1}{n+1})$ for all $n \ge 4$.
  - **Theorem 3:** Universal Hankel–Stieltjes moment sieves $\mathcal{H}_3$ and $\mathcal{H}_5$ with exact Poisson laws $\frac{2-\lambda}{\lambda+2}$ and $\frac{2(3-\lambda)}{\lambda^2+4\lambda+6}$, exact integer-root degree-5 witness $R_5(a) = -\frac{1}{324}(a-1)(a-3)^2(a-6)^2 \le \mathbf{1}_{a=0}$ ($\mathbb{E}[R_5(\mathrm{Pois}(2))] = \frac{1}{9}$), and live deduplicated $\mathcal{H}_5(M_\delta)$ capturing 94.6%–100.0% of true $g(\frac{1}{n+1})$ on all 13 canonical speed families.
  - **Theorem 4:** Zero-dilation explicit full LRC $\Lambda_5(V) \ge 122\,n \implies \mathrm{ML}(V) > \frac{1}{n}$ for every $n \ge 5$ (30.8× sharper than PR #25's $C_4 = 3761$), plus explicit thresholds beyond $\frac{1}{n}$ to $\frac{1.10}{n}$ ($197\,n$), $\frac{1.25}{n}$ ($514\,n$), and $\frac{1.35}{n}$ ($1002\,n$).
- [`check_wall1_overlap_zero_c2_and_hankel_sieves.py`](check_wall1_overlap_zero_c2_and_hankel_sieves.py) — Exact rational verifier (`REPRODUCED` / `OBSERVED`, zero uncertified floating-point steps).

## Reproducing the verification

```bash
python3 -W error research/dec13-wall1-overlap-zero-c2-and-hankel-sieves/check_wall1_overlap_zero_c2_and_hankel_sieves.py
```
