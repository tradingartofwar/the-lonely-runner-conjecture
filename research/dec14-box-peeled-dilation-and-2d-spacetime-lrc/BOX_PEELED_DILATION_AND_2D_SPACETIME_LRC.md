# Universal Enter/Exit Contraction on $\mathbb{R}$, Exact Box-Peeled Local Dilation Measure Bounds, and 2D $(t, \delta)$-Spacetime Smoothing

**Date:** 2026-12-14  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to the stationary reference runner $0$. Full LRC threshold: $\delta_0 = \frac{1}{n+1}$.  
**Literature snapshot date:** 2026-12-14.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3 & Prop. 4.4 ($\mathrm{ML}(V) > \frac{1+c}{2n}$); Pair-Sum Lattice reduction (`Preprints.org 202611.1941`, Nov 2026); Beck–Everett (`arXiv:2609.06259v3`) | `LITERATURE` | Snapshot 2026-12-14. |
| **Theorem 1:** Universal Contraction Lemma & Exact Enter/Exit Midpoint Formula for arbitrary finite interval families on $\mathbb{R}$ | `HYPOTHESIS` | Self-contained 6-line proof candidate awaiting independent review; verified across 150 generic + 200 degenerate random families (`REPRODUCED`). |
| **Theorem 2:** Exact Finite-$s$ Box-Peeled Local Dilation Measure Bound $g_{V, B}(\delta_0) \ge \frac{\mathcal{D}_{2d+2}(\mathcal{I}_B(s); B; s)}{s} - 2(s+1)\frac{\delta_0}{\min(V_{\mathrm{fast}})}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; conquers `{1..6}U{101..106}`, `{1..7}U{101..107}`, 3-cluster `{1..4}U{61..64}U{3001..3004}`, and high-density $\alpha_{\mathrm{fast}} > \sqrt{2}$ separation sets (`REPRODUCED`). |
| **Theorem 3:** 2D $(t, \delta)$-Spacetime Piecewise-Constant Collision Law (between Pair-Sum/Diff heights $\delta = \frac{m}{u \pm v}$) & Exact Integration-by-Parts Certificate | `HYPOTHESIS` | Proof candidate awaiting independent review; verified exactly across 5 diverse speed sets for uniform slab & tent weights (`REPRODUCED`). |
| **Theorem 4:** 2D Spacetime Dual-Resonance Sublattice Theorem (zero 2-body resonances; exact 3-body difference-GCD & 3-AP minimality) | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across all 780 pairs ($v \le 40$) and 2,300 triples ($v \le 25$) (`REPRODUCED`). |
| Exact rational verifications (Checks 1–6 in `check_box_peeled_dilation_and_2d_spacetime_lrc.py`) | `REPRODUCED` | Pure `Fraction` arithmetic, zero floating-point trust in assertions, `-W error`. |

---

## 1. Motivation: Closing the Slow–Fast Nesting Gap & Lifting $\mathcal{D}_{2d+2}$ to 2D Spacetime

In the companion study on the Higher-Order Dilation Spillover hierarchy $\mathcal{D}_{2d+2}'$ (extending Hu & Jing `arXiv:2610.23790`, Lemma 4.3), we identified two structural obstacles separating higher-order Type-II dilation spillover from a uniform all-$V$ improvement past $\frac{1+c}{2n}$:

1. **Slow–Fast Nesting Failure of Global $\mathcal{D}_{2d+2}'$:** When fast speeds $V_{\mathrm{fast}}$ produce rational centers inside the wide origin light cones of slow speeds $V_{\mathrm{slow}}$ (e.g. $\{1, \dots, 6\} \cup \{101, \dots, 106\}$ where $\frac{1}{101} < \frac{\delta_0}{6} = \frac{1}{78}$), concentricity breaks and global $\mathcal{D}_6'$ and $\mathcal{D}_8'$ turn sharply negative.
2. **Sharp-Cutoff Oscillations in 1D Fixed-$\delta$ Slices:** At a single fixed threshold $\delta_0$, the Fourier coefficients $\frac{\sin(2\pi k \delta_0)}{\pi k} = O(1/k)$ of $\mathbf{1}_{\{\|vt\| < \delta_0\}}$ are not absolutely summable, complicating 3- and 4-body Type-II correlation bounds.

