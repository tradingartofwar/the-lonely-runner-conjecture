# PR #100 — Audit #2: Adversarial Edge-Case Audit, Corrections Record, and Dual-Family Full-GCD `DP-DS` Upgrade (PRs #91–#99)

Independent pure-`int`/`Fraction` adversarial audit across PRs #91, #92, #93, #94, #96, #97, #98, and #99 (plus PR #95 review status), following the Audit #1 precedent of PR #90.

## Files
- `AUDIT_AND_CORRECTIONS_PRS_91_99_LRC.md`: Full audit record, four explicit statement/hypothesis corrections (PR #98 Theorems 4A–4B, PR #94 Corollary 2A & wording, PR #97 Dual-Family Full-GCD `DP-DS` upgrade, PR #99 exact $C_n$ alignment & Theorem 2 sharpening), audited theorem ledger across PRs #91–#99, and open frontier bridge.
- `check_audit_and_corrections_prs_91_99_lrc.py`: Reproducible 6-check pure-`int`/`Fraction` verifier (`python3 -W error`, zero floating-point trust, `5.51s`).

## Key Verified Results (`REPRODUCED`)
- **Zero core formula failures across `3,000+` adversarial edge cases:** PR #97 Theorem 1 (`1,668/1,668`), PR #97 Theorem 3A (`240/240`), PR #98 Theorems 1–2 (`350/350`, including degenerate equalities, divisor chains, near-$\frac{1}{2}$ radii, and `76` exact-integer `B1_max` hits), PR #98 Theorem 3 (`6/6` exact `Fraction` periodic triple convolution matches), PR #96 Theorem 3B (all `70/70` divisor-closed $V \subset \{1..n+1\}$ for $n=2..15$), PR #94 Theorem 3 (`283/283` exhaustive `3 -> 2` at $N = 6, 7$), and PRs #91–#93 (`1,469` edge checks).
- **Correction 1 (PR #98 Theorems 4A–4B):** Refuted unrestricted $(P_1, P_2)$ at $m = 3, P_1 = 2, P_2 = 3$ (`|V| = 5 != 6`), proved exact disjointness iff $\max(P_i, P_j)/\gcd(P_i, P_j) > m$ (`1,330/1,330`), and confirmed intra-scale zero slack (`37/42 == 37/42`) even when $P_1 \mid P_2$.
- **Correction 2 (PR #94):** Fixed Corollary 2A odd-prime scope to $N \ge 4$ (refuted at $N = 3, r_1 = 2, a' = 5 \implies r' = 2$), fixed Theorem 1A / Corollary 1D reversed-divisibility wording, and confirmed Theorem 5 sharpness at $N = 5$.
- **Correction 3 & Upgrade (PR #97):** Demonstrated genuine non-monotonicity between Proper-Divisor and Full-GCD `DP-DS` — on prime-free composite sets (`Comp-18`, `Comp-28`), Proper-Divisor fails (`1.0439`, `1.0821 > 1`) while Full-GCD certifies **`0.919273` (exact zero slack!)** and **`0.902041 < 1`**, whereas Proper-Divisor beats Full-GCD on `V_hc40` (`0.9456` vs `0.9597`). Taking height-free `min(PropDiv, FullGCD)` strictly dominates both.
- **Correction 4 (PR #99):** Independent piecewise-polynomial convolution confirms `B_r(0)` (`6/6`), exact PR #91 $C_n$ alignment upgrades PR #99's exceedance ratios to $> 10^{65}\times, 10^{86}\times, 10^{133}\times$, and $B = 2M + 1$ forces $R_\infty(\mathbf{v}) \ge M + 1$ ($B = 2M - 1$ suffices for $\ge M$).

## Reproducibility
```bash
python3 -W error research/dec18-audit-and-corrections-prs-91-99-lrc/check_audit_and_corrections_prs_91_99_lrc.py
python3 -m unittest discover -s tests
```
