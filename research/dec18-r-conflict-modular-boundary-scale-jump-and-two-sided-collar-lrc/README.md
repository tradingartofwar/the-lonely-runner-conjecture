# Universal $r$-Conflict Modular Boundary, Origin-Window Scale-Jump, and Two-Sided Collar Peeling Theorem (PR #91)

Implements the **Two-Tier Unified Architecture** combining discrete modular/boundary anchors (valid even when $g(V; \frac{1}{n+1}) = 0$) with continuous positive-measure scale-jump and two-sided collar tent-peeling engines ($g > 0$).

## Files
- [R_CONFLICT_MODULAR_BOUNDARY_SCALE_JUMP_AND_TWO_SIDED_COLLAR_LRC.md](R_CONFLICT_MODULAR_BOUNDARY_SCALE_JUMP_AND_TWO_SIDED_COLLAR_LRC.md): Proofs of Theorems 1–3, Corollary 3A, Two-Tier Architecture (Theorem 4), reproduced benchmarks, and honest hard-core boundary.
- [check_r_conflict_modular_boundary_scale_jump_and_two_sided_collar_lrc.py](check_r_conflict_modular_boundary_scale_jump_and_two_sided_collar_lrc.py): Pure-`int`/`Fraction` verifier (`6/6` checks, zero float trust).

## Key Results
1. **Theorem 1 ($r$-Conflict Modular Boundary & Counterexample Forcing Law):** Replaces PR #89's midpoint $\frac{1}{p} + \frac{1}{2 v_1}$ by $t_{q, a} = \frac{a}{q} + \frac{1}{(n+1) v_{\min}(q)}$ for arbitrary $r$-conflict moduli $q \in \{2, \dots, n\}$, proving every counterexample obeys $v_{\min}(q) < \frac{q}{n+1-q} v_{\max}$ for all $q \le \lfloor \frac{n+1}{2} \rfloor$ and lifting PR #89's pairwise-coprime exponential ceiling by $\frac{n+1}{2}\times$ to $\frac{n-1}{2} C_n$ (`9.204e+23` at $n = 100$).
2. **Theorem 2 (Universal Origin-Window Scale-Jump Theorem):** Certifies positive measure via $I_0(m) = [\frac{\delta}{v_1}, \frac{1-\delta}{v_m}]$ + PR #86 tent peeling under a clean all-$n$ jump criterion (e.g. $4\times$ at $60\%$ split) with zero arithmetic assumptions.
3. **Theorem 3 & Corollary 3A (Two-Sided Modular Collar Peeling):** Simultaneously peels giant multiples in $V_q$ and giant non-multiples in $V_{\not q}$ up to $3 \times 10^{50}$ (curing PR #82's collar collapse) and continuously bridges PR #89 Theorem 3 to Theorem 1 via $\lambda \in [\frac{n-1}{2n}, \frac{n-1}{2})$.
4. **Theorem 4 & Check 6 (Two-Tier Unified Certifier & All-Forcing Survivor):** Certifies `12/12` diverse bosses across all `6` analytic branches, then constructs an honest $n = 40$ all-forcing zero-jump survivor defeating all `6` walls that is still cleanly certified by exact zero-discretization PR #86 BBMST (`E = 0.81948 < 1`, `g >= 0.03430`).

## Reproducibility

```bash
python3 -W error research/dec18-r-conflict-modular-boundary-scale-jump-and-two-sided-collar-lrc/check_r_conflict_modular_boundary_scale_jump_and_two_sided_collar_lrc.py
python3 -m unittest discover -s tests
```
