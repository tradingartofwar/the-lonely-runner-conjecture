# Harmonic-Averaged Infinitesimal Dilation ($\overline{\mathcal{D}}_2'$), Exact $s^{-3}$ Cancellation Identity, Universal $(x+y)$-Uniform Decay, and Refutation & Recovery of PR #45

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to the stationary reference runner $0$. Covering density $\alpha = 2 n \delta_0$, so $\alpha = 1$ is the classical $\frac{1}{2n}$ barrier and $\alpha = \frac{2n}{n+1} \uparrow 2$ is full LRC.  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3 & Prop. 4.4 ($\mathrm{ML}(V) > \frac{1+c}{2n}$); Green & Walker (`arXiv:2405.12131`) | `LITERATURE` | Snapshot 2026-12-15. |
| **Theorem 1:** 3-Line Probability-Averaged Infinitesimal Dilation Lemma, Exact Mode-Box Law, and 1-Line Harmonic-Average Representation $\widetilde{K}_2(x, y) = \frac{1}{2xy}\int_{y-x}^{y+x} z\,h(z)\,dz$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified against exact piecewise half-integer integration on 15 pairs & diagonal identity `k=1..15` (`REPRODUCED`). |
| **Theorem 2:** 3-Line Telescoping Identity $D(r+1) - D(r) = \frac{1}{16 r^2 (r+1)^2 (2r+1)} > 0$ & Universal $(x+y)$-Uniform Harmonic Decay $\widetilde{K}_2(x, y) \le \frac{32}{3}(H_{2k-1} - H_{k-1})$ for ALL $x+y \ge k$ (eliminating the $u=1$ divisibility pathology!) | `HYPOTHESIS` | Proof candidate awaiting independent review; verified for `r=1..100` and 420+ rational pairs (`REPRODUCED`). |
| **Theorem 3:** Universal 1-Line Zero-Zone Theorem ($p_{\mathrm{zero}}(V; \frac{\alpha}{n}) \ge 1 - \frac{3}{4\alpha^2} \implies \mathrm{ML}(V) > \frac{\alpha}{2n}$) & Linear-Height Red-Shell Coupling at $\alpha = \frac{101}{100}$ ($p_{\mathrm{red}}(u+w < 28 n) > 0.08279 + 2.46408\,p_{\mathrm{zero}}$) | `HYPOTHESIS` | Proof candidate awaiting independent review; certifies `Wills`, `7-smooth`, and `divisors of 7560 / 55440` at $\alpha = 1.20$ in one line (`REPRODUCED`). |
| **Theorem 4 (Honest Refutation & Recovery):** Explicit multiplicative-shell refutation of PR #45's $\alpha = 1.05$ open question (`n=12, 20` for both $S = \frac{3}{2}$ and $S = 2$), full recovery under $\overline{\mathcal{D}}_2'$ at $\alpha \in \{1.01, 1.02, 1.03\}$, & honest boundary at $\alpha = 1.02$ (`2-layer 17-adic box`, recovered at $\alpha = 1.01$) | `REPRODUCED` | Exact pure-`Fraction` certificates in Checks 5–6 (`0` floating-point trust). |
| **Sharp Open Question ($\overline{\mathcal{D}}_2'$-Positivity at $\alpha = 1.01$):** Does $\inf_{n, V} \overline{\mathcal{D}}_2'(V; \frac{101}{200 n}; 2) > 0$ hold for every finite speed set $V \subset \mathbb{Z}_{>0}$? | `OPEN QUESTION` / `HYPOTHESIS` | 0 counterexamples found across 12 families, explicit 2-block / smooth+coprime / rational-denominator constructions (`n = 12..400`), integer climbers (`n = 12..80`), and rational-space climbers (`n = 12..40`). |

---

## 1. Motivation: Refuting PR #45 at $\alpha = 1.05$ and Eliminating the $u = 1$ Divisibility Pathology

In PR #45, we posed the falsifiable open question whether $s$-averaged quadratic dilation spillover $\overline{\mathcal{D}}_2(V; \frac{1.05}{2n}; S)$ stays strictly positive for every finite speed set $V \subset \mathbb{Z}_{>0}$ at $S = \frac{3}{2}$ or $S = 2$.

Red-teaming that conjecture immediately **refuted it** (Check 5): multiplicative multi-layer shells of the form $\{2^a\} \cdot \{\text{odd} \approx 1.5 n\} \cdot \{1, M\}$ push $\overline{\mathcal{D}}_2(V; \frac{1.05}{2n}; S)$ strictly negative for **both** $S = \frac{3}{2}$ (`n = 12`: `-0.05510`; `n = 20`: `-0.09161`) and $S = 2$ (`n = 20`: `-0.01300`).

Diagnosing *why* those counterexamples succeeded revealed a much cleaner, stronger structure:
1. In PRs #44–#45, fixing the lower endpoint $\delta_0$ and integrating over the upper endpoint $s\delta_0$ left a $\frac{C}{x y}$ tail bound — so divisibility pairs ($u = 1, x = \delta_0$) **never decayed** as $w \to \infty$!
2. Instead, averaging the **infinitesimal** dilation inequality $g_V(\delta) - \delta\,g_V'(\delta) \ge \mathcal{D}_2'(V; \delta)$ over $\delta \in [\delta_0, 2\delta_0]$ against the probability measure $d\mu(\delta) = \frac{8}{3}\delta_0^2 \delta^{-3}\,d\delta$ produces an **exact algebraic cancellation of $u w$**, reducing the entire 2D pairwise kernel to the **exact 1D probability average** of a single harmonic step function $h(z)$!
3. As an immediate consequence, the tail bound decays **uniformly in $x + y$ alone** (completely independent of $x$!), eliminating the $u = 1$ divisibility pathology, cutting the global kernel ceiling from $\frac{56}{3} = 18.67$ down to $\frac{32}{3} = 10.67$, cutting the Zero-Zone threshold at $\alpha = 1.05$ in half (from $63.1\%$ to $32.0\%$), and recovering all three PR #45 counterexamples cleanly.

---

## 2. Theorem 1: 3-Line Probability-Averaged Infinitesimal Dilation & Exact Harmonic-Average Identity

### Theorem 1 (Exact $s^{-3}$ Cancellation & Harmonic-Average Representation)
Let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ and $0 < \delta_0 \le \frac{1}{6}$ (so $2\delta_0 \le \frac{1}{3}$).
1. **3-Line Positivity Lemma:** Let $\mu$ be any probability measure on $[\delta_0, 2\delta_0]$. If
   $$\overline{\mathcal{D}}_2'(V;\; \mu) \;:=\; \int_{\delta_0}^{2\delta_0} \mathcal{D}_2'(V;\; \delta)\,d\mu(\delta) \;>\; 0,$$
   then $g_V(\delta_0) > 0$ and hence $\mathrm{ML}(V) > \delta_0$.
2. **Exact Mode-Box Law:** For every coprime pair $1 \le u < w$ and every non-breakpoint $\delta > 0$,
   $$\left(\delta\frac{d}{d\delta} - 1\right)\mathbb{E}[X_u(\delta) X_w(\delta)] \;=\; \frac{2}{u w}\sum_{m \ge 1} m\,\mathbf{1}_{\left(\frac{m}{u + w},\; \frac{m}{w - u}\right)}(\delta).$$
3. **1-Line Harmonic-Average Representation ($d\mu(\delta) = \frac{8}{3}\delta_0^2 \delta^{-3}\,d\delta$):**
   $$\overline{\mathcal{D}}_2'(V;\; \delta_0;\; 2) \;:=\; \int_{\delta_0}^{2\delta_0} \mathcal{D}_2'(V;\; \delta)\,\frac{8\delta_0^2}{3\delta^3}\,d\delta \;=\; 1 - \delta_0^2 \sum_{1 \le i < j \le n} \widetilde{K}_2(\delta_0 u_{ij},\; \delta_0 w_{ij}),$$
   where for every $0 < x \le y$,
   $$\widetilde{K}_2(x, y) \;=\; \frac{8}{3 x y}\sum_{m = \lfloor y - x \rfloor + 1}^{\lfloor 2(x + y) \rfloor} m\left(\frac{1}{a_m^2} - \frac{1}{b_m^2}\right) \;=\; \frac{1}{2 x y}\int_{y - x}^{y + x} z\,h(z)\,dz,$$
   with $a_m := \max\!\left(1, \frac{m}{x + y}\right)$, $b_m := \min\!\left(2, \frac{m}{y - x}\right)$ (taken as $2$ when $x = y$), and
   $$h(z) \;:=\; \frac{32}{3} \sum_{\lceil z \rceil \le m \le \lfloor 2 z \rfloor} \frac{1}{m}.$$
   In particular, since $\int_{y - x}^{y + x} \frac{z\,dz}{2 x y} = 1$, **$\widetilde{K}_2(x, y)$ is the exact probability average of $h(z)$ against $\frac{z\,dz}{2 x y}$ on $[y - x, y + x]$.**

**Proof.**
(1) Suppose $g_V(\delta_0) = 0$. Since $g_V \ge 0$ is non-increasing, $g_V(\delta) \equiv 0$ on $[\delta_0, 2\delta_0]$, hence $g_V(\delta) - \delta g_V'(\delta) \equiv 0$ on $[\delta_0, 2\delta_0]$. By the infinitesimal dilation inequality (PR #41 / PR #43), $g_V(\delta) - \delta g_V'(\delta) \ge \mathcal{D}_2'(V; \delta)$ almost everywhere on $[\delta_0, 2\delta_0]$; integrating against $\mu$ gives $0 \ge \overline{\mathcal{D}}_2'(V; \mu) > 0$, contradiction.
(2) From PR #44, $\mathbb{E}[X_u(\delta) X_w(\delta)] = \frac{2\delta}{w} + \frac{2}{u w}\sum_{m \ge 1} \ell_m(\delta)$ with $\ell_m(\delta) = \min(2\delta u, (\delta(u+w) - m)_+)$. The linear term $\frac{2\delta}{w}$ is annihilated by $\delta\frac{d}{d\delta} - 1$. On each piece of $\ell_m$: for $\delta < \frac{m}{u+w}$, $\ell_m = 0$; for $\frac{m}{u+w} < \delta < \frac{m}{w-u}$, $\delta\ell_m'(\delta) - \ell_m(\delta) = \delta(u+w) - (\delta(u+w) - m) = m$; for $\delta > \frac{m}{w-u}$, $\ell_m(\delta) = 2\delta u$ is linear and annihilated.
(3) Setting $s = \delta / \delta_0 \in [1, 2]$, $x = \delta_0 u$, $y = \delta_0 w$, integrating $\frac{8}{3}\frac{2m}{xy}\mathbf{1}_{(\frac{m}{x+y}, \frac{m}{y-x})}(s)\frac{ds}{s^3}$ gives the mode-box formula directly. Substituting $t = 1/s \in [\frac{1}{2}, 1]$ ($\frac{2\,ds}{s^3} = 2 t\,dt$) yields $\mathbf{1}_{|m t - y| < x}$; setting $z = m t$ ($t \in [\frac{1}{2}, 1] \iff \frac{m}{2} \le z \le m \iff z \le m \le 2 z$, $m t\,dt = \frac{z\,dz}{m}$) gives
$$\widetilde{K}_2(x, y) \;=\; \frac{16}{3 x y}\sum_{m \ge 1} \frac{1}{m}\int_{(y-x, y+x) \cap [m/2, m]} z\,dz \;=\; \frac{1}{2 x y}\int_{y - x}^{y + x} z\,h(z)\,dz. \qquad \square$$

---

## 3. Theorem 2: Exact Telescoping Identity & Universal $(x+y)$-Uniform Harmonic Decay

### Theorem 2 (Eliminating the $u = 1$ Divisibility Pathology)
1. **Exact Half-Integer Monotone-Limit Identity (3 Lines):** For every integer $r \ge 1$, the $z$-weighted average of $h(z)$ on the shifted unit interval $[r - \frac{1}{2},\; r + \frac{1}{2}]$ equals $\frac{32}{3} D(r)$, where
   $$D(r) \;:=\; H_{2r} - H_r + \frac{4r - 1}{16 r^2}, \qquad D(r + 1) - D(r) \;=\; \frac{1}{16\,r^2\,(r + 1)^2\,(2r + 1)} \;>\; 0.$$
   Consequently, $D(r) < \lim_{m \to \infty} D(m) = \ln 2$ for every $r \ge 1$.
2. **Universal $(x+y)$-Uniform Harmonic Decay Bound:** For **every** integer $k \ge 1$ and **every** $0 < x \le y$ with $x + y \ge k$,
   $$0 \;\le\; \widetilde{K}_2(x, y) \;\le\; M_k \;:=\; \frac{32}{3}\big(H_{2k - 1} - H_{k - 1}\big).$$
   In particular:
   - **Zero Zone:** $\widetilde{K}_2(x, y) \equiv 0$ whenever $x + y \le \frac{1}{2}$;
   - **Global Ceiling ($k = 1$):** $0 \le \widetilde{K}_2(x, y) \le M_1 = \frac{32}{3}$ for ALL $0 < x \le y$;
   - **Sub-8 Threshold ($k = 5$):** $\widetilde{K}_2(x, y) \le M_5 = \frac{7516}{945} \approx 7.9534 < 8$ for ALL $x + y \ge 5$;
   - **Sub-$\frac{8}{1.01^2}$ Threshold ($k = 7$):** $\widetilde{K}_2(x, y) \le M_7 \approx 7.7881 < \frac{80000}{10201}$ for ALL $x + y \ge 7$.

**Proof.**
(1) On $(r - \frac{1}{2}, r)$, $h(z) = \frac{32}{3}(H_{2r-1} - H_{r-1}) = \frac{32}{3}(H_{2r} - H_r + \frac{1}{2r})$ with weight $\int_{r-1/2}^r z\,dz = \frac{4r - 1}{8}$; on $(r, r + \frac{1}{2})$, $h(z) = \frac{32}{3}(H_{2r} - H_r)$ with weight $\frac{4r + 1}{8}$. Total weight is $r$, giving average $\frac{32}{3}\big(H_{2r} - H_r + \frac{4r-1}{16 r^2}\big) = \frac{32}{3} D(r)$. Computing the forward difference:
$$D(r+1) - D(r) \;=\; \frac{1}{2(r+1)(2r+1)} + \frac{-4r^2 - 2r + 1}{16 r^2 (r+1)^2} \;=\; \frac{8r^3 + 8r^2 - (8r^3 + 8r^2 - 1)}{16 r^2 (r+1)^2 (2r+1)} \;=\; \frac{1}{16 r^2 (r+1)^2 (2r+1)} \;>\; 0.$$
Since $H_{2r} - H_r \to \ln 2$ and $\frac{4r-1}{16 r^2} \to 0$, $D(r) < \ln 2$ for every $r \ge 1$.
(2) Let $a = y - x \ge 0$ and $b = y + x \ge k$. We show $\Phi(a, b) := \int_a^b z\,(h(z) - M_k)\,dz \le 0$.
First, since $H_{2j+1} - H_j - (H_{2j-1} - H_{j-1}) = \frac{1}{2j+1} - \frac{1}{2j} < 0$, $M_j$ is strictly decreasing in $j$, while on $(j-1, j-\frac{1}{2})$ we have $h(z) = \frac{32}{3}(H_{2j-2} - H_{j-1}) < \frac{32\ln 2}{3} < M_k$. Thus $h(z) \le M_k$ for **every** $z > k - \frac{1}{2}$, so $\Phi(a, b) \le \Phi(a, k)$ (and if $a \ge k - \frac{1}{2}$, $\Phi(a, b) \le 0$ immediately).
Now consider $\psi(a) := \Phi(a, k)$ on $[0, k - \frac{1}{2}]$. Since $\psi'(a) = -a(h(a) - M_k)$ is positive on $(j-1, j-\frac{1}{2})$ and negative on $(j-\frac{1}{2}, j)$ for each $j = 1, \dots, k - 1$, every local maximum of $\psi$ on $[0, k - \frac{1}{2}]$ occurs at a half-integer $a = j - \frac{1}{2}$ ($j = 1, \dots, k$). For $j = k$, $\psi(k - \frac{1}{2}) = 0$ (since $h(z) \equiv M_k$ on $(k - \frac{1}{2}, k)$). For $1 \le j \le k - 1$, part (1) gives:
$$\psi\!\left(j - \frac{1}{2}\right) \;=\; \sum_{r = j}^{k - 1} \int_{r - 1/2}^{r + 1/2} z\,\big(h(z) - M_k\big)\,dz \;=\; \sum_{r = j}^{k - 1} r\left(\frac{32}{3} D(r) - M_k\right) \;<\; \sum_{r = j}^{k - 1} r\left(\frac{32\ln 2}{3} - M_k\right) \;<\; 0.$$
Hence $\Phi(a, b) \le \psi(a) \le 0$ for all $0 \le a < b$ with $b \ge k$, proving $\widetilde{K}_2(x, y) \le M_k$. $\square$

---

## 4. Theorem 3: Universal 1-Line Zero-Zone Theorem & Linear-Height Red-Shell Coupling

### Theorem 3 (Zero-Zone Criterion for All $\alpha$ & Exact Linear-Height Dichotomy at $\alpha = \frac{101}{100}$)
1. **Universal 1-Line Zero-Zone Theorem:** For **every** $\alpha > 0$ with $\frac{\alpha}{n} \le \frac{1}{3}$ (so $2\delta_0 \le \frac{1}{3}$), if
   $$p_{\mathrm{zero}}\!\left(V;\; \frac{\alpha}{n}\right) \;:=\; \binom{n}{2}^{-1}\#\left\{(i, j) : u_{ij} + w_{ij} \le \frac{n}{\alpha}\right\} \;\ge\; 1 - \frac{3}{4\alpha^2},$$
   then $\overline{\mathcal{D}}_2'(V;\; \frac{\alpha}{2n};\; 2) > 0$, and hence **$\mathrm{ML}(V) > \frac{\alpha}{2n}$!**
   - $\alpha = 1.01 \implies p_{\mathrm{zero}} \ge \frac{2701}{10201} \approx \mathbf{26.48\%}$;
   - $\alpha = 1.05 \implies p_{\mathrm{zero}} \ge \frac{47}{147} \approx \mathbf{31.97\%}$ (cutting PR #45's $63.12\%$ threshold in half!);
   - $\alpha = 1.20 \implies p_{\mathrm{zero}} \ge \frac{23}{48} \approx \mathbf{47.92\%}$ (certifying `Wills`, `7-smooth`, and `divisors of 7560 / 55440` in one line!);
   - $\alpha = \frac{2n}{n+1} \uparrow 2$ (full LRC, $n \ge 5$) $\implies p_{\mathrm{zero}} \ge \frac{13}{16} = \mathbf{81.25\%}$.
2. **Linear-Height Red-Shell Coupling at $\alpha = \frac{101}{100}$ ($R = 14$):** Define the **Linear-Height Red Shell**
   $$\mathcal{R}_{14}(V) \;:=\; \left\{(i, j) \;:\; \frac{100}{101}\,n \;<\; u_{ij} + w_{ij} \;<\; \frac{2800}{101}\,n \;(\approx 27.72\,n)\right\}, \qquad p_{\mathrm{red}}(V) := \frac{|\mathcal{R}_{14}(V)|}{\binom{n}{2}}.$$
   If $\overline{\mathcal{D}}_2'(V;\; \frac{101}{200 n};\; 2) \le 0$, then
   $$p_{\mathrm{red}}(V) \;>\; A_{14} + B_{14}\,p_{\mathrm{zero}}\!\left(V;\; \frac{101}{100 n}\right) \;\approx\; 0.08279 + 2.46408\,p_{\mathrm{zero}},$$
   where $A_{14} = \frac{80000/10201 - M_{14}}{32/3 - M_{14}}$ and $B_{14} = \frac{M_{14}}{32/3 - M_{14}}$ are exact rationals. In particular, **every** speed set with $< 8.27\%$ of pairs having $H(v_i, v_j) < 28 n$ (with **zero** restriction on $u = 1$ divisibility pairs!) automatically satisfies $\mathrm{ML}(V) > \frac{1.01}{2n}$.

**Proof.**
(1) By Theorem 2, $\widetilde{K}_2 = 0$ on Zero-Zone pairs and $\widetilde{K}_2 \le \frac{32}{3}$ on all remaining pairs. Hence $\overline{\mathcal{D}}_2'(V; \frac{\alpha}{2n}; 2) \ge 1 - \frac{n-1}{n}\frac{4\alpha^2}{3}(1 - p_{\mathrm{zero}}) > 1 - \frac{4\alpha^2}{3}(1 - p_{\mathrm{zero}}) \ge 0$.
(2) Partitioning pairs into Zero Zone ($0$), Red Shell ($\le \frac{32}{3}$), and Tail ($x + y \ge 14 \implies \widetilde{K}_2 \le M_{14}$ by Theorem 2), failure $\overline{\mathcal{D}}_2' \le 0$ forces $\frac{32}{3} p_{\mathrm{red}} + M_{14}(1 - p_{\mathrm{zero}} - p_{\mathrm{red}}) > \frac{8}{\alpha^2} = \frac{80000}{10201}$; solving for $p_{\mathrm{red}}$ gives the inequality directly. $\square$

---

## 5. Theorem 4: Honest Refutation of PR #45 at $\alpha = 1.05$, Full Recovery, & Sharp Boundary (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_harmonic_averaged_dilation_lrc.py` pass under `-W error` with zero floating-point trust:
- **Refutation of PR #45's $\alpha = 1.05$ Open Question (Check 5):**
  - `CE-1 (n=12)`: `[2, 4, 21, 38, 40, 42, 80, 420, 760, 840, 1600, 16800]` gives $\overline{\mathcal{D}}_2(1.05, \frac{3}{2}) = -0.05510 < 0$.
  - `CE-2 (n=20)`: `[2, 4, 8, 16, 33, 35, 62, 66, 70, 74, 132, 140, 148, 264, 280, 1023, 1155, 1221, 2310, 2442]` gives $\overline{\mathcal{D}}_2(1.05, \frac{3}{2}) = -0.09161 < 0$.
  - `CE-3 (n=20)`: `[2, 4, 8, 27, 29, 31, 33, 58, 62, 66, 70, 74, 132, 140, 891, 957, 1023, 1155, 1221, 2310]` gives $\overline{\mathcal{D}}_2(1.05, 2) = -0.01300 < 0$.
  - **Full Recovery under $\overline{\mathcal{D}}_2'$:** All three counterexamples are strictly positive under $\overline{\mathcal{D}}_2'$ at $\alpha = 1.01, 1.02, 1.03$ (sound lower bounds `>= +0.08991`, `+0.06841`, `+0.04026` at $\alpha = 1.01$).
- **12/12 Diverse Families Certified at $\alpha = 1.01$ (Check 4):** `Wills {1..50}`, `3/5/7-smooth`, `Divisors of 7560`, `Shifted {25..64}`, `Product {1..5}*{31..47}`, `First 40 primes`, `Powers of 2 (n=30)`, `Resonant {1..15} U 57*{1..15}`, `5-smooth + coprime-30`, and `Scaled rational {q/d}` all pass strictly $> 0$, with exact circle-sweep counterchecks on `Wills {1..12}` and `3-smooth (n=12)`.
- **Honest Boundary for $\overline{\mathcal{D}}_2'$ at $\alpha = 1.02$ (Check 6):** The 2-layer $17$-adic rational box $V = A \cup 17 A$ with $A = \{9, 48, 180, 256, 960, 5120\}$ yields exact $\overline{\mathcal{D}}_2'(V; \frac{102}{200 \cdot 12}; 2) = -0.017945 < 0$, while remaining strictly positive at $\alpha = 1.01$ (`+0.006297 > 0`).

---

## 6. Sharp Open Frontier Question

> **Open Question (Pure Type-II Linear-Height Bridge at $\alpha = 1.01$):** Does $\inf_{n, V} \overline{\mathcal{D}}_2'(V; \frac{101}{200 n}; 2) > 0$ hold for every finite speed set $V \subset \mathbb{Z}_{>0}$? Equivalently (via Theorem 3), if a speed set fails $\overline{\mathcal{D}}_2' \le 0$, it **must** satisfy $p_{\mathrm{red}}(u + w < 28 n) > 0.08279 + 2.46408\,p_{\mathrm{zero}}(u + w \le \frac{100}{101} n)$ — which directly feeds Hu–Jing / Green–Walker's linear-height rational-box extraction (`H(v_i, v_j) < 28 n`) with explicit constants and zero Type-I dilation coupling!
