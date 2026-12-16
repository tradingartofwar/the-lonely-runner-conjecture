# Finite Euler–Dedekind $q$-Pochhammer Measures $d\varpi_Q$, Divisor-Scaled Rational Annihilation, Fixed-Degree Dispersion Orthogonality, and Unpartitioned Full LRC Up to $N = 101$ Runners

**Date:** 2026-12-16  
**Branch:** `research/dec16-euler-qpochhammer-measure-and-large-n-lrc`  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) target $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t; \delta) = 0\}$.

---

## Claim Status Summary

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| **Theorem 1** (Euler–Dedekind $q$-Pochhammer Measure $d\varpi_Q$: Exact Pentagonal Parseval Norm $Z_Q$ & Divisor-Scaled Vanishing Order $2\lfloor Q/q \rfloor$) | `HYPOTHESIS` (unreviewed analytic proof; exact pentagonal coefficients, tiny norms $Z_4..Z_{10}$, and $N=101$ spike bounds $\le 3.79\times 10^{-48}$ `REPRODUCED` in Check 1) | Holds for all $Q \ge 1$ and all $V \subset \mathbb{Z}_{>0}$. Eliminates PR #66's $q_*=60$ small-$t$ overshoot completely (verified across $Q=5..10$ in Check 4). |
| **Theorem 2** (Fixed-Degree $D_Q = \frac{Q(Q+1)}{2}$ Dispersion Orthogonality & $4\times$ Syzygy-Tolerant Block-Bonferroni Corollary) | `HYPOTHESIS` (unreviewed analytic proof; concrete $N=201$ 4-species cocktail starting at $u_1 = 29 > D_7 = 28$ `REPRODUCED` in Check 2) | Fixed degree $D_7 = 28$ (independent of $V$ and $n$) gives 100% 5-body orthogonality for any band-separated Block-Bonferroni family starting above $28$, with $3.0\times$ smaller tail error at $b = 8$. |
| **Theorem 3** (Pure-Integer Certifications of 13 Unpartitioned Speed Families up to $N = 101$ Runners Under Fixed $d\varpi_7$ / $d\varpi_{10}$) | `REPRODUCED` (zero-float-trust exact integer summation-by-parts in Check 3; independent rational witnesses in Check 5) | **One** fixed $V$-independent degree-28 measure $d\varpi_7 + P_5^{(8)}$ certifies 12 unpartitioned families up to $N = 101$ (`Primes(100)`, `Rand n=100`, `AP n=100`, `2D-GAP 10x10`, `3D-GAP 4x4x4`, `Primes(60)`, `4D-GAP`, `10 AP+10 Wills`, `Tangled`, `Doubling`, and **`Almost-Wills {1..29, 31}`** closing PR #66's boundary!), plus **`Almost-Wills {1..39, 41}`** ($n=40$) under $d\varpi_{10}$. |
| **Honest Boundaries & Open Questions** | `REPRODUCED` (Check 6) / `OPEN QUESTION` | Preserves tight `Wills {1..15}` (`-0.000006`) and `{1..20}` (`-0.000144`), high-$n$ `Almost-Wills {1..49, 51}` ($n=50$ at $Q=10$), and `Rand n=100` large-$Q$ trade-off ($Q=10 < 0$, passing $Q=7, 8$). Choosing $Q(V)$ analytically for arbitrary non-tight $V$ remains open. |

---

## 1. Motivation: Matching the Exact $1/q$ Collision Multiplicity Spectrum Without Small-$t$ Overshoot

In PR #66 (`research/dec16-bonferroni-gram-and-cyclotomic-self-muting-lrc`), the 3-cosine cyclotomic measure $d\nu_{12}(t) = \frac{16}{5}\sin^6(12\pi t)\,dt$ (degree $36$) certified 12 unpartitioned families ($n \le 36$), but exposed two structural constraints:
1. $d\nu_{12}$ misses prime denominators $q = 5, 7$ (so at $n = 60..100$, the $t = \frac{1}{5}$ collision cluster can inject a large negative spike).
2. Raising $q_*$ from $12$ to $60$ (to include $q = 5$) multiplied the small-$t$ density by $(60/12)^6 = 15{,}625\times$, causing $d\nu_{60}$ to blow up on `10 AP(210)+10 Wills` (`-1.101`).

Both issues dissolve simultaneously when we replace $\sin^6(\pi q_* t)$ by the **Finite Euler–Dedekind $q$-Pochhammer Product**:
$$\eta_Q(t) := \prod_{q=1}^Q \big(1 - e^{2\pi i q t}\big), \qquad d\varpi_Q(t) := \frac{1}{Z_Q}\big|\eta_Q(t)\big|^2\,dt = \frac{4^Q}{Z_Q}\prod_{q=1}^Q \sin^2(\pi q t)\,dt.$$

---

## 2. Theorem 1: Euler Pentagonal Parseval Norms and Exact Divisor-Scaled Rational Annihilation (`HYPOTHESIS` + `REPRODUCED`)

Write $\eta_Q(z) := \prod_{q=1}^Q (1 - z^q) = \sum_{m=0}^{D_Q} a_Q(m)\, z^m$, where $D_Q := \frac{Q(Q+1)}{2}$.

### Theorem 1 (Exact Pentagonal Structure, Divisor-Scaled Vanishing, and Zero Small-$t$ Overshoot)
For every integer $Q \ge 1$:
1. **Exact Combinatorial Parseval Norm (No Exponential Blowup):** Each coefficient $a_Q(m) = p_{\mathrm{even}}(m; \le Q) - p_{\mathrm{odd}}(m; \le Q)$ counts the excess of even-length over odd-length distinct partitions of $m$ into parts $\le Q$. By Euler's Pentagonal Number Theorem, for every $0 \le m \le Q$, $a_Q(m) = (-1)^k$ if $m = \frac{k(3k-1)}{2}$ ($k \in \mathbb{Z}$) and $0$ otherwise. By Parseval's identity,
   $$Z_Q := \int_{\mathbb{T}} \big|\eta_Q(t)\big|^2\,dt = \sum_{m=0}^{D_Q} a_Q(m)^2 \in \mathbb{Z}_{>0},$$
   yielding tiny exact norms $Z_4 = 10, Z_5 = 12, Z_6 = 20, Z_7 = 24, Z_8 = 34, Z_{10} = 64$ (compared to $4^Q = 16{,}384$ at $Q = 7$ and $1{,}048{,}576$ at $Q = 10$!).
2. **Divisor-Scaled Rational Vanishing Order $2\lfloor Q/q \rfloor$:** At every reduced fraction $t_0 = \frac{a}{q} \in \mathbb{T}$ with $1 \le q \le Q$, the factors $1 - e^{2\pi i m t}$ vanishing at $t_0$ are precisely $m \in \{q, 2q, \dots, \lfloor Q/q \rfloor q\}$. Thus $|\eta_Q(t)|^2$ vanishes at $t_0 = a/q$ to **exact order $2\lfloor Q/q \rfloor$**, matching the $O(n/q)$ runner-collision multiplicity at $t = a/q$!
3. **Quantitative Spike-Annihilation Inequality:** For every $1 \le q \le Q$, every $t_0 = a/q$, and every half-width $h > 0$, writing $r_q := \lfloor Q/q \rfloor$:
   $$\varpi_Q\big([t_0 - h, t_0 + h]\big) \le \frac{2 \cdot 4^{Q - r_q}}{(2 r_q + 1)\,Z_Q}\left(\prod_{j=1}^{r_q} 2\pi j q\right)^2 h^{2 r_q + 1}.$$
   In particular, at $t_0 = 0$ ($r_1 = Q$), $\varpi_Q([-h, h]) \le \frac{2}{(2Q+1)Z_Q}((2\pi)^Q Q!)^2 h^{2Q+1}$ **shrinks monotonically** with $Q$ whenever $2\pi Q h < 1$, completely eliminating small-$t$ overshoot!

*Proof.* (1) Expanding $\prod_{q=1}^Q (1 - z^q)$ directly yields distinct-partition signed counts, which agree identically with $\prod_{q=1}^\infty (1 - z^q)$ through degree $Q$; Parseval on $\mathbb{T}$ gives $Z_Q = \sum a_Q(m)^2$. (2) & (3) For $t = t_0 + u$ with $|u| \le h$, the $r_q$ multiples $m = j q$ satisfy $|1 - e^{2\pi i j q(t_0 + u)}| = 2|\sin(\pi j q u)| \le 2\pi j q |u|$, while each of the remaining $Q - r_q$ factors satisfies $|1 - e^{2\pi i m t}|^2 \le 4$. Integrating $|u|^{2 r_q}$ over $[-h, h]$ yields (3). $\square$

In Check 1 (`REPRODUCED`), on `Primes (100)` ($N = 101$, $\max V = 541$, $h = \frac{1}{101 \cdot 541}$), $d\varpi_7$ slashes the origin spike (order $14$) to **`<= 3.79e-48`** and the half-turn spike (order $6$) to **`<= 1.51e-19`**! In Check 4 (`REPRODUCED`), on `10 AP(210)+10 Wills`, $\mathbb{E}_{\varpi_Q}[P_5^{(8)}]$ stays strictly positive across $Q = 5, 6, 7, 8, 10$ and **climbs to `+0.2129`** at $Q = 10$!

---

## 3. Theorem 2: Fixed-Degree Dispersion Orthogonality & $4\times$ Syzygy-Tolerant Block-Bonferroni Corollary (`HYPOTHESIS` + `REPRODUCED`)

Because $d\varpi_Q(t) = 1 + 2\sum_{k=1}^{D_Q} \frac{P_Q(k)}{Z_Q}\cos(2\pi k t)$ has **fixed, $V$-independent degree** $D_Q = \frac{Q(Q+1)}{2}$ ($= 28$ for $Q = 7$):

### Theorem 2 (Fixed-Degree Orthogonality & Reduced Degree-5 Tail Error)
Let $V = \bigsqcup_{a=1}^q u_a \cdot S_a$ be any Block-Bonferroni family with $p_a \le \frac{1}{2}$, $\Lambda = \sum_{a=1}^q p_a \le 2$, $u_1 > D_Q$, and $u_{a+1} > H_R \sum_{i \le a} u_i + D_Q$. Then for every $b \in \{5, 6, 7, 8\}$, every nonzero 5-body harmonic of the Cubic $B$-Spline majorant lies strictly outside $[-D_Q, D_Q]$, giving
$$\mathbb{E}_{\varpi_Q}\!\Big[P_5^{(b)}\big(M_V(\cdot; \delta_0)\big)\Big] \ge L_{1/2}^{(b)}(\Lambda) - \sum_{d=1}^{\min(5, q)} \gamma_d^{(b)}\,\eta\,d\binom{q}{d}(1 + \eta)^{d-1},$$
where $\gamma_1^{(b)} = \gamma_2^{(b)} = \gamma_3^{(b)} = 1$, $\gamma_4^{(b)} = \frac{8(b-2)}{b^2}$, and $\gamma_5^{(b)} = \frac{20}{b^2}$ ($\frac{5}{9}$ at $b=6$, $\frac{5}{16}$ at $b=8$).

*Proof.* Identical to PR #62 Theorem 2B with $K_{\mathcal{P}}$ replaced by $D_Q$ and $\Psi_5$ replaced by PR #65 Theorem 1 & 2's $P_5^{(b)}$ ($L_{1/2}^{(b)}$ on $[0, \frac{1}{2}]^q$), weighting each $d$-body tail term by $\gamma_d^{(b)}$. $\square$

In Check 2 (`REPRODUCED`), on an explicit $N = 201$ 4-species Block-Bonferroni cocktail starting at $u_1 = 29 > D_7 = 28$:
- $b = 6$: $L_{1/2}^{(6)} = 0.11892$, $E_{\mathrm{tail}}^{(6)} = 7.34 \times 10^{-5}$ (vs. classical $1.29 \times 10^{-4}$), net $\ge \mathbf{+0.11884 > 0}$.
- $b = 8$: $L_{1/2}^{(8)} = 0.11816$, $E_{\mathrm{tail}}^{(8)} = 4.27 \times 10^{-5}$ (**$3.0\times$ smaller** than classical!), net $\ge \mathbf{+0.11812 > 0}$.

---

## 4. Theorem 3: Pure-Integer Certifications Across 13 Unpartitioned Speed Families Up to $N = 101$ Runners (`REPRODUCED`)

Certified strictly in pure Python `int` and `fractions.Fraction` interval arithmetic (`python3 -W error`, zero floating-point trust anywhere in the script! Checks 3 & 5):

| Unpartitioned Speed Family $V$ | $N = n + 1$ | Fixed Measure | **Certified $\mathbb{E}_{\varpi_Q}[P_5^{(8)}(M_V)]$ (Pure `int`/`Fraction`)** | Independent Witness $t_*$ |
| --- | --- | --- | --- | --- |
| `10 AP(210)+10 Wills` | $21$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.073328, +0.073329]} > 0$ | $15/32$ ($\min = 1/16$) |
| `Tangled 3-layer [10..60]` | $21$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.085876, +0.085877]} > 0$ | $1/31$ ($\min = 2/31$) |
| `Doubling 8 wide pairs` | $17$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.146330, +0.146331]} > 0$ | $2/19$ ($\min = 2/19$) |
| `4D-GAP 3x3x2x2` | $37$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.073087, +0.073097]} > 0$ | $1/39$ ($\min = 5/39$) |
| `Almost-Wills {1..19, 21}` | $21$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.001820, +0.001820]} > 0$ | $22/63$ ($\min = 1/21$) |
| **`Almost-Wills {1..29, 31}`** | $31$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.001207, +0.001209]} > 0$ | $94/217$ ($\min = 1/31$) |
| **`3D-GAP 4x4x4`** | $65$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.093842, +0.093979]} > 0$ | $29/66$ ($\min = 1/33$) |
| **`Primes (60)`** | $61$ | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.093946, +0.094025]} > 0$ | $1/77$ ($\min = 2/77$) |
| **`Primes (100)`** ($\max V = 541$) | **$101$** | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.080536, +0.081668]} > 0$ | $5/119$ ($\min = 2/119$) |
| **`Rand n=100 [100..600]`** | **$101$** | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.038254, +0.039867]} > 0$ | $25/106$ ($\min = 1/53$) |
| **`AP n=100 {100..199}`** | **$101$** | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.007210, +0.008819]} > 0$ | $1/201$ ($\min = 2/201$) |
| **`2D-GAP 10x10`** | **$101$** | $d\varpi_7$ (deg $28$) | $\mathbf{[+0.009657, +0.011274]} > 0$ | $2/105$ ($\min = 2/105$) |
| **`Almost-Wills {1..39, 41}`** | $41$ | $d\varpi_{10}$ (deg $55$) | $\mathbf{[+0.002395, +0.002414]} > 0$ | $40/123$ ($\min = 1/41$) |

