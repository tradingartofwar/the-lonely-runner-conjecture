# Adversarial Audit #3 & Corrections Record for PRs #102–#107

**Status summary (per `CLAIM_STATUS.md`):**
- **REPRODUCED:** Independent adversarial verification across **18,300+ exact `int`/`Fraction` edge cases** (plus a direct 2D sheared Poisson-summation numerical cross-check to `8.75e-05` relative error) spanning PRs #102, #103, #104, #105, #106, and #107 (`2.60s` under `python3 -W error`) in [`check_audit_3_prs_102_107_lrc.py`](check_audit_3_prs_102_107_lrc.py).
- **HYPOTHESIS (proof corrections & upgrades pending independent human review):** One genuine proof-step correction in PR #104 Theorem 3(2) (with two strictly stronger unified replacements) and four theorem-level clarifications/upgrades across PRs #103, #105, #106, and #107.
- **OPEN QUESTION:** Independent human mathematical review of all analytic proof candidates in PRs #102–#108 remains required before promoting any `HYPOTHESIS` claim to an established proof; the single remaining structural frontier of the Unified Hodge-Dual Zonotope Arch is the small-$g$, $k^* = 1$ bounded-height corner documented in PR #107 Check 6.

---

## 1. Executive Summary of Audit #3 (PRs #102–#107)

Following the precedent of Audit #1 (PR #90, covering PRs #81–#89) and Audit #2 (PR #100, covering PRs #91–#99), this audit independently stress-tests every major theorem across **PRs #102–#107**:

| PR | Audited Core Theorems | Edge Cases Checked | Core Formulas | Corrections / Upgrades Recorded |
|---|---|---:|---|---|
| **PR #102** | Thm 2 (Reisner–Minkowski $\mathcal{Z}_d \ge \frac{1}{d!}\prod \lambda_j^{(1)}$) | `125` skewed & non-primitive $d = 2$ lattices | **CLEAN** | Confirmed valid even for non-primitive index-$g$ sublattices |
| **PR #103** | Thm 1 (Hodge $\mathcal{Z}_{n-1} = \|\mathbf{v}\|_1$), Thm 2(3) (Sparse-Row) | Non-primitive $g\mathbf{v}'$ + unimodular $D=1$ | **CLEAN** | Clarified $\mathcal{Z}_{n-1}(\Lambda(g\mathbf{v}')) = \|\mathbf{v}\|_1 / g$; **Upgrade 1:** unimodular $D=1$ on distinct speeds forces $\mathcal{Z}_d(M) \ge 2d + 1$ |
| **PR #104** | Thm 1 ($B_r(0) < \sqrt{2/r}$), Thm 3(2) ($n$-Fold Measure Cap) | `20` exact Irwin–Hall $r=2..40$ + `45` subsets | **1 PROOF BUG CAUGHT** | **Correction 1:** Refuted Thm 3(2)'s origin-arc proof premise at $i=1, v_1 \ge 2$ (`1/12 > 0` on `{2,3,5}`, `1/8 > 0` on `{2,4,6}`); replaced with two unified bounds valid for ALL $i = 1..n$ |
| **PR #105** | Thm 1B (Disconnected Matroids), Thm 2A ($\frac{1}{4pq}$ Discrepancy) | Non-unimodular $\det=3$ + `504` shifted extreme cases | **CLEAN** | **Upgrade 2:** Thm 2A holds for arbitrary nonzero shifts $\beta$ on $B_q(\delta, \beta)$ as well as $c$ on $E_{p,I}$ |
| **PR #106** | Thm 2(1) (Jensen Fiber Ties), Thm 3 (Exact-1-Hit Totient) | `16,176` exact-int/tie fiber cases + `1,001` odd speeds | **CLEAN** | **Upgrade 3:** Even missing $q \in (\frac{N}{2}, \frac{n+1}{2}]$ yields **0 hits** from ALL odd speeds (Universal Odd-Tail Immunity) |
| **PR #107** | Thm 1 (Ellipsoid Inclusion & 2D Poisson), Thm 2 (Strict Barthe) | `440` sheared directions + direct 2D Poisson (`8.75e-05`) | **CLEAN** | **Upgrade 4:** Global finite-weight Strict-Interior Barthe removes limiting-weight step for BOTH connected & disconnected matroids |

**Zero core formula errors** were found across PRs #102, #103, #105, #106, and #107; **one genuine proof-step slip** in PR #104 Theorem 3(2) was caught by adversarial inspection and cleanly fixed.

---

## 2. Correction #1 — Refutation & Dual Unified Fix of PR #104 Theorem 3(2) at $i = 1, v_1 \ge 2$

