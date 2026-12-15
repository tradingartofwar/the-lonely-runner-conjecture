# Matroid-Rank Stratified Syzygy-Tolerant Degree-5 Dispersion Theorem, Unconditional Full-LRC for 100% 4-Quadruplet & 3-AP Partitions, and Exact Rank-Collapse Boundary

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$; $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, evaluated directly at **full LRC** $\delta_0 = \frac{1}{n + 1}$ ($\alpha = \frac{2n}{n + 1} \uparrow 2$).

## Claim Status Summary

| Claim | Status | Verification / Notes |
| --- | --- | --- |
| **Theorem 1 (5-Line Matroid-Rank Stratified Degree-5 Dispersion Theorem — Pure Circle 1A & Safe Window 1B):** Replacing PR #54's zero-syzygy requirement with exact dispersion rank $\rho(S) := \max\{|T| : T \subseteq S,\; T \text{ is } (H_n, \Delta)\text{-dispersed}\}$ yields $g_V(\frac{1}{n+1}) \ge \Phi_5(n, n) - \mathcal{L}_{\mathrm{rank}}(V; H_n)$ on $\mathbb{T}$ ($\mathcal{L}_{\mathrm{rank}} \le \frac{1}{30} \implies \mathrm{ML}(V) > \frac{1}{n+1}$, Theorem 1A) and $\int_J W_J \mathbf{1}_{G_V(\delta_0)} \ge \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}}; H_n, \Delta)$ on any safe gap $J$ of $V_{\mathrm{slow}}$ whenever $\Delta \ge \frac{25 k^{5/4}}{|J|}$ (Theorem 1B) | `HYPOTHESIS` | Proof candidate awaiting independent review; pure-rational windowed constant $60 \cdot \frac{8}{3} \cdot \frac{10312}{5} = 329984 < 25^4$ and Windowed Theorem 1B behind `{1, 2, 3}` verified in Checks 1 & 5 (`REPRODUCED`). |
| **Theorem 2 & Corollaries 2.1–2.3 (Syzygy-Rich Flat-Ratio Full-LRC Families Breaking PR #54 Theorem 2A):** Unconditional full LRC $\mathrm{ML}(V) > \frac{1}{n+1}$ for flat-ratio ($v_n/v_1 \to 1$) sets partitioned 100% into $q = \lfloor n / 4 \rfloor$ disjoint exact 4-body additive quadruplets $v_a + v_b = v_c + v_d$ (**all $n \ge 4$**, Cor. 2.1), partitioned 100% into $q = \lfloor n / 3 \rfloor$ disjoint exact 3-APs $v_a + v_b = 2 v_s^*$ (**all $n \ge 55$**, uniform bound $n \ge 120$, Cor. 2.2), and sets with $q \le \lfloor n / 250 \rfloor$ disjoint exact 2-body doubling pairs $\{v, 2v\}$ (Cor. 2.3) | `HYPOTHESIS` | Proof candidate awaiting independent review; exact thresholds (`n >= 4`, `n >= 55` with honest boundary `n = 54`, `q <= n/250`), explicit integer constructions, and direct zero-wing $Q_5$ checks verified in Checks 1–4 (`REPRODUCED`). |
| **Theorem 3 (Circuit-Expansion Bounds & Exact Rank-Collapse Boundary):** Exact bounds on rank counts $(N_{r, t})$ from minimal circuit counts $(\mathcal{Z}_2, \mathcal{Z}_3, \mathcal{Z}_4, \mathcal{Z}_5)$ and proof that **rank-3 collapse** ($\deg_4(T) = \Theta(n)$ or dense AP rank $\le 2$) is the exact boundary separating Dispersion from PR #51–#53 Latent-Torus Unwrapping | `HYPOTHESIS` | Proof candidate awaiting independent review; dense AP rank-collapse (`N_{5,2} = 11628 => L_rank = +114.10 >> 1/30`) & Farey recovery (`D6 = +0.000046, maxM = 4`) verified in Check 6 (`REPRODUCED`). |
| **Theorem 4 (Exact Pure-`Fraction` Verification & Honest Boundaries):** All 6 pure-`Fraction` checks pass under `python3 -W error` in `0.55s` (`0` floating-point trust) | `REPRODUCED` | Independent zero-wing flat & Fejér-triangle $Q_5$ sweeps confirm `0 < Q_5 <= g_win` on 7/7 concrete syzygy-injected sets + windowed `{1,2,3}` realization. |
| **Literature context (snapshot 2026-12-15):** Allikvere (`arXiv:2609.02604`, $N \le 15$); Hu–Jing (`arXiv:2610.23790`, $\mathrm{ML}(V) > \frac{1+c}{2n}$); Barajas–Serra / Dubickas / Perarnau–Serra lacunary LRC | `LITERATURE` | Snapshot as of 2026-12-15; general all-$V$ proof of full LRC remains open. |

---

## 1. Motivation: Lifting PR #54 from Zero Syzygies to Quantitative Syzygy Budgets

PR #54 proved that any $n \ge 2$ speed set $V$ with **zero** nonzero 5-body integer syzygies up to height $H_n = \lceil 2272(n+1)^{4/3}\rceil$ satisfies $g_V(\frac{1}{n+1}) > \frac{1}{30}$ and $\mathrm{ML}(V) > \frac{1}{n+1}$. Yet a single exact additive relation $v_1 + v_2 = v_3 + v_4$ (or $v_1 + v_3 = 2 v_2$, or $v_2 = 2 v_1$) violates the zero-syzygy hypothesis while barely disturbing the distribution of $M_{\delta_0}(t)$!

The exact geometric fix is **matroid-rank stratification**: for any dependent $r$-tuple $S \in \binom{V}{r}$ ($2 \le r \le 5$), we do **not** drop its contribution to a trivial $O(1)$ bound. Instead:
- For **even** $r \in \{2, 4\}$ (positive sign in $Q_5$), we lower-bound $\int \prod_{v \in S} \mathbf{1}_{B(v;\delta_0)} \ge 0$, paying at most $u_0^r \approx (2/n)^r$ regardless of how strongly $S$ collides.
- For **odd** $r \in \{3, 5\}$ (negative sign in $Q_5$), we pick a **largest $(H_n, \Delta)$-dispersed subset** $T \subseteq S$ of size $t = \rho(S) \le r - 1$ and upper-bound $\prod_{v \in S} \mathbf{1}_{B(v;\delta_0)} \le \prod_{v \in T} \mathbf{1}_{B(v;\delta_0)} \le \prod_{v \in T} U_v$, paying only $u_0^t - u_0^r$!

This 5-line stratification immediately tolerates **100% partitions into exact 4-body additive quadruplets** (for every $n \ge 4$), **100% partitions into exact 3-term arithmetic progressions** (for every $n \ge 55$), and **linear budgets of exact 2-body doubling pairs** $\{v, 2v\}$ — while pinpointing **rank collapse** (where many 5-tuples drop to rank $\le 3$, as in APs and dense GAPs) as the exact interface where PR #51–#53's latent-torus unwrapping takes over.

---

## 2. Theorem 1: 5-Line Matroid-Rank Stratified Degree-5 Dispersion Theorem

Fix $n \ge 2$, $\delta_0 := \frac{1}{n + 1}$, $\eta := \varepsilon_{\mathrm{tail}} := \frac{1}{500}$, $H_n := \lceil 2272(n + 1)^{4/3}\rceil$, $u_0 := \frac{501}{250(n + 1)}$, and $d_{\mathrm{gap}} := \frac{2}{250(n + 1)}$, and recall the band-limited 4-fold spline polynomials $U_v(t) \ge \mathbf{1}_{B(v;\delta_0)}(t)$ and $D_v(t) \ge U_v(t) - \mathbf{1}_{B(v;\delta_0)}(t) \ge 0$ and the exact main term $\Phi_5(n, k) > \frac{1}{30}$ of PR #54 Theorem 1.

Given $V_{\mathrm{fast}} \subset \mathbb{Z}_{>0}$ ($|V_{\mathrm{fast}}| = k \le n$) and $\Delta \ge 1$, call a subset $T \subseteq V_{\mathrm{fast}}$ **$(H_n, \Delta)$-dispersed** if every nonzero $h \in [-H_n, H_n]^{|T|} \setminus \{0\}$ satisfies $|\sum_{v \in T} h_v v| \ge \Delta$. For every $S \in \binom{V_{\mathrm{fast}}}{r}$ ($1 \le r \le 5$), define its **dispersion rank**
$$\rho(S) \;:=\; \max\big\{|T| \;:\; T \subseteq S,\;\; T \text{ is } (H_n, \Delta)\text{-dispersed}\big\} \;\in\; \{0, 1, \dots, r\},$$
and set $N_{r, t} := \#\{S \in \binom{V_{\mathrm{fast}}}{r} : \rho(S) = t\}$, $N_r^{\mathrm{dep}} := \sum_{t = 0}^{r - 1} N_{r, t}$, and the **rank-stratified syzygy loss**
$$\mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}};\; H_n, \Delta) \;:=\; N_2^{\mathrm{dep}}(u_0^2 - 2 d_{\mathrm{gap}} u_0) + N_4^{\mathrm{dep}}(u_0^4 - 4 d_{\mathrm{gap}} u_0^3) + \sum_{t = 0}^{2} N_{3, t}(u_0^t - u_0^3) + \sum_{t = 0}^{4} N_{5, t}(u_0^t - u_0^5)$$
(with $N_{r, 0} = 0$ automatically whenever $\min V_{\mathrm{fast}} \ge \Delta$).

