# Spectral Odd-Quadrature Gram Matrices, Coherent-Beam Sum-Rich Multi-Scale Products, and Scale-Tangled Full LRC

This directory contains the analytic write-up and zero-float-trust exact rational verifier for **Spectral Odd-Quadrature Gram Matrices** $Q_{\mathcal{F}}(V; \delta_0)$ and **Coherent-Beam Sum-Rich Multi-Scale Product Fusion** for the full Lonely Runner Conjecture ($\delta_0 = \frac{1}{n+1}$).

## Contents

- [SPECTRAL_ODD_QUADRATURE_SUMRICH_FUSION_LRC.md](SPECTRAL_ODD_QUADRATURE_SUMRICH_FUSION_LRC.md) — Complete statements, proofs (`HYPOTHESIS`), exact verified tables (`REPRODUCED`), 2026-12-16 literature snapshot (`LITERATURE`), honest boundaries, preserved negative findings, and open questions (`OPEN QUESTION`).
- [check_spectral_odd_quadrature_sumrich_fusion_lrc.py](check_spectral_odd_quadrature_sumrich_fusion_lrc.py) — Standalone stdlib pure-integer/`fractions.Fraction` verifier (6 checks; runs in $\approx 1.3\text{s}$ under `python3 -W error`).

## Key Results

1. **Theorem 1 (Exact Odd-Quadrature Gram Matrix & Szegő–Fejér–Riesz Completeness, `HYPOTHESIS`):** For any $V, \mathcal{F} \subset \mathbb{Z}_{>0}$, $\mathbb{E}_{\mu_{w,1}}[M_V(\delta)] = w^\top Q_{\mathcal{F}}(V;\delta)\,w / \|w\|_2^2$, yielding pure-integer certificates $w^\top Q_{\mathcal{F}} w < \|w\|_2^2 \implies g_V(\delta_0) > 0$, and $\lim_{K\to\infty}\lambda_{\min}(Q_{\{1..K\}}(V;\delta)) = 0$ iff $g_V(\delta) > 0$.
2. **Theorem 2 (Coherent-Beam Identity & Breaking the Sum-Rich $T_3 > 0$ Wall at $m=1$, `HYPOTHESIS` / `REPRODUCED`):** Pure Wills blocks $\{1,\dots,L\}$ ($T_3^{\mathrm{ord}} = \frac{L(L-1)}{2}$, ratio $L\times$) achieve $\kappa_1^{(w)} < \frac{1}{2}$ (down to $0.151 < \frac{1}{5}$, beating uniform AP $m=3$) at degree $m = 1$.
3. **Theorem 3 (Multi-Scale Pure-Wills Product Quadrature + Block-Bonferroni Fusion at $m=1$, `HYPOTHESIS` / `REPRODUCED`):** Eliminates PR #61/#62's flat-ratio and $T_3 = 0$ hypotheses; certifies $5$ lacunary Pure-Wills scales $+$ $39.8\%$ arbitrary high-frequency $R$ (pure first-moment, $N=167$, $\mathbb{E}[M_V] \le 0.9301 < 1$), full $\alpha \in [0.10, 0.90]$ Block-Bonferroni sweep, and an $N=201$ Pure-Wills $+$ 4-species cocktail blockbuster (net $\ge +0.278 > 0$).
4. **Theorem 4 (Unpartitioned Blind Spectral Certifications, `REPRODUCED`):** Certifies full LRC ($< 1$) in pure `Fraction` with zero labels on 5 non-trivial sets (`10 AP(210) + 10 Wills{1..10}`, `Scale-tangled 3-layer [10..60]`, `100% 4-Quads 4 scales`, `100% Doubling 8 wide pairs`, and `Almost-Wills {1..19, 21}`) where PR #61 uniform $S_V^4$ fails ($> 1$) and naive rational probes fail, counterchecked with explicit rational lonely times.

## Reproduce

```bash
python3 -W error research/dec16-spectral-odd-quadrature-and-sumrich-fusion-lrc/check_spectral_odd_quadrature_sumrich_fusion_lrc.py
```
