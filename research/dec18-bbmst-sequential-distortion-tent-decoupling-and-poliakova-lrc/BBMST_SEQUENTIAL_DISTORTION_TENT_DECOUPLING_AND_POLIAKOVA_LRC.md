# BBMST Sequential Distortion, Unaligned Tent Scale-Decoupling, and the Poliakova Shift-Invariance Diagnostic for the Lonely Runner Conjecture

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1, 2A, 2B, and 3 (Analytic Proofs):** `HYPOTHESIS` — complete elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact rational-interval `Fraction` verification (`python3 -W error`, zero discretization error and zero floating-point trust in any inequality, integral, or witness) passing all `6/6` checks (`52.47s`) alongside all `25/25` existing repository unit tests (`1.340s`).
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973); Balister, Bollobás, Morris, Sahasrabudhe & Tiba, *On the Erdős covering problem: the density of the uncovered set*, Annals of Mathematics **196** (2022), 297–345 (the Distortion Method); Daria Poliakova, *More (shifted) runners, less loneliness*, `arXiv:2609.23952` (Sep 20, 2026, proving $E_n \ge \lfloor n/287 \rfloor$ linear failure for shifted LRC); and prior repository notes (PR #72, PR #74, PR #81, PR #84–#85).
- **Analytic Common-Start $L^2$ Martingale Bound for General Unstructured $V$:** `OPEN QUESTION` — proving an unconditional all-$V$ analytic upper bound guaranteeing $\mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}] < 1$ (harvesting common-start $s_i = 0$ correlation to cross Poliakova's barrier without finite interval construction).

---

## 1. Conventions and Strategic Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, threshold $\delta = \frac{1}{n+1}$, bad sets $B_v^{(s)} := \{t \in \mathbb{T} : \|v t + s\| < \delta\}$ (writing $B_v := B_v^{(0)}$ for common start), multiplicity $M_V(t) := \sum_{v \in V} \mathbf{1}_{B_v}(t)$, and lonely Lebesgue measure $g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}$.

### Why BBMST Sequential Distortion Breaks PR #84/#85's Signed-Polynomial Wall
In PR #84–#85, static global weights paired with high-degree signed Bonferroni polynomials $P_{2d+1}^{\mathrm{skip}}(M_V)$ faced a fundamental tension: raising $d$ shrank interior defects as $O(1/d)$, but drove exterior tails to $-10^{17}$ at any unexcised giant or Zone-3 collision.

The **Distortion Method** of Balister–Bollobás–Morris–Sahasrabudhe–Tiba (BBMST, *Annals of Math.* 2022) eliminates signed high-degree polynomials altogether:
1. Partition $V = V_1 \sqcup V_2 \sqcup \dots \sqcup V_T$ into stages with $|V_T| \le \lfloor n / 2 \rfloor$ (so the unconditional mean of the final stage is **already strictly below $1$**: $\frac{2|V_T|}{n+1} < 1$!).
2. Construct a **strictly nonnegative** probability measure $\mathbb{P}_0 \to \mathbb{P}_1 \to \dots \to \mathbb{P}_{T-1}$ sequentially, zeroing out $B^{(j)} = \bigcup_{v \in V_j} B_v$ at stage $j$ while excising/capping over-saturated cells ($\alpha_j(I) > \tau_j$) to keep $\|X_j\|_{L^2}^2$ uniformly controlled.
3. Finish with **degree-1 Markov** $\mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}] < 1$ and Cauchy–Schwarz — **zero Bonferroni polynomials, zero $-10^{17}$ exterior blowup, and zero Bohr-peak search**!

Simultaneously, **Poliakova (`arXiv:2609.23952`, Sep 2026)** proves that for arbitrarily shifted runners $s_i \in \mathbb{T}$, $\inf_{v, s} \max_t \min_i \|s_i + v_i t\| = \frac{1}{n + 1 + E_n}$ with $E_n \ge \lfloor n/287 \rfloor$ ($E_n \ge 1$ for all $n \ge 95$). This imposes a mandatory **Shift-Invariance Litmus Test**: any general all-$n$ proof must explicitly harvest common-start $s_i = 0$ positive overlap (Theorem 3) rather than relying solely on shift-invariant bounds.

---