### Theorem 1A (Pure-Circle Rank-Stratified Dispersion at Full LRC)
For **every** finite speed set $V \subset \mathbb{Z}_{>0}$ of size $n \ge 2$ ($\Delta = 1$, $k = n$):
$$g_V\!\left(\frac{1}{n + 1}\right) \;\ge\; \Phi_5(n, n) - \mathcal{L}_{\mathrm{rank}}(V;\; H_n, 1) \;>\; \frac{1}{30} - \mathcal{L}_{\mathrm{rank}}(V;\; H_n, 1).$$
In particular, $\mathcal{L}_{\mathrm{rank}}(V;\; H_n, 1) \le \frac{1}{30}$ (or $\mathcal{L}_{\mathrm{rank}} < \Phi_5(n, n)$) unconditionally implies $g_V(\frac{1}{n + 1}) > 0$ and $\mathrm{ML}(V) > \frac{1}{n + 1}$.

### Theorem 1B (Windowed Rank-Stratified Dispersion Behind Arbitrary Slow Sets $V_{\mathrm{slow}}$)
Let $V = V_{\mathrm{slow}} \cup V_{\mathrm{fast}}$ ($|V| = n \ge 2$, $|V_{\mathrm{fast}}| = k \le n$), let $J = (L, R)$ be any safe gap of $V_{\mathrm{slow}}$ equipped with the cubic $B$-spline probability density $W_J(t) = (\frac{4}{|J|}\mathbf{1}_{[-|J|/8, |J|/8]})^{*4}(t - \frac{L + R}{2})$, and set $\Delta \ge \frac{25\,k^{5/4}}{|J|}$ with $\min V_{\mathrm{fast}} \ge \Delta$. Then
$$\int_J W_J(t)\,\mathbf{1}_{G_V(\delta_0)}(t)\,dt \;\ge\; \Phi_5(n, k) - \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}};\; H_n, \Delta) \;>\; \frac{1}{60} - \mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}};\; H_n, \Delta).$$
In particular, $\mathcal{L}_{\mathrm{rank}}(V_{\mathrm{fast}};\; H_n, \Delta) \le \frac{1}{60}$ unconditionally implies $\mathrm{ML}(V) > \frac{1}{n + 1}$.

