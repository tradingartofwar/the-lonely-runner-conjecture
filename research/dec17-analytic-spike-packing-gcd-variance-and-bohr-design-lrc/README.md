# Analytic Spike-Packing Bounds, Height-Free GCD-Variance, and Polynomial-Height Bohr Design Caps

This directory attacks the core analytic bottleneck of the Adaptive Sperner–Euler + Bohr Lifting program (`Engine 5++`, PRs #80 & #82): bounding how many high-multiplicity collision spikes can coexist across Zones 1 and 2, and bounding continuous spike measure via scale-invariant GCD-energy.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` Pure-`int`/`Fraction` Checks)

1. **Theorem 1 (Exact Parseval–Cauchy–Schwarz GCD-Covariance & Height-Free Variance/Cantelli):** For all $n$, all $V \subset \mathbb{Z}_{>0}$ (zero height bound!), and all $\delta \in (0, \frac{1}{2})$, $|\operatorname{Cov}(B_u, B_v)| \le \frac{\sqrt{2\|a\delta\|(1-2\|a\delta\|)\cdot 2\|b\delta\|(1-2\|b\delta\|)}}{a b} \le \frac{\gcd(u,v)^2}{4 u v}$ (zero slack at $a = b = 1, \delta = \frac{1}{4}$), giving $\operatorname{Var}(M_V) < 2 + \frac{1}{4}\mathcal{G}_2(V)$ and an explicit Cantelli spike-measure cap.
2. **Theorem 2 (Symmetric CRT Pair-Folding & $r$-Wise Polynomial-Height Zone-2 Bohr Design Caps):** For every $r \ge 2$ and every $V \subset \{1, \dots, H\}$ with $H < \frac{1}{2}(n + 2)^r$, any $r$ distinct Zone-2 prime Bohr spikes intersect in at most $\lambda_r = 2^{r-1}$ runners (in particular $\lambda_2 = 2$ for quadratic height $H < \frac{1}{2}(n+2)^2$). Corrádi–Johnson ($r = 2$) and exact convex $r$-wise Jensen ($r \ge 3$) prove $O_{r, \alpha}(1)$ caps independent of $n$ on proportional Zone-2 Bohr spikes $K = \alpha n$ up to arbitrary polynomial height!
3. **Theorem 3 (Zone-1 Primorial Prime Budget, Large-Prime Disjointness, & Unbounded-Height Sperner Collapse):** Bounds hot primes $|\mathcal{P}_K^{(\ge Q)}(V)| \le \lfloor \frac{n \cdot \Omega_{\ge Q}(H)}{K} \rfloor$ and $|\mathcal{P}_K^{(>\sqrt{H})}(V)| \le \lfloor n / K \rfloor$, while showing that unbounded-height multi-prime families collapse to a size-1 Sperner maximal antichain $\mathcal{A}_K(V) = \{P\}$ (certifiable in 1 line).
4. **Theorem 4 (Exact Single-Angle Mass Retention & Continuous Triple-Zone Mega-Boss Certification):** Certifies the exact paired mass floor $\min_{\alpha} \int_0^1 Z_{\pm \alpha}(t)\,dt = \frac{103}{630}$ (attained at $\alpha = \frac{1}{4}$) and proves a true continuous Lebesgue integral $\int_0^1 W_{\mathrm{E5++}}(t) P_7(M_V(t))\,dt > 0 \implies g(V; \frac{1}{101}) > 0$ on a Triple-Zone Mega-Boss carrying simultaneous Zone-1 (`|R_13| >= 24`) and Dual Zone-2 (`37/103`, `38/107`, `|R_103| = |R_107| = 0`) spikes.

## Files

- `ANALYTIC_SPIKE_PACKING_GCD_VARIANCE_AND_BOHR_DESIGN_LRC.md` — theorem statements, self-contained analytic proofs (`HYPOTHESIS`), literature context (`LITERATURE`), and exact boundary analysis (`OPEN QUESTION`).
- `check_analytic_spike_packing_gcd_variance_and_bohr_design_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks, zero float trust in math).

## Reproduce

```bash
python3 -W error research/dec17-analytic-spike-packing-gcd-variance-and-bohr-design-lrc/check_analytic_spike_packing_gcd_variance_and_bohr_design_lrc.py
python3 -m unittest discover -s tests
```
