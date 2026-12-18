# Common-Start Obstruction to Poliakova Local Uniform Rules, Exact Open Escape Windows, and Small-Shift Rigidity (PR #93)

Turns Poliakova's Shifted-LRC Barrier (`arXiv:2609.23952`, Sep 2026) into a common-start microscope, proving why zero shifts ($s_i = 0$) — and an entire $\frac{1}{2(N+1)}$ small-shift stability ball around common start — completely forbid uniform replacement rules of any gain and impose exact escape windows and reciprocal-speed obstructions on arbitrary $N$-dependent unshifted accelerations.

## Files
- [COMMON_START_OBSTRUCTION_TO_POLIAKOVA_RULES_LRC.md](COMMON_START_OBSTRUCTION_TO_POLIAKOVA_RULES_LRC.md): Proofs of Theorems 1A–1C and 2A–2B, exact Poliakova reproduction and shattering tables, homotopy rigidity profile, and Goddyn–Wong boundary.
- [check_common_start_obstruction_to_poliakova_rules_lrc.py](check_common_start_obstruction_to_poliakova_rules_lrc.py): Pure-`int`/`Fraction` verifier (`6/6` checks, zero float trust).

## Headline Results
1. **Theorems 1A–1C (Universal Impossibility & Small-Shift Stability Ball):** No unshifted uniform rule $(R, \emptyset, A)$ exists on $\{2, 4, \dots, 2N\}$ or $\{1, \dots, N\}$ for any nonempty finite $R$ and any finite $A$ (even $|A| \gg |R|$): $t_* = \frac{1}{r} + \frac{3}{4r(N+1)}$ achieves $\ge \frac{3}{2(N+1)}$ (`1.500x` threshold), surviving arbitrary shifts $\max_i \|s_i\| < \frac{1}{2(N+1)}$.
2. **Theorems 2A–2B (Zero-Slack Escape Windows & Arbitrary $N$-Dependent Accelerations):** Exact open escape windows $I_{\mathrm{W}}(r)$ and $I_{\mathrm{DW}}(r)$ impose a reciprocal-sum lower bound on any $N$-dependent unshifted repair and prove every tight 1-entry acceleration of $\{1, \dots, N\}$ ($a > N$) must delete $r \ge \lceil (N + 2) / 6 \rceil$.
3. **Exact Dissection of Poliakova (`arXiv:2609.23952`) & Homotopy Rigidity:** Reproduces Poliakova's `9->8` (`N = 96, n = 95`) and `19->17` (`N = 120, n = 118, g = 2`) exact shifted $\delta$-covers in pure `Fraction` arithmetic, shatters all `5` Table-1 rules + `n = 80` `6->5` + multi-scale `n = 478` at `1.500x` when $s_i = 0$, and shows `64` open intervals still survive at $\lambda = 0.99$.

## Reproducibility

```bash
python3 -W error research/dec18-common-start-obstruction-to-poliakova-rules-lrc/check_common_start_obstruction_to_poliakova_rules_lrc.py
python3 -m unittest discover -s tests
```
