# Unified Type-I Height-Density Identity ($\rho(V)$), Stripped Harmonic-Averaged Dilation ($\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$), Smith/Paley–Zygmund GCD Lower Bound, and the Simultaneous Type-I / Type-II Vise

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1 < v_2 < \dots < v_n\}$ relative to the stationary reference runner $0$. Covering density $\alpha = 2 n \delta_0$, so $\alpha = 1$ is the classical $\frac{1}{2n}$ barrier and $\alpha = \frac{2n}{n+1} \uparrow 2$ is full LRC.  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Sections 3–4 (stripped multiplicity $M_\delta$ & spillover); Green & Walker (`arXiv:2405.12131`) | `LITERATURE` | Snapshot 2026-12-15. |
| **Theorem 1:** Exact Scale-Invariant Height-Density Identity $R_V(\delta_0) = 2\delta_0\,\rho(V)$ with $\rho(V) = \sum_{j=2}^n \mathrm{dens}(\bigcup_{i<j} w_{ij}\mathbb{Z})$ ($w_{ij} = H(v_i, v_j)$) & Pure Type-I Conquest of all 4 PR #45 / PR #46 counterexamples | `HYPOTHESIS` | Proof candidate awaiting independent review; verified identically against direct totient-divisor sum across 6 sets (`REPRODUCED`). |
| **Theorem 2:** Exact Stripped Harmonic-Averaged Dilation Sieve $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}(V; \delta_0; \Lambda)$ on $M_\delta$ & Exact Dominance Law $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}} \ge \overline{\mathcal{D}}_2'$ | `HYPOTHESIS` | Proof candidate awaiting independent review; matched identically against direct breakpoint integration (`6/6` cases) with gains up to `+0.51` on 2-layer rational boxes (`REPRODUCED`). |
| **Theorem 3:** Paley–Zygmund / Smith GCD-Form Lower Bound on $\tau(v_j)$, 5-Line Vertex-Floor Small-Height Obstruction ($N_{\mathrm{in}}(K) \le K\,\rho(V)$), & General-$\Lambda \in (1, 2]$ Harmonic Representation + Universal Zero-Zone Theorem | `HYPOTHESIS` | Proof candidate awaiting independent review; verified in exact `Fraction` across all families and 28 `(L, x, y)` triples (`REPRODUCED`). |
| **Theorem 4 (Simultaneous Type-I / Type-II Vise & Stripped Recovery):** Exact combined failure conditions at $\alpha = 1.01$, zero combined counterexamples found up to $\alpha = 1.08$ (`L = 3/2`), & honest raw boundary at $\alpha = 1.10, L = \frac{3}{2}$ immediately recovered (`+0.106666 > 0`) by stripped $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$ | `HYPOTHESIS` / `REPRODUCED` | Analytic failure vise = `HYPOTHESIS`; exact `Fraction` checks & stripped recovery = `REPRODUCED` (`0` floating-point trust). |

---

## 1. Motivation: Unifying Type-I and Type-II on a Single Pairwise Height Graph

In PR #46, every counterexample that broke pure Type-II dilation ($\overline{\mathcal{D}}_2$ at $\alpha = 1.05$ or $\overline{\mathcal{D}}_2'$ at $\alpha = 1.02$) turned out to be a multi-layer rational box (such as `V_ce12 = A U 17*A`) with **massive same-center (Type-I) overlap**!

Here we show that Type-I overlap $R_V(\delta_0)$ and Type-II harmonic-averaged spillover $\overline{\mathcal{D}}_2'$ live on the **exact same scale-invariant pairwise height graph** $w_{ij} := \frac{v_j}{\gcd(v_i, v_j)} = H(v_i, v_j)$ ($i < j$), and that **stripping** nested Type-I intervals from $N_\delta$ to form $M_\delta$ *before* applying PR #46's $s^{-3}$ harmonic averaging strictly dominates raw $\overline{\mathcal{D}}_2'$ and recovers even the hardest combined raw boundary at $\alpha = 1.10$.

---

## 2. Theorem 1: Exact Scale-Invariant Height-Density Identity for Type-I Overlap

