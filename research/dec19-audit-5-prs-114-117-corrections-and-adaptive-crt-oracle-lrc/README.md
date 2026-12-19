# Adversarial Audit #5 & Corrections Record (PRs #114–#117) and Adaptive-$\delta^*$ Complete CRT-Distortion Oracle (PR #118)

This directory completes independent adversarial audit coverage across **PRs #114–#117** (restoring **100% Canonical Spine audit coverage through PR #117**), records a substantive Pigeonhole-feasibility correction to PR #117 Check 3 with a concrete validated $10^{50}$-height replacement, and introduces Audit-Born **Theorem U1** (Adaptive-$\delta^*$ Complete CRT-Distortion Oracle with Dead-Fibre Pruning on $G_q$).

## Files

- [`AUDIT_5_PRS_114_117_CORRECTIONS_AND_ADAPTIVE_CRT_ORACLE_LRC.md`](AUDIT_5_PRS_114_117_CORRECTIONS_AND_ADAPTIVE_CRT_ORACLE_LRC.md) — Full audit scorecard, Corrections/Clarifications Record (C1–C3), 4-line proof of Theorem U1 (`HYPOTHESIS`), and exact verification table (`REPRODUCED`).
- [`check_audit_5_prs_114_117_corrections_and_adaptive_crt_oracle_lrc.py`](check_audit_5_prs_114_117_corrections_and_adaptive_crt_oracle_lrc.py) — Self-contained 100% exact `int`/`Fraction` audit suite (Checks 1–6, zero float assertions, `0.85s`).

## Key Findings

1. **Zero Core Formula Bugs in PRs #114–#117:** All analytic proofs of PR #114 (Thms 1–3), PR #115 (Thms 1–3), PR #116 (Thms 1–3), and PR #117 (Thms 1–3) survived adversarial edge-case testing (`odd q`, prime cubes `8, 27`, degenerate `g = q` & `k = 0`, boundary $\delta \in \{\frac{1}{4}, \frac{1}{3}, \frac{1}{6}, \frac{1}{5}\}$, `r = 1..60` prime law).
2. **Substantive Correction C3 (PR #117 Check 3 Pigeonhole Floor):** PR #117 Theorem 2's 4-line proof is sound, but PR #117 Check 3 set $K_g = 1$ on four profiles where Pigeonhole forces $K_1^{\min} = \lceil N_1/\varphi(m_1)\rceil \in \{3, 6, 5, 7\}$. We replace those infeasible inputs with a concrete $10^{50}$-height speed set $V_{\mathrm{real}}$ (`n = 40, q = 420`, `union = 104/96 > 1`, directly measured $K_g = 1$ for every active bucket) certified by Theorem 2 at **`5/6 = 0.83333 < 1`**.
3. **Audit-Born Theorem U1 (Adaptive-$\delta^*$ Complete CRT-Distortion Oracle):** Pruning $\alpha_j(x) = 1$ fibres and choosing $\delta_j^* = \max\{\alpha_j(x) < 1\}$ yields exact conservation $\sum L_j^{\mathrm{dead}} + \mu_s(G_q \setminus \bigcup S_q(v)) = 1$ and **100% order-independent completeness** (zero false negatives) — dropping Extreme $10^{50}$ Boss #2 (`extra = 0.40`, where fixed $\delta$ on `[7,25,3,4]` failed at `1261/1260`) down to **`193/252 = 0.766`** and **`53/88 = 0.602`** (beating PR #117's `169/198 = 0.854`), while certifying `24/24` permutations on `Balanced-Boss2-40` and returning exact `1` on `100%`-tiled `R_2100`.

## Reproducibility

```bash
python3 -B -W error research/dec19-audit-5-prs-114-117-corrections-and-adaptive-crt-oracle-lrc/check_audit_5_prs_114_117_corrections_and_adaptive_crt_oracle_lrc.py
```
