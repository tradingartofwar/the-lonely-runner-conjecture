# PR #113: Adversarial Audit #0 + Audit #4 (100% Canonical Spine Coverage Across PRs #39, #53, #55, #70 & #109–#112) & Primorial Zero-Hit $\varepsilon$-Rescue Theorem

## Contents

- [`AUDIT_0_AND_4_FULL_SPINE_AND_PRIMORIAL_ZERO_HIT_RESCUE_LRC.md`](AUDIT_0_AND_4_FULL_SPINE_AND_PRIMORIAL_ZERO_HIT_RESCUE_LRC.md): Complete Audit #0 + Audit #4 verdicts, sharpness confirmations, PR #70 $\leftrightarrow$ PRs #110–#111 internal prior-art deduplication record, and self-contained proof (`HYPOTHESIS`) of the audit-born Primorial Zero-Hit $\varepsilon$-Rescue Theorem (Theorem U1 & Cor U1A).
- [`check_audit_0_and_4_full_spine_and_primorial_zero_hit_rescue_lrc.py`](check_audit_0_and_4_full_spine_and_primorial_zero_hit_rescue_lrc.py): Zero-float-trust pure-`int`/`Fraction` verifier covering all 6 checks (`0.57s`).

## Reproduce

```bash
python3 -W error research/dec18-audit-0-and-4-full-spine-and-primorial-zero-hit-rescue-lrc/check_audit_0_and_4_full_spine_and_primorial_zero_hit_rescue_lrc.py
python3 -m unittest discover -s tests
```

## Highlights

1. **100% Canonical Spine Adversarial Audit Coverage:** Independently audits PRs #39, #53, #55, #70 (`Audit #0`) and PRs #109–#112 (`Audit #4`) with **0 core formula bugs** across `2,400+` exact edge cases, confirming sharp boundaries (`n >= Q` in PR #39, degenerate single-point `q = 3(n+1)/2` in PR #111, `n >= 9` in PR #112 Thm 3).
2. **Internal Prior-Art Deduplication (PR #70 $\leftrightarrow$ PRs #110–#111):** Explicitly credits PR #70 Thm 1(1)–(3) & Thm 3(1) for the unshifted general-$q$ and Second-Octave $q = dp$ criteria (`304/304` exact equivalence) while cleanly cataloging the 6 genuinely new theorems added by PRs #110–#111.
3. **Audit-Born Upgrade — Primorial Zero-Hit $\varepsilon$-Rescue (Theorem U1 & Cor U1A):** For any primorial $P_r \mid q$ ($r \ge 2$) with $n+2 \le q \le \frac{p_{r+1}-1}{2}(n+1)$, coprime runners in $[\frac{1}{n+1}+\frac{1}{q},\, \frac{p_{r+1}}{q}-\frac{1}{n+1}]$ kill **literal `0` points** of $R_q + \varepsilon$ (`95/95` exact 0-hits), while $6 \mid q \le 3(n+1)$ caps arbitrary $10^{1000}$ outliers at $\le 2$ hits — certifying $n=100, q=210$ with $77$ band speeds in $[10^{50}, 2.89\times 10^{50}]$ (`0` hits each) + $23$ huge $10^{1000}$ outliers (`25` exact witnesses)!
