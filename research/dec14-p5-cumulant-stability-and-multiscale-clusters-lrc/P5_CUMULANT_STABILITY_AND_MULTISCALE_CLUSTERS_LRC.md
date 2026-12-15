# Centered-Cumulant Stability of $P_5^*$, Non-Divisibility Lacunary Measure Theorem ($\lambda \ge 69$), and Multiscale Antipodal Cluster Closure

**Date:** 2026-12-14  
**Conventions:** $N = n + 1$ total runners; stationary reference runner $0$ and $k = n$ positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$; full Lonely Runner Conjecture (LRC) threshold $\delta_0 = \frac{1}{n + 1}$; bad-event indicators $X_v(t) = \mathbf{1}_{\{\|v t\| < \delta\}}$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $p = 2\delta_0$, $N_{\delta_0}(t) = \sum_{v \in V} X_v(t)$, and lonely Lebesgue measure $g(V; \delta_0) = \mathbb{P}(N_{\delta_0} = 0)$.

## Claim Status Summary

- **Theorem 1 (Exact Centered-Cumulant Decomposition & Collision-Energy Stability of $P_5^*$):** `HYPOTHESIS` (self-contained algebraic identity valid for every $n \ge 3$ and every speed set $V \subset \mathbb{Z}_{>0}$; awaiting independent review; verified identically against independent breakpoint integrals in Check 1 & Check 4).
- **Theorem 2 (Total-Variation Recursion & Non-Divisibility Lacunary Measure Theorem, $\lambda \ge 69$ for all $n \ge 3$):** `HYPOTHESIS` (self-contained elementary real-analysis proof with zero divisibility assumption, zero Fourier series, and zero $\pi$; awaiting independent review; verified symbolically and numerically in Check 2 & Check 3).
- **Theorem 3 (Multiscale High-Additive-Energy Antipodal Cluster / GAP Closure):** `HYPOTHESIS` (self-contained inductive closed-interval proof covering arbitrary $m$-scale cluster unions where $P_5^*$ fails; awaiting independent review; verified in exact `Fraction` up to $m = 5$, $n = 25$, $\max V > 10^{11}$ in Check 5).
- **Checks 1–6 (Exact Pure-`Fraction` Verifications & Three-Pillar Complementarity):** `REPRODUCED` (Python stdlib `fractions.Fraction`, zero floats in any certificate, zero $\pi$; `python3 -W error check_p5_cumulant_stability_and_clusters_lrc.py` passes in `1.60s`).
- **Literature context (snapshot date 2026-12-14):** `LITERATURE` — Wills (1967), Cusick (1973), Bienia et al. (1998), Barajas–Serra (2008), Pandey (2009), Dubickas (2011), Perarnau–Serra (2016), Tao (2018), Rosenfeld (2025) for LRC and lacunary speed sequences (note: Pandey 2009 proves existence of a lonely time for $\lambda \ge 2$ and Perarnau–Serra 2016 improves to $1 + O(\frac{\log n}{n})$ via nested-interval / Lovász Local Lemma arguments; our Theorem 2 contributes a **15-line single-polynomial degree-5 moment proof** giving a **non-decaying Lebesgue measure floor** approaching $\frac{1}{9}$); prior branches PR #36 (`bb9f97a`) for the dissociated $\frac{1}{9}$ floor and PR #39 (`b705938`) for the Forest-Component Hankel Sieve $\mathcal{H}_3^{(T)}$ on divisibility chains.

---

## 1. Strategic Architecture: Three-Pillar Structural Complementarity

To move toward the structure of a general all-$n$ LRC proof, we isolate **three complementary structural regimes** for an arbitrary speed set $V \subset \mathbb{Z}_{>0}$:

