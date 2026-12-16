# Universal Block-Bonferroni Factorization, 100% Doubling / $s$-Wills / $s$-AP Full-LRC Theorems, & Multi-Species Comb Fusion (PR #58)

- **Date:** 2026-12-15
- **Branch:** `research/dec15-block-bonferroni-factorization-lrc`
- **Target:** Advancing **Open Bridge B** beyond PR #55 and PR #57 by lifting zero-wing degree-5 dispersion from individual runners to **arbitrary heterogeneous block partitions** $V = B_1 \sqcup \dots \sqcup B_m$, absorbing all internal multiplicative, Wills, and arithmetic-progression syzygies into single block indicators $X_j = \mathbf{1}_{\bigcup_{v \in B_j} B_v(\delta_0)}$ while fusing with PR #57's Phase-Locked Comb for giant blocks ($p_j > \frac{1}{2}$).
- **Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, leaving $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$.

---

## Claim Status Summary (`CLAIM_STATUS.md`)

| Item | Status | Scope & Basis |
| :--- | :--- | :--- |
| Prior LRC literature (Wills 1967, Cusick 1973, Barajas–Serra 2008, Tao 2018, Rosenfeld 2025, Trakulthongchai 2025) & internal PRs #47, #54–#57 | `LITERATURE` / `HYPOTHESIS` | Snapshot `2026-12-15`; PR #47, #54–#57 analytic proofs remain `HYPOTHESIS`. |
| **Theorem 1** (Universal Heterogeneous Block-Bonferroni Simplex Theorem: $\min \Psi_5 = \frac{1}{16}$ on $[0, \frac{1}{2}]^m$, $\frac{1}{15}$ on $[0, \frac{2}{5}]^m$, $\frac{1}{8}$ for $\Lambda \le \frac{3}{2}$, and smoothed $\Phi_5^{\mathrm{block}} > \frac{1}{25}$ for all $n \ge 1$) | `HYPOTHESIS` | Complete 7-line 2-level reduction proof + exact symbolic univariate polynomial positivity; unreviewed pending independent audit or Lean 4 formalization. |
| **Theorem 2** (Block-Factorized Degree-5 Dispersion Theorem: Commensurable Blocks $b_j \cdot S_j$, General Non-Commensurable Blocks via Product Inclusion-Exclusion, and Giant-Block Fusion with PR #57 Phase-Locked Comb) | `HYPOTHESIS` | Complete analytic proof using Theorem 1 + PR #54/#57 spline bounds. |
| **Theorem 3** (Corollaries 3.1–3.4: 100% Doubling Pairs for all even $n \ge 2$, 100% Dyadic Chains $(s+1)\delta_0$, 100% $s$-Wills Blocks, 100% $s$-APs for all $n \ge 4s$, and Multi-Species Cocktail + Comb Fusion) | `HYPOTHESIS` | Direct corollaries of Theorems 1–2; crushes PR #55's $q \le n/250$ doubling ceiling by 125× and PR #55's $n \ge 55$ 3-AP floor down to $n \ge 12$. |
| **Theorem 4** (6-Check Pure-`Fraction` Verification Suite: symbolic simplex floors, exact block measures, Block-$Q_5$ vs. Runner-$Q_5$ showdown, small-$n$ $s$-AP suite, 80-runner multi-species cocktail + comb, and honest boundaries) | `REPRODUCED` | Executed via `python3 -W error research/dec15-block-bonferroni-factorization-lrc/check_block_bonferroni_factorization_lrc.py` (`6/6` checks pass in `1.35s`, `0` floating-point trust). |
| Automatic partitioning of arbitrary rank-collapsed speed sets into 5-block non-resonant blocks + comb-erased giant blocks | `OPEN QUESTION` | Exact remaining combinatorial decomposition step of Open Bridge B; general all-$V$ LRC remains open. |

---

## 1. Motivation: Why Runner-Level Dispersion Wastes Internal Structure

In PR #55 (Theorem T11), runner-level matroid-rank stratification tolerated up to 100% 4-quadruplets ($n \ge 4$) and 100% 3-APs ($n \ge 55$), but broke down on two fundamental structures:
1. **Dense 2-body multiplicative syzygies:** 100% doubling pairs $\{b_j, 2 b_j\}$ ($q = n/2$) exceeded PR #55's linear budget $q \le n/250$ by a factor of $125\times$ because $N_{3, 2} = q(n-2)$ contributed $\frac{4q}{n} \approx 2 \gg \frac{1}{30}$.
2. **Medium internal blocks ($s$-Wills blocks, $s$-APs with $s \ge 4$):** Runner-level $Q_5$ collapsed deeply negative (`-28.31` on 100% 4-Wills blocks, `-7.99` on 100% 5-APs, Check 3) whenever internal syzygies created high local runner multiplicity $m \ge 6$.

Yet geometrically, **all runners inside a coherent block $B_j$ share a single union bad set** $E_j := \bigcup_{v \in B_j} B_v(\delta_0)$ of measure $p_j = \mu(E_j) \le 2|B_j|\delta_0$ (often strictly smaller by concentric Type-I stripping, e.g., $p_j = 3\delta_0$ instead of $4\delta_0$ for $\{b_j, 2 b_j\}$!). Partitioning $V = B_1 \sqcup \dots \sqcup B_m$ and applying zero-wing degree-5 Bonferroni directly to the **block multiplicity**
$$M_{\mathrm{block}}(t) \;:=\; \sum_{j = 1}^m X_j(t), \qquad X_j(t) := \mathbf{1}_{E_j}(t) \in \{0, 1\},$$
preserves $\{M_{\mathrm{block}} = 0\} = G_V(\delta_0)$ identically while **completely erasing all internal syzygies inside every block $B_j$** and compressing the total bad measure $\Lambda = \sum_{j=1}^m p_j$ strictly below $2$!

---

## 2. Theorem 1: Universal Heterogeneous Block-Bonferroni Simplex Theorem (`HYPOTHESIS`)

For any integer $m \ge 1$ and any vector $p = (p_1, \dots, p_m) \in [0, 1]^m$, define the degree-$r$ alternating elementary-symmetric functional
$$\Psi_r(p) \;:=\; 1 + \sum_{j = 1}^r (-1)^j e_j(p), \qquad e_j(p) := \sum_{1 \le i_1 < \dots < i_j \le m} p_{i_1} \cdots p_{i_j}.$$
For independent Bernoulli variables $Y_j \sim \mathrm{Bern}(p_j)$ with $S = \sum_{j=1}^m Y_j$, one has identically $\Psi_r(p) = \mathbb{E}[1 - \sum_{j=1}^r (-1)^{j-1}\binom{S}{j}]$; in particular:
- $\Psi_2(p) = \mathbb{E}[\mathbf{1}_{S=0} + \binom{S-1}{2}\mathbf{1}_{S \ge 3}] > 0$ and $\Psi_4(p) = \mathbb{E}[\mathbf{1}_{S=0} + \binom{S-1}{4}\mathbf{1}_{S \ge 5}] > 0$ for all $p \in [0, 1)^m$.
- $\Psi_5(p) = \mathbb{E}[Q_5(S)] = \prod_{j=1}^m (1 - p_j) - \sum_{r = 6}^m \binom{r - 1}{5} \mathbb{P}(S = r)$.

### Theorem 1 (Exact Simplex Minima & Smoothed Heterogeneous Floor)
For **every** integer $m \ge 1$ and **every** probability vector $p = (p_1, \dots, p_m) \in [0, P_{\max}]^m$ with $\sum_{j=1}^m p_j \le \Lambda$:
1. **Exact Global Floors:**
   - If $\Lambda = 2$ and $P_{\max} = \frac{1}{2}$, then $\Psi_5(p) \ge \mathbf{\frac{1}{16}}$, with equality if and only if $p$ is a permutation of $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, \frac{1}{2}, 0, \dots, 0)$.
   - If $\Lambda = 2$ and $P_{\max} = \frac{2}{5}$, then $\Psi_5(p) > \mathbf{\frac{1}{15}}$ (strictly exceeding the Poisson limit $1 - 2 + 2 - \frac{4}{3} + \frac{2}{3} - \frac{4}{15} = \frac{1}{15}$).
   - If $\Lambda = \frac{3}{2}$ and $P_{\max} = \frac{1}{2}$, then $\Psi_5(p) \ge \mathbf{\frac{1}{8}}$, with equality uniquely at $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, 0, \dots, 0)$.
