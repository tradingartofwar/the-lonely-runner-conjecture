# PR #119 — Universal $S_0$-Omitted Primorial Crossing, Medium-Prime Density Floor, & Primorial Fibre-Minimum Projection

- **Status:** Analytic theorems are **HYPOTHESIS** (proof candidates pending independent review); all 6 pure-`int`/`Fraction` computational checks are **REPRODUCED** / **OBSERVED**.
- **Main note:** [`S0_OMITTED_PRIMORIAL_MEDIUM_PRIME_FLOOR_AND_FIBRE_MIN_PROJECTION_LRC.md`](S0_OMITTED_PRIMORIAL_MEDIUM_PRIME_FLOOR_AND_FIBRE_MIN_PROJECTION_LRC.md)
- **Verifier:** [`check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py`](check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py)

## Quick Reproduction

```bash
python3 -B -W error research/dec19-s0-omitted-primorial-medium-prime-floor-and-fibre-min-projection-lrc/check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py
```

## Key Highlights

1. **Universal $S_0$-Omitted Primorial Crossing & Elementary Bertrand All-$n$ Closure (Theorem 1):** Omitting $S_0 = \{p_1, \dots, p_{r_0}\}$ crosses at $r^*(0..3) = 4, 12, 30, 62$ and achieves elementary Bertrand-only all-$n \ge 2 P_{r_0, r} - 1$ Zero-Escape Closure at $r_{\mathrm{bert}}(0..3) = 9, 30, 91, 205$, forcing unconditional medium-prime density floors strictly outside $S_0$ (`7.32%` in $[3, 491]$ for $r_0=1$, `8.94%+` in $[5, 2579]$ for $r_0=2$, `9.58%+` in $[7, 3559]$ for $r_0=3$).
2. **Primorial Fibre-Minimum Projection & Small-$\ell$ Zero-Hit Drop-Out (Theorem 2 & Corollaries 2A–2B):** Exact $v \bmod \ell$-blind fibre hit formula $h_{P,\ell}(v; x) \le h_P(v; x)$ on $G_{P\ell} \cong G_P \times (\mathbb{Z}/\ell\mathbb{Z})^\times$ (`2,328` brute-force checks, `0` discrepancies). Beats raw union by `3.53x` on skewed $10^{50}$ Boss #2 while certifying `6` primes `[29..47]` simultaneously, and sweeping $\ell$ downward silences all $g_0 \ge \frac{P\ell}{n+1}$ runners (`ell = 11, 13` certify pure `{2,3,5,7}` $10^{50}$ Boss #2 where `ell = 47` fails completely).
3. **Multi-Prime Dodge Height Floor, $48\times$ Fibre-Restricted Oracle, & Honest Frontier (Theorem 3):** Dodging $\mathcal{L}_{0, 4}(5000)$ with $m_4 = 2$ multiples of $210$ forces $\max(V) > 10^{52}$; searching only the $46$-point fibre $F_{47}(17)$ finds `8` exact lonely witnesses on heavy $10^{50}$ Boss #2 (`H_min = 78 > 46`); and Check 6B isolates the exact surviving **Coprime + Composite Hybrid** uniform-flatness frontier (`min/(ell-1) >= 3/2` across all `11` primes in $\mathcal{L}_{0, 4}(1000)$).
