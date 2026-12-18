# The Universal Skip-3 Tuned-Root Bonferroni Family $P_{2d+1}^{\mathrm{skip}}$ and Closure of the Sub-$\sqrt{2n}$ Quadratic-Height Bridge

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1A, 1B, and 2 (Analytic Proofs):** `HYPOTHESIS` — complete elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact `Fraction` verification (`python3 -W error`, zero floating-point trust in any inequality, certificate, or quadrature bound) passing all `6/6` checks (`6.08s`) alongside all `25/25` existing repository unit tests.
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973), classical Bonferroni sieve inequalities, Corrádi (1969) / Johnson (1962) set-intersection bounds, and prior repository milestones (PR #65 degree-5 tuned-root Bonferroni, PR #68 degree-7 tuned-root Bonferroni, PR #80–#82 Sperner–Bohr continuous certificates, PR #83 analytic spike-packing & sub-$\sqrt{2n}$ gap isolation).
- **Exterior-Growth Matching Problem:** `OPEN QUESTION` — matching the super-exponential exterior growth $R_{2d+1}^{\mathrm{skip}}(n)$ against the zero-order and mass-floor budget of $W(t)$ when $d \asymp \sqrt{n}$ (quantified in Check 6).

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on the unit circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ and height $H := \max V$. At the full Lonely Runner threshold $\delta = \frac{1}{n+1}$, define:
$$B_v(t) := \mathbf{1}_{\|vt\| < \delta}, \qquad M_V(t) := \sum_{v \in V} B_v(t), \qquad g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}.$$

### The Exact Sub-$\sqrt{2n}$ Gap Isolated in PR #83
In PR #83 (Theorem 2B), symmetric CRT folding combined with the Corrádi–Johnson bound proved that for every speed set $V \subset \{1, \dots, H\}$ with $H < \frac{1}{2}(n + 2)^2$, the number of distinct Zone-2 Bohr resonance spikes of height $\ge K$ satisfies
$$M_{\mathrm{Bohr}}(K) \le \left\lfloor \frac{n(K - 2)}{K^2 - 2n} \right\rfloor \qquad \text{whenever } K > \sqrt{2n}.$$
However, PR #68's fixed degree-7 tuned-root Bonferroni polynomial $P_7(m)$ has explosion threshold $K_{\mathrm{crit}} = 10$ (roots $\{1, 3, 4, 5, 6, 8, 9\}$). Whenever $n \ge 50$, $\sqrt{2n} \ge 10$, leaving an **uncontrolled medium-spike window**
$$K \in \left[10,\, \lfloor \sqrt{2n} \rfloor\right]$$
where a Zone-2 Bohr spike is large enough to blow up $P_7(m)$ negatively yet small enough to evade PR #83's $K > \sqrt{2n}$ Corrádi–Johnson cap.

To close this gap **without lifting medium Bohr spikes into the weight $W(t)$**, we construct an explicit infinite family of odd-degree tuned-root Bonferroni polynomials $P_{2d+1}^{\mathrm{skip}}(m)$ whose explosion threshold grows as $K_{\mathrm{crit}} = 3d + 1$ ($50\%$ wider than standard degree-$(2d+1)$ Bonferroni $K_{\mathrm{crit}} = 2d + 2$), while its total interior defect across $\{1, \dots, 3d\}$ decays uniformly as $O(1/d)$.

---

## 2. Theorem 1A: The Universal Skip-3 Tuned-Root Bonferroni Family (`HYPOTHESIS`)