## 2. Theorem 1: Exact BBMST Inductive Binary-Scaling $L^2$ Identity & Degree-1 Survival (`HYPOTHESIS`)

**Theorem 1.** Let $(\Omega, \mu)$ be a probability space, let $V = V_1 \sqcup \dots \sqcup V_T$, let $B^{(j)} := \bigcup_{v \in V_j} B_v$, $G^{(j)} := \Omega \setminus B^{(j)}$, and $G_{\le j} := \bigcap_{i=1}^j G^{(i)}$. Let $\mathcal{F}_0 \prec \mathcal{F}_1 \prec \dots \prec \mathcal{F}_{T-1}$ be any nested sequence of finite measurable partitions of $\Omega$, and fix saturation caps $\tau_1, \dots, \tau_{T-1} \in (0, 1)$. Define $X_0 \equiv 1$ ($d\mathbb{P}_0 = d\mu$), and inductively for $j = 1, \dots, T - 1$:
- On each cell $I \in \mathcal{F}_{j-1}$ with $\mathbb{P}_{j-1}(I) > 0$, set $\alpha_j(I) := \mathbb{P}_{j-1}(B^{(j)} \mid I) \in [0, 1]$.
- Partition $\mathcal{F}_{j-1}$ into healthy cells $\mathcal{H}_j := \{I : \alpha_j(I) \le \tau_j\}$ and over-saturated cells $\mathcal{O}_j := \{I : \alpha_j(I) > \tau_j\}$, with $\varepsilon_j := \sum_{I \in \mathcal{O}_j} \mathbb{P}_{j-1}(I)$.
- Define the unnormalized nonnegative density on each cell $I \in \mathcal{F}_{j-1}$ by
  $$\widetilde{X}_j(t) := X_{j-1}(t)\, \mathbf{1}_{G^{(j)}}(t) \cdot \begin{cases} \dfrac{1}{1 - \alpha_j(I)}, & I \in \mathcal{H}_j, \\[8pt] 0, & I \in \mathcal{O}_j. \end{cases}$$
Then for every $j = 1, \dots, T - 1$:
1. *(Exact Normalization & Non-Collapse)* $Z_j := \int_\Omega \widetilde{X}_j\,d\mu = 1 - \varepsilon_j$. By Markov's inequality on $\alpha_j(I)$, $\varepsilon_j < \mathbb{P}_{j-1}(B^{(j)}) / \tau_j$, so whenever $\mathbb{P}_{j-1}(B^{(j)}) < \tau_j$ we have $Z_j > 0$ and $X_j := \widetilde{X}_j / Z_j$ defines a probability measure $d\mathbb{P}_j = X_j\,d\mu$ supported on $G_{\le j}$.
2. *(Inductive Binary-Scaling Invariant)* On every cell $I \in \mathcal{F}_{j-1}$, $X_{j-1}(t) = c_{j-1}(I)\,\mathbf{1}_{G_{<j}}(t)$ takes at most two values $\{0, c_{j-1}(I)\}$.
3. *(Exact One-Step $L^2$ Growth Identity)*
   $$\|X_j\|_{L^2(\mu)}^2 = \frac{1}{(1 - \varepsilon_j)^2} \sum_{I \in \mathcal{H}_j} \frac{1}{1 - \alpha_j(I)} \int_I X_{j-1}^2\,d\mu \le \frac{1}{(1 - \varepsilon_j)^2 (1 - \tau_j)} \|X_{j-1}\|_{L^2(\mu)}^2.$$
4. *(Degree-1 Markov + Cauchy–Schwarz Survival Bound)* If the final stage satisfies $\mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}] = 1 - \gamma < 1$ ($\gamma > 0$), then
   $$\mu\!\left(\{t \in \Omega : M_V(t) = 0\}\right) \ge \frac{\gamma^2}{\|X_{T-1}\|_{L^2(\mu)}^2} > 0.$$

