# Degree-7 Tuned-Root Bonferroni Families & Euler–Dedekind $d\varpi_Q$ Certifications up to $N = 201$

This research directory upgrades the degree-5 tuned-root Bonferroni framework (PR #65) and finite Euler–Dedekind $q$-Pochhammer measures $d\varpi_Q$ (PR #67) to **degree 7**:

1. **Family A ($P_7^{(b)}(m)$):** Exact closed-form $\Psi_7/\Psi_6/\Psi_5$ and binomial decompositions, with unique global $\operatorname{Poisson}(2)$ maximum $\frac{2}{15} = 0.133333\dots$ (**$98.52\%$** of $e^{-2}$) at $b = 8$, plus a two-line Maclaurin proof that $P_7^{(b)}(p) \ge \Psi_5(p) \ge L_{1/2}(\Lambda; \frac{1}{16})$ for **all real $b \ge 4$**.
2. **Family B ($P_7^{(b_1, b_2)}(m)$):** Double-root tail-damped degree-7 polynomials with exact closed-form binomial weights $\gamma_4, \gamma_5, \gamma_6, \gamma_7$; `P7B(6, 12)` achieves $95.02\%$ of $e^{-2}$ with **$6.17\times$ smaller** 7-body weight and **$11.16\times$ smaller** $m = 20$ tail than `P7A(8)`, while `P7B(5, 10)` achieves $97.34\%$ of $e^{-2}$.
3. **480-Cell Raw-Degree $(7, 6)$ 2D Bernstein Simplex Certificates:** Exact pure-`Fraction` universal lower envelopes on $[0, \frac{1}{2}]^q$ across all 60 cells for each of 8 degree-7 polynomials (zero subdivision).
4. **Unpartitioned Pure-Integer $d\varpi_Q + P_7$ Certifications up to $N = 201$ Runners & `Almost-Wills` $n = 50$:** Closes PR #67's `Almost-Wills {1..49, 51}` ($n = 50$), boosts $N = 101$ margins by $3.1\times$–$13.0\times$, and certifies **`Primes(200)` ($N = 201$ runners)** in zero-float-trust exact integer arithmetic (`SCALE = 10^18`, Machin-certified $\pi$, 19th-order alternating Taylor).

## Files

- `DEGREE7_TUNED_ROOT_BONFERRONI_EULER_LRC.md` — Theorems 1–4, complete algebraic/Bernstein proofs, exact tables, and honest boundaries.
- `check_degree7_tuned_root_bonferroni_euler_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks).

## Reproduce

```bash
python3 -W error research/dec16-degree7-tuned-root-bonferroni-and-euler-lrc/check_degree7_tuned_root_bonferroni_euler_lrc.py
```
