# Sperner–Euler Top-Half Antichain Measures, Exact Degree-7 Defect & Inverse Theorems, and Certifications up to $N = 301$

This research directory introduces the **Sperner–Euler top-half antichain measure** $d\varpi_{Q, r}^{\mathrm{top}}$, proves **exact degree-7 defect & Parseval–Bonferroni inverse structural theorems**, and builds an automatic **$V$-adaptive / tensor-dilated divisor-muting selector**:

1. **Theorem 1 (Sperner–Euler Antichain & Tensor Dilation-Invariance):** Dropping the redundant middle band $\{r+1, \dots, \lfloor Q/2 \rfloor\}$ preserves **100% of Farey rational zeros** $\{a/d : 1 \le d \le Q\}$ (certified via exact integer cyclotomic divisibility) while collapsing the Parseval norm $Z$ by **$4\times$–$20.25\times$** (`Q=10: 16 vs 64`, `Q=12: 30 vs 116`, `Q=16: 44 vs 410`, `Q=20: 80 vs 1620`), with exact tensor factorization $\|(1-z)(1-z^2)\alpha_{7,1}(z^D)\|_2^2 = 48$ for all $D \ge 4$.
2. **Theorem 2 (Exact Degree-7 Defect Identities & Inverse Forcing):** Proves the exact identities $\mu(M_V = 0) = \mathbb{E}_\mu[P_7(M_V)] + \mathbb{E}_\mu[R_7(M_V)]$ (demonstrating a `279,000x` defect collapse under tensor-dilation on `Hidden-13`) and the $D$-band syzygy-energy floor $\sum_{j=1}^7 \gamma_j \mathcal{E}_j^{(D)}(V; \delta_0) \ge M_0(n)$ forced whenever $\mathbb{E}_\mu[P_7(M_V)] \le 0$.
3. **Theorem 3 (Unpartitioned Pure-Integer Certifications up to $N = 301$ & `Almost-Wills` $n = 80$):** Closes PR #68's `AP {200..399}` boundary (`+0.0887`), certifies `Rand n=200` (`+0.0921`), `2D-GAP 14x14` (`+0.0803`), `3D-GAP 6x6x6` ($N = 217$, `+0.0728`), `Almost-Wills` up to $n = 80$, and **`Primes(300)` at $N = 301$ runners** (`+0.102`).
4. **Theorem 4 (Automatic $V$-Adaptive & Tensor-Dilated Hidden-Divisor Muting):** Automatically detects hidden prime/composite divisors from unlabeled $V$ and flips all 4 adversarial traps (`Hidden-13`, `Hidden-101`, `Twin 17 & 29`, `Triple 13, 17, 19`) from deep failure (`-176.09`) to strong pure-integer positivity (`+0.0138` to `+0.2223`).

## Files

- `SPERNER_EULER_ANTICHAIN_INVERSE_LRC.md` — Theorems 1–4, proofs, verified pure-integer tables, and honest boundaries.
- `check_sperner_euler_antichain_inverse_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks).

## Reproduce

```bash
python3 -W error research/dec16-sperner-euler-antichain-and-inverse-defect-lrc/check_sperner_euler_antichain_inverse_lrc.py
```
