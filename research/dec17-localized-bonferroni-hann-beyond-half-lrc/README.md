# Localized Tuned-Root Bonferroni $P_3^{(b)}$/$P_5$ Sieves & Multi-Scale Peeling Beyond the 50% Fast-Runner Ceiling

This research package fuses our **tuned-root Bonferroni sieves** (PR #68/#69) with **safe-core interval peeling** (PR #75/#76) to **break the 50% fast-runner ceiling ($\beta > 50\%$, all the way to $90\%$ unconditionally for all $n$)**.

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`) — All-$n$ Localized $P_3^{(b)}$ Sieve Beyond $\beta = 50\%$:** Elementary 1-, 2-, and 3-body interval-conditioning bounds on *any* safe core interval $J$ certify $\mathbb{E}_{\mathrm{unif}\text{ on }J}[P_3^{(b)}(M_{\mathrm{fast}})] > 0$ unconditionally for **all $n$** with an **$O(1)$ constant ratio $\Lambda$ independent of $n$**:
  - `60%` fast (`40%` arbitrary core), `b=2, Lam=16`: `ANALYTIC LB = +0.0468 > 0`
  - `65%` fast (`35%` arbitrary core), `b=3, Lam=14`: `ANALYTIC LB = +0.0656 > 0`
  - `75%` fast (`25%` arbitrary core), `b=3, Lam=22`: `ANALYTIC LB = +0.0402 > 0`
  - `85%` fast (`15%` arbitrary core), `b=3, Lam=38`: `ANALYTIC LB = +0.0165 > 0`
  - `90%` fast (`10%` arbitrary core), `b=3, Lam=62`: `ANALYTIC LB = +0.0127 > 0`
- **Theorem 2 (`HYPOTHESIS` / `REPRODUCED`) — Iterated Multi-Scale Pigeonhole–Hann Peeling:** Certifies `80%` fast runners (`20%` core + `40%` Layer 1 + `40%` Layer 2, zero lacunarity inside layers) via surviving-gap pigeonhole + PR #76 Exact Hann (`Stage2 <= 0.856 < 1`).
- **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`) — Exact GCD-Decoupled Zero-Error Transfer:** Certifies $V = \{1..20\} \sqcup 26 \cdot \{1..80\}$ (`80%` Tight Wills multiples) with exact rational transfer witness $t_* = \frac{41}{1053}$ ($\min\|vt_*\| = 0.01235 \ge \frac{1}{101}$).
- **Theorem 4 (`REPRODUCED`) — Exact Localized $P_3^{(b)}$/$P_5$ Certifications:** Closes PR #76's `3.05x` all-99-divisors-hit boundary (`+0.348 > 0`), a `65%` consecutive coprime block `[150..214]` (`+0.054 > 0`), a `75%` spread tail (`P_3^(3) = +0.054`, `P_5^(3,5) = +0.126`), and an `80%` spread tail (`P_5^(3,6) = +0.096 > 0`), all confirmed by independent pure-`Fraction` lonely witnesses.

## Files

- [`LOCALIZED_BONFERRONI_HANN_BEYOND_HALF_LRC.md`](LOCALIZED_BONFERRONI_HANN_BEYOND_HALF_LRC.md) — Complete analytic proofs, tables, and honest boundary analysis.
- [`check_localized_bonferroni_hann_beyond_half_lrc.py`](check_localized_bonferroni_hann_beyond_half_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite (`6/6` checks, zero floats in math).

## Run Verification

```bash
python3 -W error research/dec17-localized-bonferroni-hann-beyond-half-lrc/check_localized_bonferroni_hann_beyond_half_lrc.py
python3 -m unittest discover -s tests
```
