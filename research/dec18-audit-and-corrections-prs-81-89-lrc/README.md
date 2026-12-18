# Audit and Corrections Record for Pillars 1–5 (PRs #81–#89)

Standalone mathematical audit and corrections record inspecting all theorem statements, proof steps, quantifiers, and computational boundaries across PRs #81–#89.

## Files
- [AUDIT_AND_CORRECTIONS_PRS_81_89_LRC.md](AUDIT_AND_CORRECTIONS_PRS_81_89_LRC.md): Full audit matrix, explicit refutations, corrected proofs, positive confirmations, and Wills $g = 0$ measure-wall diagnostic.
- [check_audit_and_corrections_prs_81_89_lrc.py](check_audit_and_corrections_prs_81_89_lrc.py): Exact pure-`int`/`Fraction` verifier (`6/6` checks, zero float trust).

## Summary of Corrections Preserved
1. **PR #85 Theorem 3 (Part 3 — Real Proof Bug Fixed):** Refutes the claimed $\lceil M_j / c \rceil + 1$ subharmonic echo cap using sparse $m \equiv 0 \pmod c$ clusters (`25/25` hits at $c = 2, 3$ vs. claimed `14, 10`), and proves the corrected distribution-free budget $\mathcal{E}_{\mathrm{sub}}(n) < \frac{2}{\sqrt{n}}$ for all $n \ge 13$ ($\sim \frac{3}{2\sqrt{n}} \to 0$).
2. **PR #89 Theorem 2 (Part 2 — Missing Qualifier Fixed):** Restores the explicit `$n \ge 5$` qualifier for prime powers in the theorem statement (certifying $n = 3, 4$ prime-power Case-2 counterexamples $\{3, 4, 5\}$ and $\{3, 4, 5, 11\}$).
3. **PR #89 Check 6 Benchmark Diagnosis:** Records that `{360, 367..419}` satisfies $v_{\max}/v_{\min} \le 10$ (closed by $t = \frac{1}{360 \cdot 11}$) and provides a genuine scale-spread $n = 20$ Case-2 coprime monster.
4. **PR #86 Theorem 1 (Part 1 — Boundary Inequality Polish):** Corrects $\varepsilon_j < \mathbb{P}_{j-1}(B^{(j)}) / \tau_j$ to $\le$ (strict iff $\varepsilon_j > 0$), preserving $Z_j > 0$ unconditionally.

## Reproducibility

```bash
python3 -W error research/dec18-audit-and-corrections-prs-81-89-lrc/check_audit_and_corrections_prs_81_89_lrc.py
python3 -m unittest discover -s tests
```