**Definition.** For every integer $d \ge 2$, define the root set of cardinality $2d + 1$,
$$\mathcal{R}_d := \{1, 3, 4, 5, 6\} \cup \bigcup_{j=1}^{d-2} \{3j + 5,\, 3j + 6\} \subset \{1, \dots, 3d\},$$
and its complementary missing interior set
$$\mathcal{M}_d := \{1, \dots, 3d\} \setminus \mathcal{R}_d = \{2\} \cup \{3k + 1 : 2 \le k \le d - 1\} = \{2, 7, 10, \dots, 3d - 2\}.$$
(For $d = 2$, $\mathcal{R}_2 = \{1, 3, 4, 5, 6\}$ recovers PR #65's degree-5 polynomial $P_5$; for $d = 3$, $\mathcal{R}_3 = \{1, 3, 4, 5, 6, 8, 9\}$ recovers PR #68's degree-7 polynomial $P_7$.) Define the **Skip-3 Tuned-Root Bonferroni Polynomial** and its **nonnegative defect**:
$$P_{2d+1}^{\mathrm{skip}}(m) := \prod_{r \in \mathcal{R}_d} \left(1 - \frac{m}{r}\right), \qquad R_{2d+1}^{\mathrm{skip}}(m) := \mathbf{1}_{m=0} - P_{2d+1}^{\mathrm{skip}}(m).$$

**Theorem 1A.** For every integer $d \ge 2$:
1. *(Global Upper-Sieve Sign & Threshold)* $P_{2d+1}^{\mathrm{skip}}(0) = 1$, $P_{2d+1}^{\mathrm{skip}}(m) = 0$ for all $m \in \mathcal{R}_d$, and $P_{2d+1}^{\mathrm{skip}}(m) < 0$ for all $m \in \mathcal{M}_d \cup \{m \in \mathbb{Z} : m \ge 3d + 1\}$. In particular, $P_{2d+1}^{\mathrm{skip}}(m) \le \mathbf{1}_{m=0}$ for every integer $m \ge 0$, with explosion threshold $K_{\mathrm{crit}}(d) = 3d + 1$.
2. *(Exact Factorial Quotient Identity)* For every missing interior integer $m \in \mathcal{M}_d$,
   $$R_{2d+1}^{\mathrm{skip}}(m) = -P_{2d+1}^{\mathrm{skip}}(m) = \frac{1}{\displaystyle \binom{3d}{m} \prod_{s \in \mathcal{M}_d \setminus \{m\}} \frac{|s - m|}{s}}.$$
3. *(Strict Interior Monotonicity)* For every $d \ge 2$ and every $m \in \mathcal{M}_d$,
   $$0 < R_{2d+3}^{\mathrm{skip}}(m) = R_{2d+1}^{\mathrm{skip}}(m) \left(1 - \frac{m}{3d+2}\right)\left(1 - \frac{m}{3d+3}\right) < R_{2d+1}^{\mathrm{skip}}(m).$$

### Proof of Theorem 1A
1. By construction $P_{2d+1}^{\mathrm{skip}}(0) = 1$, and $P_{2d+1}^{\mathrm{skip}}(m) = 0$ iff $m \in \mathcal{R}_d$. For any integer $m \ge 1$ outside $\mathcal{R}_d$, the sign of $P_{2d+1}^{\mathrm{skip}}(m)$ is $(-1)^{\#\{r \in \mathcal{R}_d : r < m\}}$:
   - At $m = 2$: $\#\{r \in \mathcal{R}_d : r < 2\} = |\{1\}| = 1$ (odd).
   - At $m = 3k + 1$ ($2 \le k \le d - 1$): the roots strictly below $m$ are $\{1, 3, 4, 5, 6\}$ together with the $k - 2$ consecutive pairs $\{3j+5, 3j+6\}$ ($1 \le j \le k - 2$), giving $5 + 2(k - 2) = 2k + 1$ (odd).
   - At $m \ge 3d + 1$: all $|\mathcal{R}_d| = 2d + 1$ roots lie below $m$ (odd).
   Hence $P_{2d+1}^{\mathrm{skip}}(m) < 0$ for all $m \in \mathcal{M}_d \cup \mathbb{Z}_{\ge 3d+1}$.
2. Since $\mathcal{R}_d \sqcup \mathcal{M}_d = \{1, \dots, 3d\}$ and $m \in \mathcal{M}_d$,
   $$\prod_{r \in \mathcal{R}_d} r = \frac{(3d)!}{\prod_{s \in \mathcal{M}_d} s}, \qquad \prod_{r \in \mathcal{R}_d} |r - m| = \frac{(m - 1)!(3d - m)!}{\prod_{s \in \mathcal{M}_d \setminus \{m\}} |s - m|}.$$
   Pulling the factor $s = m$ out of $\prod_{s \in \mathcal{M}_d} s$ combines with $(m - 1)!$ to form $m!$, yielding
   $$R_{2d+1}^{\mathrm{skip}}(m) = \frac{\prod_{r \in \mathcal{R}_d} |r - m|}{\prod_{r \in \mathcal{R}_d} r} = \frac{m!(3d - m)!}{(3d)!} \cdot \frac{1}{\prod_{s \in \mathcal{M}_d \setminus \{m\}} \frac{|s - m|}{s}} = \frac{1}{\binom{3d}{m} \prod_{s \in \mathcal{M}_d \setminus \{m\}} \frac{|s - m|}{s}}.$$
3. Passing from $d$ to $d + 1$ appends the root pair $\{3d + 2, 3d + 3\}$ to $\mathcal{R}_d$. Since every $m \in \mathcal{M}_d$ satisfies $1 \le m \le 3d - 2 < 3d + 2$, both new factors $(1 - \frac{m}{3d+2})$ and $(1 - \frac{m}{3d+3})$ lie strictly in $(0, 1)$. $\square$

---

## 3. Theorem 1B: Uniform $O(1/d)$ Analytic Interior Defect Caps (`HYPOTHESIS`)

**Theorem 1B.** For every integer $d \ge 3$, the interior defects of $P_{2d+1}^{\mathrm{skip}}$ satisfy the explicit, uniform $O(1/d)$ bounds:
1. *(First missing point $m = 2$)*
   $$R_{2d+1}^{\mathrm{skip}}(2) < \frac{3d - 2}{6d(3d - 1)} < \frac{1}{6d}.$$
2. *(Last missing point $m = 3d - 2$)*
   $$R_{2d+1}^{\mathrm{skip}}(3d - 2) \le \frac{2(d - 1)(d - 2)}{3d(3d - 1)(3d - 4)} < \frac{2}{27d},$$
   with exact equality in the left-hand bound if and only if $d = 3$ (where $R_7^{\mathrm{skip}}(7) = \frac{1}{90}$).
3. *(All middle missing points $m = 3k + 1$, $2 \le k \le d - 2$, when $d \ge 4$)*
   $$R_{2d+1}^{\mathrm{skip}}(3k + 1) < \frac{k(k - 1)}{3(3k - 1)\binom{d}{k}^2} < \frac{4}{9d(d - 1)^2}.$$
4. *(Total interior defect budget across $\{1, \dots, 3d\}$)*
   $$\sum_{m=1}^{3d} R_{2d+1}^{\mathrm{skip}}(m) < \frac{55}{162 d} < \frac{1}{2d}.$$

### Proof of Theorem 1B
All four parts follow directly from the exact factorial quotient identity of Theorem 1A:

1. **At $m = 2$:** We have $\binom{3d}{2} = \frac{3d(3d - 1)}{2}$ and $\mathcal{M}_d \setminus \{2\} = \{3k + 1 : 2 \le k \le d - 1\}$. Because $3k - 1 > 3k - 2$ for every $k \ge 2$, the product telescopes cleanly:
   $$\prod_{s \in \mathcal{M}_d \setminus \{2\}} \frac{s - 2}{s} = \prod_{k=2}^{d-1} \frac{3k - 1}{3k + 1} > \prod_{k=2}^{d-1} \frac{3k - 2}{3k + 1} = \frac{4}{7} \cdot \frac{7}{10} \cdots \frac{3d - 5}{3d - 2} = \frac{4}{3d - 2}.$$
   Therefore
   $$R_{2d+1}^{\mathrm{skip}}(2) < \frac{2}{3d(3d - 1)} \cdot \frac{3d - 2}{4} = \frac{3d - 2}{6d(3d - 1)} < \frac{1}{6d}.$$

2. **At $m = 3d - 2$:** Again $\binom{3d}{3d-2} = \frac{3d(3d - 1)}{2}$. The $s = 2$ factor is $\frac{(3d - 2) - 2}{2} = \frac{3d - 4}{2}$, while for $s = 3k + 1$ ($2 \le k \le d - 2$, empty product $= 1$ when $d = 3$), using $3k + 1 < 3(k + 1)$ gives
   $$\prod_{k=2}^{d-2} \frac{3d - 2 - (3k + 1)}{3k + 1} = \prod_{k=2}^{d-2} \frac{3(d - 1 - k)}{3k + 1} \ge \prod_{k=2}^{d-2} \frac{d - 1 - k}{k + 1} = \frac{(d - 3)!}{(d - 1)!/2!} = \frac{2}{(d - 1)(d - 2)},$$
   with equality iff $d = 3$. Multiplying by $\frac{3d(3d - 1)}{2} \cdot \frac{3d - 4}{2}$ and inverting yields
   $$R_{2d+1}^{\mathrm{skip}}(3d - 2) \le \frac{2(d - 1)(d - 2)}{3d(3d - 1)(3d - 4)}.$$
   Moreover, $(3d - 1)(3d - 4) - 9(d - 1)(d - 2) = 12d - 14 > 0$ for all $d \ge 2$, proving $\frac{2(d - 1)(d - 2)}{3d(3d - 1)(3d - 4)} < \frac{2}{27d}$.

3. **At middle points $m = 3k + 1$ ($2 \le k \le d - 2$, $d \ge 4$):** Split $\mathcal{M}_d \setminus \{m\}$ into $s = 2$ (contributing $\frac{3k - 1}{2}$), $s < m$ ($i = 2, \dots, k - 1$), and $s > m$ ($i = k + 1, \dots, d - 1$). Using $3i + 1 < 3(i + 1)$ in both products:
   $$A_k := \prod_{i=2}^{k-1} \frac{3(k - i)}{3i + 1} \ge \prod_{i=2}^{k-1} \frac{k - i}{i + 1} = \frac{2}{k(k - 1)},$$
   $$B_k := \prod_{i=k+1}^{d-1} \frac{3(i - k)}{3i + 1} > \prod_{i=k+1}^{d-1} \frac{i - k}{i + 1} = \frac{(d - 1 - k)!(k + 1)!}{d!} = \frac{1}{\binom{d}{k + 1}}.$$
   Meanwhile, expanding $(1 + x)^{3d} = (1 + x)^d (1 + x)^d (1 + x)^d$ and keeping the three distinct permutations of $(k, k, k + 1)$ together with $(k - 1, k + 1, k + 1)$ (all valid since $1 \le k - 1$ and $k + 1 \le d - 1$) yields the strict Vandermonde lower bound
   $$\binom{3d}{3k + 1} > 3 \binom{d}{k}^2 \binom{d}{k + 1}.$$
   The factor $\binom{d}{k + 1}$ cancels identically against $B_k$:
   $$\binom{3d}{3k + 1} \cdot \frac{3k - 1}{2} \cdot A_k \cdot B_k > \frac{3(3k - 1)}{k(k - 1)} \binom{d}{k}^2.$$
   Inverting gives the first bound. Since $3(k - 1) < 3k - 1$, $k < d$, and $\binom{d}{k} \ge \binom{d}{2} = \frac{d(d - 1)}{2}$ for all $2 \le k \le d - 2$, we obtain
   $$R_{2d+1}^{\mathrm{skip}}(3k + 1) < \frac{k(k - 1)}{3(3k - 1)\binom{d}{k}^2} < \frac{k}{9\binom{d}{2}^2} < \frac{4}{9d(d - 1)^2}.$$

4. **Total interior defect sum:** For $d = 3$, there are no middle points, so $\sum_{m=1}^{9} R_7^{\mathrm{skip}}(m) < \frac{1}{6d} + \frac{2}{27d} = \frac{39}{162d} < \frac{55}{162d}$. For every $d \ge 4$, summing the $d - 3$ middle points via part (3) gives
   $$\sum_{k=2}^{d-2} R_{2d+1}^{\mathrm{skip}}(3k + 1) < \frac{4(d - 3)}{9d(d - 1)^2} < \frac{8}{81d} = \frac{16}{162d},$$
   because $2(d - 1)^2 - 9(d - 3) = 2d^2 - 13d + 29 = 2\left(d - \frac{13}{4}\right)^2 + \frac{63}{8} > 0$ for all real $d$. Adding parts (1) and (2):
   $$\sum_{m=1}^{3d} R_{2d+1}^{\mathrm{skip}}(m) < \left(\frac{27}{162} + \frac{12}{162} + \frac{16}{162}\right)\frac{1}{d} = \frac{55}{162 d} < \frac{1}{2d}. \qquad \square$$

---

## 4. Theorem 2: Exact Closure of PR #83's Sub-$\sqrt{2n}$ Quadratic-Height Bridge (`HYPOTHESIS`)

**Theorem 2.** Let $n \ge 10$ and let $V \subset \{1, \dots, H\}$ be any speed set of size $n$ with quadratic height $H < \frac{1}{2}(n + 2)^2$.
1. *(Minimal Bridge Closure)* Choose
   $$d_{\min}(n) := \left\lfloor \frac{\lfloor \sqrt{2n} \rfloor}{3} \right\rfloor + 1, \qquad K_{\min}(n) := 3d_{\min}(n) + 1.$$
   Then $K_{\min}(n) > \sqrt{2n}$ strictly. Under $P_{2d_{\min}+1}^{\mathrm{skip}}$:
   - Every collision multiplicity $m \le 3d_{\min}$ (covering the entire sub-$\sqrt{2n}$ regime $m \le \lfloor \sqrt{2n} \rfloor$) incurs zero defect on two-thirds of integers and at most $R_{2d_{\min}+1}^{\mathrm{skip}}(m) < \frac{1}{6 d_{\min}}$ on $\mathcal{M}_{d_{\min}}$, with **zero Bohr lifting** required.
   - Every Zone-2 Bohr spike reaching the explosion threshold $M \ge K_{\min}(n)$ is unconditionally finite-budgeted by PR #83 Theorem 2B:
     $$M_{\mathrm{Bohr}}(K_{\min}) \le \left\lfloor \frac{n(K_{\min} - 2)}{K_{\min}^2 - 2n} \right\rfloor.$$
2. *(Balanced $\sqrt{n}$ Cap)* Choose
   $$d_{\mathrm{bal}}(n) := \left\lfloor \frac{\lfloor \sqrt{4n - 1} \rfloor + 2}{3} \right\rfloor, \qquad K_{\mathrm{bal}}(n) := 3d_{\mathrm{bal}}(n) + 1$$
   (which satisfies $d_{\mathrm{bal}} \ge 2$ for $n \ge 10$ and $d_{\mathrm{bal}} \ge 3$ for $n \ge 13$). Then $K_{\mathrm{bal}}(n) \ge 2\sqrt{n}$ and the number of exploding Zone-2 Bohr spikes is uniformly bounded by
   $$M_{\mathrm{Bohr}}(K_{\mathrm{bal}}) \le \left\lfloor \frac{n(K_{\mathrm{bal}} - 2)}{K_{\mathrm{bal}}^2 - 2n} \right\rfloor \le \lfloor \sqrt{n} \rfloor.$$

### Proof of Theorem 2
1. Writing $s_2 = \lfloor \sqrt{2n} \rfloor$, we have $3 d_{\min} + 1 = 3(\lfloor s_2 / 3 \rfloor + 1) + 1 \ge s_2 + 2 > \sqrt{2n}$, so $K_{\min}^2 - 2n > 0$. Combining Theorems 1A–1B with PR #83 Theorem 2B immediately closes the sub-$\sqrt{2n}$ regime.
2. Since $\lceil 2\sqrt{n} \rceil = \lfloor \sqrt{4n - 1} \rfloor + 1$ for every integer $n \ge 1$, putting $s_4 = \lfloor \sqrt{4n - 1} \rfloor$ gives
   $$3 d_{\mathrm{bal}} + 1 = 3 \left\lfloor \frac{s_4 + 2}{3} \right\rfloor + 1 \ge s_4 + 1 = \lceil 2\sqrt{n} \rceil \ge 2\sqrt{n}.$$
   Write $K_{\mathrm{bal}} = c \sqrt{n}$ with $c \ge 2$. Since $c \mapsto \frac{c}{c^2 - 2}$ is strictly decreasing on $(\sqrt{2}, \infty)$ with value $1$ at $c = 2$,
   $$\frac{n(K_{\mathrm{bal}} - 2)}{K_{\mathrm{bal}}^2 - 2n} < \frac{n K_{\mathrm{bal}}}{K_{\mathrm{bal}}^2 - 2n} = \frac{c}{c^2 - 2}\sqrt{n} \le \sqrt{n}.$$
   Taking floors gives $M_{\mathrm{Bohr}}(K_{\mathrm{bal}}) \le \lfloor \sqrt{n} \rfloor$. $\square$

---

## 5. Reproduced Pure-`int`/`Fraction` Benchmarks & Continuous Certificate (`REPRODUCED`)

Running `python3 -W error research/dec18-skip3-tuned-bonferroni-hierarchy-and-sub-sqrt-bridge-lrc/check_skip3_tuned_bonferroni_hierarchy_and_sub_sqrt_bridge_lrc.py` certifies all `6/6` checks in `6.08s` with zero floating-point trust:

### Checks 1–3: Exact Family Identities, $O(1/d)$ Defect Table, and Sub-$\sqrt{2n}$ Bridge Table

| $d$ | Degree $2d+1$ | $K_{\mathrm{crit}} = 3d+1$ | $R(2)$ | Cap $\frac{1}{6d}$ | $R(3d-2)$ | Cap $\frac{2}{27d}$ | $\sum_{m=1}^{3d} R(m)$ | Cap $\frac{55}{162d}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 7 | 10 | `0.03889` | `1/18` (`0.05556`) | `0.01111` ($=\frac{1}{90}$) | `2/81` (`0.02469`) | `0.05000` | `0.11317` |
| 5 | 11 | 16 | `0.01970` | `1/30` (`0.03333`) | `0.00673` | `2/135` (`0.01481`) | `0.02772` | `0.06790` |
| 7 | 15 | 22 | `0.01258` | `1/42` (`0.02381`) | `0.00420` | `2/189` (`0.01058`) | `0.01719` | `0.04850` |
| 10 | 21 | 31 | `0.00782` | `1/60` (`0.01667`) | `0.00244` | `2/270` (`0.00741`) | `0.01035` | `0.03395` |
| 15 | 31 | 46 | `0.00455` | `1/90` (`0.01111`) | `0.00129` | `2/405` (`0.00494`) | `0.00586` | `0.02263` |
| 25 | 51 | 76 | `0.00230` | `1/150` (`0.00667`) | `0.00056` | `2/675` (`0.00296`) | `0.00287` | `0.01358` |

| $n$ | Quadratic Height Ceiling $\frac{1}{2}(n+2)^2$ | Minimal $(d_{\min}, \deg, K_{\min}, \text{cap})$ | Balanced $(d_{\mathrm{bal}}, \deg, K_{\mathrm{bal}}, \text{cap} \le \lfloor\sqrt{n}\rfloor)$ |
|---:|---:|---|---|
| 100 | `5,202` | $(5, \deg 11, K=16, \text{cap}=25)$ | $(7, \deg 15, K=22, \text{cap}=7 \le 10)$ |
| 200 | `20,402` | $(7, \deg 15, K=22, \text{cap}=47)$ | $(10, \deg 21, K=31, \text{cap}=10 \le 14)$ |
| 500 | `126,002` | $(11, \deg 23, K=34, \text{cap}=102)$ | $(15, \deg 31, K=46, \text{cap}=19 \le 22)$ |
| 1000 | `502,002` | $(15, \deg 31, K=46, \text{cap}=379)$ | $(21, \deg 43, K=64, \text{cap}=29 \le 31)$ |

### Check 4 (Theorem 3A): $n = 200$ 4-Prime Sub-$\sqrt{2n}$ Medium-Bohr Swarm (**ZERO Bohr Lifting**)
We construct $V$ of size $n = 200$ ($\max V < 20{,}402$) containing $\{1, \dots, 12\}$ plus four distinct Zone-2 Bohr clusters of size $20$ at peak angles of $W_{12}^{\mathrm{top}}$ (`11/211`, `11/223`, `12/227`, `12/229`, each with $|R_q| = 0$ and collision height $M \in \{20, 21\} < K_{\mathrm{crit}}(7) = 22$):

| Exact Grid | Target Sub-$\sqrt{2n}$ Spike | $W_{12}^{\mathrm{top}} + P_7$ (PR #68) | $W_{12}^{\mathrm{top}} + P_{15}^{\mathrm{skip}}$ (**0 Lifts!**) | Verified Lonely Witness |
|---|---|---:|---:|---|
| $12 \times 211$ | `11/211` ($M = 20$) | `-81.21` | `+0.1009 > 0` | `7/1266` |
| $12 \times 223$ | `11/223` ($M = 20$) | `-76.23` | `+0.0532 > 0` | `7/1338` |
| $12 \times 227$ | `12/227` ($M = 21$) | `-119.57` | `+0.0662 > 0` | `5/908` |
| $12 \times 229$ | `12/229` ($M = 21$) | `-119.34` | `+0.1018 > 0` | `5/916` |

### Check 5 (Theorem 3B): Hybrid 12-Barrier Swarm + Giant Bohr Boss (Continuous Lebesgue Proof, **ONLY 1 Lift**)
We construct $V$ of size $n = 100$ ($\max V = 1300 < 5202$, $|R_q| = 0$ for all four primes) combining:
- **1 giant Zone-2 Bohr spike** at `37/103` ($M = 26 \ge K_{\mathrm{crit}}(5) = 16$, lifted by the single frequency-1 factor $Z_{\pm 37/103}$), and
- **3 unlifted sub-$\sqrt{2n}$ medium Bohr spikes** at peak angles of $W_{12}^{\mathrm{top}}$: `5/107` ($M = 14$), `6/109` ($M = 13$), `6/113` ($M = 15$).

Using $W_{\mathrm{one\text{-}lift}} = W_{12}^{\mathrm{top}} \cdot Z_{\pm 37/103}$ (**only 1 Bohr lift**, leaving all three medium spikes unlifted):
- On the exact resonance grids $12 \times \{107, 109, 113\}$, $P_7 + Z_{\pm 37/103}$ crashes to `-3.354`, `-1.136`, `-7.749`, whereas $P_{11}^{\mathrm{skip}} + Z_{\pm 37/103}$ flips all three positive (`+0.1107`, `+0.1915`, `+0.0958`).
- Pure-integer adaptive dyadic continuous quadrature (`SCALE_W = 10**18`, `20,072` cells, zero witness search) rigorously proves the **true continuous Lebesgue integral**:
  $$\int_0^1 W_{12}^{\mathrm{top}}(t)\, Z_{\pm 37/103}(t)\, P_{11}^{\mathrm{skip}}(M_V(t))\,dt \ge +1.7321 \times 10^{-3} > 0 \implies g\!\left(V;\, \frac{1}{101}\right) > 0.$$

---

## 6. Honest Boundary & Next Frontier (`OPEN QUESTION`, Check 6)

Raising $d$ shrinks the interior defect budget as $O(1/d)$ and lifts $K_{\mathrm{crit}} = 3d + 1$ past $\sqrt{2n}$, **but** drives super-exponential exterior growth at giant unlifted collisions (such as $t = 0$, where $M_V(0) = n$):

| $d$ | Degree $2d+1$ | $K_{\mathrm{crit}}$ | $\sum_{m=1}^{3d} R_{2d+1}^{\mathrm{skip}}(m)$ | Exterior Penalty $R_{2d+1}^{\mathrm{skip}}(100)$ |
|---:|---:|---:|---:|---:|
| 3 | 7 | 10 | `0.05000` | `2.659e+09` |
| 5 | 11 | 16 | `0.02772` | `5.492e+12` |
| 7 | 15 | 22 | `0.01719` | `1.838e+15` |
| 10 | 21 | 31 | `0.01035` | `8.566e+17` |

In general, for $M = n$ and $d \asymp \sqrt{n}$, $R_{2d+1}^{\mathrm{skip}}(n) \approx \prod_{r \in \mathcal{R}_d} \frac{n}{r} \asymp \left(\frac{e n}{3d}\right)^{2d+1}$, which grows like $\exp(\Theta(\sqrt{n}\log n))$!
- At $t = 0$, a Sperner weight $W_Q(t)$ with $Q \asymp \sqrt{n}$ factors already has zero order $2Q$ (with $p = 2$, even $4Q$), which locally behaves as $t^{4Q}$ — easily crushing $\exp(\Theta(\sqrt{n}\log n))$ at $t = 0$!
- **The exact next open question** is controlling the **global integral** of the exterior spike tail $\int_{|t - t_*| < \eta} W(t) R_{2d+1}^{\mathrm{skip}}(M_V(t))\,dt$ at *lifted* Zone-2 Bohr spikes $t_* = a_*/q_*$ (where a single quartic zero $Z_{\pm t_*}$ only vanishes as $|t - t_*|^4$, whereas $R_{2d+1}^{\mathrm{skip}}(M)$ at $M \gg 3d$ grows as $(M / (3d))^{2d+1}$) without collapsing the global mass floor $\int_0^1 W(t)\,dt$! Specifically, replacing quartic $Z_{\pm \alpha} = f^2$ with a **degree-matched higher-power zero $Z_{\pm \alpha}^{(p)} = f^p$ ($p \sim d$)** or a **smooth local bump/excision cutoff** around the $\le \lfloor \sqrt{n} \rfloor$ exploding Bohr spikes is the exact next step toward turning this closed sub-$\sqrt{2n}$ bridge into an unconditional all-$V$ quadratic-height theorem.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-skip3-tuned-bonferroni-hierarchy-and-sub-sqrt-bridge-lrc/check_skip3_tuned_bonferroni_hierarchy_and_sub_sqrt_bridge_lrc.py
python3 -m unittest discover -s tests
```
