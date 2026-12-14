# Higher-Dimensional Torus Chambers and Chamber-Conditioned Tilted Sieves

- **Date:** December 13, 2026
- **Status:** Theorems 1–4 are `HYPOTHESIS` (unreviewed proof candidates); exact rational computations in [`check_torus_chamber_and_tilted_sieve_lrc.py`](check_torus_chamber_and_tilted_sieve_lrc.py) are `REPRODUCED` / `OBSERVED`.

## Contents

- [`TORUS_CHAMBER_AND_TILTED_SIEVE_LRC.md`](TORUS_CHAMBER_AND_TILTED_SIEVE_LRC.md): Self-contained proofs of Theorems 1–4:
  1. **Theorem 1 (`HYPOTHESIS`):** Higher-dimensional lonely chambers in $\mathbb{T}^d$ ($d \ge 2$) for both **non-negative $d$-dimensional GAPs** (simplex $\Delta_+(\delta)$ and inscribed open box beating $\frac{1}{n + 1}$ by $\Omega(n^{1 - 1/d})$) and **symmetric Freiman–Ruzsa $d$-dimensional GAPs** (4-line product-radix dial beating $\frac{1}{n + 1}$ by at least $\frac{5}{4}$ and asymptotically by $2^{d - 1}$ for every $d \ge 2$ and $L_j \ge 1$).
  2. **Theorem 2 (`HYPOTHESIS`):** Exact $\pi$-free Fejér-product pullback bounds for chamber mass, **zero-smoothing** tilted single-runner expectations via modular syzygy height $R_{\mathrm{mod}}(\vec{\alpha}; v)$, and tilted $r$-body correlations via joint $(d + r)$-body syzygy height.
  3. **Theorem 3 (`HYPOTHESIS`):** Explicit super-LRC for pure GAPs plus explicit **full LRC** ($\mathrm{ML}(V) > \frac{1}{n + 1}$) for hybrid speed sets $V = V_{\mathrm{GAP}} \sqcup V_{\mathrm{tail}}$: macroscopic GAP core + **completely arbitrary tail** via tilted Markov (sublinear $19 L_{\max}$ for $n_2 \le \lfloor n/3 \rfloor$; $9 L_{\max}\sqrt{n + 1}$ for $n_2 \le \lfloor (n - 1)/2 \rfloor$), and sub-half GAP core ($n_1 \ge \lceil n/4 \rceil$) + 75% dispersed tail via tilted zero-$C_2$ sieve $Q_{13/4}$ (linear joint 5-body height $\max(220 L_{\max}, 110 n)$).
  4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Five live exact piecewise-quadratic Simpson certifications of full LRC on hybrid speed sets (with 6–24 Schur triples) where uniform $Q_{m^*}$ and uniform $R_5$ fail.
- [`check_torus_chamber_and_tilted_sieve_lrc.py`](check_torus_chamber_and_tilted_sieve_lrc.py): 100% pure `fractions.Fraction` and integer verifier covering Checks 1–4.

## Reproduce

```bash
python3 -W error research/dec13-torus-chamber-and-tilted-sieve-lrc/check_torus_chamber_and_tilted_sieve_lrc.py
```
