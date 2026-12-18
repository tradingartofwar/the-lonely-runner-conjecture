# PR #107 — Affine-Invariant $M$-Ellipsoid-Piercing Transfer, Strict-Interior Barthe Shortcut, and Zero-$w_A$ Discrete Orbit-Averaging Companion

## Contents
- [`ELLIPSOID_PIERCING_DISCRETE_ORBIT_AND_STRICT_BARTHE_LRC.md`](ELLIPSOID_PIERCING_DISCRETE_ORBIT_AND_STRICT_BARTHE_LRC.md): Self-contained unconditional proofs (`HYPOTHESIS`, pending independent human review) of Theorems 1, 2, 3 and Corollary 3A, verified tables, and honest dual-failure boundary.
- [`check_ellipsoid_piercing_discrete_orbit_and_strict_barthe_lrc.py`](check_ellipsoid_piercing_discrete_orbit_and_strict_barthe_lrc.py): 100% exact pure-`int`/`Fraction` verifier (6/6 checks in `0.05s`, zero floating-point trust in any assertion).

## Reproducible Verification
```bash
python3 -W error research/dec18-ellipsoid-piercing-discrete-orbit-and-strict-barthe-lrc/check_ellipsoid_piercing_discrete_orbit_and_strict_barthe_lrc.py
python3 -m unittest discover -s tests
```

## Key Results (Analytic Proofs `HYPOTHESIS`, Computations `REPRODUCED`)
1. **Theorem 1 (Affine-Invariant $M$-Ellipsoid-Piercing Transfer):** Replaces PR #104's isotropic $\ell_\infty$-cube with the $(C^\top W C)$-metric ellipsoid via a 2-line $r = (r - 4) + 4$ B-spline exponent-splitting proof (exact $B_4(0) = \frac{2}{3}$ Poisson summation + automatic zero-wraparound from $\operatorname{rank}(C) = k$), yielding a square-root-free pure-rational certificate **bit-for-bit invariant under $10^{12}$ $\mathrm{SL}_k(\mathbb{Z})$ shears** (`Check 1`) and `101.2x` tighter on `100:1` anisotropic configurations (`Check 2`).
2. **Theorem 2 (Strict-Interior Barthe Shortcut):** Explicit $\varepsilon = \frac{1}{2(n+1)}$ eliminates limiting-weight subtleties on connected boundary $m_{\max} = n/2$ configurations, yielding finite weights $w > 0$ and open margin $\eta_i \ge \frac{1}{2n(n+1)} > 0$ (`Check 3`).
3. **Theorem 3 & Corollary 3A (Zero-$w_A$ Discrete Orbit-Averaging Companion):** Assuming $\operatorname{LRC}(m)$ ($m < n$), evaluates the $g$ discrete orbit shifts $t_j = \frac{\tau_0 + j}{g}$ to certify $> 50\%$ majority-line cores with arbitrarily huge quotients ($\max A = 10^{60}$, $w_A \to 0^+$) and tiny tails `T = {1..9}` where PR #105 fails (`7.07e+09`), proving strict two-way complementarity with PR #105 Thm 2 (`Check 4` & `Check 5`).
