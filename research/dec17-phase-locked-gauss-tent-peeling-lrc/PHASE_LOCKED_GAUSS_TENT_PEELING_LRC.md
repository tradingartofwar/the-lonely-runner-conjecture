# Phase-Locked Gauss–Tent ($B_2$) Peeling, Convergent $\delta^2 \sum r^{-2}$ Bounds, and the Higher-Order Smooth-Kernel Peak-Density Dichotomy

**Date:** 2026-12-17  
**Branch:** `research/dec17-phase-locked-gauss-tent-peeling-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–4:** `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `0.20s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #70–#73):** `LITERATURE`
- **Very slow multiples $r\varepsilon < 2\delta$ & general arbitrary-$V$ bridge:** `OPEN QUESTION`

---

## 1. Convention and Motivation

We use the repository's standard convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ and full Lonely Runner target $\delta = \frac{1}{n+1}$. For each $v \in V$ we write $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$ and $M_V(t) := \sum_{v \in V} B_v(t)$, where $\|x\| = \min_{m \in \mathbb{Z}} |x - m|$.

In PR #72 (*Phase-Locked Modular-Interval Peeling*), weighting a phase-locked safe interval $[t_0, t_0 + \varepsilon]$ ($r t_0 \in \mathbb{Z}$ for all $r \in R_q := \{v \in V : q \mid v\}$) by the flat uniform measure yielded the sharp first-order remainder bound
$$\mathbb{E}_{\mathrm{unif}}\big[B_r(\delta)\big] \le 2\delta + \frac{\delta(1 - 2\delta)}{r\varepsilon}.$$
While $2\times$ sharper than generic unaligned interval averaging, its $\sum_{r \in R_q} r^{-1}$ harmonic tail diverges logarithmically with $|R_q|$ and forces a scale gap between $S_q$ and $R_q$ on dense interleaved speed sets.

This note upgrades flat uniform peeling to **Phase-Locked Gauss–Tent ($B_2$) Peeling** and analyzes the higher-order $C^{k-1}$ kernel hierarchy (`Beta(3, 3)` and Cubic $B$-Spline $B_4$). Two structural phenomena emerge:

1. **Second-Order Convergent Peeling (Theorems 1, 2, 4):** Replacing the flat density by the symmetric tent density $w_{\mathrm{tent}}$ and integrating by parts twice against the 1-periodic even potential $\Phi_2'' = B_1 - 2\delta$ collapses the global excess from $\frac{\delta(1-2\delta)}{r\varepsilon}$ to the exact zero-slack bound $\frac{2\delta^2(1-2\delta)}{(1+2\delta)(r\varepsilon)^2}$, replacing the divergent harmonic tail $\sum r^{-1}$ with a **convergent** $\delta^2 \sum r^{-2}$ tail (and eliminating the $2\delta$ main term identically on $2\delta \le r\varepsilon \le 1-\delta$).
2. **Smooth-Kernel Peak-Density Dichotomy (Theorem 3):** Higher-order endpoint vanishing ($w(x) = O(x^{k-1})$) dramatically sharpens the sub-period regime $u \le 1-\delta$ (`Beta(3,3)` cuts $u=1$ mass $20.5\times$ below Tent; `B_4` cuts it $1{,}913\times$), **but** at $u = 2$ every symmetric unimodal kernel satisfies $\mathbb{E}_w[B_r(\delta)] = w(\tfrac{1}{2})\delta + o(\delta)$. Thus $w(\tfrac{1}{2}) \le 2$ is a sharp global threshold: `B_4` ($w_{B_4}(\tfrac{1}{2}) = \tfrac{8}{3} > 2$) overshoots $2\delta$ by $+\tfrac{2}{3}\delta$ right at $u = 2$, `Beta(3,3)` ($w(\tfrac{1}{2}) = \tfrac{15}{8} < 2$) stays strictly below $2\delta$ at $u = 2$ with $O(\delta/u^3)$ global excess, and `Tent` ($w(\tfrac{1}{2}) = 2$) is the unique kernel among the three achieving simultaneous $O(\delta^2)$ and $O(u^{-2})$ excess globally across all $u > 0$.

---

## 2. Theorem 1 — Exact Phase-Locked Gauss–Tent ($B_2$) Identity, Zero-Slack Supremum, and Sub-Period Law (`HYPOTHESIS` / `REPRODUCED`)

Let $0 < \delta < \frac{1}{2}$, $r \in \mathbb{Z}_{>0}$, $r t_0 \in \mathbb{Z}$, $\varepsilon > 0$, and $u := r\varepsilon > 0$. Equip $[t_0, t_0 + \varepsilon]$ with the symmetric tent ($B_2$) probability density $t = t_0 + \varepsilon x$ ($x \in [0, 1]$),
$$w_{\mathrm{tent}}(x) = \begin{cases} 4x, & 0 \le x \le \frac{1}{2}, \\ 4(1 - x), & \frac{1}{2} \le x \le 1. \end{cases}$$

Define the 1-periodic even second antiderivative $\Phi_2 : \mathbb{R} \to \mathbb{R}$ by $\Phi_2(s + 1) = \Phi_2(s)$ and, for $s \in [0, 1]$,
$$\Phi_2(s) = \begin{cases} \dfrac{1 - 2\delta}{2} s^2, & 0 \le s \le \delta, \\[6pt] \delta s(1 - s) - \dfrac{\delta^2}{2}, & \delta \le s \le 1 - \delta, \\[6pt] \dfrac{1 - 2\delta}{2} (1 - s)^2, & 1 - \delta \le s \le 1. \end{cases}$$

**Theorem 1.** For every $\delta \in (0, \frac{1}{2})$ and every $u = r\varepsilon > 0$:
1. **Exact Potential Identity:**
   $$\mathbb{E}_{w_{\mathrm{tent}}}\big[B_r(\delta)\big] = 2\delta + \frac{4}{u^2}\Big(\Phi_2(u) - 2\Phi_2(u/2)\Big).$$
2. **Exact Zero-Slack Global Supremum:**
   $$\mathbb{E}_{w_{\mathrm{tent}}}\big[B_r(\delta)\big] \le 2\delta + \frac{2\delta^2(1 - 2\delta)}{(1 + 2\delta)\, u^2},$$
   with exact equality attained at every $u = 2m + \frac{2\delta}{1 + 2\delta}$ ($m \in \mathbb{Z}_{\ge 0}$) and $u = 2m - \frac{2\delta}{1 + 2\delta}$ ($m \in \mathbb{Z}_{\ge 1}$).
3. **Exact Sub-Period Closed Forms (when $\delta \le \frac{1}{3}$):**
   $$\mathbb{E}_{w_{\mathrm{tent}}}\big[B_r(\delta)\big] = \begin{cases} 1, & 0 < u \le \delta, \\[4pt] 1 - 2\left(1 - \dfrac{\delta}{u}\right)^2, & \delta \le u \le 2\delta, \\[6pt] \dfrac{2\delta^2}{u^2}, & 2\delta \le u \le 1 - \delta. \end{cases}$$
   In addition, $\mathbb{E}_{w_{\mathrm{tent}}}[B_r(\delta)]\big|_{u = 2} = 2\delta$ identically for all $\delta \in (0, \frac{1}{2})$.

### Proof of Theorem 1 (`HYPOTHESIS`)

*Part 1 (Two-step integration by parts).* Since $r t_0 \in \mathbb{Z}$, $B_r(t_0 + \varepsilon x) = \mathbf{1}_{\|u x\| < \delta}$. Let $g(s) := \mathbf{1}_{\|s\| < \delta} - 2\delta$, which is 1-periodic, even, and mean-zero. Its 1-periodic odd antiderivative $\Phi_1(s) := \int_0^s g(\tau)\,d\tau$ satisfies $\Phi_1(0) = \Phi_1(1) = 0$ and $\int_0^1 \Phi_1(\tau)\,d\tau = 0$, so $\Phi_2(s) := \int_0^s \Phi_1(\tau)\,d\tau$ is $C^1$, 1-periodic, even, with $\Phi_2(0) = 0$, matching the piecewise formula above. Splitting $\int_0^1 w_{\mathrm{tent}}(x) g(ux)\,dx$ at $x = \frac{1}{2}$ and integrating by parts twice on each half:
$$\int_0^{1/2} 4x g(ux)\,dx = \frac{2}{u}\Phi_1(u/2) - \frac{4}{u^2}\big(\Phi_2(u/2) - \Phi_2(0)\big),$$
$$\int_{1/2}^1 4(1-x) g(ux)\,dx = -\frac{2}{u}\Phi_1(u/2) + \frac{4}{u^2}\big(\Phi_2(u) - \Phi_2(u/2)\big).$$
Summing cancels $\pm \frac{2}{u}\Phi_1(u/2)$ and uses $\Phi_2(0) = 0$, yielding Part 1.

*Part 2 (Exact piecewise maximization).* Let $\Delta(u) := \Phi_2(u) - 2\Phi_2(u/2)$. Since $\Phi_2$ is 1-periodic and even, $\Delta$ is 2-periodic and satisfies $\Delta(2 - u) = \Delta(u)$, so $\sup_{u > 0} \Delta(u) = \max_{u \in [0, 1]} \Delta(u)$. Set $y = u/2 \in [0, \frac{1}{2}]$.
- *Case A ($\delta \le \frac{1}{3}$, so $0 < \frac{\delta}{2} < \delta \le \frac{1-\delta}{2} < \frac{1}{2}$):*
  1. $y \in [0, \frac{\delta}{2}]$: $\Delta(2y) = (1-2\delta)y^2$, increasing to $\frac{1-2\delta}{4}\delta^2$.
  2. $y \in [\frac{\delta}{2}, \delta]$: $\Delta(2y) = -(1+2\delta)y^2 + 2\delta y - \frac{\delta^2}{2}$, a strictly concave quadratic whose unique maximum lies at $y_* = \frac{\delta}{1+2\delta} \in (\frac{\delta}{2}, \delta)$ with value
     $$\Delta(2y_*) = \frac{\delta^2}{1 + 2\delta} - \frac{\delta^2}{2} = \frac{\delta^2(1 - 2\delta)}{2(1 + 2\delta)}.$$
  3. $y \in [\delta, \frac{1-\delta}{2}]$: $\Delta(2y) = \frac{\delta^2}{2} - 2\delta y^2$, strictly decreasing from $\Delta(2\delta) \le \Delta(2y_*)$.
  4. $y \in [\frac{1-\delta}{2}, \frac{1}{2}]$: setting $z = 1 - 2y \in [0, \delta]$, $\Delta(2y) = \frac{1-\delta}{2}z^2 - \frac{\delta(1-2\delta)}{2}$, convex in $z$, hence bounded by $\max(\Delta(1-\delta), \Delta(1)) \le \Delta(2y_*)$ (noting $\Delta(1) = -\frac{\delta(1-2\delta)}{2} < 0$).
- *Case B ($\frac{1}{3} < \delta < \frac{1}{2}$, so $\frac{\delta}{2} < \frac{\delta}{1+2\delta} < \frac{1-\delta}{2} < \delta < \frac{1}{2}$):*
  Note $\frac{\delta}{1+2\delta} \le \frac{1-\delta}{2} \iff (2\delta - 1)(\delta + 1) \le 0$, which holds for all $\delta \in (0, \frac{1}{2})$. On $[\frac{\delta}{2}, \frac{1-\delta}{2}]$ the same concave quadratic attains its unique peak $\Delta(2y_*)$. On $[\frac{1-\delta}{2}, \delta]$, $\Delta(2y) = (1-2\delta)(y^2 - 2y + \frac{1}{2})$ is strictly decreasing on $[0, 1]$. On $[\delta, \frac{1}{2}]$, the same convex $z$-branch is bounded by its endpoints.

Multiplying $\Delta(2y_*)$ by $\frac{4}{u^2}$ gives Part 2 with zero slack at $u \equiv \pm \frac{2\delta}{1+2\delta} \pmod 2$.

*Part 3.* Substituting Case A(1)–(3) into Part 1 yields $1$, $1 - 2(1 - \delta/u)^2$, and $2\delta + \frac{4}{u^2}(\frac{\delta^2}{2} - \frac{\delta}{2}u^2) = \frac{2\delta^2}{u^2}$ identically. At $u = 2$, $\Delta(2) = \Phi_2(2) - 2\Phi_2(1) = 0$. $\square$

---

## 3. Theorem 2 & Theorem 4 — Convergent $\delta^2 \sum r^{-2}$ Peeling and Exact Telescoping Tail Bounds (`HYPOTHESIS` / `REPRODUCED`)

Let $q \in \mathbb{Z}_{\ge 2}$, $a \in \{1, \dots, q-1\}$, $S_q = \{v \in V : q \nmid v\}$, $R_q = \{v \in V : q \mid v\}$. Suppose $t_0 = \frac{a}{q}$ has positive safe right (or left) clearance $\varepsilon > 0$ for all $v \in S_q$:
$$\varepsilon_q^+(a) := \min_{v \in S_q} \frac{1 - \delta - \frac{(va) \bmod q}{q}}{v} > 0 \qquad \text{(requiring } \frac{(va) \bmod q}{q} \ge \delta \text{ for all } v \in S_q\text{)}.$$

**Theorem 2 (Convergent Phase-Locked Gauss–Tent Peeling).** If
$$2\delta |R_q| + \frac{2\delta^2(1 - 2\delta)}{(1 + 2\delta)\,\varepsilon^2}\sum_{r \in R_q} \frac{1}{r^2} < 1,$$
then $\mathbb{E}_{w_{\mathrm{tent}}}[M_V(\delta)] < 1$ on $[t_0, t_0 + \varepsilon]$, and hence $V$ satisfies full LRC at $\delta = \frac{1}{n+1}$ with strictly positive $w_{\mathrm{tent}}$-measure inside $(t_0, t_0 + \varepsilon)$.

*Corollary 2A (Gauss–Tent Parity-Split Theorem, $q = 2$, $t_0 = \frac{1}{2}$).* Write $V = V_{\mathrm{odd}} \sqcup V_{\mathrm{even}}$ and $M_{\mathrm{odd}} = \max(V_{\mathrm{odd}})$, so $\varepsilon = \frac{1 - 2\delta}{2 M_{\mathrm{odd}}}$. If
$$\frac{2|V_{\mathrm{even}}|}{n + 1} + \frac{2\delta^2 M_{\mathrm{odd}}^2}{1 - 4\delta^2}\sum_{m \in V_{\mathrm{even}}/2} \frac{1}{m^2} < 1,$$
then $V$ satisfies full LRC.

**Theorem 4 (Exact Telescoping Distinct-Multiple Tail Bound).** Write $R_q = \{q m_1, \dots, q m_s\}$ with distinct integers $m_1 < m_2 < \dots < m_s$. Since $m_j \ge m_1 + j - 1$ and $\frac{1}{j^2} < \frac{1}{(j - 1/2)(j + 1/2)} = \frac{1}{j - 1/2} - \frac{1}{j + 1/2}$ for every $j \ge 1$,
$$\sum_{r \in R_q} \frac{1}{r^2} \le \frac{1}{q^2}\sum_{j = m_1}^{m_1 + s - 1} \frac{1}{j^2} < \frac{1}{q^2}\left(\frac{1}{m_1 - \frac{1}{2}} - \frac{1}{m_1 + s - \frac{1}{2}}\right) < \frac{1}{q^2\left(m_1 - \frac{1}{2}\right)}.$$
Consequently, for $s < \frac{n+1}{2}$, full LRC holds whenever
$$m_1 > \frac{1}{2} + \frac{2\delta^2(1 - 2\delta)}{(1 + 2\delta)(1 - 2\delta s)\, q^2 \varepsilon^2},$$
**independently of the number $s$ of multiples** (completely removing PR #72's $\ln s$ harmonic divergence). For example, at $q = 2$ with $M_{\mathrm{odd}} \le 2n + 1$ and $s \le 0.45n$, a **fixed $O(1)$ threshold $m_1 = 82$** certifies full LRC for all $n \ge 200$ (`Check 4` verifies $n = 200, 500, 1000$ where PR #72's flat bound grows to `2.38`, `3.55`, `4.65`).

### Verified Zero-Scale-Gap / Interleaved Certifications (`Check 2` & `Check 5`, `REPRODUCED`)

All benchmarks below have $n = 100$ ($\delta = \frac{1}{101}$), exact pure-`Fraction` bounds, and independently verified rational lonely-time witnesses $t_* \in (t_0, t_0 + \varepsilon)$:

| Benchmark ($n = 100$) | $q$ | $|R_q|$ | Phase span $[u_{\min}, u_{\max}]$ | PR #72 Flat UB | PR #74 Tent UB | Exact Tent | Witness $\min\|vt_*\|$ |
|---|---:|---:|---|---:|---:|---:|---:|
| `Interleaved-n100-q2-NegGap` | 2 | 35 | $[0.114, 0.372]$ | `2.2610` (>1) | **`0.8521`** (<1) | `0.1655` | `0.061939` |
| `HighHeight-n100-q2-Interleaved` | 2 | 35 | $[0.176, 0.180]$ | `2.6005` (>1) | **`0.9011`** (<1) | `0.2164` | `0.093159` |
| `HighHeight-n100-q3-Interleaved` | 3 | 32 | $[0.204, 0.207]$ | `2.1468` (>1) | **`0.7768`** (<1) | `0.1489` | `0.106821` |
| `HighHeight-n100-q5-Interleaved` | 5 | 32 | $[0.171, 0.174]$ | `2.4332` (>1) | **`0.8361`** (<1) | `0.2107` | `0.090504` |
| `MultiPeriod-n100-q2-uAbove1` | 2 | 44 | $[1.028, 1.070]$ | `1.2783` (>1) | **`0.8788`** (<1) | `0.1628` | `0.270950` |
| `Prime101-MissingBlock-n100` | 101 | 30 | $[0.202, 0.208]$ | `2.0139` (>1) | **`0.7285`** (<1) | `0.1399` | `0.009902` |

---

## 4. Theorem 3 — Higher-Order Smooth-Kernel Hierarchy & Peak-Density Dichotomy (`HYPOTHESIS` / `REPRODUCED`)

Consider two smooth symmetric probability densities on $[0, 1]$ with higher-order vanishing at $x = 0, 1$:
- **`Beta(3, 3)`:** $w_{\mathrm{Beta}(3,3)}(x) = 30 x^2 (1-x)^2$, CDF $F_{\mathrm{Beta}(3,3)}(x) = 10x^3 - 15x^4 + 6x^5$, peak $w_{\mathrm{Beta}(3,3)}(\frac{1}{2}) = \frac{15}{8} = 1.875 < 2$.
- **Cubic $B$-Spline ($B_4$, $C^2$ everywhere):** 4-fold convolution of $\mathbf{1}_{[0, 1/4]}$ scaled to $[0, 1]$, with $F_{B_4}(x) = \frac{32}{3}x^4$ on $[0, \frac{1}{4}]$ and peak $w_{B_4}(\frac{1}{2}) = \frac{8}{3} \approx 2.667 > 2$.

**Theorem 3 (Sub-Period Dominance vs. Peak-Density Dichotomy).**
1. **Exact Sub-Period Hierarchy ($\delta \le u \le 1 - \delta$):** Since $\{x \in [0, 1] : \|ux\| < \delta\} = [0, \delta/u)$, every probability density $w$ with CDF $F_w$ satisfies $\mathbb{E}_w[B_r(\delta)] = F_w(\delta/u)$ identically:
   - `Tent (B_2)` ($u \ge 2\delta$): $2(\delta/u)^2$.
   - `Beta(3, 3)`: $10(\delta/u)^3 - 15(\delta/u)^4 + 6(\delta/u)^5$.
   - `Cubic B_4` ($u \ge 4\delta$): $\frac{32}{3}(\delta/u)^4$.
   At $u = 1, \delta = \frac{1}{101}$ (`Check 3A`), `Beta(3, 3)` is **`20.5x`** smaller than Tent (`1.912e-5` vs `3.921e-4`), and `B_4` is **`1,913x`** smaller than Tent (`2.050e-7`).
2. **Exact $u = 2$ Peak-Density Identities ($0 < \delta \le \frac{1}{2}$):**
   $$\mathbb{E}_{B_2}[B_r(\delta)]\Big|_{u=2} = 2\delta,$$
   $$\mathbb{E}_{\mathrm{Beta}(3,3)}[B_r(\delta)]\Big|_{u=2} = \frac{15}{8}\delta + \frac{5}{4}\delta^3 - \frac{15}{8}\delta^4 + \frac{3}{4}\delta^5 < 2\delta \quad (\forall\,\delta < \tfrac{1}{\sqrt{10}}),$$
   $$\mathbb{E}_{B_4}[B_r(\delta)]\Big|_{u=2} = \frac{8}{3}\delta - \frac{16}{3}\delta^3 + \frac{16}{3}\delta^4 = 2\delta + \frac{2}{3}\delta - O(\delta^3) > 2\delta.$$
   More generally, for any symmetric unimodal density $w$ with $w(0) = w(1) = 0$, $\lim_{\delta \to 0^+} \delta^{-1}\mathbb{E}_w[B_r(\delta)]|_{u=2} = w(\frac{1}{2})$, establishing $w(\frac{1}{2}) \le 2$ as a sharp necessary condition to avoid first-order $O(\delta)$ overshoot at $u = 2$.
3. **Three-Way Separation (`Check 3D` & `Check 3E`, `REPRODUCED`):**
   - On `LowU-n100-q2-BetaB4` ($u \in [0.055, 0.079]$): `Flat = 4.4609` (>1), `Tent = 1.3417` (>1), **`Beta(3,3) = 0.7995`** (<1), **`B_4 = 0.1673`** (<1).
   - On `MixedRegime-n100-q2-BetaOnly` (`38` runners near $u = 2$ plus `7` near $u = 0.07$): `Tent = 1.0379` (>1), `B_4 = 1.0358` (>1, killed by $u = 2$ overshoot!), **`Beta(3,3) = 0.8690`** (<1, unique winner!).

---

## 5. Honest Boundaries & Open Questions (`REPRODUCED` / `OPEN QUESTION`)

1. **Very Slow Multiples ($r\varepsilon < 2\delta$, `Check 6A`):** When $u \le \delta$, $B_r \equiv 1$ identically on $[t_0, t_0 + \varepsilon]$, so $\mathbb{E}_w[B_r(\delta)] = 1$ for *every* probability kernel $w$ supported on $[t_0, t_0 + \varepsilon]$. Even at $u = 1.5\delta$, all four kernels (`Flat`, `Tent`, `Beta(3,3)`, `B_4`) exceed `0.77`.
2. **Global Excess Order of Smooth Kernels (`Check 6B`):** While `Tent` achieves simultaneous $O(\delta^2/u^2)$ globally via exact cancellation of its three distributional atoms $4\delta_0 - 8\delta_{1/2} + 4\delta_1$, smooth $C^1$ kernels (`Beta(3,3)`, `B_4`) have global excess $\Theta(\delta / u^k)$ (verified at $u = \frac{23}{4}$ for `Beta(3,3)`: $+0.7639\,\delta/u^3$, and at $u = 2$ for `B_4`: $+0.6661\,\delta$).
3. **Tight Sets ($g = 0$, `Check 6C`):** On Tight Wills $V = \{1, \dots, 20\}$ at $q = 2, a = 1$, $\varepsilon = \frac{1}{42}$ so $r = 2$ has $u = 2\varepsilon = \frac{1}{21} = \delta$, forcing $\mathbb{E}_w[B_2] = 1$ for every continuous kernel on $I_2$. Such tight instances require discrete Ramanujan–totient measures $\nu_{n+1}^*$ (PR #70, here $t = \frac{1}{21}$).
4. **Open Question (`OPEN QUESTION`):** Can a modulus-selection theorem guarantee that *every* arbitrary speed set $V$ admits either (a) a discrete Ramanujan–totient modulus $q$ (PR #70) or near-miss shift (PR #73), or (b) a modulus $q$ whose slow-multiple count $\{r \in R_q : r\varepsilon < 2\delta\}$ is empty (or peeled away) so that Phase-Locked Gauss–Tent / `Beta(3,3)` peeling closes the remaining multiples?

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-phase-locked-gauss-tent-peeling-lrc/check_phase_locked_gauss_tent_peeling_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and arbitrary-precision `int` arithmetic with zero floating-point trust (`6/6` checks pass in `0.20s`, plus `25/25` repository tests).