### Proof of Theorem 1
1. On each $I \in \mathcal{H}_j$, $\int_I \widetilde{X}_j\,d\mu = \frac{1}{1 - \alpha_j(I)} \mathbb{P}_{j-1}(I \cap G^{(j)}) = \mathbb{P}_{j-1}(I)$. Summing over $\mathcal{H}_j$ gives $Z_j = 1 - \varepsilon_j$. Since $\alpha_j(I) > \tau_j$ on $\mathcal{O}_j$, $\tau_j \varepsilon_j < \sum_{I \in \mathcal{O}_j} \alpha_j(I)\mathbb{P}_{j-1}(I) \le \mathbb{P}_{j-1}(B^{(j)})$ (strict when $\varepsilon_j > 0$, trivial when $\varepsilon_j = 0$ and $\mathbb{P}_{j-1}(B^{(j)}) \ge 0$), ensuring $Z_j > 0$ whenever $\mathbb{P}_{j-1}(B^{(j)}) < \tau_j$.
2. Base case $j = 1$: $X_0 \equiv 1$ on $\mathcal{F}_0$. Inductive step: on $I \in \mathcal{F}_{j-1}$, $X_j(t)$ equals either $0$ (if $I \in \mathcal{O}_j$) or $\frac{c_{j-1}(I)}{Z_j(1 - \alpha_j(I))}\mathbf{1}_{G_{\le j}}(t)$ (if $I \in \mathcal{H}_j$). Since $\mathcal{F}_j$ refines $\mathcal{F}_{j-1}$, every cell $I' \in \mathcal{F}_j$ lies inside a single $I \in \mathcal{F}_{j-1}$, preserving the two-valued form $c_j(I')\mathbf{1}_{G_{\le j}}(t)$.
3. Because $X_{j-1}(t)^2 = c_{j-1}(I) X_{j-1}(t)$ on $I$,
   $$\int_I \widetilde{X}_j^2\,d\mu = \frac{c_{j-1}(I)}{(1 - \alpha_j(I))^2}\int_I X_{j-1}\mathbf{1}_{G^{(j)}}\,d\mu = \frac{c_{j-1}(I)\,\mathbb{P}_{j-1}(I)}{1 - \alpha_j(I)} = \frac{1}{1 - \alpha_j(I)}\int_I X_{j-1}^2\,d\mu.$$
   Summing over $I \in \mathcal{H}_j$ and dividing by $Z_j^2 = (1 - \varepsilon_j)^2$ gives the exact identity; using $1 - \alpha_j(I) \ge 1 - \tau_j$ yields the upper bound.
4. Put $S_0 := \{t \in \Omega : M_V(t) = 0\}$. On $\operatorname{supp}(X_{T-1}) \subset G_{<T}$, $\mathbf{1}_{S_0} = \mathbf{1}_{M_{V_T} = 0} \ge 1 - M_{V_T}$, so $\int_{S_0} X_{T-1}\,d\mu \ge 1 - \mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}] = \gamma > 0$. By Cauchy–Schwarz, $\gamma \le \sqrt{\mu(S_0)}\,\|X_{T-1}\|_{L^2(\mu)}$. $\square$

---

## 3. Theorems 2A & 2B: Flat Total-Variation & Unaligned Tent $1/v^2$ Scale-Decoupling (`HYPOTHESIS`)

### Theorem 2A (Exact Flat Interval & Bounded-Variation Scale-Decoupling)
For every interval $I = [a, b] \subset \mathbb{R}$ of length $L > 0$, every integer $v \ge 1$, every $\delta \in (0, \frac{1}{2})$, and every shift $s \in \mathbb{R}$,
$$\mathbb{E}_{\mathrm{unif}, I}\!\left[B_v^{(s)}\right] := \frac{1}{L}\int_a^b B_v^{(s)}(t)\,dt \le 2\delta + \frac{2\delta(1 - 2\delta)}{v L},$$
with exact zero-slack equality at $v L = 2\delta$ when $I$ is fully covered by a bad arc. Consequently, for any piecewise-constant BBMST probability density $X_{T-1}(t) = \sum_{r=1}^R w_r \mathbf{1}_{I_r}(t)$ supported on $R$ disjoint intervals of $G_{<T}$ (total variation $\operatorname{TV}(X_{T-1}) = 2\sum_{r=1}^R w_r$),
$$\mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_{\mathrm{fast}}}] \le \frac{2|V_{\mathrm{fast}}|}{n + 1} + \delta(1 - 2\delta)\,\operatorname{TV}(X_{T-1}) \sum_{v \in V_{\mathrm{fast}}} \frac{1}{v}.$$

