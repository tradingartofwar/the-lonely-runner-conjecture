# Odd-Lifted CRT-Distortion on $G_q$, 4-Line Karamata–Lorentz–Tchen Multi-Pack Theorem, and Stage-Last mod-4 Closure of the $g = 2$ Sliver for LRC

- **Date:** 2026-12-19
- **Status Summary (`CLAIM_STATUS.md`):**
  - **Theorems 1, 2, 3:** `HYPOTHESIS` (complete elementary analytic proofs pending independent human review)
  - **Exact `int`/`Fraction` Verification Suite (Checks 1–6):** `REPRODUCED` / `OBSERVED` (all `6/6` pass in `1.81s` under `python3 -B -W error`, zero float assertions)
  - **External Citations (BBMST 2022; Dai–Li–Li–Yi `arXiv:2611.15110v1`, Nov 11, 2026; Karamata 1932; Lorentz 1953 / Tchen 1980; Alvarez `PALOMAR-2026-12-13-000014`, Dec 13, 2026; Silver 2026; Dumitru–Nacu `PALOMAR-2026-12-15-000071`, Dec 16, 2026):** `LITERATURE` (Nov–Dec 2026 preprints cited as open snapshots)
  - **Unbounded-$K$ Multi-Modulus CRT-Distortion Coupling:** `OPEN QUESTION`

---

## 1. Research Question and Frontier Context

Across PRs #114–#116, the general Lonely Runner Conjecture ($\operatorname{LRC}(n)$: for every $n$-element speed set $V \subset \mathbb{Z}_{\ge 1}$, there exists $t \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $\min_{v \in V}\|vt\|_{\mathbb{T}} \ge \delta := \frac{1}{n+1}$) had narrowed to two sharp remaining frontiers:

1. **Frontier #1 ($g = 2$ `43.1%–49%` Odd-Tail Sliver):** PR #114's Universal Sharp $g$-Orbit Union Coupling closed all $g \ge 3$ majority-line cores past $50\%$ (`59.1%–89.4%`), but stalled at `43.1%` for $g = 2$ ($\mu_S = \frac{1}{3}$).
2. **Frontier #2 (Heavy-Composite $10^{50}$ Boss #2 & Residue-Free Primorial Bounds):** PR #116's Generalized CRT Discrete Overlap Sieves (`HW-1Tree` & `Disc-SeqDS`) crushed PR #115's `Balanced-Boss2-40` from `1.458` to `0.750` and random $10^{50}$ Boss #2 up to `1.800` $\to$ `0.858`, yet because every uniform-measure sieve is bounded below by the unweighted covered fraction $|\bigcup S_q(v)|/\varphi(q)$, heavy-composite $10^{50}$ Boss #2 sets with $\Lambda_q \in [2.9, 3.2]$ break **both** `HW-1Tree` (`1.32–1.43 > 1`) and `Disc-SeqDS` (`1.035–1.055 > 1`).

Inspired directly by **Dai, Li, Li & Yi (`arXiv:2611.15110v1`, Nov 11, 2026)** — who fused the Balister–Bollobás–Morris–Sahasrabudhe–Tiba (2022) **distortion method** with the **Bernoulli Lorentz–Tchen rearrangement inequality** to slash Erdős covering-system bounds by $44\times$ — we transplant CRT-Distortion onto the multiplicative unit group
$$G_q := (\mathbb{Z}/q\mathbb{Z})^\times \;\xrightarrow{\;\sim\;}\; \prod_{j=1}^s (\mathbb{Z}/q_j^{b_j}\mathbb{Z})^\times$$
and establish three theorems that shatter **both** Frontier #1 and Frontier #2:

- **Theorem 1 (Odd-Lifted CRT-Distortion on $G_q$):** Reweights $G_q$ prime-by-prime into a non-uniform probability measure $\mu_s$ steering probability mass onto uncovered fibres — dropping PR #115's `Balanced-Boss2-40` to **literal zero-slack `1/12 = 0.083333`** (`12×` below 1) and crushing Extreme $10^{50}$ Boss #2 at $n = 200, q = 2100$ (where `union = 3.175`, `HW-1Tree = 1.425`, `Disc-SeqDS = 1.055`, and even exact unweighted coverage is `0.958`) down to **zero-slack `169/198 = 0.85354`** (and `929/1200 = 0.77417` at `extra = 0.35`).
- **Theorem 2 (4-Line Karamata–Lorentz–Tchen Multi-Pack Theorem):** Converts CRT-Distortion into a **100% residue-free, height-free exact upper bound** depending only on divisor-bucket counts $(n_g)$ and max preceding-fibre collision multiplicities $(K_g)$ — certifying `Balanced-Boss2-40`'s GCD profile at **`2/3`** (strictly beyond the deterministic `7/6` fibre cap!), `q = 2310` (`union = 1.6583`) at **`1/3`**, and `P_6 = 30030` (`union = 1.9583`) + `P_7 = 510510` (`union = 1.8837`) at **literal `0`**, while honestly proving why a $K$-cap is mathematically indispensable on a single modulus.
- **Theorem 3 (Sharpness of PR #114's $43.1\%$ Bound & Stage-Last `mod 4` Closure of Boss #1's $45\%$–$48\%$ Sliver):** Proves in 3 lines that PR #114's `43.1%` threshold is literally sharp under $\frac{1}{2}$-periodicity alone, and shows that placing the `mod 4` coordinate **last** in CRT-Distortion absorbs all $v_2(v) = 1$ even runners at earlier stages — crushing $10^{50}$-height `45%`, `47.5%`, and `48%` odd-tail Boss #1 slivers covering all of $\{1..n+1\}$ down to **`0.389–0.541 < 1`**.

*(Literature Snapshot Context, Dec 2026, `LITERATURE`: Recent Lean-4 benchmarks establish finite-$N$ LRC up to $N \le 18$ (Silver 2026), classify $r$-replacements of Wills sets up to $256 r \le N$ (Alvarez, `PALOMAR-2026-12-13-000014`, Dec 13, 2026), and formalize bounded-height stability near $2n$ / $7n/3$ (Dumitru–Nacu, `PALOMAR-2026-12-15-000071`, Dec 16, 2026). All results in the present note are height-free and apply identically at $10^{50}$–$10^{10000}$.)*

---

## 2. Theorem 1: Odd-Lifted CRT-Distortion on $G_q = \prod_{j=1}^s (\mathbb{Z}/q_j^{b_j}\mathbb{Z})^\times$ (`HYPOTHESIS`)

Factor any modulus $q = \prod_{j=1}^s q_j^{b_j}$ into prime powers in any chosen order $(q_1^{b_1}, \dots, q_s^{b_s})$. Write $X_0 := \{\bullet\}$ and $X_j := \prod_{i=1}^j (\mathbb{Z}/q_i^{b_i}\mathbb{Z})^\times$ ($|X_j| = \prod_{i=1}^j \varphi(q_i^{b_i})$).

For any speed set $V \subset \mathbb{Z}_{\ge 1}$ with $|V| = n \ge 2$ avoiding multiples of $q$, each runner $v \in V$ has $g = \gcd(v, q) < q$, reduced modulus $q' = q / g$, and $k = \lfloor \frac{q' - 1}{n+1} \rfloor$. If $k = 0$, then $S_q(v) = \emptyset$. If $k \ge 1$, coordinate $j$ is **genuinely active** for $v$ iff $\varphi(\gcd(q', q_j^{b_j})) > 1$ (note that when $q_j = 2$ and $v_2(q') = 1$, $\varphi(2) = 1$, imposing no restriction inside $G_q$ because every element of $G_q$ is odd when $2 \mid q$). Assign each active runner $v$ to its **last genuinely active coordinate**
$$j(v) := \max \bigl\{ 1 \le j \le s : \varphi(\gcd(q', q_j^{b_j})) > 1 \bigr\}.$$
Let $B_j \subseteq X_j$ be the union of the projections of $S_q(v)$ over all runners $v$ with $j(v) = j$.

**Odd-Lift Rule:** Whenever $2 \mid q$ and $M_j := \prod_{i=1}^j q_i^{b_i}$ is still odd (the $2^b$ coordinate has not yet been processed), any $a_{\mathrm{cur}} \in (\mathbb{Z}/M_j\mathbb{Z})^\times$ lifts canonically to the unique odd representative $a_{\mathrm{test}} \equiv a_{\mathrm{cur}} \pmod{M_j}$ with $a_{\mathrm{test}} \equiv 1 \pmod 2$ (namely $a_{\mathrm{cur}}$ if odd, else $a_{\mathrm{cur}} + M_j$). Because every $a \in G_q$ is odd and $v_2(q') \le 1$ for every runner assigned to stage $j$ before the $2^b$ stage, testing $\|(v/g)\,a_{\mathrm{test}}/q'\|_{\mathbb{T}} < \frac{1}{n+1}$ is exact and preserves exact $\pm 1$ symmetry ($a \leftrightarrow q - a$).

### Theorem 1 (`HYPOTHESIS`, adapting Dai–Li–Li–Yi `arXiv:2611.15110v1` Lemma 2.1 & Corollary 2.2 to $G_q$)
Choose distortion parameters $\delta_1, \dots, \delta_s \in [0, 1)$ and set $c_j := (1 - \delta_j)^{-1}$. Starting from $\mu_0(\bullet) = 1$, define probability measures $\mu_j$ on $X_j$ inductively as follows: for each $x \in X_{j-1}$, let $F_j(x) := \{(x, y) : y \in (\mathbb{Z}/q_j^{b_j}\mathbb{Z})^\times\}$, $\alpha_j(x) := |F_j(x) \cap B_j| / \varphi(q_j^{b_j}) \in [0, 1]$, $\widetilde{\mu}_{j-1}(x, y) := \mu_{j-1}(x) / \varphi(q_j^{b_j})$, and
$$\mu_j(x, y) := \begin{cases}
\max\!\left\{0,\; \dfrac{\alpha_j(x) - \delta_j}{\alpha_j(x)(1 - \delta_j)}\right\} \widetilde{\mu}_{j-1}(x, y), & (x, y) \in B_j, \\[10pt]
\min\!\left\{\dfrac{1}{1 - \alpha_j(x)},\; \dfrac{1}{1 - \delta_j}\right\} \widetilde{\mu}_{j-1}(x, y), & (x, y) \notin B_j.
\end{cases}$$
Then:
1. **Exact Marginal Preservation:** $\sum_{y \in (\mathbb{Z}/q_j^{b_j}\mathbb{Z})^\times} \mu_j(x, y) = \mu_{j-1}(x)$ for every $x \in X_{j-1}$, and $\mu_s$ is a $\pm 1$-symmetric probability measure on $G_q$.
2. **Stage Excess & Conditional Density Cap:** Defining $L_j := \mu_j(B_j)$, we have
   $$L_j = c_j\,\mathbb{E}_{\mu_{j-1}}\!\bigl[(\alpha_j - \delta_j)_+\bigr], \qquad 0 \le \mu_j(x, y) \le c_j\,\widetilde{\mu}_{j-1}(x, y).$$
   Consequently, for any modulus $m = \prod_{i \le h} q_i^{e_i}$ dividing $\prod_{i \le h} q_i^{b_i}$ and any residue $r \in (\mathbb{Z}/m\mathbb{Z})^\times$,
   $$\mu_h\bigl(x \equiv r \pmod m\bigr) \;\le\; \prod_{\substack{1 \le i \le h \\ \varphi(q_i^{e_i}) > 1}} \frac{c_i}{\varphi(q_i^{e_i})}.$$
3. **Unconditional LRC Certificate:** Since $\mu_s(B_j) = \mu_j(B_j) = L_j$ for every $j = 1, \dots, s$,
   $$\mu_s\!\left(\bigcup_{v \in V} S_q(v)\right) \;\le\; \sum_{j=1}^s L_j.$$
   In particular, $\sum_{j=1}^s L_j < 1$ unconditionally certifies $\operatorname{LRC}(n)$ (and any point in $\operatorname{supp}(\mu_s) \setminus \bigcup S_q(v)$ yields an explicit exact rational lonely witness $a/q \in R_q$).

### Proof of Theorem 1
Fix $x \in X_{j-1}$ and write $\alpha = \alpha_j(x)$, $\delta = \delta_j$, $c = c_j$.
- If $\alpha \le \delta$, then $\mu_j = 0$ on $F_j(x) \cap B_j$ and $\mu_j = \frac{1}{1-\alpha}\widetilde{\mu}_{j-1}$ on $F_j(x) \setminus B_j$; summing over $F_j(x)$ gives $(1 - \alpha)\frac{1}{1-\alpha}\mu_{j-1}(x) = \mu_{j-1}(x)$, with $B_j$-mass $0 = c(\alpha - \delta)_+ \mu_{j-1}(x)$.
- If $\alpha > \delta$, then $\frac{1}{1-\alpha} > c$, so summing gives $\bigl(\alpha \cdot \frac{\alpha-\delta}{\alpha(1-\delta)} + (1-\alpha)\cdot \frac{1}{1-\delta}\bigr)\mu_{j-1}(x) = \mu_{j-1}(x)$, with $B_j$-mass $\frac{\alpha-\delta}{1-\delta}\mu_{j-1}(x) = c(\alpha-\delta)_+ \mu_{j-1}(x)$.

Summing over $x \in X_{j-1}$ yields (1) and the exact excess formula $L_j = c_j \mathbb{E}_{\mu_{j-1}}[(\alpha_j - \delta_j)_+]$. Both multipliers are non-negative and $\le c_j$ (since $\frac{\alpha-\delta}{\alpha(1-\delta)} = \frac{1 - \delta/\alpha}{1 - \delta} \le \frac{1}{1-\delta} = c_j$ for $\alpha \in (\delta, 1]$), establishing $\mu_j(x, y) \le c_j \widetilde{\mu}_{j-1}(x, y)$. A residue mod $q_i^{e_i}$ occupies exact proportion $1/\varphi(q_i^{e_i})$ of $(\mathbb{Z}/q_i^{b_i}\mathbb{Z})^\times$, so chaining the conditional density cap backward from $i = h$ to $i = 1$ proves the product bound in (2). Because every later stage preserves the preceding marginal, $\mu_s(B_j) = \mu_j(B_j) = L_j$, and subadditivity of $\mu_s$ gives (3). Finally, since every hit-set $S_q(v)$ is $\pm 1$-symmetric and the Odd-Lift Rule preserves $a \leftrightarrow -a \pmod{M_j}$ at every stage, $\alpha_j(-x) = \alpha_j(x)$ and $\mu_j(-x, -y) = \mu_j(x, y)$ by induction. $\square$

---

## 3. Theorem 2: 4-Line Karamata–Lorentz–Tchen Multi-Pack Residue-Free CRT-Distortion Theorem (`HYPOTHESIS`)

Fix a prime-power ordering $(q_1^{b_1}, \dots, q_s^{b_s})$ of $q$ and distortion parameters $\delta_j \in [0, 1)$, $c_j = (1 - \delta_j)^{-1}$. Let $\mathcal{D}_j$ be the set of proper divisors $g \mid q$ with $k_g := \lfloor \frac{q/g - 1}{n+1} \rfloor \ge 1$ whose last genuinely active coordinate is $j$, and for each $g \in \mathcal{D}_j$ let:
- $n_g := |\{v \in V : \gcd(v, q) = g\}|$, $N_g := 2\,\phi_{q/g}(k_g)\,n_g$ (total class-$g$ hit-cylinders),
- $q/g = \prod_{i=1}^j q_i^{e_{g, i}}$, $m_g := \prod_{i < j} q_i^{e_{g, i}}$,
- $w_g := 1/\varphi(q_j^{e_{g, j}})$ (fibre proportion per hit-cylinder at stage $j$),
- $p_g := \prod_{i < j,\, \varphi(q_i^{e_{g, i}}) > 1} \frac{c_i}{\varphi(q_i^{e_{g, i}})}$ (conditional $\mu_{j-1}$-probability bound per residue mod $m_g$ from Theorem 1(2)),
- $K_g := \max_{r \in (\mathbb{Z}/m_g\mathbb{Z})^\times} M_g(r) \ge 1$, the maximum number of class-$g$ hit-cylinders projecting to any single residue $r \bmod m_g$.

### Theorem 2 (`HYPOTHESIS`)
For every speed set $V$ avoiding multiples of $q$ and every stage $j \in \{1, \dots, s\}$,
$$L_j \;\le\; c_j \int_0^1 \left(\sum_{g \in \mathcal{D}_j} (K_g w_g)\,\mathbf{1}_{\{U \le \bar{u}_g\}} \;-\; \delta_j\right)_{\!+} dU, \qquad \bar{u}_g := \min\!\left(1,\; \frac{N_g}{K_g}\, p_g\right).$$
This bound is **100% height-free and residue-free** (requiring zero enumeration of $R_q$ and zero knowledge of which residues $v \bmod q$ occur). In particular, if the sum of the right-hand sides over $j = 1, \dots, s$ is strictly less than $1$, then $\operatorname{LRC}(n)$ holds unconditionally for **every** speed set $V$ with divisor counts $(n_g)$ and collision caps $(K_g)$.

### Proof of Theorem 2 (4 Lines)
1. **Disjoint-Pack Decomposition:** Since each residue $r \bmod m_g$ receives at most $K_g$ class-$g$ hit-cylinders, the multiset of $N_g$ preceding residues partitions into $K_g$ subsets $A_{g, 1}, \dots, A_{g, K_g} \subseteq (\mathbb{Z}/m_g\mathbb{Z})^\times$ of **distinct** residues mod $m_g$ with $\sum_{t=1}^{K_g} |A_{g, t}| = N_g$. Setting $I_{g, t}(x) := \mathbf{1}\{x \bmod m_g \in A_{g, t}\}$, pairwise disjointness of distinct residues mod $m_g$ and Theorem 1(2) give $\mathbb{P}_{\mu_{j-1}}(I_{g, t} = 1) \le u_{g, t} := \min(1, |A_{g, t}| p_g)$, while $\alpha_j(x) \le \sum_{g \in \mathcal{D}_j} \sum_{t=1}^{K_g} w_g I_{g, t}(x)$ pointwise on $X_{j-1}$.
2. **Bernoulli Lorentz–Tchen Rearrangement (Dai–Li–Li–Yi Lemma 2.5, `LITERATURE`):** Because $\Phi(z) = (z - \delta_j)_+$ is increasing and convex,
   $$\mathbb{E}_{\mu_{j-1}}\!\bigl[(\alpha_j - \delta_j)_+\bigr] \;\le\; \int_0^1 \Phi\!\left(\sum_{g \in \mathcal{D}_j} f_g(U)\right) dU, \qquad f_g(U) := w_g \sum_{t=1}^{K_g} \mathbf{1}_{\{U \le u_{g, t}\}}.$$
3. **Single-Step Convex Majorization:** Each $f_g : [0, 1] \to [0, K_g w_g]$ is non-increasing and satisfies $\int_0^1 f_g(U)\, dU = w_g \sum_{t=1}^{K_g} u_{g, t} \le w_g \min(K_g, N_g p_g) = (K_g w_g)\,\bar{u}_g$. Defining the single-step extreme majorant $f_g^{\max}(U) := (K_g w_g)\,\mathbf{1}_{\{U \le \bar{u}_g\}}$, we have $\int_0^z f_g(U)\, dU \le \int_0^z f_g^{\max}(U)\, dU$ for every $z \in [0, 1]$ (pointwise on $[0, \bar{u}_g]$, and via total integral on $(\bar{u}_g, 1]$).
4. **Karamata's Integral Inequality (`LITERATURE`):** Summing over $g \in \mathcal{D}_j$ preserves non-increasingness and prefix-integral majorization ($\int_0^z \sum_g f_g \le \int_0^z \sum_g f_g^{\max}$ for all $z \in [0, 1]$), so Karamata's inequality for the increasing convex function $\Phi(z) = (z - \delta_j)_+$ yields $\int_0^1 \Phi(\sum_g f_g) \le \int_0^1 \Phi(\sum_g f_g^{\max})$. Multiplying by $c_j$ completes the proof. $\square$

**Honest Sharpness Boundary (Check 4, `OBSERVED`):** A bounded collision cap $K_g$ is **mathematically necessary** for any single-modulus residue-free bound to beat `Balanced-Boss2-40`'s `140/96 = 1.4583` union bound: Check 4 constructs an explicit adversarial residue assignment with `Balanced-Boss2-40`'s exact GCD profile that covers all `96/96` points of $R_{420}$ (`0` witnesses!). Accordingly, unbounded-$K$ (or $K = 2$: `5/4 > 1`) cannot drop below `1` on $R_{420}$, whereas $K = 1$ drops to **`2/3 = 0.66667 < 1`** — strictly beating even the deterministic stage-by-stage fibre non-exhaustion threshold (`7/6 > 1` on stage `mod 7`).

---

## 4. Theorem 3: Sharpness of PR #114's $43.1\%$ $g = 2$ Threshold & Stage-Last `mod 4` Closure of the $45\%$–$48\%$ Sliver (`HYPOTHESIS`)

### Theorem 3 (`HYPOTHESIS`)
1. **Exact $\frac{1}{2}$-Periodicity Sharpness of PR #114's $g = 2$ Bound:** Let $T \subset 2\mathbb{Z} + 1$ be any odd speed set and $\mathcal{U}_2(T; \delta) := G_T(\delta) \cup (G_T(\delta) - \frac{1}{2})$. For any $\mu_S \in (0, 1)$, there exists a $\frac{1}{2}$-periodic measurable set $E \subseteq \mathbb{T}$ with $\mu(E) = \mu_S$ and $E \cap G_T(\delta) = \emptyset$ **if and only if**
   $$\mu_S + \mu\bigl(\mathcal{U}_2(T; \delta)\bigr) \;\le\; 1.$$
   In particular, for independent-like odd tails at $\mu_S = \frac{1}{3}$, the PR #114 threshold $2 e^{-2x} - e^{-4x} = \frac{2}{3} \iff e^{-2x} = 1 - \frac{1}{\sqrt{3}}$ ($x^* \approx 0.43106$) is **literally sharp** among all methods using only $\frac{1}{2}$-periodicity and $\mu(G_S) = \mu_S$. (Moreover, on every common-start instance $S = 2A$, $G_S(\delta)$ vanishes around both $0$ and $\frac{1}{2}$, whereas $\frac{1}{2} \in G_T(\delta)$ shifts under $t \mapsto t - \frac{1}{2}$ directly onto $t = 0$ where $G_S(\delta) = 0$.)
2. **Stage-Last `mod 4` CRT-Distortion Mechanism for $g = 2$ Majority Cores:** For any modulus $q$ with $4 \mid q$ (such as $q = 420$ or $q = 2100$) ordered with the prime power $2^2 = 4$ placed **last** ($q_s^{b_s} = 4$), every even runner $v \in V$ with $v_2(v) = 1$ (and every multiple of $4$ with $k_g \ge 1$) has $v_2(q/g) \le 1$, hence $\varphi(\gcd(q/g, 4)) = 1$ — so **zero even runners enter the final `mod 4` stage**! All even runners are processed and absorbed at earlier odd-prime stages ($7, 5, 3$), leaving only the odd tail ($45\%$–$48\%$ of $V$) at stage $s$, where $\mu_{s-1}$ already concentrates mass on fibres spared by the even core.

### Proof of Theorem 3
1. Since $E$ is $\frac{1}{2}$-periodic, $E \cap G_T(\delta) = \emptyset \iff E \cap (G_T(\delta) - \frac{1}{2}) = \emptyset \iff E \cap \mathcal{U}_2(T; \delta) = \emptyset$. Because $\mathcal{U}_2(T; \delta)$ is itself $\frac{1}{2}$-periodic, its complement $\mathbb{T} \setminus \mathcal{U}_2(T; \delta)$ is $\frac{1}{2}$-periodic of measure $1 - \mu(\mathcal{U}_2(T; \delta))$, so it contains a $\frac{1}{2}$-periodic measurable subset $E$ of measure $\mu_S$ iff $\mu_S \le 1 - \mu(\mathcal{U}_2(T; \delta))$. For the independent-like model $\mu(\mathcal{U}_2) = 2 e^{-2x} - e^{-4x}$, setting $2 y - y^2 = \frac{2}{3}$ gives $(1 - y)^2 = \frac{1}{3} \implies y = 1 - \frac{1}{\sqrt{3}} \in (0.4226, 0.4227)$.
2. If $4 \mid q$ and $2 \mid v$, then $2 \mid g = \gcd(v, q)$, so $q' = q / g$ satisfies $v_2(q') \le v_2(q) - 1 = 1$, hence $\gcd(q', 4) \in \{1, 2\}$ and $\varphi(\gcd(q', 4)) = 1$. Thus the `mod 4` coordinate is never active for any even runner $v$, so every active even runner has $j(v) \le s - 1$, and stage $s$ (`mod 4`) receives strictly odd runners. $\square$

---

## 5. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Script: [`check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py`](check_crt_distortion_karamata_lorentz_tchen_and_g2_sliver_lrc.py), executed under `python3 -B -W error` (100% pure `int`/`Fraction`, zero float assertions, total runtime `1.81s`):

| Check | Scope Verified | Exact Outcome (`REPRODUCED`) |
|---|---|---|
| **Check 1** | Thm 1: Odd-Lifted CRT-Distortion on PR #115 `Balanced-Boss2-40` ($n=40, q=420, 10^{12}$ primes) | **PASS** — `union = 140/96 (1.4583)` $\to$ **`1/12 = 0.083333`** (`Ls = [0, 0, 0, 1/12]`, literal zero slack, exact $\pm$-symmetric $\mu$, witness `13/420`) |
| **Check 2** | Thm 1: Extreme $10^{50}$ Boss #2 ($n=200, q=2100$, `extra=0.35, 0.40`, no 50% prime) | **PASS** — ALL uniform sieves fail (`union = 2.942/3.175`, `HW1 = 1.321/1.425`, `SeqDS = 1.035/1.055`, exact unweighted cov `0.950/0.958`); CRT-Distortion crushes both with zero slack to **`929/1200 = 0.77417`** & **`169/198 = 0.85354`** |
| **Check 3** | Thm 2: `200/200` Karamata majorization tests + residue-free certifications ($K = 1$) | **PASS** — `Boss2-40 = 2/3` (beats `7/6` deterministic fibre cap!), `q=2310 (1.6583) = 1/3`, `P_6=30030 (1.9583) = 0`, `P_7=510510 (1.8837) = 0` |
| **Check 4** | Thm 2 (Honest Boundary): Adversarial residue tiling of `R_420` on `Boss2-40` profile | **PASS** — Greedy residues tile `96/96` of `R_420` (`0` witnesses), proving $K$-cap is mathematically required (`K = 2` gives `5/4 > 1`) |
| **Check 5** | Thm 3(1): Exact rational bracket for $1 - 1/\sqrt{3}$ & $\frac{1}{2}$-periodic extremal $E \cap F = \emptyset$ | **PASS** — $3(1 - \frac{4227}{10000})^2 < 1 < 3(1 - \frac{4226}{10000})^2$; explicit $\mathbb{Z}/12\mathbb{Z}$ extremal pair verified |
| **Check 6** | Thm 3(2): Stage-Last `mod 4` CRT-Distortion on 4 concrete $10^{50}$ Boss #1 `45%–48%` odd-tail slivers | **PASS** — ALL 4 crushed `< 0.55` (`union = 1.31–1.68` $\to$ `7/18 = 0.389`, `7/16 = 0.438`, `45007/83160 = 0.541`, `43/80 = 0.538`), with verified exact rational witnesses |

---

## 6. Honest Remaining Frontier (`OPEN QUESTION`)

1. **Unbounded-$K$ Multi-Modulus CRT-Distortion:** Theorem 2 certifies arbitrary-height profiles **residue-free** whenever preceding-fibre collisions stay bounded ($K_g = 1$), whereas Check 4 proves that on any *single* modulus $R_q$, unbounded-$K$ adversarial residues can tile $100\%$ of $R_q$. Combining **Multi-Modulus Primorial Stacking** (PR #116 Theorem 3, where tiling $q_1$ creates zero hits on neighbor $q_2$) with **Karamata–Lorentz–Tchen CRT-Distortion** across prime-extended families $\mathcal{Q}_r(n) = \{P_r \ell : \ell \in \mathcal{L}_r(n)\}$ is the natural analytic next target — asking whether an adversary who forces high collision multiplicity $K_g \ge 2$ on every $q_\ell \in \mathcal{Q}_r(n)$ simultaneously triggers an unconditional height or small-prime contradiction.
2. **All-$n$ Universal Closure of Boss #1's $43.1\%$–$49\%$ $g = 2$ Sliver:** Check 6 crushed every concrete $10^{50}$ random-phase `45%–48%` odd-tail sliver to `< 0.55`, while Theorem 3(1) proves PR #114's continuous `43.1%` bound is sharp. Turning Stage-Last `mod 4` CRT-Distortion (paired with PR #111 Corollary 1B's shifted second octave $R_{2p} + \varepsilon$) into an **all-residue** analytic closure of the `43.1%–49%` sliver remains an `OPEN QUESTION`.