2. **Smoothed Spline-Inflated Floor (All $n \ge 1$):** For any spline-inflated upper vector $u \in [0, \frac{1}{2}]^m$ with $\sum_{j=1}^m u_j \le \Lambda_U := \frac{401}{200}$ and total spline gap $\sum_{j=1}^m \varepsilon_j \le \varepsilon_{\mathrm{tot}} := \frac{1}{200}$, the heterogeneous elementary-symmetric telescoping lower bound satisfies unconditionally:
   $$\Phi_5^{\mathrm{block}}(u;\; \varepsilon) \;:=\; \Psi_5(u) - \sum_{r \in \{2, 4\}} \sum_{j=1}^m \varepsilon_j\, e_{r-1}(u_{\setminus j}) \;\ge\; \frac{3}{50} - \varepsilon_{\mathrm{tot}}\!\left(\Lambda_U + \frac{\Lambda_U^3}{6}\right) \;=\; 0.04326\ldots \;>\; \mathbf{\frac{1}{25}}.$$

**Proof (7-Line 2-Level Reduction + Symbolic Positivity).**
1. **Boundary Reduction:** Since $\frac{\partial \Psi_5}{\partial p_i} = -\Psi_4(p_{\setminus i}) < 0$ on $[0, 1)^m$, every global minimizer on $[0, P_{\max}]^m \cap \{\sum p_j \le \Lambda\}$ satisfies $\sum_{j=1}^m p_j = \Lambda$.
2. **2-Variable Affine Slide:** For any two coordinates $p_i, p_j$, moving $(p_i, p_j) \mapsto (p_i + t, p_j - t)$ yields the exact identity
   $$\Psi_5(\dots, p_i + t, p_j - t, \dots) - \Psi_5(p) \;=\; -t(p_i - p_j + t)\,\Psi_3(p_{\setminus \{i, j\}}).$$
   If a global minimizer $p^*$ has two distinct strictly interior coordinates $0 < p_i < p_j < P_{\max}$, first-order optimality at $t = 0$ forces $-(p_i - p_j)\Psi_3(p^*_{\setminus\{i, j\}}) = 0$, hence $\Psi_3(p^*_{\setminus\{i, j\}}) = 0$. Consequently the quadratic term vanishes identically as well, so $\Psi_5$ is **constant** along the entire segment $(p_i + t, p_j - t) \in [0, P_{\max}]^2$. Sliding $t$ until one coordinate hits $\{0, P_{\max}\}$ preserves the global minimum and strictly decreases the number of interior coordinates.