**Proof.** Substitute $u = v t + s$, mapping $[a, b]$ to an interval of length $v L = m + \theta$ ($m \in \mathbb{Z}_{\ge 0}$, $\theta \in [0, 1)$). Each of the $m$ complete unit periods contributes exactly $2\delta$; the fractional remainder of length $\theta$ contributes at most $\min(\theta, 2\delta)$, giving excess $\min(\theta, 2\delta) - 2\delta\theta \le 2\delta(1 - 2\delta)$ (attained at $\theta = 2\delta$). Dividing by $v L$ yields the single-interval bound; summing $w_r L_r \mathbb{E}_{\mathrm{unif}, I_r}[B_v]$ over $r = 1, \dots, R$ with $\sum w_r L_r = 1$ gives the TV bound. $\square$

### Theorem 2B (Unaligned Tent Potential Upgrade: $1/v \to 1/v^2$ for Arbitrary Intervals & Shifts)
For any interval $I = [a, b]$ of length $L > 0$, define the symmetric tent probability density $w_{\mathrm{tent}, I}(t) := \frac{2}{L}\bigl(1 - \frac{2|t - (a+b)/2|}{L}\bigr)\mathbf{1}_{[a, b]}(t)$. Then for **every** integer $v \ge 1$, **every** $\delta \in (0, \frac{1}{2})$, and **every** shift $s \in \mathbb{R}$ (with **zero** phase-locking assumption):
$$\mathbb{E}_{w_{\mathrm{tent}, I}}\!\left[B_v^{(s)}\right] \le 2\delta + \frac{2\delta(1 - 2\delta)}{(v L)^2}.$$
Moreover, replacing flat density by $w_{\mathrm{tent}, I_r}$ on each wide surviving interval $|I_r| \ge L_{\min}$ of a BBMST measure ($d\mathbb{P}^{\mathrm{tent, wide}} = \sum_{|I_r| \ge L_{\min}} p_r w_{\mathrm{tent}, I_r}\,dt$) satisfies the exact $L^2$ identity $\|X^{\mathrm{tent, wide}}\|_2^2 = \frac{4}{3}\|X^{\mathrm{flat, wide}}\|_2^2$ and the universal quadratic-decay fast-tail bound
$$\mathbb{E}_{\mathbb{P}^{\mathrm{tent, wide}}}[M_{V_{\mathrm{fast}}}] \le \frac{2|V_{\mathrm{fast}}|}{n + 1} + \frac{2\delta(1 - 2\delta)}{L_{\min}^2} \sum_{v \in V_{\mathrm{fast}}} \frac{1}{v^2}.$$

**Proof.** On $[-\frac{1}{2}, \frac{1}{2}]$, let $g(u) := \mathbf{1}_{|u| < \delta} - 2\delta$, $G_1(u) := \int_0^u g(x)\,dx$, and $G_2(u) := \int_0^u G_1(x)\,dx$, extended $1$-periodically. Since $G_1(u) = (1 - 2\delta)u$ on $[0, \delta]$, $G_1(u) = 2\delta(\frac{1}{2} - u)$ on $[\delta, \frac{1}{2}]$, and $G_1$ is odd with $G_1(0) = G_1(\frac{1}{2}) = 0$, $G_2$ is even, $C^1$, piecewise quadratic, achieves its minimum $G_2(0) = 0$, and achieves its maximum at $u = \frac{1}{2}$:
$$G_2\!\left(\frac{1}{2}\right) = \frac{(1 - 2\delta)\delta^2}{2} + \delta\left(\frac{1}{2} - \delta\right)^2 = \frac{\delta(1 - 2\delta)}{4}\bigl(2\delta + 1 - 2\delta\bigr) = \frac{\delta(1 - 2\delta)}{4}.$$
Hence $\Phi_v^{(s)}(t) := \frac{1}{v^2} G_2(v t + s)$ satisfies $(\Phi_v^{(s)})'' = B_v^{(s)} - 2\delta$ (distributional) and $0 \le \Phi_v^{(s)}(t) \le \frac{\delta(1 - 2\delta)}{4 v^2}$ everywhere. Integrating by parts twice against $w_{\mathrm{tent}, I}$ (whose distributional second derivative is $\frac{4}{L^2}(\delta_a - 2\delta_{(a+b)/2} + \delta_b)$):
$$\mathbb{E}_{w_{\mathrm{tent}, I}}\!\left[B_v^{(s)}\right] - 2\delta = \frac{4}{L^2}\left(\Phi_v^{(s)}(a) + \Phi_v^{(s)}(b) - 2\Phi_v^{(s)}\!\left(\frac{a + b}{2}\right)\right) \le \frac{4}{L^2} \cdot \frac{2\delta(1 - 2\delta)}{4 v^2} = \frac{2\delta(1 - 2\delta)}{(v L)^2}.$$
Finally, $\int_a^b w_{\mathrm{tent}, I}(t)^2\,dt = \frac{4}{3 L} = \frac{4}{3}\int_a^b (\frac{1}{L})^2\,dt$, giving $\|X^{\mathrm{tent, wide}}\|_2^2 = \frac{4}{3}\|X^{\mathrm{flat, wide}}\|_2^2$. $\square$

