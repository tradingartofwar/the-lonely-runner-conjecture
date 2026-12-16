# 3D Helix Quadrature Peak Theorem & Blind Core-Extraction Comb Certifier (PR #60)

This directory uses the **quadrature ($\sin$) shadow** $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ of the complex exponential helix $F_V(t) = C_V(t) + i S_V(t)$ to prove an unconditional link between 4-body additive energy $E_4(V)$ and safe-core phase locking (with zero $T_3(V)$ penalty and zero prior AP/GAP labels), plus an end-to-end 100% blind extractor feeding pure-`Fraction` comb certificates at full LRC.

## Files

- [`HELIX_QUADRATURE_PEAK_AND_BLIND_EXTRACTOR_LRC.md`](HELIX_QUADRATURE_PEAK_AND_BLIND_EXTRACTOR_LRC.md) — Complete analytic derivations (`HYPOTHESIS`) of Theorem 1 ($Q_4 < \frac{1}{\sqrt{2}} E_4$, $\int S_V^2 |F_V|^2 > \frac{1}{7} E_4$, universal quadrature peak $S_V(t_0) > \sqrt{E_4/(7n)}$, and spectrum measure $\mu(\mathcal{Q}_\rho) \ge (\beta^2 - \rho^2)/n$), Theorem 2 (antipodal peak, multi-scale complex rotation lemma, and unrolled-helix instantaneous frequency extractor $\widehat{M}(t_0)$), and honest single-point boundary.
- [`check_helix_quadrature_extractor_lrc.py`](check_helix_quadrature_extractor_lrc.py) — Standalone 6-check exact-integer / pure-`Fraction` verification suite (`REPRODUCED`, `0` floating-point trust in any certificate).

## Reproducible Verification

```bash
python3 -W error research/dec15-helix-quadrature-peak-and-blind-extractor-lrc/check_helix_quadrature_extractor_lrc.py
python3 -W error -m unittest discover -s tests -v
```
