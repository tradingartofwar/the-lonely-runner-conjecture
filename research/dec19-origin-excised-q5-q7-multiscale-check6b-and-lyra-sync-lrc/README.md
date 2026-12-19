# PR #123 — Origin-Excised Tuned-Root Bonferroni ($Q_5, Q_7$) on Multi-Scale `Check 6B`, Beat-Note Obstruction, Exact $U_q$ Variance Identity, & Minimal-`L2` Theorem

- **Status:** Analytic theorems and corollaries are **HYPOTHESIS** (proof candidates pending independent human review); all 6 pure-`int`/`Fraction` checks are **REPRODUCED** / **OBSERVED**; naive multi-runner block Riesz factorization and high-$\omega$ excess-variance bumps in $U_q$ are **DISPROVEN**.
- **Main note:** [`ORIGIN_EXCISED_Q5_Q7_MULTISCALE_CHECK6B_AND_LYRA_SYNC_LRC.md`](ORIGIN_EXCISED_Q5_Q7_MULTISCALE_CHECK6B_AND_LYRA_SYNC_LRC.md)
- **Verifier:** [`check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py`](check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py)

## Quick Reproduction

```bash
python3 -B -W error research/dec19-origin-excised-q5-q7-multiscale-check6b-and-lyra-sync-lrc/check_origin_excised_q5_q7_multiscale_check6b_and_lyra_sync_lrc.py
```

## Key Highlights

1. **Origin-Excised $Q_5 / Q_7$ Crushes 4-Decade `Multi-Scale Check 6B` (Theorem 1):** Because $G_{P\ell}$ excises $t = 0$ identically (killing PR #84's $10^{17}$ origin-spike blowup), $Q_5(3, 6)$ reaches Poisson threshold $\lambda^* \in [2.72, 2.73)$ and $Q_7(2, 5, 8)$ reaches $\lambda^* \in [2.98, 2.99)$. On true 4-Decade `Multi-Scale Check 6B` ($10^{10}..10^{50}$, $v_{\max}/v_{\min} > 10^{40}$, breaking `L1`, `L2`, `L3-1band`, `L3-2band`, and raw fibre-min across all 11 primes), min-fibre `Q5(2, 5)` and `Q7(2, 4, 7)` AND full-$G_q$ `Q7(2, 5, 8)` certify **all `11/11` primes**!
2. **Intra-Decade Beat-Note Obstruction & Exact Reduced-Ratio $U_q$ Variance Identity (Theorem 2):** Proves why multi-runner decades break block Riesz factorization (`|p_b - p_a| = 36 << 10^{10}` beat note from Decade 2 aliasing into Decade 1) while Nested $J_1$ + PR #74 Gauss–Tent closes $> 50\%$ Decade-1 cores; and proves the exact 3-line identity showing $\mathrm{Var}(U_q) > \mathrm{Var}_{\mathrm{orth}}(U_q)$ iff $\max(v_i, v_j)/\gcd(v_i, v_j) \le q$ (high $\omega = 7$ with 6 shared primes gives exact `1.000000`).
3. **Minimal-`L2` Shift Theorem & Complementarity Frontier (Theorem 3 & Check 6):** Formalizes $t^* = t_0 + \frac{1}{(n+1)v_0}$ and the Single-Even Odd-Majority Corollary ($\max(V_{\text{odd}}) \le \frac{n-1}{2} v_0$), clearing PR #122's final 3 $n = 6$ sets, $10^{50}$ single-even sets, and `LCM-Bomb`; Check 6 demonstrates strict complementarity between `Q7` (survives `load = 3.28`) and Small-$\ell$ Zero-Hit Drop-Out (hits `H_min = 0` at `load > 4.5`).
