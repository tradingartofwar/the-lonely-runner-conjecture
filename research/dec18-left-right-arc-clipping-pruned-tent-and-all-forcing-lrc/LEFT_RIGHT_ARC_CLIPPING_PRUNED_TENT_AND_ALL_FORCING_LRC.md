# Exact Left-Right Arc-Clipping Identity, GCD-Pruned Inclusion-Exclusion, and All-Forcing Core + Unbounded-Tail LRC

**Date:** 2026-12-18  
**Branch:** `research/dec18-left-right-arc-clipping-pruned-tent-and-all-forcing-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1A–1B, 2A–2B, and 3** (Exact Left-Right Arc-Clipping Identity for all $\delta \in (0, \frac{1}{2})$, Monotone Swallowing Hierarchy, Exact Pointwise GCD-Pruned Inclusion-Exclusion, All-Forcing Core + Unbounded-Tail Hybrid, and Closed-Form $B_1$ Harvest): `HYPOTHESIS` (self-contained elementary proofs pending independent human review)
- **Exact pure-`int`/`Fraction` certificates (`6/6` checks, `1.36s`, `python3 -W error`, zero floating-point trust):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Balister–Bollobás–Morris–Sahasrabudhe–Tiba 2022, Poliakova 2026, PRs #86, #88, #91):** `LITERATURE`
- **Height-free all-$n$ analytic upper bound on $\Sigma_{\mathrm{Part1}}(V)$ / $\Sigma_{\mathrm{LR}}(V)$ for unbounded all-forcing intermediate-GCD speed sets:** `OPEN QUESTION`

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $n$ distinct positive integer relative speeds $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, threshold $\delta \in (0, \frac{1}{2})$ (full LRC $\delta = \frac{1}{n+1}$), bad sets $B_v(\delta) := \{t \in \mathbb{T} : \|v t\| < \delta\} = \bigcup_{k=0}^{v-1} I_{v, k}$ where $I_{v, k} := (\frac{k - \delta}{v}, \frac{k + \delta}{v}) \pmod 1$, and lonely measure $g(V; \delta) := \operatorname{meas}\!\bigl(\mathbb{T} \setminus \bigcup_{v \in V} B_v(\delta)\bigr)$.

PR #88's Universal GCD Arc-Swallowing Theorem counted only **exact center alignments** ($\frac{k}{v_i} \in \frac{1}{v_j}\mathbb{Z}$, radius $0$), which failed on Wills-like sets ($\frac{6}{\pi^2} \approx 0.608 > \frac{1}{2}$), coprime primes (`1.82–1.92 > 1`), and PR #91 Check 6's all-forcing hard-core survivor $V_{\mathrm{hc}}$ (`1.3385 > 1`).

Here we uncover a simple geometric invariant of sorted speed sets $v_1 < v_2 < \dots < v_n$: **every prior bad arc of $B_{v_j}$ ($j < i$) is strictly wider than $I_{v_i, k}$, so it can never sit strictly inside $I_{v_i, k}$.** That yields a 6-line **exact identity** for $1 - g(V; \delta)$ (with zero interval merging!) and a monotone hierarchy whose very first partial-arc relaxation (`Partial1`) immediately crushes PR #91's $n = 40$ and $n = 80$ all-forcing hard-core survivors AND pairwise-coprime primes!

---

## 2. Theorems 1A & 1B: Exact Left-Right Arc-Clipping Identity & Monotone Hierarchy (`HYPOTHESIS`)

### Theorem 1A (Exact Left-Right Arc-Clipping Identity — All $n \ge 1$, All $\delta \in (0, \frac{1}{2})$)
For **every** $n \ge 1$, **every** $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, and **every** $\delta \in (0, \frac{1}{2})$, write for each $1 \le j < i \le n$ and $k \in \{0, \dots, v_i - 1\}$:
$$r_{i, j}(k) := \frac{v_j k \bmod v_i}{v_i} \in [0, 1),$$
and define the $v_i$-scaled **left-clip** and **right-clip** coordinates on $[-\delta, +\delta]$:
$$\ell_{i, j}(k) := \frac{v_i}{v_j}\bigl(\delta - r_{i, j}(k)\bigr), \qquad \rho_{i, j}(k) := \begin{cases} -\infty, & r_{i, j}(k) = 0, \\ \dfrac{v_i}{v_j}\bigl(1 - r_{i, j}(k) - \delta\bigr), & r_{i, j}(k) > 0. \end{cases}$$
Then for every $i = 1, \dots, n$,
$$\operatorname{meas}\!\left(B_{v_i} \setminus \bigcup_{j < i} B_{v_j}\right) = \frac{1}{v_i} \sum_{k=0}^{v_i - 1} \left(\min\!\Bigl(\delta,\; \min_{j < i} \rho_{i, j}(k)\Bigr) - \max\!\Bigl(-\delta,\; \max_{j < i} \ell_{i, j}(k)\Bigr)\right)_+,$$
and summing over $i = 1, \dots, n$ yields the **exact** covered measure $1 - g(V; \delta)$ (with empty $\min = +\infty$, empty $\max = -\infty$).

**Proof.** Rescale the arc $I_{v_i, k} = (\frac{k - \delta}{v_i}, \frac{k + \delta}{v_i})$ via $t = \frac{k + u}{v_i}$ ($u \in (-\delta, \delta)$). Fix any $j < i$. Since $v_j t = \frac{v_j k}{v_i} + \frac{v_j}{v_i} u \equiv r_{i, j}(k) + \frac{v_j}{v_i} u \pmod 1$ and $\frac{v_j}{v_i} < 1$:
- If $r_{i, j}(k) = 0$: $|v_j t \bmod 1| = \frac{v_j}{v_i}|u| < \delta$ for all $u \in (-\delta, \delta)$, so $I_{v_i, k} \subset B_{v_j}$ is 100% swallowed (matching $\rho_{i,j}(k) = -\infty$).
- If $r_{i, j}(k) \in (0, 1)$: as $u$ ranges over $(-\delta, \delta)$, the real quantity $y(u) := r_{i, j}(k) + \frac{v_j}{v_i} u$ traverses an interval of length $\frac{2\delta v_j}{v_i} < 2\delta < 1$ inside $(-\delta, 1 + \delta)$, so $y(u)$ can lie within $\delta$ of an integer **only** at $0$ (iff $y(u) < \delta \iff u < \ell_{i, j}(k)$) or at $1$ (iff $y(u) > 1 - \delta \iff u > \rho_{i, j}(k)$).

Thus $I_{v_i, k} \cap B_{v_j}$ in $u$-coordinates equals $(-\delta, \ell_{i, j}(k)) \cup (\rho_{i, j}(k), \delta)$ (intersected with $(-\delta, \delta)$). Taking the union over all $j < i$ gives the complement inside $(-\delta, \delta)$ as the single open interval $\bigl(\max(-\delta, \max_{j<i}\ell_{i,j}(k)),\; \min(\delta, \min_{j<i}\rho_{i,j}(k))\bigr)$. Multiplying its length by $\frac{1}{v_i}$ and summing over $k = 0, \dots, v_i - 1$ and $i = 1, \dots, n$ proves the exact identity. $\square$

### Theorem 1B (Monotone Swallowing Hierarchy Strictly Refining PR #88)
For every $V = \{v_1 < \dots < v_n\}$ and $\delta \in (0, \frac{1}{2})$, define the progressively coarser upper bounds on $1 - g(V; \delta)$:
1. **Exact Left-Right Clipping ($\Sigma_{\mathrm{LR}}$):** Theorem 1A ($\Sigma_{\mathrm{LR}} = 1 - g(V; \delta)$).
2. **Single-Best-Prior Partial-Arc Swallowing ($\Sigma_{\mathrm{Part1}}$):** For each arc $I_{v_i, k}$, retain only the single prior $v_j < v_i$ giving maximum overlap (radius $\delta(1 + \frac{v_j}{v_i})$):
   $$\Sigma_{\mathrm{Part1}}(V) := \sum_{i=1}^{n} \frac{1}{v_i} \sum_{k=0}^{v_i - 1} \min_{j < i} \operatorname{clamp}_{[0, 2\delta]}\!\left(\delta - \frac{v_i}{v_j}\!\left(\delta - \left\|\frac{v_j k}{v_i}\right\|\right)\right).$$
3. **Near-Center Full-Arc Swallowing ($\Sigma_{\mathrm{Near}}$):** Count full arcs $I_{v_i, k}$ not 100% swallowed by any prior $B_{v_j}$ (swallowing radius $\delta(1 - \frac{v_j}{v_i})$): $\frac{k}{v_i} \notin \bigcup_{j < i} B_{v_j}\!\bigl(\delta(1 - \frac{v_j}{v_i})\bigr)$.
4. **PR #88 Center-Aligned GCD Swallowing ($\Sigma_{\gcd}$):** Swallowing radius $0$ ($r_{i,j}(k) = 0$ only).

Then unconditionally:
$$1 - g(V; \delta) = \Sigma_{\mathrm{LR}}(V) \le \Sigma_{\mathrm{Part1}}(V) \le \Sigma_{\mathrm{Near}}(V) \le \Sigma_{\gcd}(V) \le 2\delta n.$$
Whenever **any** term in this chain is strictly $< 1$, full LRC holds with positive measure $g(V; \delta) \ge 1 - \Sigma > 0$.

**Proof.** For each arc $I_{v_i, k}$: $I_{v_i, k} \setminus \bigcup_{j < i} B_{v_j} \subset I_{v_i, k} \setminus B_{v_{j^*}}$ for any single $j^* < i$, giving $\Sigma_{\mathrm{LR}} \le \Sigma_{\mathrm{Part1}}$; replacing partial overlap by $0$ (counting the entire arc $2\delta/v_i$ whenever not 100% covered) gives $\Sigma_{\mathrm{Part1}} \le \Sigma_{\mathrm{Near}}$; restricting $\left\|\frac{v_j k}{v_i}\right\| \le \delta(1 - \frac{v_j}{v_i})$ to $\left\|\frac{v_j k}{v_i}\right\| = 0$ gives $\Sigma_{\mathrm{Near}} \le \Sigma_{\gcd}$. $\square$

---

## 3. Theorems 2A & 2B: Exact Pointwise GCD-Pruned Inclusion-Exclusion & All-Forcing Unbounded-Tail Hybrid (`HYPOTHESIS`)

### Theorem 2A (Exact Pointwise Inclusion-Exclusion Identity for GCD-Pruned Indicators)
Let $V_1 \subset \mathbb{Z}_{>0}$, $G_1 := \mathbb{T} \setminus \bigcup_{u \in V_1} B_u(\delta)$, and let $v \in \mathbb{Z}_{>0}$ with minimal divisibility antichain $\mathcal{G}_v$ of $\{v / \gcd(v, u) : u \in V_1,\, u < v\}$. Put $d_S := \operatorname{lcm}(S)$ for $S \subset \mathcal{G}_v$. Then:
1. *(Pointwise Torus Identity)* The pruned indicator $B_v^{\mathrm{pruned}}(t) := \sum_{\substack{0 \le k < v \\ b \nmid k\;\forall b \in \mathcal{G}_v}} \mathbf{1}_{I_{v, k}}(t)$ satisfies both $B_v(t)\,\mathbf{1}_{G_1}(t) = B_v^{\mathrm{pruned}}(t)\,\mathbf{1}_{G_1}(t)$ and the exact pointwise inclusion-exclusion expansion on all of $\mathbb{T}$:
   $$B_v^{\mathrm{pruned}}(t) = \sum_{S \subset \mathcal{G}_v} (-1)^{|S|}\, B_{v / d_S}\!\left(\frac{\delta}{d_S}\right)(t), \qquad \int_0^1 B_v^{\mathrm{pruned}}(t)\,dt = 2\delta\,\rho_{\gcd}(v;\, V_1).$$
2. *(Exact Periodic Second Antiderivative & Tent Bound)* With PR #86's exact periodic second antiderivative $G_{2, \alpha}$ of $\mathbf{1}_{|u| < \alpha} - 2\alpha$ ($0 \le G_{2, \alpha} \le \frac{\alpha(1 - 2\alpha)}{4}$), the exact periodic second antiderivative of $B_v^{\mathrm{pruned}} - 2\delta\,\rho_{\gcd}(v; V_1)$ is
   $$\Phi_v^{\mathrm{pruned}}(t) := \sum_{S \subset \mathcal{G}_v} (-1)^{|S|} \frac{d_S^2}{v^2}\, G_{2, \delta / d_S}\!\left(\frac{v}{d_S}\, t\right),$$
   yielding for every interval $I = [a, b]$ of length $L > 0$:
   $$\mathbb{E}_{w_{\mathrm{tent}, I}}\!\left[B_v^{\mathrm{pruned}}\right] = 2\delta\,\rho_{\gcd}(v; V_1) + \frac{4}{L^2}\left(\Phi_v^{\mathrm{pruned}}(a) + \Phi_v^{\mathrm{pruned}}(b) - 2\Phi_v^{\mathrm{pruned}}\!\left(\frac{a + b}{2}\right)\right) \le 2\delta\,\rho_{\gcd}(v; V_1) + \frac{2\delta}{(v L)^2} \sum_{S \subset \mathcal{G}_v} d_S\!\left(1 - \frac{2\delta}{d_S}\right).$$

**Proof.** For any divisor $d \mid v$, writing $k = m d$ ($0 \le m < v/d$) gives $\bigcup_{d \mid k} I_{v, k} = \bigcup_{m=0}^{v/d - 1} (\frac{m}{v/d} - \frac{\delta/d}{v/d},\, \frac{m}{v/d} + \frac{\delta/d}{v/d}) = B_{v/d}(\frac{\delta}{d})$. Because the arcs $\{I_{v, k}\}$ are disjoint ($\delta < \frac{1}{2}$), inclusion-exclusion on the index set $\{0, \dots, v - 1\}$ yields the pointwise identity (1). Integrating twice term-by-term gives $(\Phi_v^{\mathrm{pruned}})'' = B_v^{\mathrm{pruned}} - 2\delta\,\rho_{\gcd}$, and bounding $|\Phi_S(a) + \Phi_S(b) - 2\Phi_S(m)| \le 2\max \Phi_S = \frac{d_S \delta(1 - 2\delta/d_S)}{2 v^2}$ yields (2). $\square$

### Theorem 2B (All-Forcing Core + Unbounded Giant Tail Hybrid Theorem)
Let $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ ($|V| = n$, $|V_{\mathrm{tail}}| = k$, $\delta = \frac{1}{n+1}$) where $V_{\mathrm{core}}$ is **any** core with $g_{\mathrm{core}} := g(V_{\mathrm{core}}; \delta) > 0$ (certified via Theorem 1A or 1B — requiring **no** $\bar{\rho} < \frac{1}{2}$ condition).
1. *(Zero-Separation Arbitrary Tail)* If $k < \frac{n + 1}{2}\, g_{\mathrm{core}}$, then **any** $k$ arbitrary positive integers $V_{\mathrm{tail}}$ certify $g(V; \delta) \ge g_{\mathrm{core}} - \frac{2k}{n+1} > 0$.
2. *(Wide-Island Tent Unbounded Tail — Up to $49\%$ Giants on Arbitrary All-Forcing Cores)* Let $G_{\mathrm{core}}^{\mathrm{wide}}$ be the union of surviving intervals of $G_{\mathrm{core}}$ of length $\ge L_{\min}$, with total measure $W > 0$. For **any** $k \le \lfloor \frac{n - 1}{2} \rfloor$ unbounded giant speeds $V_{\mathrm{tail}}$ satisfying
   $$\mathcal{E}_{\mathrm{tent}} := \frac{2k}{n + 1} + \frac{2\delta(1 - 2\delta)}{L_{\min}^2} \sum_{v \in V_{\mathrm{tail}}} \frac{1}{v^2} < 1,$$
   placing the wide-island tent measure $d\mathbb{P}^{\mathrm{tent, wide}} = \sum_{|I_r| \ge L_{\min}} \frac{|I_r|}{W} w_{\mathrm{tent}, I_r}\,dt$ (max density $\le \frac{2}{W}$) certifies $g(V; \delta) \ge \frac{W}{2}(1 - \mathcal{E}_{\mathrm{tent}}) > 0$.

**Proof.** Part 1 is immediate by union bound. Part 2 follows directly from PR #86 Theorem 2B on each wide island $|I_r| \ge L_{\min}$ averaged with weights $|I_r|/W$, since $\max d\mathbb{P}^{\mathrm{tent, wide}}/dt \le \frac{2}{W}$. $\square$

---

## 4. Theorem 3: Closed-Form Analytic $B_1$ Harvest Beyond PR #88 (`HYPOTHESIS`)

**Theorem 3.** Whenever $1 \in V$, for **every** integer speed $v \ge 2$ and every $\delta \in (0, \frac{1}{2})$, the single slowest runner $B_1 = (-\delta, \delta)$ alone harvests exact overlap
$$\operatorname{meas}\!\bigl(B_v \cap B_1\bigr) = 4\delta^2 + \frac{s(v\delta)}{v}\Bigl(2\min\bigl(\delta, \|v\delta\|\bigr) - 4\delta\|v\delta\|\Bigr) \ge \frac{2\lfloor \delta(v - 1) \rfloor + 1}{v} \cdot 2\delta$$
(where $s(x) = \operatorname{sign}(\frac{1}{2} - \{x\})$ for $\{x\} \notin \{0, \frac{1}{2}\}$, $0$ otherwise). In particular, for every speed $v > n + 1$ (even with $\gcd(1, v) = 1$), $B_1$ swallows at least $3$ full arcs of $B_v$ — strictly $\ge 3\times$ PR #88's $1/v$ credit — approaching a full $2\delta$ fraction as $v / (n + 1) \to \infty$.

**Proof.** The exact equality is PR #88 Theorem 1 at $u = 1$ ($\gcd(1, v) = 1$). Every $k \in \mathbb{Z}$ with $|k| \le \lfloor \delta(v - 1) \rfloor$ satisfies $\frac{|k| + \delta}{v} \le \frac{\delta v}{v} = \delta$, placing the entire arc $I_{v, k}$ inside $(-\delta, \delta) = B_1$, yielding $2\lfloor \delta(v - 1) \rfloor + 1$ disjoint full arcs of total measure $\frac{2\lfloor \delta(v-1) \rfloor + 1}{v} \cdot 2\delta$. $\square$

---

## 5. Reproduced Pure-`int`/`Fraction` Certificates (`REPRODUCED`, 6/6 Checks in `1.36s`)

Running `python3 -W error research/dec18-left-right-arc-clipping-pruned-tent-and-all-forcing-lrc/check_left_right_arc_clipping_pruned_tent_and_all_forcing_lrc.py` certifies all `6/6` checks with zero floating-point trust:

### Check 1 & Check 2 (Theorems 1A–1B): Exact Identity & Monotone Hierarchy

| Benchmark | Exact `union_bad` | Exact `Thm 1A LR` | `Partial1` | `NearFull` | `PR #88` |
|---|---:|---:|---:|---:|---:|
| Extreme $\delta = \frac{2}{5}$ (`{3, 4}`, double-sided single-prior) | `29/30` (`0.966667`) | `29/30` (`0.966667`) | — | — | — |
| **PR #91 Check 6 $V_{\mathrm{hc}}$ (`n = 40`, all-forcing!)** | `0.940055` | `0.940055` | **`0.954492 < 1`** | `1.113087` | `1.338521` |
| **Wills minus 4 primes (`n = 40`)** | `0.919702` | `0.919702` | **`0.980216 < 1`** | `1.122033` | `1.133328` |
| **Even-heavy `{1..10} U {12..60}` (`n = 35`)** | `0.957324` | `0.957324` | **`0.966665 < 1`** | `1.041983` | `1.131840` |
| **First 25 Primes (pairwise coprime!)** | `0.913734` | `0.913734` | **`0.915794 < 1`** | `1.304246` | `1.822860` |
| **Wills `{1..40}` ($g = 0$ exact control)** | `1.000000` | `1.000000` | `1.050027` | `1.190408` | `1.190408` |

