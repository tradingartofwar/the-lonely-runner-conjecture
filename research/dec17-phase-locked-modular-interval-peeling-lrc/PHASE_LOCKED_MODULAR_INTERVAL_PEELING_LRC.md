# Phase-Locked Period-Remainder Bounds, Universal Prime-$(n+1)$ Peeling, and Sub-Critical Modular-Interval Peeling for Arbitrary Speed Sets

## 1. Question, Claim Status, and Conventions

- **Question:** PR #71 proved unbounded-height replacement theorems around the specific templates Wills $\{1, \dots, n\}$ and Doubled Wills $\{2, 4, \dots, 2n\}$. Can we remove **all template assumptions** and prove completely **general, template-free, zero-height-cap** full LRC theorems for **arbitrary speed sets** $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ by peeling the multiples $R_q := \{v \in V : q \mid v\}$ inside the maximal lonely interval $I_q(a)$ of $V \setminus R_q$ around a primitive rational $a/q$ ($q \in \{2, \dots, n+1\}$) — using a **$2\times$-sharper phase-locked period-remainder bound**?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Theorem 1 (Sharp Phase-Locked Period-Remainder Lemma — $2\times$ Sharper when $r t_0 \in \mathbb{Z}$):** `HYPOTHESIS` (elementary exact proof below, awaiting independent review) + `REPRODUCED` (Check 1, `384` intervals + zero-slack equality `5/143`).
  - **Theorem 2 (Universal Prime-$(n+1)$ Single-Multiple & Missing-Block Peeling for Arbitrary $V$):** `HYPOTHESIS` + `REPRODUCED` (Check 2, `200/200` arbitrary chaotic sets up to $n = 100, r_0 = 10^{40}$ + multi-multiple benchmark).
  - **Theorem 3 (Universal Sub-Critical Modular-Interval Peeling for Every $q \in \{2, \dots, n\}$, Parity-Split Theorem at $q = 2$, & Exact Residue-Optimized Clearance Radii $\varepsilon_q^{\pm}(a)$):** `HYPOTHESIS` + `REPRODUCED` (Checks 3–5, 8 benchmarks across $q \in \{2, 3, 5, 7, 11\}$ up to $n = 100, r = 10^{50}$ with explicit pure-`Fraction` witnesses).
  - **Theorem 4 (Inverse Modular-Scale Obstruction for Arbitrary LRC Counterexamples):** `HYPOTHESIS` + `REPRODUCED` (Check 5B).
  - **Honest Boundaries (Excess-Divisibility Dual, Interleaved-Scale Barrier, Composite $n+1$ Coverage):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$, $c_V(q) := |\{v \in V : q \mid v\}|$, $B_r(\delta) := \{t \in \mathbb{R} : \|r t\| < \delta\}$.

---

