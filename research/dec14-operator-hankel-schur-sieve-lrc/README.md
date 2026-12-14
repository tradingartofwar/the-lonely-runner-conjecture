# Operator-Valued Block-Toeplitz–Hankel Sieves and Spatially Adaptive LRC Certification

- **Date:** 2026-12-14
- **Branch:** `research/dec14-operator-hankel-schur-sieve-lrc`
- **Status:** `HYPOTHESIS` (analytic theorems awaiting independent review); `REPRODUCED` (pure-integer interval certifications across 233 non-tight and 6 tight sets).

## Files

- [`OPERATOR_HANKEL_SCHUR_SIEVE_LRC.md`](OPERATOR_HANKEL_SCHUR_SIEVE_LRC.md): Self-contained proof note covering:
  - **Theorem 1 (`HYPOTHESIS`):** Operator-valued block-Toeplitz–Hankel sieve $\mathbf{H}_{\mathcal{K}, k}$ and exact Schur complement $\mathcal{S}_{\mathcal{K}, 1}(V; \delta) = (I - T_{\mathcal{K}}) + B_1 B_2^{-1} B_1$, Two-Level Open-Interval Lemma ($B_2 \succ 0$ unconditionally for all $n \ge 3$), strict dominance over scalar tilted $Q_m$, exact 0–1 phase transition, **strict negative-definiteness** $\mathcal{S}_{\mathcal{K}, 1} \prec 0$ on every tight/counterexample set ($n \ge 3$), and exact parity block-diagonalization $\mathcal{S}_{\mathcal{K}, 1} \cong \mathcal{S}_{+, 1} \oplus \mathcal{S}_{-, 1}$.
  - **Theorem 2 (`HYPOTHESIS`):** Breaking PR #34's Single-Mode No-Go barrier via $2 \times 2$ Sieve-Toeplitz $M_{\{0, 1\}}^{(Q_{1/2})}$ (`Almost-Wills [1..5, 7]`), and strict operator inverse obstructions ($T_{\mathcal{K}} - I \succ B_1 B_2^{-1} B_1$ and the odd-block strict diagonal bound $\int 2\sin^2(2\pi v x) Q_m(N_{\delta_0}) < 0$ for every $v \in V$).
  - **Theorem 3 (`HYPOTHESIS`):** Exact dissociated operator spectrum on both parity blocks: $\mathcal{S}_{-, 1} \sim \frac{1}{n} I_n$ ($2\times$ uniform $\mathcal{H}_3$) and $\lambda_{\max}(\mathcal{S}_{+, 1}) \sim \frac{1}{\sqrt{2n}}$ (strictly exceeding PR #34's star-tilted $\mathcal{H}_3$ at every finite $n$, up to $64.7\times$ at $n = 2000$).
  - **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** 100% pure-integer interval certification (`S = 10^18`, self-certified 1-ulp Machin $\pi$, zero float trust) of **233/233** non-tight sets and **6/6** tight sets — including **16/16** canonical/extreme benchmarks passing on **BOTH** parities independently (`Almost-Wills [1..19, 21]`, `Almost-Wills [1..29, 31]`, `2 Wills progs`, `Perturbed [100, 300, 400, 701]`), **exhaustive** certification of ALL $\binom{9}{6} = 84$ and $\binom{10}{7} = 120$ subsets (`83/83` and `119/119`), and `15/15` seeded random sets.
- [`check_operator_hankel_schur_sieve_lrc.py`](check_operator_hankel_schur_sieve_lrc.py): Self-contained pure-Python exact integer interval verifier.

## Reproducible Verification

```bash
python3 -W error research/dec14-operator-hankel-schur-sieve-lrc/check_operator_hankel_schur_sieve_lrc.py
python3 -W error -m unittest discover -s tests
```