### Theorem 1 (Type-I Overlap Equals Sum of Natural Densities of Height Multiples)
Let $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ and $0 < \delta_0 < \frac{1}{2}$. Let $M_{\delta_0}(t)$ denote the stripped multiplicity obtained by retaining at each reduced rational center $a / q \in \mathbb{T}$ only the widest interval $B(m_q; \delta_0)$, where $m_q := \min\{v \in V : q \mid v\}$.
1. **Exact Linear Scaling & Height-Density Identity:**
   $$R_V(\delta_0) \;:=\; \int_{\mathbb{T}} \big(N_{\delta_0}(t) - M_{\delta_0}(t)\big)\,dt \;=\; 2\delta_0\,\rho(V),$$
   where
   $$\rho(V) \;=\; \sum_{j = 2}^n \tau(v_j), \qquad \tau(v_j) \;:=\; \frac{1}{v_j}\sum_{q \in D_<(v_j)} \phi(q) \;=\; \mathrm{dens}\!\left(\bigcup_{1 \le i < j} w_{ij}\,\mathbb{Z}\right),$$
   with $D_<(v_j) := \bigcup_{i < j} \{q : q \mid \gcd(v_i, v_j)\}$ and $w_{ij} := \frac{v_j}{\gcd(v_i, v_j)} = H(v_i, v_j)$.
2. **Scale-Invariance & Pure Type-I Gap Bound:** $\rho(\lambda V) = \rho(V)$ for all $\lambda \in \mathbb{Z}_{>0}$, and
   $$g_V(\delta_0) \;\ge\; 1 - 2\big(n - \rho(V)\big)\delta_0 \;=\; 1 - \alpha\left(1 - \frac{\rho(V)}{n}\right) \quad \Longrightarrow \quad \mathrm{ML}(V) \;\ge\; \frac{1}{2n}\,\frac{1}{1 - \rho(V)/n}.$$

**Proof.**
At each reduced center $a / q$ ($\phi(q)$ centers per denominator $q$), every $v \in V$ divisible by $q$ with $v > m_q$ is stripped, removing measure $2\delta_0 / v$. Swapping sums over $q$ and $v = v_j$ yields $R_V(\delta_0) = 2\delta_0 \sum_{j=2}^n \frac{1}{v_j}\sum_{q \in D_<(v_j)} \phi(q)$ because $q \mid v_j$ satisfies $v_j > m_q$ iff $q \mid \gcd(v_i, v_j)$ for some $i < j$.
Now pick $a \in \{1, \dots, v_j\}$ uniformly at random and set $q := v_j / \gcd(a, v_j)$. For each divisor $q \mid v_j$, exactly $\phi(q)$ residues $a \in \{1, \dots, v_j\}$ have $v_j / \gcd(a, v_j) = q$. Moreover, for any $i < j$ with $g_{ij} = \gcd(v_i, v_j)$ and $w_{ij} = v_j / g_{ij}$:
$$w_{ij} \mid a \;\Longleftrightarrow\; \frac{v_j}{g_{ij}} \mid \gcd(a, v_j) \;\Longleftrightarrow\; \frac{v_j}{\gcd(a, v_j)} \mid g_{ij} \;\Longleftrightarrow\; q \mid \gcd(v_i, v_j).$$
Hence $\frac{1}{v_j}\sum_{q \in D_<(v_j)} \phi(q) = \mathbb{P}_{a \in \mathbb{Z}/v_j\mathbb{Z}}(\exists\,i < j : w_{ij} \mid a)$. Since every $w_{ij}$ divides $v_j$, this periodic probability equals the exact natural density $\mathrm{dens}(\bigcup_{i < j} w_{ij}\mathbb{Z})$. Since stripping nested intervals preserves $\bigcup_{v \in V} B(v; \delta_0)$, $1 - g_V(\delta_0) \le \int_{\mathbb{T}} M_{\delta_0} = 2(n - \rho(V))\delta_0$, giving (2). $\square$

---

## 3. Theorem 2: Exact Stripped Harmonic-Averaged Dilation Sieve ($\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$) on $M_\delta$

### Theorem 2 (Exact Stripped $M_\delta$ Contraction Formula & Dominance Law)
Let $\mathcal{I}^{\mathrm{strip}} := \{(c, r_c)\}$ be the finite set of surviving stripped centers $c = a/q \in \mathbb{T}$ with radii $r_c := 1 / m_q$, and let $\Lambda > 1$ with $\Lambda\delta_0 \le \frac{1}{3}$.
1. **Exact Stripped $s^{-3}$ Sieve:**
   $$\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}(V;\; \delta_0;\; \Lambda) \;:=\; 1 - \frac{2\delta_0^2}{1 - \Lambda^{-2}}\sum_{\substack{\{I_1, I_2\} \subset \mathcal{I}^{\mathrm{strip}} \\ c_1 \ne c_2}} \frac{d_{12}}{2}\left(\frac{1}{a_{12}^2} - \frac{1}{b_{12}^2}\right)_+ \;>\; 0 \;\Longrightarrow\; g_V(\delta_0) > 0,$$
   where $d_{12} := \|c_1 - c_2\|_{\mathbb{T}}$, $a_{12} := \max\!\left(\delta_0, \frac{d_{12}}{r_1 + r_2}\right)$, and $b_{12} := \min\!\left(\Lambda\delta_0, \frac{d_{12}}{|r_2 - r_1|}\right)$ (taken as $\Lambda\delta_0$ when $r_1 = r_2$). Every interacting interval pair satisfies the clean $s^{-3}$ bound $\le \frac{4\delta_0^2}{1 - \Lambda^{-2}}\cdot\frac{r_1 r_2}{d_{12}}$.