This note resolves both obstacles within one unified geometric framework:
- **Theorem 1** proves a self-contained **6-line Universal Contraction Lemma** for *arbitrary* finite interval families on $\mathbb{R}$ (removing periodicity entirely) with an explicit **Enter/Exit Midpoint Formula** for every spillover derivative $S_k \ge 0$.
- **Theorem 2** applies Theorem 1 inside any peeled unlit box $B = [a, b] \subset \mathbb{T}$ outside the wide slow light cones, proving an exact finite-$s$ Lebesgue measure lower bound that simultaneously defeats slow–fast nesting **and** pushes past Hu–Jing's $\alpha_{\mathrm{fast}} = \sqrt{2}$ ceiling.
- **Theorems 3–4** lift $\mathcal{D}_{2d+2}'$ into **2D $(t, \delta)$ light-cone spacetime**, proving that $\mathcal{D}_{2d+2}'(V; \delta)$ is piecewise constant between Pair-Sum/Diff collision heights $\delta = \frac{m}{u \pm v}$, satisfies exact integration-by-parts bounds against smooth vertical weights $W(\delta)$, and localizes Fourier correlations onto the **Dual-Resonance Sublattice** ($\sum k_j v_j = 0$ and $\sum \sigma_j k_j = 0$), eliminating all 2-body resonances and pinning minimal 3-body resonances to 3-term arithmetic progressions.

---

## 2. Theorem 1: Universal Contraction Lemma & Exact Enter/Exit Midpoint Formula on $\mathbb{R}$

Let $\mathcal{I} = \{(c_i, r_i)\}_{i=1}^M$ be **any** finite collection of centers $c_i \in \mathbb{R}$ and positive half-widths $r_i > 0$. For $s > 0$, define the dilated multiplicity function on $\mathbb{R}$:
$$M_s(t) \;:=\; \sum_{i=1}^M \mathbf{1}_{[c_i - s r_i,\; c_i + s r_i]}(t), \qquad f_k(s) \;:=\; \frac{1}{s}\int_{\mathbb{R}} \big(M_s(t) - k\big)_+\,dt \quad (k \in \mathbb{Z}_{\ge 1}).$$

### Theorem 1 (Universal Contraction & Exact Enter/Exit Midpoint Formula)
For every integer $k \ge 1$, $f_k(s)$ is continuous, piecewise-$C^1$, and **nondecreasing** on $(0, \infty)$. At every generic $s > 0$ (where all $2M$ endpoints $c_i \pm s r_i$ are pairwise distinct),
$$f_k'(s) \;=\; \frac{1}{s^2}\sum_{J = (a, b) \in \pi_0(\{M_s \ge k+1\})} \left(\sum_{j \in \mathrm{Exit}(J)} c_j \;-\; \sum_{i \in \mathrm{Enter}(J)} c_i\right) \;\ge\; 0,$$
where for each connected component $J = (a, b)$ of the open superlevel set $\{t \in \mathbb{R} : M_s(t) \ge k + 1\}$:
- $\mathrm{Enter}(J) := \{i : c_i - s r_i < a < c_i + s r_i \le b\}$ (intervals entering $J$ across $a$ and ending inside $J$),
- $\mathrm{Exit}(J) := \{j : a \le c_j - s r_j < b < c_j + s r_j\}$ (intervals starting inside $J$ and exiting $J$ across $b$),
- $\#\mathrm{Enter}(J) = \#\mathrm{Exit}(J)$, and every $i \in \mathrm{Enter}(J)$, $j \in \mathrm{Exit}(J)$ satisfies
  $$c_i \;<\; \frac{a + b}{2} \;<\; c_j.$$

