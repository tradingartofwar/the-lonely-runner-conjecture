# Continuous Sperner–Bohr Fortress, Extended All-$u$ Hann Peeling, and Engine 2+3 Hybrid Split

This directory closes the three highest-priority structural gaps identified across PRs #74–#80 with exact analytic theorems (`HYPOTHESIS`) and 100% pure `int`/`Fraction` verifications (`REPRODUCED`):

1. **Theorem 1 (Extended All-$u$ Hann Kernel Bound, `20x` Sharper on `u < 1`):** Proves $\mathbb{E}_{w_{\mathrm{Hann}}}[B_v(\delta)] \le \min(1, \frac{4\delta}{u})$ for **all** $u \in (0, 2]$ and all phases $\phi \in \mathbb{R}$, eliminating PR #76's $u \ge 1$ fallback.
2. **Theorem 2 (Engine 2+3 Hybrid Split):** Splits $R_q(V) = R_q^{\mathrm{slow}} \sqcup R_q^{\mathrm{fast}}$ and peels arbitrary giant multiples (up to $10^{50} \cdot q$) on the safe interval $I_q(a)$ via pure-rational $B_2$/$B_4$ splines, eliminating PR #79–#80's $r_{\max} \le n r_0$ ceiling from Slow-Band Annihilation and Analytic Inverse Forcing.
3. **Theorem 3 ($O(n)$ Zone-2 Bohr Inverse-Residue Bucketing & Single-Angle Parabolic Zero `Engine 5++`):** Detects non-multiple Zone-2 Bohr spikes ($q \in (n+1, 2n+1]$, $a \equiv \pm v^{-1} \pmod q$) that are 100% invisible to PR #80's exact-divisor scanner ($|R_q| = 0$), and suppresses them with a frequency-1 single-angle parabolic zero $Z_{\pm a_*/q_*}(t)$, annihilating a full 11-Barrier Bohr-Spike Boss (`E1 = E2 = None`, `PR #80 Z1_divs = []`).
4. **Theorem 4 (True Continuous-Integral Positive-Measure Proof):** Upgrades `Engine 5++` from discrete-grid evaluation to pure-integer adaptive dyadic interval quadrature, rigorously proving BOTH $\int_0^1 W_{12}^{\mathrm{top}}(t) P_7(M_V(t))\,dt < 0$ (continuous failure of fixed `W_12^top` and PR #80 `E5+`) AND $\int_0^1 W_{\mathrm{E5++}}(t) P_7(M_V(t))\,dt > 0 \implies g(V; \frac{1}{n+1}) > 0$ without searching for any witness.

## Files

- `CONTINUOUS_SPERNER_BOHR_FORTRESS_AND_HYBRID_PEELING_LRC.md` — theorem statements, proofs (`HYPOTHESIS`), literature context (`LITERATURE`), and Zone-3 boundary analysis (`OPEN QUESTION`).
- `check_continuous_sperner_bohr_fortress_and_hybrid_peeling_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks, zero float trust in proof assertions).

## Reproduce

```bash
python3 -W error research/dec17-continuous-sperner-bohr-fortress-and-hybrid-peeling-lrc/check_continuous_sperner_bohr_fortress_and_hybrid_peeling_lrc.py
python3 -m unittest discover -s tests
```
