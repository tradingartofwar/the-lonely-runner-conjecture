# $C^1$ Local Notch Excision, Sharp Zone-2 Bohr Core Widths, and the Universal Subharmonic Measure Budget

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1A, 1B, 2, and 3 (Analytic Proofs):** `HYPOTHESIS` — complete elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact `Fraction` verification (`python3 -W error`, zero floating-point trust in any inequality, Fourier bracket, witness, or continuous quadrature bound) passing all `6/6` checks (`26.54s`) alongside all `25/25` existing repository unit tests (`1.390s`).
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973), Corrádi (1969) / Johnson (1962) intersection caps, and prior repository milestones (PR #68, PR #80–#84).
- **Unstructured Zone-3 Analytic Moment Bridge:** `OPEN QUESTION` — bounding $\int_{\mathbb{T}\setminus\mathcal{E}} W_{\mathrm{notch}}(t) R_{2d+1}^{\mathrm{skip}}(M_V(t))\,dt$ analytically over arbitrary non-prime / Zone-3 / unstructured collisions without finite quadrature (isolated in Check 6).

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, height $H := \max V$, and full threshold $\delta = \frac{1}{n+1}$. Write $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, $M_V(t) := \sum_{v \in V} B_v(t)$, and $g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}$.

### Breaking the Two Walls Isolated in PR #84 (Check 6)
In PR #84, the Skip-3 Tuned-Root Bonferroni family $P_{2d+1}^{\mathrm{skip}}$ closed PR #83's sub-$\sqrt{2n}$ medium-spike gap ($K_{\mathrm{crit}} = 3d + 1 > \sqrt{2n}$, with balanced degree $d_{\mathrm{bal}}$ giving $K_{\mathrm{bal}} \ge 2\sqrt{n}$ and capping exploding Zone-2 prime-Bohr spikes at $L \le \lfloor \sqrt{n} \rfloor$ for $H < \frac{1}{2}(n+2)^2$). However, PR #84 Check 6 identified two coupled walls for global frequency-1 zero lifting $Z_{\pm \alpha}(t)$:
1. **Wall A (Exponential Mass Collapse):** Multiplying $L \le \lfloor \sqrt{n} \rfloor$ global lifts shrinks the global integral $\int_0^1 W\,dt$ exponentially like $\le (128/315)^L = e^{-\Omega(\sqrt{n})}$, and raising $Z_{\pm \alpha}$ to higher power $p \sim d$ multiplies each lift by an additional $O(p^{-1/2})$ penalty.
2. **Wall B (Super-Exponential Exterior Leakage):** Because a global finite-order zero $Z_{\pm \alpha}^{(p)}(t) \asymp |t - \alpha|^{p}$ is strictly positive on every deleted neighborhood of $\alpha$, super-exponential exterior growth $R_{2d+1}^{\mathrm{skip}}(M) \asymp (M/(3d))^{2d+1}$ leaks through the spike plateau.

We resolve **both** walls simultaneously by replacing global lifting with **compactly supported $C^1$ piecewise-cubic local notch excision** $N_{\pm \alpha, \eta}^{(1)}(t)$, coupled with a **$2\times$-sharpened Zone-2 Bohr core-width decay lemma** (Theorem 2) and a **universal $O(n^{-2}) / O(n^{-3/2}) / O(n^{-1})$ excised measure budget** covering all exploding primary spikes and all their exploding subharmonic echoes (Theorem 3).

---

## 2. Theorem 1A & 1B: Global Mass-Collapse Wall vs. $C^1$ Cubic Local Notch Excision (`HYPOTHESIS`)