**Proof.**
Start from $g_V(\delta_0; W) := \int W\,\mathbf{1}_{G_V(\delta_0)} \ge 1 - \sum_{r = 1}^5 (-1)^{r - 1}\sum_{S \in \binom{V_{\mathrm{fast}}}{r}} I_W(S)$, where $I_W(S) := \int W(t)\prod_{v \in S}\mathbf{1}_{B(v;\delta_0)}(t)\,dt$.
- For $r = 1$: every singleton $\{v\}$ is $(H_n, \Delta)$-dispersed ($\min V_{\mathrm{fast}} \ge \Delta$), giving $I_W(\{v\}) \le \int W U_v = u_0 + \mathrm{err}_{\{v\}}$.
- For **even** $r \in \{2, 4\}$: if $\rho(S) = r$, the two-line telescoping inequality of PR #54 Theorem 1 gives $I_W(S) \ge u_0^r - r d_{\mathrm{gap}} u_0^{r-1} - |\mathrm{err}_S|$; if $\rho(S) < r$, trivially $I_W(S) \ge 0$, incurring a deficit of $(u_0^r - r d_{\mathrm{gap}} u_0^{r-1})$ relative to the independent term in $\Phi_5(n, k)$.
- For **odd** $r \in \{3, 5\}$: if $\rho(S) = r$, $I_W(S) \le \int W \prod_{v \in S} U_v = u_0^r + \mathrm{err}_S$; if $\rho(S) = t < r$, choose an $(H_n, \Delta)$-dispersed subset $T \subseteq S$ of size $t$, yielding $I_W(S) \le I_W(T) \le \int W \prod_{v \in T} U_v = u_0^t + \mathrm{err}_T$, incurring a deficit of $(u_0^t - u_0^r)$ relative to $u_0^r$.

