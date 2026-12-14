# Block-Union Sieves, Closed-Form $\pi$-Free $r$-Block Lattice Estimates, and Arbitrary-Block Full LRC

This directory contains the proof note and 100% exact-arithmetic (`Fraction` / integer) verifier lifting our zero-dilation Hankel–Stieltjes sieves from single runners to **arbitrary multi-runner structured blocks** $V = \bigsqcup_{j=1}^m q_j A_j$ (including tight Wills clocks, $P$-rough Wall-1 boxes, and primes — with zero restriction on intra-block syzygies of any order).

## Files

- [`BLOCK_UNION_SIEVES_AND_MULTI_SCALE_LRC.md`](BLOCK_UNION_SIEVES_AND_MULTI_SCALE_LRC.md) — Self-contained proof note (`HYPOTHESIS`) covering:
  - **Theorem 1:** Zero-Fourier, zero-$\pi$ multi-scale block-product full LRC bound on $|g(\delta) - \prod_{j=1}^m (1 - \mu_j)|$ for arbitrary rational-box unions.
  - **Theorem 2:** Zero-$\pi$ 2-block covariance bound and closed-form ($\eta = \frac{1}{2h}$, no smoothing on the $r$-th block, zero division by $\mu_j$) $\pi$-free $r$-block syzygy-height lattice estimate.
  - **Theorem 3:** 4-line pure integer proof of global coordinatewise monotonicity of $R_5^{\mathrm{indep}}$ on $[0, \frac{2}{m}]^m$ for every $m \ge 5$ ($\frac{\partial}{\partial \mu_j} \le -\frac{877}{10125} < 0$).
  - **Theorem 4:** Same-scale arbitrary-block full LRC: $\Lambda_5(q_1, \dots, q_m) \ge 105\, m\, I_{\max} \implies \mathrm{ML}(\bigsqcup_{j=1}^m q_j A_j) > \frac{1}{m b} \ge \frac{1}{n} > \frac{1}{n + 1}$ for **every** $m \ge 5$ and **every** block size $b \ge 1$ (also sharpening PR #26's $b = 1$ constant from $C_5 = 122$ down to $105$).
- [`check_block_union_sieves_and_multi_scale_lrc.py`](check_block_union_sieves_and_multi_scale_lrc.py) — Exact rational verifier (`REPRODUCED` / `OBSERVED`, zero uncertified floating-point steps).

## Reproducing the verification

```bash
python3 -W error research/dec13-block-union-sieves-and-multi-scale-lrc/check_block_union_sieves_and_multi_scale_lrc.py
```
