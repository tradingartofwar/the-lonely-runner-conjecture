# Exact Height-Free Generalized CRT Discrete Overlap Sieve on $R_q$, Unconditional Squarefree Primorial Hit Cap, and Multi-Modulus Primorial Convex Stacking (PR #116)

This directory contains the analytic note and exact `int`/`Fraction` verification suite resolving the discrete overlap and single-$q$ tiling bottlenecks exposed in PR #115 on **Frontier #2** of the Lonely Runner Conjecture.

## Files

- [`CRT_DISCRETE_OVERLAP_SIEVE_SQUAREFREE_AND_MULTIMODULUS_PRIMORIAL_LRC.md`](CRT_DISCRETE_OVERLAP_SIEVE_SQUAREFREE_AND_MULTIMODULUS_PRIMORIAL_LRC.md) — Full analytic derivations (`HYPOTHESIS`), literature attributions (`LITERATURE`), exact verification table (`REPRODUCED`), and honest simultaneous multi-$q$ tiling frontier (`OPEN QUESTION`).
- [`check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py`](check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py) — Self-contained 100% exact `int`/`Fraction` verifier (Checks 1–6, zero float assertions, `1.44s`).

## Main Results (`HYPOTHESIS`, Checks 1–6 `REPRODUCED`)

1. **Theorem 1 (Generalized CRT $t$-Tuple Intersection Law, Discrete Overlap Sieves, & $\Lambda^* \approx 1.8341$ Threshold):** Exact height-free, zero-$R_q$-enumeration formula for $|\bigcap_{i=1}^t S_q(v_i)|$ inside $(\mathbb{Z}/q\mathbb{Z})^\times$ (`800` pairs/triples/quadruples verified at $10^{50}$ height with `0` discrepancies). Powers Discrete `HW-1Tree`, `Disc-SeqDS`, and CRT-moment Cubic $P_3$ — crushing PR #115's `Balanced-Boss2-40` from `140/96` (`1.458`) to literal zero slack `72/96` (`0.750`) and random $10^{50}$ Boss #2 up to $n = 200$ (`864/480 = 1.800` $\to$ `412/480 = 0.858 < 1`), breaking continuous DP-DS's $\frac{19}{18}$ wall whenever discrete intensity $\Lambda_q < \Lambda^* \in (1.834, 1.835)$.
2. **Theorem 2 (Unconditional Squarefree Primorial Hit Cap & 4-Line Logarithmic Prime Law):** For squarefree $P_r \mid q \le p_{r+1}(n+1)$, proves $H_q(g) \le 2\varphi(g)\Psi_g(\lfloor\frac{p_{r+1}-1}{g}\rfloor) \le \frac{2\varphi(g)}{g}(p_{r+1}-1)$ and, for every prime $p \le p_r$ and all $r \ge 1$, $H_q(p) \le 2(p-1)\lfloor\log_p(p_{r+1}-1)\rfloor \le 2(p_r - 1)$ (`1851/1851` squarefree pairs for $r = 2..39$ with `0` violations; $H_{510510}(2) = 8$ vs. `36`).
3. **Theorem 3 (Multi-Modulus Primorial Convex Stacking & Single-$q$ Tiling Defeat):** Stacking $\mathcal{Q}_{200} = \{1890, 2100, 2310\}$ with exact weights $(1, 4, 5)$ boosts the unconditional $n = 200$ density floor by **`+60%`** (`5` $\to$ `8`) and crushes single-$q$ `R_2100` tiling attacks (`480/480` dead) via `R_1890` (`352 < 432`, witness `1/1890`), while Check 6 cleanly documents the honest simultaneous 3-modulus tiling frontier (`72/200 = 36%` composites).

## Reproducibility

```bash
python3 -B -W error research/dec19-crt-discrete-overlap-sieve-squarefree-and-multimodulus-primorial-lrc/check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py
```
