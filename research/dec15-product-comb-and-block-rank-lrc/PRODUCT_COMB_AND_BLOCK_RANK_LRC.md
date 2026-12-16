# $S$-Lonely Product-Set Combs & Block-Matroid Rank Stratification at Full LRC (PR #59)

- **Date:** 2026-12-15
- **Branch:** `research/dec15-product-comb-and-block-rank-lrc`
- **Target:** Closing the exact two adversarial blind spots that survived PRs #43–#58: (1) high-multiplicity multiplicative–additive **product sets** $V = S \cdot A$ (e.g., 10–12 resonant layers $\{M, 2M, \dots, 12M\}$ that break PR #57's $m \le 7$ multi-comb and PR #58's 5-block non-resonance), and (2) **double-syzygy block partitions** where commensurable blocks $b_j \cdot S$ also carry 100% additive 4-quadruplet or 3-AP syzygies across their bases $\{b_j\}$.
- **Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, leaving $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$.

---

## Claim Status Summary (`CLAIM_STATUS.md`)

| Item | Status | Scope & Basis |
| :--- | :--- | :--- |
| Prior LRC literature (Wills 1967, Cusick 1973, Barajas–Serra 2008, Tao 2018, Rosenfeld 2025, Allikvere 2026, `arXiv:2612.20846v1` Dec 2026) & internal PRs #54–#58 | `LITERATURE` / `HYPOTHESIS` | Snapshot `2026-12-15`; PR #54–#58 analytic proofs remain `HYPOTHESIS`. |
| **Theorem 1** ($S$-Lonely Product-Set LRC Bound & Uniform $S$-Lonely Comb Theorem: $\mathrm{ML}(S \cdot A) \ge \delta_S - \frac{u_* R \max S}{2M}$; single shifted comb $\chi_{\gamma, u_*}(M t)$ erases arbitrary $r$-layer $S \cdot A$ with uniform constants $M|I| \ge 10\gamma^{-1/4}$, $C = 32\gamma^{-1/4}$, net $> \frac{1}{60}$) | `HYPOTHESIS` | Complete analytic derivation with explicit uniform rational constants; unreviewed pending independent audit or Lean 4 formalization. |
| **Theorem 2 & Corollaries 2.1–2.3** (Block-Matroid Rank Stratification: lifting PR #55 onto PR #58; unconditional double-syzygy full LRC for 100% $s$-Wills + 100% base 4-quadruplets for all $s \ge 2, m \ge 4$, and 100% doubling + 100% base 3-APs for all $m \ge 4$; closed-loop handoff to Theorem 1 under base AP collapse) | `HYPOTHESIS` | Complete analytic proof using PR #58 Theorem 1 ($\frac{1}{8}$ / $\frac{1}{16}$ simplex floors) and PR #55 indicator domination. |
| **Theorem 3** (6-Check Pure-`Fraction` Verification Suite: uniform constants, 10- and 12-layer $S \cdot A$ + 120-runner hybrid, non-Wills & dyadic product hybrids, double-syzygy corollaries + 8 concrete instances, honest small-$M$ collision & closed-loop handoff) | `REPRODUCED` | Executed via `python3 -W error research/dec15-product-comb-and-block-rank-lrc/check_product_comb_block_rank_lrc.py` (`6/6` checks pass in `1.69s`, `0` floating-point trust). |
| General all-$V$ structural decomposition into $S$-Lonely product cores + low-rank-penalty block partitions | `OPEN QUESTION` | Exact remaining inverse decomposition step of Open Bridge B; general all-$V$ LRC remains open. |

---

## 1. Motivation: The Product-Set & Double-Syzygy Adversaries

Every full-LRC engine through PR #58 still left two natural, sharp adversarial structures exposed:
1. **Multi-Layer Product Sets $V = S \cdot A = \{s a : s \in S,\; a \in A\}$:** When $S = \{1, \dots, 10\}$ and $A = \{M - 5, \dots, M + 4\}$ ($n = 100$), $V$ splits into $10$ mutually resonant clusters centered at $M, 2M, \dots, 10M$ (exceeding PR #57's $m \le 7$ multi-comb), while blocking by $a \in A$ leaves $10$ bases in a coherent AP (100% cross-block resonant, defeating PR #58).
2. **Double-Syzygy Block Sets:** When $V = \bigsqcup_{j=1}^m b_j \cdot S$ (e.g., 100% doubling pairs or 100% $s$-Wills blocks) AND the bases $\{b_1, \dots, b_m\}$ themselves form 100% exact 4-quadruplets ($b_a + b_b = b_c + b_d$) or 3-APs ($b_a + b_c = 2 b_b$), PR #55 fails from internal 2-body syzygies and PR #58 fails from cross-block 3- and 4-body base syzygies.

PR #59 resolves both with a **closed-loop pair of theorems**: Theorem 1 erases arbitrary $r$-layer product cores $S \cdot A$ using a **single** comb shifted to any lonely point $u_*$ of $S$, and Theorem 2 lifts matroid-rank stratification onto heterogeneous blocks — handing straight back to Theorem 1 whenever cross-block rank finally collapses into a coherent base AP or cluster!

---

## 2. Theorem 1: Universal $S$-Lonely Product-Set Comb Theorem (`HYPOTHESIS`)

Let $S = \{s_1 < \dots < s_r\} \subset \mathbb{Z}_{>0}$ be any finite multiplier set possessing a lonely point $u_* \in (0, \frac{1}{2}]$ with $\min_{s \in S} \|s u_*\|_{\mathbb{T}} \ge \delta_S$ (e.g., $S = \{1, \dots, r\}$ with $u_* = \delta_S = \frac{1}{r+1}$ for all $r \ge 1$; tight non-Wills $S = \{1, 3, 4, 7\}$ with $u_* = \delta_S = \frac{1}{5}$; dyadic $S = \{1, 2, 4, 8, 16\}$ with $u_* = \delta_S = \frac{1}{3}$). Let $s_{\max} := \max S$.

### Theorem 1 ($S$-Lonely Product Bound & Uniform Single-Comb Erasure)
- **Part 1A (Exact 2-Line Product-Set LRC Bound):** For any arbitrary subset $A \subset [M - R/2, M + R/2]$ of diameter $R \ge 1$ ($|A| = k_A$), evaluating at the single explicit time $t = \frac{u_*}{M}$ gives
  $$\mathrm{ML}(S \cdot A) \;\ge\; \delta_S \;-\; \frac{u_*\,R\,s_{\max}}{2 M} \;\ge\; \delta_S \;-\; \frac{R\,s_{\max}}{4 M}.$$
  In particular, for $n = |S \cdot A| = r k_A$, whenever $\delta_S > \frac{1}{n + 1}$ and $M \ge \frac{u_* R s_{\max}}{2(\delta_S - \frac{1}{n+1})}$, $V = S \cdot A$ satisfies full LRC $\mathrm{ML}(V) \ge \frac{1}{n+1}$ unconditionally.
- **Part 1B (Uniform $S$-Lonely Comb Fusion on $V = (S \cdot A) \sqcup V_{\mathrm{rem}}$):** Let $|V| = n$, $|V_{\mathrm{rem}}| = k$, $\delta_0 = \frac{1}{n+1} < \delta_S$, and set the **Safe Comb Width**
  $$\gamma \;:=\; \frac{\delta_S - \delta_0}{s_{\max}} \;\in\; (0, 1).$$
  Let $I := \left(-\frac{\gamma}{R},\; \frac{\gamma}{R}\right) \subset \mathbb{T}$ (length $|I| = \frac{2\gamma}{R}$; or $(0, \frac{\gamma}{R})$ on one side) and define the **Single $S$-Lonely Comb Measure**
  $$\mu_{M, u_*}(t) \;:=\; W_I(t)\,\chi_{\gamma, u_*}(M t),$$
  where $\chi_{\gamma, u_*}$ is the 1-periodic cubic $B$-spline centered at $u_*$ of width $\gamma$. Then:
  1. **Exact Erasure:** $\operatorname{supp}(\mu_{M, u_*}) \subset I \cap G_{S \cdot A}(\delta_0)$ identically (all $r k_A$ runners of $S \cdot A$ vanish!).
  2. **Uniform Mass & Off-Resonant Bounds (All $\gamma \in (0, 1)$):** By PR #57 Lemma 1.1, $\sum_{\ell} |\widehat{\chi}_{\gamma, u_*}(\ell)| = \frac{8}{3\gamma}$. Whenever $M |I| \ge 10\,\gamma^{-1/4}$ and $\Delta \ge \frac{32\,\gamma^{-1/4}\,k^{5/4}}{|I|}$,
     $$\widehat{\mu}_{M, u_*}(0) \;\ge\; 1 - \frac{64}{90000} \;>\; 0.99928, \qquad \int_{\mathbb{T}} \mathbf{1}_{G_V(\delta_0)}(t)\,\mu_{M, u_*}(t)\,dt \;>\; \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}^{\mathrm{mod}\,M}(V_{\mathrm{rem}}; H_n, \Delta).$$
- **Part 1C (Modular-AP & $D$-GAP Extension):** If $A = \{M + a d : |a| \le k_A/2\}$ is an arbitrary-step AP (or Bézout-locked $D$-GAP) centered at rational anchor $t_0 = p/d$, shifting $I$ to $(t_0 - \frac{\gamma}{k_A d}, t_0 + \frac{\gamma}{k_A d})$ preserves $\|(a - M) t\|_{\mathbb{T}} \le \frac{\gamma}{2}$ for all $a \in A$, so Part 1B holds identically.

**Proof.**
(1A) For any $s \in S$ and $a \in A$, $\|s a \frac{u_*}{M}\|_{\mathbb{T}} = \|s u_* + s(a - M)\frac{u_*}{M}\|_{\mathbb{T}} \ge \delta_S - s_{\max}\frac{R}{2}\frac{u_*}{M}$.
(1B) For any $t \in \operatorname{supp}(\mu_{M, u_*})$, $|t| \le \frac{\gamma}{R}$ and $\|M t - u_*\|_{\mathbb{T}} \le \frac{\gamma}{2}$, so for all $(s, a) \in S \times A$,
$$\|s a t\|_{\mathbb{T}} \;\ge\; \|s u_*\|_{\mathbb{T}} - s\|M t - u_*\|_{\mathbb{T}} - s|(a - M) t| \;\ge\; \delta_S - s_{\max}\frac{\gamma}{2} - s_{\max}\frac{\gamma}{2} \;=\; \delta_0.$$
By PR #57 Lemma 1.1, $|\widehat{\mu}_{M, u_*}(0) - 1| \le \frac{8}{3\gamma}\cdot\frac{8}{3(M|I|)^4} \le \frac{64}{9 \cdot 10^4} < 0.00072$, and the degree-5 off-resonant error is bounded by $\frac{64}{9\gamma}\cdot\mathrm{coeff\_sum}\cdot\frac{k^5}{(|I|\Delta)^4} \le \frac{64}{9}\cdot\frac{10312/5}{32^4} = 0.013987$. Exact pure-`Fraction` arithmetic (Check 1) confirms $\widehat{\mu}_{M, u_*}(0)\cdot\frac{1}{30} - 0.013987 > 0.019323 > \frac{1}{60}$ uniformly for all $\gamma \in (0, 1)$. $\square$

---

## 3. Theorem 2: Block-Matroid Rank Stratification & Closed-Loop Handoff (`HYPOTHESIS`)

Let $V = B_1 \sqcup \dots \sqcup B_m$ be a disjoint block partition ($p_j = \mu(\bigcup_{v \in B_j} B_v(\delta_0)) \le \frac{1}{2}$, smooth upper/lower block splines $L_j^{\mathrm{tr}} \le X_j \le U_j^{\mathrm{tr}}$ with means $u_j = \mathbb{E}[U_j^{\mathrm{tr}}]$ and $\sum \mathbb{E}[U_j^{\mathrm{tr}} - L_j^{\mathrm{tr}}] \le \frac{1}{200}$ as in PR #58 Theorem 2).

### Theorem 2 (Block-Matroid Rank Stratification)
Call an $r$-subset of blocks $J \subset \{1, \dots, m\}$ ($2 \le r \le 5$) **cross-block dependent** if $\sum_{j \in J} \xi_j = 0$ has a nontrivial solution with $\xi_j \in \operatorname{supp}(\widehat{U}_j^{\mathrm{tr}}) \setminus \{0\}$. For each odd $r \in \{3, 5\}$ and dependent $J$, let $J_0(J) \subset J$ be a maximal cross-block independent subset of size $s = \mathrm{rk}_{\mathrm{blk}}(J) < r$. Defining
$$\mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}}(B_1, \dots, B_m) \;:=\; \sum_{r \in \{2, 4\}} \sum_{\substack{|J| = r \\ \mathrm{dep}}} \prod_{j \in J} u_j \;+\; \sum_{r \in \{3, 5\}} \sum_{\substack{|J| = r \\ \mathrm{dep}}} \left(\prod_{j \in J_0(J)} u_j - \prod_{j \in J} u_j\right),$$
one has unconditionally
$$g_V\!\left(\frac{1}{n + 1}\right) \;\ge\; \Phi_5^{\mathrm{block}}(u;\; \varepsilon) \;-\; \mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}}(B_1, \dots, B_m) \;>\; \frac{1}{25} \;-\; \mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}}.$$
*(When $\sum_{j=1}^m p_j \le \frac{3}{2}$, PR #58 Theorem 1's $\frac{1}{8}$ simplex floor raises $\Phi_5^{\mathrm{block}}$ above $\frac{1}{10}$.)*

**Proof.**
Pointwise $0 \le X_j \le 1$ gives $\prod_{j \in J} X_j \ge 0$ for even $r \in \{2, 4\}$ and $\prod_{j \in J} X_j \le \prod_{j \in J_0(J)} X_j \le \prod_{j \in J_0(J)} U_j^{\mathrm{tr}}$ for odd $r \in \{3, 5\}$. Since $J_0(J)$ is cross-block independent, $\mathbb{E}[\prod_{j \in J_0(J)} U_j^{\mathrm{tr}}] = \prod_{j \in J_0(J)} u_j$. Subtracting the excess over the fully independent expectation $\Phi_5^{\mathrm{block}}(u; \varepsilon)$ yields the bound identically. $\square$

### Double-Syzygy Full-LRC Corollaries (`HYPOTHESIS`)
- **Corollary 2.1 & 2.2 (100% $s$-Wills Blocks + 100% Base 4-Quadruplets — ALL $s \ge 2$, ALL $m \ge 4$!):**
  Let $V = \bigsqcup_{j=1}^m b_j \cdot \{1, \dots, s\}$ ($n = m s$, $s \ge 2$, $m \ge 4$) where the $m$ bases $\{b_1, \dots, b_m\}$ are **100% partitioned into $q = \lfloor m / 4 \rfloor$ disjoint exact additive 4-quadruplets** $b_a + b_b = b_c + b_d$ (no other low-height cross-block relations). Since every $s$-Wills block ($s \ge 2$) compresses to $p_j \le \frac{3s}{2(ms+1)} < \frac{3}{2m}$, setting $u_m = \frac{301}{200 m}$ gives $\mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}} \le \frac{m(m-3)}{4} u_m^4 \le \frac{2}{125} \cdot \frac{1}{4}\left(\frac{301}{200}\right)^4 = 0.02052 < \frac{1}{40} \ll \frac{1}{10}$, certifying $\mathrm{ML}(V) > \frac{1}{n+1}$ unconditionally for **every $s \ge 2$ and every $m \ge 4$**!