2. **Exact Dominance Law:** For every $V$, $\delta_0$, and $\Lambda > 1$ ($\Lambda\delta_0 \le \frac{1}{3}$),
   $$\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}(V;\; \delta_0;\; \Lambda) \;\ge\; \overline{\mathcal{D}}_2'(V;\; \delta_0;\; \Lambda).$$

**Proof.**
(1) Apply PR #43's Master Convex Contraction Theorem with $\Phi(M) = \binom{M}{2} - (M - 1)_+$ (convex with $\Phi(0) = \Phi(1) = \Phi(2) = 0$) to the fixed-center, proportionally dilating stripped family $\mathcal{I}_\delta^{\mathrm{strip}}$ (whose union equals $\bigcup B(v; \delta)$, so $\mathbf{1}_{M_\delta = 0} = \mathbf{1}_{N_\delta = 0}$). Dividing by $s - 1$ as $s \to 1^+$ yields $g_V(\delta) - \delta g_V'(\delta) \ge 1 - (\delta\frac{d}{d\delta} - 1)\int_{\mathbb{T}} \binom{M_\delta}{2}$. For any two distinct-center intervals $I_1, I_2 \in \mathcal{I}^{\mathrm{strip}}$ ($r_1 \le r_2$), $\lambda(I_1(\delta) \cap I_2(\delta)) = \min(2 r_1 \delta, (\delta(r_1 + r_2) - d_{12})_+)$, so $(\delta\frac{d}{d\delta} - 1)\lambda(I_1 \cap I_2) = d_{12}\,\mathbf{1}_{(\frac{d_{12}}{r_1+r_2}, \frac{d_{12}}{r_2-r_1})}(\delta)$. Integrating against $d\mu_\Lambda(\delta) = \frac{2\delta_0^2}{1-\Lambda^{-2}}\delta^{-3}\,d\delta$ over $[\delta_0, \Lambda\delta_0]$ yields the exact formula, and $\frac{d_{12}}{2}\left(\frac{(r_1+r_2)^2 - (r_2-r_1)^2}{d_{12}^2}\right) = \frac{2 r_1 r_2}{d_{12}}$ gives the universal pair bound.
(2) In raw $N_\delta$, same-center pairs have linear overlap $2 r_{\min}\delta$ (annihilated by $\delta\frac{d}{d\delta} - 1$), while distinct-center pairs all contribute nonnegative terms $\frac{d_{12}}{2}(a_{12}^{-2} - b_{12}^{-2})_+ \ge 0$. Since $\mathcal{I}^{\mathrm{strip}} \subseteq \mathcal{I}^{\mathrm{raw}}$ omits all nested intervals, the stripped sum is a sub-sum of nonnegative terms of the raw sum, proving $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}} \ge \overline{\mathcal{D}}_2'$. $\square$

---

## 4. Theorem 3: Height-to-$\rho(V)$ Bridges & General-$\Lambda \in (1, 2]$ Harmonic Representation

### Theorem 3 (Algebraic Height Bridges & General-$\Lambda$ Zero-Zone Theorem)
1. **Exact Paley–Zygmund / Smith GCD-Form Lower Bound:** For every $v_j \in V$ with distinct smaller heights $\mathcal{M}_j := \{w_{ij} : i < j\}$,
   $$\tau(v_j) \;=\; \mathrm{dens}\!\left(\bigcup_{m \in \mathcal{M}_j} m\mathbb{Z}\right) \;\ge\; \sup_{x \in \mathbb{R}^{\mathcal{M}_j}} \frac{\left(\sum_{m \in \mathcal{M}_j} x_m\right)^2}{\sum_{d \ge 1} \phi(d)\left(\sum_{m \in \mathcal{M}_j,\, d \mid m} x_m\right)^2} \;\ge\; \frac{\left(\sum_{m \in \mathcal{M}_j} \frac{1}{m}\right)^2}{\sum_{m_1, m_2 \in \mathcal{M}_j} \frac{1}{\operatorname{lcm}(m_1, m_2)}}.$$
