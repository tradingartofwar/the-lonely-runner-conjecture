# Same-Sign Valuation Concentration & Explicit Zero-Sieve Bridge

**Date:** December 13, 2026  
**Status:** Proof candidates (`HYPOTHESIS`) awaiting independent review, paired with 100% outward-rounded integer / `Fraction` interval verifications (`REPRODUCED` / `OBSERVED`).

## Contents

- [`SAME_SIGN_CONCENTRATION_AND_EXPLICIT_BRIDGE.md`](SAME_SIGN_CONCENTRATION_AND_EXPLICIT_BRIDGE.md) — Proofs of Theorems 1–4:
  - **Theorem 1:** Same-sign valuation exclusion $(v_p(a) - k_p)(v_p(b) - k_p) \le 0 \implies \gcd(a, b) = N/(a^- b^-)$, 4-line base-$3/2$ Cauchy–Schwarz decomposition (constant $729$) with simultaneous dense-box extraction, closed-form concavity $S(p)$ bound, 3-line Erdős dyadic prime tail, and explicit Green–Walker bound $K_{\mathrm{GW}}(1) < 10^{54}$ ($p_0 = 2609$).
  - **Theorem 2:** Explicit dyadic shell reduction from PR #22's bounded-height pair density ($\rho' = 4/625$, $C = 419/25$) giving $d_0 = 223$, $\eta_0 = \frac{1}{420000}$, $\delta_{\min} = \frac{2}{1875}$, and $G_{4/3}(A, B) > 10^{-24}$.
  - **Theorem 3:** Penalized valuation extraction at $(\varepsilon_2, \gamma_2) = (\frac{4}{3}, \frac{1}{20})$ ($p_0 = 6481$, $\mathcal{M}_2 < 10^{82}$) producing a disjoint union $A_{\mathrm{dense}} = \bigsqcup_j A^*_j \subseteq V$ of rational boxes with uniform density $\theta_0 > 10^{-110}$ and cardinality fraction $\alpha_{\mathrm{dense}} > 10^{-2244}$.
  - **Theorem 4:** Closed end-to-end explicit constant theorem $\mathrm{ML}(V) > \frac{1 + c_{\mathrm{explicit}}}{2n}$ for all $n \ge 2$ (composing PR #22, PR #24, PR #23, and Chen 1994) plus structural bottleneck diagnosis.
- [`check_same_sign_concentration_and_explicit_bridge.py`](check_same_sign_concentration_and_explicit_bridge.py) — Standard-library exact outward-rounded integer-interval verifier (scale $S = 10^{18}$, zero uncertified floats).

## Reproduce

```bash
python3 -W error research/dec13-same-sign-concentration-and-explicit-bridge/check_same_sign_concentration_and_explicit_bridge.py
```