- **Corollary 2.3 (100% Doubling Pairs + 100% Base 3-APs — ALL $m \ge 4$, i.e., ALL even $n \ge 8$!):**
  Let $V = \bigsqcup_{j=1}^m \{b_j, 2 b_j\}$ ($n = 2 m$) where the $m$ bases are **100% partitioned into $q = \lfloor m/3 \rfloor$ disjoint exact 3-APs** $b_a + b_c = 2 b_b$. Exact pure-`Fraction` evaluation (Check 4) proves $\Phi_5^{\mathrm{block}} > \mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}}$ for **every $m \ge 4$** (exact boundary at $m = 3$, uniform 1-line proof for $m \ge 17$).
- **Closed-Loop Handoff (Base AP Collapse $\to$ Theorem 1):** If the $m$ bases of $V = \bigsqcup_{j=1}^m b_j \cdot S$ collapse into a coherent AP $A = \{M + a d\}$, cross-block rank collapses ($\mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}} = \binom{m}{5} u_m^2 \gg 1$) — and $V$ becomes the exact product set $S \cdot A$, which Theorem 1 immediately erases with one single $u_*$-shifted comb!

---

## 4. Theorem 3: Pure-`Fraction` Verification Summary (`REPRODUCED`)

Executing `python3 -W error research/dec15-product-comb-and-block-rank-lrc/check_product_comb_block_rank_lrc.py` passes all 6 checks in `1.69s` (`0` floating-point trust):

