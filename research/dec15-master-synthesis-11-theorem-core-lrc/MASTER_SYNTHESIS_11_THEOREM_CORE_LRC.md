# Master Synthesis of the 11-Theorem Lonely Runner Core Engine (PRs #43, #46–#55)

- **Date:** 2026-12-15
- **Scope:** Unified single-notation, referee-ready, and Lean-4-ready consolidation of the 11 core theorems developed across PRs #43 and #46–#55, paired with a single end-to-end pure-`Fraction` verification harness (`check_master_11_theorem_core_lrc.py`, zero floating-point trust).
- **Convention:** Throughout this document, $N = n + 1$ total runners start at $0$ on the unit circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$. Fixing one reference runner leaves $k = n$ distinct positive integer relative speeds
  $$V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}.$$
  The lonely gap of $V$ is
  $$\mathrm{ML}(V) := \sup_{t \in \mathbb{T}} \min_{v \in V} \|vt\|_{\mathbb{T}}, \qquad \|x\|_{\mathbb{T}} := \min_{m \in \mathbb{Z}} |x - m|.$$
  The full Lonely Runner Conjecture (LRC) asserts $\mathrm{ML}(V) \ge \delta_0 := \frac{1}{n+1}$.

---

## Claim Status Summary

All claims follow the repository vocabulary in `CLAIM_STATUS.md`:

