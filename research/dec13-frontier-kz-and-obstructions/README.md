# December 13, 2026 — Universal KZ-Flag Shape Factors ($N = 14 \dots 26$), Modular Invisibility, and Unconditional Collapse

**Claim status:**
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1–3 and Corollaries 1.1, 2.1–2.3 in [`FRONTIER_KZ_AND_OBSTRUCTIONS.md`](FRONTIER_KZ_AND_OBSTRUCTIONS.md).
- **Finite rational / pure-integer certifications (`REPRODUCED` / `OBSERVED`):** All exact checks executed by [`check_frontier_kz_and_obstructions.py`](check_frontier_kz_and_obstructions.py) (standard library only, `< 1` second runtime, zero uncertified floats).
- **Scope:** Does not resolve the general Lonely Runner Conjecture; literature comparison dated December 13, 2026.

## Contents

1. [`FRONTIER_KZ_AND_OBSTRUCTIONS.md`](FRONTIER_KZ_AND_OBSTRUCTIONS.md) — Self-contained proof candidate covering:
   - **Theorem 1 (Universal Shape-Factor Theorem):** Extends Allikvere's (`arXiv:2609.02604v2`, Sept 24, 2026) Lemma 3.7 from $n = 13, 14$ to **all $n \ge 9$**, proves $R_n(\mathbf{x}) < \frac{1}{2}$ for **every $n \ge 14$**, and certifies exact KZ-flag speed-product thresholds and prime cutoffs for **every $N \in \{14, \dots, 26\}$** — including the live open world frontier **$N = 16$** ($\ln(v_1 \cdots v_{15}) < 496.67$, net threshold $483.18$, 93 primes up to $p = 523$).
   - **Theorem 2 (Modular Invisibility & Generalized Composite Shifting):** Exact boundary-contact obstructions separating strict counterexamples ($H < 1/N$) from tight clocks ($H = 1/N$) on every modulus $D \in \{N + 1, \dots, 2 N\}$, plus a 4-line Generalized Composite Shifting Lemma.
   - **Theorem 3 (Unconditional Structural Collapse & Sub-Union-Bound Rationality):** Drops the inductive $\mathrm{LRC}(m)$ hypothesis completely to obtain unconditional half-rank $\ell_2$-collapse at $1/N$ and unconditional full-rank rationality below $\frac{1}{2(N - 2)}$ via the exact telescoping identity $\prod_{r=0}^{N-3}(\frac{1}{2(r+1)} - \frac{1}{2(N-1)})^{-1} = (2(N - 1))^{N - 2}$.
2. [`check_frontier_kz_and_obstructions.py`](check_frontier_kz_and_obstructions.py) — Fast (`< 1` second) pure-integer & exact `Fraction` verifier.

## Reproduce

Run from the repository root (Python 3.10+, standard library only):

```bash
python3 -W error research/dec13-frontier-kz-and-obstructions/check_frontier_kz_and_obstructions.py
```