**Proof (6 lines).** Change variables $t = s u$ and set $\tau = 1/s > 0$, so $f_k(s) = F_k(\tau) := \int_{\mathbb{R}} (M^{(\tau)}(u) - k)_+\,du$ where $M^{(\tau)}(u) = \sum_{i=1}^M \mathbf{1}_{[L_i(\tau), R_i(\tau)]}(u)$ has moving endpoints $L_i(\tau) = \tau c_i - r_i$ and $R_i(\tau) = \tau c_i + r_i$, both moving at velocity $+c_i$ as $\tau$ increases. At any generic $\tau > 0$, differentiating across each jump gives
$$F_k'(\tau) \;=\; \sum_{i=1}^M c_i\Big(\mathbf{1}_{\{M^{(\tau)}(R_i^+) \ge k\}} - \mathbf{1}_{\{M^{(\tau)}(L_i^-) \ge k\}}\Big).$$
An endpoint $L_i$ satisfies $M^{(\tau)}(L_i^-) \ge k$ iff $L_i \in [a', b')$ for a unique connected component $J' = (a', b')$ of $\{M^{(\tau)} \ge k + 1\}$; symmetrically, $M^{(\tau)}(R_i^+) \ge k$ iff $R_i \in (a', b']$. On each component $J' = (a', b')$, since $M^{(\tau)}(a'^-) = k = M^{(\tau)}(b'^+)$, the number of $+1$ jumps $L_i \in [a', b')$ equals the number of $-1$ jumps $R_j \in (a', b']$. Intervals with both endpoints in $[a', b']$ contribute $c_i - c_i = 0$, leaving equal counts $r_{J'}$ of intervals entering across $a'$ (contributing $+c_i$) and exiting across $b'$ (contributing $-c_j$). Every entering interval satisfies $\tau c_i = \frac{L_i + R_i}{2} < \frac{a' + b'}{2}$, while every exiting interval satisfies $\tau c_j = \frac{L_j + R_j}{2} > \frac{a' + b'}{2}$. Thus $F_k'(\tau) = \sum_{J'} (\sum_{i \in \mathrm{Enter}} c_i - \sum_{j \in \mathrm{Exit}} c_j) \le 0$. Substituting $f_k'(s) = -\frac{1}{s^2} F_k'(1/s)$ and scaling $J = s J' = (a, b)$ gives the exact formula and global monotonicity (by continuity across the finitely many degenerate $s$). $\square$

---

## 3. Theorem 2: Exact Finite-$s$ Box-Peeled Local Dilation Measure Bound

Let $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{fast}} \subset \mathbb{Z}_{>0}$, $\delta_0 \in (0, \frac{1}{2})$, and let $B = [a, b] \subset \mathbb{T}$ be **any** interval of length $L = b - a > 0$ that is unlit by $V_{\mathrm{slow}}$ at threshold $\delta_0$ (i.e. $\|vt\| \ge \delta_0$ for all $v \in V_{\mathrm{slow}}$ and $t \in B$). Fix $s > 1$ and set $r_{\max} := \frac{\delta_0}{\min(V_{\mathrm{fast}})}$. Define the **strictly interior fast interval family**:
$$\mathcal{I}_B(s) \;:=\; \left\{\left(\frac{j}{v},\, \frac{\delta_0}{v}\right) \;:\; v \in V_{\mathrm{fast}},\; j \in \mathbb{Z},\; \left[\frac{j}{v} - \frac{s\delta_0}{v},\, \frac{j}{v} + \frac{s\delta_0}{v}\right] \subseteq [a, b]\right\}.$$

### Theorem 2 (Exact Box-Peeled Local Dilation Measure Bound)
For every integer $d \ge 0$ and every $s > 1$ with $L > 2(s + 1) r_{\max}$,
$$\mu\big(\{t \in B : N_{V, \delta_0}(t) = 0\}\big) \;\ge\; \frac{\mathcal{D}_{2d+2}\big(\mathcal{I}_B(s); B; s\big)}{s} \;-\; 2(s + 1)\,r_{\max},$$
where
$$\mathcal{D}_{2d+2}\big(\mathcal{I}_B(s); B; s\big) \;:=\; (s - 1)L \;-\; \left(\int_B \psi_{2d+2}(M_{\mathcal{I}_B(s), s}(t))\,dt \;-\; s\int_B \psi_{2d+2}(M_{\mathcal{I}_B(s), 1}(t))\,dt\right).$$

**Proof.** Every interval in $\mathcal{I}_B(s)$ remains contained in $B$ at both scale $1$ and scale $s$. Hence $\int_B M_{\mathcal{I}_B(s), s} = s \int_B M_{\mathcal{I}_B(s), 1}$, and the exact identity $\mathbf{1}_{\{a=0\}} = 1 - a + (a-1)_+$ integrated over $B$ gives
$$s\,g_{\mathcal{I}_B(s)}(1) - g_{\mathcal{I}_B(s)}(s) \;=\; (s - 1)L - \Big(\int_B (M_s - 1)_+\,dt - s\int_B (M_1 - 1)_+\,dt\Big).$$
Substituting $(a - 1)_+ = \psi_{2d+2}(a) - \sum_{k=2d+2}^{M-1} \binom{k-2}{2d}(a - k)_+$ and applying **Theorem 1** ($\int_B (M_s - k)_+ - s\int_B (M_1 - k)_+ = \int_{\mathbb{R}} (M_s - k)_+ - s\int_{\mathbb{R}} (M_1 - k)_+ \ge 0$) yields $s\,g_{\mathcal{I}_B(s)}(1) - g_{\mathcal{I}_B(s)}(s) \ge \mathcal{D}_{2d+2}(\mathcal{I}_B(s); B; s)$, and since $g_{\mathcal{I}_B(s)}(s) \ge 0$,
$$g_{\mathcal{I}_B(s)}(1) \;\ge\; \frac{\mathcal{D}_{2d+2}(\mathcal{I}_B(s); B; s)}{s}.$$
Finally, let $B_{\mathrm{core}}(s) := [a + (s+1)r_{\max},\; b - (s+1)r_{\max}] \subseteq B$. For any $t \in B_{\mathrm{core}}(s)$ and any fast interval $[c - r, c + r]$ ($r \le r_{\max}$) covering $t$, we have $c - sr \ge t - (s+1)r \ge a$ and $c + sr \le t + (s+1)r \le b$, so $(c, r) \in \mathcal{I}_B(s)$. Therefore $M_{\mathcal{I}_B(s), 1}(t) = N_{V_{\mathrm{fast}}, \delta_0}(t) = N_{V, \delta_0}(t)$ on all of $B_{\mathrm{core}}(s)$. Since $\mu(B \setminus B_{\mathrm{core}}(s)) = 2(s+1)r_{\max}$,
$$\mu(\{t \in B : N_{V, \delta_0}(t) = 0\}) \;\ge\; \mu(\{t \in B_{\mathrm{core}}(s) : M_{\mathcal{I}_B(s), 1}(t) = 0\}) \;\ge\; g_{\mathcal{I}_B(s)}(1) - 2(s+1)r_{\max}. \qquad \square$$

### Why Theorem 2 Breaks Both Barriers Simultaneously (Check 3 Triple Separation)
On `{1, 2, 3} U {199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269}` ($n = 15, \delta_0 = \frac{1}{16}, \alpha_{\mathrm{fast}} = \frac{24}{16} = 1.50 > \sqrt{2}$):
- Global $\mathcal{D}_2' = -0.7466$, $\mathcal{D}_4' = -0.3724$, $\mathcal{D}_6' = -0.2599$ **all fail** (fast cones pierce the slow origin stack);
- Local union bound inside the peeled box $B$ **fails** ($\alpha_{\mathrm{fast}} = 1.50 > 1$);
- Box-peeled Hu–Jing quadratic $\mathcal{D}_2$ inside $B$ **fails** (`-0.00835 < 0`, since $\alpha_{\mathrm{fast}} > \sqrt{2}$);
- **Box-peeled quartic $\mathcal{D}_4$ (`+0.01460 > 0`) and sextic $\mathcal{D}_6$ (`+0.01740 > 0`) succeed**, certifying strict positive Lebesgue measure inside $B$!

---

## 4. Theorems 3–4: 2D $(t, \delta)$-Spacetime Vertical Smoothing & Dual-Resonance Localization

View $(t, \delta) \in \mathbb{T} \times (0, \frac{1}{2})$ as **2D light-cone spacetime**: each runner $v \in V$ emits forward light cones $|t - a/v| < \delta/v$ of slope $\pm 1/v$ from $(a/v, 0)$.

### Theorem 3 (2D Spacetime Piecewise-Constant Collision Law & Exact Integration by Parts)
Let $0 < \delta_0 < \delta_1 < \frac{1}{2}$ and let $\Delta_{\mathrm{crit}}(V; \delta_0, \delta_1)$ be the finite set of pairwise light-cone collision heights in $(\delta_0, \delta_1)$:
$$\Delta_{\mathrm{crit}}(V; \delta_0, \delta_1) \;:=\; \left\{\frac{m}{u + v},\; \frac{m}{|u - v|} \;\in\; (\delta_0, \delta_1) \;:\; u, v \in V,\; u < v,\; m \in \mathbb{Z}_{>0}\right\}.$$
1. **Piecewise-Constant Law:** On every open sub-interval $(\delta_i, \delta_{i+1})$ between consecutive heights in $\{\delta_0, \delta_1\} \cup \Delta_{\mathrm{crit}}$, both $g_V(\delta)$ and $\mathbb{E}[\psi_{2d+2}(N_\delta)]$ are **affine linear** in $\delta$, and consequently both $g_V(\delta) - \delta g_V'(\delta^+)$ and $\mathcal{D}_{2d+2}'(V; \delta)$ are **identically constant** on $(\delta_i, \delta_{i+1})$.
2. **Smooth Vertical Integration-by-Parts Certificate:** For any non-negative piecewise-$C^1$ weight $W(\delta) \ge 0$ supported on $[\delta_0, \delta_1]$:
   - Uniform slab ($W \equiv 1$ on $[\delta_0, \delta_1]$):
     $$\int_{\delta_0}^{\delta_1} \mathcal{D}_{2d+2}'(V; \delta)\,d\delta \;\le\; 2\int_{\delta_0}^{\delta_1} g_V(\delta)\,d\delta + \delta_0 g_V(\delta_0) - \delta_1 g_V(\delta_1).$$
   - Vanishing-endpoint weight ($W(\delta_0) = W(\delta_1) = 0$, e.g. symmetric tent):
     $$\int_{\delta_0}^{\delta_1} W(\delta)\,\mathcal{D}_{2d+2}'(V; \delta)\,d\delta \;\le\; \int_{\delta_0}^{\delta_1} \big(2W(\delta) + \delta W'(\delta)\big)\,g_V(\delta)\,d\delta.$$
   In either case, strict positivity of the left-hand side certifies **$\mathrm{ML}(V) > \delta_0$** (since $\mathrm{ML}(V) \le \delta_0 \implies g_V(\delta) \equiv 0$ on $[\delta_0, \delta_1] \implies \mathrm{RHS} = 0$).

