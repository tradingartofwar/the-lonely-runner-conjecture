# BBMST Sequential Distortion, Unaligned Tent Scale-Decoupling, and the Poliakova Shift-Invariance Diagnostic for the Lonely Runner Conjecture

This directory adapts the **Distortion Method** of Balister, Bollobás, Morris, Sahasrabudhe, and Tiba (*Annals of Mathematics*, 2022) to the Lonely Runner Conjecture, eliminating signed high-degree Bonferroni polynomials ($P_{2d+1}^{\mathrm{skip}}$ and their $-10^{17}$ exterior blowup in PR #84) in favor of a **sequentially distorted nonnegative probability measure** $\mathbb{P}_0 \to \mathbb{P}_1 \to \dots \to \mathbb{P}_{T-1}$ paired with **degree-1 Markov + Cauchy–Schwarz survival**, **unaligned $1/v^2$ tent scale-decoupling**, and **Poliakova's Shift-Invariance Barrier** (`arXiv:2609.23952`, Sep 2026) as a formal diagnostic.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` Pure-`int`/`Fraction` Checks)

1. **Theorem 1 (Exact BBMST Inductive Binary-Scaling $L^2$ Identity & Degree-1 Survival):**
   - For any nested partitions $\mathcal{F}_0 \prec \dots \prec \mathcal{F}_{T-1}$ and BBMST saturation caps $\tau_j \in (0, 1)$, the distorted density $X_j(t) = c_j(I)\,\mathbf{1}_{G_{\le j}}(t)$ stays two-valued on every cell $I$, has exact normalization $Z_j = 1 - \varepsilon_j > 0$ whenever $\mathbb{P}_{j-1}(B^{(j)}) < \tau_j$, obeys the exact one-step $L^2$ recurrence
     $$\|X_j\|_{L^2(\mu)}^2 = \frac{1}{(1 - \varepsilon_j)^2} \sum_{I \in \mathcal{H}_j} \frac{1}{1 - \alpha_j(I)} \int_I X_{j-1}^2\,d\mu \le \frac{1}{(1 - \varepsilon_j)^2 (1 - \tau_j)} \|X_{j-1}\|_{L^2(\mu)}^2,$$
     and certifies $g(V; \delta) \ge (1 - \mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}])^2 / \|X_{T-1}\|_2^2 > 0$ using **degree-1 Markov only** (zero signed Bonferroni polynomials).
2. **Theorems 2A & 2B (Flat Total-Variation & Unaligned Tent $1/v^2$ Scale-Decoupling):**
   - Generalizes PR #74's phase-locked tent bound to **arbitrary unaligned intervals** $I = [a, b]$ of length $L$ and **arbitrary shifts** $s \in \mathbb{R}$ via the exact periodic potential range $\Phi_v \in [0, \frac{\delta(1-2\delta)}{4v^2}]$:
     $$\mathbb{E}_{\mathrm{unif}, I}[B_v^{(s)}] \le 2\delta + \frac{2\delta(1 - 2\delta)}{v L}, \qquad \mathbb{E}_{w_{\mathrm{tent}, I}}[B_v^{(s)}] \le 2\delta + \frac{2\delta(1 - 2\delta)}{(v L)^2}.$$
   - Filtering a BBMST surviving set to wide islands $|I_r| \ge L_{\min}$ ($\|X^{\mathrm{tent}}\|_2^2 = \frac{4}{3}\|X^{\mathrm{flat}}\|_2^2$) certifies **any** $m = 40$ fast speeds $\ge v_{\mathrm{cut}} = 2{,}712$ (tested up to $10^{50} + 15$, slashing PR #81's $O(n^3) \sim 10^6$ floor by **$370\times$**!).
3. **Theorem 3 (Common-Start Overlap-Harvesting Identity & Poliakova Litmus Test):**
   - Exact identity $\mathbb{E}_{\mathbb{P}_1}[M_{V_2}] = \frac{2|V_2|}{n+1} - \frac{\sum_{v \in V_2} \operatorname{Cov}(B_v, \mathbf{1}_{B^{(1)}})}{1 - \mu(B^{(1)})}$. Certified with an explicit sign flip from `+0.06215` (`E = 0.7998 < 1`, PASS at common start $s_i = 0$) to `-0.02840` (`E = 1.0221 > 1`, FAIL under half-period shifts).
4. **Theorem 4 (Zero-Discretization Continuous BBMST Proofs on 4 Diverse $n = 100$ Bosses):**
   - With **zero Bonferroni polynomials**, **zero Bohr lifting**, **zero subharmonic notches**, and **zero quadrature discretization**, our exact rational-interval BBMST engine certifies continuous positive lonely measure on ALL FOUR benchmarks simultaneously:
     - **4-Giant 12-Barrier Fortress:** `E = 0.85852 < 1`, `||X_2||_2^2 = 3.263`, `g(V) >= 0.00613 > 0`;
     - **Monster Spike `M = 88` (`0` subharmonic notches!):** `E = 0.94463 < 1`, `||X_2||_2^2 = 3.684`, `g(V) >= 0.00083 > 0`;
     - **First 100 Primes (all coprime!):** `E = 0.96157 < 1`, `||X_2||_2^2 = 4.600`, `g(V) >= 0.00032 > 0`;
     - **12-Barrier + AP `{13 + 37k}`:** `E = 0.89332 < 1`, `||X_2||_2^2 = 3.624`, `g(V) >= 0.00314 > 0`.
5. **Check 6 (Honest Boundary — Wills Measure-Zero Limit & Poliakova Shift-Invariance Barrier):**
   - Verifies that continuous BBMST honestly returns `E = 1.3136 > 1` on Wills `{1..100}` (where $g(\{1..100\}; \frac{1}{101}) = 0$, isolated `1/101`), while discrete $\Omega = \mathbb{Z}/101\mathbb{Z}$ immediately certifies `E = 0.0000` upon excising $t = 0$.

## Files

- `BBMST_SEQUENTIAL_DISTORTION_TENT_DECOUPLING_AND_POLIAKOVA_LRC.md` — full proofs (`HYPOTHESIS`), exact verified tables (`REPRODUCED`), literature context (`LITERATURE`), and honest open bridge (`OPEN QUESTION`).
- `check_bbmst_sequential_distortion_tent_decoupling_and_poliakova_lrc.py` — 100% pure `int`/`Fraction` zero-discretization exact-interval verifier (`6/6` checks, `52.47s`, zero float trust).

## Reproduce

```bash
python3 -W error research/dec18-bbmst-sequential-distortion-tent-decoupling-and-poliakova-lrc/check_bbmst_sequential_distortion_tent_decoupling_and_poliakova_lrc.py
python3 -m unittest discover -s tests
```