### Theorem 1A (Global Frequency-1 Mass-Collapse Cap)
For every integer $p \ge 1$ and every shift $\alpha \in \mathbb{R}$, let $f_p(u) := (4\{u\}(1 - \{u\}))^p$ and $Z_{\pm \alpha}^{(p)}(t) := f_p(t - \alpha)\, f_p(t + \alpha)$. Then
$$\max_{\alpha \in \mathbb{R}} \int_0^1 Z_{\pm \alpha}^{(p)}(t)\,dt = \int_0^1 f_p(t)^2\,dt = \frac{16^p}{(4p + 1)\binom{4p}{2p}} \sim \sqrt{\frac{\pi}{4p}}.$$
In particular, for the quartic-factor lift $p = 2$ (PR #82–#84), $\int_0^1 Z_{\pm \alpha}^{(2)}(t)\,dt \le \frac{128}{315} < 0.40635$ for all $\alpha$, with equality at $\alpha \in \frac{1}{2}\mathbb{Z}$.

**Proof.** By Cauchy–Schwarz and translation invariance of Lebesgue measure on $\mathbb{T}$,
$$\int_0^1 f_p(t - \alpha) f_p(t + \alpha)\,dt \le \left(\int_0^1 f_p(t - \alpha)^2\,dt\right)^{1/2} \left(\int_0^1 f_p(t + \alpha)^2\,dt\right)^{1/2} = \int_0^1 (4t(1-t))^{2p}\,dt.$$
By the Beta integral identity, $\int_0^1 t^{2p}(1-t)^{2p}\,dt = \frac{(2p)!(2p)!}{(4p+1)!} = \frac{1}{(4p+1)\binom{4p}{2p}}$; multiplying by $4^{2p} = 16^p$ gives the exact cap, attained at $\alpha = 0$ and $\alpha = \frac{1}{2}$. $\square$

### Theorem 1B ($C^1$ Piecewise-Cubic Local Notch Excision)
Define the pure-rational $C^1$ smoothstep $\phi : [0, \infty) \to [0, 1]$ by
$$\phi(x) := \begin{cases} 0, & 0 \le x \le 1, \\ 3(x - 1)^2 - 2(x - 1)^3, & 1 < x < 2, \\ 1, & x \ge 2, \end{cases}$$
and for any center $\alpha \in \mathbb{T}$ and half-width $\eta \in (0, \frac{1}{4})$, define the symmetric **$C^1$ Cubic Local Notch**
$$N_{\pm \alpha, \eta}^{(1)}(t) := \phi\!\left(\frac{\|t - \alpha\|}{\eta}\right) \cdot \phi\!\left(\frac{\|t + \alpha\|}{\eta}\right) \in [0, 1].$$
Let $g_\eta(x) := 1 - \phi(|x|/\eta)$ (supported on $[-2\eta, 2\eta]$). Then:
1. *(Exact Zero Exterior Leak)* $N_{\pm \alpha, \eta}^{(1)}(t) \equiv 0$ identically on $\|t \pm \alpha\| \le \eta$, annihilating $R_{2d+1}^{\mathrm{skip}}(M_V(t))$ on the excised core with zero tail leakage for every degree $2d+1$.
2. *(Exact Linear Mass Retention)* $\int_{-2\eta}^{2\eta} g_\eta(x)\,dx = 3\eta$. Hence for any measurable base weight $W_0 : \mathbb{T} \to [0, 1]$ and any finite family of notches $\{(\alpha_j, \eta_j)\}_{j=1}^L$,
   $$\int_0^1 W_0(t) \prod_{j=1}^{L} N_{\pm \alpha_j, \eta_j}^{(1)}(t)\,dt \ge \int_0^1 W_0(t)\,dt - 6 \sum_{j=1}^{L} \eta_j.$$
3. *(Exact Closed-Form $O(k^{-3})$ Fourier Decay)* For every integer $k \ne 0$, setting $y := 2\pi k \eta$,
   $$\widehat{g_\eta}(0) = 3\eta, \qquad \widehat{g_\eta}(k) = 3\eta \cdot \frac{8(\cos y - \cos 2y) - 4y(\sin 2y + \sin y)}{y^4},$$
   yielding the uniform $O(|k|^{-3})$ cap
   $$|\widehat{g_\eta}(k)| \le \min\!\left(3\eta,\; \frac{24}{\eta^2 (2\pi |k|)^3} + \frac{48}{\eta^3 (2\pi |k|)^4}\right).$$

**Proof.**
1. Immediate from $\phi(x) = 0$ for $0 \le x \le 1$.
2. On $[\eta, 2\eta]$, substituting $u = (x - \eta)/\eta \in [0, 1]$ gives $\int_\eta^{2\eta} (1 - 3u^2 + 2u^3)\,dx = \eta(1 - 1 + \frac{1}{2}) = \frac{\eta}{2}$, so $\int_{-2\eta}^{2\eta} g_\eta(x)\,dx = 2(\eta + \frac{\eta}{2}) = 3\eta$. Since $1 - \prod_{j=1}^L a_j b_j \le \sum_{j=1}^L ((1 - a_j) + (1 - b_j))$ for all $a_j, b_j \in [0, 1]$ and $W_0(t) \le 1$, integrating over $\mathbb{T}$ yields $\int_0^1 W_0(1 - \prod N_j^{(1)})\,dt \le \sum_{j=1}^L 2(3\eta_j) = 6\sum_{j=1}^L \eta_j$.
3. Note $g_\eta$ is even, $g_\eta \in C^1(\mathbb{R})$, $g_\eta(\pm 2\eta) = g_\eta'(\pm 2\eta) = g_\eta'(\pm \eta) = 0$, $g_\eta''(\eta^+) = -\frac{6}{\eta^2}$, $g_\eta''(2\eta^-) = +\frac{6}{\eta^2}$, and $g_\eta'''(x) = \frac{12}{\eta^3}$ on $(\eta, 2\eta)$. Putting $\omega = 2\pi k$ and integrating by parts three times on $[0, 2\eta]$:
   $$\widehat{g_\eta}(k) = 2\int_0^{2\eta} g_\eta(x)\cos(\omega x)\,dx = -\frac{2}{\omega^2}\int_\eta^{2\eta} g_\eta''(x)\cos(\omega x)\,dx$$
   $$= -\frac{2}{\omega^2}\left[\frac{6}{\eta^2\omega}\bigl(\sin(2\omega\eta) + \sin(\omega\eta)\bigr) + \frac{12}{\eta^3\omega^2}\bigl(\cos(2\omega\eta) - \cos(\omega\eta)\bigr)\right] = 3\eta \cdot \frac{8(\cos y - \cos 2y) - 4y(\sin 2y + \sin y)}{y^4}.$$
   Applying $|\cos y - \cos 2y| \le 2$ and $|\sin 2y + \sin y| \le 2$ gives $|\widehat{g_\eta}(k)| \le 3\eta \cdot \frac{16 + 8|y|}{y^4} = \frac{24}{\eta^2(2\pi |k|)^3} + \frac{48}{\eta^3(2\pi |k|)^4}$, while $|\widehat{g_\eta}(k)| \le \int |g_\eta| = 3\eta$. $\square$

---

## 3. Theorem 2: Exact Sharp Zone-2 Bohr Spike Core-Width & Non-Wrapping Decay Lemma (`HYPOTHESIS`)

**Theorem 2.** Let $n \ge 5$, $\delta = \frac{1}{n+1}$, $V \subset \{1, \dots, H\}$ with $H < \frac{1}{2}(n + 2)^2$, $q \in (n + 1, 2n + 1]$, and $\gcd(a, q) = 1$. Let $S_{q, a} := \{v \in V : q \nmid v \text{ and } \|va/q\| < \delta\}$ be the Zone-2 Bohr cluster at $t_* = a/q$. Then for **every** nonzero offset $h$ satisfying
$$0 < |h| \le \frac{1}{q(n + 1)},$$
the number of runners in $S_{q, a}$ still colliding at $t = \frac{a}{q} + h$ obeys the sharp bound
$$M_{S_{q, a}}\!\left(\frac{a}{q} + h\right) \le \left\lceil \frac{\delta - 1/q}{q|h|} \right\rceil + \left\lceil \frac{\delta + 1/q}{q|h|} \right\rceil \le \left\lceil \frac{2}{q(n + 1)|h|} \right\rceil + 1.$$
In particular, for any target multiplicity cap $K_0 \ge 4$, choosing the tight notch half-width $\eta(q, K_0) := \frac{2}{(K_0 - 1) q (n + 1)}$ guarantees $M_{S_{q, a}}(\frac{a}{q} + h) \le K_0$ throughout the entire collar $\eta(q, K_0) \le |h| \le \frac{1}{q(n+1)}$; and at $|h| = \frac{1}{q(n+1)}$, $M_{S_{q, a}} \le 3$.

### Proof of Theorem 2
Since $q \in (n+1, 2n+1]$, the inequality $\frac{c}{q} < \frac{1}{n+1}$ for $c \in \{1, \dots, q-1\}$ holds if and only if $c \in \{1, q - 1\}$. Hence every $v \in S_{q, a}$ has the form $v = m q + r_+$ or $v = m q + r_-$ where $r_\pm \in \{1, \dots, q-1\}$ satisfy $r_\pm a \equiv \pm 1 \pmod q$, and the integer quotient $m \ge 0$ satisfies
$$0 \le m \le \left\lfloor \frac{H}{q} \right\rfloor \le \left\lfloor \frac{(n + 2)^2 - 1}{2(n + 2)} \right\rfloor = \left\lfloor \frac{n + 1}{2} \right\rfloor.$$
By symmetry ($h \mapsto -h$ swaps $r_+ \leftrightarrow r_-$), assume $h > 0$ and write $\theta := q h \in (0, \delta]$.
- For $v = m q + r_+$: $v(\frac{a}{q} + h) \equiv \frac{1}{q} + r_+ h + m \theta \pmod 1$. Because $0 < r_+ h < \delta$, $\frac{1}{q} < \delta$, and $0 \le m \theta \le \frac{n+1}{2} \delta = \frac{1}{2}$, every term lies in $(0, \frac{1}{2} + 2\delta) \subset (0, 1 - \delta)$ (since $n \ge 5 \iff 3\delta \le \frac{1}{2}$). Thus **no mod-$1$ wrap-around occurs**, and $\|v(\frac{a}{q} + h)\| < \delta$ forces
  $$0 \le m < \frac{\delta - 1/q - r_+ h}{\theta} < \frac{\delta - 1/q}{\theta},$$
  which holds for at most $\left\lceil \frac{\delta - 1/q}{\theta} \right\rceil$ nonnegative integers $m$.
- For $v = m q + r_-$: $v(\frac{a}{q} + h) \equiv -\frac{1}{q} + r_- h + m \theta \pmod 1$. Again the real value lies in $(-\delta,\, \frac{1}{2} + \delta) \subset (-\delta,\, 1 - \delta)$ (zero wrap-around for $n \ge 5$), so $\|v(\frac{a}{q} + h)\| < \delta$ forces
  $$0 \le m < \frac{\delta + 1/q - r_- h}{\theta} < \frac{\delta + 1/q}{\theta},$$
  which holds for at most $\left\lceil \frac{\delta + 1/q}{\theta} \right\rceil$ nonnegative integers $m$.

Summing both classes, the $\pm \frac{1}{q}$ offsets cancel identically: $\frac{\delta - 1/q}{\theta} + \frac{\delta + 1/q}{\theta} = \frac{2\delta}{\theta} = \frac{2}{q(n+1)|h|}$. Finally, for any two real numbers $A, B$, $\lceil A \rceil + \lceil B \rceil \le \lceil A + B \rceil + 1$, giving the claimed bound. $\square$

---

## 4. Theorem 3: Universal Excised Measure Budgets Including All Subharmonic Echoes (`HYPOTHESIS`)

**Theorem 3.** Let $n \ge 13$ and let $V \subset \{1, \dots, H\}$ be any speed set of size $n$ with quadratic height $H < \frac{1}{2}(n + 2)^2$. Take PR #84's balanced Skip-3 degree $d_{\mathrm{bal}}(n) := \lfloor (\lfloor \sqrt{4n - 1} \rfloor + 2) / 3 \rfloor$ ($K_{\mathrm{bal}} = 3d_{\mathrm{bal}} + 1 \ge 2\sqrt{n}$), and let $S_1, \dots, S_L$ be **all** distinct Zone-2 prime-Bohr clusters ($q_j \in (n+1, 2n+1]$ prime, $\gcd(a_j, q_j) = 1$, symmetric pairs identified) of size $M_j := |S_j| \ge K_{\mathrm{bal}}$. Then:
1. *(Exact Cluster-Mass Cap)* $L \le \lfloor \sqrt{n} \rfloor$ and
   $$\sum_{j=1}^{L} M_j < 2n, \qquad \sum_{j=1}^{L} M_j^2 < 2 n^2.$$
2. *(Primary Core Budgets)* Excising all $L$ primary Zone-2 prime-Bohr spikes with $C^1$ cubic notches removes total Lebesgue measure at most:
   - **Tight cores** ($\eta_j = \frac{2}{(3d_{\mathrm{bal}} - 1) q_j (n+1)}$): $\le \frac{12 \lfloor \sqrt{n} \rfloor}{(3d_{\mathrm{bal}} - 1)(n+2)(n+1)} = O(n^{-2})$;
   - **Full non-wrapping cores** ($\eta_j = \frac{1}{q_j(n+1)}$): $\le \frac{6 \lfloor \sqrt{n} \rfloor}{(n+2)(n+1)} < \frac{6}{n^{3/2}}$.
3. *(Complete Primary + All Exploding Subharmonic Echoes Budget)* For any cluster $S_j = S_{q_j, a_j}$ and any subharmonic order $c \ge 1$, the number of distinct symmetric angle pairs $\pm a'/(c q_j)$ ($\gcd(a', c q_j) = 1$) at which $S_j$ can achieve $\ge K_{\mathrm{bal}}$ collisions is at most $c(2c - 1)$ (nonzero only for $1 \le c \le C_j := \lfloor M_j / (K_{\mathrm{bal}} - 1) \rfloor$). Excising every primary spike **and every exploding order-$c$ subharmonic echo** with $C^1$ notch half-width $\eta_{j,c} = \frac{1}{c q_j (n+1)}$ removes total Lebesgue measure at most
   $$\operatorname{meas}(\mathcal{E}_{\mathrm{prim+sub}}) \le \sum_{j=1}^{L} \frac{6 C_j^2}{q_j(n+1)} \le \frac{12 n^2}{(K_{\mathrm{bal}} - 1)^2 (n + 2)(n + 1)} < \frac{4}{n} \longrightarrow 0.$$

### Proof of Theorem 3
1. By PR #83 Theorem 2A, distinct Zone-2 prime-Bohr clusters satisfy $|S_i \cap S_j| \le 2$ (and same-modulus distinct-angle clusters are disjoint, $|S_i \cap S_j| = 0 \le 2$), and by PR #84 Theorem 2, $L \le \lfloor \sqrt{n} \rfloor$. Setting $d(v) := \sum_{j=1}^L \mathbf{1}_{v \in S_j}$ and $S := \sum_{j=1}^L M_j$, Cauchy–Schwarz gives
   $$\frac{S^2}{n} \le \sum_{v \in V} d(v)^2 = S + \sum_{i \ne j} |S_i \cap S_j| \le S + 2 L(L - 1) \implies S^2 - n S - 2n L(L - 1) \le 0.$$
   Since $L \le \sqrt{n}$ implies $L(L - 1) < n$, we obtain $n^2 + 8n L(L - 1) < 9n^2$, hence $S \le \frac{n + \sqrt{n^2 + 8n L(L-1)}}{2} < \frac{n + 3n}{2} = 2n$. Since $0 \le M_j \le n$, convexity yields $\sum_{j=1}^L M_j^2 \le n \sum_{j=1}^L M_j < 2n^2$.
2. Immediate from Theorem 1B ($6\eta_j$ per symmetric pair), $q_j \ge n + 2$, and $L \le \lfloor \sqrt{n} \rfloor$.
3. For $t = a'/(c q_j)$ ($\gcd(a', c q_j) = 1$) and $v = m q_j + r_\pm \in S_j$, writing $m = c\ell + m_0$ gives $v a' \equiv m_0 q_j a' + r_\pm a' \pmod{c q_j}$. For this class to collide, its least residue $s \pmod{c q_j}$ must satisfy $|s| < \frac{c q_j}{n+1} < 2c$ (since $q_j \le 2n+1$). Reducing modulo $q_j$ gives $r_\pm a' \equiv s \pmod{q_j}$, i.e. $a' \equiv \pm s a_j \pmod{q_j}$. Modulo $\pm$ symmetry ($t \leftrightarrow 1 - t$), $s \in \{1, \dots, 2c - 1\}$ leaves at most $2c - 1$ residue classes for $a' \bmod q_j$, each lifting to at most $c$ residues modulo $c q_j$ — at most $c(2c - 1)$ symmetric pairs at order $c$. (For $2 \le c \le n/2$, at most one residue $m_0 \bmod c$ per sign $\pm$ collides, capping collisions at $\lceil M_j/c \rceil + 1$, so $c \le \lfloor M_j / (K_{\mathrm{bal}} - 1) \rfloor =: C_j$.) Giving each order-$c$ pair a $C^1$ notch of half-width $\eta_{j,c} = \frac{1}{c q_j (n+1)}$ uses measure $\le c(2c - 1) \cdot \frac{6}{c q_j(n+1)} = \frac{6(2c - 1)}{q_j(n+1)}$. Summing over $c = 1, \dots, C_j$ via the exact odd-number identity $\sum_{c=1}^{C_j} (2c - 1) = C_j^2$ yields
   $$\sum_{j=1}^{L} \frac{6 C_j^2}{q_j(n+1)} \le \frac{6}{(K_{\mathrm{bal}} - 1)^2 (n+2)(n+1)} \sum_{j=1}^{L} M_j^2 < \frac{12 n^2}{(K_{\mathrm{bal}} - 1)^2 (n+2)(n+1)}.$$
   Since $K_{\mathrm{bal}} \ge 2\sqrt{n}$ and $n \ge 13$ satisfy $3n^2 < (K_{\mathrm{bal}} - 1)^2 (n + 2)(n + 1)$, this is strictly $< \frac{4}{n}$. $\square$

---

## 5. Reproduced Pure-`int`/`Fraction` Benchmarks & Continuous Certificate (`REPRODUCED`)

Running `python3 -W error research/dec18-local-notch-excision-bohr-width-and-subharmonic-budget-lrc/check_local_notch_excision_bohr_width_and_subharmonic_budget_lrc.py` certifies all `6/6` checks in `26.54s` with zero floating-point trust (alongside `25/25` repo unit tests in `1.390s`):

### Check 1 (Theorem 1A & 1B): Global Mass Cap & $C^1$ Cubic Notch Exact Fourier Decay
- Exact symbolic polynomial integration certifies $\int_0^1 (4u(1-u))^{2p}\,du = \frac{16^p}{(4p+1)\binom{4p}{2p}}$ for all $p = 1..6$ ($p=2 \implies \frac{128}{315} \approx 0.40635$).
- Exact Machin-$\pi$ + Taylor `Fraction` brackets certify $|\widehat{g_\eta}(k)| \le \min(3\eta, \frac{24}{\eta^2(2\pi |k|)^3} + \frac{48}{\eta^3(2\pi |k|)^4})$: at $\eta = \frac{1}{100}$, `k = 1`: `2.995e-02 <= 3.000e-02`; `k = 25`: `8.460e-03 <= 3.000e-02`; `k = 100`: `1.634e-17 <= 1.276e-03`.

### Check 2 (Theorem 2): Sharp Zone-2 Bohr Core-Width Decay
- Certified across `576` exact full-cluster ($H = \frac{1}{2}(n+2)^2 - 1$) Bohr spike offsets for $n \in \{10, 20, 50, 100\}$.
- Sharpness check at $n = 100, q = 103, a = 5, h = \frac{1}{20 \cdot 103 \cdot 101}$: observed `M_S = 40 <= exact cap 41 == clean cap 41` (1-runner gap!).

### Check 3 (Theorem 3): Universal Excised Measure Budgets ($n = 13..1000$)

| $n$ | $L_{\max} = \lfloor\sqrt{n}\rfloor$ | $K_{\mathrm{bal}}$ | Tight Primary $O(n^{-2})$ | Full Primary $< 6/n^{3/2}$ | Primary + All Subharmonics $< 4/n$ | Notch Retention | Global Retention $\le (\frac{128}{315})^L$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 10 | 22 | `5.82e-04` | `5.82e-03` | `2.64e-02` | `97.36%` | `1.227e-02%` |
| 200 | 14 | 31 | `1.43e-04` | `2.07e-03` | `1.31e-02` | `98.69%` | `3.347e-04%` |
| 500 | 22 | 46 | `2.39e-05` | `5.25e-04` | `5.89e-03` | `99.41%` | `2.488e-07%` |
| 1000 | 31 | 64 | `5.98e-06` | `1.85e-04` | `3.01e-03` | `99.70%` | `7.514e-11%` |

### Check 4 (Theorem 4A): Peak-Aligned 4-Giant 12-Barrier Bohr Fortress (**TRUE CONTINUOUS LEBESGUE PROOF**)
At $n = 100$ ($\max V < 5202$, $|R_q| = 0$ on all four primes), placing 4 giant Zone-2 Bohr clusters ($M \ge 22 \ge K_{\mathrm{crit}}(5) = 16$) directly on peak angles of $W_{12}^{\mathrm{top}}$ (`5/103`, `5/107`, `6/109`, `6/113`, all half-angle echoes $< 16$):
- Exact `D = 1000` mass: Base `3.62609e-02`; 4 Global $Z$ lifts `1.25398e-03` (**`3.458%`**); 4 $C^1$ Local Notches `3.37161e-02` (**`92.982%`**, **`26.9x` mass advantage** even right on $W_{12}^{\mathrm{top}}$'s maximum peaks!).
- Exact grid flip:

| Grid | Peak | Base $W_{12}^{\mathrm{top}} + P_{11}^{\mathrm{skip}}$ | 4 $C^1$ Notches $+ P_{11}^{\mathrm{skip}}$ | Verified Lonely Witness |
|---|---|---:|---:|---|
| `12*103` | `5/103` | `-89.34` | `+0.2952 > 0` | `13/1236` |
| `12*107` | `5/107` | `-81.02` | `+0.2277 > 0` | `13/1284` |
| `12*109` | `6/109` | `-80.37` | `+0.2898 > 0` | `5/327` |
| `12*113` | `6/113` | `-419.06` | `+0.2392 > 0` | `17/1356` |

- Pure-integer adaptive dyadic continuous quadrature (`SCALE_W = 10**18`, `14,180` cells, **0 subharmonic notches**) rigorously certifies the **true continuous Lebesgue integral**:
  $$\int_0^1 W_{12}^{\mathrm{top}}(t)\left(\prod_{j=1}^4 N_{\pm \alpha_j, \eta_j}^{(1)}(t)\right) P_{11}^{\mathrm{skip}}(M_V(t))\,dt \ge +2.7248 \times 10^{-3} > 0 \implies g\!\left(V;\, \frac{1}{101}\right) \ge 0.0173 > 0.$$

### Check 5 (Theorem 4B): $n = 200$ 6-Giant + 2-Medium 12-Barrier Super-Fortress
At $n = 200$ ($\max V = 3127 < 20{,}402$, $|R_q| = 0$ on all 8 primes), 6 giant peak-aligned spikes (`11/211`, `11/223`, `12/227`, `12/229`, `12/233`, `12/239`, $M \ge 25 \ge K_{\mathrm{crit}}(7) = 22$) plus 2 unlifted sub-$\sqrt{2n}$ medium spikes (`13/241`, `13/251`, $M \in [17, 21]$):
- Exact `D = 2000` mass: 6 Global $Z$ lifts `2.8966%` vs. 6 $C^1$ Local Notches **`98.129%`** (**`33.9x` advantage**).
- All 6 giant grids flip from `-3.43..-14.04` to `+0.1694..+0.2356`, and BOTH unlifted medium grids certify `+0.2518` (`4/723`) and `+0.1547` (`4/753`) with **0 notches on the medium spikes**.

---

## 6. Honest Boundary & Next Frontier (`OPEN QUESTION`, Check 6)

On the $n = 100$ **Monster Bohr Spike** at `5/103` ($M = 88$, $\max V = 4491 < 5202$) under $P_{15}^{\mathrm{skip}}$ ($K_{\mathrm{crit}} = 22$):
- Excising only the primary spike `+-5/103` leaves the subharmonic echoes crashing violently (`12*206`: `-1.54e+05`; `12*309`: `-1.02e+05`).
- Discovering all $c = 1..4$ subharmonic echoes of $S_{88}$ confirms Theorem 3's exact $c(2c - 1)$ echo-count caps:
  - $c = 1$ (denom `103`): `1 <= 1` pair;
  - $c = 2$ (denom `206`): `2 <= 6` pairs;
  - $c = 3$ (denom `309`): `6 <= 15` pairs;
  - $c = 4$ (denom `412`): `8 <= 28` pairs.
- Excising all `17` symmetric pairs uses total $C^1$ measure **`36/10403` (`0.00346`)** $< \frac{96}{10403} < \frac{4}{100}$ and flips all four grids (`12*103`, `12*206`, `12*309`, `12*412`) positive (`+0.8800`, `+0.7644`, `+0.6507`, `+0.5145`).
- **Exact Remaining Open Bridge:** Theorems 1–3 now completely control (with $O(1/n)$ excised measure and zero exterior leakage!) every exploding Zone-2 prime-Bohr spike and every exploding subharmonic echo in the quadratic-height regime $H < \frac{1}{2}(n+2)^2$. What remains open for an unconditional all-$V$ quadratic-height theorem is an **analytic upper bound** on the residual exterior integral
  $$\int_{\mathbb{T} \setminus \mathcal{E}} W_{\mathrm{notch}}(t)\, R_{2d+1}^{\mathrm{skip}}(M_V(t))\,dt$$
  controlling *unstructured* / composite-modulus / Zone-3 ($q > 2n + 1$) collisions without relying on finite adaptive quadrature.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-local-notch-excision-bohr-width-and-subharmonic-budget-lrc/check_local_notch_excision_bohr_width_and_subharmonic_budget_lrc.py
python3 -m unittest discover -s tests
```
