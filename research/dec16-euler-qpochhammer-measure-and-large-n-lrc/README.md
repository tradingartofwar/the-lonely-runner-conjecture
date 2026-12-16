# Finite Euler–Dedekind $q$-Pochhammer Measures $d\varpi_Q$, Divisor-Scaled Rational Annihilation, and Unpartitioned Full LRC Up to $N = 101$ Runners

This directory contains the analytic write-up and zero-float-trust exact integer/rational verifier for the **Finite Euler–Dedekind $q$-Pochhammer Measure** $d\varpi_Q(t) = \frac{1}{Z_Q}\prod_{q=1}^Q |1 - e^{2\pi i q t}|^2\,dt$ paired with PR #65's tuned-root Bonferroni polynomial $P_5^{(8)}(M_V)$ for the full Lonely Runner Conjecture ($\delta_0 = \frac{1}{n+1}$).

## Contents

- [EULER_QPOCHHAMMER_MEASURE_LARGE_N_LRC.md](EULER_QPOCHHAMMER_MEASURE_LARGE_N_LRC.md) — Complete proofs (`HYPOTHESIS`), exact verified tables up to $N = 101$ (`REPRODUCED`), honest boundaries, preserved limitations, and open questions (`OPEN QUESTION`).
- [check_euler_qpochhammer_large_n_lrc.py](check_euler_qpochhammer_large_n_lrc.py) — Standalone stdlib pure-integer/`fractions.Fraction` verifier (6 checks; zero floats in certification; runs in $\approx 42\text{s}$ under `python3 -W error`).

## Key Results

1. **Theorem 1 (Euler Pentagonal Parseval Norm $Z_Q$ & Divisor-Scaled Vanishing, `HYPOTHESIS` / `REPRODUCED`):** $|\eta_Q(t)|^2 = \prod_{q=1}^Q |1 - e^{2\pi i q t}|^2$ has tiny exact Parseval norms ($Z_7 = 24 \ll 4^7$, $Z_{10} = 64 \ll 4^{10}$), vanishes at every rational $a/q$ ($1 \le q \le Q$) to exact order $2\lfloor Q/q \rfloor$ (slashing the $N=101$ `Primes(100)` origin spike to $\le 3.79\times 10^{-48}$ and half-turn spike to $\le 1.51\times 10^{-19}$), and eliminates PR #66's small-$t$ overshoot (`10 AP(210)+10 Wills` climbs monotonically to `+0.2129` at $Q=10$).
2. **Theorem 2 (Fixed-Degree $D_Q = \frac{Q(Q+1)}{2}$ Dispersion Orthogonality, `HYPOTHESIS` / `REPRODUCED`):** Fixed degree $D_7 = 28$ gives exact 5-body orthogonality for any band-separated Block-Bonferroni family starting above $28$ (`N=201` 4-species cocktail certified at $u_1 = 29$ with $3.0\times$ smaller tail error at $b = 8$).
3. **Theorem 3 (13 Unpartitioned Families up to $N = 101$ Certified Strictly $> 0$ in Pure Integer Arithmetic, `REPRODUCED`):** ONE fixed $V$-independent degree-28 measure $d\varpi_7 + P_5^{(8)}$ certifies `Primes(100)` ($N=101$, `+0.0805`), `Rand n=100` ($N=101$, `+0.0383`), `AP n=100` ($N=101$, `+0.0072`), `2D-GAP 10x10` ($N=101$, `+0.0097`), `3D-GAP 4x4x4` ($N=65$, `+0.0938`), `Primes(60)` ($N=61$, `+0.0939`), `4D-GAP`, `10 AP+10 Wills`, `Tangled`, `Doubling`, and **`Almost-Wills {1..29, 31}`** (`+0.00121`, closing PR #66's boundary!), plus **`Almost-Wills {1..39, 41}`** (`+0.00240`) under $d\varpi_{10}$, all counterchecked with independent rational lonely times.

## Reproduce

```bash
python3 -W error research/dec16-euler-qpochhammer-measure-and-large-n-lrc/check_euler_qpochhammer_large_n_lrc.py
```
