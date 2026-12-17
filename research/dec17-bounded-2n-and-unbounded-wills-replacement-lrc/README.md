# Exact 4-Modulus Bounded-$2n$ Proof ($2n+1$ Prime) & Unbounded-Height Wills Replacement Theorems

This research directory provides effective, finite-$n$ complements to the December 2026 $(2+\varepsilon)n$ bounded-height LRC frontier (`arXiv:2612.20846v1` and Dumitru–Nacu `2612.01658v1`):

1. **Theorem 1 (4-Modulus Proof for $V \subset \{1, \dots, 2n\}$, $2n+1$ Prime & Exhaustive $n = 2..10$):** Proves full LRC for every $V \subset \{1, \dots, 2n\}$ when $2n+1$ is prime using only the 4 moduli $\{n, n+1, 2n+1, 2n+2\}$ (effective for all $n$, no $n_0$), and exhaustively certifies all **`250,950`** $n$-subsets of $\{1, \dots, 2n\}$ across $n = 2..10$ via $\bigcup_{q=2}^{3n+3} \nu_q^*$.
2. **Theorem 2 (Exact Unbounded 1-Replacement Theorem for Tight Wills):** Proves full LRC for $(\{1, \dots, n\} \setminus \{j\}) \cup \{r\}$ for every $n \ge 2$, every $\gcd(j, n+1) = 1$, and **any arbitrary unbounded $r \in \mathbb{Z}_{>0}$** (no upper cap; certified across `2,448` instances up to $r = 10^{50}$).
3. **Lemma 3A & Theorem 3B (Sharp Period-Remainder Bound & Unbounded $k$-Replacement Harmonic-Mean Theorem):** Proves the sharp bound $\operatorname{meas}(B_r(\delta) \cap I) \le 2\delta|I| + \frac{2\delta(1-2\delta)}{r}$ and certifies up to **$45\%$ congruence-block / top-block replacements** of Wills $\{1, \dots, n\}$ and Doubled Wills $\{2, 4, \dots, 2n\}$ with **zero upper bound on replacement speeds** (certified with explicit pure-`Fraction` lonely measure and witnesses up to $r = 10^{50}$).

## Files

- `BOUNDED_2N_AND_UNBOUNDED_WILLS_REPLACEMENT_LRC.md` — Theorems 1–3, proofs, Dec 2026 literature snapshot, verified tables, and honest boundaries.
- `check_bounded_2n_and_unbounded_wills_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks in `1.44s`).

## Reproduce

```bash
python3 -W error research/dec17-bounded-2n-and-unbounded-wills-replacement-lrc/check_bounded_2n_and_unbounded_wills_lrc.py
```