Notably, `Almost-Wills {1..29, 31}` closes PR #66's Check 6B boundary under the exact same fixed degree-28 measure $d\varpi_7$, and `Primes (100)` ($N = 101$) certifies at **`+0.0805`** — almost the full theoretical $\operatorname{Poisson}(2)$ maximum $\frac{1}{12} = 0.0833$!

---

## 5. Honest Boundaries, Preserved Limitations, and Open Questions

1. **Tight Zero-Measure Boundary (`REPRODUCED`, Check 6A):** Tight `Wills {1..15}` sits at `[-0.000006, -0.000006] < 0` and tight `Wills {1..20}` at `[-0.000144, -0.000144] < 0` under $d\varpi_7$, respecting $g_V = 0$ to within $6 \times 10^{-6}$.
2. **High-$n$ Almost-Wills Scaling Boundary (`REPRODUCED`, Check 6B):** `Almost-Wills {1..49, 51}` ($n = 50$) stays negative under $d\varpi_{10}$ (`[-0.00710, -0.00703] < 0`), showing that resolving an Almost-Wills lonely pocket of width $O(n^{-2})$ requires $Q$ to grow slowly with $n$.
3. **Large-$Q$ Oscillation Boundary (`REPRODUCED`, Check 6C):** On `Rand n=100 [100..600]`, $d\varpi_7$ (`+0.039`) and $d\varpi_8$ (`+0.023`) pass, while $d\varpi_{10}$ turns negative (`-0.027`), showing a quantitative upper limit on $Q$ relative to $\min V$ / density.
4. **Open Question (`OPEN QUESTION`):** Can one prove an unconditional all-$V$ analytic theorem choosing $Q = Q(V)$ (or combining $d\varpi_Q$ with PR #66's Bonferroni-Gram matrix $\mathbf{B}_{\mathcal{F}}^{(8)}$) so that $\mathbb{E}_{\varpi_Q}[P_5^{(8)}(M_V)] > 0$ holds for every non-tight $V$ via explicit additive/divisibility energy bounds?

---

## 6. Reproducibility

```bash
python3 -W error research/dec16-euler-qpochhammer-measure-and-large-n-lrc/check_euler_qpochhammer_large_n_lrc.py
```

All 6 checks execute in $\approx 42\text{s}$ in pure Python standard library (`int`, `fractions.Fraction`) with zero external dependencies and zero floating-point trust.
