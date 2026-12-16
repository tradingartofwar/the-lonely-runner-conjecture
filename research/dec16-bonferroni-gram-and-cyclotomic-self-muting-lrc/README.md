# Exact Toeplitz–Hankel Bonferroni-Gram Matrices $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta_0)$ and the Universal 3-Cosine Cyclotomic Self-Muting Measure $d\nu_{12}$

This directory contains the analytic write-up and zero-float-trust exact integer/rational verifier for the **Toeplitz–Hankel Bonferroni-Gram Matrix** $\mathbf{B}_{\mathcal{F}}^{(b)}(V; \delta_0)$ and the **Universal $V$-Independent 3-Cosine Cyclotomic Self-Muting Measure** $d\nu_{12}(t) = \frac{16}{5}\sin^6(12\pi t)\,dt$ for the full Lonely Runner Conjecture ($\delta_0 = \frac{1}{n+1}$).

## Contents

- [BONFERRONI_GRAM_AND_CYCLOTOMIC_LRC.md](BONFERRONI_GRAM_AND_CYCLOTOMIC_LRC.md) — Complete proofs (`HYPOTHESIS`), exact verified tables (`REPRODUCED`), honest boundaries, preserved limitations, and open questions (`OPEN QUESTION`).
- [check_bonferroni_gram_and_cyclotomic_lrc.py](check_bonferroni_gram_and_cyclotomic_lrc.py) — Standalone stdlib pure-integer/`fractions.Fraction` verifier (6 checks; zero floats in certification; runs in $\approx 57\text{s}$ total, with all 12 families under $d\nu_{12}$ completing in `2.6s`).

## Key Results

1. **Theorem 1 (Exact Toeplitz–Hankel Bonferroni-Gram Matrix & Szegő Completeness, `HYPOTHESIS` / `REPRODUCED`):** For any $V, \mathcal{F} \subset \mathbb{Z}_{>0}$, $\mathbb{E}_{\mu_{w,1}}[P_5^{(b)}(M_V)] = w^\top \mathbf{B}_{\mathcal{F}}^{(b)}(V;\delta)\,w / \|w\|_2^2$, where $(\mathbf{B}_{\mathcal{F}}^{(b)})_{u,v} = \widehat{f_b}(|u-v|) - \widehat{f_b}(u+v)$ and $\lim_{K\to\infty}\lambda_{\max}(\mathbf{B}_{\{1..K\}}^{(b)}) = 1$ iff $g_V(\delta) > 0$ ($\le 0$ iff $g_V(\delta) = 0$).
2. **Theorem 2 (Universal 3-Cosine Cyclotomic Measure $d\nu_{12}$, `HYPOTHESIS` / `REPRODUCED`):** $d\nu_{12}(t) = \frac{16}{5}\sin^6(12\pi t)\,dt$ has degree only $36$ (3 cosines) yet simultaneously annihilates every collision spike at $a/q$ ($q \mid 12$: $0, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \frac{1}{6}, \frac{1}{12}$) to 6th order (4D-GAP spike $\le 2.35\times 10^{-14}$).
3. **Theorems 3 & 4 (12/12 Unpartitioned Families Certified Strictly $> 0$, `REPRODUCED`):** Both **ONE** fixed $V$-independent 3-cosine measure $d\nu_{12} + P_5^{(8)}$ (in `2.62s` pure int!) and canonical-bank $\mathbf{B}_V^{(8)}$ ($\mathcal{F} = V$ alone!) certify **all 12/12** unpartitioned families strictly $> 0$: `AP`, `2D/3D/4D-GAP`, `Rand 6%-dense`, `10 AP(210)+10 Wills`, `Tangled 3-layer`, `4-Quads`, `Doubling 8 wide`, `Lacunary 2^k`, `Primes (25)`, and `Almost-Wills {1..19, 21}`, all counterchecked with independent rational lonely times.

## Reproduce

```bash
python3 -W error research/dec16-bonferroni-gram-and-cyclotomic-self-muting-lrc/check_bonferroni_gram_and_cyclotomic_lrc.py
```
