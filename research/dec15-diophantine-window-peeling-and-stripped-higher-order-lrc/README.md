# Diophantine Window-Peeled Stripped Higher-Order Contraction ($\mathcal{D}_{2d+2}^{\mathrm{loc}}$) & the 5-Line Distance-from-Origin Multiplicity Ceiling

This directory contains the proof candidate note and 6-check pure-`Fraction` verifier combining PR #48's stripped multiplicity $M_\delta$ with PR #42's local window peeling, proving a 5-line Diophantine multiplicity ceiling $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le L$ on $(\frac{2s}{n+1}, \frac{L}{n+1})$ for all $n, M$, and conquering PR #48's imbalanced fast-cluster wall and extreme clusters above $\mathcal{D}_4$'s Poisson ceiling (`1.8079`) at full LRC $\delta_0 = \frac{1}{n+1}$.

## Contents

- `DIOPHANTINE_WINDOW_PEELING_AND_STRIPPED_HIGHER_ORDER_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and honest small-$M$ wing boundary.
- `check_diophantine_window_peeling_and_stripped_higher_order_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust in assertions).

## Reproducible Verification

```bash
python3 -W error research/dec15-diophantine-window-peeling-and-stripped-higher-order-lrc/check_diophantine_window_peeling_and_stripped_higher_order_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **Window-Peeled Stripped Higher-Order Contraction (Theorem 1):** 4-line finite-$s$ direct Lebesgue measure bound $g_V(\delta_0; J) \ge \frac{\mathcal{D}_{2d+2}^{\mathrm{loc}}(\mathcal{A}_J; K_s; \delta_0; s)}{s} - W_s(J)$ on any safe window $J \subset \mathbb{T} \setminus \bigcup_{v \in V_{\mathrm{slow}}} B(v; \delta_0)$.
2. **5-Line Diophantine Multiplicity Ceiling & Exactness on $J_{s, 4}^\circ$ (Theorem 2):** Proves $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le L$ everywhere on $(\frac{2s}{n+1}, \frac{L}{n+1})$ for any fast block of width $\le n - 2$ (all $n, M$); hence on $J_{s, 4}^\circ$, $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}}$ is 100% exact with zero higher-order error terms.
3. **Conquest of PR #48's Wall & Above-Poisson Fast Clusters at Full LRC (Theorem 3):** Certifies `{1..5}U{101..115}` (PR #48 wall), `{1..3}U{101..117}`, `{1..2}U{101..118}`, `1+{101..119}` ($\alpha_{\mathrm{fast}} = 1.810$), `1+{1001..1029}` ($\alpha_{\mathrm{fast}} = 1.871 > 1.8079$!), 3-cluster `{1..3}U{31..35}U{301..312}`, `{1..4}U{201..220}`, and `{1..5}U{501..525}` directly at full LRC $\delta_0 = \frac{1}{n+1}$.
4. **Honest Small-$M$ Wing Boundary (Theorem 4):** On `1 + {30..48}` (`n = 20`), $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}}$ stays 100% exact on $J_4^\circ$ while wing length `0.00537` makes it `-0.00120 < 0`, immediately recovered on `(2/21, 5/21)`.
