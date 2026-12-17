# Phase-Locked Period-Remainder Bounds & Universal Modular-Interval Peeling for Arbitrary Speed Sets

This research directory removes all Wills/template assumptions from PR #71 and proves **completely general, template-free, zero-height-cap** LRC theorems for arbitrary speed sets $V \subset \mathbb{Z}_{>0}$:

1. **Theorem 1 (Sharp Phase-Locked Period-Remainder Lemma):** When $r t_0 \in \mathbb{Z}$, $\operatorname{meas}(B_r(\delta) \cap [t_0, t_0 + \varepsilon]) \le 2\delta\varepsilon + \frac{\delta(1 - 2\delta)}{r}$ — **exactly $2\times$ sharper** than the general-phase bound (PR #71 Lemma 3A), with zero-slack equality at $r\varepsilon = m + \delta$.
2. **Theorem 2 (Universal Prime-$(n+1)$ Single-Multiple & Missing-Block Peeling):** For **any** speed set $V$ of size $n$ with $n + 1$ prime and $c_V(n+1) = 1$, if the unique multiple $r_0$ of $n+1$ satisfies $r_0 \ge \max(V \setminus \{r_0\})$, full LRC holds unconditionally at an explicit closed-form rational time (certified across `200/200` chaotic sets up to $n = 100, r_0 = 10^{40}$), plus a $2\times$-sharper multi-multiple missing-block criterion.
3. **Theorem 3 (Universal Sub-Critical Modular-Interval Peeling for Every $q \in \{2, \dots, n\}$ & Parity-Split Theorem):** For **any** $V = V_{\mathrm{non}} \sqcup R_q$ ($q \in \{2, \dots, n\}$), full LRC holds with explicit positive lonely measure around $a/q$ whenever $\frac{2 c_V(q)}{n+1} + \frac{q(n-1)M_q}{(n+1-q)(n+1)}\sum_{r \in R_q} r^{-1} < 1$ — simplifying at $q = 2$ to the exact **Parity-Split Theorem** $\frac{2|V_{\mathrm{even}}|}{n+1} + \frac{2\max(V_{\mathrm{odd}})}{n+1}\sum_{r \in V_{\mathrm{even}}} r^{-1} < 1$ — plus exact residue-optimized clearance radii $\varepsilon_q^{\pm}(a)$.
4. **Theorem 4 (Inverse Modular-Scale Obstruction):** Any LRC counterexample must violate Theorems 2–3 at every $q \in \{2, \dots, n+1\}$, forbidding wide scale gaps between $V_{\mathrm{non}}$ and $R_q$ for every $q$ with $c_V(q) < \frac{n+1}{2}$.

## Files

- `PHASE_LOCKED_MODULAR_INTERVAL_PEELING_LRC.md` — Theorems 1–4, complete proofs, verified tables, and honest boundaries.
- `check_phase_locked_modular_interval_peeling_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks in `0.13s`).

## Reproduce

```bash
python3 -W error research/dec17-phase-locked-modular-interval-peeling-lrc/check_phase_locked_modular_interval_peeling_lrc.py
```