---

## 4. Theorem 3: Exact Common-Start Overlap-Harvesting Identity (`HYPOTHESIS`)

**Theorem 3.** For any partition $V = V_1 \sqcup V_2$ with $\mu_1 := \operatorname{meas}(B^{(1)}) < 1$ and uniform conditional measure $\mathbb{P}_1$ on $G_1 := \mathbb{T} \setminus B^{(1)}$,
$$\mathbb{E}_{\mathbb{P}_1}[M_{V_2}] = \frac{2|V_2|}{n + 1} - \frac{\sum_{v \in V_2} \operatorname{Cov}\!\left(B_v,\, \mathbf{1}_{B^{(1)}}\right)}{1 - \mu_1},$$
where $\operatorname{Cov}(B_v, \mathbf{1}_{B^{(1)}}) := \operatorname{meas}(B_v \cap B^{(1)}) - 2\delta \mu_1$.

**Proof.** For each $v \in V_2$, $\operatorname{meas}(B_v \cap G_1) = 2\delta - \operatorname{meas}(B_v \cap B^{(1)}) = 2\delta(1 - \mu_1) - \operatorname{Cov}(B_v, \mathbf{1}_{B^{(1)}})$. Dividing by $1 - \mu_1$ and summing over $v \in V_2$ gives the exact identity. $\square$

---

## 5. Zero-Discretization Pure-`int`/`Fraction` Certificates (`REPRODUCED`)

Running `python3 -W error research/dec18-bbmst-sequential-distortion-tent-decoupling-and-poliakova-lrc/check_bbmst_sequential_distortion_tent_decoupling_and_poliakova_lrc.py` certifies all `6/6` checks in `52.47s` with **zero discretization error** and **zero floating-point trust** (exact rational-interval merging and $O(1)$ exact period-overlap formulas), alongside `25/25` repo unit tests (`1.340s`):

### Checks 1–3: Exact BBMST Identities, Tent Bounds, & Common-Start Sign Flip
- **Check 1 (Theorem 1):** On a 3-stage nested BBMST distortion ($n = 20$, `cell_counts = [4, 16]`, $\tau = \frac{3}{4}$), verifies exact rational $L^1 = 1$, exact one-step $L^2$ recurrence (`||X_1||_2^2 = 1.7978`, `||X_2||_2^2 = 7.6288`), and `E_P2[M_V3] = 0.95093 < 1` $\implies$ CS lower bound `g(V) >= 0.00032 <= exact meas 0.03703` (witness `709/11424`).
- **Check 2 (Theorems 2A–2B):** Certifies exact zero-slack tightness (`E = 1 == cap = 1`) at $v L = 2\delta$, verifies Theorem 2B across `162` exact unaligned `(v, L, a, shift)` quadruples (`max excess/cap = 0.8619`), and verifies the exact $\frac{4}{3}$ $L^2$-norm ratio.
- **Check 3 (Theorem 3 — Poliakova Sign Flip):** On $n = 20$ divisible core $V_1 = \{1..10\}$, $V_2 = \{12, 14, 15, 16, 18, 20, 21, 24, 27, 30\}$:
  - **Common start ($s = 0$):** $\sum \operatorname{Cov}(B_v, \mathbf{1}_{B^{(1)}}) = +0.06215 > 0 \implies \mathbb{E}_{\mathbb{P}_1}[M_{V_2}] = 0.79977 < 1$ (**PASS**).
  - **Half-period shift ($s = \frac{1}{2}$ on $V_2$):** $\sum \operatorname{Cov} = -0.02840 < 0 \implies \mathbb{E}_{\mathbb{P}_1}[M_{V_2}] = 1.02212 > 1$ (**FAIL**).