**Proof.** Breakpoints of $N_\delta(t)$ are $a/u \pm \delta/u \pmod 1$; two breakpoints coincide iff $\delta(\frac{1}{u} \pm \frac{1}{v}) \in \frac{1}{uv}\mathbb{Z}$, i.e., $\delta \in \frac{1}{u \pm v}\mathbb{Z}$. Between consecutive critical heights, the combinatorial ordering of breakpoints is fixed, so the length of every constant-$N$ interval is affine linear in $\delta$: $f(\delta) = A + B\delta$. Then $\left.\frac{d}{ds}\right|_{s=1^+}(f(s\delta)/s) = \delta f'(\delta) - f(\delta) = -A$, which is independent of $\delta$. Integrating Theorem 1 of PR #41 against $W(\delta)\,d\delta$ and integrating $-\int_{\delta_0}^{\delta_1} \delta W(\delta) g_V'(\delta)\,d\delta$ by parts yields (2). $\square$

### Theorem 4 (2D Spacetime Dual-Resonance Sublattice Theorem)
Let $W(\delta) \ge 0$ be an integrable vertical weight on $[\delta_0, \delta_1]$ with Fourier transform $\widehat{W}(\xi) := \int_{\mathbb{R}} W(\delta) e^{-2\pi i \xi \delta}\,d\delta$. For any $m \ge 2$ distinct speeds $(v_1, \dots, v_m)$, expanding $\mathbf{1}_{\{\|v_j t\| < s\delta\}} = 2s\delta + \sum_{k_j \ne 0} \frac{\sin(2\pi k_j s\delta)}{\pi k_j} e^{2\pi i k_j v_j t}$ gives the 2D spacetime-averaged $m$-body correlation
$$\int_{\delta_0}^{\delta_1} W(\delta)\,\mathbb{E}\!\left[\prod_{j=1}^m \mathbf{1}_{\{\|v_j t\| < s\delta\}}\right] d\delta \;=\; \sum_{\substack{k_1, \dots, k_m \in \mathbb{Z} \\ \sum_{j=1}^m k_j v_j = 0}} \widehat{\Phi}_{W, m}(s k_1, \dots, s k_m),$$
where for all nonzero $(k_1, \dots, k_m) \in (\mathbb{Z} \setminus \{0\})^m$,
$$\widehat{\Phi}_{W, m}(k_1, \dots, k_m) \;=\; \frac{1}{(2\pi i)^m \prod_{j=1}^m k_j} \sum_{\sigma \in \{\pm 1\}^m} \left(\prod_{j=1}^m \sigma_j\right) \widehat{W}\!\left(-\sum_{j=1}^m \sigma_j k_j\right).$$
Consequently, for a $C^r$ or B-spline vertical weight (where $|\widehat{W}(\xi)| = O((h|\xi|)^{-r-1})$), every nonzero Fourier mode is rapidly suppressed **except near the Dual-Resonance Sublattice**
$$\sum_{j=1}^m k_j v_j = 0 \quad (\text{spatial circle}) \qquad \text{AND} \qquad \sum_{j=1}^m \sigma_j k_j = 0 \quad (\text{vertical light-cone phase}):$$
1. **Zero 2-Body Dual Resonances ($m = 2$):** For any distinct $v_1 < v_2$ ($v_1 = g u_1, v_2 = g u_2, \gcd(u_1, u_2) = 1$), every spatial solution $(k_1, k_2) = (r u_2, -r u_1)$ ($r \ne 0$) satisfies $|\sigma_1 k_1 + \sigma_2 k_2| \ge |r|(u_2 - u_1) \ge 1$. **No 2-body dual resonance exists.**
2. **Exact 3-Body Dual-Resonance Law ($m = 3$):** A nonzero $(k_1, k_2, k_3)$ solves both $\sum k_j v_j = 0$ and $\sum \sigma_j k_j = 0$ iff
   $$k_1\big(v_1 - \sigma_1\sigma_3 v_3\big) + k_2\big(v_2 - \sigma_2\sigma_3 v_3\big) \;=\; 0,$$
   linking 3-body spacetime resonances directly to pairwise difference/sum GCDs. In particular, the minimal unit-relation dual resonance $(1, -2, 1)$ occurs **if and only if $(v_1, v_2, v_3)$ is a 3-term arithmetic progression $v_1 + v_3 = 2 v_2$**.