3. **2-Level Normal Form:** By finite induction, a global minimizer exists of the form $p^* = (P_{\max}^a,\; q^b,\; 0^{m-a-b})$ with $a \in \{0, 1, \dots, \lfloor \Lambda / P_{\max} \rfloor\}$, $R := \Lambda - a P_{\max}$, $q = R/b$, and $b \ge b_{\min} := \lceil R / P_{\max} \rceil$.
4. **Symbolic Univariate Certification:** Multiplying $\Psi_5(P_{\max}^a, (R/b)^b) - c_{\mathrm{target}}$ by $b^5$ produces a degree-5 polynomial $P_a(b) \in \mathbb{Q}[b]$. Shifting to $u := b - b_{\min} \ge 0$, every coefficient of $P_a(u + b_{\min})$ is verified **nonnegative** in exact pure-`Fraction` arithmetic across all $a$ for all four parameter triples $(\Lambda, P_{\max}, c_{\mathrm{target}}) \in \{(2, \frac{1}{2}, \frac{1}{16}),\; (2, \frac{2}{5}, \frac{1}{15}),\; (\frac{3}{2}, \frac{1}{2}, \frac{1}{8}),\; (\frac{401}{200}, \frac{1}{2}, \frac{3}{50})\}$ (Check 1).
5. **Heterogeneous Telescoping:** Using $e_{r-1}(u_{\setminus j}) \le \frac{\Lambda_U^{r-1}}{(r-1)!}$ for $r \in \{2, 4\}$ gives $\sum_j \varepsilon_j(e_1(u_{\setminus j}) + e_3(u_{\setminus j})) \le \varepsilon_{\mathrm{tot}}(\Lambda_U + \Lambda_U^3/6) < 0.01675$, leaving $\frac{3}{50} - 0.01675 > \frac{1}{25}$. $\square$