| Item | Status | Scope & Basis |
| :--- | :--- | :--- |
| Prior published LRC bounds (Wills 1967, Cusick 1973, Chen 1994, Perarnau–Serra 2016, Tao 2018, Rosenfeld 2025, Trakulthongchai 2025, Hu–Jing 2026) | `LITERATURE` | Snapshot as of `2026-12-15`; cited for baseline comparison only. |
| Core Theorems T1–T11 & their corollaries (analytic statements consolidated from PRs #43, #46–#55) | `HYPOTHESIS` | Complete analytic proof derivations with explicit constants; unreviewed pending independent human/referee audit or formal proof assistant verification. |
| All 11 pure-`Fraction` checks in `check_master_11_theorem_core_lrc.py` (symbolic bivariate identities, telescoping identities, exact rational sweeps, infinite-family thresholds, and rank-collapse handoffs) | `REPRODUCED` | Reproducible via `python3 -W error research/dec15-master-synthesis-11-theorem-core-lrc/check_master_11_theorem_core_lrc.py` (`11/11` checks pass, `0` floating-point trust). |
| Preserved refutations & sharp boundaries (PR #45 uniform $\alpha=1.05$, naive height-only implication on $W$-rough sets, resonant AP/2D-GAP boundaries of flat $Q_5$, Cor. 2.2 boundary $n = 54$) | `REPRODUCED` | Explicit exact-rational counterexamples and sharp thresholds retained to prevent overclaiming. |
| Open Bridges A & B (non-coprime closure past $\frac{1}{2n}$; general rank-collapse $\to$ unwrapping/left-contraction inverse bridge at full LRC) | `OPEN QUESTION` | Exact remaining obstructions separating the 11-theorem engine from an unconditional all-$V$ proof of general LRC. |

---

## 1. Unified Notation & Four-Pillar Dependency Architecture

### 1.1 Single-Notation Dictionary

| Symbol | Definition | Introduced / Used |
| :--- | :--- | :--- |
| $N, n, V$ | $N = n + 1$ total runners; $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ distinct relative speeds. | All (T1–T11) |
| $\delta_0, \alpha$ | Full LRC threshold $\delta_0 = \frac{1}{n+1}$; past-$\frac{1}{2n}$ parameterization $\delta = \frac{\alpha}{2n}$ with $\alpha \in (1, 2)$. | T1–T11 |
| $B_v(\delta), M_\delta(t), g_V(\delta)$ | Bad set $B_v(\delta) = \{t \in \mathbb{T} : \|vt\|_{\mathbb{T}} < \delta\}$; overlap count $M_\delta(t) = \sum_{v \in V} \mathbf{1}_{B_v(\delta)}(t)$; lonely measure $g_V(\delta) = \mu(\{t \in \mathbb{T} : M_\delta(t) = 0\})$. | T1–T11 |
| $B_v^{\mathrm{strip}}(\delta), M_\delta^{\mathrm{strip}}(t)$ | Concentric Type-I stripped system: each reduced denominator $q \mid v$ survives only on $v_{\min}(q) = \min\{v \in V : q \mid v\}$, preserving $G_V(\delta) = \{M_\delta = 0\} = \{M_\delta^{\mathrm{strip}} = 0\}$ identically. | T2, T5–T8 |
| $\rho(V)$ | Scale-invariant Type-I height-density $\rho(V) := \sum_{j=2}^n \mathrm{dens}\!\left(\bigcup_{i<j} w_{ij}\mathbb{Z}\right)$, $w_{ij} = v_j / \gcd(v_i, v_j)$. | T2, T3 |
| $\psi_{2d+2}(m)$ | Alternating-binomial excess kernel $\psi_{2d+2}(m) := \sum_{r=2}^{2d+2} (-1)^r \binom{m}{r} = (m-1)_+ + \binom{m-1}{2d+2}$ (integer $d \ge 0$; order $0$ denotes exact excess $\psi_0(m) = (m-1)_+$). | T1, T5–T8 |
| $\mathcal{D}_{2d+2}^{\mathrm{strip}}(V; J, \delta_0, s)$ | Window-peeled stripped degree-$(2d+2)$ contraction lower bound on $g_V(\delta_0; J)$ with dilation $s > 1$ and wing loss $W_s(J)$. | T1, T6–T8 |
| $\widetilde{K}_0^\Lambda(x, y), \widetilde{K}_1(x, y)$ | Exact pairwise $s^{-3}$ harmonic-averaged kernel (cutoff $\Lambda \in (1, 2]$) and $s^{-4}$ rational-limit kernel ($\Lambda = 2$) evaluated at $x = \delta v_i / g_{ij}$, $y = \delta v_j / g_{ij}$. | T3, T4 |
| $\mathcal{L}_{2d+2}^-(V; \delta_0)$ | Exact infinitesimal left-contraction functional $1 + P_{2d+2}(\delta_0) - \delta_0 P_{2d+2}'(\delta_0^-) \le g_V(\delta_0) + \delta_0(-g_V'(\delta_0^-))$. | T5 |
| $Q_5(m), \Phi_5(n, k)$ | Zero-wing degree-5 Bonferroni polynomial $Q_5(m) = 1 - \sum_{r=1}^5 (-1)^{r-1}\binom{m}{r} \le \mathbf{1}_{m=0}$; exact smooth-window main term $\Phi_5(n, k) > \frac{1}{30}$. | T9–T11 |
| $H_n, \mathcal{L}_{\mathrm{rank}}(V; H_n, \kappa)$ | Fourier cutoff $H_n = \lceil 2272 (n+1)^{4/3} \rceil$; matroid-rank stratified syzygy penalty over rank-deficient $r$-subsets ($2 \le r \le 5$). | T10, T11 |

### 1.2 Four-Pillar / 11-Theorem Dependency Map

```text
PILLAR I: Geometric Contraction & Concentric Stripping
  [T1: PR #43] Master D-Dim Anisotropic Weighted Convex Contraction + psi_{2d+2}
       |
       +---> [T2: PR #47/#48] Type-I Height-Density rho(V) & GCD-Farey Stripping
       |
       +---> PILLAR II: Averaged Dilation Kernels Past 1/(2n)
       |       [T3: PR #46/#47] s^{-3} Harmonic Kernel K_0^Lambda + Zero-Zone Theorem
       |       [T4: PR #50]     s^{-4} Hyperbola Bound K_1 + All-n Coprime Gap (alpha=1.05)
       |
       +---> PILLAR III: Full LRC on Tight & Structured Sets (Zero-Measure & D-GAPs)
               [T5: PR #53]     Left-Contraction L_{2d+2}^- (Tight Sets, All-n Wills)
               [T6: PR #49/#51] Window-Peeled D_6^strip, Farey APs, q=2 Anchor 1/2
               [T7: PR #52]     Latent-Torus T^D Unwrapping & Bezout 2D-GAP (n=104)
               [T8: PR #53]     General D >= 2 Cubic B-Spline Existence (3D/4D-GAP, n=82)

PILLAR IV: Full LRC on Dispersed & Syzygy-Tolerant Non-GAP Sets (Zero-Wing Q_5)
  [T9: PR #54]  Zero-Wing Smooth-Window Q_5 + Symbolic Phi_5(n,k) > 1/30 + A_U < 8
       |
       +---> [T10: PR #54] 5-Body Non-Resonance Full LRC + Flat-Ratio Family (v_n/v_1 -> 1)
       |
       +---> [T11: PR #55] Matroid-Rank Stratified Dispersion (100% 4-Quad & 3-AP,
                           Linear Doubling Budget) <=== Exact Rank-Collapse Handoff ===> PILLAR III
```

---

## 2. Pillar I: Universal Geometric Contraction & Concentric Stripping

### Theorem T1 (`HYPOTHESIS`, PR #43) — Master $D$-Dimensional Anisotropic Weighted Convex Contraction

Let $\mathcal{B} = \{(c_i, r_i, w_i)\}_{i=1}^m$ be any finite family of closed axis-aligned boxes in $\mathbb{R}^D$ (or $\mathbb{T}^D$ with non-wrapping radii) with centers $c_i \in \mathbb{R}^D$, half-widths $r_i \in \mathbb{R}_{>0}^D$, and positive weights $w_i > 0$. For any scale vector $s = (s_1, \dots, s_D) \in \mathbb{R}_{>0}^D$, define the weighted multiplicity function
$$M_s(x) := \sum_{i=1}^m w_i \, \mathbf{1}_{\prod_{a=1}^D [c_{i,a} - s_a r_{i,a},\, c_{i,a} + s_a r_{i,a}]}(x).$$
Let $\Phi : [0, \infty) \to \mathbb{R}$ be any convex function with $\Phi(0) = 0$. Then the volume-normalized overlap energy
$$E_\Phi(s_1, \dots, s_D) := \frac{1}{\prod_{a=1}^D s_a} \int_{\mathbb{R}^D} \Phi(M_s(x)) \, dx$$
is **monotonically non-decreasing in each coordinate $s_a$ individually** (and hence along isotropic scaling $s_1 = \dots = s_D = s$).

**Alternating-Binomial Excess Specialization ($D = 1$, $w_i = 1$).** For any integer $d \ge 0$, the piecewise-linear extension of
$$\psi_{2d+2}(m) := \sum_{r=2}^{2d+2} (-1)^r \binom{m}{r} = (m - 1)_+ + \binom{m - 1}{2d + 2}$$
is convex on $[0, \infty)$ with $\psi_{2d+2}(0) = \psi_{2d+2}(1) = 0$, satisfies $\psi_{2d+2}(m) = (m-1)_+$ for all $0 \le m \le 2d+2$, and yields the exact contraction inequality for all $s > 1$:
$$s \, P_{2d+2}(\delta_0) \le P_{2d+2}(s\delta_0), \qquad P_{2d+2}(\delta) := \int_{\mathbb{T}} \psi_{2d+2}(M_\delta(t)) \, dt.$$
Because $g_V(\delta) = 1 - \int M_\delta + \int (M_\delta - 1)_+$ and $(m-1)_+ \le \psi_{2d+2}(m)$ with equality whenever $m \le 2d+2$, T1 converts finite-degree overlap moments into valid lower bounds on $g_V(\delta_0)$ without needing the full inclusion-exclusion series.

### Theorem T2 (`HYPOTHESIS`, PRs #47–#48) — Type-I Height-Density Identity & GCD-Farey Stripping

1. **Concentric Stripping Equivalence (PR #47).** For each reduced denominator $q \ge 1$ dividing at least one $v \in V$, let $v_{\min}(q) := \min\{v \in V : q \mid v\}$. Any bad interval centered at $a/v$ with $\gcd(a, v) = v/q$ has radius $\delta/v \le \delta/v_{\min}(q)$ and is strictly contained in the concentric bad interval of $v_{\min}(q)$ centered at the same rational point. Discarding all subsumed centers defines $B_v^{\mathrm{strip}}(\delta)$ and $M_\delta^{\mathrm{strip}}(t)$ with $\{M_\delta = 0\} = \{M_\delta^{\mathrm{strip}} = 0\}$ identically.
2. **Exact Scale-Invariant Height-Density Identity (PR #47).** The total stripped mass reduction $\rho(V) := n - \frac{1}{2\delta}\int_{\mathbb{T}} M_\delta^{\mathrm{strip}}(t)\,dt$ is independent of $\delta$ (for non-overlapping intervals per speed) and equals
   $$\rho(V) = \sum_{j=2}^n \mathrm{dens}\!\left(\bigcup_{i < j} w_{ij}\mathbb{Z}\right), \qquad w_{ij} := \frac{v_j}{\gcd(v_i, v_j)}.$$
   Consequently $\rho(cV) = \rho(V)$ for all $c \in \mathbb{Z}_{>0}$, and the Vertex-Floor bound holds for every $K \ge 1$:
   $$N_{\mathrm{in}}(K) := \#\!\left\{j \ge 2 : \min_{i < j} w_{ij} \le K\right\} \le K \, \rho(V).$$
3. **4-Line GCD-Farey Stripped-Multiplicity Theorem (PR #48).** After concentric stripping, distinct surviving centers $a/q \ne a'/q'$ are distinct reduced fractions, hence separated by at least $\frac{1}{qq'}$. Therefore, on any speed set where every surviving denominator satisfies $q \le n + 1$ (including Wills $\{1, \dots, n\}$, Near-Wills $\{1, \dots, n-1, n+1\}$, and divisor sets $\mathrm{Div}(M)$ at full LRC $\delta_0 = \frac{1}{n+1}$), at most two stripped intervals can overlap at any point $t \in \mathbb{T}$:
   $$\sup_{t \in \mathbb{T}} M_{\delta_0}^{\mathrm{strip}}(t) \le 2.$$

---

## 3. Pillar II: Averaged Dilation Kernels & the Past-$\frac{1}{2n}$ Vise

Setting $\delta = \frac{\alpha}{2n}$ with $\alpha \in (1, 2)$, integrating T1's degree-2 contraction inequality against an explicit scale density on $s \in [1, \Lambda]$ yields exact closed-form pairwise overlap kernels that separate arithmetic resonance from dispersion.

### Theorem T3 (`HYPOTHESIS`, PRs #46–#47) — Exact $s^{-3}$ Harmonic Kernel & Universal Zero-Zone Theorem

Averaging the degree-2 dilation bound against the $s^{-3}$ harmonic measure $d\nu_0(s) = \frac{2}{1 - \Lambda^{-2}} s^{-3} \, ds$ on $[1, \Lambda]$ ($1 < \Lambda \le 2$) gives the exact pairwise kernel for $0 < x \le y$ (with $x = \delta v_i / g_{ij}$, $y = \delta v_j / g_{ij}$, $g_{ij} = \gcd(v_i, v_j)$):
$$\widetilde{K}_0^\Lambda(x, y) = \frac{2}{(1 - \Lambda^{-2})xy} \sum_{m = \lfloor y - x \rfloor + 1}^{\lfloor \Lambda(y + x) \rfloor} \frac{\min(y+x, m)^2 - \max(y-x, m/\Lambda)^2}{m}.$$

1. **Exact 3-Line Telescoping Cancellation (PR #46).** For the diagonal harmonic discrepancy $D(r) := H_{2r} - H_r + \frac{4r - 1}{16r^2}$ ($H_m = \sum_{j=1}^m j^{-1}$),
   $$D(r + 1) - D(r) = \frac{1}{16 r^2 (r + 1)^2 (2r + 1)} > 0 \qquad (\forall r \ge 1),$$
   yielding the uniform global ceiling $0 \le \widetilde{K}_0^\Lambda(x, y) \le \frac{8}{1 - \Lambda^{-2}}$ and exact vanishing $\widetilde{K}_0^\Lambda(x, y) = 0$ on the **Zero-Zone** $x + y \le \frac{1}{\Lambda}$.
2. **Universal Zero-Zone Theorem (PR #46/#47).** Let $p_{\mathrm{zero}}(V; \alpha, \Lambda)$ be the fraction of pairs $\{i < j\}$ satisfying $\frac{v_i + v_j}{\gcd(v_i, v_j)} \le \frac{2n}{\Lambda \alpha}$. Whenever
   $$p_{\mathrm{zero}}(V; \alpha, \Lambda) > 1 - \frac{1 - \Lambda^{-2}}{\alpha^2},$$
   one has $g_V(\frac{\alpha}{2n}) > 0$ unconditionally (for example, Wills $\{1, \dots, 40\}$ at $\alpha = \frac{6}{5}, \Lambda = \frac{3}{2}$ has $p_{\mathrm{zero}} = 0.75256 > 0.61420$).

### Theorem T4 (`HYPOTHESIS`, PR #50) — Exact $s^{-4}$ Hyperbola Bound & Unconditional Coprime Gap Past $\frac{1}{2n}$

Upgrading the scale weight to $d\nu_1(s) = \frac{24}{7} s^{-4}\,ds$ on $[1, 2]$ yields the rational-limit kernel
$$\widetilde{K}_1(x, y) = \frac{16}{7xy} \sum_{m = \lfloor y - x \rfloor + 1}^{\lfloor 2(y + x) \rfloor} \frac{\min(y+x, m)^3 - \max(y-x, m/2)^3}{m^2}.$$

1. **3-Term Euler–Maclaurin 6-Line Hyperbola Bound.** With $g_{\mathrm{EM}}(u) := u^{-1} - \frac{1}{12} u^{-3} + \frac{7}{240} u^{-5}$, the telescoping identity
   $$g_{\mathrm{EM}}\!\left(m - \tfrac{1}{2}\right) - g_{\mathrm{EM}}\!\left(m + \tfrac{1}{2}\right) - \frac{1}{m^2} = \frac{9920 m^4 - 928 m^2 + 60}{60 m^2 (2m - 1)^5 (2m + 1)^5} > 0 \qquad (\forall m \ge 1)$$
   holds identically (discriminant $928^2 - 4 \cdot 9920 \cdot 60 = -1{,}519{,}616 < 0$) and produces the uniform pointwise hyperbola bound
   $$0 \le \widetilde{K}_1(x, y) \le \min\!\left(\frac{96}{7},\; \frac{48}{7} + \frac{6}{7xy}\right) \qquad (\forall\, 0 < x \le y).$$
2. **Clamped GCD-Product Energy Criterion & Unconditional Coprime Gap Past $\frac{1}{2n}$.** Define the clamped non-zero-zone GCD-product energy
   $$\mathcal{E}_{\mathrm{prod}}^{\mathrm{nz}}(V; \alpha) := \sum_{\substack{1 \le i < j \le n \\ (v_i + v_j)/g_{ij} > n/\alpha}} \frac{g_{ij}^2}{v_i v_j}.$$
   If $\mathcal{E}_{\mathrm{prod}}^{\mathrm{nz}}(V; \alpha) < \frac{7}{6} - \alpha^2 \frac{n-1}{n}$ (which requires $\alpha < \sqrt{7/6} \approx 1.0801$), then $g_V(\frac{\alpha}{2n}) > 0$. In particular, for **every $n \ge 4$** and every shifted pairwise-coprime speed set $V \subset [2n, \infty)$ (or any pairwise-coprime set with $\sum_{i<j} (v_i v_j)^{-1} < \frac{7}{6} - (\frac{21}{20})^2 \frac{n-1}{n}$), one obtains unconditionally
   $$\mathrm{ML}(V) > \frac{21}{40 n} = \frac{1.05}{2n}.$$

---

## 4. Pillar III: Tight-Set Left-Contraction & Structured Latent-Torus Unwrapping at Full LRC

Pillar III directly attacks the two classical obstructions to proving full LRC ($\delta_0 = \frac{1}{n+1}$) on algebraically structured speed sets: (a) **Wall B (Zero-Measure Tight Sets)** where $g_V(\delta_0) = 0$, and (b) **high-multiplicity arithmetic progressions and $D$-dimensional GAPs**.

### Theorem T5 (`HYPOTHESIS`, PR #53) — Exact Infinitesimal Left-Contraction Breaking Tight Zero-Measure Sets

Let $P_{2d+2}(\delta) := \int_{\mathbb{T}} \psi_{2d+2}(M_\delta^{\mathrm{strip}}(t))\,dt$. By T1, the ratio $\delta^{-1} P_{2d+2}(\delta)$ is monotonically non-decreasing in $\delta > 0$. Evaluating its left-hand derivative at $\delta_0$ gives the exact 6-line **Infinitesimal Left-Contraction Inequality** (valid unconditionally for arbitrary multiplicity $M_{\delta_0}^{\mathrm{strip}}$):
$$\mathcal{L}_{2d+2}^-(V; \delta_0) := 1 + P_{2d+2}(\delta_0) - \delta_0 P_{2d+2}'(\delta_0^-) \le g_V(\delta_0) + \delta_0 \bigl(-g_V'(\delta_0^-)\bigr).$$
Because $g_V$ is right-continuous, piecewise linear, and non-increasing, $\mathcal{L}_{2d+2}^-(V; \delta_0) > 0$ implies $g_V(\delta) > 0$ for all $\delta < \delta_0$ sufficiently close to $\delta_0$, and hence by compactness of $\mathbb{T}$,
$$\mathcal{L}_{2d+2}^-(V; \delta_0) > 0 \implies \mathrm{ML}(V) \ge \delta_0,$$
**even when $g_V(\delta_0) = 0$** (isolated lonely points).

- **Corollary T5.1 (`HYPOTHESIS`, PR #53) — All-$n$ Tight Wills Closed Form.** For $V = \{1, 2, \dots, n\}$ and $\delta_0 = \frac{1}{n+1}$, by T2 $\sup M_{\delta_0}^{\mathrm{strip}} \le 2$, so every degree $2d+2 \ge 2$ is bit-exact and equals the positive Farey-neighbor sum:
  $$\mathcal{L}_2^-\!\left(\{1,\dots,n\}; \tfrac{1}{n+1}\right) = \sum_{\substack{1 \le a \le n \\ \gcd(a, n+1) = 1}} \frac{1}{q_L(a)\, q_R(a)} > 0 \qquad (\forall n \ge 1),$$
  where $q_L(a) \equiv a^{-1} \pmod{n+1}$ and $q_R(a) = (n+1) - q_L(a)$. Non-Wills tight sets (e.g., $\{1, 3, 4, 5, 9\}$ with $g_V(1/6) = 0$, $\mathcal{L}_2^- = +3/10$, $\mathcal{L}_4^- = \mathcal{L}_6^- = +2/5$) and high-multiplicity sets (e.g., $\{40, \dots, 49\}$ with $\max M = 9$, $\mathcal{L}_6^- = +0.05964 > 0$) are also certified.

### Theorem T6 (`HYPOTHESIS`, PRs #49, #51) — Window-Peeled Stripped $\mathcal{D}_6$, Farey APs, & $q = 2$ Anchor $\frac{1}{2}$

Partition $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{fast}}$ and choose an open interval $J = (L, R) \subset \mathbb{T}$ disjoint from $\bigcup_{v \in V_{\mathrm{slow}}} B_v(\delta_0)$. Let $K_s(J) = [K_L, K_R] \supseteq J$ be the minimal hull of $s$-dilated stripped intervals of $V_{\mathrm{fast}}$ intersecting $J$, with wing loss $W_s(J) := (L - K_L) + (K_R - R)$. Applying T1 on $K_s(J)$ gives, for every $d \ge 0$ and $s > 1$:
$$g_V(\delta_0; J) \ge \mathcal{D}_{2d+2}^{\mathrm{strip}}(V_{\mathrm{fast}}; J, \delta_0, s) := \frac{(s - 1)|K_s(J)| - \bigl(P_{2d+2}^J(s\delta_0) - s P_{2d+2}^J(\delta_0)\bigr)}{s} - W_s(J).$$

1. **Diophantine Origin & Farey-Modular AP Multiplicity Ceiling (PRs #49, #51).** For an arithmetic progression $V_{\mathrm{fast}} = \{M + a d : 0 \le a < L\}$ ($d \ge 1$), choosing a safe Farey band $J \subset (p/d + \frac{2s\delta_0}{d},\, p/d + \frac{4 - 2s\delta_0}{(L-1)d})$ with $\gcd(p, d) = 1$ enforces $\max_{t \in K_s(J)} M_{s\delta_0}^{\mathrm{strip}}(t) \le 4$, making $\mathcal{D}_4^{\mathrm{strip}}$ and $\mathcal{D}_6^{\mathrm{strip}}$ **bit-exact** ($\psi_6 = \psi_0$).
2. **Doubled-Diameter $q = 2$ Exactness at Anchor $\frac{1}{2}$ (PR #51).** For odd-peeled $V_{\mathrm{slow}}$ and mixed-parity $V_{\mathrm{fast}} \subset [M, M + D]$ with doubled diameter $D \le 2|V_{\mathrm{fast}}|$, the band near anchor $1/2$ ($\tau \in (s\delta_0, \frac{3 - 2s\delta_0}{D})$) splits even and odd residues by $\frac{1}{2}$ mod $1$, keeping $\max M_{s\delta_0}^{\mathrm{strip}} \le 6$ so $\mathcal{D}_6^{\mathrm{strip}}$ remains bit-exact.

### Theorem T7 (`HYPOTHESIS`, PR #52) — Latent-Torus $\mathbb{T}^D$ Unwrapping & Bézout 2D-GAP Exactness

Let $V_{\mathrm{fast}} = \{M + \sum_{k=1}^D a_k d_k : 0 \le a_k < L_k\}$ be a $D$-dimensional Generalized Arithmetic Progression ($D$-GAP). Lifting $t \in \mathbb{T}$ to the latent torus $\theta(t) := (\sigma_1 d_1 t, \dots, \sigma_D d_D t) \in \mathbb{T}^D$ (for signs $\sigma_k \in \{\pm 1\}$), define the carry-clearance margin
$$\Delta_{\min}(t) := \min\!\left\{\theta_D(t),\; \min_{1 \le k \le D-1}\!\left(\theta_k(t) - \sum_{j=k+1}^D (L_j - 1)\theta_j(t)\right),\; 1 - \sum_{j=1}^D (L_j - 1)\theta_j(t)\right\}.$$
Whenever $\Delta_{\min}(t) \ge \frac{s\delta_0}{3}$ throughout a safe sub-band $J$ (with inset $\frac{2s\delta_0}{M}$), the phase map $(a_1, \dots, a_D) \mapsto \sum_k a_k \sigma_k d_k t \pmod 1$ unwraps **monotonically with zero wrap-around carries** across the entire $D$-GAP, forcing the exact universal multiplicity cap
$$\max_{t \in K_s(J)} M_{s\delta_0}^{\mathrm{strip}}(t) \le 6,$$
so $\mathcal{D}_6^{\mathrm{strip}} = \mathcal{D}_0^{\mathrm{strip}}$ bit-exactly. For $D = 2$ with $\gcd(d_1, d_2) = 1$, solving the Bézout congruence $p d_1 \equiv \lfloor d_2 / L_1 \rfloor \pmod{d_2}$ produces an explicit anchor $p/d_2$ certifying 2D-GAPs bit-exactly (verified to $10 \times 10$ plus $V_{\mathrm{slow}} = \{1,2,3,4\}$, $n = 104$, $105$ total runners).

### Theorem T8 (`HYPOTHESIS`, PR #53) — General $D \ge 2$ Cubic $B$-Spline Dual Non-Resonance Existence

For **every dimension $D \ge 2$**, order the steps $d_1, \dots, d_D$ and target the positive-orthant box $\prod_{k=1}^{D-1} [\alpha_k, \beta_k] \subset \mathbb{T}^{D-1}$ of carry-free residues modulo $d_D$. Testing membership with the product of 1D cubic $B$-splines $B_3$ (whose Fourier coefficients are strictly nonnegative and satisfy $\sum_{m \ge 1} |\widehat{B}_3(m)| \le \frac{8}{\pi^4} < \frac{1}{12}$ via the pure-rational bound $\pi > \frac{157}{50} \implies \pi^4 > 96$) yields a 5-line existence theorem: whenever no nontrivial integer relation $\sum_{k=1}^{D-1} m_k d_k \equiv 0 \pmod{d_D}$ occurs with bounded $\ell_1$-weight, there exists an explicit anchor $p/d_D$ with $\Delta_{\min} \ge \frac{s\delta_0}{3}$ on a positive-width band $J$, guaranteeing $\max M_{s\delta_0}^{\mathrm{strip}} \le 6$ and bit-exact $\mathcal{D}_6^{\mathrm{strip}} > 0$ for all sufficiently large base shift $M$.

- **Corollary T8.1 (`HYPOTHESIS`, PR #53) — Geometric-Step Infinite $D$-GAP Family.** Any $D$-GAP whose steps satisfy $d_k > \sum_{j=1}^{k-1} M_j d_j$ automatically avoids all low-weight dual resonances and satisfies full LRC $\mathrm{ML}(V) > \frac{1}{n+1}$ for all large $M$. Explicitly certified bit-exact at full LRC on 3D-GAP $5 \times 4 \times 4$ ($n = 82$, $\max M = 4$) and 4D-GAP $3 \times 3 \times 3 \times 3$ ($n = 82$, $\max M = 6$).

---

## 5. Pillar IV: Zero-Wing Degree-5 Dispersion & Matroid-Rank Stratification at Full LRC

Dilation contraction (Pillars I–III) requires either small multiplicity or structured unwrapping; on unstructured, non-lacunary, flat-ratio speed sets ($v_n / v_1 \to 1$), Pillar IV replaces dilation completely with a **zero-wing, zero-dilation** smooth-window degree-5 Bonferroni dispersion engine.

### Theorem T9 (`HYPOTHESIS`, PR #54) — Zero-Wing Degree-5 Dispersion & Symbolic $\Phi_5(n, k) > \frac{1}{30}$

For every integer $m \ge 0$, the degree-5 truncated Bonferroni polynomial
$$Q_5(m) := 1 - \sum_{r=1}^5 (-1)^{r-1} \binom{m}{r} = \begin{cases} 1 & m = 0, \\ 0 & 1 \le m \le 5, \\ -\binom{m-1}{5} & m \ge 6 \end{cases}$$
satisfies $\mathbf{1}_{m=0} \ge Q_5(m)$ pointwise with **zero dilation and zero wings**.

Replacing each sharp indicator $\mathbf{1}_{B_v(\delta_0)}$ by a 4-fold boxcar spline sandwich $S_{\delta_0, \eta\delta_0}^{\pm}$ ($\eta = \frac{1}{500}$), truncating its Fourier series at $H_n = \lceil 2272 (n+1)^{4/3} \rceil$ (tail error $\le \varepsilon_{\mathrm{tr}} \delta_0$, $\varepsilon_{\mathrm{tr}} = \frac{1}{500}$), and applying the 2-line elementary-symmetric telescoping bound
$$0 \le e_r(U) - \binom{M}{r} \le \sum_{j} D_j \, e_{r-1}(U_{\setminus j}) \qquad (D_j := U_j - L_j \ge 0)$$
eliminates all repeated runner indices identically. Setting $c_u := 2 + \eta + \varepsilon_{\mathrm{tr}} = \frac{501}{250}$, the zero-frequency main term for $k$ fast runners at threshold $\delta_0 = \frac{1}{n+1}$ is
$$\Phi_5(n, k) := 1 - \sum_{r=1}^5 (-1)^{r-1} \binom{k}{r} (c_u \delta_0)^r - \sum_{r \in \{2, 4\}} r \binom{k}{r} (2\eta + 2\varepsilon_{\mathrm{tr}}) \delta_0 (c_u \delta_0)^{r-1}.$$

1. **Symbolic Bivariate Positivity (PR #54).** Writing $k = 2 + a$ and $n = k + b$ ($a, b \ge 0$), the cleared-denominator polynomial $\bigl(\Phi_5(n, k) - \frac{1}{30}\bigr)(n + 1)^5 \in \mathbb{Q}[a, b]$ has **21/21 strictly positive coefficients**, proving
   $$\Phi_5(n, k) > \frac{1}{30} \qquad (\forall\, n \ge 2,\; 0 \le k \le n).$$
2. **Uniform Scale-Invariant $\ell^1$ Fourier Bound.** The 4-fold spline Fourier norm satisfies $A_U(\frac{1}{500}) \le 7.98435 < 8$ uniformly in $n$.

### Theorem T10 (`HYPOTHESIS`, PR #54) — 5-Body Non-Resonance Full-LRC, Flat-Ratio Family, & Windowed Dispersion

1. **Pure-Circle 5-Body Non-Resonance (Theorem 2A).** If $V$ has no nontrivial integer relation $\sum_{j=1}^r m_j v_{i_j} = 0$ with $2 \le r \le 5$ distinct speeds and $1 \le |m_j| \le H_n$, then every non-constant Fourier mode in the degree-5 expansion integrates to $0$ on $\mathbb{T}$, giving unconditionally
   $$g_V\!\left(\frac{1}{n+1}\right) \ge \Phi_5(n, n) > \frac{1}{30} \implies \mathrm{ML}(V) > \frac{1}{n+1}.$$
2. **Explicit Non-Lacunary Flat-Ratio Infinite Family (Corollary 2.1).** For every $n \ge 2$, taking $b_j = (4 H_n + 1)^{j-1}$ ($1 \le j \le n$) and $M = 5 H_n b_n + 1$, the set $V = \{M + b_1, \dots, M + b_n\}$ is $H_n$-non-resonant up to 5-body, satisfies $g_V(\frac{1}{n+1}) > \frac{1}{30}$, and has asymptotically flat speed ratio $v_n / v_1 < 1 + \frac{1}{5 H_n} \to 1$ (e.g., $n = 6 \implies v_6/v_1 = 1 + 6.57 \times 10^{-6}$).
3. **Windowed Dispersion Behind Arbitrary $V_{\mathrm{slow}}$ (Theorem 2B).** On any safe gap $J$ disjoint from $B_{V_{\mathrm{slow}}}(\delta_0)$, weighting by a cubic $B$-spline $W_J$ supported on $J$ yields $\int_J W_J \mathbf{1}_{G_V(\delta_0)} > 0$ whenever the linear-combination separation of $V_{\mathrm{fast}}$ satisfies $\Delta_{\mathrm{lin}} \ge \frac{21 k^{5/4}}{|J|}$ (via the exact rational constant $30 \cdot \frac{8}{3} \cdot \sum c_r = 164{,}992 < 21^4 = 194{,}481$).

### Theorem T11 (`HYPOTHESIS`, PR #55) — Matroid-Rank Stratified Syzygy-Tolerant Dispersion & Rank-Collapse Handoff

Theorem T10 fails as soon as a single low-height 3-AP or 4-quadruplet occurs in $V$. Replacing the all-or-nothing Fourier vanishing test by **exact $\mathbb{Z}$-matroid rank stratification** over $r$-subsets $I \subset V$ ($2 \le r \le 5$) removes this fragility completely.

For each $I \subset V$ ($|I| = r \le 5$), let $\mathrm{rk}_{H_n}(I) \in \{1, \dots, r\}$ be the effective $H_n$-independence rank (the maximum size of a subset of $I$ carrying no nontrivial $H_n$-bounded linear relation). A subset $I$ of rank $s < r$ has its $r$-body expectation bounded by its $s$-body independent minor $(u_0)^s$ (instead of the $r$-body independent value $(u_0)^r$, where $u_0 = c_u \delta_0$). Summing the nonnegative excess over all rank-deficient $r$-subsets defines the **Rank-Stratified Penalty**:
$$\mathcal{L}_{\mathrm{rank}}(V; H_n, \kappa) := \sum_{r=2}^5 \sum_{s=1}^{r-1} N_{r, s}(V; H_n) \, \Delta_{r, s}(n),$$
where $\Delta_{r, s}(n) = u_0^s - u_0^r$ for odd $r$ and $\Delta_{r, s}(n) = u_0^r - r d_g u_0^{r-1}$ (or $u_0^s - u_0^r$ for lower-rank upper bounds) as paired by parity, giving:
- **Pure Circle (Theorem 1A):** $g_V(\frac{1}{n+1}) \ge \Phi_5(n, n) - \mathcal{L}_{\mathrm{rank}}(V; H_n, 1) > \frac{1}{30} - \mathcal{L}_{\mathrm{rank}}$.
- **Safe Window $J$ (Theorem 1B):** $\int_J W_J \mathbf{1}_{G_V(\delta_0)} > \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}$ whenever off-resonant combinations satisfy $\Delta \ge \frac{25 k^{5/4}}{|J|}$ ($60 \cdot \frac{8}{3} \cdot \sum c_r = 329{,}984 < 25^4 = 390{,}625$).

**Unconditional Flat-Ratio Full-LRC Corollaries (PR #55, Corollaries 2.1–2.3):**
1. **100% Partition into Disjoint Exact 4-Body Additive Quadruplets ($v_a + v_b = v_c + v_d$):** $\mathcal{L}_{\mathrm{rank}} < \Phi_5(n, n)$ for **all $n \ge 4$** ($q = \lfloor n/4 \rfloor$ disjoint quadruplets; uniform asymptotic proof for $n \ge 12$ and exact pure-`Fraction` check for $4 \le n \le 11$).
2. **100% Partition into Disjoint Exact 3-APs ($v_a + v_c = 2 v_b$):** $\mathcal{L}_{\mathrm{rank}} < \Phi_5(n, n)$ for **all $n \ge 55$** ($q = \lfloor n/3 \rfloor$ disjoint 3-APs; uniform proof for $n \ge 120$, exact pure-`Fraction` check for $55 \le n \le 119$, sharp honest boundary at $n = 54$).
3. **Linear 2-Body Doubling Budget ($\{v, 2v\}$):** Up to $q \le \lfloor n / 250 \rfloor$ disjoint exact doubling pairs preserve $\mathcal{L}_{\mathrm{rank}} \le 0.02688 < \frac{1}{30}$ for all $n$.
4. **Exact Rank-Collapse Handoff to Pillar III:** When $V$ is a coherent arithmetic progression (e.g., $1 + \{1000 + 29k : 0 \le k \le 18\}$), $\binom{19}{5} = 11{,}628$ 5-subsets collapse to rank $2$, sending $\mathcal{L}_{\mathrm{rank}} = +114.10 \gg \frac{1}{30}$ — precisely triggering Pillar III's Farey-AP band (Theorem T6), which immediately certifies the same set bit-exactly with $\max M = 4$ and $\mathcal{D}_6^{\mathrm{strip}} = +0.000046 > 0$.

---

## 6. Audit of Honest Boundaries, Preserved Refutations, & Master Verification

### 6.1 Preserved Refutations & Sharp Boundaries (`REPRODUCED`)

Per repository evidence discipline, every failed conjecture or sharp threshold discovered during PRs #43–#55 is preserved explicitly:

| Refuted Claim / Sharp Boundary | Source PR | Exact Mechanism & Resolution |
| :--- | :--- | :--- |
| Uniform $s$-averaged dilation $\alpha = 1.05$ universal bound | PR #45 $\to$ PR #46 | Refuted by exact counterexample (`s^{-1}` tail did not cancel); resolved by switching to $s^{-3}$ harmonic measure (T3) and $s^{-4}$ measure (T4). |
| Naive height-density implication "$\rho(V) \le \varepsilon n \implies$ small GCD-product energy" | PR #46/#47 $\to$ PR #50 | Refuted by $W$-rough speed sets, where $\mathcal{E}_{\mathrm{prod}}^{\mathrm{nz}}$ decays slower than $\rho/n$. Kept as Open Bridge A below. |
| Global stripped $\mathcal{D}_6$ on shifted dense blocks $\{100, \dots, 119\}$ | PR #53 | Concentric stripping collapses $q = 1$ at $t = 0$, leaving $\max M^{\mathrm{strip}} = 11 > 6$ globally; resolved by Pillar III window peeling (T6). |
| Flat $Q_5$ on resonant APs and 2D-GAPs | PR #54 | Flat $Q_5$ drops to $-139.69$ on resonant AP anchor $2/29$ and $-2.25$ on resonant 2D-GAP anchor $1/17$; resolved by Pillar III unwrapping (T6–T7). |
| 100% 3-AP partition threshold in T11 Corollary 2.2 | PR #55 | Exact threshold is $n \ge 55$; $n = 54$ is the exact last failing integer under the degree-5 rank penalty. |

### 6.2 Master Pure-`Fraction` Verification Summary (`REPRODUCED`)

Running `python3 -W error research/dec15-master-synthesis-11-theorem-core-lrc/check_master_11_theorem_core_lrc.py` executes all 11 dedicated exact-rational checks (zero floating-point trust in any assertion):

| Check | Core Theorem / Source PRs | Verified Exact Witness & Output |
| :--- | :--- | :--- |
| `T1` | PR #43 Convex Contraction | 2D anisotropic/isotropic monotonicity (`z^2`, `(z-2)_+`, `z^3`) + $\psi_{2d+2}$ identity exact (`m = 0..13`, orders `2, 4, 6`). |
| `T2` | PR #47/#48 Stripping & Farey | `Wills {1..12}` ($\rho = 4.53377$), `Near-Wills {1..19}U{21}` ($\rho = 7.35548$), `Div(360)` ($\rho = 13.50000$): $\rho_{\mathrm{direct}} = \rho_{\mathrm{height}}$, scale invariance, Vertex-Floor, and $\max M^{\mathrm{strip}} \le 2$. |
| `T3` | PR #46/#47 $s^{-3}$ Kernel | Exact telescoping $D(r+1) - D(r)$ for `r = 1..50`; `Wills {1..40}` Zero-Zone ($\alpha = 1.20, \Lambda = 3/2$): $p_{\mathrm{zero}} = 0.75256 > 0.61420$. |
| `T4` | PR #50 $s^{-4}$ Hyperbola | 3-term EM discriminant $< 0$; hyperbola bound exact on `120/120` rational pairs; $e^{7/10} > 2$; shifted coprime `n = 20`: $\mathcal{E}_{\mathrm{prod}} = 0.03505 < 0.11929$. |
| `T5` | PR #53 Left-Contraction | Tight Wills `n = 2..16` bit-exact Farey sum ($g_0 = 0$); tight `{1,3,4,5,9}` $\mathcal{L}_6^- = +2/5$; `HighM {40..49}` ($\max M = 9$) $\mathcal{L}_6^- = +0.05964 > 0$. |
| `T6` | PR #49/#51 Window $\mathcal{D}_6$ | `{1..5}U{101..115}` $\mathcal{D}_6 = \mathcal{D}_0 = +0.003465$ (`mx=3`); AP `1+{1000+29k}` $\mathcal{D}_6 = \mathcal{D}_0 = +0.000046$ (`mx=4`); $q=2$ anchor $1/2$ $\mathcal{D}_6 = \mathcal{D}_0 = +0.001603$ (`mx=5`). |
| `T7` | PR #52 Latent-Torus 2D-GAP | `H4` 2D-GAP $10 \times 10$ ($n = 104$, $105$ total runners, $\delta_0 = 1/105$, $p/d_2 = 69/107$): $\max M = 6 \le 6$, $\mathcal{D}_6 = \mathcal{D}_0 = +0.0000029 \le g_{\mathrm{win}} = 0.0000125$. |
| `T8` | PR #53 Cubic $B$-Spline $D \ge 2$ | $(157/50)^4 > 96 \implies 8/\pi^4 < 1/12$; `3D-GAP 5x4x4` ($n = 82$, `mx=4`, $+0.00000116$) & `4D-GAP 3x3x3x3` ($n = 82$, `mx=6`, $+0.00000018$) bit-exact. |
| `T9` | PR #54 Zero-Wing $Q_5$ & $\Phi_5$ | Symbolic `21/21` positive bivariate coefficients of $(\Phi_5 - 1/30)(n+1)^5$; $A_U(1/500) < 8$; flat & Fejér-triangle $Q_5 > 0$ on Quadratic, Cubic, and `Rand50`. |
| `T10` | PR #54 Flat-Ratio & Windowed | Flat-ratio $n = 6$ ($H_6 = 30{,}424$, $v_6/v_1 = 1 + 6.57 \times 10^{-6}$); windowed exact inequality $164{,}992 < 21^4$. |
| `T11` | PR #55 Rank Stratification | Cor. 2.1 (all $n \ge 4$), Cor. 2.2 (all $n \ge 55$, uniform $n \ge 120$), Cor. 2.3 ($\mathrm{ub} = 0.02688 < 1/30$), AP rank collapse $\mathcal{L}_{\mathrm{rank}} = +114.1 \gg 1/30 \to$ T6 handoff. |

---

## 7. Lean 4 Formalization Blueprint & Exact Open Bridges

### 7.1 Modular Lean 4 Architecture

The 11-theorem core is structured so that algebraic/combinatorial certificates cleanly separate from continuous measure/Fourier lemmas:

| Lean 4 Module | Core Theorems | Proof Ingredients (`Mathlib` Targets) |
| :--- | :--- | :--- |
| `LRC.Core.ConvexContraction` | T1 | Change of variables on $\mathbb{R}^D$, Jensen's inequality (`ConvexOn.map_integral_le`), finite-difference convexity of $\psi_{2d+2}$. |
| `LRC.Core.ConcentricStrip` | T2 | `Nat.gcd` divisibility ordering, interval inclusion, Farey neighbor separation $|a/q - a'/q'| \ge 1/(qq')$. |
| `LRC.Core.AveragedKernels` | T3, T4 | Explicit rational telescoping (`ring`, `field_simp`, `norm_num`), Fubini integration over $s \in [1, \Lambda]$, 3-term Euler–Maclaurin discriminant positivity. |
| `LRC.Core.LeftContraction` | T5 | Left derivative of piecewise-linear convex ratio (`HasDerivWithinAt`), compactness of $\mathbb{T}$ (`IsCompact.exists_isMaxOn`), modular-inverse Farey sum. |
| `LRC.Core.LatentTorusGAP` | T6, T7, T8 | Monotone fractional-part unwrapping ($\Delta_{\min} \ge s\delta_0/3$), Bézout existence (`Nat.gcd_eq_gcd_ab`), 4-fold boxcar / cubic $B$-spline Fourier positivity + `pi_gt_d2` ($\pi > 3.14$). |
| `LRC.Core.Degree5Dispersion` | T9, T10 | Pointwise `Q_5(m) <= 1_{m=0}` (`omega` / `norm_num`), elementary-symmetric telescoping (finite induction), 21-term bivariate polynomial positivity (`positivity`), Fourier orthogonality on $\mathbb{T}$. |
| `LRC.Core.MatroidRankStratification` | T11 | $\mathbb{Z}$-linear independence rank (`Module.finrank` / finite basis extraction), parity-paired $\Delta_{r,s}$ bounds, decidable small-$n$ rational checks ($4 \le n \le 11$, $55 \le n \le 119$). |

### 7.2 Two Exact Remaining Open Bridges to General All-$V$ LRC (`OPEN QUESTION`)

Despite unifying tight zero-measure sets, arbitrary-dimension $D$-GAPs, flat-ratio non-lacunary sets, and 100% 4-quadruplet / 3-AP partitions, **general all-$V$ LRC remains open**. The 11-theorem synthesis isolates the remaining gap into two sharp, falsifiable questions:

1. **Open Bridge A (Past-$\frac{1}{2n}$ Non-Coprime Closure):**
   Prove (or refute) that for an explicit $\alpha \in (1, \sqrt{7/6})$, any speed set $V$ defeating the $s^{-4}$ degree-2 bound ($\overline{\mathcal{D}}_{2,\phi_1}'(V; \frac{\alpha}{2n}; 2) \le 0$) must satisfy $\rho(V) > (1 - \frac{1}{\alpha})n$, closing the past-$\frac{1}{2n}$ vise simultaneously with T2–T4 without needing pairwise coprimality.
2. **Open Bridge B (Full-LRC Rank-Collapse $\to$ Unwrapping / Left-Contraction Inverse Bridge):**
   Prove a quantitative Balog–Szemerédi–Gowers / Freiman-type inverse theorem for the $H_n$-bounded rank penalty: whenever $\mathcal{L}_{\mathrm{rank}}(V; H_n, 1) > \frac{1}{30}$ (so Pillar IV fails on $\mathbb{T}$), $V$ must either (i) contain a dense low-dimensional $D$-GAP admitting a Pillar III carry-free unwrapping band (T6–T8), or (ii) admit a global or window-localized left-contraction certificate $\mathcal{L}_{2d+2}^- > 0$ (T5).

### 7.3 Literature Snapshot (`2026-12-15`) & Uncertainty Statement

- **Literature context (`LITERATURE`, snapshot `2026-12-15`):** LRC was formulated by Wills (1967) and Cusick (1973), proved unconditionally up to $N \le 7$ ($n \le 6$) by Barajas–Serra (2008), up to $N \le 8$ ($n \le 7$) via Rosenfeld (2025) and Trakulthongchai (2025) (with finite-checking reductions from Tao 2018), while general asymptotic bounds stand near $\frac{1}{2n} + \frac{c \log n}{n^2 (\log\log n)^2}$ (Tao 2018) and $\frac{1+c}{2n}$ / gap-improving regimes (Perarnau–Serra 2016; Hu–Jing 2026).
- **What remains uncertain:** All 11 analytic theorem derivations in PRs #43 and #46–#55 remain `HYPOTHESIS` until independently audited by human referees or machine-checked in Lean 4; only the finite-scope symbolic/exact-rational assertions executed by `check_master_11_theorem_core_lrc.py` carry `REPRODUCED` status. Open Bridges A and B remain completely open.