For **Theorem 1A** ($W \equiv 1$, $\Delta = 1$), every $(H_n, 1)$-dispersed subset $T$ has $\mathrm{err}_T = 0$ identically, proving $g_V(\frac{1}{n+1}) \ge \Phi_5(n, n) - \mathcal{L}_{\mathrm{rank}}(V; H_n, 1)$ directly.

For **Theorem 1B** ($W = W_J$), since $A_U < 8$, $A_D < 16$, and $|\widehat{W}_J(\xi)| < \frac{8}{3 |J|^4 |\xi|^4}$, every $(H_n, \Delta)$-dispersed $T$ of size $t \le r$ has $|\mathrm{err}_T| \le \frac{8}{3 |J|^4 \Delta^4} 8^t \le \frac{8}{3 |J|^4 \Delta^4} 8^r$, and every dispersed even $r$-tuple adds at most $\frac{8}{3 |J|^4 \Delta^4}(2 r) 8^r$ from the gap term. Summing over all $S \in \binom{V_{\mathrm{fast}}}{r}$ ($1 \le r \le 5$) yields the identical PR #54 Fourier bound $\frac{8}{3 |J|^4 \Delta^4}\cdot\frac{10312}{5} k^5 < \frac{1}{60}$ whenever $\Delta \ge \frac{25 k^{5/4}}{|J|}$ (since $60 \cdot \frac{8}{3} \cdot \frac{10312}{5} = 329984 < 25^4 = 390625$, Check 1). $\square$

---

## 3. Theorem 2: Syzygy-Rich Flat-Ratio Full-LRC Families Breaking PR #54 Theorem 2A