### Checks 3–5 (Theorems 2A, 2B, 3 & `n = 80` All-Forcing Boss)
- **Check 3 (Theorem 2A):** Certifies `600/600` pointwise exact IE equalities and exact tent bounds across $\mathcal{G}_v \in \{\{2\}, \{3\}, \{5\}, \{2, 3\}, \{2, 3, 5\}\}$ (`v = 60, n = 100`).
- **Check 4 (Theorem 2B):** Fuses PR #91's 40-runner all-forcing core $V_{\mathrm{hc}}$ with **30 arbitrary unbounded giant speeds up to $10^{50} + 23$** (`n = 70`, `42.9%` giants, where trivial union bound fails since $g_{\mathrm{core}} = 0.28263 < \frac{60}{71}$): wide islands (`|I| >= 1/300`, `W = 0.00738`) certify **`E_tent = 0.84509 < 1`**, **`g(V; 1/71) >= 0.00057 > 0`**, and an explicit verified rational witness!
- **Check 5A (Theorem 3):** Verifies the exact closed-form $B_1$ harvest across all `200/200` speeds `v = 2..201` at $n = 50$ ($\ge 3\times$ PR #88 for all $v > 51$).
- **Check 5B (`n = 80` All-Forcing Hard-Core Boss):** Constructs $V_{\mathrm{hc}, 80} = \{1..39\} \cup \{81\} \cup \{82, 84, \dots, 156, 160, 237\}$ ($\max = 237 > 2n = 160$), which defeats Origin ratio, EmptyDiv ($q = 2..81$), Theorem 1 forcing ($q = 2..40$), Origin-Window $I_0$, AND PR #88 (`1.3161 > 1`), yet **`Partial1 = 0.95924 < 1`** and **`Exact Thm 1A LR = 0.94737`** immediately prove $g(V_{\mathrm{hc}, 80}; \frac{1}{81}) = 0.05263 > 0$!

---

## 6. Honest Sharp Separations & Remaining Frontier (`Check 6`, `OPEN QUESTION`)

Check 6 establishes two sharp separations illuminating the exact frontier:
1. **Check 6A — 25 High-Height Coprime Primes `[1009..1171]`:**
   $$\Sigma_{\gcd} = 1.9214 \;>\; \Sigma_{\mathrm{Near}} = 1.8564 \;>\; 1 \;>\; \Sigma_{\mathrm{Part1}} = 0.9560 \;>\; \Sigma_{\mathrm{LR}} = 0.8628.$$
   Full-arc swallowing (`NearFull`) collapses because its radius $\delta(1 - v_j/v_i) \to 0$ as $v_j/v_i \to 1$, whereas single-prior partial-arc swallowing (`Partial1`) keeps radius $\delta(1 + v_j/v_i) \approx 2\delta$ and still certifies $g > 0$ even on high-height primes!
2. **Check 6B — Wills Minus 1 Prime `{1..41} \ {37}` (`n = 40`):**
   $$\Sigma_{\gcd} = \Sigma_{\mathrm{Near}} = 1.1905 \;>\; \Sigma_{\mathrm{Part1}} = 1.0492 \;>\; 1 \;>\; \Sigma_{\mathrm{LR}} = 0.9884 \quad (g = 0.01156 > 0).$$
   Single-prior `Partial1` honestly fails because two-sided clipping by two distinct prior runners is required to beat $1$, which `Exact Thm 1A LR` captures with zero slack.
3. **Exact Remaining Analytic Bridge (`OPEN QUESTION`):** Evaluating Theorem 1A or `Partial1` directly sums over $k = 0, \dots, v_i - 1$ ($O(n \sum v_i)$ arithmetic), so it certifies bounded-height cores (and arbitrary unbounded tails via Theorem 2B), **not** yet arbitrary unbounded-height all-forcing intermediate-GCD sets. Proving a **height-free analytic upper bound** on $\Sigma_{\mathrm{Part1}}(V)$ or $\Sigma_{\mathrm{LR}}(V)$ (e.g., via discrepancy / Fourier bounds on $r_{i,j}(k) = \{v_j k / v_i\}$ for all-forcing speed sets escaping Tier 1) is the razor-sharp open frontier.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-left-right-arc-clipping-pruned-tent-and-all-forcing-lrc/check_left_right_arc_clipping_pruned_tent_and_all_forcing_lrc.py
python3 -m unittest discover -s tests
```
