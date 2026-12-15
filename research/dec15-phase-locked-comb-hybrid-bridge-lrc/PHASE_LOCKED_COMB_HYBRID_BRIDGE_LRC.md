# Phase-Locked Comb Dispersion & the Hybrid Structure–Dispersion Bridge at Full LRC (PR #57)

- **Date:** 2026-12-15
- **Branch:** `research/dec15-phase-locked-comb-hybrid-bridge-lrc`
- **Target:** Attacking **Open Bridge B** (PR #56, Section 7.2) by fusing **Pillar III** (structured $D$-GAP / dense-cluster peeling) and **Pillar IV** (zero-wing degree-5 dispersion + matroid-rank stratification) into a single unconditional full-LRC mechanism.
- **Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, leaving $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC threshold $\delta_0 = \frac{1}{n+1}$.

---

## Claim Status Summary (`CLAIM_STATUS.md`)

| Item | Status | Scope & Basis |
| :--- | :--- | :--- |
| Prior LRC baselines (Wills 1967, Cusick 1973, Barajas–Serra 2008, Tao 2018, Rosenfeld 2025, Trakulthongchai 2025) & PR #51–#56 internal core | `LITERATURE` / `HYPOTHESIS` | Snapshot `2026-12-15`; PR #51–#56 analytic derivations remain `HYPOTHESIS`. |
| **Theorem 1** (Phase-Locked Multi-Comb Rank-Stratified Degree-5 Dispersion Theorem: 1-comb $C = 38$, 2-comb $C = 58$, resonant base $m$-runner LRC shift) | `HYPOTHESIS` | Complete analytic proof with explicit rational constants; unreviewed pending independent audit or Lean 4 formalization. |
| **Theorem 2** (Unconditional Hybrid Full-LRC Infinite Families: Arbitrary Unstructured Cluster + Dispersed / 100% 4-Quadruplets at same base $M$ for all $n \ge 5$; Three-Regime Arbitrary-Step 1D-AP + Dispersed; Bézout $D$-GAP Phase-Locking) | `HYPOTHESIS` | Complete analytic proof using Theorem 1 + PR #54/#55 exact $\Phi_5(n, k) > \frac{1}{30}$. |
| **Theorem 3** (Quantitative Reduction of Open Bridge B: Multi-Core Extraction Dichotomy & Resonant-Remainder Boundary) | `HYPOTHESIS` | Structural reduction + honest failure boundary. |
| **Theorem 4** (6-Check Pure-`Fraction` Verification Suite: analytic constants, H1/H2 infinite families, 4 flagship hybrids up to $n = 100$, non-resonant & resonant $M_2 = 2 M_1$ double combs, `20/20` hybrid suite, honest mod-$M$ AP boundary + recovery) | `REPRODUCED` | Executed via `python3 -W error research/dec15-phase-locked-comb-hybrid-bridge-lrc/check_phase_locked_comb_hybrid_lrc.py` (`6/6` checks pass in `2.13s`, `0` floating-point trust). |
| Remaining iterative Balog–Szemerédi–Gowers / Freiman core-extraction bridge for general all-$V$ LRC | `OPEN QUESTION` | Strictly narrower than PR #56's Open Bridge B, but general all-$V$ LRC remains open. |

---

## 1. Motivation: Breaking the Pillar III vs. Pillar IV Deadlock on Hybrid Sets

In the 11-theorem synthesis (PR #56), two full-LRC engines stand on opposite sides of Open Bridge B:
- **Pillar III (PRs #49, #51–#53)** certifies structured speed sets (tight zero-measure sets, 1D-APs, and $D$-dimensional GAPs) via stripped contraction and latent-torus unwrapping, but fails as soon as a large unstructured/dispersed subset $V_{\mathrm{disp}}$ is mixed in ($\max M > 6$, no low-dimensional GAP).
- **Pillar IV (PRs #54–#55)** certifies dispersed and syzygy-tolerant speed sets (5-body non-resonant, flat-ratio $v_n/v_1 \to 1$, 100% 4-quadruplet, 100% 3-AP) via zero-wing degree-5 dispersion and matroid-rank stratification, but suffers catastrophic rank collapse ($\mathcal{L}_{\mathrm{rank}} \gg 1$) as soon as a coherent AP, $D$-GAP, or dense cluster $V_{\mathrm{core}}$ is mixed in.

On a **50% / 50% flat-ratio hybrid** such as
$$V \;=\; \{M + a : -15 \le a < 15\} \;\sqcup\; \{M + 2000 + b^2 : 1 \le b \le 30\} \qquad (n = 60,\; v_{60}/v_1 \approx 1.029),$$
or an **80% arbitrary unstructured dense cluster + 20% quadruplet-bearing dispersed set** ($n = 100$, $101$ total runners), **both Pillar III and Pillar IV fail completely on their own**.

**Core Discovery:** Rather than trying to force a single narrow safe window of length $O(1/M)$ (which is too short for same-scale $V_{\mathrm{disp}}$ to wrap around $\mathbb{T}$), we weight $\mathbb{T}$ by a **Phase-Locked Periodic Cubic $B$-Spline Comb**
$$\mu_M(t) \;:=\; W_I(t)\,\chi_w(M t)$$
on a macro-band $I$ where $V_{\mathrm{core}}$ is phase-locked around base speed $M$. This achieves three things simultaneously:
1. **Complete erasure of $V_{\mathrm{core}}$:** Every runner in $V_{\mathrm{core}}$ (even an **arbitrary unstructured dense cluster** covering 80%–99% of $V$, with zero AP/GAP hypothesis!) is strictly disjoint from $\operatorname{supp}(\mu_M)$.
2. **Exact closed-form comb $\ell^1$ Fourier norm:** By cubic $B$-spline Fourier positivity, the infinite comb sum satisfies $\sum_{\ell \in \mathbb{Z}} |\widehat{\chi}_w(\ell)| = \frac{8}{3w}$ **identically** (zero harmonic truncation required!).
3. **Seamless fusion with Pillar IV:** For any frequency $\xi$ separated from $M\mathbb{Z}$ by $\Delta$, $|\widehat{\mu}_M(\xi)| \le \frac{8}{3w} |\widehat{W}_I(\Delta)|$, allowing PR #54/#55's zero-wing degree-5 dispersion and matroid-rank stratification to run directly against $\mu_M$ on $V_{\mathrm{disp}}$ with a clean rational threshold $\Delta \ge 38 k^{5/4}/|I|$.

---

## 2. Theorem 1: Phase-Locked Multi-Comb Rank-Stratified Degree-5 Dispersion (`HYPOTHESIS`)

Let $W_I(t)$ denote the 4-fold boxcar (cubic $B$-spline) density supported on an open interval $I \subset \mathbb{T}$ normalized to $\int_I W_I(t)\,dt = 1$, satisfying $|\widehat{W}_I(\xi)| \le \frac{256}{\pi^4 (|I|\xi)^4} < \frac{8}{3(|I|\xi)^4}$ (via $\pi > \frac{157}{50} \implies \pi^4 > 96$). For any center $\theta \in \mathbb{T}$ and width $w \in (0, 1)$, let $\chi_{w, \theta}(u)$ denote the 1-periodic cubic $B$-spline supported on $[\theta - \frac{w}{2}, \theta + \frac{w}{2}] \subset \mathbb{T}$ normalized to $\int_{\mathbb{T}} \chi_{w, \theta}(u)\,du = 1$ (default $\theta = \frac{1}{2}$, written $\chi_w$).

### Lemma 1.1 (Exact Comb $\ell^1$ Norm & Off-Lattice Decay)
For every $w \in (0, 1)$, $\theta \in \mathbb{T}$, $M \in \mathbb{Z}_{>0}$, and $\xi \in \mathbb{Z}$:
1. $\widehat{\chi}_{w, \theta}(\ell) = e(-\ell \theta) \left(\frac{\sin(\pi \ell w / 4)}{\pi \ell w / 4}\right)^4$, hence $\sum_{\ell \in \mathbb{Z}} |\widehat{\chi}_{w, \theta}(\ell)| = \chi_{w, \theta}(\theta) = \frac{8}{3 w}$ **identically**.
2. For $m \ge 1$ bases $\mathbf{M} = (M_1, \dots, M_m) \in \mathbb{Z}_{>0}^m$, widths $\mathbf{w} = (w_1, \dots, w_m)$, centers $\boldsymbol{\theta}$, and $\mu_{\mathbf{M}}(t) := W_I(t)\prod_{s=1}^m \chi_{w_s, \theta_s}(M_s t)$:
   $$\widehat{\mu}_{\mathbf{M}}(\xi) \;=\; \sum_{\boldsymbol{\ell} \in \mathbb{Z}^m} \left(\prod_{s=1}^m \widehat{\chi}_{w_s, \theta_s}(\ell_s)\right) \widehat{W}_I(\xi - \boldsymbol{\ell} \cdot \mathbf{M}).$$
   Whenever $\mathrm{dist}(\xi, \Lambda_{\mathbf{M}}) := \min_{\boldsymbol{\ell} \in \mathbb{Z}^m} |\xi - \boldsymbol{\ell}\cdot\mathbf{M}| \ge \Delta > 0$ (where $\Lambda_{\mathbf{M}} = \sum_{s=1}^m \mathbb{Z} M_s$),
   $$\left|\widehat{\mu}_{\mathbf{M}}(\xi)\right| \;\le\; \left(\prod_{s=1}^m \frac{8}{3 w_s}\right) \frac{8}{3(|I|\Delta)^4}.$$

**Proof.**
(1) $\chi_{w, \theta}$ is the 4-fold periodic self-convolution of the boxcar of width $h = w/4$ translated to $\theta$; thus $e(\ell\theta)\widehat{\chi}_{w, \theta}(\ell) = \operatorname{sinc}^4(\pi \ell h) \ge 0$, so by Fourier inversion $\sum_{\ell \in \mathbb{Z}} |\widehat{\chi}_{w, \theta}(\ell)| = \sum_{\ell \in \mathbb{Z}} e(\ell\theta)\widehat{\chi}_{w, \theta}(\ell) = \chi_{w, \theta}(\theta) = \frac{2}{3h} = \frac{8}{3w}$.
(2) Convolution of Fourier series gives $\widehat{\mu}_{\mathbf{M}}(\xi)$, and every term satisfies $|\xi - \boldsymbol{\ell}\cdot\mathbf{M}| \ge \Delta \implies |\widehat{W}_I(\xi - \boldsymbol{\ell}\cdot\mathbf{M})| \le \frac{8}{3(|I|\Delta)^4}$; pulling this uniform bound outside the sum applies (1) coordinatewise. $\square$

### Theorem 1 (Phase-Locked Multi-Comb Rank-Stratified Dispersion Theorem)
Let $V = V_{\mathrm{slow}} \sqcup \bigsqcup_{s=1}^m V_{\mathrm{core}}^{(s)} \sqcup V_{\mathrm{disp}}$ with $|V| = n \ge 2$, $|V_{\mathrm{disp}}| = k \le n$, $\delta_0 = \frac{1}{n+1}$, and $H_n = \lceil 2272(n+1)^{4/3} \rceil$. Suppose $I \subset \mathbb{T}$ is an open interval disjoint from $B_{V_{\mathrm{slow}}}(\delta_0)$ such that for every $s \in \{1, \dots, m\}$, every $v \in V_{\mathrm{core}}^{(s)}$, and every $t \in I$:
$$\|(v - M_s) t\|_{\mathbb{T}} \;\le\; \|\theta_s\|_{\mathbb{T}} - \frac{w_s}{2} - \delta_0.$$
Then $\operatorname{supp}(\mu_{\mathbf{M}}) \subset I \cap G_{V_{\mathrm{slow}} \cup \bigcup_s V_{\mathrm{core}}^{(s)}}(\delta_0)$ identically. Moreover, defining $\mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,\Lambda_{\mathbf{M}}}(V_{\mathrm{disp}}; H_n, \Delta)$ as PR #55's matroid-rank penalty where an $r$-subset $S \subset V_{\mathrm{disp}}$ ($1 \le r \le 5$) is dependent iff $\mathrm{dist}(\sum_{j=1}^r h_j v_j, \Lambda_{\mathbf{M}}) < \Delta$ for some nonzero $\mathbf{h} \in [-H_n, H_n]^r$:

- **Part 1A (Single Comb, $m = 1$, $w = \frac{1}{2}$, $\theta = \frac{1}{2}$):** Whenever $M |I| \ge 10$ and $\Delta \ge \frac{38\,k^{5/4}}{|I|}$,
  $$\widehat{\mu}_M(0) \;\ge\; 1 - \frac{104}{90000} \;>\; 0.9988, \qquad \int_{\mathbb{T}} \mathbf{1}_{G_V(\delta_0)}(t)\,\mu_M(t)\,dt \;\ge\; \widehat{\mu}_M(0)\bigl(\Phi_5(n, k) - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M}\bigr) - 0.01407 \;>\; \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M}.$$
- **Part 1B (Non-Resonant Double Comb, $m = 2$, $w_1 = w_2 = \frac{1}{2}$, $\theta_1 = \theta_2 = \frac{1}{2}$):** Whenever $\min_{0 < \|\boldsymbol{\ell}\|_\infty \le 50} |\ell_1 M_1 + \ell_2 M_2| \ge \frac{16}{|I|}$ and $\Delta \ge \frac{58\,k^{5/4}}{|I|}$,
  $$\widehat{\mu}_{\mathbf{M}}(0) \;>\; 0.9964, \qquad \int_{\mathbb{T}} \mathbf{1}_{G_V(\delta_0)}(t)\,\mu_{\mathbf{M}}(t)\,dt \;>\; \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,\Lambda_{\mathbf{M}}}.$$