## 2. Theorem 1: Sharp Phase-Locked Period-Remainder Lemma ($2\times$ Sharper!) (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 1 (Exact Phase-Locked Bad-Measure Bound)
For every integer $r \ge 1$, every $t_0 \in \mathbb{R}$ with **$r t_0 \in \mathbb{Z}$**, every $\varepsilon > 0$, and every $\delta \in (0, \frac{1}{2})$,
$$\operatorname{meas}\!\big(B_r(\delta) \cap [t_0,\; t_0 + \varepsilon]\big) \le 2\delta\,\varepsilon + \frac{\delta(1 - 2\delta)}{r},$$
which is **exactly $2\times$ sharper** in the remainder term than the general-phase bound $\frac{2\delta(1 - 2\delta)}{r}$ (PR #71 Lemma 3A), and is **sharp with zero slack** whenever $r \varepsilon = m + \delta$ for any integer $m \ge 0$.

*Proof.* Because $r t_0 \in \mathbb{Z}$, substituting $u = r(t - t_0)$ gives $\operatorname{meas}(B_r(\delta) \cap [t_0, t_0 + \varepsilon]) = \frac{1}{r} F_\delta(r \varepsilon)$, where $F_\delta(x) := \operatorname{meas}(\{u \in [0, x] : \|u\| < \delta\})$. Writing $r \varepsilon = m + \theta$ ($m \in \mathbb{Z}_{\ge 0}$, $\theta \in [0, 1)$), we have
$$F_\delta(m + \theta) - 2\delta(m + \theta) = \begin{cases}
\theta(1 - 2\delta) & \text{if } 0 \le \theta \le \delta, \\
\delta(1 - 2\theta) & \text{if } \delta \le \theta \le 1 - \delta, \\
-(1 - \theta)(1 - 2\delta) & \text{if } 1 - \delta \le \theta < 1.
\end{cases}$$
The maximum across all $\theta \in [0, 1)$ is uniquely attained at $\theta = \delta$, where it equals $\delta(1 - 2\delta)$. Dividing by $r$ yields the claim. $\square$

---

## 3. Theorem 2: Universal Prime-$(n+1)$ Single-Multiple & Missing-Block Peeling for Arbitrary $V$ (`HYPOTHESIS` + `REPRODUCED`)

Let $V \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set (no Wills/GAP/lacunarity assumption!). Partition $V = V_{\mathrm{non}} \sqcup R_0$ where $R_0 := \{v \in V : (n+1) \mid v\}$ ($s := |R_0| = c_V(n+1)$) and $M_{\mathrm{non}} := \max V_{\mathrm{non}}$.

### Theorem 2 (Template-Free Peeling at $q = n + 1$)
1. **Universal Prime-$(n+1)$ Single-Multiple Theorem:** Suppose $c_V(n+1) = 1$ (unique multiple $r_0 \in V$) and $V_{\mathrm{non}} \pmod{n+1}$ misses at least one coprime residue $d_* \in (\mathbb{Z}/(n+1)\mathbb{Z})^\times$ — which holds **automatically for every $V$ whenever $n + 1$ is prime** (since $|V_{\mathrm{non}}| = n - 1 < n = \varphi(n+1)$). If **$r_0 \ge M_{\mathrm{non}}$** (i.e. $r_0 = \max V$), then letting $a \in \{1, \dots, n\}$ satisfy $a d_* \equiv -1 \pmod{n+1}$, full LRC holds at the explicit closed-form rational time:
   $$t_* = \begin{cases}
   \dfrac{a}{n+1} + \dfrac{1}{(n+1) M_{\mathrm{non}}} & \text{if } \dfrac{r_0}{(n+1) M_{\mathrm{non}}} \le 1 - \dfrac{1}{n+1}, \\[8pt]
   \dfrac{a}{n+1} + \dfrac{1}{2 r_0} & \text{if } \dfrac{r_0}{(n+1) M_{\mathrm{non}}} > 1 - \dfrac{1}{n+1}.
   \end{cases}$$
2. **Universal Multi-Multiple Missing-Block Theorem:** If $a \cdot V_{\mathrm{non}} \bmod (n+1) \subseteq \{1, \dots, n - L\}$ for some $a \in (\mathbb{Z}/(n+1)\mathbb{Z})^\times$ and $L \ge 1$, then $V_{\mathrm{non}}$ is lonely on all of $I_a^+ := [\frac{a}{n+1}, \, \frac{a}{n+1} + \frac{L}{(n+1) M_{\mathrm{non}}}]$, and by Theorem 1 (phase-locked at $t_0 = \frac{a}{n+1}$!), full LRC holds with explicit positive lonely measure inside $I_a^+$ whenever
   $$\frac{2\,c_V(n+1)}{n + 1} + \frac{(n - 1) M_{\mathrm{non}}}{L(n + 1)} \sum_{r \in R_0} \frac{1}{r} < 1.$$

*Proof.* For every $v \in V_{\mathrm{non}}$, $r_v := (a v \bmod (n+1)) \in \{1, \dots, n - L\}$, so for any $\varepsilon \in [0, \frac{L}{(n+1) M_{\mathrm{non}}}]$, $\frac{1}{n+1} \le \frac{r_v}{n+1} + v \varepsilon \le \frac{n - L}{n+1} + \frac{L}{n+1} = 1 - \frac{1}{n+1}$. For (1), $L = 1$ and $r_0 \varepsilon$ sweeps $[0, \frac{r_0}{(n+1) M_{\mathrm{non}}}]$ of length $\ge \frac{1}{n+1}$ (since $r_0 \ge M_{\mathrm{non}}$); either the right endpoint lands in $[\frac{1}{n+1}, 1 - \frac{1}{n+1}]$ or $\frac{1}{2r_0} \in I_a^+$ hits $\|r_0 t_*\| = \frac{1}{2}$. For (2), every $r \in R_0$ satisfies $r \cdot \frac{a}{n+1} \in \mathbb{Z}$, so applying Theorem 1 with $\delta_0 = \frac{1}{n+1}$ ($1 - 2\delta_0 = \frac{n-1}{n+1}$) and summing over $r \in R_0$ yields the inequality. $\square$

---

## 4. Theorem 3 & Theorem 4: Universal Sub-Critical Modular-Interval Peeling ($q \in \{2, \dots, n\}$) & Inverse Obstruction (`HYPOTHESIS` + `REPRODUCED`)

Let $V \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set, let $q \in \{2, 3, \dots, n\}$ be **any** integer, and partition $V = V_{\mathrm{non}} \sqcup R_q$ where $R_q := \{v \in V : q \mid v\}$ and $M_q := \max V_{\mathrm{non}}$.

### Theorem 3 (Template-Free Sub-Critical Modular-Interval Peeling & Parity-Split Theorem)
1. **Universal Two-Sided Criterion:** Every $v \in V_{\mathrm{non}}$ is lonely across the entire two-sided closed interval
   $$I_q^{\pm} := \left[\frac{1}{q} - \varepsilon_q,\;\; \frac{1}{q} + \varepsilon_q\right], \qquad \varepsilon_q := \frac{n + 1 - q}{q(n + 1) M_q} > 0.$$
   Applying Theorem 1 on both halves (since $r / q \in \mathbb{Z}$ for all $r \in R_q$), full LRC holds with explicit positive lonely measure inside $I_q^{\pm}$ whenever
   $$\frac{2\,c_V(q)}{n + 1} + \frac{q(n - 1) M_q}{(n + 1 - q)(n + 1)} \sum_{r \in R_q} \frac{1}{r} < 1.$$
2. **Exact Parity-Split Corollary ($q = 2$):** Setting $q = 2$ cancels $(n - 1)$ identically: for **every** speed set $V = V_{\mathrm{odd}} \sqcup V_{\mathrm{even}}$,
   $$\frac{2\,|V_{\mathrm{even}}|}{n + 1} + \frac{2\,\max(V_{\mathrm{odd}})}{n + 1} \sum_{r \in V_{\mathrm{even}}} \frac{1}{r} < 1 \quad \Longrightarrow \quad \text{full LRC holds on } \left[\tfrac{1}{2} - \varepsilon_2,\; \tfrac{1}{2} + \varepsilon_2\right]!!$$
3. **Exact Residue-Optimized Maximal-Interval Criterion:** For any $a \in (\mathbb{Z}/q\mathbb{Z})^\times$, define the exact clearance radii $\varepsilon_q^+(a) := \min_{v \in V_{\mathrm{non}}} \frac{1 - \delta_0 - \{a v / q\}}{v}$ and $\varepsilon_q^-(a) := \min_{v \in V_{\mathrm{non}}} \frac{\{a v / q\} - \delta_0}{v}$ (both $\ge \varepsilon_q > 0$). Then $V_{\mathrm{non}}$ is lonely on $I_q(a) := [\frac{a}{q} - \varepsilon_q^-(a), \, \frac{a}{q} + \varepsilon_q^+(a)]$, and full LRC holds whenever
   $$\frac{2\,c_V(q)}{n + 1} + \frac{2(n - 1)}{(\varepsilon_q^-(a) + \varepsilon_q^+(a))(n + 1)^2} \sum_{r \in R_q} \frac{1}{r} < 1.$$

### Theorem 4 (Inverse Modular-Scale Obstruction for Any Counterexample to LRC)
Contrapositively, **any** counterexample $V$ to LRC of size $n$ must violate Theorems 2 and 3 at **every** $q \in \{2, \dots, n+1\}$ simultaneously:
1. $c_V(q) \ge 1$ for every $q \in \{2, \dots, n+1\}$;
2. For every $q \in \{2, \dots, n\}$, either $c_V(q) \ge \frac{n+1}{2}$ (handing excess divisibility to PR #70's Golden-Window $\nu_{q p}^*$) or the multiples $R_q$ satisfy the rigid harmonic-sum lower bound
   $$\sum_{r \in R_q} \frac{1}{r} \ge \frac{(n + 1 - q)(n + 1 - 2 c_V(q))}{q(n - 1)\,M_q}$$
   (at $q = 2$: $\sum_{r \in V_{\mathrm{even}}} r^{-1} \ge \frac{n + 1 - 2|V_{\mathrm{even}}|}{2\max(V_{\mathrm{odd}})}$, forbidding any wide scale gap between odd and even speeds!);
3. Whenever $n + 1$ is prime, the largest speed $v_n$ can never be the unique multiple of $n + 1$ in $V$.

*Proof.* For $v \in V_{\mathrm{non}}$, $\frac{1}{q} \le \{a v / q\} \le 1 - \frac{1}{q}$, so $\varepsilon_q^{\pm}(a) \ge \frac{1/q - 1/(n+1)}{M_q} = \varepsilon_q > 0$. Applying Theorem 1 to $[a/q, a/q + \varepsilon_q^+(a)]$ and (by symmetry $t \mapsto 2a/q - t$) to $[a/q - \varepsilon_q^-(a), a/q]$ gives $\operatorname{meas}(B_r(\delta_0) \cap I_q(a)) \le 2\delta_0 |I_q(a)| + \frac{2\delta_0(1 - 2\delta_0)}{r}$ for every $r \in R_q$. Summing over $r \in R_q$ and dividing by $|I_q(a)|$ proves Theorem 3, and negating yields Theorem 4. $\square$

---

## 5. Pure-`Fraction` Verification Summary (Checks 1–5, `0.13s`, `REPRODUCED`)

| Template-Free Benchmark $V$ (Arbitrary Non-Wills, $r$ up to $10^{50}$) | Modulus $q$ | Thm 2/3 `bad_ub` | Exact Union | Certified $g(V) \ge$ | Witness $t_* \in I_q$ (`min \|\|v t*\|\|`) |
| --- | :---: | :---: | :---: | :---: | :---: |
| `200/200` Chaotic Prime-$(n+1)$ Single-Multiple ($n \le 100, r_0 \le 10^{40}$) | $n + 1$ | exact sweep | — | — | closed-form Thm 2A |
| Multi-Multiple Missing-Block ($n = 40$, $12$ mults of $41$, $L = 10$) | $41$ | `0.5928 < 1` | `0.5855` | `> 0` | `1069/43542` |
| `q = 2` Parity split ($n = 40$, $25$ odd $+$ $15$ huge even) | $2$ | `0.8128 < 1` | `0.7344` | `5.16e-03` | `3953/8036` (`17/164`) |
| `q = 2` Chaotic Parity split ($n = 100$, $60$ random odd $+$ $40$ even) | $2$ | `0.8827 < 1` | `0.8515` | `6.09e-04` | `12020/24139` (`1/101`) |
| `q = 2` Asymmetric **45%** even ($n = 100$, $55$ odd $+$ $45$ ultra-fast even) | $2$ | `0.8990 < 1` | `0.8948` | `9.46e-04` | `54583/110090` (`43/1010`) |
| `q = 3` Mod-3 split ($n = 60$, $40$ non-$3$ $+$ $20$ huge mult-$3$) | $3$ | `0.7163 < 1` | `0.6492` | `3.77e-03` | `10652/32391` (`104/3599`) |
| `q = 5` Mod-5 split ($n = 50$, $35$ non-$5$ $+$ $15$ huge mult-$5$) | $5$ | `0.6491 < 1` | `0.6098` | `3.27e-03` | `2147/10965` (`307/10965`) |
| `q = 7` Mod-7 split ($n = 70$, $50$ non-$7$ $+$ $20$ huge mult-$7$) | $7$ | `0.6176 < 1` | `0.5298` | `2.09e-03` | `2027/14413` (`235/14413`) |
| `q = 11` Mod-11 split ($n = 80$, $55$ non-$11$ $+$ $25$ huge mult-$11$) | $11$ | `0.6661 < 1` | `0.6030` | `1.04e-03` | `1307/14580` (`73/3645`) |
| `q = 5` Residue-Optimized Boost (`n = 30`, Thm 3A `1.015 > 1` $\to$ Thm 3B!) | $5$ | **`0.8128 < 1`** | `< 0.81` | `> 0` | `145/744` |

---

## 6. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 explicitly documents three structural boundaries:
1. **Excess-Divisibility Dual (Check 6A):** When $c_V(q) \ge \frac{n+1}{2}$ (e.g., 55% even at $n = 40$), $\frac{2 c_V(q)}{n+1} > 1$ so Theorem 3 cannot apply at $q = 2$ — this is the exact dual regime won at degree 1 by PR #70's Golden-Window $\nu_{q p}^*$.
2. **Interleaved-Scale Barrier (Check 6B):** When multiples and non-multiples of $q$ are interleaved at the same scale (e.g. Tight Wills $\{1..20\}$ at $q = 2$, `bad_ub = 3.6024 > 1`), no positive-measure interval bound around $1/q$ can win — handled instead by discrete $\nu_{n+1}^*$ (PR #70).
3. **Composite $n + 1$ Residue Coverage (Check 6C):** For composite $n + 1 = 6$, a 4-element $V_{\mathrm{non}} = \{1, 2, 3, 5\}$ covers all $\varphi(6) = 2$ coprime residues $\{1, 5\}$, showing why Theorem 2A requires $n + 1$ prime or an explicit missing coprime residue.
4. **Open Question:** Combining Theorem 4's modular-scale coupling across all $q \in \{2, \dots, n+1\}$ with PR #70's Golden-Window inverse constraints and PR #69's Sperner–Euler syzygy forcing to handle **interleaved, quasi-uniform, high-height** speed sets remains open.

---

## 7. Related Literature & Reproducibility

- **LRC & Modular / Scale-Splitting Methods:** Wills (1967), Betke–Wills (1972), Cusick (1973), Bienia et al. (1998), Bohman–Holzman–Kleitman (2001), Tao (2018), Malikiosis–Santos–Schymura (2025), Hu–Jing (2025), *Reflections and lonely runners* (`arXiv:2612.20846v1`, Dec 13, 2026), Dumitru–Nacu (`2612.01658v1`, Dec 15–16, 2026).
- **Reproducible command (`0.13s`, 6/6 checks, 100% pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec17-phase-locked-modular-interval-peeling-lrc/check_phase_locked_modular_interval_peeling_lrc.py
  ```