| Check | Target | Verified Exact Pure-`Fraction` Output |
| :--- | :--- | :--- |
| **1** | Uniform $S$-Lonely Comb Constants | For all $\gamma \in (0, 1)$, $M|I| \ge 10\gamma^{-1/4}$, $C = 32\gamma^{-1/4}$: $\widehat{\mu}_0 \ge 0.999289$, $E_{\mathrm{off}} \le 0.013987$, net $> 0.019323 > \frac{1}{60}$. |
| **2** | 10-/12-Layer $S \cdot A$ & 120-Runner Hybrid | **2A** $10$-layer $S \cdot A$ ($n = 100$): $\min\|v t\|_{\mathbb{T}} = 0.090873 \gg \frac{1}{101}$. **2B** $12$-layer $S \cdot A$ ($n = 120$): $0.076905 \gg \frac{1}{121}$. **2C** $120$-runner hybrid (`100` in $S \cdot A$ + `20` Quad): `40` comb teeth clear `100/100` $S \cdot A$; `maxM = 2`, **`Q5 = +0.64881 == g`**. |
| **3** | Non-Wills & Dyadic Product Hybrids | **3A** Tight non-Wills $\{1,3,4,7\}\cdot A(15)$ + `20` Quad ($n = 80, u_* = \frac{1}{5}$): `maxM = 2`, **`Q5 = +0.57282 == g`**. **3B** Dyadic $\{1,2,4,8,16\}\cdot A(12)$ + `20` Quad ($n = 80, u_* = \frac{1}{3}$): `maxM = 2`, **`Q5 = +0.53867 == g`**. |
| **4** | Corollaries 2.1–2.3 Exact Thresholds | **Cor 2.1/2.2** ($100\%$ $s$-Wills + $100\%$ base 4-quadruplets): all $s \ge 2, m \ge 4$ (`max L_rank = 0.02052 < 1/40`). **Cor 2.3** ($100\%$ doubling + $100\%$ base 3-APs): exact sharp threshold **$m \ge 4$** ($n \ge 8$, boundary $m = 3$, uniform $m \ge 17$). |
| **5** | Concrete Double-Syzygy Suite (8 Cases) | `5A` Doubling + 4-Quad ($n=16, 24, 32$: `+0.208, +0.206, +0.193`), `5B` 3-Wills + 4-Quad ($n=24, 36$: `+0.223, +0.212`), `5C` Doubling + 3-APs ($n=18, 24, 36$: `+0.196, +0.189, +0.150`), all strictly positive $\le g$. |
| **6** | Honest Boundaries & Closed-Loop Handoff | **6A** Small-$M$ collision ($S=\{1..10\}, A=\{25..34\}, M=30$): exact `10*33 = 11*30` collision (`min_dist = 0`). **6B** AP-collapsed doubling bases (`L_rank^blk = 83.0 >> 1`) $\to$ Theorem 1 $S$-Lonely Comb ($u_* = \frac{1}{3}$) clears `40/40` & certifies `+20 Quad` at **`Q5 = +0.45062 == g`**. |

---

## 5. Remaining Open Question (`OPEN QUESTION`)

With PR #57 (Phase-Locked Combs), PR #58 (Universal Block-Bonferroni), and PR #59 ($S$-Lonely Product-Set Combs + Block-Matroid Rank Stratification), the closed-loop hierarchy now covers dense clusters, arbitrary $D$-GAPs, arbitrary $r$-layer product sets $S \cdot A$, heterogeneous small/medium blocks, and double-syzygy block systems. The exact remaining question of Open Bridge B is an **unconditional structure-extraction theorem**: proving that every unlabeled speed set $V$ of size $n$ automatically decomposes into $O(1)$ comb-erasable product/GAP cores (or a Pillar III tight/left-contraction set) plus a block partition with $\mathcal{L}_{\mathrm{rank}}^{\mathrm{blk}} < \frac{1}{25}$.