### Check 4 (Theorem 4): Zero-Discretization Continuous BBMST Proofs on 4 Diverse $n = 100$ Bosses
Using the **same blind 3-stage BBMST split** (`25 + 35 + 40`, `cell_counts = [16, 64]`, $\tau = \frac{3}{4}$) — with **ZERO Bonferroni polynomials**, **ZERO Bohr detection**, **ZERO subharmonic notches**, and **ZERO quadrature cells**:

| $n = 100$ Benchmark | Exact $\mathbb{E}_{\mathbb{P}_2}[M_{V_3}]$ | Exact $\|X_2\|_{L^2(\mathbb{T})}^2$ | Certified Continuous $g(V; \frac{1}{101}) \ge$ |
|---|---:|---:|---:|
| **PR #85 4-Giant 12-Barrier Fortress** (`5/103..6/113`) | `0.85852 < 1` | `3.263` | **`0.00613 > 0`** |
| **PR #85 Monster Spike `M = 88`** (`0` subharmonic notches!) | `0.94463 < 1` | `3.684` | **`0.00083 > 0`** |
| **First 100 Primes** (pairwise coprime, zero Zone-1!) | `0.96157 < 1` | `4.600` | **`0.00032 > 0`** |
| **12-Barrier + AP** `{1..12} U {13 + 37k}` | `0.89332 < 1` | `3.624` | **`0.00314 > 0`** |

### Check 5 (Theorem 5): BBMST Wide-Island Tent Unbounded-Tail Certificate (Up to $10^{50} + 15$)
For a 12-barrier slow core $V_{\mathrm{slow}}$ of size $60$ ($n = 100$), filtering $G_{\mathrm{slow}}$ to wide surviving islands yields `10` islands with $|I| \ge L_{\min} = 0.00071$ (`wide_meas = 0.02182`). By Theorem 2B, **ANY** $40$ distinct fast speeds $\ge v_{\mathrm{cut}} = 2{,}712$ (a **$370\times$ reduction** from PR #81's $O(n^3) \sim 10^6$ floor!) are unconditionally certified without scanning them: tested explicitly with speeds up to $10^{50} + 15$, giving $\mathbb{E}_{\mathrm{tent}}[M_{V_{\mathrm{fast}}}] \le 0.94632 < 1$, $g(V; \frac{1}{101}) \ge 0.00005 > 0$, and an explicit verified rational lonely witness!

---

## 6. Honest Exact Boundaries & Open Bridge (`OPEN QUESTION`, Check 6)

1. **Wills Measure-Zero Limit (Check 6A):** On $V = \{1, \dots, 100\}$, exact continuous BBMST returns $\mathbb{E}_{\mathbb{P}_1}[M_{61..100}] = 1.3136 > 1$, honestly reflecting the fact that $g(\{1..100\}; \frac{1}{101}) = 0$ (the lonely points $a/101$ are isolated). Moving $\Omega$ to the discrete uniform grid $\frac{1}{101}\mathbb{Z}/\mathbb{Z}$ immediately certifies $\mathbb{E}[M_V] = 0$ after excising the single common-start origin $t = 0$ (Check 6B).
2. **Poliakova Shift-Invariance Barrier (`arXiv:2609.23952`):** Because shifted LRC fails linearly with $E_n \ge \lfloor n/287 \rfloor$, any general all-$n$ BBMST proof **cannot** rely on a shift-invariant bound alone — it must prove an analytic common-start lower bound on the covariance harvest $\sum_{v \in V_T} \operatorname{Cov}(B_v, \mathbf{1}_{B_{<T}})$ (or pair BBMST distortion on non-Wills sets with a discrete modular anchor for Wills-like bounded-height sets). That analytic $L^2$-martingale + common-start covariance theorem is the exact open bridge.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-bbmst-sequential-distortion-tent-decoupling-and-poliakova-lrc/check_bbmst_sequential_distortion_tent_decoupling_and_poliakova_lrc.py
python3 -m unittest discover -s tests
```
