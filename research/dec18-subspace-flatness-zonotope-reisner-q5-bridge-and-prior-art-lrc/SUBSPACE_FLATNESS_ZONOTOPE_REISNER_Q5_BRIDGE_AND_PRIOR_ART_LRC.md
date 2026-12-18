# Subspace-Flatness Cauchy–Binet $d$-Zonotope Dichotomy, Unconditional Reisner–Minkowski Lower Bound, 4-Engine Unification, and Prior-Art Alignment

**Date:** 2026-12-18  
**Branch:** `research/dec18-subspace-flatness-zonotope-reisner-q5-bridge-and-prior-art-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Theorem 1 & Corollary 2A (Cauchy–Binet $d$-Zonotope Subspace-Flatness Dichotomy & $n+2$ Centrally Symmetric Bound):** `HYPOTHESIS` (**explicitly conditional** on unrefereed Dec 2026 preprints Wang–Xue `arXiv:2612.28987v1` and Song–Zhang `arXiv:2612.24261v1`, pending peer review)
- **Theorem 2 (Unconditional Reisner–Minkowski Successive-Minima Lower Bound $\mathcal{Z}_d(M) \ge \frac{1}{d!}\prod_{j=1}^d \lambda_j^{(1)}(L_d)$ & PR #98 2D Gauss Identity $\mathcal{Z}_2([\mathbf{b}_1; \mathbf{b}_2]) = \|\mathbf{v}\|_1$):** `HYPOTHESIS` (unconditional elementary proof via established Minkowski 1896 + Reisner 1985, pending independent human review)
- **Theorems 3–4 (4-Engine Unification across PR #55 / PR #70 / PR #97–#100 / PR #99 + Prior-Art Verification of Beck–Everett `arXiv:2609.06259v3` & Jensen `arXiv:2605.27941v1`):** `REPRODUCED` / `LITERATURE` / `HYPOTHESIS`
- **Exact pure-`int`/`Fraction` certificates (`6/6` checks, `3.14s`, `python3 -W error`, zero floating-point trust):** `REPRODUCED`
- **Closing the remaining matroid-rank-collapse / high-rank short-relation bridge for general LRC:** `OPEN QUESTION`

---

## 1. Motivation: One Lattice Filtration Unifying Our 100-PR Toolkit & Dec 2026 Subspace Flatness

Across PRs #1–#101, four seemingly separate engines emerged for certifying the Lonely Runner Conjecture ($n + 1$ runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer speeds $\mathbf{v} = (v_1, \dots, v_n)$, threshold $\delta = \frac{1}{n+1}$):
1. **Discrete Modular / Ramanujan–Totient Anchors** (PR #70, PR #89, PR #91, PRs #93–#94);
2. **Continuous Overlap & Lattice Oracles** (PR #88, PRs #96–#98, PR #100 Dual-Family `DP-DS`);
3. **Matroid-Rank Stratified Degree-5 Dispersion `Q_5`** (PR #55, PR #58, PR #65);
4. **Product-Window Fourier Dual & Relation Forcing** (PR #99, Beck–Everett `arXiv:2609.06259v3`).

All four are projections of **one single geometric object**: the orthogonal integer relation lattice
$$\Lambda(\mathbf{v}) \;:=\; \left\{\mathbf{m} \in \mathbb{Z}^n : \mathbf{m}\cdot\mathbf{v} = 0\right\} \;\subset\; \mathbb{Z}^n$$
and its filtration by primitive rank-$d$ sublattices $L_d \subset \Lambda(\mathbf{v})$ ($1 \le d \le n - 1$).

Following PR #101's Literature Sweep #4, this PR establishes four concrete results:
1. **Theorem 1 (Conditional on Wang–Xue `arXiv:2612.28987v1`, Dec 18, 2026):** Computes the exact Cauchy–Binet projected $d$-zonotope volume of the Lonely Runner zonotope $\mathsf{Z}_{\delta, \gamma}(\mathbf{v}, \mathbf{s})$ (exact cancellation of $\det(\pi_d \mathbb{Z}^n)$!), deriving both the factor-of-2 centrally symmetric bound $\|\mathbf{m}\|_1 \le n + 2$ ($n \ge 4$) and the **Logarithmic $d = 1$ vs. Multi-Relation $d \ge 2$ Subspace-Flatness Dichotomy** (at $n = 1000$: either $\|\mathbf{m}\|_1 \le 16$ — a $125\times$ reduction from Beck–Everett's $2003$ — or a rank-$d \ge 2$ relation sublattice with $\mathcal{Z}_d(M)^{1/d} \le 16.8$!).
2. **Theorem 2 (100% Unconditional):** Proves via Minkowski's Second Theorem (1896) and Reisner's Exact Zonotope Mahler Theorem (1985) that every primitive rank-$d$ relation matrix $M \in \mathbb{Z}^{d \times n}$ obeys $\mathcal{Z}_d(M) \ge \frac{1}{d!}\prod_{j=1}^d \lambda_j^{(1)}(L_d)$, AND proves the exact PR #98 2D Gauss identity $\mathcal{Z}_2([\mathbf{b}_1; \mathbf{b}_2]) = v_1 + v_2 + v_3 = \|\mathbf{v}\|_1$!
3. **Theorem 3 (Honest Prime-Cluster Diagnosis + 4-Engine Master Unification):** Diagnoses honestly why flat and `$B_{v_1}$`-excised `Q_5` both fail on tight-cluster high-height primes `[1009..1171]` (`max_m_exc = 24` coherent spike; closed in 1 line by PR #70 $\nu_{26}^*$ & PR #91 Origin), constructs an explicit **scale-spread `n = 16`, $10^{72}$-height `100%-Quadruplet` Monster** defeating Origin Ratio, PR #91 ($> 10^{50}\times$ above ceiling), $t = 1/2$, $\nu_{17}^*$, AND Beck–Everett / PR #99 / Wang–Xue $d = 1$ ($R_1 = 4, R_\infty = 1$) that **PR #55 `Q_5` certifies unconditionally**, and verifies a **4-Engine Unified Master Certifier** across `8/8` diverse boss benchmarks.
4. **Theorem 4 (Prior-Art Alignment):** Formally credits Beck–Everett (`arXiv:2609.06259v3`) alongside PR #99, compares Jensen (`arXiv:2605.27941v1`) Section 4.1 against PR #97 Theorem 1 (`128/128` exact complement checks), and verifies Jensen Lemma 3.1's AP Mixed-Threshold Identity to exact `Fraction` equality on **`1,800/1,800`** tuples.

---

## 2. Theorem 1: Cauchy–Binet $d$-Zonotope Subspace-Flatness Dichotomy (`HYPOTHESIS`, Conditional on Wang–Xue Dec 2026)

For $\mathbf{v} \in \mathbb{Z}_{\ge 1}^n$, $\mathbf{s} \in \mathbb{R}^n$, $\delta = \frac{1}{n+1}$, and $\gamma > 0$, recall the centrally symmetric **Lonely Runner zonotope** (Beck–Everett `arXiv:2609.06259v3`, Section 3):
$$\mathsf{Z}_{\delta, \gamma}(\mathbf{v}, \mathbf{s}) \;:=\; \mathbf{s} + [\delta, 1 - \delta]^n + [0, \gamma]\mathbf{v} \;\subset\; \mathbb{R}^n,$$
which is hollow ($\operatorname{int}(\mathsf{Z}_{\delta, \gamma}) \cap \mathbb{Z}^n = \emptyset$) for all $\gamma > 0$ whenever $\mathbf{v}$ is a counterexample or tight instance to Shifted or Classical LRC.

### Theorem 1 (Exact Cauchy–Binet Projection Volume & Subspace-Flatness Dichotomy)
Let $n \ge 4$, $\delta = \frac{1}{n+1}$, and suppose $\mathsf{Z}_{\delta, \gamma}(\mathbf{v}, \mathbf{s})$ is hollow for all $\gamma > 0$.
1. **Exact Unconditional Determinant Cancellation (`HYPOTHESIS`, unconditional):** For any orthogonal projection $\pi_d : \mathbb{R}^n \to W$ onto a $d$-dimensional subspace $W$ with $\pi_d \mathbb{Z}^n$ a lattice and $\mathbf{v} \in \ker \pi_d$, let $L_d := W \cap \mathbb{Z}^n \subset \Lambda(\mathbf{v})$ be the corresponding primitive rank-$d$ integer relation sublattice and let $M \in \mathbb{Z}^{d \times n}$ be any $\mathbb{Z}$-basis matrix of $L_d$. Then
   $$\frac{\operatorname{vol}_d\!\bigl(\pi_d([\delta, 1 - \delta]^n)\bigr)}{\det(\pi_d \mathbb{Z}^n)} \;=\; (1 - 2\delta)^d\,\mathcal{Z}_d(M), \qquad \mathcal{Z}_d(M) \;:=\; \sum_{\substack{I \subset \{1, \dots, n\} \\ |I| = d}} |\det M_I| \in \mathbb{Z}_{\ge 1}.$$
2. **Factor-of-2 Centrally Symmetric Flatness Bound (*conditional on Wang–Xue `arXiv:2612.28987v1`, $\operatorname{Flt}_{\mathrm{sym}}(n) = n$*):** Because $\mathsf{Z}_{\delta, \gamma}(\mathbf{v}, \mathbf{s})$ is centrally symmetric, Beck–Everett Theorem 3.2/5 immediately sharpens to
   $$\exists\,\mathbf{m} \in \Lambda(\mathbf{v}) \setminus \{\mathbf{0}\} \quad\text{with}\quad 0 < \|\mathbf{m}\|_1 \le \left\lfloor \frac{n(n + 1)}{n - 1} \right\rfloor = n + 2 \qquad (\forall\, n \ge 4).$$
3. **Logarithmic $d = 1$ vs. Multi-Relation $d \ge 2$ Subspace-Flatness Dichotomy (*conditional on Wang–Xue `arXiv:2612.28987v1`, $C_n := \sum_{j=1}^n (j!)^{-1/j} + \frac{1 - (n!)^{-1/n}}{2} = e\log n + O(1)$*):** There exists a dimension $d \in \{1, \dots, n - 1\}$ and a primitive rank-$d$ relation sublattice $L_d \subset \Lambda(\mathbf{v})$ (basis $M \in \mathbb{Z}^{d \times n}$) satisfying
   $$\mathcal{Z}_d(M)^{1/d} \;\le\; \frac{n + 1}{n - 1}\, C_n \;=\; e\log n + O(1).$$
   In particular, **either** ($d = 1$) $\Lambda(\mathbf{v})$ contains an **ultra-short logarithmic relation** with $\|\mathbf{m}\|_1 \le \lfloor \frac{n+1}{n-1} C_n \rfloor$ (`<= 5` at $n=10$, `<= 7` at $n=20$, `<= 10` at $n=100$, `<= 16` at $n=1000$!), **or** ($d \ge 2$) $\Lambda(\mathbf{v})$ contains a **$d$-dimensional relation sublattice** of tiny geometric-mean zonotope volume $\mathcal{Z}_d(M)^{1/d} \le \frac{n+1}{n-1} C_n$.

*Proof.*
1. The dual lattice of the projected lattice $\pi_d \mathbb{Z}^n \subset W$ is precisely $L_d = W \cap \mathbb{Z}^n$, so $\det(\pi_d \mathbb{Z}^n) = \det(L_d)^{-1} = \det(M M^\top)^{-1/2}$. Meanwhile, the linear map $T_M : W \to \mathbb{R}^d$ given by $T_M(x) = M x$ satisfies $T_M(\pi_d x) = M x$ for all $x \in \mathbb{R}^n$ (as rows of $M$ lie in $W$) and has Jacobian $|\det(T_M)| = \det(M M^\top)^{1/2}$. Hence
   $$\frac{\operatorname{vol}_d(\pi_d([\delta, 1 - \delta]^n))}{\det(\pi_d \mathbb{Z}^n)} = \det(M M^\top)^{1/2} \operatorname{vol}_d(\pi_d([\delta, 1 - \delta]^n)) = \operatorname{vol}_d\!\bigl(M\cdot[\delta, 1 - \delta]^n\bigr) = (1 - 2\delta)^d \sum_{|I| = d} |\det M_I|,$$
   where the last equality is Shephard's exact zonotope volume formula.
2. Plugging $\operatorname{Flt}_{\mathrm{sym}}(n) = n$ into Beck–Everett Theorem 3.2 gives $0 < \|\mathbf{m}\|_1 \le \frac{n}{1 - 2/(n+1)} = \frac{n(n+1)}{n-1} = n + 2 + \frac{2}{n-1}$, whose floor equals $n + 2$ for all $n \ge 4$.
3. Applying Wang–Xue Theorem 1.1 to $\mathsf{Z}_{\delta, \gamma}(\mathbf{v}, \mathbf{s})$ yields, for every $\gamma > 0$, a projection $\pi_d$ with $\bigl(\operatorname{vol}_d(\pi_d \mathsf{Z}_{\delta, \gamma}) / \det(\pi_d \mathbb{Z}^n)\bigr)^{1/d} \le C_n$. Since the lattice width along $\mathbf{v}$ grows linearly in $\gamma$ whenever $\pi_d(\mathbf{v}) \neq \mathbf{0}$, for sufficiently large $\gamma$ the minimizing projection must satisfy $\pi_d(\mathbf{v}) = \mathbf{0}$ (forcing $L_d \subset \Lambda(\mathbf{v})$ and $d \le n - 1$). Substituting (1) yields $(1 - 2\delta) \mathcal{Z}_d(M)^{1/d} \le C_n$. $\square$

---

## 3. Theorem 2: Unconditional Reisner–Minkowski Successive-Minima Lower Bound & PR #98 Gauss Identity (`HYPOTHESIS`)

### Theorem 2 (Unconditional Successive-Minima Lower Bound on $\mathcal{Z}_d(M)$)
Let $L_d \subset \Lambda(\mathbf{v})$ be **any** primitive rank-$d$ integer relation sublattice ($1 \le d \le n - 1$) with integer basis $M \in \mathbb{Z}^{d \times n}$ and $\ell_1$-successive minima $\lambda_1^{(1)}(L_d) \le \dots \le \lambda_d^{(1)}(L_d)$. Then **unconditionally**:
1. **Reisner–Minkowski Successive-Minima Inequality:**
   $$\mathcal{Z}_d(M) \;=\; \sum_{|I| = d} |\det M_I| \;\ge\; \frac{1}{d!} \prod_{j=1}^d \lambda_j^{(1)}(L_d) \;\ge\; \frac{\lambda_1^{(1)}(\Lambda(\mathbf{v}))^d}{d!}.$$
2. **Disjoint-Block Product Law:** If $M = M_1 \oplus \dots \oplus M_r$ decomposes into support-disjoint blocks of ranks $d_1, \dots, d_r$ ($\sum d_j = d$), then $\mathcal{Z}_d(M) = \prod_{j=1}^r \mathcal{Z}_{d_j}(M_j)$ identically.
3. **Exact PR #98 2D Gauss Lattice Identity ($d = 2, n = 3$):** For any primitive triple $\mathbf{v} = (v_1, v_2, v_3) \in \mathbb{Z}_{\ge 1}^3$ ($\gcd = 1$) and Lagrange–Gauss reduced basis $\{\mathbf{b}_1, \mathbf{b}_2\}$ of $\Lambda(\mathbf{v})$ ($\mathbf{b}_1 \times \mathbf{b}_2 = +\mathbf{v}$), $M = [\mathbf{b}_1; \mathbf{b}_2]$ satisfies
   $$\mathcal{Z}_2([\mathbf{b}_1; \mathbf{b}_2]) \;=\; v_1 + v_2 + v_3 \;=\; \|\mathbf{v}\|_1 \;\ge\; \frac{\lambda_1^{(1)}(\Lambda(\mathbf{v}))\,\lambda_2^{(1)}(\Lambda(\mathbf{v}))}{2}.$$

*Proof.*
1. Put $P_M := M \cdot [-\frac{1}{2}, \frac{1}{2}]^n \subset \mathbb{R}^d$, a centrally symmetric zonotope of volume $\operatorname{vol}_d(P_M) = \mathcal{Z}_d(M)$ and support function $h_{P_M}(\mathbf{y}) = \max_{\mathbf{x} \in [-1/2, 1/2]^n} \langle \mathbf{y}, M\mathbf{x}\rangle = \frac{1}{2}\|M^\top \mathbf{y}\|_1$. Its polar body is
   $$P_M^\circ = \left\{\mathbf{y} \in \mathbb{R}^d : \|M^\top \mathbf{y}\|_1 \le 2\right\}.$$
   Because $\mathbf{z} \mapsto M^\top \mathbf{z}$ is a $\mathbb{Z}$-isomorphism $\mathbb{Z}^d \xrightarrow{\sim} L_d$, the successive minima of the convex body $P_M^\circ$ with respect to $\mathbb{Z}^d$ are precisely $\mu_j(P_M^\circ, \mathbb{Z}^d) = \frac{1}{2}\lambda_j^{(1)}(L_d)$ ($j = 1, \dots, d$). By **Minkowski's Second Theorem** (1896),
   $$\operatorname{vol}_d(P_M^\circ) \;\le\; \frac{2^d}{\prod_{j=1}^d \mu_j(P_M^\circ, \mathbb{Z}^d)} \;=\; \frac{4^d}{\prod_{j=1}^d \lambda_j^{(1)}(L_d)}.$$
   By **Reisner's Exact Zonotope Mahler Theorem** (1985, *Mathematika* 32 / *Math. Z.* 192), every centrally symmetric zonotope $P_M \subset \mathbb{R}^d$ satisfies $\operatorname{vol}_d(P_M)\cdot\operatorname{vol}_d(P_M^\circ) \ge \frac{4^d}{d!}$. Dividing yields $\mathcal{Z}_d(M) = \operatorname{vol}_d(P_M) \ge \frac{4^d / d!}{\operatorname{vol}_d(P_M^\circ)} \ge \frac{1}{d!}\prod_{j=1}^d \lambda_j^{(1)}(L_d)$.
2. By block-diagonal Laplace expansion, every nonzero $d \times d$ minor of $M_1 \oplus \dots \oplus M_r$ selects exactly $d_j$ columns from block $j$ and factors as $\prod_{j=1}^r |\det (M_j)_{I_j}|$.
3. For $M = [\mathbf{b}_1; \mathbf{b}_2] \in \mathbb{Z}^{2 \times 3}$, the three $2 \times 2$ minors are up to sign the coordinates of $\mathbf{b}_1 \times \mathbf{b}_2 = (v_1, v_2, v_3)$, so $\mathcal{Z}_2(M) = v_1 + v_2 + v_3$, and (1) gives $\ge \frac{1}{2}\lambda_1^{(1)}\lambda_2^{(1)}$. $\square$

### Corollary 2A (Multi-Relation Successive-Minima Forcing, *Conditional on Wang–Xue Dec 2026*)
Combining Theorem 1(3) and Theorem 2(1), every counterexample or tight instance $\mathbf{v}$ admits a dimension $d \in \{1, \dots, n - 1\}$ and $d$ linearly independent relations in $\Lambda(\mathbf{v})$ with
$$\left(\prod_{j=1}^d \lambda_j^{(1)}(L_d)\right)^{1/d} \;\le\; (d!)^{1/d}\,\frac{n + 1}{n - 1}\,C_n \;\approx\; d\log n.$$
Check 1 certifies pure-integer rational brackets on these exact thresholds across $n = 5..1000$:

| $n$ | $C_n$ (certified bracket) | $d = 1$ ($\|\mathbf{m}\|_1 \le$) | WX 1D ($n+2$) | Beck–Everett ($2n+3$) | $d = 2$ ($\sqrt{\lambda_1\lambda_2} \le$) | $d = 3$ ($(\lambda_1\lambda_2\lambda_3)^{1/3} \le$) |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | `[3.4009, 3.4015]` | **`5`** | 7 | 13 | `7.22` | `9.27` |
| 10 | `[4.8398, 4.8408]` | **`5`** | 12 | 23 | `8.37` | `10.75` |
| 20 | `[6.4451, 6.4471]` | **`7`** | 22 | 43 | `10.08` | `12.95` |
| 50 | `[8.7309, 8.7360]` | **`9`** | 52 | 103 | `12.86` | `16.52` |
| 100 | `[10.5319, 10.5419]` | **`10`** | 102 | 203 | `15.21` | `19.54` |
| 500 | `[14.8107, 14.8607]` | **`14`** | 502 | 1003 | `21.10` | `27.11` |
| **1000** | `[16.6586, 16.7586]` | **`16`** | 1002 | 2003 | **`23.75`** | **`30.51`** |

*(Check 2 also confirms that overlapping coherent structure strictly shrinks $\mathcal{Z}_d^{1/d}$: Wills $\{1..5\}$ gives $\mathcal{Z}_3^{1/3} = 2.410$ and 5-AP gives $2.714$, versus $4.000$ for 3 disjoint 4-quadruplets!)*

---

## 4. Theorem 3: Honest Prime-Cluster Diagnosis, PR #55 `Q_5` Quadruplet Monster, & 4-Engine Unification (`REPRODUCED` / `HYPOTHESIS`, Checks 3–5)

1. **Honest Diagnosis on High-Height Consecutive Primes `[1009..1171]` & Mixed `[1018] U 24 hi-primes` (Check 3):**
   Testing PR #55's flat `Q_5` AND `$B_{v_1}$`-excised `Q_5` directly on `[1009..1171]` (and mixed `[1018] U 24 hi-primes`, where $t = 1/2$ fails) yields **negative** bounds (`flat Q5 = -5.0612`, `B_{v1}-excised Q5 = -0.7193`, `max_m_exc = 24`!). Why? Because `[1009..1171]` is a tight cluster ($v_n / v_1 = 1.16$, gaps $\le 162$), producing a coherent 24-runner spike near $t \approx 1/1090$ (not a dispersed set). Both benchmarks are instead closed in 1 line by **PR #70 Discrete Ramanujan $\nu_{26}^*$** ($\mathbb{E}[M_V] = 0$, $t = 1/26$) AND **PR #91 Origin Ratio** ($t = 1/26234$).
2. **Where PR #55 `Q_5` Actually Crushes Everything Else (Check 4):**
   Constructing an explicit scale-spread mixed even/odd `n = 16`, $10^{72}$-height **`100%-Quadruplet` Monster** ($4$ disjoint additive quadruplets $b_{a_s} + b_s^* = b_{b'_s} + b_{c_s}$ with $b_1 = 17$ and $b_{j+1} > 28 H_{16} b_j$) simultaneously defeats:
   - PR #91 Origin Ratio ($v_{16} \gg 16 v_1$) and PR #91 Coprime Ceiling ($> 10^{50}\times$ above $\frac{15}{2} C_{16}$);
   - $t = 1/2$ (contains even speeds) and PR #70 Golden-Window $\nu_{17}^*$ ($17 \in V$);
   - Beck–Everett ($2n + 3 = 35$), PR #99 ($M^*(16)$), Wang–Xue 1D ($18$), AND Wang–Xue Subspace $d = 1$ ($\le 6$) because $R_1(\mathbf{v}) = 4$ and $R_\infty(\mathbf{v}) = 1$!
   Yet **PR #55 Theorem 1A** certifies it **unconditionally** in exact `Fraction` arithmetic: $\Phi_5(16, 16) = 0.097178 > \mathcal{L}_{\mathrm{rank}} = 0.008937$ (margin **`+0.088242 > 0`**, $g(V; \frac{1}{17}) > 0$)!
3. **4-Engine Unified Master Certifier (`8/8` Boss Benchmarks, Check 5):**

| Boss Benchmark | Regime / Defeated Methods | Winning Engine (Exact Certificate) |
|---|---|---|
| 1. Tight $\{1, 2, 4, 5, 7\}$ ($g = 0$) | Defeats Origin Ratio (`7 > 5`) & ALL continuous engines | **Engine 1 (PR #70 Ramanujan `nu_6^*`):** $\mathbb{E}[M] = 0, t = 1/6$ |
| 2. High-Height Primes `[1009..1171]` | Defeats `DP-DS` (`1.0485`), PR #99 (`R_inf=1`), `Q_5` | **Engine 1 (PR #91 Origin / PR #70 `nu_26^*`):** $t = 1/26234$ & $1/26$ |
| 3. Mixed `[1018] U 24 Hi-Primes` | Defeats $t=1/2$, `DP-DS`, PR #99, `Q_5` | **Engine 1 (PR #91 Origin / PR #70 `nu_26^*`):** $t = 1/26234$ & $1/26$ |
| 4. Prime-Free `Comp-28` ($n = 28$) | Defeats PR #97 PropDiv `DP-DS` (`1.0821 > 1`) | **Engine 2 (PR #100 Dual-Family Full-GCD):** `0.902041 < 1` |
| 5. PR #91 `V_hc40` Hard Core | Defeats Engine 1 & PR #88 (`1.3385`) | **Engine 2 (PR #100 Dual-Family PropDiv):** `0.945591 < 1` |
| 6. ALL-$10^{50}$ 2-Scale Monster ($n = 24$) | Zero scale gap, $\min V > 10^{50}$, $\gcd = 1$ | **Engine 2 (PR #98 Exact 2-Scale):** `0.837832 < 1` (zero arc scan!) |
| 7. Scale-Spread 100%-Quadruplets ($n = 16$) | Defeats Engines 1, 2, 4 ($R_1 = 4$, $10^{72}$) | **Engine 3 (PR #55 `Q_5` Matroid-Rank):** margin `+0.088242 > 0` |
| 8. Zero-Gap Sparse $10^{68}$ Monster ($n = 10$) | Exceeds PR #91 by $> 10^{65}\times$, zero gap | **Engine 4 (PR #99 + Beck–Everett):** $R_1 \ge R_\infty \ge 25 > 23$ (Shifted!) |

---

## 5. Prior-Art Alignment & Exact Verification (`LITERATURE` / `REPRODUCED`, Check 6)

Per `AGENTS.md` evidence and citation discipline, we formally align our recent PRs with two key 2026 papers verified in Check 6:
1. **Beck & Everett (`arXiv:2609.06259v3`, Nov 24, 2026) vs. PR #99:** Beck–Everett Theorem 2 already established the common-start parity-filtered Product-Window relation bound $0 < \|\mathbf{m}\|_1 \le 2n + 3$ (with $\sum m_j$ odd) via cosine-bump autocorrelation windows, and Theorem 5 proved $0 < \|\mathbf{m}\|_1 \le \frac{n+1}{n-1}\operatorname{flt}_{\mathrm{sym}}(n)$ via the Lonely Runner zonotope. PR #99's adaptive even B-spline proof remains a self-contained elementary proof for Shifted LRC ($R_\infty(\mathbf{v}) \ge M^*(n) \sim \frac{e}{2\pi} n\ln n$), while Beck–Everett provides the sharper linear $\ell_1$ bound (and Wang–Xue `arXiv:2612.28987v1` conditionally sharpens it to $n + 2$ in 1D and $e\log n + O(1)$ in Subspace Flatness).
2. **Alathea Jensen (`arXiv:2605.27941v1`, May 27, 2026) vs. PR #97 Theorem 1:** Jensen Section 4.1 derived an exact two-function Fourier integral formula for unequal thresholds $\mu(\operatorname{safe}(u, \delta_1) \cap \operatorname{safe}(v, \delta_2))$. Check 6 confirms the exact complement identity $\mu(\operatorname{safe}(u, \delta_1) \cap \operatorname{safe}(v, \delta_2)) = 1 - 2\delta_1 - 2\delta_2 + \mu(B_u(\delta_1) \cap B_v(\delta_2))$ across **`128/128`** pairs against PR #97 Theorem 1. Check 6 also verifies **Jensen Lemma 3.1** (summing $\operatorname{safe}(s, \delta, t + i/m)$ over arithmetic progressions to produce mixed thresholds $\operatorname{safe}(\operatorname{lcm}(s, m), \|\hat{m}\delta\|, t)$) to **exact `Fraction` equality on `1,800/1,800` tuples** — an exact mixed-threshold reduction natively compatible with PR #97–#98's multi-radius oracles!

---

## 6. Remaining Open Frontier (`OPEN QUESTION`)

1. **Closing the Matroid-Rank-Collapse Bridge:** Theorem 1(3) + Theorem 2(1) show that (conditional on Wang–Xue Dec 2026) any counterexample without an ultra-short relation $\|\mathbf{m}\|_1 \le e\log n + O(1)$ must admit a $d \ge 2$-dimensional relation sublattice $L_d$ with $\mathcal{Z}_d(M)^{1/d} \le e\log n + O(1)$, while PR #55 Theorem 1A shows `Q_5` fails only under matroid rank collapse ($\mathcal{L}_{\mathrm{rank}} > \frac{1}{30}$). Turning low-volume $d$-zonotope / matroid rank collapse into an unconditional GAP/unwrapping or Dual-Family `DP-DS` certificate remains the central open bridge.
2. **Independent Peer Review of Dec 2026 Flatness Preprints:** Wang–Xue (`arXiv:2612.28987v1`) and Song–Zhang (`arXiv:2612.24261v1`) remain unrefereed preprints; Theorem 1(2)–(3) and Corollary 2A stay explicitly conditional until established.
3. **Next Concrete Targets:** Stress-testing PRs #93–#94 against Chengyi Fang's sharper `n / 125` (`476`-runner, `hexagon:2611.01188v1`) shifted cover and wiring Jensen Lemma 3.1's AP mixed-threshold reduction into PR #97–#100's multi-radius `DP-DS` oracle.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-subspace-flatness-zonotope-reisner-q5-bridge-and-prior-art-lrc/check_subspace_flatness_zonotope_reisner_q5_bridge_and_prior_art_lrc.py
python3 -m unittest discover -s tests
```
