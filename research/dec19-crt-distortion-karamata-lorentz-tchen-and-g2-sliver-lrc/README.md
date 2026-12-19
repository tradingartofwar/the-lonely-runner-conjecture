# Odd-Lifted CRT-Distortion on $G_q$, 4-Line Karamata–Lorentz–Tchen Multi-Pack Theorem, and Stage-Last mod-4 Closure of the $g = 2$ Sliver (PR #117)

This directory adapts the **CRT Distortion + Bernoulli Lorentz–Tchen rearrangement framework** of Dai, Li, Li & Yi (`arXiv:2611.15110v1`, Nov 11, 2026) onto the multiplicative unit group $G_q = (\mathbb{Z}/q\mathbb{Z})^\times = \prod_{j=1}^s (\mathbb{Z}/q_j^{b_j}\mathbb{Z})^\times$, attacking both **Frontier #2** (Extreme $10^{50}$ Boss #2 beyond `HW-1Tree` and `Disc-SeqDS`) and **Frontier #1** (PR #114's $g = 2$ `43.1%–49%` odd-tail sliver).

## Files

- [`CRT_DISTORTION_KARAMATA_LORENTZ_TCHEN_AND_G2_SLIVER_LRC.md`](CRT_DISTORTION_KARAMATA_LORENTZ_TCHEN_AND_G2_SLIVER_LRC.md) — Full analytic derivations (`HYPOTHESIS`), literature attributions (`LITERATURE`), exact verification table (`REPRODUCED`), and honest remaining frontier (`OPEN QUESTION`).
- [`check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py`](check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py) — Self-contained 100% exact `int`/`Fraction` verifier (Checks 1–6, zero float assertions, `1.81s`).

## Main Results (`HYPOTHESIS`, Checks 1–6 `REPRODUCED`)

1. **Theorem 1 (Odd-Lifted CRT-Distortion on $G_q$):** Adapts Dai–Li–Li–Yi Lemma 2.1 & Corollary 2.2 to $G_q$ with exact odd-lift invariance preserving $\pm 1$-symmetry. Drops PR #115's exact `Balanced-Boss2-40` (`union = 1.4583`, `continuous DP-DS = 1.8584`, `PR #116 HW1/SeqDS = 0.750`) to **literal zero-slack `1/12 = 0.083333`** (`12×` below 1), and crushes Extreme $10^{50}$ Boss #2 at $n = 200, q = 2100$ (where `union = 3.175`, `HW-1Tree = 1.425`, `Disc-SeqDS = 1.055`, and exact unweighted coverage is `0.958`) down to **zero-slack `169/198 = 0.85354`** (`929/1200 = 0.77417` at `extra = 0.35`).
2. **Theorem 2 (4-Line Karamata–Lorentz–Tchen Multi-Pack Theorem):** Proves a **100% residue-free, height-free exact upper bound** on $\sum L_j$ via Dai–Li–Li–Yi Lemma 2.5 + Karamata's integral inequality, certifying `Boss2-40`'s GCD profile at **`2/3`** (beating the `7/6` deterministic fibre cap!), `q = 2310` (`union = 1.6583`) at **`1/3`**, and `P_6 = 30030` (`union = 1.9583`) + `P_7 = 510510` (`union = 1.8837`) at **literal `0`** (`K = 1`), while Check 4 proves why a bounded $K$-cap is mathematically necessary on a single modulus.
3. **Theorem 3 (PR #114 $43.1\%$ Sharpness & Stage-Last `mod 4` Closure of Boss #1's $45\%$–$48\%$ Sliver):** Proves in 3 lines that PR #114's `43.1%` $g = 2$ bound is literally sharp under $\frac{1}{2}$-periodicity alone, and shows that placing `mod 4` **last** inside $G_q$ ($4 \mid q$) absorbs all even runners at earlier stages — crushing concrete $10^{50}$ `45%`, `47.5%`, and `48%` odd-tail slivers down to **`0.389–0.541 < 1`**.

## Reproducibility

```bash
python3 -B -W error research/dec19-crt-distortion-karamata-lorentz-tchen-and-g2-sliver-lrc/check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py
```
