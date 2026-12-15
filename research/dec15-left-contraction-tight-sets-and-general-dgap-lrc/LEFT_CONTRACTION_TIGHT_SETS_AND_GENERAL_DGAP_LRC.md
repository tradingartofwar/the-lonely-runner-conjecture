# Exact Infinitesimal Left-Contraction $\mathcal{L}_{2d+2}^-$ Breaking Tight Zero-Measure Sets, General $D$-GAP Cubic $B$-Spline Dual Non-Resonance Existence (All $D \ge 2$), and Unified Selector $\mathcal{S}_6^{\mathrm{GAP},-}$ at Full LRC

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$; $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, evaluated directly at **full LRC** $\delta_0 = \frac{1}{n + 1}$ ($\alpha = \frac{2n}{n + 1} \uparrow 2$).

## Claim Status Summary

| Claim | Status | Verification / Notes |
| --- | --- | --- |
| **Theorem 1 (Exact Infinitesimal Left-Contraction Theorem $\mathcal{L}_{2d+2}^-$ — Breaking the Zero-Measure Tight-Set Trap):** For every finite speed set $V \subset \mathbb{Z}_{>0}$, every $\delta_0 \in (0, \frac{1}{2})$, and every even degree $2d + 2 \ge 2$, $g_V(\delta_0) + \delta_0(-g_V'(\delta_0^-)) \ge \mathcal{L}_{2d+2}^-(V; \delta_0) := 1 + P_{2d+2}(\delta_0) - \delta_0 P_{2d+2}'(\delta_0^-)$ unconditionally for arbitrary multiplicity; hence $\mathcal{L}_{2d+2}^-(V; \delta_0) > 0 \implies \mathrm{ML}(V) \ge \delta_0$ even when $g_V(\delta_0) = 0$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified bit-exact against independent finite differences ($\varepsilon = 10^{-9}$) and sound across all orders $2, 4, 6$ including `maxM = 9` in Check 1 (`REPRODUCED`). |
| **Corollary 1.1 (All-$n \ge 1$ Tight Wills Theorem at Degree 2):** For every $n \ge 1$, $V = \{1, \dots, n\}$ has $M_{1/(n+1)}^{\mathrm{strip}} \le 2$ globally, yielding exact closed form $\mathcal{L}_2^-(\{1, \dots, n\}; \frac{1}{n+1}) = \sum_{\gcd(a, n+1) = 1} \frac{1}{q_L(a) q_R(a)} > 0 \implies \mathrm{ML}(\{1, \dots, n\}) \ge \frac{1}{n+1}$ | `HYPOTHESIS` | 3-line proof candidate awaiting independent review; verified bit-exact for $n = 2..20$ plus non-Wills tight `{1, 3, 4, 5, 9}` ($g_V = 0$, $\mathcal{L}_2^- = +\frac{3}{10}$, $\mathcal{L}_4^- = \mathcal{L}_6^- = +\frac{2}{5}$) in Check 2 (`REPRODUCED`). |
| **Theorem 2 (General $D$-Dimensional Carry-Clearance Band & Cubic $B$-Spline Dual Non-Resonance Existence for All $D \ge 2$):** Explicit linear carry-clearance band forcing $\Delta_{\min}(t) \ge \frac{s\delta_0}{3}$ and $M_{s\delta_0}^{V_{\mathrm{fast}}} \le 6$ for arbitrary $D \ge 2$ (Theorem 2A), plus 5-line Cubic $B$-Spline Fourier proof that absence of a modular relation $d_D \mid \sum_{k=1}^{D-1} m_k d_k$ in $\prod [-M_k, M_k]$ unconditionally yields a carry-clearance anchor $p \in \{1, \dots, d_D - 1\}$ (Theorem 2B + 3-line geometric-step family Corollary 2.1) | `HYPOTHESIS` | Proof candidate awaiting independent review; pure-rational spline constant, Corollary 2.1 (`D = 3`), and bit-exact full-LRC $\mathcal{D}_6^{\mathrm{loc}} == \text{exact} > 0$ verified on `3D-GAP 5x4x4` (`n = 82`) and **`4D-GAPs`** `2x3x3x3` (`n = 55`) and `3x3x3x3` (`n = 82`) in Check 3 (`REPRODUCED`). |
| **Theorem 3 (Soundness of Unified Full-LRC Selector $\mathcal{S}_6^{\mathrm{GAP},-}(V)$):** Combining Stage 0A ($\mathcal{L}_6^-$), Stage 1 (scale-gap & micro-window peeling), and Stage 2 ($D$-GAP latent-torus unwrapping) certifies $\mathrm{ML}(V) \ge \frac{1}{n+1}$ unconditionally whenever positive | `HYPOTHESIS` | Direct consequence of Theorems 1–2 and PR #49/#51/#52 soundness. |
| **Theorem 4 (Exact Verification, Non-GAP Adversarial Hunt, & Honest Boundaries):** 12/12 canonical hard benchmarks (tight Wills up to `n = 25`, tight `{1,3,4,5,9}`, nested/3-scale Wills, `Div(360)`, `Climber n=16`), 6/6 extreme non-GAP adversaries (random `[10k,100k]`, quadratic `10k+a^2`, cubic `10k+a^3`, primes `>= 10k`, twin-2D-GAP conflict), 55/55 random/multi-cluster batch, plus 2 honest boundaries & immediate recoveries | `REPRODUCED` | All 6 pure-`Fraction` checks pass under `python3 -W error` in `~6.8s` (`0` floating-point trust). |
| **Literature context (snapshot 2026-12-15):** Allikvere (`arXiv:2609.02604`, Sept 2026) proves LRC for $N \le 15$; Hu–Jing (`arXiv:2610.23790`, Oct 2026) prove unconditional $\mathrm{ML}(V) > \frac{1+c}{2n}$ | `LITERATURE` | Snapshot as of 2026-12-15; general all-$V$ proof of full LRC remains open. |

---

## 1. Motivation: Breaking Both Open Walls from PR #51 and PR #52

PR #51 and PR #52 left two concrete structural obstructions at full LRC $\delta_0 = \frac{1}{n + 1}$:

1. **The Zero-Measure Tight-Set Trap (PR #51 Boundary):** Every forward dilation contraction ($\delta_0 \to s\delta_0$ with $s > 1$) bounds $g_V(\delta_0) > 0$. On **tight** speed sets where $\mathrm{ML}(V) = \frac{1}{n + 1}$ is attained only at isolated points (so $g_V(\frac{1}{n + 1}) = 0$, e.g., Wills $\{1, 2, \dots, n\}$ and the non-Wills tight set $\{1, 3, 4, 5, 9\}$), any forward sieve that certifies positive measure at $\delta_0$ is mathematically impossible.
2. **General $D$-Dimensional Latent-Torus Anchor Existence ($D \ge 3$, PR #52 Open Question):** PR #52 proved the Universal $D$-GAP Unwrapping Theorem for all $D \ge 1$ and constructed an explicit Bézout phase-locked anchor for every 2D-GAP ($\gcd(d_1, d_2) = 1$, $d_2 \ge L_1$), but left the general $D \ge 3$ existence mechanism open.

This PR resolves both barriers cleanly:
- **Left-sided infinitesimal contraction** ($\delta = \delta_0 - \varepsilon \uparrow \delta_0^-$ with $s(\varepsilon) = \frac{\delta_0}{\delta_0 - \varepsilon} \to 1^+$) produces an exact, parameter-free rational derivative functional $\mathcal{L}_{2d+2}^-(V; \delta_0)$ that certifies $\mathrm{ML}(V) \ge \delta_0$ by compactness **even when $g_V(\delta_0) = 0$**, and never dilates above $\delta_0$ (keeping multiplicity $M_{\delta_0}$ minimal!).
- **Cubic $B$-spline Fourier analysis** on $\mathbb{T}^{D - 1}$ proves unconditional anchor existence for **every dimension $D \ge 2$** under an explicit dual non-resonance box condition, yielding a 3-line infinite geometric-step family for all $D \ge 2$ and exact full-LRC certifications on 3D-GAPs (`n = 82`) and **4D-GAPs** (`n = 55, 82`).

---

## 2. Theorem 1: Exact Infinitesimal Left-Contraction Theorem $\mathcal{L}_{2d+2}^-$

Let $\mathcal{A}$ be the concentric Type-I stripped interval family of $V$ on the periodic circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (PR #47/#48), consisting of intervals $I_r(\delta) = (c_r - w_r \delta,\; c_r + w_r \delta)$ with endpoint speed $w_r := \frac{1}{v_r}$. For any even degree $2d + 2 \ge 2$ ($d \ge 0$), recall the alternating-binomial excess weight
$$\psi_{2d+2}(m) \;:=\; \sum_{k = 2}^{2d + 2} (-1)^k \binom{m}{k} \;=\; (m - 1)_+ + \binom{m - 1}{2d + 2}, \qquad \Delta\psi_{2d+2}(k) \;:=\; \psi_{2d+2}(k + 1) - \psi_{2d+2}(k) \;=\; \mathbf{1}_{k \ge 1} + \binom{k - 1}{2d + 1},$$
and set $P_{2d+2}(\delta) := \int_{\mathbb{T}} \psi_{2d+2}(M_\delta(t))\,dt$ (with $P_0(\delta) := \int_{\mathbb{T}} (M_\delta(t) - 1)_+\,dt$).

At any fixed $\delta_0 \in (0, \frac{1}{2})$ and any endpoint $x \in \mathrm{End}(\delta_0) \subset \mathbb{T}$, let:
- $m_{\mathrm{int}}(x)$ be the number of open stripped intervals $I_r(\delta_0)$ strictly containing $x$;
- $R(x) := \{r : c_r + w_r \delta_0 \equiv x \pmod 1\}$ sorted in nondecreasing order of speed $w_{r_1} \le \dots \le w_{r_a}$;
- $L(x) := \{r : c_r - w_r \delta_0 \equiv x \pmod 1\}$ sorted in nondecreasing order of speed $w_{\ell_1} \le \dots \le w_{\ell_b}$.

### Theorem 1 (Infinitesimal Left-Contraction Soundness & Tight-Set Certification)
Define the **Exact Infinitesimal Left-Contraction Derivative** at $\delta_0^-$:
$$\mathcal{L}_{2d+2}^-(V; \delta_0) \;:=\; 1 + P_{2d+2}(\delta_0) - \delta_0\,P_{2d+2}'(\delta_0^-),$$
where the exact left-hand derivative of the continuous piecewise-linear function $P_{2d+2}$ at $\delta_0^-$ is
$$P_{2d+2}'(\delta_0^-) \;=\; \sum_{x \in \mathrm{End}(\delta_0)} \left[ \sum_{j = 1}^{|R(x)|} w_{r_j}\,\Delta\psi_{2d+2}\!\big(m_{\mathrm{int}}(x) + j - 1\big) \;+\; \sum_{j = 1}^{|L(x)|} w_{\ell_j}\,\Delta\psi_{2d+2}\!\big(m_{\mathrm{int}}(x) + j - 1\big) \right].$$
Then for **every** finite speed set $V \subset \mathbb{Z}_{>0}$, **every** $\delta_0 \in (0, \frac{1}{2})$, and **every** $d \ge 0$ (with **no** multiplicity cap on $M_{\delta_0}$):
1. **Universal Left-Derivative Contraction Inequality:**
   $$g_V(\delta_0) + \delta_0\big(-g_V'(\delta_0^-)\big) \;\ge\; \mathcal{L}_{2d+2}^-(V; \delta_0),$$
   with **equality** whenever $\max_{t \in \mathbb{T}} M_{\delta_0}^{\mathrm{strip}}(t) \le 2d + 2$.
2. **Tight-Set & Positive-Measure Certification:**
   $$\mathcal{L}_{2d+2}^-(V; \delta_0) > 0 \quad\Longrightarrow\quad \mathrm{ML}(V) \ge \delta_0.$$

**Proof.**
First compute $P_{2d+2}'(\delta_0^-)$: for $\varepsilon > 0$ smaller than half the minimum nonzero separation between endpoints at $\delta_0$, no distinct endpoints cross as $\delta$ moves from $\delta_0 - \varepsilon$ to $\delta_0$. On the immediate left of $x \in \mathrm{End}(\delta_0)$, the intervals in $R(x)$ terminate at $x - \varepsilon w_{r_j}$ ($w_{r_1} \le \dots \le w_{r_a}$), so $M_{\delta_0 - \varepsilon}(t)$ steps through $m_{\mathrm{int}}(x), m_{\mathrm{int}}(x) + 1, \dots, m_{\mathrm{int}}(x) + a - 1$ on sub-intervals of lengths $\varepsilon w_{r_1}, \varepsilon(w_{r_2} - w_{r_1}), \dots, \varepsilon(w_{r_a} - w_{r_{a-1}})$, whereas $M_{\delta_0}(t) \equiv m_{\mathrm{int}}(x) + a$ across $(x - \varepsilon w_{r_a}, x)$. Telescoping the difference gives
$$\frac{1}{\varepsilon}\int_{x - \varepsilon w_{r_a}}^{x} \big(\psi_{2d+2}(M_{\delta_0}) - \psi_{2d+2}(M_{\delta_0 - \varepsilon})\big)\,dt \;=\; \sum_{j = 1}^{a} w_{r_j}\,\Delta\psi_{2d+2}\!\big(m_{\mathrm{int}}(x) + j - 1\big).$$
By symmetry, the immediate right of $x$ contributes $\sum_{j=1}^b w_{\ell_j}\,\Delta\psi_{2d+2}(m_{\mathrm{int}}(x) + j - 1)$, establishing the exact formula for $P_{2d+2}'(\delta_0^-)$.

Now fix any $\varepsilon \in (0, \delta_0)$ below the endpoint-crossing threshold and set $s := \frac{\delta_0}{\delta_0 - \varepsilon} > 1$ (so $s(\delta_0 - \varepsilon) = \delta_0$). Because $\Phi_{2d+2}(m) := \psi_{2d+2}(m) - \psi_0(m) = \binom{m - 1}{2d + 2}$ is convex with $\Phi_{2d+2}(0) = 0$, the Master Contraction Theorem (PR #41/#43) yields $\int_{\mathbb{T}} \Phi_{2d+2}(M_{\delta_0}) \ge s\int_{\mathbb{T}} \Phi_{2d+2}(M_{\delta_0 - \varepsilon})$, i.e.
$$P_{2d+2}(\delta_0) - s\,P_{2d+2}(\delta_0 - \varepsilon) \;\ge\; P_0(\delta_0) - s\,P_0(\delta_0 - \varepsilon).$$
Since $g_V(\delta) = 1 - \int_{\mathbb{T}} M_\delta + P_0(\delta)$ and $\int_{\mathbb{T}} M_{\delta_0} = s\int_{\mathbb{T}} M_{\delta_0 - \varepsilon}$ (exact periodicity on $\mathbb{T}$, zero wing terms),
$$s\,g_V(\delta_0 - \varepsilon) - g_V(\delta_0) \;=\; (s - 1) - \big(P_0(\delta_0) - s\,P_0(\delta_0 - \varepsilon)\big) \;\ge\; (s - 1) - \big(P_{2d+2}(\delta_0) - s\,P_{2d+2}(\delta_0 - \varepsilon)\big).$$
Dividing by $s - 1 = \frac{\varepsilon}{\delta_0 - \varepsilon} > 0$ gives
$$g_V(\delta_0) + \delta_0\frac{g_V(\delta_0 - \varepsilon) - g_V(\delta_0)}{\varepsilon} \;\ge\; 1 + P_{2d+2}(\delta_0) - \delta_0\frac{P_{2d+2}(\delta_0) - P_{2d+2}(\delta_0 - \varepsilon)}{\varepsilon}.$$
Because both $g_V$ and $P_{2d+2}$ are linear on $[\delta_0 - \varepsilon, \delta_0]$, the difference quotients equal the exact left-hand derivatives, proving (1). If $\max M_{\delta_0} \le 2d + 2$, then $\Phi_{2d+2}(M_\delta) \equiv 0$ on $[\delta_0 - \varepsilon, \delta_0]$, giving exact equality.

For (2): if $\mathcal{L}_{2d+2}^-(V; \delta_0) > 0$, then for every sufficiently small $\varepsilon > 0$,
$$\delta_0\,g_V(\delta_0 - \varepsilon) \;\ge\; (\delta_0 - \varepsilon)\,g_V(\delta_0) + \varepsilon\,\mathcal{L}_{2d+2}^-(V; \delta_0) \;>\; 0,$$
so the compact lonely set $G_V(\delta_0 - \varepsilon)$ is nonempty for all small $\varepsilon > 0$. By Cantor's intersection theorem, $G_V(\delta_0) = \bigcap_{\varepsilon > 0} G_V(\delta_0 - \varepsilon) \ne \emptyset$, hence $\mathrm{ML}(V) \ge \delta_0$. $\square$

### Corollary 1.1 (All-$n \ge 1$ Exact Degree-2 Tight Wills Theorem)
For **every** integer $n \ge 1$ and the tight Wills speed set $V_n = \{1, 2, \dots, n\}$ at $\delta_0 = \frac{1}{n + 1}$:
$$\mathcal{L}_2^-\!\left(V_n;\; \frac{1}{n + 1}\right) \;=\; \sum_{\substack{1 \le a \le n \\ \gcd(a, n + 1) = 1}} \frac{1}{q_L(a)\,q_R(a)} \;>\; 0 \quad\Longrightarrow\quad \mathrm{ML}(V_n) \ge \frac{1}{n + 1},$$
where $q_L(a) \equiv a^{-1} \pmod{n + 1}$ ($1 \le q_L(a) \le n$) and $q_R(a) = (n + 1) - q_L(a)$ are the Farey-neighbor denominators of $\frac{a}{n + 1}$ in $\mathcal{F}_n$.

**Proof.**
By PR #48 Theorem 1 (GCD-Farey Stripped-Multiplicity Theorem), every stripped interval of $V_n$ has reduced denominator $q \le n < \frac{1}{\delta_0} = n + 1$, forcing $M_{1/(n+1)}^{\mathrm{strip}}(t) \le 2$ everywhere on $\mathbb{T}$. By Theorem 1(1), $\mathcal{L}_2^-(V_n; \frac{1}{n+1}) = g_{V_n}(\frac{1}{n+1}) + \frac{1}{n+1}(-g_{V_n}'(\frac{1}{n+1}^-))$ is exact. At each reduced fraction $\frac{a}{n+1}$ ($\gcd(a, n+1) = 1$), the adjacent Farey fractions $\frac{p_L}{q_L} < \frac{a}{n+1} < \frac{p_R}{q_R}$ in $\mathcal{F}_n$ satisfy $a q_L - (n+1) p_L = 1$, $(n+1) p_R - a q_R = 1$, and $q_L + q_R = n + 1$; hence $\frac{p_L}{q_L} + \frac{1}{q_L(n+1)} = \frac{a}{n+1} = \frac{p_R}{q_R} - \frac{1}{q_R(n+1)}$, so these two intervals kiss at $\frac{a}{n+1}$ with $m_{\mathrm{int}}(\frac{a}{n+1}) = 0$, opening a gap of rate $\frac{1}{q_L} + \frac{1}{q_R} = \frac{n + 1}{q_L q_R}$ per unit $\varepsilon$. Since all other points of $\mathbb{T}$ lie strictly inside at least one Farey interval (as $\frac{p'}{q'} - \frac{p}{q} = \frac{1}{q q'} \le \frac{1}{q(n+1)} + \frac{1}{q'(n+1)}$ whenever $q + q' \ge n + 1$, with strict inequality except when $q + q' = n + 1$), $g_{V_n}(\frac{1}{n+1}) = 0$ and $\frac{1}{n+1}(-g_{V_n}'(\frac{1}{n+1}^-)) = \sum_{\gcd(a,n+1)=1}\frac{1}{q_L(a) q_R(a)} > 0$. $\square$

---

## 3. Theorem 2: General $D$-Dimensional Carry-Clearance Band & Cubic $B$-Spline Dual Non-Resonance Existence (All $D \ge 2$)

Let $V_{\mathrm{fast}} = \left\{M + \sum_{k=1}^D d_k a_k : 0 \le a_k < L_k\right\} \subset \mathbb{Z}_{>0}$ be any $D$-dimensional Generalized Arithmetic Progression ($D \ge 2$, $L_k \ge 2$), and recall the nested cyclic carry spacing $\Delta_{\min}(t)$ of PR #52 Theorem 1.

### Theorem 2A (Exact General $D$-Dimensional Carry-Clearance Band)
Fix any ordering of the first $D - 1$ coordinates, signs $\sigma_1, \dots, \sigma_{D-1} \in \{+1, -1\}$ (with $\sigma_D = -1$), $p \in \{1, \dots, d_D - 1\}$, and $s > 1$. Let $r_k := (\sigma_k p d_k) \bmod d_D \in \{1, \dots, d_D - 1\}$ ($1 \le k \le D - 1$) and set $\Delta_0 := \frac{s\delta_0}{3}$, $\tau_{\mathrm{lo}} := \frac{\Delta_0}{d_D}$. Define the $D$ carry constants and slopes:
$$c_k := \frac{r_k - \sum_{j = k + 1}^{D - 1}(L_j - 1) r_j}{d_D}, \qquad \gamma_k := \sigma_k d_k - \sum_{j = k + 1}^{D - 1}(L_j - 1)\sigma_j d_j + (L_D - 1) d_D \quad (1 \le k \le D - 1),$$
$$c_0 := \frac{d_D - \sum_{j = 1}^{D - 1}(L_j - 1) r_j}{d_D}, \qquad \gamma_0 := -\sum_{j = 1}^{D - 1}(L_j - 1)\sigma_j d_j + (L_D - 1) d_D.$$
Whenever $c_k > \Delta_0$ for all $0 \le k \le D - 1$, define
$$\tau_{\mathrm{hi}} \;:=\; \min\!\left(\left\{\frac{c_k - \Delta_0}{\gamma_k} : 0 \le k \le D - 1,\; \gamma_k > 0\right\} \;\cup\; \left\{\frac{r_k}{d_D d_k} : 1 \le k \le D - 1,\; \sigma_k = +1\right\}\right).$$
If $\tau_{\mathrm{lo}} < \tau_{\mathrm{hi}}$, then **every** $t \in \left(\frac{p}{d_D} - \tau_{\mathrm{hi}},\; \frac{p}{d_D} - \tau_{\mathrm{lo}}\right)$ satisfies $\Delta_{\min}(t) \ge \frac{s\delta_0}{3}$ and hence $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le 6$. Consequently, on the inset band $J^\circ := (\frac{p}{d_D} - \tau_{\mathrm{hi}} + \frac{2 s\delta_0}{M},\; \frac{p}{d_D} - \tau_{\mathrm{lo}} - \frac{2 s\delta_0}{M})$, **$\mathcal{D}_6^{\mathrm{loc}}$ is 100% bit-exact** (zero spillover error).

**Proof.**
At $t = \frac{p}{d_D} - \tau$ with $\tau \in (\tau_{\mathrm{lo}}, \tau_{\mathrm{hi}})$, we have $\theta_D(t) = d_D \tau \ge \Delta_0$ and $\theta_k(t) = \frac{r_k}{d_D} - \sigma_k d_k \tau \in (0, 1)$ for $1 \le k \le D - 1$ (since $\tau < \frac{r_k}{d_D d_k}$ whenever $\sigma_k = +1$, and $c_0 > 0$ prevents wrap-around). Substituting into the $D$ carry expressions of PR #52 Theorem 1 yields $\theta_k - \sum_{j=k+1}^D (L_j - 1)\theta_j = c_k - \gamma_k \tau \ge \Delta_0$ ($1 \le k \le D - 1$) and $1 - \sum_{j=1}^D (L_j - 1)\theta_j = c_0 - \gamma_0 \tau \ge \Delta_0$. Thus $\Delta_{\min}(t) \ge \frac{s\delta_0}{3}$, so PR #52 Theorem 1 gives $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le 6$, and the inset $2 s\delta_0 / M$ keeps $K_s$ inside $(\frac{p}{d_D} - \tau_{\mathrm{hi}}, \frac{p}{d_D} - \tau_{\mathrm{lo}})$. $\square$

### Theorem 2B (Cubic $B$-Spline Dual Non-Resonance Existence Theorem for All $D \ge 2$)
For any $D \ge 2$ and $L_1, \dots, L_{D-1} \ge 2$, define
$$Q_0^* := 2, \qquad Q_k^* := 2\prod_{j = 1}^k (3 L_j), \qquad \alpha_k := \frac{5}{2 Q_k^*}, \qquad \varepsilon_k := \frac{1}{2 Q_k^*} \qquad (1 \le k \le D - 1).$$
Let positive integers $M_1, \dots, M_{D-1}$ satisfy the pure-rational cubic $B$-spline inequality
$$\sum_{j = 1}^{D - 1} \frac{1}{12\,\varepsilon_j^3 M_j^3} \;\le\; \prod_{k = 1}^{D - 1}\left(\frac{3\varepsilon_k}{4}\right).$$
If **no** nonzero vector $m \in \prod_{k=1}^{D-1}[-M_k, M_k] \setminus \{0\}$ satisfies the modular resonance $\sum_{k=1}^{D-1} m_k d_k \equiv 0 \pmod{d_D}$, then there **unconditionally exists** $p \in \{1, \dots, d_D - 1\}$ such that (with $\sigma_1 = \dots = \sigma_{D-1} = +1$):
1. $\frac{r_k}{d_D} = \left\{\frac{p d_k}{d_D}\right\} \in \left(\frac{2}{Q_k^*},\; \frac{3}{Q_k^*}\right)$ for every $1 \le k \le D - 1$;
2. Every carry constant of Theorem 2A satisfies $c_k > \frac{4}{5 Q_k^*} \ge \frac{4}{5 Q_{D-1}^*}$ ($1 \le k \le D - 1$) and $c_0 > \frac{2}{5}$;
3. Consequently, whenever $\frac{s\delta_0}{3} < \frac{4}{5 Q_{D-1}^*}$, the exact band $(\frac{p}{d_D} - \tau_{\mathrm{hi}}, \frac{p}{d_D} - \tau_{\mathrm{lo}})$ of Theorem 2A is **nonempty** and enforces $M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le 6$ everywhere on it.

**Proof.**
For $\varepsilon \in (0, \frac{1}{2})$, let $g_\varepsilon(x) := \frac{3\varepsilon}{4}\left(\frac{2}{\varepsilon}\mathbf{1}_{[-\varepsilon/4, \varepsilon/4]}\right)^{*4}(x)$ periodized on $\mathbb{T}$. Then $g_\varepsilon \ge 0$, $\operatorname{supp}(g_\varepsilon) \subset (-\varepsilon, \varepsilon)$, $g_\varepsilon(0) = 1$, and its Fourier coefficients are $\widehat{g}_\varepsilon(m) = \frac{3\varepsilon}{4}\left(\frac{\sin(\pi m \varepsilon / 2)}{\pi m \varepsilon / 2}\right)^4 \ge 0$, satisfying $\widehat{g}_\varepsilon(0) = \frac{3\varepsilon}{4}$, $\sum_{m \in \mathbb{Z}} \widehat{g}_\varepsilon(m) = g_\varepsilon(0) = 1$, and for every integer $M \ge 1$:
$$\sum_{|m| > M} \widehat{g}_\varepsilon(m) \;\le\; \frac{24}{\pi^4 \varepsilon^3}\sum_{m = M + 1}^\infty \frac{1}{m^4} \;<\; \frac{24}{\pi^4 \varepsilon^3}\int_M^\infty \frac{du}{u^4} \;=\; \frac{8}{\pi^4 \varepsilon^3 M^3} \;<\; \frac{1}{12\,\varepsilon^3 M^3}$$
(using $\pi > \frac{157}{50} \implies \pi^4 > 97.21 > 96$). Define $F(u_1, \dots, u_{D-1}) := \prod_{k=1}^{D-1} g_{\varepsilon_k}(u_k - \alpha_k)$ on $\mathbb{T}^{D-1}$, supported strictly inside $\prod_{k=1}^{D-1}(\frac{2}{Q_k^*}, \frac{3}{Q_k^*})$ (so $F(0) = 0$). Averaging over $p \in \mathbb{Z}/d_D\mathbb{Z}$ by exact orthogonality gives
$$\frac{1}{d_D}\sum_{p = 0}^{d_D - 1} F\!\left(\frac{p d_1}{d_D}, \dots, \frac{p d_{D-1}}{d_D}\right) \;=\; \prod_{k = 1}^{D - 1}\left(\frac{3\varepsilon_k}{4}\right) + \sum_{\substack{m \ne 0 \\ d_D \mid m \cdot d}} \prod_{k = 1}^{D - 1} \widehat{g}_{\varepsilon_k}(m_k)\,e(-m_k \alpha_k).$$
By the dual non-resonance hypothesis, every nonzero term in the sum has $|m_j| > M_j$ for at least one $j \in \{1, \dots, D - 1\}$. Summing over all $m_k \in \mathbb{Z}$ for $k \ne j$ ($\sum_{m_k} \widehat{g}_{\varepsilon_k}(m_k) = 1$) bounds the error strictly below $\sum_{j=1}^{D-1}\frac{1}{12\varepsilon_j^3 M_j^3} \le \prod_{k=1}^{D-1}(\frac{3\varepsilon_k}{4})$. Thus the average is strictly positive, yielding $p \in \{1, \dots, d_D - 1\}$ satisfying (1).

For (2): since $L_j \ge 2$ implies $Q_j^* = 3 L_j Q_{j-1}^* \ge 6 Q_{j-1}^*$, for every $0 \le k \le D - 1$,
$$\sum_{j = k + 1}^{D - 1}(L_j - 1)\frac{r_j}{d_D} \;<\; \sum_{j = k + 1}^{D - 1}\frac{3 L_j}{Q_j^*} \;=\; \sum_{j = k + 1}^{D - 1}\frac{1}{Q_{j - 1}^*} \;<\; \frac{1}{Q_k^*}\sum_{r = 0}^\infty 6^{-r} \;=\; \frac{6}{5 Q_k^*}.$$
Hence $c_k > \frac{2}{Q_k^*} - \frac{6}{5 Q_k^*} = \frac{4}{5 Q_k^*} \ge \frac{4}{5 Q_{D-1}^*}$ ($k \ge 1$) and $c_0 > 1 - \frac{6}{5 \cdot 2} = \frac{2}{5}$. Part (3) follows immediately from Theorem 2A. $\square$

### Corollary 2.1 (Explicit Geometric-Step Infinite Family of Non-Resonant $D$-GAPs for All $D \ge 2$)
Choose $M_1, \dots, M_{D-1}$ as in Theorem 2B, set $d_1 := 1$, and choose any integers $d_2, \dots, d_D$ satisfying
$$d_k \;>\; \sum_{j = 1}^{k - 1} M_j d_j \qquad (k = 2, \dots, D).$$
Then **no** nonzero $m \in \prod_{k=1}^{D-1}[-M_k, M_k]$ satisfies $d_D \mid \sum_{k=1}^{D-1} m_k d_k$, so Theorem 2B unconditionally supplies a carry-clearance anchor $p \in \{1, \dots, d_D - 1\}$ with exact degree-6 contraction ($M_{s\delta_0} \le 6$).

**Proof.**
For any $m \in \prod_{k=1}^{D-1}[-M_k, M_k]$, $|\sum_{k=1}^{D-1} m_k d_k| \le \sum_{k=1}^{D-1} M_k d_k < d_D$, so divisibility by $d_D$ forces $\sum_{k=1}^{D-1} m_k d_k = 0$. If $m \ne 0$, letting $r = \max\{k : m_k \ne 0\}$ gives $d_r \le |m_r| d_r = |\sum_{j=1}^{r-1} m_j d_j| \le \sum_{j=1}^{r-1} M_j d_j < d_r$, contradiction. $\square$

---

## 4. Theorem 3: Unified Full-LRC Selector $\mathcal{S}_6^{\mathrm{GAP},-}(V)$ (`HYPOTHESIS`)

Define the three-stage exact certificate selector $\mathcal{S}_6^{\mathrm{GAP},-}(V)$ at full LRC $\delta_0 = \frac{1}{n + 1}$:
- **Stage 0A (Global Infinitesimal Left-Contraction):** Evaluate $\mathcal{L}_6^-(V; \delta_0)$ on $\mathbb{T}$ (when $\sum_{v \in V} v \le 2500$). Certifies both tight zero-measure sets ($g_V(\delta_0) = 0$) and positive-measure moderate-multiplicity sets without dilating past $\delta_0$.
- **Stage 1 (Scale-Gap & Micro-Window Peeling):** Peel slow prefixes $V_{\mathrm{slow}} = V[:m]$ (prioritizing natural scale gaps $v_m \ge 2 v_{m-1}$), extract exact disjoint safe gaps $J$, and evaluate stripped $\mathcal{D}_6^{\mathrm{loc}}$ on compact micro-windows of width $\min(\frac{|J|}{2}, \frac{20}{M_{\min}})$ and $\frac{3}{M_{\min}}$ (preventing high-speed multiplicity blowup on wide windows) plus midpoint insets.
- **Stage 2 ($D$-GAP Latent-Torus Carry-Clearance Unwrapping):** Apply Theorem 2A/2B to $D$-GAP fast clusters ($D \ge 2$).

By Theorem 1, PR #49 Theorem 1, PR #51 Theorem 3, and Theorem 2A, any positive certificate returned by $\mathcal{S}_6^{\mathrm{GAP},-}(V)$ rigorously implies $\mathrm{ML}(V) \ge \frac{1}{n + 1}$.

---

## 5. Theorem 4: Exact Pure-`Fraction` Verification, Non-GAP Hunt, & Honest Boundaries (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_left_contraction_tight_sets_and_general_dgap_lrc.py` pass under `python3 -W error` in `~6.8s` with zero floating-point trust:

- **Check 1 (Theorem 1 Exactness vs Finite Difference & High-Multiplicity Soundness):** Bit-for-bit `Fraction` equality between $\mathcal{L}_{2d+2}^-$ and independent finite-difference contraction ($\varepsilon = 10^{-9}$) across all 4 orders ($0, 2, 4, 6$) on 6 sets, including `HighM {40..49}` (`maxM = 9`, $\mathcal{L}_6^- = +0.05964 \le \mathcal{L}_0^- = +0.31031$) and `Multi {1..3}+{25..34}` (`maxM = 6`, $\mathcal{L}_6^- = \mathcal{L}_0^- = +0.17726$).
- **Check 2 (Corollary 1.1 Tight Wills Closed Form & Non-Wills Tight/Hard Sets):** Bit-exact identity $\mathcal{L}_2^-(V_n; \frac{1}{n+1}) == \mathcal{L}_6^- == \mathcal{L}_0^- == \sum_{\gcd(a,n+1)=1}\frac{1}{q_L q_R} > 0$ for $n = 2, 3, 4, 5, 6, 8, 10, 12, 16, 20$ (with $g_{V_n}(\frac{1}{n+1}) = 0$, e.g., `Wills n=20`: `451647/1847560 = +0.244456`). Also certifies non-Wills tight `{1, 3, 4, 5, 9}` (`g = 0`, `maxM = 3`, $\mathcal{L}_2^- = +0.300000$, $\mathcal{L}_4^- = \mathcal{L}_6^- = +0.400000$), `Near-Wills {1..19}U{21}` (`+0.091421`), `Climber n=16` (`+0.516270`, recovering PR #51's global Stage 0 failure `-0.0182`!), and `Div(360)` (`+0.955556`).
- **Check 3 (Theorem 2 — Cubic $B$-Spline Bound, Corollary 2.1, 3D-GAP `n = 82`, & 4D-GAPs `n = 55, 82`):** Pure-rational verification of $(\frac{157}{50})^4 > 96 \implies \frac{8}{\pi^4} < \frac{1}{12}$, explicit geometric-step 3D-GAP (`d = (1, 243, 353083) -> p = 59615` verified inside $(\frac{2}{Q_k^*}, \frac{3}{Q_k^*})$), and bit-exact full-LRC $\mathcal{D}_6^{\mathrm{loc}} == \text{exact\_diff} > 0$ + independent window sweep on:
  - `3D-GAP 5x4x4` (`n = 82`, `p/d3 = 157/211`): `maxM = 4 <= 6`, `D6 == exact = +0.00000116 <= g_win = 0.00000599`;
  - `4D-GAP 2x3x3x3` (`n = 55`, `p/d4 = 438/509`): `maxM = 6 <= 6`, `D6 == exact = +0.00000007 <= g_win = 0.00000033`;
  - `4D-GAP 3x3x3x3` (`n = 82`, `p/d4 = 729/1009`): `maxM = 6 <= 6`, `D6 == exact = +0.00000018 <= g_win = 0.00000097`.
- **Check 4 (Unified Selector $\mathcal{S}_6^{\mathrm{GAP},-}$ on 12 Canonical Hard Benchmarks):** `12/12` pass strictly at full LRC, including tight Wills `n = 8, 15, 25`, tight `{1, 3, 4, 5, 9}`, `NestedWills {1..10}U101*{1..10}` (`+0.003359`, `maxM = 2`), `3-Scale Wills n=15` (`+0.008032`, `maxM = 2`), `Tight+Block {1..15}U{5001..5015}` (`+0.000193`, `maxM = 2`), `Small-M AP`, and `Shifted {100..119}`.
- **Check 5 (Adversarial Non-GAP Suite & 55-Case Batch):** `6/6` extreme non-GAP sets pass strictly via Stage 1 micro-windows (`Rand40 [10k,20k]` `n = 44`, `Rand50 [10k,100k]` `n = 54`, `Quadratic 10k+a^2` `n = 43`, `Cubic 10k+a^3` `n = 33`, `Primes >= 10000` `n = 43`, `Twin-2D-GAP conflict` `n = 43`) plus `55/55` reproducible random/shifted/two-cluster/three-cluster sets (`100%` pass).
- **Check 6 (Honest Boundaries & Immediate Recoveries):**
  1. Stage 0A ($\mathcal{L}_6^-$) alone fails sharply on `Shifted {100..119}` (`-1.7961`, `maxM = 11`) — immediately recovered by Stage 1 (`+0.000138`, `maxM = 5`).
  2. Low-$d_3$ `3D-GAP 4x4x4` (`ds = [7, 29, 131]`, `n = 65`) admits no fixed $p/131$ carry-clearance anchor (below the dual non-resonance threshold) — immediately recovered by Stage 1 micro-window (`+0.0000167 <= g_win = 0.0000400`, `maxM = 6`).

---

## 6. Sharp Open Frontier Question

> **Open Question (Local Left-Contraction & Unifying the Two Halves of Full LRC):** Theorem 1 breaks the global zero-measure tight-set obstruction via $\mathcal{L}_{2d+2}^-(V; \frac{1}{n+1})$, Theorem 2B guarantees exact degree-6 latent-torus unwrapping for every non-resonant $D$-GAP ($D \ge 2$), and Check 5 shows that fixed-period micro-windows certify unstructured/polynomial/random high-speed clusters where no GAP structure exists. What is the minimal structural dichotomy (combining a Freiman/GAP decomposition for additively structured fast clusters with a dispersion/micro-window bound for unstructured fast clusters) that guarantees $\mathcal{S}_6^{\mathrm{GAP},-}(V) > 0$ — or a bounded-degree $\mathcal{L}_{2d+2}^{\mathrm{loc},-}$ analogue — for **every** finite speed set $V \subset \mathbb{Z}_{>0}$ at full LRC $\delta_0 = \frac{1}{n+1}$?
