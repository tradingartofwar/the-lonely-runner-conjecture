# Near-Miss Golden-Window Rational-Atom Peeling & Distinct Unit-Fraction Sharpening

This research directory extends PR #72's modular-interval peeling from sub-critical denominators $q \le n+1$ into the **Golden Window** $q \in [n+2, 2n+1]$ and sharpens harmonic-sum peeling via distinct unit fractions:

1. **Theorem 1 (Golden-Window Safe Clearance, Same-Sign Multi-Collider Escape, & Mixed-Sign Peeling):** Proves strictly positive clearance $\varepsilon^{\pm}(a/q) \ge \frac{2n+2-q}{q(n+1)M_S(a)}$ at every Golden-Window atom $a/q$, explicit 1-step rational escape for arbitrary same-sign collider sets $C_+(a)$ (including the $q = n+2$ threshold $v_* \ge M_S/n$), and general mixed-sign multi-collider measure peeling around $a/q$.
2. **Theorem 2 (Complete Pure-$[2, 2n+1]$ Closure of ALL `250,950` Subsets of $\{1, \dots, 2n\}$, $n = 2..10$ & Interleaved Closures):** Closes **100%** of all `250,950` $n$-subsets of $\{1, \dots, 2n\}$ ($n = 2..10$, prime and composite $2n+1$) purely inside $[2, 2n+1]$ (never even using $q = 2n+2$), closes all `48/48` `Almost-Wills` ($n = 3..50$) inside $[n+2, 2n+1]$, and certifies 6 interleaved/scattered low-height sets where scale-gap peeling fails.
3. **Theorem 3 (Distinct Unit-Fraction Harmonic Sharpening):** Exploits distinctness of multiples $R_q = \{q m_1 < \dots < q m_s\}$ to sharpen PR #72's linear remainder bound $\frac{s}{q m_1}$ to $\frac{1}{q}(H_{m_1 + s - 1} - H_{m_1 - 1}) < \frac{1}{q}\ln(\frac{m_1 + s - 1/2}{m_1 - 1/2})$.

## Files

- `NEAR_MISS_RATIONAL_PEELING_AND_UNIT_FRACTION_LRC.md` — Theorems 1–3, proofs, verified tables, and honest boundaries.
- `check_near_miss_rational_peeling_and_unit_fraction_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks in `3.33s`).

## Reproduce

```bash
python3 -W error research/dec17-near-miss-rational-peeling-and-unit-fraction-lrc/check_near_miss_rational_peeling_and_unit_fraction_lrc.py
```
