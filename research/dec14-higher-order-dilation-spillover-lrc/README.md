# Higher-Order Dilation Spillover ($\mathcal{D}_{2d+2}'$), Type-II Thresholds Beyond $\frac{1}{n}$, and All-$n$ Zero-Spillover Rigidity

This directory contains the proof candidate note and pure-`Fraction` exact rational verifier extending Hu & Jing's (`arXiv:2610.23790`, Oct 16, 2026) quadratic dilation-spillover framework (Lemma 4.3 & Prop. 4.4) to an arbitrary even-degree hierarchy $\mathcal{D}_{2d+2}$ / $\mathcal{D}_{2d+2}'$.

## Contents

- `HIGHER_ORDER_DILATION_SPILLOVER_LRC.md`: Full mathematical statements, proofs (`HYPOTHESIS`, awaiting independent review), 2025–2026 literature context (snapshot 2026-12-14), and honest scope boundaries.
- `check_higher_order_dilation_spillover_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions, ~2s runtime).

## Reproducible Verification

```bash
python3 -W error research/dec14-higher-order-dilation-spillover-lrc/check_higher_order_dilation_spillover_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Universal Hierarchy ($\mathcal{D}_{2d+2}$ & $\mathcal{D}_{2d+2}'$):** Using $\psi_{2d+2}(a) - (a - 1)_+ = \sum_{k=2d+2}^{a-1} \binom{k-2}{2d}(a - k)_+ \ge 0$ and Hu–Jing Lemma 4.3, $\mathcal{D}_{2d+2}'(V; \delta_0) \le g_V(\delta_0) - \delta_0 g_V'(\delta_0^+)$ automatically cancels isolated concentric (Type-I) overlaps and certifies $\mathrm{ML}(V) > \delta_0$ whenever $\mathcal{D}_{2d+2}'(V; \delta_0) > 0$.
2. **Type-II Ceiling Past $\sqrt{2}$ and Past Full LRC $\alpha = 2$:** On Poisson($\alpha$) events at $\delta_0 = \frac{\alpha}{2n}$, the covering ceiling rises from Hu–Jing's $\alpha^*(2) = \sqrt{2} \approx 1.4142$ to $\alpha^*(4) \approx 1.8079$, $\alpha^*(6) \approx 2.3264$ (clearing full LRC $\alpha = 2$ with exact margin $+\frac{13}{45}$), $\alpha^*(8) \approx 2.8708$, and $\alpha^*(10) \approx 3.4245$. On finite-$n$ independent $\mathrm{Binomial}(n, \frac{2s}{n+1})$, an explicit positive polynomial proves $\mathcal{D}_6'^{\,\mathrm{ind}}(n) > \frac{13}{45}$ for every $n \ge 1$.
3. **All-$n$ Zero-Spillover Rigidity:** On Wills $\{1, \dots, n\}$, $S_k \equiv 0$ for all $k \ge 2$ ($\mathcal{D}_2' \equiv 0$ for all $n \ge 2$). On EVERY $n$-subset $V \subseteq \{1, \dots, n+1\}$ (all Almost-Wills sets), $S_k \equiv 0$ for all $k \ge 3$, making parameter-free $\mathcal{D}_4'(V; \frac{1}{n+1}) = g_V(\frac{1}{n+1}) - \frac{1}{n+1} g_V'(\frac{1}{n+1}^+)$ identically exact with zero $n$-decay (verified across all 104 Almost-Wills sets $n = 2..14$, up to $n = 30$, and 202/202 non-tight subsets of $\binom{9}{6} \cup \binom{10}{7}$).
4. **Honest Scope Boundary:** Under slow-fast multiscale nesting (`{1..6} U {101..106}`, where fast centers $1/101$ penetrate the slow concentric origin core), fixed-degree $\mathcal{D}_6'$ and $\mathcal{D}_8'$ turn negative while $\mathcal{D}_{10}' > 0$ recovers positivity — pinpointing why Type-I rational-box peeling or multiscale cluster closure remains necessary for a uniform all-$V$ improvement.
