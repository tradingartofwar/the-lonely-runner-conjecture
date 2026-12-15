# Master Synthesis of the 11-Theorem Lonely Runner Core Engine (PR #56)

This directory consolidates the **11 core theorems** developed across PRs #43 and #46–#55 into a single-notation, referee-ready, and Lean-4-ready synthesis, backed by one self-contained pure-`Fraction` verification harness (`0` floating-point trust).

## Files

- [`MASTER_SYNTHESIS_11_THEOREM_CORE_LRC.md`](MASTER_SYNTHESIS_11_THEOREM_CORE_LRC.md) — Unified single-notation synthesis manuscript, four-pillar dependency DAG, claim-status table, preserved refutations & sharp boundaries, Lean 4 formalization blueprint, and the two exact remaining open bridges to general all-$V$ LRC.
- [`check_master_11_theorem_core_lrc.py`](check_master_11_theorem_core_lrc.py) — Standalone pure-`Fraction` verification suite executing 11 dedicated exact-rational checks (one per Core Theorem T1–T11).

## Quick Theorem-to-PR Index

| Pillar | Theorem | Source PR(s) | Core Result (`HYPOTHESIS` analytic; `REPRODUCED` verifier) |
| :--- | :--- | :--- | :--- |
| **I** | **T1** | PR #43 | Master $D$-dim anisotropic weighted convex contraction + $\psi_{2d+2}(m) = (m-1)_+ + \binom{m-1}{2d+2}$ |
| **I** | **T2** | PR #47, #48 | Scale-invariant Type-I height-density $\rho(V)$, Vertex-Floor, & 4-line GCD-Farey stripped multiplicity ($\le 2$) |
| **II** | **T3** | PR #46, #47 | Exact $s^{-3}$ harmonic kernel $\widetilde{K}_0^\Lambda$, 3-line telescoping, & Universal Zero-Zone Theorem |
| **II** | **T4** | PR #50 | Exact $s^{-4}$ hyperbola bound $\widetilde{K}_1 \le \frac{48}{7} + \frac{6}{7xy}$ & all-$n \ge 4$ coprime gap past $\frac{1}{2n}$ ($\alpha = 1.05$) |
| **III** | **T5** | PR #53 | Infinitesimal left-contraction $\mathcal{L}_{2d+2}^-$ breaking tight zero-measure sets + all-$n$ tight Wills closed form |
| **III** | **T6** | PR #49, #51 | Window-peeled stripped $\mathcal{D}_6$, Farey-modular AP ceiling ($\le 4$), & $q=2$ anchor $\frac{1}{2}$ exactness |
| **III** | **T7** | PR #52 | Latent-torus $\mathbb{T}^D$ unwrapping & Bézout 2D-GAP exactness (certified bit-exact to $n = 104$) |
| **III** | **T8** | PR #53 | General $D \ge 2$ cubic $B$-spline dual non-resonance existence (3D/4D-GAPs certified bit-exact at $n = 82$) |
| **IV** | **T9** | PR #54 | Zero-wing degree-5 dispersion $Q_5$, symbolic `21/21` positivity $\Phi_5(n, k) > \frac{1}{30}$, & $A_U(\frac{1}{500}) < 8$ |
| **IV** | **T10** | PR #54 | Pure-circle 5-body non-resonance full LRC, flat-ratio family ($v_n/v_1 \to 1$), & windowed $\Delta_{\mathrm{lin}} \ge 21 k^{5/4}/|J|$ |
| **IV** | **T11** | PR #55 | Matroid-rank stratified dispersion (100% 4-quadruplet $n \ge 4$, 100% 3-AP $n \ge 55$, linear doubling budget) & exact rank-collapse handoff to Pillar III |

## Reproducible Verification

Run the master pure-`Fraction` verifier and repository test suite from the repository root:

```bash
python3 -W error research/dec15-master-synthesis-11-theorem-core-lrc/check_master_11_theorem_core_lrc.py
python3 -W error -m unittest discover -s tests -v
```