- **Part 1C (Resonant Multi-Base Reduction via Small-$m$ LRC):** If $m \le 7$ cluster bases $\{M_1, \dots, M_m\}$ are mutually resonant (for example $M_2 = 2 M_1$, where $\theta_1 = \theta_2 = \frac{1}{2}$ collides at $M_2 t \equiv 0$), the known $m$-runner Lonely Runner Theorem ($m \le 7$) provides a joint phase $t_*$ with $\|M_s t_*\|_{\mathbb{T}} \ge \frac{1}{m+1}$ for all $s = 1, \dots, m$. In particular, for $M_2 = 2 M_1$, the single $\frac{1}{3}$-shifted comb $\chi_{1/6, 1/3}(M_1 t)$ satisfies $\|M_1 t\|_{\mathbb{T}} \ge \frac{1}{4}$ and $\|2 M_1 t\|_{\mathbb{T}} \ge \frac{1}{6}$ simultaneously on every tooth, erasing both resonant clusters at once.

**Proof.**
Disjointness follows from the reverse triangle inequality: for $t \in \operatorname{supp}(\mu_{\mathbf{M}})$, $\|M_s t - \theta_s\|_{\mathbb{T}} \le \frac{w_s}{2} \implies \|M_s t\|_{\mathbb{T}} \ge \|\theta_s\|_{\mathbb{T}} - \frac{w_s}{2}$, so $\|v t\|_{\mathbb{T}} \ge \|M_s t\|_{\mathbb{T}} - \|(v - M_s) t\|_{\mathbb{T}} \ge \delta_0$ for every $v \in V_{\mathrm{core}}^{(s)}$. For the mass bound in 1A, $|\widehat{\mu}_M(0) - 1| \le (\frac{16}{3} - 1)\frac{8}{3(M|I|)^4} \le \frac{104}{90000}$. For 1B, splitting $\mathbb{Z}^2 \setminus \{0\}$ at $\|\boldsymbol{\ell}\|_\infty \le 50$ bounds the tail by $2 \cdot \frac{16}{3} \cdot \frac{128}{3} \cdot \frac{2}{3 \cdot 50^3} < 0.00243$ and the core by $(\frac{256}{9} - 1)\frac{8}{3 \cdot 16^4} < 0.00112$, giving $\widehat{\mu}_{\mathbf{M}}(0) > 0.9964$. Applying PR #54's spline-truncated $Q_5$ sandwich ($\eta = \varepsilon_{\mathrm{tr}} = \frac{1}{500}$, $A_U < 8$, symbolic $\Phi_5(n, k) > \frac{1}{30}$) and PR #55's indicator-domination rank stratification against $\mu_{\mathbf{M}}$ yields main term $\widehat{\mu}_{\mathbf{M}}(0)(\Phi_5(n, k) - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,\Lambda_{\mathbf{M}}})$ minus off-resonant Fourier error bounded by $(\prod \frac{8}{3w_s}) \cdot \frac{8}{3} \cdot \mathrm{coeff\_sum} \cdot k^5 / (|I|\Delta)^4$, where $\mathrm{coeff\_sum} = 8 + 160 + \frac{256}{3} + 1536 + \frac{4096}{15} = \frac{10312}{5}$. Exact rational arithmetic (Check 1) confirms both net margins exceed $\frac{1}{60}$ at $C = 38$ (1-comb) and $C = 58$ (2-comb). $\square$