---

## 3. Theorem 2: Block-Factorized Degree-5 Dispersion & Giant-Block Comb Fusion (`HYPOTHESIS`)

Let $V = B_1 \sqcup \dots \sqcup B_m$ be a disjoint partition of $V$ ($|V| = n$, $\delta_0 = \frac{1}{n+1}$) with $E_j = \bigcup_{v \in B_j} B_v(\delta_0)$ and $p_j = \mu(E_j)$.

### Theorem 2 (Block-Factorized Dispersion — Commensurable, General, & Comb-Fused)
- **Part 2A (Commensurable Multi-Block Partition $B_j = b_j \cdot S_j$):** Suppose each block has the commensurable form $B_j = b_j \cdot S_j$ ($S_j \subset \mathbb{Z}_{>0}$) with exact periodic union $\mathcal{U}(S_j; \delta_0) = \bigsqcup_{\nu=1}^{c_j} (a_\nu, b_\nu) \subset \mathbb{T}$ of measure $p_j \le \frac{1}{2} - \frac{1}{2000}$. Smoothing each of the $c_j$ intervals by a 4-fold boxcar spline of half-width $\eta_j = \frac{\delta_0}{2400 c_j}$ and truncating its Fourier series at $H_j = \lceil C_0 c_j (n+1)^{4/3} \rceil$ produces $L_j^{\mathrm{tr}}(b_j t) \le \mathbf{1}_{E_j}(t) \le U_j^{\mathrm{tr}}(b_j t)$ with frequencies exclusively in $\mathbb{Z} b_j$ and $\sum_{j=1}^m \mathbb{E}[U_j^{\mathrm{tr}} - L_j^{\mathrm{tr}}] \le \frac{1}{200}$. Whenever the base set $\{b_1, \dots, b_m\}$ has no nontrivial 5-body relation $\sum_{r=1}^5 h_r b_{j_r} = 0$ with $|h_r| \le H_{\max}$, **every cross-block product integrates identically to the product of expectations**, yielding by Theorem 1:
  $$g_V\!\left(\frac{1}{n+1}\right) \;\ge\; \Phi_5^{\mathrm{block}} \;>\; \frac{1}{25} \quad\Longrightarrow\quad \mathrm{ML}(V) \;>\; \frac{1}{n+1}.$$