### Corollary 2.1 (100% Partition into Exact 4-Body Additive Quadruplets — All $n \ge 4$)
Fix any $n \ge 4$ and $q \in \{1, \dots, \lfloor n / 4 \rfloor\}$ ($m := n - q \ge 3 q$). Let $b_1 < \dots < b_m$ satisfy $b_{j + 1} > 28 H_n b_j$, choose $q$ pairwise-disjoint triples $a_s < b'_s < c_s$ in $\{1, \dots, m\}$, set $b_s^* := b_{c_s} + b_{b'_s} - b_{a_s} > 0$, choose any shift $M > 15 H_n b_m$, and define
$$V \;:=\; \{M + b_1, \dots, M + b_m\} \;\cup\; \{M + b_1^*, \dots, M + b_q^*\}.$$
Then $V$ has flat ratio $1 < \frac{v_n}{v_1} < 1 + \frac{1}{7 H_n} \to 1$ and contains $q$ exact height-1 4-body syzygies $(M + b_{c_s}) + (M + b_{b'_s}) = (M + b_{a_s}) + (M + b_s^*)$ (breaking PR #54 Theorem 2A), yet for **every $n \ge 4$**,
$$g_V\!\left(\frac{1}{n + 1}\right) \;>\; 0 \quad\Longrightarrow\quad \mathrm{ML}(V) \;>\; \frac{1}{n + 1}.$$

**Proof.**
Suppose $\sum_{x \in S} h_x (M + x) = 0$ with $|S| \le 5$ and $h \in [-H_n, H_n]^{|S|} \setminus \{0\}$. Since $0 < x < 2 b_m$ for all $x$, $|\sum h_x x| < 10 H_n b_m < M$, forcing $\sum h_x = 0$ and $\sum h_x x = 0$. Substituting $b_s^* = b_{c_s} + b_{b'_s} - b_{a_s}$ produces $\sum_{j=1}^m c_j b_j = 0$ with at most $15$ nonzero terms and $|c_j| \le 2 H_n$ (by disjointness of the triples $\{a_s, b'_s, c_s\}$). Since $b_{j+1} > 28 H_n b_j \ge 14(2 H_n) b_j$, every coefficient satisfies $c_j = 0$. By triple disjointness, any $b_s^* \in S$ with $h_{b_s^*} \ne 0$ forces all three of $b_{a_s}, b_{b'_s}, b_{c_s}$ into $S$! Hence $N_2^{\mathrm{dep}} = N_3^{\mathrm{dep}} = 0$, $N_4^{\mathrm{dep}} = q$, $N_{5, 4} = q(n - 4)$, and $N_{5, 1} = N_{5, 2} = N_{5, 3} = 0$ **exactly**. Thus $\mathcal{L}_{\mathrm{rank}}(V; H_n, 1) < q(n - 3) u_0^4 \le \frac{1}{4}\frac{(501/250)^4}{(n+1)^2} < \frac{1}{30}$ for all $n \ge 12$, and $\Phi_5(n, n) > \mathcal{L}_{\mathrm{rank}}$ holds explicitly for all $n = 4..11$ (Check 1). Theorem 1A concludes. $\square$

### Corollary 2.2 (100% Partition into Exact 3-Term Arithmetic Progressions — All $n \ge 55$)
Fix any $n \ge 55$ and $q \in \{1, \dots, \lfloor n / 3 \rfloor\}$ ($m := n - q \ge 2 q$). Let $b_1 < \dots < b_m$ be even integers with $b_{j + 1} > 28 H_n b_j$, choose $q$ pairwise-disjoint pairs $(a_s, c_s)$, inject the exact midpoints $b_s^* := \frac{b_{a_s} + b_{c_s}}{2}$, pick $M > 15 H_n b_m$, and set $V := \{M + b_1, \dots, M + b_m\} \cup \{M + b_1^*, \dots, M + b_q^*\}$. Then $V$ has flat ratio $v_n/v_1 \to 1$ and $q$ exact 3-APs $(M + b_{a_s}) + (M + b_{c_s}) = 2(M + b_s^*)$ (covering **up to 100% of all $n$ runners**!), yet unconditionally satisfies $g_V(\frac{1}{n + 1}) > 0$ and $\mathrm{ML}(V) > \frac{1}{n + 1}$ for **all $n \ge 55$** (uniform 1-line bound for $n \ge 120$).

**Proof.**
Clearing denominators by multiplying $\sum h_x x = 0$ by $2$ gives $|c_j| \le 2 H_n$ with at most $10$ nonzero base terms, so $b_{j+1} > 28 H_n b_j$ forces $c_j = 0$ for all $j$. By pair disjointness, every $b_s^* \in S$ with $h_{b_s^*} \ne 0$ forces both $b_{a_s}, b_{c_s} \in S$. Because two disjoint 3-APs require $6 > 5$ elements, **no** 5-tuple contains two circuits! Hence $N_2^{\mathrm{dep}} = N_{3, 1} = 0$, $N_{3, 2} = q$, $N_4^{\mathrm{dep}} = q(n - 3)$, $N_{5, 4} = q\binom{n - 3}{2}$, and $N_{5, 1} = N_{5, 2} = N_{5, 3} = 0$ **exactly**. Thus $\mathcal{L}_{\mathrm{rank}} < q(u_0^2 + \frac{(n-3)(n-2)}{2} u_0^4) < \frac{C_U^2 + C_U^4/2}{3(n + 1)} < \frac{1}{30}$ for all $n \ge 120$, and $\Phi_5(n, n) > \mathcal{L}_{\mathrm{rank}}$ holds explicitly for every $n = 55..119$ (Check 2). $\square$

### Corollary 2.3 (Linear Budget of Exact 2-Body Doubling Pairs $\{v, 2v\}$)
For any $n \ge 250$ and $1 \le q \le \lfloor n / 250 \rfloor$, let $b_1 < \dots < b_{n - q}$ satisfy $b_{j + 1} > 10 H_n b_j$, and set $V := \{b_1, \dots, b_{n - q}\} \cup \{2 b_1, \dots, 2 b_q\}$. Then $V$ contains $q = \Theta(n)$ exact 2-body doubling syzygies $2 b_s - v_s^* = 0$, yet satisfies $N_{2, 1} = q$, $N_{3, 2} = q(n - 2)$, $N_4^{\mathrm{dep}} \le q\binom{n - 2}{2}$, $N_{5, 4} \le q\binom{n - 2}{3}$, $N_{5, 3} \le \binom{q}{2}(n - 4)$ (5-tuples containing two doubling pairs + 1 element), and $N_{3, 1} = N_{5, 1} = N_{5, 2} = 0$, giving $\mathcal{L}_{\mathrm{rank}} < \frac{C_U^2}{250} + \frac{C_U^4}{1500} + \frac{C_U^3}{125000} \approx 0.02688 < \frac{1}{30}$ and hence $\mathrm{ML}(V) > \frac{1}{n + 1}$ unconditionally (Check 2). $\square$

---

## 4. Theorem 3: Circuit-Expansion Bounds & Exact Rank-Collapse Boundary (`HYPOTHESIS`)

Let $\mathcal{Z}_r(V; H_n)$ denote the number of **minimal** $H_n$-dependent $r$-tuples (circuits of size $r$, $r \in \{2, 3, 4, 5\}$). Every dependent $r$-tuple contains at least one circuit of size $\le r$, yielding the exact combinatorial inequalities:
$$N_{2, 1} = \mathcal{Z}_2, \qquad N_{3, 2} \le \mathcal{Z}_3 + (n - 2)\mathcal{Z}_2, \qquad N_4^{\mathrm{dep}} \le \mathcal{Z}_4 + (n - 3)\mathcal{Z}_3 + \binom{n - 2}{2}\mathcal{Z}_2,$$
$$N_{5, 4} \le \mathcal{Z}_5 + (n - 4)\mathcal{Z}_4 + \binom{n - 3}{2}\mathcal{Z}_3 + \binom{n - 2}{3}\mathcal{Z}_2, \qquad N_{5, 3} \le \sum_{|T| = 3} \binom{\deg_4^{\mathrm{dep}}(T)}{2},$$
where $\deg_4^{\mathrm{dep}}(T)$ is the number of dependent 4-tuples extending the 3-tuple $T$. Consequently:
- As long as $(\mathcal{Z}_2, \mathcal{Z}_3, \mathcal{Z}_4, \mathcal{Z}_5) = (o(n), o(n^2), o(n^3), o(n^4))$ **and** no 3-tuple (or pair) has $\Theta(n)$ dependent extensions (preventing $N_{5, 3} = \Omega(n^3)$ or $N_{5, 2} = \Omega(n^2)$), Theorem 1A certifies $\mathrm{ML}(V) > \frac{1}{n + 1}$ unconditionally!
- Conversely, the **exact obstruction** that breaks Theorem 1A is **rank collapse** — e.g., a dense AP (where every 3-tuple has rank $\le 2$, forcing $N_{5, 2} = \binom{k}{5}$ and $\mathcal{L}_{\mathrm{rank}} \gg 1$) or a dense 3D-GAP (where every 4-tuple has rank $\le 3$, forcing $N_{5, 3} = \binom{k}{5}$), which is **precisely** the structured regime certified bit-exact by PR #51–#53's Latent-Torus Unwrapping!

---

## 5. Theorem 4: Pure-`Fraction` Verification & Honest Rank-Collapse Boundary (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_rank_stratified_syzygy_tolerant_dispersion_lrc.py` pass under `python3 -W error` in `0.55s` with zero floating-point trust:

- **Check 1 (Theorem 1B Constant & Corollary 2.1 All $n \ge 4$):** Verified $329984 < 25^4 = 390625$, uniform Corollary 2.1 bound $0.02386 < \frac{1}{30}$ for all $n \ge 12$, and exact $\Phi_5(n, n) > \mathcal{L}_{\mathrm{rank}}$ for every $n = 4..11$.
- **Check 2 (Corollaries 2.2 & 2.3):** Verified Corollary 2.2 exact sharp threshold `n >= 55` (`n = 54` margin `-0.00096`, `n = 55` margin `+0.00078`, all `n = 55..119` verified explicitly, uniform bound `n >= 120`), and Corollary 2.3 uniform doubling-pair bound `0.02688 < 1/30` for all $q \le \lfloor n / 250 \rfloor$.
- **Check 3 (Explicit Integer Constructions Breaking PR #54 Theorem 2A):** Verified `Construction A` (Cor. 2.1, `n = 8`, 2 exact quadruplets, $v_8/v_1 = 1 + 1.57 \times 10^{-6}$, $\Phi_5 - \mathcal{L}_{\mathrm{rank}} = +0.096151 > 0$) and `Construction B` (Cor. 2.2, `n = 60`, 20 exact 3-APs = 100% of runners, $\Phi_5 - \mathcal{L}_{\mathrm{rank}} = +0.002397 > 0$).
- **Check 4 (Direct Zero-Wing Flat & Fejér-Triangle $Q_5$ on 7 Concrete Syzygy-Injected Sets):** Certified `100%-Quadruplet` (`n = 12, 16, 20`: `flat Q5 = +0.11556, +0.24647, +0.28866`), `100%-3AP` (`n = 12, 18, 24`: `+0.06755, +0.11590, +0.12034`), and `2-Body-Doubled` (`n = 20`, 2 exact `{v, 2v}`: `+0.11335 <= g = 0.15429`).
- **Check 5 (Windowed Theorem 1B Behind `{1, 2, 3}`):** Verified `k = 12` (3 disjoint additive quadruplets behind `{1, 2, 3}`, $|J| = \frac{11}{96}$, $\Delta = 4873$): $\mathcal{L}_{\mathrm{rank}} = 0.005893 < \frac{1}{60}$, with direct concrete check `Q5 = +0.21853 == g`.
- **Check 6 (Honest Rank-Collapse Boundary & Farey Recovery):** On AP `1 + {1000 + 29a : a = 0..18}`, rank collapse yields `N_{5, 2} = 11628 => L_rank = +114.10 >> 1/30`, immediately recovered by PR #51 Farey AP band (`D6 = +0.000046, maxM = 4 <= 4`).

---

## 6. Sharp Open Frontier Question

> **Open Question (Quantitative Balog–Szemerédi–Gowers / Freiman Bridge From Rank Collapse to Latent-Torus Unwrapping):** Theorem 3 shows that the **only** way $\mathcal{L}_{\mathrm{rank}}(V; H_n)$ can fail to certify $\mathrm{ML}(V) > \frac{1}{n + 1}$ is if $V$ suffers **rank collapse** — either large circuit count ($\mathcal{Z}_r = \Omega(n^{r-1})$) or high circuit degree ($\max_{|T|=t} \deg_{t+1}^{\mathrm{dep}}(T) = \Omega(n)$ for some $t \in \{1, 2, 3\}$). Does every such rank-collapsed speed set necessarily contain a large low-dimensional $D$-GAP (or rational box) amenable to PR #52/#53 latent-torus unwrapping, and can the 11-theorem core (PRs #43, #46–#55) be unified into a single referee-/Lean-ready synthesis?
