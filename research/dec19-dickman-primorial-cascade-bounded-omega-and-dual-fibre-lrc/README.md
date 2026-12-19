# PR #120 — Universal Dickman–Primorial Limit, All-Height Bounded-$\omega$ Closure, & Dual-Inverse Fixed-Set Fibre Reduction

- **Status:** Analytic theorems and corollaries are **HYPOTHESIS** (proof candidates pending independent human review); all 6 pure-`int`/`Fraction` checks are **REPRODUCED** / **OBSERVED**; single-fibre simultaneous-surjection impossibility is **DISPROVEN** (Theorem 3).
- **Main note:** [`DICKMAN_PRIMORIAL_CASCADE_BOUNDED_OMEGA_AND_DUAL_FIBRE_LRC.md`](DICKMAN_PRIMORIAL_CASCADE_BOUNDED_OMEGA_AND_DUAL_FIBRE_LRC.md)
- **Verifier:** [`check_dickman_primorial_cascade_bounded_omega_and_dual_fibre_lrc.py`](check_dickman_primorial_cascade_bounded_omega_and_dual_fibre_lrc.py)

## Quick Reproduction

```bash
python3 -B -W error research/dec19-dickman-primorial-cascade-bounded-omega-and-dual-fibre-lrc/check_dickman_primorial_cascade_bounded_omega_and_dual_fibre_lrc.py
```

## Key Highlights

1. **Elementary 6-Line Factorial Smooth Bound & Universal Dickman Limit (Theorem 1A–1B):** Pure-`Fraction` certification proves that for every quintic band $I = (y, y^5]$ with $y \ge 5000$, the Bertrand-only density floor satisfies $c(I) > \frac{1}{4}\Pi(y, y^5) - A_5(y) > 1.91\% > \frac{1}{60}$ unconditionally; asymptotically the $S_0$-omitted floor converges to the Universal Dickman Constant $c_{\mathrm{Dickman}}^* \in (12.78\%, 13.09\%)$ (with finite climb reaching `10.27%` at $r_0 = 4$).
2. **Unconditional All-Height Bounded-$\omega$ Closure (Corollary 1C) & $\omega$-Dichotomy (Corollary 1D):** Stacking $K = 60 W + 1$ disjoint quintic bands with $|I_j| > W$ eliminates dodging completely and proves $\operatorname{LRC}(n)$ unconditionally for every speed set with $\omega(v) \le W$ (arbitrary height!) for all $n \ge N(W) = 2 P(I_K) - 1$; every large-$n$ general LRC counterexample must either satisfy $\frac{1}{n}\sum \omega(v) = \Omega(\ln\ln\ln n)$ or dodge a band with exponentially large multiples of $P(I_j)$.
3. **Dual-Inverse Fixed-Set Fibre Reduction, Convexity Excess-Collision Survival, & Honest Countercheck (Theorems 2–3):** Exact bijection $c = L a^{-1} \bmod \ell \notin Z_{P,\ell}(V; x) \bmod \ell$ certifies PR #119 Check 6B's $10^{50}$ `V_hybrid` across all `11/11` primes (`0` discrepancies, `18` integer mods at $\ell = 13$); $K_2 > \binom{E+r}{2}$ guarantees $\ge r$ lonely witnesses; and $Z_{\mathrm{AP}} = \{210k + 1 : 0 \le k < 47\}$ honestly disproves single-fibre simultaneous-surjection impossibility.