### What PR #104 Theorem 3(2) Claimed
PR #104 Theorem 3(2) stated that for $V = \{v_1 < \dots < v_n\}$:
> *"If $v_i \ge 2$ (which holds for all $i \ge 2$, and for $i = 1$ whenever $v_1 \ge 2$), then the origin bad arc $(-\delta/v_i, \delta/v_i)$ of $B_{v_i}(\delta)$ is already covered by $B_{v_j}(\delta)$ for any $v_j < v_i$ ... giving $\mu(G(V_{-i}; \delta)) \le \frac{2(v_i - 1)}{v_i(n + 1)}$."*

### Exact Refutation of the Proof Premise (`REPRODUCED`, Check 2A)
At $i = 1$ (even when $v_1 \ge 2$), **no runner $v_j < v_1$ exists**! Every runner $v_j \in V_{-1}$ has $v_j > v_1$, so its origin bad arc $(-\delta/v_j, \delta/v_j)$ is strictly *smaller* than $(-\delta/v_1, \delta/v_1)$. Explicitly:
- On $V = \{2, 3, 5\}$ ($n = 3, \delta = \frac{1}{4}, v_1 = 2$): $G(V_{-1}; \frac{1}{4}) \cap (-\frac{1}{8}, \frac{1}{8})$ has exact nonzero measure **$\frac{1}{12} > 0$**.
- On $V = \{2, 4, 6\}$ ($n = 3, \delta = \frac{1}{4}, v_1 = 2$): $G(V_{-1}; \frac{1}{4}) \cap (-\frac{1}{8}, \frac{1}{8})$ has exact nonzero measure **$\frac{1}{8} > 0$**.

Thus PR #104's origin-excision proof is valid **strictly for $i \ge 2$** (and PR #104 Check 5A had skipped $i = 1$ because Wills sets have $v_1 = 1$).

### Corrected & Strengthened Replacement (`HYPOTHESIS`, verified `45/45` in Check 2A)
On any minimal counterexample $V = \{v_1 < \dots < v_n\}$ ($n \ge 3$, $\delta = \frac{1}{n+1}$), for **every** $i \in \{1, \dots, n\}$ (including $i = 1$ with BOTH $v_1 = 1$ and $v_1 \ge 2$!):
1. **Unified Origin-Excised Bound:** For $i \ge 2$, $B_{v_1}(\delta) \supseteq (-\delta/v_i, \delta/v_i)$ removes measure $\frac{2\delta}{v_i}$ from $B_{v_i}(\delta)$. For $i = 1$, $B_{v_2}(\delta) \supseteq (-\delta/v_2, \delta/v_2) \subset (-\delta/v_1, \delta/v_1)$ removes measure $\frac{2\delta}{v_2}$ from $B_{v_1}(\delta)$. Unifying both cases gives:
   $$\mu\bigl(G(V_{-i}; \delta)\bigr) \;\le\; \frac{2\bigl(\max(v_i, v_2) - 1\bigr)}{\max(v_i, v_2)\,(n + 1)} \;<\; \frac{2}{n + 1} \qquad (\forall\, i = 1, \dots, n).$$