2. **Vertex-Floor Small-Height Obstruction (5-Line Proof):**
   $$\rho(V) \;\ge\; \sum_{j = 2}^n \max_{1 \le i < j} \frac{1}{w_{ij}}.$$
   In particular, letting $N_{\mathrm{in}}(K) := \#\{j \in \{2, \dots, n\} : \min_{i < j} w_{ij} \le K\}$, we have $N_{\mathrm{in}}(K) \le K\,\rho(V)$ for every integer $K \ge 2$. Hence any speed set failing pure Type-I at $\alpha = \frac{1}{1 - \varepsilon}$ ($\rho(V) \le \varepsilon n$) can have at most $K \varepsilon n$ vertices with ANY smaller neighbor at height $\le K$ (and at most $K \varepsilon n^2$ pairs with $w_{ij} \le K$).
3. **General-$\Lambda \in (1, 2]$ Harmonic-Average Identity & Universal Zero-Zone Theorem:**
   For every $\Lambda \in (1, 2]$ with $\Lambda\delta_0 \le \frac{1}{3}$ and every $0 < x \le y$:
   $$\widetilde{K}_\Lambda(x, y) \;=\; \frac{1}{2 x y}\int_{y - x}^{y + x} z\,h_\Lambda(z)\,dz, \qquad h_\Lambda(z) \;:=\; \frac{8}{1 - \Lambda^{-2}}\sum_{\lceil z \rceil \le m \le \lfloor \Lambda z \rfloor} \frac{1}{m},$$
   satisfying $0 \le \widetilde{K}_\Lambda(x, y) \le \frac{8}{1 - \Lambda^{-2}}$ globally and $\widetilde{K}_\Lambda(x, y) \equiv 0$ whenever $x + y \le \frac{1}{\Lambda}$. Consequently, for **every** $\alpha > 0$ ($\frac{\Lambda\alpha}{2n} \le \frac{1}{3}$),
   $$p_{\mathrm{zero}}\!\left(V;\; \frac{\Lambda\alpha}{2n}\right) \;\ge\; 1 - \frac{1 - \Lambda^{-2}}{\alpha^2} \quad \Longrightarrow \quad \overline{\mathcal{D}}_2'\!\left(V;\; \frac{\alpha}{2n};\; \Lambda\right) > 0 \;\Longrightarrow\; \mathrm{ML}(V) > \frac{\alpha}{2n}.$$

**Proof.**
(1) Let $Y_x(a) := \sum_{m \in \mathcal{M}_j} (m x_m)\,\mathbf{1}_{m \mid a}$ on $\mathbb{Z}/v_j\mathbb{Z}$. By Cauchy–Schwarz, $\mathbb{P}(Y_x \ne 0) \ge (\mathbb{E}[Y_x])^2 / \mathbb{E}[Y_x^2]$, with $\mathbb{E}[Y_x] = \sum_m x_m$ and $\mathbb{E}[Y_x^2] = \sum_{m_1, m_2} \frac{m_1 m_2 x_{m_1} x_{m_2}}{\operatorname{lcm}(m_1, m_2)} = \sum_{m_1, m_2} \gcd(m_1, m_2)\,x_{m_1} x_{m_2} = \sum_{d \ge 1} \phi(d)(\sum_{d \mid m} x_m)^2$ by Smith's identity $\gcd(m_1, m_2) = \sum_{d \mid m_1, d \mid m_2} \phi(d)$. Setting $x_m = 1/m$ gives the explicit specialization.
(2) Since $w_{ij}\mathbb{Z} \subseteq \bigcup_{k < j} w_{kj}\mathbb{Z}$, $\tau(v_j) \ge \max_{i<j} \frac{1}{w_{ij}}$, and Markov's inequality on $\tau(v_j) \ge \frac{1}{K}\mathbf{1}_{\min_{i<j} w_{ij} \le K}$ gives $N_{\mathrm{in}}(K) \le K\,\rho(V)$.
(3) Identical substitution $t = 1/s \in [\frac{1}{\Lambda}, 1]$, $z = m t$ as in PR #46 Theorem 1; since $\Lambda \le 2$, $\sum_{\lceil z \rceil \le m \le \lfloor \Lambda z \rfloor} \frac{1}{m} \le \sum_{m = k}^{2k - 1} \frac{1}{m} \le 1$ ($k = \lceil z \rceil \ge 1$), giving $0 \le h_\Lambda(z) \le \frac{8}{1 - \Lambda^{-2}}$, and averaging over $\binom{n}{2}$ pairs yields the Zero-Zone bound directly. $\square$

