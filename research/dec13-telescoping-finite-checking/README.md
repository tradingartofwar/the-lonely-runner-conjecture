# December 13, 2026 — Dolph–Chebyshev Telescoping Finite-Checking Bound

**Claim status:**
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** All theorems, lemmas, and corollaries in [`TELESCOPING_FINITE_CHECKING.md`](TELESCOPING_FINITE_CHECKING.md).
- **Finite rational / pure-integer certifications (`REPRODUCED` / `OBSERVED`):** All checks executed by [`check_telescoping_finite_checking.py`](check_telescoping_finite_checking.py) using standard-library Python only and zero uncertified floating-point certifications.
- **Scope:** Does not resolve the general Lonely Runner Conjecture; literature comparison dated December 13, 2026.

## Contents

1. [`TELESCOPING_FINITE_CHECKING.md`](TELESCOPING_FINITE_CHECKING.md) — Self-contained proof candidate combining:
   - The five-line **Leave-One-Out Kernel Engine** (Theorem 1),
   - The **Dolph–Chebyshev kernel** $J_M^{\mathrm{Ch}}(u) = T_M(x_0\cos(\pi u))^2 / C_0(M, \delta)$ with 5-line proof of nonnegative Fourier coefficients (Lemma 1), 3-line hyperbolic phase bound (Lemma 2), and closed-form degree bound $M_{\mathrm{Ch}}(k, \delta)$ (Proposition 3),
   - A 12-line elementary **Coalescing Lemma** (Lemma 4),
   - The **Telescoping Dolph–Chebyshev Finite-Checking Theorem** (Theorem 5): for every $N \ge 4$ (assuming $\mathrm{LRC}(m)$ for $m < N$), every real clock with $H(d) \le 1/N$ is rational and its primitive integer representative satisfies
     $$\max_{1 \le j \le N-1} |d_j| \;<\; (N - 1) \left(\frac{\bar{z}_N + \frac{1}{2}\ln(2\bar{z}_N) + \frac{2\pi\ln(N - 1)}{N - 2}}{2\pi}\, N \sqrt{N - 2}\right)^{N - 2} \;=\; N^{\frac{3}{2} N + O(N\log\log N)},$$
     beating Malikiosis–Santos–Schymura's $\binom{N}{2}^{N-2}$ for **all $N \ge 7$** (Corollary 5.1) and Allikvere's Remark 3.9 general bound $N!(N-1)!/2^{N-1}$ for **all $N \ge 1859$** (Corollary 5.2),
   - The **Exact Relation Parity Balance Inequality** (Theorem 6) and **Discrete Leave-One-Out Modular Theorem** on $\mathbb{Z}_{2N-1}$ ($N \ge 5$) and $\mathbb{Z}_{2N}$ ($N \ge 4$) (Theorem 7).
2. [`check_telescoping_finite_checking.py`](check_telescoping_finite_checking.py) — Pure-integer / exact `Fraction` verifier certifying all finite checks, crossovers, algebraic coefficient nonnegativity, constructive coalescing trials, and exact parity balance identities.

## Reproduce

Run from the repository root (Python 3.10+, standard library only):

```bash
python3 -W error research/dec13-telescoping-finite-checking/check_telescoping_finite_checking.py
```