2. **Universal Positive-Covariance Bound:** For every $i$ and any $j \neq i$, common-start positive covariance (PR #88 / PR #97) gives $\mu(B_{v_i}(\delta) \cap B_{v_j}(\delta)) \ge (2\delta)^2$, whence
   $$\mu\bigl(G(V_{-i}; \delta)\bigr) \;\le\; \mu\bigl(B_{v_i}(\delta) \setminus B_{v_j}(\delta)\bigr) \;\le\; 2\delta(1 - 2\delta) \;=\; \frac{2(n - 1)}{(n + 1)^2} \qquad (\forall\, i = 1, \dots, n),$$
   which is strictly tighter than the origin-excised bound whenever $\max(v_i, v_2) > \frac{n+1}{2}$.

---

## 3. Independent Verification & Four Theorem-Level Upgrades (`REPRODUCED` / `HYPOTHESIS`)

1. **PR #102 & PR #103 Audit + Unimodular Lower Bound Upgrade (Check 1):**
   - Verified PR #102 Thm 2 ($\mathcal{Z}_2(M) \ge \frac{1}{2}\lambda_1^{(1)}\lambda_2^{(1)}$) across **`125/125`** skewed and non-primitive rank-$2$ lattices.
   - Confirmed PR #103 Thm 1 on non-primitive scaled vectors: $\mathcal{Z}_{n-1}(\Lambda(g\mathbf{v}')) = \|\mathbf{v}\|_1 / g$.
   - **Upgrade 1 (Unimodular Distinct-Speed Bound):** In PR #103 Thm 2(3), when $D = 1$ (unimodular max minor) and speeds $v_1, \dots, v_n$ are distinct positive integers, a 2-term identity $1 \cdot v_{i^*} = v_j$ ($i^* \in I_0, j \in J$) is impossible, forcing **$\mathcal{Z}_d(M) \ge 2 d + 1$** unconditionally!
2. **PR #104 Irwin–Hall Exact Check (Check 2B):**
   - Independently computed exact Irwin–Hall central densities $B_r(0) = \frac{1}{(r-1)!}\sum_{j=0}^{r/2-1}(-1)^j\binom{r}{j}(\frac{r}{2}-j)^{r-1}$ in pure `Fraction` arithmetic for ALL even $r \in \{2, 4, \dots, 40\}$, verifying $B_2(0)^2 = 1 = \frac{2}{2}$ and $B_r(0)^2 < \frac{2}{r}$ strictly for all even $r \in [4, 40]$.
3. **PR #105 Audit + Shifted $\frac{1}{4pq}$ Upgrade (Check 3):**
   - **Check 3A:** Explicitly verified PR #105 Thm 1B on a **non-unimodular ($\det = 3$) disconnected direct sum** ($V_1 = \operatorname{span}(2,1)$, $V_2 = \operatorname{span}(1,2)$, $n = 6$, adversarial shifts): exact $\mathbf{x}^* \bmod \mathbb{Z}^2$ achieves $\min_{\text{dist}} = 0.20833 \ge \frac{1}{6} > \frac{1}{7}$.
   - **Check 3B (Upgrade 2):** Verified PR #105 Thm 2A with **arbitrary nonzero shifts $\beta$ on $B_q(\delta, \beta)$** as well as extreme widths $w \in \{\frac{1}{50}, \frac{49}{50}\}$ and radii $\delta \in \{\frac{1}{40}, \frac{19}{40}\}$ across **`504/504`** exact `Fraction` cases ($\le \frac{1}{4pq}$ in every case).
4. **PR #106 Audit + Zero-Hit Odd-Tail Immunity Upgrade (Check 4):**
   - **Check 4A:** Verified PR #106 Thm 2(1) and PR #107 Thm 3 pointwise cap $N_q(v, \delta; u) \le g_v\lceil 2 q_v \delta\rceil$ at **exact integer $2 q_v \delta \in \mathbb{Z}$** and **exact open-arc boundary-tie points** across **`16,176/16,176`** exact `Fraction` cases!
   - **Check 4B (Upgrade 3 — Universal Odd-Tail Immunity):** In PR #106 Thm 3, whenever an even missing $q$ satisfies $\frac{N}{2} < q \le \frac{n+1}{2}$, every odd runner $r$ has $r(q - a)$ odd so $\|r t_{q,a}\|_{\mathbb{T}} \ge \frac{1}{2q} \ge \frac{1}{n+1}$, killing **0** of the $\varphi(q)$ half-integer points — verified against **all `1,001` odd speeds** $1, 3, \dots, 2001$ at $q = 10, n = 20$ (`0` hits!).
5. **PR #107 Direct Analytic Cross-Checks + Global Finite-Weight Unification (Checks 5 & 6):**
   - **Check 5A:** Directly verified Cauchy–Schwarz ellipsoid-to-polytope inclusion across **`440/440`** rational directions on an explicitly sheared ($U = \left(\begin{smallmatrix}1&3\\0&1\end{smallmatrix}\right)$) Gram matrix $M$.
   - **Check 5B:** Directly summed the truncated 2D sheared Fourier series $\sum_{\mathbf{m}} \widehat{g}_{4, L'_M}(\mathbf{m})$ along the sheared ridge (`B = 120`, exact zero-wraparound certified in `Fraction`) and matched exact $g_{4, L'_M}(\mathbf{0}) = \sqrt{\det M}(\frac{4}{L'_M}\cdot\frac{2}{3})^2$ (`307.89320` vs. `307.92014`, relative error **`8.75e-05`**).
   - **Check 6 (Upgrade 4):** Combining component-wise rank-1 exact weights ($w_i = 1/\|\mathbf{c}_i\|^2$) with PR #107 Thm 2 ($\varepsilon = \frac{1}{2(n+1)}$) on every rank-$\ge 2$ connected component yields **finite strictly positive weights $w > 0$** and open margin $\ge \frac{1}{2n(n+1)}$ for **all** $m_{\max}(C) \le \frac{n}{2}$ configurations (connected OR disconnected), completely removing the compactness/limiting-weight step from PR #105 Theorem 1B globally.