---

## 3. Theorem 2: Unconditional Hybrid Full-LRC Infinite Families (`HYPOTHESIS`)

### Theorem 2A (Arbitrary Unstructured Dense Cluster + Dispersed / 100% 4-Quadruplets at Same Base $M$)
Fix any $n \ge 5$, any split $n = k_1 + k_2$ with $k_1 \ge 1$ and $k_2 \ge 1$, and any cluster diameter $R \ge 1$. Let $I := \left(-\frac{1/2 - 2\delta_0}{R},\; \frac{1/2 - 2\delta_0}{R}\right) \subset \mathbb{T}$ (length $|I| = \frac{1 - 4\delta_0}{R}$). Set $\Delta := \lceil 38 k_2^{5/4}/|I| \rceil$.
1. **Cluster + Dispersed (Construction H1, flat ratio $v_n/v_1 \to 1$):** Choose $b_j := \Delta (10 H_n + 1)^{j-1}$ ($1 \le j \le k_2$) and $M := 10 H_n b_{k_2} + \Delta + 1$. Let $V_{\mathrm{core}}$ be **any** $k_1$-element subset of $[M - R/2, M + R/2]$ (no AP or GAP structure required!), and $V_{\mathrm{disp}} := \{M + b_1, \dots, M + b_{k_2}\}$. Then $M|I| \ge 10$, every nonzero $\mathbf{h} \in [-H_n, H_n]^r$ ($1 \le r \le 5$) satisfies $\mathrm{dist}(\sum h_j(M + b_j), M\mathbb{Z}) = |\sum h_j b_j| \ge \Delta$ (since $|\sum h_j b_j| < M - \Delta$), so $\mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M} = 0$, $v_n / v_1 < 1 + \frac{1}{5 H_n} \to 1$, and $\mathrm{ML}(V) > \frac{1}{n+1}$ unconditionally.
2. **Cluster + 100% 4-Quadruplet Partition (Construction H2, all $n \ge 5$, all $4 \le k_2 \le n - 1$):** Replacing $q = \lfloor k_2 / 4 \rfloor$ speeds of $V_{\mathrm{disp}}$ by exact 4-body quadruplet completions $b_s^* = b_{c_s} + b_{b'_s} - b_{a_s}$ (with base step $28 H_n + 1$ as in PR #55 Cor. 2.1) yields $\mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M} \le q(k_2 - 3) u_0^4 \le \frac{c_u^4}{4(n+1)^2} < \frac{1}{60}$ for all $n \ge 17$, and exact $\widehat{\mu}_M(0)(\Phi_5(n, k_2) - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M}) - E_{\mathrm{off}} > 0$ for every $n \in \{5, \dots, 16\}$ and every $4 \le k_2 \le n - 1$ (Check 2). Thus $\mathrm{ML}(V) > \frac{1}{n+1}$ unconditionally for **every** $n \ge 5$!

### Theorem 2B (Three-Regime Arbitrary-Step 1D-AP + Dispersed Peeling — Zero Parameter Gap)
Let $V_{\mathrm{AP}} = \{M + a d : 0 \le a < k_1\}$ be any 1D-AP with arbitrary $M, d \ge 1$ ($d \nmid M$ when $M$ is small) and $V = V_{\mathrm{AP}} \sqcup V_{\mathrm{disp}}$:
- **Regime 1 ($M \ge 10 k_1 d$, flat-ratio / large-base):** Theorem 1A erases $V_{\mathrm{AP}}$ on the phase-locked comb $\mu_M$ over $I$ of length $\frac{1 - 4\delta_0}{k_1 d}$.
- **Regime 2 ($M \le \frac{1}{8} k_1 d$ with $d \nmid M$, wide-step AP):** Pick $p \in \{1, \dots, d-1\}$ with $\gcd(p, d) = 1$ and $\|M p / d\|_{\mathbb{T}} \ge \frac{3}{8}$; then on the single band $I = [\frac{p}{d} - \tau, \frac{p}{d} + \tau]$ ($\tau = \frac{1}{8 k_1 d}$), $\|v t\|_{\mathbb{T}} \ge \frac{3}{8} - \frac{1}{8} - \frac{1}{64} > \delta_0$ for all $v \in V_{\mathrm{AP}}$, erasing $V_{\mathrm{AP}}$ with **zero comb** ($\chi \equiv 1$, PR #55 Theorem 1B applies directly).
- **Regime 3 ($\frac{1}{8} k_1 d < M < 10 k_1 d$, intermediate):** A single safe tooth inside $I$ where $\|M t\|_{\mathbb{T}} \in [\frac{1}{4}, \frac{3}{4}]$ has length $\frac{1}{2M} > \frac{1}{20 k_1 d}$, again erasing $V_{\mathrm{AP}}$ on a single window with zero comb.

### Theorem 2C (Bézout / Dirichlet $D$-GAP Phase-Locking Behind $V_{\mathrm{slow}}$)
For $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{GAP}} \sqcup V_{\mathrm{disp}}$ where $V_{\mathrm{GAP}} = \{M + \sum_{r=1}^D a_r d_r : |a_r| \le L_r/2\}$, choosing a rational anchor $t_0 \in I_{\mathrm{slow}}$ disjoint from $B_{V_{\mathrm{slow}}}(\delta_0)$ with $\sum_{r=1}^D \frac{L_r}{2}\|d_r t_0\|_{\mathbb{T}} < \frac{1}{4} - \delta_0$ (e.g., via Bézout $p d_1 \equiv \pm 1 \pmod{d_2}$ for $D = 2$) produces a sub-band $I \ni t_0$ on which Theorem 1A erases **both** $V_{\mathrm{slow}}$ and $V_{\mathrm{GAP}}$ simultaneously.

---

## 4. Theorem 3: Quantitative Shrinkage of Open Bridge B & Honest Failure Boundary (`HYPOTHESIS`)

- **Shrinkage of Open Bridge B:** Prior to PR #57, bridging Pillar IV's rank collapse to Pillar III required almost the entire speed set $V$ to lie inside a single low-dimensional $D$-GAP. Theorem 1 reduces Open Bridge B to **iterative core extraction**: peel off $m$ high-rank-collapse cores $V_{\mathrm{core}}^{(1)}, \dots, V_{\mathrm{core}}^{(m)}$ (each a dense cluster, AP, or $D$-GAP) until the residual $V_{\mathrm{disp}}$ satisfies $\mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,\Lambda_{\mathbf{M}}}(V_{\mathrm{disp}}; H_n, \Delta) < \frac{1}{60}$, then erase all $m$ cores simultaneously via the Phase-Locked Multi-Comb $\mu_{\mathbf{M}}$ (using Theorem 1C's shifted comb whenever bases collide resonantly).
- **Honest Failure Boundary of Single-Comb Theorem 1:** If $V_{\mathrm{disp}}$ itself carries a coherent AP or cluster at a second base $M_2$ (e.g., $V_{\mathrm{core}} = \{100000 + a : -14 \le a \le 15\}$ and $V_{\mathrm{disp}} = \{105000 + a : -14 \le a \le 15\}$), single-comb $Q_5$ collapses catastrophically on teeth where $M_2 t \equiv 0 \pmod 1$ ($\max M = 30$, `flat_Q5 = -6917.8 << 0`, Check 6). Promoting $V_{\mathrm{disp}}$ to a second comb base immediately recovers `25` joint safe teeth clearing all `60/60` runners identically.

---

## 5. Theorem 4: Pure-`Fraction` Verification Summary (`REPRODUCED`)

Executing `python3 -W error research/dec15-phase-locked-comb-hybrid-bridge-lrc/check_phase_locked_comb_hybrid_lrc.py` passes all 6 checks in `2.13s` (`0` floating-point trust):

| Check | Target | Verified Exact Pure-`Fraction` Output |
| :--- | :--- | :--- |
| **1** | Analytic Comb Constants | 1-Comb (`C=38`, `M\|I\|>=10`): $\widehat{\mu}_0 \ge 0.998844$, $E_{\mathrm{off}} \le 0.014067$, net $> 0.019228 > \frac{1}{60}$. 2-Comb (`C=58`, `L0=50`, `\|I\|D0>=16`): $\widehat{\mu}_0 \ge 0.996456$, $E_{\mathrm{off}} \le 0.013824$, net $> 0.019391 > \frac{1}{60}$. |
| **2** | Flat-Ratio Hybrid Families | **H2** (Cluster + 100% 4-Quadruplets): exact for all $n = 5..16$, all $k_2 = 4..n-1$, plus uniform all $n \ge 17$. **H1** ($n = 10$, $H_{10} = 55582$): $v_{10}/v_1 = 1 + 1.80 \times 10^{-6}$, $M|I| \gg 10$. |
| **3** | 4 Flagship Hybrids | **H1** (30 AP + 30 Quad, $n=60$): `maxM=6, Q5=+0.26131 <= g=0.26294`. **H2** (Slow + 25 2D-GAP + 25 Cubic, $n=53$, $t_0=15/53$): `maxM=5, Q5=+0.38942 == g`. **H3** (80% Arbi-Cluster + 20 Quadruplet-Dispersed, $n=100$, 101 runners!): `maxM=3, Q5=+0.69496 == g`. **H4** (Wide-step 40-AP + 40 Quad, $n=80$, zero comb): `maxM=3, Q5=+0.32388 == g`. |
| **4** | Double Combs & Resonant Shift | **4A** (`M1=50k, M2=70001`, $n=75$): `maxM=5, Q5=+0.47356 == g`. **4B** (`M2=2*M1`, $n=75$): centered `1/2`-comb fails `10/10` teeth; `1/3`-shifted comb recovers `maxM=5, Q5=+0.48874 == g`. |
| **5** | 20-Case Hybrid Suite | `20/20` diverse hybrid instances (flat-ratio clusters, APs, wide-step APs, double clusters + quadratic/cubic/random/quadruplet remainders) certified bit-exact at full LRC (both flat & Fejér-triangle $Q_5 > 0$). |
| **6** | Honest Boundary & Recovery | Mod-$M$ resonant AP remainder collapses single-comb `Q5 = -6917.8` (`maxM=30`); two-stage double-comb yields `25` joint safe teeth clearing `60/60` runners identically. |

---

## 6. Next Open Question (`OPEN QUESTION`)

Can Balog–Szemerédi–Gowers + Freiman extraction be made quantitative at the scale of $H_n = O(n^{4/3})$ so that **every** speed set $V$ suffering rank collapse ($\mathcal{L}_{\mathrm{rank}}(V; H_n) > \frac{1}{30}$) decomposes into $m = O(1)$ (or $m \le 7$) phase-lockable cores $V_{\mathrm{core}}^{(1)}, \dots, V_{\mathrm{core}}^{(m)}$ plus a mod-$\Lambda_{\mathbf{M}}$ dispersed remainder certified by Theorem 1?
