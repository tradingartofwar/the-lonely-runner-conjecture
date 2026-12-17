# Universal Arbitrary-Interval $B_2$/$B_4$ Peeling, Modular Slow-Multiple Excision, and Structure-Free Scale-Split Full LRC

**Date:** 2026-12-17  
**Branch:** `research/dec17-universal-scale-split-excision-b2-b4-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–3:** `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `0.55s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #40, #64, #70–#74):** `LITERATURE`
- **Dense zero-gap unbounded high-energy middle regime:** `OPEN QUESTION`

---

## 1. Convention and Breakthrough Overview

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

PR #74 established second-order Phase-Locked Gauss–Tent ($B_2$) peeling on $[t_0, t_0 + \varepsilon]$ under the phase-lock condition $r t_0 \in \mathbb{Z}$ ($q \mid r$), leaving three sharp structural walls:
1. **Slow-Multiple Wall:** Any multiple $r \in R_q$ with $\delta < r\varepsilon < 2\delta$ forces $\mathbb{E}_w[B_r] \in [\frac{1}{2}, 1)$ for *every* kernel $w$ on $[t_0, t_0 + \varepsilon]$.
2. **50% Multiple Ceiling:** Because every $r \in R_q$ pays a $2\delta$ main term, any unexcised modular bound requires $|R_q| < \frac{n+1}{2}$.
3. **Single-Giant-Nonmultiple Trap:** Because only multiples $q \mid v$ were phase-locked, a single huge non-multiple $v_{\mathrm{giant}} \in S_q$ (e.g., $10^9 + 1$) crushed $\varepsilon_q$ to $O(1/v_{\mathrm{giant}})$ and broke the bound.

This package breaks all three walls simultaneously via two ideas:
- **Zero-Phase-Lock, Zero-Slack Arbitrary-Interval $B_2$ & $B_4$ Laws (Theorem 1):** Integrating by parts $2\times$ (for Gauss–Tent $B_2$) or $4\times$ (for Cubic $B$-Spline $B_4$) on an **arbitrary** interval $J = [t_1, t_1 + L]$ with **arbitrary** starting phase $\phi = v t_1 \in \mathbb{R}$ cancels all intermediate boundary derivatives identically, leaving exact 3-point ($\Phi_2$) and 5-point ($\Phi_4$) finite differences with **exact zero-slack** global bounds $2\delta + O(\delta / (vL)^2)$ and $2\delta + O(\delta / (vL)^4)$ — completely removing the phase-lock requirement $q \mid v$!
- **Core & Modular Slow-Multiple Excision (Theorems 2 & 3):** Cutting off $[t_0, t_0 + \delta/r_0)$ from a safe modular interval $[t_0, t_0 + \varepsilon_{\mathrm{slow}}]$ annihilates ($B_v \equiv 0$) **every** slow multiple $r \in [r_0, \frac{1-\delta}{\varepsilon_{\mathrm{slow}}}]$ simultaneously (including all $\delta < r\varepsilon_{\mathrm{slow}} < 2\delta$ runners!), allows $> 50\%$ total multiples of $q$ (certified at `72%` even speeds), lets giant non-multiples move freely into $V_{\mathrm{fast}}$, and at $q = 1$ yields a **structure-free all-$n$ constant-factor scale-split Full LRC theorem** (requiring $C = 5.4$ at $45\%$ fast runners and $C = 8.2$ at $49\%$ fast runners via $B_4$, versus $C = 18$ and $C = 98$ for flat uniform $B_1$!).

---

## 2. Theorem 1 — Universal Arbitrary-Interval $B_2$ & $B_4$ Laws (`HYPOTHESIS` / `REPRODUCED`)

Let $0 < \delta < \frac{1}{2}$, $v \in \mathbb{Z}_{>0}$, $J = [t_1, t_1 + L]$ ($L > 0$), $\phi := v t_1 \in \mathbb{R}$, and $u := v L > 0$. Let $g(s) := \mathbf{1}_{\|s\| < \delta} - 2\delta$.
- Let $\Phi_2(s)$ be the 1-periodic even second antiderivative of $g$ normalized by $\Phi_2(0) = 0$ (PR #74), attaining $\min \Phi_2 = 0$ at $s \in \mathbb{Z}$ and $\max \Phi_2 = \frac{\delta(1 - 2\delta)}{4}$ at $s \in \mathbb{Z} + \frac{1}{2}$.
- Let $c_2(\delta) := \int_0^1 \Phi_2(s)\,ds = \frac{\delta(1-\delta)(1-2\delta)}{6}$, $\Phi_3(s) := \int_0^s (\Phi_2(\tau) - c_2(\delta))\,d\tau$ (1-periodic, odd, $\Phi_3(0) = \Phi_3(\frac{1}{2}) = 0$), and $\Phi_4(s) := \int_0^s \Phi_3(\tau)\,d\tau$ (1-periodic, even, $\Phi_4(0) = 0$).

**Theorem 1.** For every $\delta \in (0, \frac{1}{2})$, every $\phi \in \mathbb{R}$, and every $u = vL > 0$:

1. **Exact $\Phi_4$ Oscillation:** $\Phi_4(s) \in [-\Omega_4(\delta),\, 0]$ with
   $$\Omega_4(\delta) := \Phi_4(0) - \Phi_4(\tfrac{1}{2}) = \frac{\delta(1 - 2\delta)(1 + 2\delta - 4\delta^2)}{192}.$$
2. **Universal Gauss–Tent ($B_2$) Law (Zero Phase-Lock, Zero Slack):**
   $$\mathbb{E}_{B_2\text{ on }J}\big[B_v(\delta)\big] = 2\delta + \frac{4}{u^2}\Big(\Phi_2(\phi) - 2\Phi_2(\phi + \tfrac{u}{2}) + \Phi_2(\phi + u)\Big) \le 2\delta + \frac{2\delta(1 - 2\delta)}{u^2},$$
   with **exact equality** at $\phi \equiv \frac{1}{2} \pmod 1$ and $u = 2m + 1$ ($m \in \mathbb{Z}_{\ge 0}$).
3. **Universal Cubic $B$-Spline ($B_4$) Law (Zero Phase-Lock, Zero Slack):**
   $$\mathbb{E}_{B_4\text{ on }J}\big[B_v(\delta)\big] = 2\delta + \frac{256}{u^4}\sum_{j=0}^{4} (-1)^j \binom{4}{j} \Phi_4\big(\phi + \tfrac{j u}{4}\big) \le 2\delta + \frac{32\,\delta(1 - 2\delta)(1 + 2\delta - 4\delta^2)}{3\, u^4},$$
   with **exact equality** at $\phi \equiv 0 \pmod 1$ and $u = 4m + 2$ ($m \in \mathbb{Z}_{\ge 0}$).
4. **Sharp $B_2$/$B_4$ Crossover & Rational Telescoping Tails:** $B_4$ strictly improves upon $B_2$ for every $u > u_*(\delta) := \frac{4}{\sqrt{3}}\sqrt{1 + 2\delta - 4\delta^2} \approx 2.3094$. For any $k$ distinct integers $v_1 < \dots < v_k$ with $v_1 \ge M_1 \ge 1$:
   $$\sum_{i=1}^{k} \frac{1}{v_i^2} < \frac{1}{M_1 - \frac{1}{2}} - \frac{1}{M_1 + k - \frac{1}{2}} < \frac{1}{M_1 - \frac{1}{2}}, \qquad \sum_{i=1}^{k} \frac{1}{v_i^4} < \frac{1}{3}\left(\frac{1}{(M_1 - \frac{1}{2})^3} - \frac{1}{(M_1 + k - \frac{1}{2})^3}\right) < \frac{1}{3(M_1 - \frac{1}{2})^3}.$$

### Proof Sketch of Theorem 1 (`HYPOTHESIS`)
- *Part 2:* Split $\int_0^1 w_{B_2}(x) g(\phi + ux)\,dx$ at $x = \frac{1}{2}$ and integrate by parts twice on each half. The midpoint terms $\pm \frac{2}{u}\Phi_1(\phi + \frac{u}{2})$ cancel identically for *every* $\phi$, leaving $\frac{4}{u^2}(\Phi_2(\phi) - 2\Phi_2(\phi + \frac{u}{2}) + \Phi_2(\phi + u))$. Since $\Phi_2 \in [0, \frac{\delta(1-2\delta)}{4}]$, this second difference is $\le 2\max\Phi_2 - 2\min\Phi_2 = \frac{\delta(1-2\delta)}{2}$, attained at $\phi = \frac{1}{2}, u = 2m + 1$ where $\phi, \phi + u \equiv \frac{1}{2}$ and $\phi + \frac{u}{2} \equiv 0 \pmod 1$.
- *Part 3:* Because $w_{B_4} \in C^2(\mathbb{R})$ vanishes with its first two derivatives at $0, 1$ and has piecewise-constant third derivative $+256, -768, +768, -256$ on the four quarters of $[0, 1]$, integrating by parts four times against $\Phi_4^{(4)} = g$ cancels all lower-order boundary terms and leaves $256 u^{-4} \sum_{j=0}^{4} (-1)^j \binom{4}{j} \Phi_4(\phi + \frac{ju}{4})$. Since $\Phi_4 \in [-\Omega_4(\delta), 0]$ (as $\Phi_3 \le 0$ on $[0, \frac{1}{2}]$ and $\Phi_3 \ge 0$ on $[\frac{1}{2}, 1]$), the positive weights ($1 + 6 + 1 = 8$) at $\max\Phi_4 = 0$ minus negative weights ($4 + 4 = 8$) at $\min\Phi_4 = -\Omega_4(\delta)$ yield the sharp upper bound $8\Omega_4(\delta)$, attained with zero slack at $\phi = 0, u = 4m + 2$ where $\phi + \frac{ju}{4} \equiv 0 \pmod 1$ for even $j$ and $\equiv \frac{1}{2} \pmod 1$ for odd $j$.
- *Part 4:* For every $j \ge 1$, $(j - \frac{1}{2})^{-3} - (j + \frac{1}{2})^{-3} = \frac{3j^2 + 1/4}{(j^2 - 1/4)^3} > \frac{3}{j^4}$, which telescopes cleanly. $\square$

---

## 3. Theorem 2 — Core-Safe $J_1(M)$ and Modular Slow-Multiple Excision $J_q(a, M)$ (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 2A (Fundamental Core-Safe Interval $J_1(M)$).** For *any* speed set $V \subset \mathbb{Z}_{>0}$ with $v_{\min} = \min(V)$ and *any* integer cutoff $M < n v_{\min}$, the interval
$$J_1(M) := \left[\frac{1}{v_{\min}(n + 1)},\; \frac{n}{M(n + 1)}\right], \qquad L_1 := \frac{n v_{\min} - M}{v_{\min} M (n + 1)} > 0$$
satisfies $\|v t\| \ge \frac{1}{n + 1}$ identically for **every** $v \in V \cap [v_{\min}, M]$ and **every** $t \in J_1(M)$.

**Theorem 2B (Modular Slow-Multiple Excision $J_q(a, M)$).** Fix $q \in \mathbb{Z}_{\ge 2}$, $a \in \{1, \dots, q-1\}$, and a slow subset $S_q^{\mathrm{slow}} \subseteq \{v \in V : q \nmid v\}$ with safe right clearance $\varepsilon_{\mathrm{slow}} = \varepsilon_q^+(a; S_q^{\mathrm{slow}}) > 0$. Define the slow-multiple band
$$R_q^{\mathrm{slow}} := \left\{r \in V : q \mid r \;\text{ and }\; r \le \frac{1 - \delta}{\varepsilon_{\mathrm{slow}}}\right\}, \qquad r_0 := \min(R_q^{\mathrm{slow}}).$$
Whenever $r_0 \varepsilon_{\mathrm{slow}} > \delta$, the excised interval
$$J_q(a, M) := \left[\frac{a}{q} + \frac{\delta}{r_0},\; \frac{a}{q} + \varepsilon_{\mathrm{slow}}\right], \qquad L_q := \varepsilon_{\mathrm{slow}} - \frac{\delta}{r_0} > 0$$
annihilates ($B_v \equiv 0$) **every** $v \in S_q^{\mathrm{slow}} \cup R_q^{\mathrm{slow}}$ simultaneously (including all slow multiples with $\delta < r\varepsilon_{\mathrm{slow}} < 2\delta$). All remaining runners $V_{\mathrm{fast}} := V \setminus (S_q^{\mathrm{slow}} \cup R_q^{\mathrm{slow}})$ — regardless of residue mod $q$ — are then averaged on $J_q(a, M)$ via Theorem 1:
$$\sum_{v \in V_{\mathrm{fast}}} \min\Big(\mathrm{UB}_{B_2}(v L_q, \delta),\; \mathrm{UB}_{B_4}(v L_q, \delta)\Big) < 1 \quad\Longrightarrow\quad \text{Full LRC holds for } V.$$

### Verified Wall-Breaking Certifications (`Check 2` & `Check 5`, `REPRODUCED`)

| Benchmark ($n = 100$) | Wall Broken | Baseline / Unexcised | Excised $B_2$ UB | Excised $B_4$ UB | Witness $\min\|vt_*\|$ |
|---|---|---:|---:|---:|---:|
| `2A-SlowMult-u1.22d` | PR #74 $u < 2\delta$ wall ($r_0 = 2, u_0 = 1.22\delta$) | PR #74 Tent: `2.346` (>2) | **`0.7110`** (<1) | **`0.7217`** (<1) | `0.010345` |
| `2B-72pctEven-Excised` | $50\%$ total-multiple barrier (`72%` even!) | $2\delta|R_2| = 1.426$ (>1) | **`0.7318`** (<1) | **`0.7157`** (<1) | `0.011066` |
| `2C-GiantOddTrap-1e9` | Giant non-multiple ($v = 10^9 + 1$ odd) | Unsplit $u_0 < 10^{-6}\delta$ | **`0.7294`** (<1) | **`0.7154`** (<1) | `0.010011` |
| `2D-q3-M119gtN` | $1 \in V$ & $M = 119 > n$ ($J_1$ empty!) | $L_1 < 0$ (empty) | **`0.6388`** (<1) | **`0.6195`** (<1) | `0.013405` |

---

## 4. Theorem 3 — Structure-Free All-$n$ Constant-Factor Scale-Split Full LRC (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 3.** Let $V \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set ($n \ge 5$) with $v_{\min} = \min(V)$. Suppose for some $\alpha \in (0, 1)$, $\beta \in (0, \frac{1}{2})$, and $C > 1$, setting $M := \alpha n v_{\min}$:
- at least $(1 - \beta)n$ elements of $V$ lie in $[v_{\min}, M]$ (so $k := |V_{> M}| \le \beta n$), and
- every remaining element $v \in V_{> M}$ satisfies $v \ge C M$.

Then on $J_1(M)$, $v L_1 \ge C(1 - \alpha)\frac{n}{n + 1}$ independently of $v_{\min}$, $\alpha$, and $n$, so full LRC holds unconditionally for $V$ whenever
$$C > \frac{1}{1 - \alpha}\cdot \min\left\{\sqrt{\frac{2\beta}{1 - 2\beta}},\; \left(\frac{32\beta}{3(1 - 2\beta)}\right)^{1/4}\right\} \cdot \frac{n + 1}{n}.$$

At $\alpha = 0.50$ ($M = \frac{n}{2} v_{\min}$), all-$n$ asymptotic scale-gap thresholds compare as:

| Fast fraction $\beta = k/n$ | Flat ($B_1$) gap $C$ | Tent ($B_2$) gap $C$ | **Cubic $B_4$ gap $C$** | $B_4$ gain vs Flat |
|---|---:|---:|---:|---:|
| $\beta = 0.45$ | `18.00` | `6.00` | **`5.27`** | **`3.4x`** |
| $\beta = 0.49$ | `98.00` | `14.00` | **`8.05`** | **`12.2x`** |
| $\beta = 0.499$ | `998.00` | `44.68` | **`14.37`** | **`69.5x`** |

`Check 3` certifies the exact separation $B_4 < 1 < B_2 < B_1$ across $n = 200, 500, 1000$ at $\beta = 0.45, C = 5.4$ (`B_4 = 0.987–0.990`) and $\beta = 0.49, C = 8.2$ (`B_4 = 0.994–0.998`), plus concrete adversarial $n = 100$ benchmarks including speeds up to $10^{30} + 11$ (certified with an independent 31-digit rational witness in `Check 5`). `Check 4` certifies the exact $k$-independent $B_4$ telescoping bound at $49\%$ fast runners (`M_1 = 5.6n`, $n = 200, 500, 1000$) where both Flat and finite $B_2$ fail.

---

## 5. Honest Boundaries & Map of the General LRC Landscape (`REPRODUCED` / `OPEN QUESTION`)

`Check 6` explicitly documents three boundaries of Scale-Split & Modular Excision:
1. **Tight / No-Gap Core (`Check 6A`):** On Tight Wills $V = \{1, \dots, 20\}$, $L_1 = 0$ and $L_2 = 0$ identically; such tight/bounded sets are closed by PR #70's discrete $\nu_q^*$ and PR #73's near-miss shifts.
2. **Unexcisable Slow Multiple at a Single Modulus (`Check 6B`):** When $r_0(2) = 2$ and $M_{\mathrm{odd}}^{\mathrm{slow}} = 105 > n - 1 = 99$, $L_2 = -0.000283 < 0$ is empty — yet switching to $q = 3$ (where $3 \nmid 2$) restores $L_3 = +0.000104 > 0$ and certifies with $B_4 = 0.6116 < 1$.
3. **Lacunary / Sparse Sets (`Check 6C`):** On $V = \{1, 2, 4, \dots, 2^{99}\}$ ($n = 100$), $|V_{\le 99}| = 7$ leaves $k = 93 > 50$ ($2\delta k = 1.84 > 1$). Lacunary/low-energy sets lie in the complementary regime already closed unconditionally by dispersion/Bonferroni/dyadic sieves (PR #40, #64, #68, #69).

**Exact Remaining General-LRC Frontier (`OPEN QUESTION`):** Speed sets with **no constant-factor scale gap** above $0.50 n v_{\min}$, **unbounded height $> 2n$**, **no single modulus $q$ admitting a $> 50\%$ slow-excised core**, and **high additive energy** (defeating lacunary dispersion sieves).

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-universal-scale-split-excision-b2-b4-lrc/check_universal_scale_split_excision_b2_b4_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `0.55s`, plus `25/25` repository tests).
