# Rigid-Arc & Phase-Collapse AP / 2D-GAP Block Annihilation Inside Safe Core Intervals and Sub-$1.5\times$ Chaotic-Tail Hann Peeling

**Date:** 2026-12-17  
**Branch:** `research/dec17-rigid-arc-phase-collapse-ap-gap-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–4:** `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `0.24s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #33, #75–#77):** `LITERATURE`
- **High-rank unstructured dense sets in $[1, 4n]$ with no large AP/2D-GAP block and no $3.6\times$ gap:** `OPEN QUESTION`

---

## 1. Convention and Geometric Breakthrough

We use the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

In PR #77 (`Check 6C`), we observed that a dense consecutive block `[150..214]` (`65%` of $n$, step ratio $\Lambda \to 1$, zero lacunarity!) and spread arithmetic progressions (`75%`–`80%` of $n$) survived easily inside $J_1(M)$, even though interval-conditioning $P_3^{(b)}$ required $\Lambda \ge 14$.

This package closes that gap with **four elementary, zero-probability, closed-form theorems** exploiting the exact geometry of an arithmetic progression or 2D generalized arithmetic progression (2D-GAP) on the circle $\mathbb{T}$:
1. **Theorem 1 (5-Line Rigid-Arc Consecutive-Block Theorem):** At any $t$ inside $J_1(M)$ near $t_{\mathrm{lo}}$, a consecutive block $\{a, a+1, \dots, a+k-1\}$ of size up to $95\%$ of $n$ spans a rigid arc of length $(k-1)t \le 1 - 2\delta$ that fits *entirely* inside $[\delta, 1 - \delta]$ — yielding an **explicit closed-form rational witness** $t_* = \frac{m_* + \delta}{a}$ with **zero averaging and zero lacunarity**!
2. **Theorem 2 (Exact Phase-Collapse AP-Block Theorem):** For *any* arithmetic progression $\{a + j d : 0 \le j < k\}$ ($d \nmid a$, up to $95\%$ of $n$, **even with ZERO gap** between core $M = 100$ and AP start $a = 101$!), any rational $t_* = \frac{r}{d} \in J$ with $\left\|\frac{r a'}{d'}\right\| \ge \delta$ **collapses all $k$ AP runners onto a single lonely point on $\mathbb{T}$** — unconditionally guaranteed whenever $N_d \ge \lceil 2\delta / \|a'/d'\| \rceil + 1$ ($N_d \ge 2$ whenever $\|a'/d'\| \ge 2\delta$)!
3. **Theorem 3 (AP/Consecutive Clearance + Sub-$1.5\times$ Chaotic-Tail Hann Peeling):** Expanding around $t_0 = \frac{r}{d}$ yields a full two-sided safe sub-interval $I_{\mathrm{AP}} \subseteq J$ of width $\frac{1 - 2\delta}{M_{\mathrm{AP}}}$ (annihilating **both** the arbitrary core and the huge AP block simultaneously!), on which PR #76 Exact Hann certifies a completely arbitrary unstructured/exponential chaotic tail at a **`1.46x` scale gap**!
4. **Theorem 4 (Nested Coprime 2D-GAP Block Annihilation):** Choosing $t_0 = \frac{r}{d_1} \in J$ with small secondary residue $\gamma_2 = \frac{r d_2}{d_1} \bmod 1$ collapses an entire $k_1 \times k_2$ **coprime** 2D-GAP onto $k_2$ clustered safe points inside $[\delta, 1 - \delta]$, certifying `20%` core + `80%` coprime 2D-GAP directly at $t_* = \frac{1}{37}$, and `15%` core + `50%` coprime 2D-GAP + `35%` arbitrary chaotic tail (`1.71x` gap) via Hann peeling on $I_{\mathrm{GAP}}$!

---

## 2. Theorem 1 — Exact 5-Line Rigid-Arc Consecutive-Block Theorem (`HYPOTHESIS` / `REPRODUCED`)

Let $V = V_{\mathrm{slow}} \sqcup \{a, a + 1, \dots, a + k - 1\}$ ($1 \le k \le n - 1$), where $V_{\mathrm{slow}} \subseteq [v_{\min}, M]$ ($M < n v_{\min}$) is **completely arbitrary**, so $J_1(M) = [t_{\mathrm{lo}}, t_{\mathrm{hi}}] = \left[\frac{1}{v_{\min}(n + 1)},\, \frac{n}{M(n + 1)}\right]$ has width $L_1 = t_{\mathrm{hi}} - t_{\mathrm{lo}} > 0$.

**Theorem 1.** Set $m_* := \lceil a t_{\mathrm{lo}} - \delta \rceil$ and define the explicit rational time
$$t_* := \frac{m_* + \delta}{a} = \frac{m_*(n + 1) + 1}{a(n + 1)}.$$
If $t_* \le t_{\mathrm{hi}}$ and $(k - 1) t_* \le 1 - 2\delta$ — which holds **unconditionally** whenever
$$a \ge \max\left\{\frac{1}{L_1},\; \frac{(k - 1)(n + 1)}{(n - k) + \big(1 - \frac{1}{v_{\min}}\big)(k - 1)}\right\},$$
then $t_*$ satisfies $\|v t_*\| \ge \delta$ for **every** $v \in V$.

*Proof (`HYPOTHESIS`).* By definition of $m_* = \lceil a t_{\mathrm{lo}} - \delta \rceil$, we have $a t_{\mathrm{lo}} \le m_* + \delta < a t_{\mathrm{lo}} + 1$, hence $t_{\mathrm{lo}} \le t_* < t_{\mathrm{lo}} + \frac{1}{a}$. Since $a \ge \frac{1}{L_1}$, $t_* \le t_{\mathrm{hi}}$, so $t_* \in J_1(M)$ and every $v \in V_{\mathrm{slow}}$ satisfies $\|v t_*\| \ge \delta$. For every $j \in \{0, \dots, k - 1\}$,
$$(a + j) t_* = m_* + \delta + j t_* \in \big[m_* + \delta,\; m_* + \delta + (k - 1) t_*\big].$$
Finally, $(k - 1) t_* < (k - 1)\big(\frac{1}{v_{\min}(n+1)} + \frac{1}{a}\big) \le \frac{n - 1}{n + 1} = 1 - 2\delta$ by the second lower bound on $a$, so $(a + j) t_* \in [m_* + \delta, m_* + 1 - \delta]$ and $\|(a + j) t_*\| \ge \delta$ for all $j$. $\square$

`Check 1` verifies closed-form witnesses for `65%` consecutive (`n = 100`, $t_* = \frac{203}{15150}$, closing PR #77's `4B` in one division!), `80%` consecutive (`n = 100`), `90%` and **`95%` consecutive blocks at $n = 1000$**, and a shifted core $v_{\min} = 17$ with `75%` consecutive block (`a = 380`, only `1.25x` above $M = 305$).

---

## 3. Theorem 2 — Exact Phase-Collapse AP-Block Theorem (`HYPOTHESIS` / `REPRODUCED`)

Let $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{AP}}$ where $V_{\mathrm{slow}}$ is safe on $J = [t_{\mathrm{lo}}, t_{\mathrm{hi}}]$ and $V_{\mathrm{AP}} = \{a + j d : 0 \le j < k\}$ with step $d \ge 2$ and $d \nmid a$. Let $g = \gcd(a, d)$, $a' = a/g$, $d' = d/g \ge 2$, and $\gamma := \|a'/d'\| \in [\frac{1}{d'}, \frac{1}{2}]$.

**Theorem 2.** Let $N_d := \lfloor d t_{\mathrm{hi}} \rfloor - \lceil d t_{\mathrm{lo}} \rceil + 1$ be the count of integers $r$ with $\frac{r}{d} \in J$.
1. For any such $r$ satisfying $\left\|\frac{r a'}{d'}\right\| \ge \delta$, the explicit rational $t_* = \frac{r}{d} \in J$ collapses all $k$ runners of $V_{\mathrm{AP}}$ onto a single safe point $\frac{r a'}{d'} \pmod 1$ and certifies full LRC for $V$.
2. For every $n \ge 3$, whenever
   $$N_d \ge \left\lceil \frac{2\delta}{\gamma} \right\rceil + 1$$
   (in particular **$N_d \ge 2$ whenever $\gamma \ge 2\delta$**), such an integer $r$ is **guaranteed to exist**.

*Proof (`HYPOTHESIS`).* At $t = \frac{r}{d}$, $(a + j d)\frac{r}{d} = \frac{r a'}{d'} + j r \equiv \frac{r a'}{d'} \pmod 1$ for all $j$, proving Part 1. For Part 2, if $m$ consecutive integers $r, r + 1, \dots, r + m - 1$ all satisfy $\left\|\frac{(r + i) a'}{d'}\right\| < \delta$, they form $m$ points spaced by $\gamma > 0$ inside the open arc $(-\delta, \delta)$ of length $2\delta$ (for $n \ge 3$, $2\delta \le \frac{1}{2} \le 1 - 2\delta$, so stepping by $\gamma < 2\delta$ cannot wrap around across $[\delta, 1 - \delta]$, while if $\gamma \ge 2\delta$, no two consecutive points can both lie in $(-\delta, \delta)$). Hence $(m - 1)\gamma < 2\delta \implies m \le \lceil 2\delta/\gamma \rceil$, so $N_d \ge \lceil 2\delta/\gamma \rceil + 1$ guarantees at least one $r$ escapes $(-\delta, \delta)$. $\square$

`Check 2` verifies PR #77's `4C` (`75%` AP, $t_* = \frac{1}{29}$) and `4D` (`80%` AP, $t_* = \frac{1}{37}$), a **ZERO-GAP `90%` AP block at $n = 1000$** ($V_{\mathrm{slow}} = \{1..100\}$, $a = 101$, $d = 223$, $N_d = 2 \ge 2$, $t_* = \frac{1}{223}$), and the small-$\gamma$ escape regime ($a' = 1, d' = 250, \gamma < 2\delta$, $N_d = 14 \ge 6$, $t_* = \frac{3}{250}$).

---

## 4. Theorem 3 & Theorem 4 — Sub-$1.5\times$ Chaotic-Tail Peeling & Nested Coprime 2D-GAP Annihilation (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 3 (AP / Rigid-Arc Sub-Interval Clearance + Hann Tail Peeling).**
- Around a Theorem 2 phase-collapse anchor $t_0 = \frac{r}{d} \in J$ with $\alpha_0 = \frac{r a'}{d'} \bmod 1 \in (\delta, 1 - \delta)$, every runner in $V_{\mathrm{slow}} \sqcup V_{\mathrm{AP}}$ ($M_{\mathrm{AP}} = a + (k_1 - 1)d$) is safe on the two-sided sub-interval $I_{\mathrm{AP}} = [t_0 - \frac{\alpha_0 - \delta}{M_{\mathrm{AP}}},\, t_0 + \frac{1 - \delta - \alpha_0}{M_{\mathrm{AP}}}] \cap J$ (width $\frac{1 - 2\delta}{M_{\mathrm{AP}}}$ when contained in $J$).
- Similarly, for a consecutive block $\{a, \dots, a + k_1 - 1\}$, every runner in $V_{\mathrm{slow}} \sqcup V_{\mathrm{AP}}$ is safe on the rigid-arc sub-interval $I_m = [\frac{m + \delta}{a},\, \frac{m + 1 - \delta}{a + k_1 - 1}] \cap J_1(M)$.
- Applying PR #76 Exact Hann Periodization to any remaining unstructured fast tail $V_{\mathrm{tail}}$ on $I_{\mathrm{AP}}$ or $I_m$ certifies full LRC for $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{AP}} \sqcup V_{\mathrm{tail}}$ whenever $\sum_{v \in V_{\mathrm{tail}}} \mathrm{UB}_{\mathrm{Hann}}(|I|\,v, \delta) < 1$.

**Theorem 4 (Nested Coprime 2D-GAP Collapse).** For $V_{\mathrm{GAP}} = \{a + i d_1 + j d_2 : 0 \le i < k_1,\; 0 \le j < k_2\}$ with $\frac{r}{d_1} \in J$, setting $\alpha_0 = \frac{r a}{d_1} \bmod 1$ and $\gamma_2 = \frac{r d_2}{d_1} \bmod 1$, all $k_1 k_2$ runners collapse onto the $k_2$-point progression $\{\alpha_0 + j \gamma_2 : 0 \le j < k_2\} \pmod 1$. Whenever this progression lies in $(\delta, 1 - \delta)$, $t_0 = \frac{r}{d_1}$ certifies $V_{\mathrm{slow}} \sqcup V_{\mathrm{GAP}}$ directly and yields a two-sided safe sub-interval $I_{\mathrm{GAP}} \subseteq J$ for peeling an additional arbitrary chaotic tail $V_{\mathrm{tail}}$.

### Verified Multi-Part Benchmarks (`Checks 3, 4, 5`, `REPRODUCED`)

| Benchmark ($n = 100$) | Decomposition | Tail Gap | Exact Hann on $I$ | Witness $\min\|vt_*\|$ |
|---|---|---:|---:|---:|
| `3A-Core+50AP+35Tail-1.46x` | `15%` core + `50%` AP (`max=1471`) + `35%` chaotic (`<=10^20`) | **`1.46x`** | **`0.9120 < 1`** | `0.009901` |
| `3B-Core+40Consec+40Tail` | `20%` core + `40%` consec `[200..239]` + `40%` chaotic (`<=10^20`) | `4.18x` | **`0.8166 < 1`** | `0.009901` |
| `4A-Core+80pct-2DGAP` | `20%` core + `80%` coprime 2D-GAP (`16x5`, $d_1=37, d_2=593$) | — | Direct $t_* = \frac{1}{37}$ | `0.027027` |
| `4B-Core+50GAP+35Tail` | `15%` core + `50%` coprime 2D-GAP (`max=1465`) + `35%` chaotic | **`1.71x`** | **`0.7860 < 1`** | `0.009901` |

---

## 5. Honest Boundaries (`Check 6`, `REPRODUCED` / `OPEN QUESTION`)

1. **Divisible-Start Obstruction $d \mid a$ (`Check 6A`):** When $d \mid a$ (e.g., $29 \cdot \{1..80\}$), $t = \frac{r}{d}$ collapses all AP runners onto $0 \pmod 1$ (gap `0`). Such sets are rescued immediately by PR #77 Theorem 3 (GCD-decoupled transfer: $t_* = \frac{82}{2349}$, $\min\|vt_*\| = 0.012346 \ge \frac{1}{101}$).
2. **Sharpness of Theorem 1's Threshold on Tight Wills (`Check 6B`):** For $\{1..100\} = \{1..35\} \sqcup \{36..100\}$ ($a = 36 < 184.7$), all $m \ge 1$ rigid-arc intervals $I_m$ are empty inside $J_1(35)$, and $m = 0$ collapses to the single tight point $t = \frac{1}{101}$.
3. **Exact Remaining General-LRC Frontier (`Check 6C`, `OPEN QUESTION`):** High-rank unstructured dense speed sets inside $[1, 4n]$ that hit all $n - 1$ divisors $q \in \{2..n\}$, have no $3.6\times$ scale gap, and contain no large AP/2D-GAP block remain outside our current analytic theorems.

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-rigid-arc-phase-collapse-ap-gap-lrc/check_rigid_arc_phase_collapse_ap_gap_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `0.24s`, plus `25/25` repository tests).
