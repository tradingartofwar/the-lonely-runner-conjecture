# December 13, 2026 — Gaussian–Banaszczyk $\ell_2$ Leave-One-Out Finite-Checking Theorem

**Claim status:**
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Lemmas 1, 3, 4, 5, Theorems 2 and 6, and Corollaries 6.1–6.3 in [`GAUSSIAN_BANASZCZYK_L2.md`](GAUSSIAN_BANASZCZYK_L2.md).
- **Finite rational / pure-integer certifications (`REPRODUCED` / `OBSERVED`):** All exact checks executed by [`check_gaussian_banaszczyk_l2.py`](check_gaussian_banaszczyk_l2.py) (standard library only, pure-integer $10^{20}$ fixed-point scale, zero uncertified floats).
- **Scope:** Does not resolve the general Lonely Runner Conjecture; literature comparison dated December 13, 2026.

## Contents

1. [`GAUSSIAN_BANASZCZYK_L2.md`](GAUSSIAN_BANASZCZYK_L2.md) — Completely self-contained proof candidate combining:
   - The periodized Gaussian (Jacobi Theta) kernel $J_\sigma(u) = \sum_{n \in \mathbb{Z}} e^{-\sigma n^2} e^{2\pi i n u}$ with an elementary 2-line tail bound (Lemma 1),
   - The five-line **Leave-One-Out $\ell_2$ Relative-Mass Inequality** (Theorem 2),
   - A self-contained three-line Poisson-summation proof of **Banaszczyk's lattice tail bound** (Lemma 3),
   - A 12-line elementary **Coalescing Lemma** (Lemma 4) and 5-line **Lattice Determinant Identity** $\det(d^\perp \cap \mathbb{Z}^k) = \|d\|_2$ (Lemma 5),
   - The **Gaussian–Banaszczyk $\ell_2$ Finite-Checking Theorem** (Theorem 6): for every $N \ge 4$ (assuming $\mathrm{LRC}(m)$ for $m < N$), every real clock with $H(d) \le 1/N$ (minimal counterexample or tight instance) is rational and its primitive integer representative satisfies
     $$\|d\|_2 \;<\; B_{\mathrm{GB}}(N) := (N - 1) \left(\frac{\sqrt{c_N\, \bar{x}_N}}{\pi}\, N \sqrt{N - 2}\right)^{N - 2} \;=\; N^{\frac{3}{2} N + \frac{1}{2} N \log\log N + O(N)},$$
     beating Malikiosis–Santos–Schymura $\binom{N}{2}^{N-2}$ on $\|d\|_2$ for **all $N \ge 7$** and on $\sum |d_j|$ for **all $N \ge 8$** (Corollary 6.1), and beating Allikvere's Remark 3.9 general bound $N!(N-1)!/2^{N-1}$ on $\|d\|_2$ for **all $N \ge 133$** and on $\sum |d_j|$ for **all $N \ge 140$** (Corollary 6.2), with an immediate AM–GM speed-product bound (Corollary 6.3).
2. [`check_gaussian_banaszczyk_l2.py`](check_gaussian_banaszczyk_l2.py) — Fast (~3s) pure-integer & exact `Fraction` verifier certifying all constants, lattice determinant identities, tight-clock empirical checks, and universal crossovers.

## Reproduce

Run from the repository root (Python 3.10+, standard library only):

```bash
python3 -W error research/dec13-gaussian-banaszczyk-l2/check_gaussian_banaszczyk_l2.py
```
