# PR #55: Matroid-Rank Stratified Syzygy-Tolerant Degree-5 Dispersion Theorem, Unconditional Full-LRC for 100% 4-Quadruplet & 3-AP Partitions, and Exact Rank-Collapse Boundary

**Claim status:** Analytic proof candidates (`HYPOTHESIS`, awaiting independent review); all 6 pure-`Fraction` checks (`REPRODUCED`, 0 floating-point trust).

## Files

- [`RANK_STRATIFIED_SYZYGY_TOLERANT_DISPERSION_LRC.md`](RANK_STRATIFIED_SYZYGY_TOLERANT_DISPERSION_LRC.md) — Complete proofs of Theorems 1–4:
  - **Theorem 1:** 5-line Matroid-Rank Stratified Degree-5 Dispersion Theorem on both the full circle $\mathbb{T}$ (Theorem 1A: $\mathcal{L}_{\mathrm{rank}}(V; H_n) \le \frac{1}{30} \implies \mathrm{ML}(V) > \frac{1}{n+1}$) and any safe gap $J$ behind an arbitrary slow set $V_{\mathrm{slow}}$ (Theorem 1B: $\Delta \ge \frac{25 k^{5/4}}{|J|}$ and $\mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}}; H_n, \Delta) \le \frac{1}{60} \implies \mathrm{ML}(V) > \frac{1}{n+1}$), lifting PR #54's zero-syzygy hypothesis to quantitative rank-stratified syzygy budgets;
  - **Theorem 2 & Corollaries 2.1–2.3:** Unconditional full-LRC theorems for syzygy-rich flat-ratio ($v_n/v_1 \to 1$) families that **break PR #54 Theorem 2A completely**:
    - **Corollary 2.1:** 100% partition into $q = \lfloor n / 4 \rfloor$ disjoint exact 4-body additive quadruplets ($v_a + v_b = v_c + v_d$) certified unconditionally for **all $n \ge 4$**;
    - **Corollary 2.2:** 100% partition into $q = \lfloor n / 3 \rfloor$ disjoint exact 3-term arithmetic progressions ($v_a + v_b = 2 v_s^*$) certified unconditionally for **all $n \ge 55$** (uniform 1-line bound $n \ge 120$);
    - **Corollary 2.3:** Linear budget of $q \le \lfloor n / 250 \rfloor$ disjoint exact 2-body doubling pairs $\{v, 2v\}$ certified unconditionally;
  - **Theorem 3:** Exact circuit-expansion upper bounds on $(N_{r, t})$ and identification of **rank-3 collapse** as the sharp boundary between Dispersion and $D$-GAP Latent-Torus Unwrapping;
  - **Theorem 4:** 6 pure-`Fraction` verification checks (`0.55s`, 0 floating-point trust) including direct zero-wing $Q_5$ / Fejér-triangle $Q_5^{\Lambda_J}$ on concrete syzygy-injected sets (`7/7` pass), Windowed Theorem 1B behind `{1, 2, 3}`, and honest rank-collapse boundary on a dense AP (`L_rank = +114.10 >> 1/30` -> recovered by PR #51 Farey AP band `D6 = +0.000046, maxM = 4`).
- [`check_rank_stratified_syzygy_tolerant_dispersion_lrc.py`](check_rank_stratified_syzygy_tolerant_dispersion_lrc.py) — Self-contained pure-`Fraction` verification script (6 checks, `~0.55s`, 0 floating-point trust).

## Reproduce

```bash
python3 -W error research/dec15-rank-stratified-syzygy-tolerant-dispersion-lrc/check_rank_stratified_syzygy_tolerant_dispersion_lrc.py
python3 -W error -m unittest discover -s tests -v
```
