# Infinitesimal Dilation Spillover: Exact Farey-Partition Tightness, the Pairwise Averaging No-Go Barrier, the Inverse-Cube Harmonic Kernel, and Explicit Compact-Box Density

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, 3, and 4 below.  
- **Exact rational verifications (`REPRODUCED` / `OBSERVED`):** All finite identities, tight-set certifications, prime certifications, and outward-rounded rational constant certificates in [`check_infinitesimal_spillover_and_harmonic_kernel.py`](check_infinitesimal_spillover_and_harmonic_kernel.py) (standard library only, 100% exact integer / `Fraction` arithmetic, cross-checked against [`lonely_runner/checker.py`](../../lonely_runner/checker.py), zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026, building directly on Hu & Jing's Dilation Spillover Inequality (`arXiv:2610.23790v1`, Oct 16, 2026, Proposition 4.4) and the Bernoulli-ramp Type-II overlap formula (Perarnau & Serra `arXiv:1407.3381v3` Proposition 7; exact cancellation form in PR #19 Part II). No claim of priority or resolution of the general conjecture is made.

Run the complete exact-arithmetic verifier from the repository root:

```bash
python3 -W error research/dec13-infinitesimal-spillover-and-harmonic-kernel/check_infinitesimal_spillover_and_harmonic_kernel.py
```

---

## 1. Overview: Taking $s \downarrow 1^+$ in Dilation Spillover

For a finite set $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ ($n \ge 2$) and $\delta \in (0, 1/2)$, let
$$\mathrm{ML}(V) \;:=\; \max_{t \in \mathbb{T}} \min_{v \in V} \|t v\|, \qquad Q_V(\delta) \;:=\; \sum_{\substack{u, v \in V \\ u \ne v}} q_\delta(u, v),$$
where $q_\delta(u, v)$ is the total Lebesgue measure of Type-II (distinct-center) pairwise overlaps between $B(u; \delta)$ and $B(v; \delta)$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$. For each ordered pair $u \ne v$, write
$$g := \gcd(u, v), \qquad H(u, v) := \frac{\max(u, v)}{g}, \qquad L(u, v) := \frac{\min(u, v)}{g} \qquad (H > L \ge 1,\; \gcd(H, L) = 1).$$

Hu & Jing (`arXiv:2610.23790v1`, Proposition 4.4) proved that whenever $\mathrm{ML}(V) \le \delta_0 < 1/2$ and $s > 1$ satisfies $s \delta_0 < 1/2$,
$$Q_V(s \delta_0) - s\, Q_V(\delta_0) \;\ge\; 2(s - 1).$$
Dividing by $s - 1 > 0$ and passing to the **infinitesimal limit $s \downarrow 1^+$** removes the free dilation parameter $s$, cancels the linear $-\frac{2\delta}{H}$ term identically, and collapses every piecewise-linear segment of $q_\delta(u, v)$ into a **pure integer-sum functional** $\Phi_V(\delta)$ with four sharp consequences:

1. **Exact Farey-Partition Tightness (Theorem 1):** Unlike finite-dilation upper bounds capped at $\frac{1}{\sqrt{2}\, n}$, the exact infinitesimal functional $\Phi_V(\delta) \ge 2$ attains **exact equality $= 2$** on the canonical tight clock $V = \{1, \dots, n\}$ at the full conjectured threshold $\delta = \frac{1}{n + 1}$ (recovering the Farey-neighbor partition identity $2\sum_{\gcd(L, H)=1,\, H+L \ge n+1} \frac{1}{H L} = 1$), drops strictly below $2$ for all $\delta < \frac{1}{n + 1}$, certifies full $\mathrm{ML}(V) \ge \frac{1}{N}$ on all 8 Wills and Goddyn–Wong tight benchmarks (through $N = 74$) without finding a single witness time, certifies $\mathrm{ML}(\{p_1, \dots, p_n\}) > \frac{0.72}{n}$ (exceeding $\frac{1}{\sqrt{2}\, n}$) already at $n = 10, 20, 50, 100$, and yields an immediate quadratic lower bound in terms of $\mathcal{L}(V) := \frac{1}{n}\sum_{u \ne v} \frac{\gcd(u, v)}{\min(u, v)}$.
2. **Sharp No-Go Barrier for Pure Pairwise Dilation Averaging (Theorem 2):** Integrating $\Phi_V(\delta) \ge 2$ against **any** Borel probability measure $\nu$ on $[\delta_1, 1/2)$ can never give a universal pairwise upper bound better than $8 \delta_1^2$ (matching $\delta_1 = \frac{1}{2 n}$ with exact equality), isolating the $y = L\delta_1 \to 0^+$, $x = H\delta_1 \in (0, 1]$ Dirac spikes as the sole obstruction to breaking $\frac{1}{2 n}$ by pure Type-II averaging.
3. **The Extremal Inverse-Cube Harmonic Kernel (Theorem 3):** Averaging $\Phi_{u, v}(\delta)$ against the extremal inverse-cube density $K_r(\delta) = \frac{2 r^2 \delta_1^2}{(r^2 - 1)\delta^3}$ on $[\delta_1, r \delta_1]$ causes the factor $x y$ to **cancel identically** on every interior term $j$, turning the integral into a unimodal harmonic sum with exact universal integral $4 \ln r$ and a one-line closed-form master bound.
4. **Explicit Compact-Box Density Theorem (Theorem 4):** Directly from Theorem 3 — with **zero** ineffective constants and valid for every $n \ge 4$ — any speed set $V$ with $\mathrm{ML}(V) \le \frac{1}{2 n}$ must have $> 2.39\%$ of all ordered pairs inside the explicit two-sided compact box $\frac{10}{7} n < H(u, v) + L(u, v) < 16.31 n$ and $L(u, v) < 4.00 n$ (and $> 0.65\%$ inside $1.38 n < H + L < 16.76 n$, $L < 4.11 n$ for $\mathrm{ML}(V) \le \frac{0.515}{n}$), sharpening Hu–Jing's uncomputed $H(u, v) \le C n$ dichotomy into a small, explicit two-variable box.

---

## 2. Theorem 1 — Exact Infinitesimal Spillover Identity, Farey-Partition Exactness, and the $\mathcal{L}(V)$ Bound

### Statement

Let $n \ge 2$, $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, and $\delta \in (0, 1/2)$. For each ordered pair $u \ne v$ in $V$ (with $H = H(u, v) > L = L(u, v) \ge 1$), set $m_b(\delta) := \lfloor \delta(H + L) \rfloor$, $m_a(\delta) := \lfloor \delta(H - L) \rfloor$, and define
$$\Phi_{u, v}(\delta) \;:=\; \frac{m_b(\delta)\big(m_b(\delta) + 1\big) - m_a(\delta)\big(m_a(\delta) + 1\big)}{H L}, \qquad \Phi_V(\delta) \;:=\; \sum_{\substack{u, v \in V \\ u \ne v}} \Phi_{u, v}(\delta).$$
Then:

1. **(Exact Integer-Sum Derivative Identity):** For every $\delta \in (0, 1/2)$, the right-hand derivative of $q_\delta(u, v)$ exists and satisfies
   $$\delta\, \frac{d^+}{d\delta} q_\delta(u, v) - q_\delta(u, v) \;=\; \Phi_{u, v}(\delta) \;=\; \frac{2}{H L} \sum_{\substack{j \in \mathbb{Z}_{\ge 1} \\ \delta(H - L) < j \le \delta(H + L)}} j.$$
   In particular, $\Phi_{u, v}(\delta) = 0$ whenever $\delta(H + L) < 1$.

2. **(Parameter-Free Infinitesimal Spillover Inequality):** For every $\delta \in (0, 1/2)$,
   $$\mathrm{ML}(V) \le \delta \quad\Longrightarrow\quad \Phi_V(\delta) \;\ge\; 2.$$
   More generally, for every $\delta_1 \in (0, 1/2)$ and every Borel probability measure $\nu$ supported on $[\delta_1, 1/2)$,
   $$\mathrm{ML}(V) \le \delta_1 \quad\Longrightarrow\quad \sum_{\substack{u, v \in V \\ u \ne v}} \int_{[\delta_1, 1/2)} \Phi_{u, v}(\delta)\, d\nu(\delta) \;\ge\; 2.$$

3. **(Exact Farey-Partition Tightness on Canonical Clocks):** For $V = \{1, 2, \dots, n\}$ ($n \ge 2$),
   $$\Phi_V\!\left(\frac{1}{n + 1}\right) \;=\; 4 \sum_{\substack{1 \le L < H \le n \\ \gcd(L, H) = 1,\; H + L \ge n + 1}} \frac{1}{H L} \;=\; 2,$$
   and for every $\delta \in (0, \frac{1}{n + 1})$, $\Phi_V(\delta) \le 2 - \frac{4}{n} < 2$ (yielding an immediate proof of $\mathrm{ML}(\{1, \dots, n\}) \ge \frac{1}{n + 1}$).

4. **(Pointwise $\mathcal{L}(V)$ Quadratic Lower Bound):** For every $u \ne v$ and every $\delta \in (0, 1/2)$, $\Phi_{u, v}(\delta) \le 4\delta^2 + \frac{2\delta}{L(u, v)}$. Consequently, setting $\mathcal{L}(V) := \frac{1}{n}\sum_{u \ne v} \frac{\gcd(u, v)}{\min(u, v)}$,
   $$\mathrm{ML}(V) \;\ge\; \frac{2}{n\!\left(\mathcal{L}(V) + \sqrt{\mathcal{L}(V)^2 + 8\left(1 - \frac{1}{n}\right)}\right)}.$$
   In particular, whenever $\min_{u \ne v} L(u, v) \ge c n$ ($c \ge 1$) — for instance, for **every** set of $n$ pairwise coprime integers all $\ge c n$ — we have unconditionally for every $n \ge 2$:
   $$\mathrm{ML}(V) \;>\; \frac{2 c}{1 + \sqrt{1 + 8 c^2}} \cdot \frac{1}{n}$$
   (strictly $> \frac{1}{2 n}$ at $c = 1$, $> \frac{0.593}{n}$ at $c = 2$, and $\to \frac{1}{\sqrt{2}\, n}$ as $c \to \infty$).

### Proof

1. By the exact representation of Type-II pairwise overlaps (cf. Hu & Jing `arXiv:2610.23790v1` Section 3.2; Perarnau & Serra `arXiv:1407.3381v3` Proposition 7),
   $$q_\delta(u, v) \;=\; \frac{2}{H L} \sum_{j = 1}^{\infty} f_j(\delta), \qquad f_j(\delta) \;:=\; \max\!\Big(0,\; \min\big(\delta(H + L) - j,\; 2\delta L\big)\Big).$$
   For each fixed $j \in \mathbb{Z}_{\ge 1}$, compute $\delta f_j'^+(\delta) - f_j(\delta)$ directly across its three piecewise-linear regimes (noting that $\delta(H + L) - j < 2\delta L \iff \delta(H - L) < j$):
   - If $\delta(H + L) < j$: $f_j(\delta^+) = 0$, so $\delta f_j'^+(\delta) - f_j(\delta) = 0$.
   - If $\delta(H - L) < j \le \delta(H + L)$: for sufficiently small $\varepsilon > 0$, $(\delta + \varepsilon)(H + L) - j > 0$ and $(\delta + \varepsilon)(H - L) < j$, so $f_j(\delta + \varepsilon) = (\delta + \varepsilon)(H + L) - j$, giving $\delta f_j'^+(\delta) - f_j(\delta) = \delta(H + L) - (\delta(H + L) - j) = j$.
   - If $\delta(H - L) \ge j$: for $\varepsilon > 0$, $(\delta + \varepsilon)(H - L) > j$, so $f_j(\delta + \varepsilon) = 2(\delta + \varepsilon) L$ (purely linear in $\delta$), giving $\delta f_j'^+(\delta) - f_j(\delta) = 2\delta L - 2\delta L = 0$.

   Summing over $j \ge 1$ (finitely many nonzero terms since $j \le \delta(H + L)$) gives
   $$\delta\, \frac{d^+}{d\delta} q_\delta(u, v) - q_\delta(u, v) \;=\; \frac{2}{H L} \sum_{j = m_a(\delta) + 1}^{m_b(\delta)} j \;=\; \frac{m_b(\delta)(m_b(\delta) + 1) - m_a(\delta)(m_a(\delta) + 1)}{H L}.$$

2. Assume $\mathrm{ML}(V) \le \delta < 1/2$. Then $\bigcup_{v \in V} B(v; \delta) = \mathbb{T}$, so by Hu & Jing (`arXiv:2610.23790v1`, Lemma 4.3 & Proposition 4.4), for every $s > 1$ with $s \delta < 1/2$,
   $$\frac{Q_V(s\delta) - s\, Q_V(\delta)}{s - 1} \;\ge\; 2.$$
   Rewrite the left-hand side as $\frac{Q_V(\delta + (s - 1)\delta) - Q_V(\delta)}{(s - 1)\delta}\cdot \delta - Q_V(\delta)$ and let $s \downarrow 1^+$. By Part (1), the limit equals $\sum_{u \ne v} \Phi_{u, v}(\delta) = \Phi_V(\delta)$, proving $\Phi_V(\delta) \ge 2$. If $\mathrm{ML}(V) \le \delta_1$, then $\mathrm{ML}(V) \le \delta$ for every $\delta \in [\delta_1, 1/2)$, so $\Phi_V(\delta) \ge 2$ pointwise on $[\delta_1, 1/2)$; integrating against any probability measure $\nu$ on $[\delta_1, 1/2)$ yields the second assertion.

3. Let $V = \{1, \dots, n\}$ and $\delta = \frac{1}{n + 1}$. For any ordered pair $u \ne v$ in $V$, $H - L < H \le n < n + 1$ forces $m_a = 0$, and $H + L \le 2 n - 1 < 2(n + 1)$ forces $m_b \in \{0, 1\}$, with $m_b = 1 \iff H + L \ge n + 1$. Moreover, if $g = \gcd(u, v) \ge 2$, then $H \le n/2 \implies H + L < n < n + 1$; hence every nonzero term has $\gcd(u, v) = 1$, $(L, H) = (\min(u, v), \max(u, v))$, and contributes $\frac{2}{H L}$ (twice per unordered pair $\{L, H\}$). Thus
   $$\Phi_V\!\left(\frac{1}{n + 1}\right) \;=\; 4 \sum_{\substack{1 \le L < H \le n \\ \gcd(L, H) = 1,\; H + L \ge n + 1}} \frac{1}{H L}.$$
   In the Farey sequence $\mathcal{F}_n$ on $[0, 1]$, two distinct reduced fractions $a_1/q_1 < a_2/q_2$ are adjacent iff $|a_2 q_1 - a_1 q_2| = 1$ and $q_1 + q_2 \ge n + 1$ (with gap length $\frac{1}{q_1 q_2}$). For each unordered coprime pair $1 \le L < H \le n$ with $H + L \ge n + 1$, the congruences $a_2 L - a_1 H = \pm 1$ yield **exactly two** adjacent pairs in $\mathcal{F}_n$ on $[0, 1]$ (with $(L, H) = (1, n)$ giving $(0/1, 1/n)$ and $((n-1)/n, 1/1)$), and no adjacent pair in $\mathcal{F}_n$ has $q_1 = q_2$ when $n \ge 2$. Since the adjacent Farey gaps partition $[0, 1]$ of length $1$, we have $2 \sum_{\gcd(L, H)=1,\, H+L \ge n+1} \frac{1}{H L} = 1$, whence $\Phi_V(\frac{1}{n + 1}) = 2$. For any $\delta < \frac{1}{n + 1}$, the pair $\{L, H\} = \{1, n\}$ (which has $H + L = n + 1 < 1/\delta$) drops out, reducing $\Phi_V$ by at least $\frac{4}{1 \cdot n} = \frac{4}{n}$, so $\Phi_V(\delta) \le 2 - \frac{4}{n} < 2$. By Part (2), $\mathrm{ML}(\{1, \dots, n\}) \ge \frac{1}{n + 1}$.

4. Write $x := H\delta > y := L\delta > 0$, so $m_b = \lfloor x + y \rfloor \le x + y$ and $m_a = \lfloor x - y \rfloor$. If $x - y \ge 1$, then $m_a \ge x - y - 1 \ge 0$, so $m_a(m_a + 1) \ge (x - y - 1)(x - y)$; if $0 < x - y < 1$, then $m_a(m_a + 1) = 0 > (x - y - 1)(x - y)$. Hence in all cases,
   $$m_b(m_b + 1) - m_a(m_a + 1) \;\le\; (x + y)(x + y + 1) - (x - y - 1)(x - y) \;=\; 4 x y + 2 x.$$
   Dividing by $H L = x y / \delta^2$ gives $\Phi_{u, v}(\delta) \le 4\delta^2 + \frac{2\delta}{L(u, v)}$. Summing over all $n(n - 1)$ ordered pairs gives $2 \le 4 n(n - 1)\delta^2 + 2 n \delta\, \mathcal{L}(V)$ whenever $\mathrm{ML}(V) \le \delta$; solving the quadratic for $\delta$ yields the stated lower bound (and substituting $\mathcal{L}(V) \le \frac{n - 1}{c n} < \frac{1}{c}$ gives the strict corollary for $\min_{u \ne v} L(u, v) \ge c n$). $\square$

---

## 3. Theorem 2 — Sharp No-Go Barrier for Pure Pairwise Dilation Averaging

Scale-normalize the infinitesimal kernel by setting, for real $x > y > 0$ and $u \ge 1$,
$$\widetilde{\Phi}_{x, y}(u) \;:=\; \frac{2}{x y} \sum_{\substack{j \in \mathbb{Z}_{\ge 1} \\ u(x - y) < j \le u(x + y)}} j, \qquad \text{so that } \Phi_{H, L}(u \delta_1) \;=\; \delta_1^2\, \widetilde{\Phi}_{H\delta_1,\, L\delta_1}(u).$$

### Statement

For **every** Borel probability measure $\tilde{\nu}$ supported on $[1, \infty)$,
$$M(\tilde{\nu}) \;:=\; \sup_{x > y > 0} \int_{[1, \infty)} \widetilde{\Phi}_{x, y}(u)\, d\tilde{\nu}(u) \;\ge\; 8.$$

*(Significance: Any universal pairwise upper bound $\int \Phi_{u, v}(\delta)\, d\nu(\delta) \le M \delta_1^2$ applied to Theorem 1(2) yields $n(n - 1) M \delta_1^2 \ge 2 \implies \mathrm{ML}(V) \ge \sqrt{2/M} \cdot \frac{1}{n}$. Thus $M \ge 8$ matches the union-bound threshold $\frac{1}{2 n}$ **with exact equality**: no linear combination or integral of dilation spillover inequalities can break $\frac{1}{2 n}$ for general $V$ without excluding the $y \to 0^+$, $x \in (0, 1]$ spike region.)*

### Proof

Fix any $\varepsilon \in (0, 1/2)$. For every $x \in (\varepsilon, 1 + \varepsilon]$, take $y = \varepsilon$ and retain only the $j = 1$ summand in $\widetilde{\Phi}_{x, \varepsilon}(u)$ (note $u(x - \varepsilon) < 1 \le u(x + \varepsilon) \iff \frac{1}{x + \varepsilon} \le u < \frac{1}{x - \varepsilon}$):
$$M(\tilde{\nu}) \;\ge\; \int_{[1, \infty)} \widetilde{\Phi}_{x, \varepsilon}(u)\, d\tilde{\nu}(u) \;\ge\; \frac{2}{x \varepsilon}\, \tilde{\nu}\!\left(\left[\frac{1}{x + \varepsilon},\; \frac{1}{x - \varepsilon}\right)\right).$$
Multiply both sides by $x > 0$ and integrate over $x \in (\varepsilon, 1 + \varepsilon]$. On the left we get $M(\tilde{\nu}) \cdot \frac{(1 + \varepsilon)^2 - \varepsilon^2}{2} = M(\tilde{\nu}) \cdot \frac{1 + 2\varepsilon}{2}$. On the right, observe that $\frac{1}{x + \varepsilon} \le u < \frac{1}{x - \varepsilon} \iff \frac{1}{u} - \varepsilon \le x < \frac{1}{u} + \varepsilon$. By Tonelli's theorem,
$$\int_\varepsilon^{1 + \varepsilon} \frac{2}{\varepsilon}\, \tilde{\nu}\!\left(\left[\frac{1}{x + \varepsilon},\; \frac{1}{x - \varepsilon}\right)\right) dx \;=\; \frac{2}{\varepsilon} \int_{[1, \infty)} \mu\!\left((\varepsilon, 1 + \varepsilon] \cap \left[\frac{1}{u} - \varepsilon,\; \frac{1}{u} + \varepsilon\right)\right) d\tilde{\nu}(u).$$
For every $u \in \big[1,\; \frac{1}{2\varepsilon}\big)$, we have $\frac{1}{u} - \varepsilon > \varepsilon$ and $\frac{1}{u} + \varepsilon \le 1 + \varepsilon$, so the inner Lebesgue measure is **exact $2\varepsilon$**. Therefore
$$M(\tilde{\nu}) \cdot \frac{1 + 2\varepsilon}{2} \;\ge\; \frac{2}{\varepsilon} \cdot 2\varepsilon \cdot \tilde{\nu}\!\left(\left[1,\; \frac{1}{2\varepsilon}\right)\right) \;=\; 4\, \tilde{\nu}\!\left(\left[1,\; \frac{1}{2\varepsilon}\right)\right).$$
Letting $\varepsilon \downarrow 0^+$, $\tilde{\nu}([1, \frac{1}{2\varepsilon})) \to \tilde{\nu}([1, \infty)) = 1$, proving $M(\tilde{\nu}) \ge 8$. $\square$

---

## 4. Theorem 3 — The Extremal Inverse-Cube Harmonic Kernel and Unimodal Master Bound

The proof of Theorem 2 shows that the $j = 1$ Dirac spike $4 u^3 w(u)$ is flattened to a constant precisely by the inverse-cube density $w(u) \propto u^{-3}$. For any $r > 1$, define the normalized inverse-cube probability density on $[1, r]$ and its scaled integral:
$$w_r(u) \;:=\; \frac{2 r^2}{r^2 - 1} \cdot \frac{1}{u^3} \quad (u \in [1, r]), \qquad \mathcal{I}_r(x, y) \;:=\; \int_1^r \widetilde{\Phi}_{x, y}(u)\, w_r(u)\, du \quad (x > y > 0).$$
Set
$$c_r \;:=\; \frac{8 r^2}{r^2 - 1}, \qquad A(r) \;:=\; c_r \ln r \;=\; \frac{8 r^2 \ln r}{r^2 - 1}.$$

### Statement

For **every** $r > 1$ and **every** $x > y > 0$:

1. **(Exact Harmonic Cancellation):**
   $$\mathcal{I}_r(x, y) \;=\; \frac{2 r^2}{r^2 - 1} \sum_{j = 1}^{\infty} T_{r, x, y}(j), \qquad T_{r, x, y}(t) \;:=\; \frac{t}{x y}\left(\frac{1}{\max\!\left(1,\; \frac{t}{x + y}\right)^2} - \frac{1}{\min\!\left(r,\; \frac{t}{x - y}\right)^2}\right)_+.$$
   For every interior integer $j \in [x + y,\; r(x - y)]$, $x y$ cancels identically and $T_{r, x, y}(j) = \frac{4}{j}$. Moreover, $\mathcal{I}_r(x, y) = 0$ whenever $r(x + y) \le 1$.

2. **(Exact Universal Integral & Unimodal Master Bound):** For every $r > 1$ and every $x > y > 0$,
   $$\int_0^\infty T_{r, x, y}(t)\, dt \;=\; 4 \ln r,$$
   and $t \mapsto T_{r, x, y}(t)$ is unimodal on $(0, \infty)$ with unique maximum at $t_* = x + y$ of height
   $$T_{\max}(r, x, y) \;=\; \min\!\left(\frac{4}{x + y},\;\; \frac{r^2 - 1}{r^2} \cdot \frac{x + y}{x y}\right).$$
   Consequently,
   $$\mathcal{I}_r(x, y) \;\le\; \begin{cases} 0 & \text{if } r(x + y) \le 1, \\[6pt] A(r) + \min\!\left(\dfrac{c_r}{x + y},\;\; 2\!\left(\dfrac{1}{x} + \dfrac{1}{y}\right)\right) & \text{if } r(x + y) > 1. \end{cases}$$

### Proof

1. Exchanging the integral and sum over $j \ge 1$ (finitely many nonzero terms since $u \le r \implies j \le r(x + y)$) and integrating $\int_a^b \frac{2}{u^3}\, du = \frac{1}{a^2} - \frac{1}{b^2}$ over $[a, b] = [1, r] \cap [\frac{j}{x + y}, \frac{j}{x - y}]$ yields the formula for $\mathcal{I}_r(x, y)$ directly. When $j \in [x + y, r(x - y)]$, $\max(1, \frac{j}{x + y}) = \frac{j}{x + y}$ and $\min(r, \frac{j}{x - y}) = \frac{j}{x - y}$, so
   $$T_{r, x, y}(j) \;=\; \frac{j}{x y} \cdot \frac{(x + y)^2 - (x - y)^2}{j^2} \;=\; \frac{4}{j}.$$
   If $r(x + y) \le 1$, then $j \ge 1 \implies \frac{j}{x + y} \ge r$, so every term vanishes.

2. **Exact integral:** By Tonelli's theorem,
   $$\int_0^\infty T_{r, x, y}(t)\, dt \;=\; \int_1^r \frac{2}{u^3} \left(\frac{1}{x y} \int_{u(x - y)}^{u(x + y)} t\, dt\right) du \;=\; \int_1^r \frac{2}{u^3} \cdot \frac{u^2\big((x + y)^2 - (x - y)^2\big)}{2 x y}\, du \;=\; \int_1^r \frac{4}{u}\, du \;=\; 4 \ln r.$$
   **Unimodality & peak height:** Note $T(t) := T_{r, x, y}(t)$ is supported on $[x - y,\; r(x + y)]$.
   - On $[x - y,\; x + y]$: $\max(1, \frac{t}{x + y}) = 1$, so $T(t) = \frac{t}{x y}(1 - \frac{1}{\min(r,\, t/(x - y))^2})$. Both $t$ and $1 - \min(r, \frac{t}{x - y})^{-2}$ are non-negative and nondecreasing (strictly increasing in $t$), so $T(t)$ is strictly increasing on $[x - y, x + y]$.
   - On $[x + y,\; r(x + y)]$: $\max(1, \frac{t}{x + y}) = \frac{t}{x + y}$. If $t \le r(x - y)$, $T(t) = \frac{4}{t}$ is strictly decreasing; if $t \ge r(x - y)$, $T(t) = \frac{1}{x y}(\frac{(x + y)^2}{t} - \frac{t}{r^2})$ is strictly decreasing.

   Thus $T$ is unimodal with unique maximum at $t_* = x + y$, where
   $$T(x + y) \;=\; \frac{x + y}{x y}\left(1 - \frac{1}{\min\!\left(r,\; \frac{x + y}{x - y}\right)^2}\right) \;=\; \min\!\left(\frac{4}{x + y},\;\; \frac{r^2 - 1}{r^2} \cdot \frac{x + y}{x y}\right).$$
   **Unimodal sum-integral inequality:** Let $j_0 := \lfloor t_* \rfloor$ and $j_1 := j_0 + 1$.
   - For every integer $j \le j_0 - 1$: $T$ is nondecreasing on $[j, j + 1] \subseteq (0, j_0]$, so $T(j) \le \int_j^{j+1} T(t)\, dt$.
   - For every integer $j \ge j_1 + 1$: $T$ is nonincreasing on $[j - 1, j] \subseteq [j_1, \infty)$, so $T(j) \le \int_{j-1}^j T(t)\, dt$.
   - For the two straddling integers $j_0, j_1$: $T$ increases on $[j_0, t_*]$ and decreases on $[t_*, j_1]$, so
     $$\int_{j_0}^{j_1} T(t)\, dt \;\ge\; (t_* - j_0)\, T(j_0) + (j_1 - t_*)\, T(j_1) \;\ge\; \min\!\big(T(j_0),\, T(j_1)\big),$$
     whence $T(j_0) + T(j_1) = \min(T(j_0), T(j_1)) + \max(T(j_0), T(j_1)) \le \int_{j_0}^{j_1} T(t)\, dt + T_{\max}$.

   Summing over all $j \in \mathbb{Z}_{\ge 1}$ gives $\sum_{j \ge 1} T(j) \le \int_0^\infty T(t)\, dt + T_{\max} = 4 \ln r + T_{\max}$. Multiplying by $\frac{2 r^2}{r^2 - 1}$ gives $A(r) + \min\!\left(\frac{c_r}{x + y},\; 2(\frac{1}{x} + \frac{1}{y})\right)$. $\square$

---

## 5. Theorem 4 — Explicit Compact-Box Density Theorem

### Statement

Let $n \ge 4$, $V \subset \mathbb{Z}_{>0}$ with $|V| = n$, $r > 1$, $\alpha \in [1, \sqrt{8 / A(r)})$ with $r \alpha < n$, and choose any $M_{\mathrm{out}} \in (A(r),\; \frac{8}{\alpha^2})$. Set
$$\Delta \;:=\; M_{\mathrm{out}} - A(r) \;>\; 0, \qquad X_0 \;:=\; \frac{c_r}{\Delta}, \qquad Y_0 \;:=\; \frac{4}{\Delta},$$
and define the **explicit two-sided compact box of ordered pairs**:
$$\mathcal{B}_{r, \alpha}(V) \;:=\; \left\{(u, v) \in V^2 \;:\; u \ne v,\;\; \frac{2 n}{r \alpha} < H(u, v) + L(u, v) < \frac{2 X_0}{\alpha}\, n,\;\; L(u, v) < \frac{2 Y_0}{\alpha}\, n\right\}.$$
Then whenever $\mathrm{ML}(V) \le \frac{\alpha}{2 n}$,
$$\frac{\big|\mathcal{B}_{r, \alpha}(V)\big|}{n(n - 1)} \;>\; \frac{\frac{8}{\alpha^2} - M_{\mathrm{out}}}{A(r) + r c_r - M_{\mathrm{out}}} \;>\; 0.$$

In particular, with certified outward-rounded rational bounds on $\ln(7/5)$ and $\ln(3/2)$ (valid for **every** $n \ge 4$):
- **At $\alpha = 1$ ($\mathrm{ML}(V) \le \frac{1}{2 n}$, $r = 7/5$, $M_{\mathrm{out}} = 15/2$):** strictly more than **$2.39\%$** of all $n(n - 1)$ ordered pairs in $V$ must satisfy
  $$\frac{10}{7}\, n \;<\; H(u, v) + L(u, v) \;<\; 16.31\, n \qquad \text{and} \qquad L(u, v) \;<\; 4.00\, n.$$
- **At $\alpha = 1.03$ ($\mathrm{ML}(V) \le \frac{0.515}{n}$, $r = 7/5$, $M_{\mathrm{out}} = 37/5$):** strictly more than **$0.65\%$** of all ordered pairs must satisfy
  $$1.38\, n \;<\; H(u, v) + L(u, v) \;<\; 16.76\, n \qquad \text{and} \qquad L(u, v) \;<\; 4.11\, n.$$

### Proof

Set $\delta_1 := \frac{\alpha}{2 n} \in (0, \frac{1}{2 r})$. Suppose $\mathrm{ML}(V) \le \delta_1$. Applying Theorem 1(2) with the normalized inverse-cube density $K_r(\delta) = \frac{1}{\delta_1} w_r(\delta / \delta_1)$ on $[\delta_1, r \delta_1]$ gives
$$\frac{8}{\alpha^2} \;<\; \frac{8}{\alpha^2\left(1 - \frac{1}{n}\right)} \;=\; \frac{2}{n(n - 1)\delta_1^2} \;\le\; \frac{1}{n(n - 1)} \sum_{\substack{u, v \in V \\ u \ne v}} \mathcal{I}_r\big(H(u, v)\delta_1,\; L(u, v)\delta_1\big).$$
Write $x = H(u, v)\delta_1 > y = L(u, v)\delta_1 > 0$. By Theorem 3(2):
- For every ordered pair $(u, v) \notin \mathcal{B}_{r, \alpha}(V)$:
  - if $H + L \le \frac{2 n}{r \alpha} = \frac{1}{r\delta_1}$, then $r(x + y) \le 1$, so $\mathcal{I}_r(x, y) = 0 < M_{\mathrm{out}}$;
  - if $H + L \ge \frac{2 X_0}{\alpha} n = \frac{X_0}{\delta_1}$, then $x + y \ge X_0$, so $\mathcal{I}_r(x, y) \le A(r) + \frac{c_r}{X_0} = M_{\mathrm{out}}$;
  - if $L \ge \frac{2 Y_0}{\alpha} n = \frac{Y_0}{\delta_1}$, then $x > y \ge Y_0$, so $\mathcal{I}_r(x, y) < A(r) + 2(\frac{1}{Y_0} + \frac{1}{Y_0}) = A(r) + \frac{4}{Y_0} = M_{\mathrm{out}}$.
- For every ordered pair $(u, v) \in \mathcal{B}_{r, \alpha}(V)$: $x + y > \frac{1}{r}$, so $\mathcal{I}_r(x, y) \le A(r) + \frac{c_r}{x + y} < A(r) + r c_r$.

Averaging over all $n(n - 1)$ ordered pairs yields
$$\frac{8}{\alpha^2} \;<\; M_{\mathrm{out}} + \frac{|\mathcal{B}_{r, \alpha}(V)|}{n(n - 1)}\big(A(r) + r c_r - M_{\mathrm{out}}\big),$$
which rearranges immediately to the claimed lower bound. The concrete rational bounds for $r = 7/5$ follow from exact alternating-series outward bounds on $\ln(7/5)$ certified in [`check_infinitesimal_spillover_and_harmonic_kernel.py`](check_infinitesimal_spillover_and_harmonic_kernel.py). $\square$

---

## 6. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-infinitesimal-spillover-and-harmonic-kernel/check_infinitesimal_spillover_and_harmonic_kernel.py` certifies in $1.24$ seconds (100% exact integer / `Fraction` arithmetic):

| Check | Exact Scope Certified | Result |
|---|---|---|
| Check 1 (Thm 1) | 1,978 exact derivative/breakpoint identities; Farey exactness on $\{1, \dots, n\}$ ($n = 2 \dots 50$); all 8 Wills / Goddyn–Wong tight sets (through $N = 74$); first $n$ primes ($n = 10, 20, 50, 100$); $\mathcal{L}(V)$ bound | All 1,978 exact; $\Phi_{[1..n]}(\frac{1}{n+1}) \equiv 2$; $\Phi_V(\frac{1}{N} - \varepsilon) < 2 \le \Phi_V(\frac{1}{N})$ on all 8 tight benchmarks; prime bounds $> 0.72/n \dots 0.79/n$ |
| Check 2 (Thm 2) | Dirac point masses ($u_0 = 1, 3/2, 2$) and inverse-cube kernels ($r = 6/5, 7/5, 3/2, 2, 5$) | Exact $j = 1$ spike $\frac{8 r^2}{r^2 - 1} > 8$ verified for $r < 3$ and multi-spike $> \frac{8 r^2}{r^2 - 1} > 8$ for $r = 5$ |
| Check 3 (Thm 3) | 1,056 exact rational $(r, x, y)$ checks + 289 interior $T_j = 4/j$ cancellations | All pass; max tightness ratio $\approx 0.9601$ |
| Check 4 (Thm 4) | Outward-rounded rational Mercator bounds on $\ln(7/5)$ and $\ln(3/2)$ | Certified $> 2.39\%$ in $(\frac{10}{7} n, 16.31 n) \times (0, 4.00 n)$ at $\alpha = 1$; $> 0.65\%$ in $(1.38 n, 16.76 n) \times (0, 4.11 n)$ at $\alpha = 1.03$ |

---

## 7. Open Frontier

- **What this achieves (as `HYPOTHESIS` proof candidates):** Replaces finite-dilation spillover with an exact, parameter-free integer-sum functional $\Phi_V(\delta)$ that is sharp at $\frac{1}{n + 1}$ on canonical clocks, proves the exact $M \ge 8$ no-go barrier for pure pairwise dilation averaging, and sharpens Hu–Jing's Type-II height dichotomy into an explicit, effective-for-all-$n$ two-variable compact box $\mathcal{B}_{r, \alpha}(V)$.
- **What remains open:**
  1. Extracting an **explicit, non-exponential** Type-I loss lower bound $n - S(V) \ge \kappa n$ directly from having $|\mathcal{B}_{r, \alpha}(V)| > 0.0239\, n(n - 1)$ pairs in the small two-variable box $\frac{10}{7} n < H + L < 16.31 n$, $L < 4.00 n$ (bypassing Green–Walker's general valuation-concentration machinery to obtain a large explicit unconditional constant $c$ in $\mathrm{ML}(V) > \frac{1 + c}{2 n}$).
  2. Understanding whether the **exact** infinitesimal functional $\Phi_V(\frac{1}{N} - \varepsilon) < 2$ can be bounded directly below $2$ on structured families beyond $\{1, \dots, n\}$ and primes, or combined with Farey-Moat isolation (PR #21).
  3. Independent human mathematical review of Theorems 1–4 before promoting their claim status from `HYPOTHESIS`.
