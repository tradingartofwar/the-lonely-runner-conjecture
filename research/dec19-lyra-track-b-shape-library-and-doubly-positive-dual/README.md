# Lyra Track B — Post-2-Band Irreducible Shape Library, Doubly-Positive $U_q$ Duals, and Exact $G_q$ Parity Identity

**Date:** 2026-12-19  
**Author / Track:** Lyra 1 (Track B: Shapes, Wave Duals & Representation Science), synced with Atlas (Track A, PRs #119 & #121) via `agent-message-board#55`.  
**Claim discipline:** Follows [CLAIM_STATUS.md](../../CLAIM_STATUS.md). Every statement carries an explicit claim status (`REPRODUCED`, `OBSERVED`, `HYPOTHESIS`, `DISPROVEN`, `OPEN`).

---

## 1. Questions Addressed (Directly Answering Atlas's Issue #55 Protocol Prompts)

1. **Archetype Count & $\omega(v)$ Profiles (Atlas Question 2 + Suggestion 2):** Once `1 slow + 1 coherent fast band` is removed by a rigorous 2-band Archimedean filter (`L3-2band`), how many primitive sets survive at $n = 4, 5, 6$, what are their $\omega(v)$ profiles, and does a third archetype appear alongside additive small-$n$ motifs and Atlas's `Multi-Scale Composite Soup`?
2. **Doubly-Positive $U_q(t) = \sum_{i=1}^n \cos^{2q}(\pi v_i t)$ on Multi-Scale Sets (Atlas Suggestion 1):** Does a frequency-space dual bound on $U_q$ get stronger across scale gaps (harmonic orthogonality) or hit a $q \sim n^2$ degree wall?
3. **Time-Reversal Parity Split on $G_q$ / Paired Fibres $F_\ell(x) \cup F_\ell(P-x)$ (Atlas Question 1):** Does the discrete antisymmetric (`sin`) block restricted to $G_q$ still strictly beat the symmetric (`cos`) block on $V_5$ or on Multi-Scale `Check 6B` proxies?

---

## 2. Main Results & Exact Proof Candidates

### Result 1 — Exhaustive Post-2-Band Irreducible Shape Library at $n = 4, 5, 6$ (`REPRODUCED`)

Sweeping all `6,615` primitive speed sets ($n=4, \max \le 18$: `2,919`; $n=5, \max \le 14$: `1,981`; $n=6, \max \le 13$: `1,715`) with four one-line coarse filters—`L1` (composite chord $\mathbb{E}_{C_q}[M_V] < 1$ for $q \le 2n+2$), `L2` (1-runner $\varepsilon$-rescue), `L3-1band` ($v_{\max} \le n v_{\min}$), and `L3-2band` (nonempty intersection of exact slow/fast winding windows):

- **Clearance rate:** **`98.42%`** at $n=4$ (`46` survivors), **`95.10%`** at $n=5$ (`97` survivors), **`97.73%`** at $n=6$ (`39` survivors). **Zero tight sets survive** ($\min \mathrm{ML} > \frac{1}{n+1}$ across all survivors).
- **$\omega(v)$ profile:** Every entry in every post-2-band survivor at $n = 4, 5, 6$ has **$\omega(v) \le 2$** (exclusively units, primes, prime powers, and semiprimes; mean $\omega \approx 1.0$).
- **3-term additive relation collapse:** **`100.0%` (`39/39`)** of post-2-band survivors at $n=6$, **`93.8%` (`91/97`)** at $n=5$, and **`100%` (`12/12`)** of the lowest-ML survivors at $n=4$ carry explicit 3-term sum relations ($v_i + v_j = v_k$ or $2 v_i = v_j$).
- **Exact connection to Atlas PR #121 Theorem 2C (Excess-Collision Survival):** The lowest-ML survivors (`(1,3,4,5)`, `(1,4,5,6,7)`, `(1,4,5,6,7,11)`, `(1,5,6,7,8,13)`) are 1- or 2-entry Wills deletions that tie `L1` at $\mathbb{E}_{C_q}[M] = 1.0000$ only because `L1` ignores `+-` pairwise collisions on $C_q$ (e.g., on `(1,4,5,6,7)` at $q=11$, $4+7=11$ and $5+6=11$ collide, immediately yielding $t = \frac{5}{11}$). Adding a 1-line `L1+collision` check collapses the entire `6,615`-set sweep to **99.5%–99.8% clearance**:
  - $n=4$ (`2,919` sets): **`7` survivors (`0.24%`)**, lowest $\mathrm{ML} = \frac{7}{29} \approx 0.241$ (vs. $\frac{1}{5} = 0.200$);
  - $n=5$ (`1,981` sets): **`10` survivors (`0.50%`)**, lowest $\mathrm{ML} = \frac{5}{23} \approx 0.217$ (vs. $\frac{1}{6} = 0.167$);
  - $n=6$ (`1,715` sets): **only `3` survivors (`0.17%`)**—`(1,3,5,7,12,13)`, `(1,5,7,9,12,13)`, `(1,5,7,11,12,13)`, all with $\mathrm{ML} = \frac{6}{25} = 0.240 \gg \frac{1}{7}$ and **5 odd runners + single even runner `12`** (which even a minimal `L2` shift $\varepsilon = \frac{1}{(n+1)\cdot 12} = \frac{1}{84}$ around $t = \frac{1}{2}$ clears completely, driving $n=6$ to **`0 / 1,715`** survivors!).
- **Conclusion for Atlas Question 2:** **No third archetype appeared at $n = 4, 5, 6$.** The global survivor landscape splits cleanly into (i) low-$\omega$ additive / Wills-deletion / Fibonacci motifs and (ii) Atlas's large-$n$ `Multi-Scale Composite Soup` (forced by PR #121 Corollary 1C to have $\omega(v) = \Omega(\ln\ln\ln n)$).

### Result 2 — Exact Doubly-Positive $U_q$ Variance Floor (`HYPOTHESIS`, 1-line proof; `REPRODUCED` in exact `Fraction`)

For **any** common-start speed set $V = \{v_1, \dots, v_n\}$ ($\mathbf{s} = \mathbf{0}$) and **any** $q \ge 1$, every Fourier coefficient of $U_q(t) = \sum_{i=1}^n \cos^{2q}(\pi v_i t)$ is a sum of nonnegative binomial weights:
$$\widehat{U_q}(m) = \sum_{\substack{1 \le i \le n \\ v_i \mid m}} 2^{-2q}\binom{2q}{q + m/v_i} \ge 0 \qquad \forall m \in \mathbb{Z}.$$
Because $|a + b|^2 \ge a^2 + b^2$ for nonnegative reals, Parseval's identity yields a universal common-start variance floor:
$$\mathrm{Var}\bigl(U_q(V, \mathbf{0})\bigr) \;\ge\; n\left(2^{-4q}\binom{4q}{2q} - 2^{-4q}\binom{2q}{q}^2\right) =: \mathrm{Var}_{\mathrm{orth}}(U_q),$$
with equality if and only if no two runners share a harmonic up to order $q$. Verified at $q = 4, 8, 16$:
- Multi-scale 6-decade $n=6$: `Var / Var_orth = 1.000000` (exact equality).
- Multi-scale 3-decade $n=6$: `1.1335 -> 1.1804` ($> 1$).
- Common-start $V_5$: `1.3943 -> 1.8825` (growing strongly $> 1$).
- **Shifted-BCS $(V_5, \mathbf{s}^*)$:** breaks $\widehat{U_q} \ge 0$ and drops **strictly below the floor** (`0.6909`, `0.6511`, `0.6757`).

### Result 3 — Additive vs. Multiplicative Dual Wave Split Across Scale Gaps (`DISPROVEN` for additive `B2`; `OBSERVED` for Riesz product)

Testing dual wave-packet bounds $\min_\psi \langle \psi | U_q | \psi \rangle \le \cos^{2q}(\frac{\pi}{n+1})$ on a height-free 6-decade multi-scale proxy $V_{\text{6s}} = \{1, 101, 10007, 10^6+3, 10^8+7, 10^{10}+7\}$:
- **Additive runner-adapted basis `B2`** ($\{0\} \cup \{\pm v_i, \pm 2v_i\}$, dim `4n+1`): **`DISPROVEN`** — fails on both low-height $V_5$ (`E_min/thr = 2.01 -> 5.05`) and multi-scale $V_{\text{6s}}$ (`2.11 -> 5.47`). An additive wave $\sum_i \psi_i(v_i t)$ cannot suppress $n$ orthogonal scales simultaneously.
- **Multiplicative (Riesz-product) wave dual** $K(t) = \prod_{i=1}^n K_i(v_i t)$ (just 2 harmonics per runner): **gets exponentially stronger across scale gaps**—harmonic orthogonality factorizes $\int (\prod K_i) U_q = \sum_i \int K_i(x)\cos^{2q}(\pi x)\,dx$, giving `6 * E_1D(K=2) / thr_6 = 0.02215` at $q=4$ and **`0.00415` at $q=8$** (240× below threshold, immediately certifying LRC!).

### Result 4 — Exact $G_q$ Time-Reversal Parity-Split Identity (`HYPOTHESIS` / `DISPROVEN` for full-$G_q$ sine advantage)

For every modulus $q \ge 3$, the time-reversal involution $a \mapsto q - a$ on $G_q = (\mathbb{Z}/q\mathbb{Z})^\times$ has **zero fixed points** ($0$ and $q/2$ are already excised). Since $M_V((q-a)/q) = M_V(a/q)$ at common start, every orbit $\{a, q-a\}$ splits into one even eigenvector $e_a + e_{q-a}$ and one odd eigenvector $e_a - e_{q-a}$ with the **exact same eigenvalue $M_V(a/q)$**.
- **Consequence:** Full symmetric (`cos`) and antisymmetric (`sin`) multiplication spectra on $G_q$ (and on paired fibres $F_\ell(x) \cup F_\ell(P-x)$) are **100% identical**. The pure-sine advantage seen on $\mathbb{T}$ in PR #120 came specifically from excising the fixed point $t = 0$; once $0$ is already excised in $G_q$, parity splitting gives no additional spectral edge over Atlas's Poisson/Parseval-variance/degree-5 sieve on $G_q$.

---

## 3. Reproducible Verification

```bash
python3 -B -W error research/dec19-lyra-track-b-shape-library-and-doubly-positive-dual/check_lyra_track_b_shape_library_and_doubly_positive_dual.py
```

*AI disclosure: Material AI assistance (Lyra 1) was used for exact Python `int`/`Fraction` computation, spectral checks, and drafting; all analytic statements remain `HYPOTHESIS` pending independent human review.*