1. **Pillar 1 — Low-Collision / Generic / Non-Divisibility Lacunary Sets (Theorems 1–2 below):** Controlled by the fixed universal degree-5 polynomial $P_5^*(N_{\delta_0}) = (1 - N_{\delta_0})(1 - \frac{1}{2}N_{\delta_0} + \frac{1}{18}N_{\delta_0}^2)^2$, whose exact centered-cumulant defect stays strictly below $\frac{1}{9}$ whenever 2–5-body centered joint moments are small (including every non-divisibility lacunary sequence with $v_{i+1} / v_i \ge 69$).
2. **Pillar 2 — Multiplicative / Divisibility-Rich Sets (PR #39):** Controlled by the scalar degree-3 Forest-Component Hankel Sieve $\mathcal{H}_3^{(T)}$, proving an explicit $\frac{1}{2q - 1}$ floor on bounded-ratio divisibility chains and certifying smooth and near-tight sets.
3. **Pillar 3 — High-Additive-Energy, Doubling-Free Multiscale Clusters / GAPs (Theorem 3 below):** Controlled by nested antipodal closed intervals $I_1 \supseteq I_2 \supseteq \dots \supseteq I_m$ across separated scales, directly certifying sets such as $\{1..5\} \cup \{61..65\}$ where Pillar 1 ($P_5^*$) fails negatively (`-0.094470`).

---

## 2. Theorem 1: Exact Centered-Cumulant Decomposition & Collision-Energy Stability of $P_5^*$

Define the fixed universal degree-5 polynomial
$$P_5^*(N) \;:=\; (1 - N)\!\left(1 - \frac{1}{2} N + \frac{1}{18} N^2\right)^2.$$
For every integer $N \ge 0$, $P_5^*(0) = 1$ and $P_5^*(N) \le 0$ for all $N \ge 1$ (with exact roots at $N = 1, 3, 6$). Expanding in the binomial basis $\binom{N}{r}$ yields
$$P_5^*(N) \;=\; \sum_{r = 0}^{5} c_r \binom{N}{r}, \qquad (c_0, c_1, c_2, c_3, c_4, c_5) = \left(1,\; -1,\; \frac{77}{81},\; -\frac{23}{27},\; \frac{2}{3},\; -\frac{10}{27}\right).$$

For any $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, $\delta_0 = \frac{1}{n + 1}$, $p = 2\delta_0$, and any subset $J \subseteq V$ of size $s \ge 2$, define the **centered $s$-body joint moment**
$$\Gamma_J(V; \delta_0) \;:=\; \mathbb{E}\!\left[\prod_{v \in J} (X_v - p)\right].$$

**Theorem 1 (`HYPOTHESIS`).** *For every integer $n \ge 3$ and every speed set $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ at $\delta_0 = \frac{1}{n + 1}$:*
1. *(Exact centered-cumulant identity):*
   $$g(V; \delta_0) \;\ge\; \mathcal{H}_5(V; \delta_0) \;\ge\; \mathbb{E}[P_5^*(N_{\delta_0})] \;=\; \mathbb{E}_{\mathrm{ind}}[P_5^*(N)] + \sum_{s = 2}^{\min(5, n)} W_s(n) \sum_{\substack{J \subseteq V \\ |J| = s}} \Gamma_J(V; \delta_0),$$
   *where $\mathbb{E}_{\mathrm{ind}}[P_5^*(N)] := \sum_{r=0}^{\min(5,n)} c_r \binom{n}{r} p^r$ and $W_s(n) := \sum_{r=s}^{\min(5,n)} c_r \binom{n - s}{r - s} p^{r - s}$.*
2. *(Exact dissociated baseline $> \frac{1}{9}$):* *Setting $m = n - 3 \ge 0$,*
   $$\mathbb{E}_{\mathrm{ind}}[P_5^*(N)] \;=\; \frac{9 m^5 + 192 m^4 + 1508 m^3 + 5976 m^2 + 11728 m + 8832}{81 (m + 4)^5},$$
   *which equals $\frac{23}{216}$ at $n = 3$ and satisfies $\mathbb{E}_{\mathrm{ind}}[P_5^*(N)] > \frac{1}{9}$ strictly for every $n \ge 4$.*
3. *(Exact $O(1)$ global weight bounds):* *For every $n \ge 5$, writing $u = \frac{1}{n + 1} \in (0, \frac{1}{6}]$,*
   $$W_2(u) = \frac{7}{81} + \frac{46}{27} u - \frac{584}{81} u^2 + \frac{800}{27} u^3, \quad W_3(u) = -\frac{7}{27} + \frac{4}{3} u - \frac{400}{27} u^2, \quad W_4(u) = -\frac{2}{27} + \frac{100}{27} u, \quad W_5(u) = -\frac{10}{27},$$
   *and hence uniformly for all $n \ge 5$:*
   $$0 < \frac{7}{81} \le W_2(n) \le \frac{224}{729}, \qquad |W_3(n)| \le \frac{109}{243}, \qquad |W_4(n)| \le \frac{44}{81}, \qquad |W_5(n)| = \frac{10}{27}.$$
4. *(Collision-energy stability criterion):* *For every $n \ge 4$, if $\sum_{s=2}^{\min(5, n)} |W_s(n)| \sum_{|J| = s} |\Gamma_J(V; \delta_0)| < \frac{1}{9}$, then $g(V; \delta_0) > 0$.*

*Proof.*
1. Writing $X_v = p + (X_v - p)$, expanding $\prod_{v \in I} X_v = \sum_{J \subseteq I} p^{|I| - |J|} \prod_{v \in J} (X_v - p)$, and taking expectations (noting $\mathbb{E}[X_v - p] = 0$, so $|J| = 1$ terms vanish identically) gives
   $$\mathbb{E}\!\left[\binom{N_{\delta_0}}{r}\right] = \sum_{|I| = r} \mathbb{E}\!\left[\prod_{v \in I} X_v\right] = \binom{n}{r} p^r + \sum_{s = 2}^{r} \binom{n - s}{r - s} p^{r - s} \sum_{|J| = s} \Gamma_J(V; \delta_0),$$
   because each $J$ of size $s$ lies in exactly $\binom{n - s}{r - s}$ subsets $I$ of size $r$. Multiplying by $c_r$ and summing over $r = 0, \dots, 5$ gives Part 1.
2. Direct algebraic simplification of $\sum_{r=0}^5 c_r \binom{n}{r} (\frac{2}{n+1})^r$ yields the stated numerator; subtracting $9(m + 4)^5$ leaves $12 m^4 + 68 m^3 + 216 m^2 + 208 m - 384$, which equals $+120 > 0$ at $m = 1$ ($n = 4$) and is strictly increasing for $m \ge 1$.
3. Expanding $\binom{n - s}{k} p^k = \frac{1}{k!} \prod_{j=0}^{k-1} (2 - 2(s + 1 + j) u)$ produces the four exact polynomials $W_s(u)$. For $W_2$, $W_2'(u) = \frac{2}{81}(69 - 584 u + 3600 u^2)$ has discriminant $584^2 - 4 \cdot 69 \cdot 3600 = -652544 < 0$, so $W_2$ is strictly increasing on $\mathbb{R}$, bounded on $(0, \frac{1}{6}]$ by $[W_2(0), W_2(\frac{1}{6})] = [\frac{7}{81}, \frac{224}{729}]$. For $W_3$, the concave quadratic peaks at $u^* = \frac{9}{200}$ with $W_3(u^*) = -\frac{619}{2700} < 0$, so $|W_3(u)|$ on $(0, \frac{1}{6}]$ attains its maximum at $u = \frac{1}{6}$, equal to $\frac{109}{243}$. $W_4(u)$ is linear from $-\frac{2}{27}$ at $u = 0$ to $+\frac{44}{81}$ at $u = \frac{1}{6}$, and $W_5$ is constant.
4. Follows directly from Parts 1–2 via the triangle inequality. $\square$

---

## 3. Theorem 2: Total-Variation Recursion & Non-Divisibility Lacunary Measure Theorem ($\lambda \ge 69$)

For any positive integers $v_1 < v_2 < \dots < v_s$ (**with zero divisibility assumptions**) and $0 < \delta \le \frac{1}{4}$, set $f_j(x) := \mathbf{1}_{\{\|x\| < \delta\}} - 2\delta$, $h_k(t) := \prod_{j=1}^k f_j(v_j t)$, $I_k := \int_0^1 |h_k(t)|\,dt$, and $T_k := \operatorname{TV}_{\mathbb{T}}(h_k)$ (the sum of absolute jump magnitudes of the piecewise-constant periodic function $h_k$ on $\mathbb{T}$).

**Lemma 2a (Total-Variation & Integration-by-Parts Recursion — `HYPOTHESIS`).**
$$I_1 = 4\delta(1 - 2\delta) < 4\delta, \qquad T_1 = 2 v_1,$$
*and for every $k \ge 2$:*
$$T_k \;\le\; 2 v_k I_{k-1} + 2 T_{k-1}, \qquad I_k \;\le\; 4\delta I_{k-1} + \frac{\delta}{v_k} T_{k-1}, \qquad \left|\Gamma_{\{v_1, \dots, v_k\}}\right| \;\le\; \frac{\delta}{v_k} T_{k-1}.$$

*Proof.*
1. **Integration by parts on $\mathbb{T}$:** Let $F_k(t) := \int_0^t f_k(v_k u)\,du$. Because $f_k$ has mean $0$ and period $1$, $F_k$ is continuous and $\frac{1}{v_k}$-periodic with $\|F_k\|_\infty = \frac{\delta(1 - 2\delta)}{v_k} < \frac{\delta}{v_k}$. For any piecewise-constant periodic $G$ on $\mathbb{T}$ with jumps $\Delta_j = G(x_j^+) - G(x_j^-)$, integrating by parts on each constancy interval and regrouping by $x_j$ gives $\int_0^1 G(t)\, f_k(v_k t)\,dt = -\sum_j F_k(x_j)\,\Delta_j$, hence
   $$\left|\int_0^1 G(t)\, f_k(v_k t)\,dt\right| \;\le\; \|F_k\|_\infty \cdot \operatorname{TV}_{\mathbb{T}}(G) \;\le\; \frac{\delta}{v_k} \operatorname{TV}_{\mathbb{T}}(G).$$
   Taking $G = h_{k-1}$ proves $|\Gamma_{\{v_1, \dots, v_k\}}| \le \frac{\delta}{v_k} T_{k-1}$.
2. **Bound on $I_k$:** Write $|f_k(x)| = \mu_{|f|} + (1 - 4\delta) f_k(x)$ where $\mu_{|f|} = 4\delta(1 - 2\delta) < 4\delta$. Since $\operatorname{TV}_{\mathbb{T}}(|h_{k-1}|) \le \operatorname{TV}_{\mathbb{T}}(h_{k-1}) = T_{k-1}$ (reverse triangle inequality), applying Step 1 to $G = |h_{k-1}|$ gives
   $$I_k = \mu_{|f|} I_{k-1} + (1 - 4\delta) \int_0^1 |h_{k-1}(t)|\, f_k(v_k t)\,dt \;\le\; 4\delta I_{k-1} + \frac{\delta}{v_k} T_{k-1}.$$
3. **Bound on $T_k$:** For any periodic piecewise-constant $h$ and any uniform grid $t_r = \frac{r + \alpha}{v_k}$ ($r = 0, \dots, v_k - 1$), on each interval $J_r = [t_r, t_{r+1}]$ of length $\frac{1}{v_k}$, every $t \in J_r$ satisfies $|h(t_r^-)| - |h(t)| \le \operatorname{Var}^-_{J_r}(|h|)$ (total downward variation of $|h|$ on $J_r$). Integrating over $J_r$, multiplying by $v_k$, and summing over $r = 0, \dots, v_k - 1$ gives
   $$\sum_{r=0}^{v_k - 1} |h(t_r^-)| \;\le\; v_k \int_0^1 |h(t)|\,dt + \operatorname{Var}^-_{\mathbb{T}}(|h|) \;=\; v_k \int_0^1 |h(t)|\,dt + \frac{1}{2} \operatorname{TV}_{\mathbb{T}}(|h|),$$
   since $\operatorname{Var}^+_{\mathbb{T}}(|h|) = \operatorname{Var}^-_{\mathbb{T}}(|h|) = \frac{1}{2}\operatorname{TV}_{\mathbb{T}}(|h|)$ by periodicity. At every jump point $x$, $|h_{k-1}(x^+) f_k(v_k x^+) - h_{k-1}(x^-) f_k(v_k x^-)| \le |h_{k-1}(x^+) - h_{k-1}(x^-)| \cdot |f_k(v_k x^+)| + |h_{k-1}(x^-)| \cdot |f_k(v_k x^+) - f_k(v_k x^-)|$. Since $|f_k| \le 1$ and $f_k(v_k \cdot)$ has two grids of $v_k$ unit jumps ($\alpha = \pm\delta$), summing over all jumps gives $T_k \le T_{k-1} + 2(v_k I_{k-1} + \frac{1}{2} T_{k-1}) = 2 v_k I_{k-1} + 2 T_{k-1}$. $\square$

**Lemma 2b (Block-Compression Bijection — `HYPOTHESIS`).** *If $v_{i+1} / v_i \ge \lambda > 1$ for all $1 \le i < n$ and $x := \frac{1}{\lambda - 1}$, then summing Lemma 2a over all $s$-subsets $J \subseteq V$ yields the $n$-uniform bounds:*
$$\sum_{|J| = 2} |\Gamma_J| \le 2x, \quad \sum_{|J| = 3} |\Gamma_J| \le 4x + 4x^2, \quad \sum_{|J| = 4} |\Gamma_J| \le \frac{16}{3} x + 10 x^2 + 8 x^3, \quad \sum_{|J| = 5} |\Gamma_J| \le \frac{16}{3} x + 16 x^2 + 24 x^3 + 16 x^4.$$

*Proof.* Unrolling Lemma 2a expresses $\frac{\delta}{v_s} T_{s-1}$ as a finite positive linear combination of monomials $\delta^{f+1} \prod_{m : e_m = 1} (v_{i_m} / v_{i_{m+1}})$ indexed by gap vectors $e \in \{0, 1\}^{s-1}$ with $e_{s-1} = 1$, $f$ zero entries (free gaps), and $c = s - 1 - f$ unit entries (constrained gaps). Since $v_{i_m} / v_{i_{m+1}} \le \lambda^{-(i_{m+1} - i_m)}$, fix the $c$ constrained gap lengths $(d_m)_{e_m = 1} \in \mathbb{Z}_{\ge 1}^c$ with total internal span $D = \sum d_m$. Collapsing each contiguous constrained run into a single block yields $f + 1$ strictly ordered blocks whose shifted starts form a strictly increasing $(f + 1)$-tuple in $\{1, \dots, n - D\}$; there are $\binom{n - D}{f + 1} \le \binom{n}{f + 1} < \frac{(n + 1)^{f + 1}}{(f + 1)!}$ choices. Multiplying by $\delta_0^{f+1} = (n + 1)^{-(f+1)}$ and summing independently over $d_m \ge 1$ bounds each monomial's sum by $\frac{1}{(f + 1)!}\, x^c$. Collecting coefficients from the exact recursion (verified in Check 2) yields the four polynomials $E_2(x), \dots, E_5(x)$. $\square$

**Theorem 2 (`HYPOTHESIS`).** *For every integer $n \ge 3$ and every positive integer sequence $v_1 < v_2 < \dots < v_n$ satisfying $v_{i+1} / v_i \ge 69$ (with zero divisibility requirements),*
$$g\!\left(V;\, \frac{1}{n + 1}\right) \;\ge\; \mathcal{H}_5\!\left(V;\, \frac{1}{n + 1}\right) \;\ge\; \mathbb{E}[P_5^*(N_{\delta_0})] \;>\; 0.$$
*Moreover, the same proof certifies $\lambda \ge 47$ for all $n \ge 10$, and $\lambda \ge 36$ for all sufficiently large $n$ (with lonely measure approaching $\frac{1}{9}$ as $\lambda \to \infty$).*

*Proof.* Substitute the exact rational weight bounds of Theorem 1(3) (and direct values at $n = 3, 4$) into Lemma 2b at $x = \frac{1}{68}$: for $n = 3$, error $= 0.066278 < \frac{23}{216}$; for $n = 4$, error $= 0.099728 < \frac{1883}{16875}$; for all $n \ge 5$, error $\le 0.109963 < \frac{1}{9} < \mathbb{E}_{\mathrm{ind}}[P_5^*(N)]$. Exact rational verification of all inequalities (including sharpness against $\lambda = 68$ and $\lambda = 35$) is performed in Check 3. $\square$

---

## 4. Theorem 3: High-Additive-Energy Opposite Extreme — Multiscale Antipodal Cluster Closure

Now consider the opposite extreme: speed sets $V = V_1 \sqcup V_2 \sqcup \dots \sqcup V_m \subset \mathbb{Z}_{>0}$ with **maximal additive energy** (e.g., unions of separated shifted arithmetic progressions or multiscale GAPs) and **no inter-cluster doubling edges**, where $P_5^*$ can fail negatively (e.g., $\{1..5\} \cup \{61..65\}$ has $\mathbb{E}[P_5^*] = -0.094470 < 0$).

Write $a_s := \min V_s$, $b_s := \max V_s$, $W_s := b_s - a_s$, $n := \sum_{s=1}^m |V_s|$, and $\delta_0 := \frac{1}{n + 1}$.

**Theorem 3 (`HYPOTHESIS`).** *Define intervals $I_s = [\alpha_s, \beta_s]$ inductively by:*
- *Base ($s = 1$): $\alpha_1 := \frac{\delta_0}{a_1}$, $\beta_1 := \frac{1 - \delta_0}{b_1}$.*
- *Step ($s = 2, \dots, m$): $k_s := \lceil a_s \alpha_{s-1} - \delta_0 \rceil$, $\alpha_s := \frac{k_s + \delta_0}{a_s}$, $\beta_s := \frac{k_s + 1 - \delta_0}{b_s}$.*

*Assume $b_1 < n a_1$, and for each $s = 2, \dots, m$, assume both $a_s(\beta_{s-1} - \alpha_{s-1}) \ge 2$ and $W_s \alpha_{s-1} + \frac{W_s}{a_s} < 1 - 2\delta_0$. Then $I_1 \supseteq I_2 \supseteq \dots \supseteq I_m$ is a nested chain of nonempty closed intervals on which every $v \in V$ satisfies $\|v t\| \ge \delta_0$, and hence*
$$g\!\left(V;\, \frac{1}{n + 1}\right) \;\ge\; \beta_m - \alpha_m \;>\; 0.$$

*Proof.*
- **Base ($s = 1$):** $b_1 < n a_1 \iff \frac{\delta_0}{a_1} < \frac{1 - \delta_0}{b_1}$, so $I_1$ is nonempty, and every $t \in I_1$, $v \in V_1$ satisfies $\delta_0 \le a_1 t \le v t \le b_1 t \le 1 - \delta_0$, hence $\|v t\| \ge \delta_0$.
- **Inductive step ($s \ge 2$):** By definition of $k_s = \lceil a_s \alpha_{s-1} - \delta_0 \rceil$, we have $a_s \alpha_{s-1} - \delta_0 \le k_s < a_s \alpha_{s-1} + 1 - \delta_0$.
  1. Left containment: $\alpha_s = \frac{k_s + \delta_0}{a_s} \ge \alpha_{s-1}$.
  2. Right containment: $k_s + 1 - \delta_0 < a_s \alpha_{s-1} + 2 - 2\delta_0 < a_s \alpha_{s-1} + a_s(\beta_{s-1} - \alpha_{s-1}) = a_s \beta_{s-1} \le b_s \beta_{s-1}$, so $\beta_s = \frac{k_s + 1 - \delta_0}{b_s} < \beta_{s-1}$.
  3. Positivity of length: $\beta_s - \alpha_s = \frac{a_s(1 - 2\delta_0) - W_s(k_s + \delta_0)}{a_s b_s} > \frac{a_s(1 - 2\delta_0) - W_s(a_s \alpha_{s-1} + 1)}{a_s b_s} > 0$ because $W_s \alpha_{s-1} + \frac{W_s}{a_s} < 1 - 2\delta_0$.
  4. Loneliness on $I_s$: for every $t \in I_s$ and $v \in V_s \subset [a_s, b_s]$, $k_s + \delta_0 \le a_s t \le v t \le b_s t \le k_s + 1 - \delta_0$, so $\|v t\| \ge \delta_0$. $\square$

---

## 5. Exact Pure-`Fraction` Verifications (`REPRODUCED`)

All 6 checks in `check_p5_cumulant_stability_and_clusters_lrc.py` pass in `1.60s` under `python3 -W error` (100% pure `Fraction`, zero floats in any assertion, zero $\pi$):

1. **Check 1:** Verifies exact binomial coefficients of $P_5^*$, exact numerator polynomial of $81(n+1)^5 \mathbb{E}_{\mathrm{ind}}[P_5^*]$ ($> \frac{1}{9}$ for all $n \ge 4$), and exact $W_s(u)$ global bounds.
2. **Check 2:** Symbolically verifies the TV recursion and block-compression bijection reproducing $E_2(x), \dots, E_5(x)$ identically, and verifies $|\Gamma_J| \le \frac{\delta}{v_s} T_{s-1}$ directly against exact rational breakpoints on 7 non-divisibility tuples ($s = 2\dots 5$).
3. **Check 3:** Certifies exact thresholds $\lambda_0 = 69$ (all $n \ge 3$, sharp against $\lambda = 68$), $\lambda_0 = 47$ ($n \ge 10$), and $\lambda_0 = 36$ ($n \to \infty$, sharp against $\lambda = 35$), plus 6/6 real low-ratio non-divisibility lacunary and Sidon benchmarks (`{1,4,13,40,121}`, `{2,7,23,71,223}`, `Mian–Chowla`, etc.) with $\mathbb{E}[P_5^*] \in [+0.1036, +0.1654]$.
4. **Check 4:** Independently verifies the centered-cumulant identity `LHS == RHS` identically in `Fraction` across 5 speed sets (non-divisibility lacunary, Sidon, tight Wills, 2-cluster AP).
5. **Check 5:** Certifies Theorem 3 on:
   - `2-cluster {1..5} U {61..65}` ($n = 10$): $P_5^*$ fails at `-0.094470`, while Theorem 3 produces exact $|I_2| = \frac{281}{43615} \approx +0.006443 \le g = 0.080166$;
   - `3-cluster AP` ($n = 12, \max = 1004$): $|I_3| = \frac{1972}{3266263} > 0$;
   - `4-cluster AP` ($n = 20, \max = 10^7 + 5$): $|I_4| = +7.048 \times 10^{-8} > 0$;
   - `5-cluster AP` ($n = 25, \max = 10^{11} + 5$): $|I_5| = +7.631 \times 10^{-12} > 0$ (verified directly at endpoints & midpoint in exact `Fraction` far beyond breakpoint enumeration);
   - `2-scale 2D-GAP union` ($n = 15$): $|I_2| = +0.001057 > 0$.
6. **Check 6:** Confirms three-pillar complementarity across low-collision (`{2,7,23,71,223}` via $P_5^*$), multiplicative (`{1..64}` Mersenne via $\mathcal{H}_3^{(T)}$), and multiscale cluster (`{1..5} U {61..65}` via $I_m$).

---

## 6. Honest Scope Boundaries & What Remains Uncertain

1. **Gap between our TV threshold ($\lambda \ge 69$) and literature existence ($\lambda \ge 2$):** Theorem 2 proves a *non-decaying Lebesgue measure floor* via a single fixed degree-5 polynomial using worst-case total variation. Closing the gap for non-divisibility lacunary ratios in $(2, 69)$ via moment sieves would require sharper cancellation bounds (e.g., Fourier/Fejér smoothing or adaptive degree-5 weights).
2. **General Freiman / intermediate-energy bridge:** While Theorems 1–3 and PR #39 cover low-collision sets, divisibility chains, and separated multiscale clusters, an arbitrary speed set with *moderate* additive energy and *overlapping* (non-separated) multiscale GAP structure still lies in the unbridged middle of a full Freiman/BSG dichotomy.
3. **Independent review:** Analytic Theorems 1, 2, and 3 remain labeled `HYPOTHESIS` pending independent human review.