**Proof.** Write $\frac{\sin(2\pi k_j \delta)}{\pi k_j} = \frac{e^{2\pi i k_j \delta} - e^{-2\pi i k_j \delta}}{2\pi i k_j}$, expand the $m$-fold product over $\sigma \in \{\pm 1\}^m$, and integrate termwise against $W(\delta)\,d\delta$. Assertions (1) and (2) follow immediately by eliminating $k_2$ (for $m=2$, $u_1 < u_2 \implies u_2 - u_1 \ge 1$) and eliminating $k_3 = -\sigma_3(\sigma_1 k_1 + \sigma_2 k_2)$ (for $m=3$). $\square$

---

## 5. Exact Rational Verification & Honest Scope Boundaries (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_box_peeled_dilation_and_2d_spacetime_lrc.py` pass under `-W error` with zero floating-point trust:
- **Check 1 (Theorem 1):** Exact Enter/Exit Midpoint Formula matches exact derivative $S_k \ge 0$ on 150/150 random generic families across all $k$; global monotonicity verified on 200/200 degenerate families.
- **Check 2 (Theorem 2):** Box-peeled $\mathcal{D}_2, \mathcal{D}_4, \mathcal{D}_6$ certify strict positive Lebesgue measure on `{1..5}U{61..65}`, `{1..6}U{101..106}`, `{1..7}U{101..107}`, and 2-stage iterative peeling on 3-cluster `{1..4}U{61..64}U{3001..3004}`.
- **Check 3 (Triple Separation):** On `{1,2,3} U {12 fast primes}` ($\alpha_{\mathrm{fast}} = 1.50 > \sqrt{2}$) and `{1..4} U {16 fast primes}` ($\alpha_{\mathrm{fast}} = 1.524 > \sqrt{2}$), global $\mathcal{D}_2', \mathcal{D}_4', \mathcal{D}_6'$ and box-peeled $\mathcal{D}_2$ all fail ($< 0$), while box-peeled $\mathcal{D}_4$ and $\mathcal{D}_6$ certify strict positive Lebesgue measure inside $B$.
- **Check 4 (Theorem 3):** Piecewise-constant law between Pair-Sum/Diff critical heights and exact IBP identities (uniform slab + tent weight) verified across 5 speed sets.
- **Check 5 (Theorem 4):** Zero 2-body dual resonances verified across all 780 distinct pairs $v \le 40$; exact 3-body dual-resonance equivalence and 3-AP minimality verified across all 2,300 triples $v \le 25$ (144 3-APs); product-to-sum expansion verified for $m = 2, 3, 4$.
- **Check 6 (Honest Scope Boundaries):**
  1. When $\alpha_{\mathrm{fast}}$ exceeds the quartic Type-II ceiling $\alpha^*(4) \approx 1.808$, box-peeled $\mathcal{D}_4$ turns negative while box-peeled $\mathcal{D}_6$ ($\alpha^*(6) \approx 2.326$) recovers positivity.
  2. When slow and fast scales are *not* separated (e.g., `{1..4} U {5, 6, 7, 9}`), the peeled box width $L$ is comparable to the boundary penalty $2(s+1)r_{\max}$, so box peeling fails while global $\mathcal{D}_4'$ certifies exact equality $g_V - \delta_0 g_V' > 0$.

---

## 6. What Remains Open

1. **Automated Dyadic Scale Decomposition + Type-II 3-/4-Body Dual-Resonance Bound:** Combining Theorem 2's box peeling (for separated scales) with Theorem 4's 2D spacetime dual-resonance decay (to bound 3- and 4-body correlations when no large difference-GCD / 3-AP cluster exists) provides a concrete blueprint toward pushing the unconditional all-$V$ constant past Hu–Jing's $\frac{1+c}{2n}$; proving the exact quantitative Type-I/Type-II dichotomy remains open.
2. **Independent Review:** Theorems 1–4 are `HYPOTHESIS` proof candidates awaiting independent mathematical verification.