---

## 5. Theorem 4: Simultaneous Type-I / Type-II Vise & Exact Verification (`REPRODUCED`)

Combining Theorem 1, Theorem 3(2), and PR #46 Theorem 3 gives an explicit **Simultaneous Failure Vise** at $\alpha = \frac{101}{100}$: any speed set $V$ defeating **both** pure Type-I and $\overline{\mathcal{D}}_2'(V; \frac{101}{200 n}; 2)$ must simultaneously satisfy:
1. **Tiny Type-I loss:** $\rho(V) \le \frac{1}{101} n < 0.00991\,n$, hence $N_{\mathrm{in}}(K) \le 0.00991\,K\,n$ for **every** $K \ge 2$;
2. **Low Zero-Zone fraction:** $p_{\mathrm{zero}}(V; \frac{101}{100 n}) < \frac{2701}{10201} \approx 26.48\%$;
3. **Dense Linear-Height Red Shell:** $p_{\mathrm{red}}(u + w < 28 n) > 0.08279 + 2.46408\,p_{\mathrm{zero}}$.

All 6 pure-`Fraction` checks in `check_unified_type1_height_density_and_stripped_dilation_lrc.py` pass under `-W error` with zero floating-point trust:
- **Check 1:** Exact identity $\rho_{\mathrm{direct}}(V) == \rho_{\mathrm{height}}(V)$ verified on 6 sets (plus scale invariance); pure Type-I alone conquers **all 4** prior Type-II counterexamples from PR #45 and PR #46 (`alpha >= 1.2815, 1.4764, 1.3039, 1.1189`).
- **Check 2:** Exact `Fraction` identity of $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}$ against direct breakpoint integration (`6/6` cases); exact dominance $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}} \ge \overline{\mathcal{D}}_2'$ verified across 5 structured/rational-box families with gains up to `+0.5126` on `{1..6} U 17*{1..6}` at $\alpha = 1.20$.
- **Check 3:** Paley–Zygmund / Smith GCD lower bound and Vertex-Floor inequality $N_{\mathrm{in}}(K) \le K\,\rho(V)$ verified across 4 dense sets for $K \in \{2, 5, 10, 20, 50\}$.
- **Check 4:** General-$\Lambda$ harmonic-average identity & global bound verified on 28 exact `(L, x, y)` triples; `Wills {1..40}` certified in one line at $\alpha = 1.20, \Lambda = \frac{3}{2}$.
- **Check 5:** Simultaneous $\max(\text{Type-I}, \overline{\mathcal{D}}_2'(\Lambda)) > 0$ verified across 7 families & hardest combined climbers up to $\alpha = 1.08, \Lambda = \frac{3}{2}$, with exact circle-sweep counterchecks.
- **Check 6 (Honest Raw Boundary & Stripped Recovery):** At $\alpha = 1.10, \Lambda = \frac{3}{2}$, `V_raw_ce12 = [1, 3, 16, 17, 19, 54, 59, 61, 62, 306, 342, 1116]` breaks **both** pure Type-I (`-0.01429 < 0`) and raw Type-II (`-0.01702 < 0`), and is immediately recovered to **`+0.106666 > 0`** by exact **stripped** $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}(V; \frac{11}{240}; \frac{3}{2})$.

---

## 6. Sharp Open Frontier Question

> **Open Question (Closing the Simultaneous Vise Unconditionally):** Does there exist an explicit constant $c > 0$ (e.g., $c = 0.01$ with $\Lambda = 2$, or $c = 0.05$ with $\Lambda = \frac{9}{5}$) such that $\max\!\left(1 - (1+c)(1 - \frac{\rho(V)}{n}),\; \overline{\mathcal{D}}_2'(V; \frac{1+c}{2n}; \Lambda)\right) > 0$ (or simply $\overline{\mathcal{D}}_2'^{\,\mathrm{strip}}(V; \frac{1+c}{2n}; \Lambda) > 0$) holds for **every** finite speed set $V \subset \mathbb{Z}_{>0}$?

Closing this reduces to proving that any set $V$ with $> 8.28\%$ of pairs in $u + w < 28 n$ and $< 26.48\%$ in $u + w \le \frac{100}{101} n$ must have $\rho(V) > \frac{1}{101} n$ — linking our exact scale-invariant height-density formula $\rho(V) = \sum_{j=2}^n \mathrm{dens}(\bigcup_{i<j} w_{ij}\mathbb{Z})$ directly to Green–Walker / Hu–Jing's rational-box extraction with explicit constants.
