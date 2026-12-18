# PR #109 — Exact Parseval–Bernoulli Zero-$w_A$ Periodic Coupling, Exact Zero-Error Tiling Independence, and 5-Mode Small-$g$ Master Suite

## Contents
- [`PARSEVAL_BERNOULLI_ZERO_ERROR_TILING_AND_SMALL_G_LRC.md`](PARSEVAL_BERNOULLI_ZERO_ERROR_TILING_AND_SMALL_G_LRC.md): Self-contained unconditional proofs (`HYPOTHESIS`, pending independent human review) of Theorems 1, 2, 3 and Corollary 1A, verified tables, and honest remaining open boundaries.
- [`check_parseval_bernoulli_zero_error_tiling_and_small_g_lrc.py`](check_parseval_bernoulli_zero_error_tiling_and_small_g_lrc.py): 100% exact pure-`int`/`Fraction` verifier (6/6 checks in `0.28s`, zero floating-point trust in any assertion).

## Reproducible Verification
```bash
python3 -W error research/dec18-parseval-bernoulli-zero-error-tiling-and-small-g-lrc/check_parseval_bernoulli_zero_error_tiling_and_small_g_lrc.py
python3 -m unittest discover -s tests
```

## Key Results (All 100% Unconditional, Zero $\operatorname{LRC}(m)$ Induction; Proofs `HYPOTHESIS`, Computations `REPRODUCED`)
1. **Theorem 1 & Corollary 1A (Exact Parseval–Bernoulli Zero-$w_A$ Periodic Coupling):** Proves the exact Bernoulli-$B_2$ $L^2$-norm identity $\frac{\theta_v(1-\theta_v)}{p_v^2}$ (`225` pairs, `64` exact step-function integrals) and derives a pure-rational zero-$w_A$, zero-$\max A$, zero-induction discrepancy bound (`315/315` shifted cases), cutting PR #107 Discrete's error at $g = 2$ from $\frac{1}{2}$ to $\frac{\sqrt{n-3}}{n+1} \sim \frac{1}{\sqrt{n}}$ (certifying up to $\Theta(\sqrt{n})$ arbitrary odd runners even at $\max A = 10^{1000}$!).
2. **Theorem 2 (Exact Zero-Error Tiling Independence at $q_0 = \frac{n+1}{\gcd(n+1,2)}$):** Whenever $q_0 \mid p_v$ for all $v \in T$ ($\theta_v = 0$), proves **literal zero error** $\mu(B_v(\delta, \beta_v) \cap G(S; \delta)) = 2\delta\,\mu_S$ for arbitrary shifts $\beta_v$, certifying $\mu(G(V; \delta)) \ge \frac{2m-n+1}{n+1}\mu_S > 0$ unconditionally (`Check 2`).
3. **Theorem 3 (Strict 3-Way Complementarity & 5-Mode Small-$g$ Suite):** Confirms strict 3-way complementarity among `PR #105 Continuous`, `PR #107 Discrete`, and `PR #109 Parseval–Bernoulli` (`Check 4`), closes 5 distinct small-$g$ boss regimes (`Check 5`), and cleanly isolates the remaining $k^* = 1$ open frontier (`Check 6`).