- **Part 2B (General Non-Commensurable Blocks via Product Inclusion-Exclusion):** For arbitrary blocks $B_j$ of sizes $s_j = |B_j|$ with $p_j \le \frac{1}{2} - \frac{1}{200}$, defining $U_j^{\mathrm{raw}} := 1 - \prod_{v \in B_j}(1 - U_v)$ and $L_j^{\mathrm{raw}} := 1 - \prod_{v \in B_j}(1 - L_v)$ using PR #54's per-runner splines ($\eta = \varepsilon_{\mathrm{tr}} = \frac{1}{1200}$) and truncating each factor at $H_n'$ satisfies pointwise $L_j^{\mathrm{tr}} \le \mathbf{1}_{E_j} \le U_j^{\mathrm{tr}}$ with total gap $\sum_{j=1}^m \mathbb{E}[U_j^{\mathrm{tr}} - L_j^{\mathrm{tr}}] \le (2\eta + 4\varepsilon_{\mathrm{tr}})\sum s_j \delta_0 < \frac{1}{200}$ and Fourier frequencies strictly inside $\mathrm{span}_{H_n'}(B_j)$. Whenever $B_1, \dots, B_m$ are **5-block non-resonant** ($\sum_{r=1}^5 \xi_{j_r} \ne 0$ for nonzero $\xi_{j_r} \in \mathrm{span}_{H_n'}(B_{j_r})$), Theorem 1 yields $g_V(\frac{1}{n+1}) > \frac{1}{25}$ unconditionally.
- **Part 2C (Giant-Block Fusion with PR #57 Phase-Locked Comb):** If $V = V_{\mathrm{giant}} \sqcup B_1 \sqcup \dots \sqcup B_m$ contains one or more giant phase-lockable cores $V_{\mathrm{giant}}$ with $p_{\mathrm{giant}} > \frac{1}{2}$ (which violate Theorem 1's $P_{\max} = \frac{1}{2}$ hypothesis), erasing $V_{\mathrm{giant}}$ first via PR #57's Phase-Locked Comb $\mu_{\mathbf{M}}$ and applying Part 2A/2B to the remaining blocks $B_1, \dots, B_m$ (all having $p_j \le \frac{1}{2}$) against $\mu_{\mathbf{M}}$ yields $\int \mathbf{1}_{G_V(\delta_0)}\,\mu_{\mathbf{M}} > 0$ whenever cross-block mod-$\Lambda_{\mathbf{M}}$ frequencies stay separated from $\Lambda_{\mathbf{M}}$ by $\Delta$.

---

## 4. Theorem 3: Unconditional Full-LRC Infinite Families Crushing PR #55 Ceilings (`HYPOTHESIS`)

- **Corollary 3.1 (100% Partition into Exact 2-Body Doubling Pairs $\{b_j, 2 b_j\}$, All Even $n \ge 2$):**
  For any even $n = 2m \ge 6$ (with $n = 2, 4$ established in literature) and any 5-body $H_{\max}$-non-resonant bases $b_1 < \dots < b_m$ (including flat-ratio $b_m/b_1 \to 1$), $V = \bigsqcup_{j=1}^m \{b_j, 2 b_j\}$ has exact block measure $p_j = 3\delta_0 \le \frac{3}{7} < \frac{1}{2}$ and compressed total mass $\Lambda = \frac{3n}{2(n+1)} < \frac{3}{2}$, giving by Theorem 1 ($\frac{1}{8}$ floor) and Theorem 2A:
  $$g_V\!\left(\frac{1}{n+1}\right) \;>\; \frac{1}{10} \quad\Longrightarrow\quad \mathrm{ML}(V) \;>\; \frac{1}{n+1}.$$
  This increases PR #55 Corollary 2.3's doubling-pair capacity ($q \le n/250$) by **$125\times$** to **100% of all runners**.
- **Corollary 3.2 (100% Dyadic Chains & 100% $s$-Wills Blocks):**
  1. For dyadic chains $S_j = \{1, 2, 4, \dots, 2^{s-1}\}$, concentric Type-I stripping yields exact block measure $p_j = (s + 1)\delta_0$ (verified $s = 4 \implies 5\delta_0$, $s = 5 \implies 6\delta_0$, Check 2), compressing $\Lambda = \frac{s+1}{s}\frac{n}{n+1} < 1 + \frac{1}{s}$.
  2. For $s$-Wills blocks $B_j = b_j \cdot \{1, 2, \dots, s\}$ ($n = m s$, $m \ge 4$), $\Lambda(s)$ compresses monotonically from $1.5000$ ($s = 2$) to $1.3333$ ($s = 4$) and $1.2448$ ($s = 10$), asymptotically approaching $\frac{12}{\pi^2} \approx 1.2159$ — certifying **100% $s$-Wills partitions** unconditionally at full LRC via Theorem 2A!
- **Corollary 3.3 (100% Partition into Fixed-Length $s$-APs — All $s \ge 3$, All $n \ge 4s$):**
  For any fixed $s \ge 3$ and any $m \ge 4$ ($n = m s \ge 4 s$), $p_j \le \frac{2s}{ms + 1} < \frac{1}{2}$, so any 5-block non-resonant collection of $m$ disjoint $s$-APs (including flat ratio $v_n/v_1 \to 1$) satisfies full LRC $\mathrm{ML}(V) > \frac{1}{n+1}$ unconditionally by Theorem 2B — improving PR #55 Cor. 2.2 from $s = 3, n \ge 55$ to **all $s \ge 3$ and all $n \ge 4 s$** ($n \ge 12$ for 3-APs!).
- **Corollary 3.4 (Heterogeneous Multi-Species Cocktail):**
  Theorem 2C simultaneously certifies speed sets mixing a giant unstructured cluster ($p_0 > \frac{1}{2}$), doubling pairs, $s$-Wills blocks, $s$-APs, and singleton dispersed speeds in one pass (verified at $n = 80$, 81 total runners, Check 5).

---

## 5. Theorem 4: Pure-`Fraction` Verification & Honest Failure Boundaries (`REPRODUCED`)

Executing `python3 -W error research/dec15-block-bonferroni-factorization-lrc/check_block_bonferroni_factorization_lrc.py` passes all 6 checks in `1.35s` (`0` floating-point trust):

| Check | Target | Verified Pure-`Fraction` Output |
| :--- | :--- | :--- |
| **1** | Symbolic Simplex Theorem | Exact univariate polynomial positivity for all $a$ at $b_{\min}$ proving $\frac{1}{16}$ ($P_{\max} = \frac{1}{2}, \Lambda \le 2$), $\frac{1}{15}$ ($P_{\max} = \frac{2}{5}, \Lambda \le 2$), $\frac{1}{8}$ ($P_{\max} = \frac{1}{2}, \Lambda \le \frac{3}{2}$), and smoothed $\Lambda_U = \frac{401}{200}$ net $= 0.04326 > \frac{1}{25}$. |
| **2** | Commensurable Measures | Exact $\mu(\mathcal{U}(S; \delta_0))/\delta_0$: `{1,2}=3`, `{1,2,3}=13/3`, `{1,2,3,4}=16/3`, dyadic `{1,2,4,8}=5`, `{1..16}=6`; $s$-Wills compression $\Lambda = 1.5000 \to 1.3333 \to 1.2448$. |
| **3** | Block-$Q_5$ vs. Runner-$Q_5$ | **3A** 100% Doubling ($n=30$): Runner `+0.02598` vs. Block **`+0.20345`** (`g = 0.20874`). **3B** 100% 4-Wills ($n=40$): Runner **`-28.312`** vs. Block **`+0.19539`** (`g = 0.24561`). **3C** 100% 5-APs ($n=40$): Runner **`-7.987`** vs. Block **`+0.56454 == g`**. |
| **4** | Small-$n$ 100% $s$-AP Suite | All 7 cases beat PR #55's $n \ge 55$ floor bit-exactly: 3-APs ($n=12, 18, 24$: `+0.094, +0.125, +0.131`), 4-APs ($n=16, 24$: `+0.073, +0.113`), 5-APs ($n=20, 30$: `+0.073, +0.102`). |
| **5** | Multi-Species Cocktail + Comb | `n = 80` (81 total runners: 40-runner arbitrary cluster + 5 doubling pairs + 4 three-Wills + 3 four-APs + 6 singletons): `35` comb teeth cleared, `maxM_blk = 4`, **`comb_BlockQ5 = +0.51015 == g`**. |
| **6** | Honest Failure Boundaries | **6A:** $p = (0.9999, 0.2^5)$ ($\sum p = 1.9999 < 2$) gives $\Psi_5 = -0.000287 < 0$, proving $P_{\max} \le \frac{1}{2}$ is load-bearing (giant blocks require PR #57 comb). **6B:** Cross-block resonance $\{b, 2b\} + \{3b, 6b\} \to b\{1, 2, 3, 6\}$ compresses exact measure $6\delta_0 \to 5\delta_0$. |

---

## 6. Remaining Open Question (`OPEN QUESTION`)

Combining PR #57 (Phase-Locked Combs for giant blocks $p_j > \frac{1}{2}$) with PR #58 (Universal Block-Bonferroni for arbitrary small/medium blocks $p_j \le \frac{1}{2}$) reduces Open Bridge B to a single sharp structural decomposition question: does every arbitrary speed set $V$ of size $n$ admit a partition $V = V_{\mathrm{giant}} \sqcup B_1 \sqcup \dots \sqcup B_m$ where $V_{\mathrm{giant}}$ is cleared by $O(1)$ phase-locked combs (or Pillar III unwrapping/left-contraction) and the blocks $B_1, \dots, B_m$ (with $p_j \le \frac{1}{2}$) have low cross-block matroid-rank penalty $\mathcal{L}_{\mathrm{block}} < \frac{1}{25}$?
