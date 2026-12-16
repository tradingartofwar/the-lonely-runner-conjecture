# Dyadic Anti-Phase Odd Quadrature Kernels, Exact Sign-Locking Identities, and Multi-Scale 2D/3D/4D-GAP & Sparse-Flat Full LRC

**Date:** 2026-12-16  
**Branch:** `research/dec16-dyadic-antiphase-quadrature-and-higher-dgap-lrc`  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) target $\delta_0 = \frac{1}{n+1}$, bad-runner count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$, lonely measure $g_V(\delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t; \delta) = 0\}$.

---

## Claim Status Summary

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| **Theorem 1** (Exact All-Flat-Set Dyadic Path-Graph Identities for $D_2$ and $D_3$ at Degree $m=1$) | `HYPOTHESIS` (unreviewed analytic proof; exact `Fraction` interval equality `REPRODUCED` in Check 1) | Holds with **zero approximation error** for **every** $\frac{5}{4}$-flat set ($D_2$) and **every** $\frac{9}{8}$-flat set ($D_3$), with zero AP/GAP assumptions. Certifies 1D-APs and $80\%$-dense random flat sets at **degree $m=1$**. |
| **Theorem 2** (Exact Odd vs. Even Sign-Locking Dichotomy) | `HYPOTHESIS` (unreviewed analytic proof; exact `Fraction` equality `REPRODUCED` in Check 1C & negative check 6A) | Proves algebraically why alternating dyadic **odd** sine kernels lock all $A_3(V)$ terms constructively ($-(2c_1+c_2+c_4)A_3/(2n)$), whereas the **even** cosine analogue $E_2(x) = \cos(2\pi x) - \cos(4\pi x)$ suffers exact cancellation ($-(2c_1-c_2-c_4)A_3/(2n) \approx 0$). |
| **Theorem 3** (Universal 3-Term Dyadic Chebyshev Kernel $D_3(5,-7,5)$ at $m=2$ + Multi-Scale Product Quadrature & Block-Bonferroni Fusion) | `HYPOTHESIS` (unreviewed analytic proof; all multi-scale & cocktail bounds up to $N = 271$ `REPRODUCED` in Checks 2–4) | One fixed 3-term kernel slashes 1D-AP $\kappa_2$ by $7.1\times$ ($0.0587$), unlocks **$46.5\%$ completely arbitrary high-frequency $R$** (pure first-moment, $N=188$), **multi-scale 3D-GAP + all-$\alpha$ fusion** ($N$ up to $271$), **multi-scale 4D-GAP + arbitrary $R$** ($N=191$), and **multi-scale $70\%$/$88\%$-deleted random flat blocks**. |
| **Honest Boundaries & Preserved Negatives** | `REPRODUCED` (Check 6) | Preserves Even $E_2/E_3$ failure ($\kappa_2 \ge 1.388$ on 3D-GAP), $\frac{5}{4}$-flat cross-harmonic boundary, and $6\%$-dense random flat failure ($> 1.11$ at $m=2$). |
| **All-$V$ Inverse Bridge** | `OPEN QUESTION` | Closing the density gap between $D_3$ at $m = 2$ (down to $12\%$-dense flat sets) and dispersion sieves $Q_5$ / non-flat sets without lacunary scale gaps remains open. |

---

## 1. Motivation: Why Quarter-Turn $\sin(2\pi x)$ Stalled on 3D-GAPs and Sparse Flat Sets

In PR #61 (`research/dec15-quadrature-spectrum-first-moment-lrc`) and PR #62 (`research/dec15-quadrature-block-bonferroni-fusion-lrc`), the unweighted odd sine sum $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ hit three sharp quantitative barriers:

1. **Degree $m = 1$ failed even on a 1D-AP:** $\mathbb{E}_{\mu_{S_V, 1}}[M_V(\delta_0)] = 2n\delta_0 - c_2(\delta_0)\frac{A_3(V)}{n} \ge 1$ on every flat set because $A_3(V) \le \frac{n^2}{2}$.
2. **2D-GAPs failed PR #62's $\kappa < \frac{1}{2}$ fusion threshold at $m = 2$** ($\kappa_2 \approx 0.84$ on $5 \times 5$), forcing degree $m = 3$ just to scrape $\kappa_3 \approx 0.483 < \frac{1}{2}$.
3. **3D-GAPs, 4D-GAPs, and sparse ($12\%$–$30\%$-dense) random flat subsets failed outright** ($\kappa_2 \ge 1.18$ on 3D-GAP $3\times 3\times 3$, $\ge 1.24$ on 4D-GAP $3\times 3\times 2\times 2$, $\ge 1.12$ on $12\%$-dense random flat sets).

The root cause is algebraic and geometric: $\sin(2\pi x)$ peaks at the **quarter-turn** $x = \pm \frac{1}{4}$ (only distance $\frac{1}{4}$ from the bad point $0$), and in the $m = 1$ Gram expansion $2\sin(2\pi u t)\sin(2\pi v t) = \cos(2\pi(u-v)t) - \cos(2\pi(u+v)t)$, each 3-term arithmetic progression $u + v = 2x$ contributes only a single $-c_2(\delta)$ term.

Replacing $\sin(2\pi x)$ with an **alternating dyadic odd kernel**
$$D_J(x) := \sum_{j=0}^{J-1} (-1)^j c_j \sin\!\big(2\pi \cdot 2^j x\big), \qquad S_{D_J, V}(t) := \sum_{v \in V} D_J(v t),$$
locks **both** diagonal harmonics $2^j u + 2^j v = 2^{j+1} x$ **and** adjacent off-diagonal harmonics $2^{j+1} v - 2^j u = 2^j x$ into the **exact same 3-term AP count $A_3(V)$ with the exact same negative sign**, amplifying the $A_3(V)$ gain by the $J$-node Chebyshev path-graph factor $1 + 2\cos(\frac{\pi}{J+1}) \to 3\times$!

---

## 2. Theorem 1: Exact All-Flat-Set Dyadic Path-Graph Identities at Degree $m = 1$ (`HYPOTHESIS`)

For any finite $V \subset \mathbb{Z}_{>0}$ and integers $a, b, h \ge 1$, define the exact ordered linear-relation counts
$$A_3(V) := |\{(u, v, x) \in V^3 : u + v = 2x\}|, \qquad B_{a,b;h}(V) := |\{(u, v, x) \in V^3 : a u + b v = h x\}|,$$
and $c_h(\delta) := \frac{\sin(2\pi h \delta)}{\pi h}$. Define $d\mu_{\phi, V, m}(t) := \frac{S_{\phi, V}(t)^{2m}\,dt}{\int_{\mathbb{T}} S_{\phi, V}(u)^{2m}\,du}$.

### Theorem 1A (Exact 2-Term Dyadic Identity on Every $\frac{5}{4}$-Flat Set)
Let $D_2(x) := \sin(2\pi x) - \sin(4\pi x)$. For **every** finite $V \subset \mathbb{Z}_{>0}$ satisfying $\max V < \frac{5}{4}\min V$ (zero AP/GAP assumption!) and every $\delta \in (0, \frac{1}{2})$:
$$\mathbb{E}_{\mu_{D_2, V, 1}}[M_V(\delta)] = 2n\delta - \frac{2c_1(\delta) + c_2(\delta) + c_4(\delta)}{2}\frac{A_3(V)}{n} + c_3(\delta)\frac{B_{1,2;3}(V)}{n}.$$
In particular, at $\delta_0 = \frac{1}{n+1}$, any $\frac{5}{4}$-flat set whose exact right-hand side is $< 1$ (asymptotically $2 A_3(V) - B_{1,2;3}(V) > \frac{n^2}{2}$) satisfies full LRC at **degree $m = 1$** (including every 1D-AP of length $n \ge 4$ and $80\%$-dense random flat subsets!).

*Proof.* Since $\max V < \frac{5}{4}\min V < 2\min V$, the frequency banks $V$ and $2V$ are disjoint, so $\int_{\mathbb{T}} 2 S_{D_2, V}(t)^2\,dt = 2n$. Expanding $2 S_{D_2, V}(t)^2 = 2 S_1^2 + 2 S_2^2 - 4 S_1 S_2$ where $S_a(t) = \sum_{v \in V} \sin(2\pi a v t)$ and integrating against $M_V(t; \delta) \sim 2n\delta + 2\sum_{k \ge 1}\widehat{M_V}(k)\cos(2\pi k t)$ gives
$$2n\,\mathbb{E}_{\mu_{D_2, V, 1}}[M_V(\delta)] = H_{11} + H_{22} - 2 H_{12}, \qquad H_{ab} := \sum_{u, v \in V} \Big(\widehat{M_V}(|a u - b v|) - \widehat{M_V}(a u + b v)\Big).$$
Write $V \subset [M, (1 + \eta)M]$ with $0 \le \eta < \frac{1}{4}$:
- In $H_{11}$: $|u - v| \le \eta M < M$ contributes only $u = v$ ($2n^2\delta$), while $u + v \in [2M, \frac{5}{2}M)$ hits $h x$ **only** at $h = 2$ ($u + v = 2x \iff A_3(V)$). Thus $H_{11} = 2n^2\delta - c_2(\delta) A_3(V)$.
- In $H_{22}$: $2|u - v| \le 2\eta M < \frac{1}{2}M < M$ contributes only $u = v$ ($2n^2\delta$), while $2(u + v) \in [4M, 5M)$ hits $h x$ **only** at $h = 4$ ($u + v = 2x \iff A_3(V)$), since $3(1+\eta)M < \frac{15}{4}M < 4M$ and $5M > 4(1+\eta)M$. Thus $H_{22} = 2n^2\delta - c_4(\delta) A_3(V)$.
- In $H_{12}$: $2v - u \in [(1-\eta)M, (1+2\eta)M) \subset (\frac{3}{4}M, \frac{3}{2}M)$ hits $h x$ **only** at $h = 1$ ($2v - u = x \iff u + x = 2v$, count $A_3(V)$), while $u + 2v \in [3M, \frac{15}{4}M)$ hits $h x$ **only** at $h = 3$ ($u + 2v = 3x$, count $B_{1,2;3}(V)$). Thus $H_{12} = c_1(\delta) A_3(V) - c_3(\delta) B_{1,2;3}(V)$.

Substituting into $(H_{11} + H_{22} - 2 H_{12})/(2n)$ yields the exact identity. $\square$

### Theorem 1B (Exact 3-Term Dyadic Chebyshev Identity on Every $\frac{9}{8}$-Flat Set)
Let $D_3(x) := c_0\sin(2\pi x) - c_1\sin(4\pi x) + c_2\sin(8\pi x)$ with $\|c\|_2^2 = c_0^2 + c_1^2 + c_2^2 > 0$. For **every** finite $V \subset \mathbb{Z}_{>0}$ satisfying $\max V < \frac{9}{8}\min V$ and every $\delta \in (0, \frac{1}{2})$:
$$\mathbb{E}_{\mu_{D_3, V, 1}}[M_V(\delta)] = 2n\delta - \frac{c_0^2 c_2 + c_1^2 c_4 + c_2^2 c_8 + 2c_0 c_1 c_1 + 2c_1 c_2 c_2}{\|c\|_2^2}\frac{A_3(V)}{n} + \frac{2c_0 c_1 c_3 + 2c_1 c_2 c_6}{\|c\|_2^2}\frac{B_{1,2;3}(V)}{n} + \frac{2c_0 c_2}{\|c\|_2^2}\frac{c_3 B_{1,3;4}(V) - c_5 B_{1,4;5}(V)}{n}.$$

*Proof.* Write $V \subset [M, (1+\eta)M]$ with $0 \le \eta < \frac{1}{8}$. Then $V, 2V, 4V$ are pairwise disjoint, so $\int_{\mathbb{T}} 2 S_{D_3, V}^2 = \|c\|_2^2 n$. Every cross-pair $(2^a, 2^b)$ ($a, b \in \{0, 1, 2\}$) isolates a unique harmonic $h$:
- $(1,1)$: $u+v \in [2M, \frac{9}{4}M) \implies h=2$ ($A_3$);
- $(2,2)$: $2(u+v) \in [4M, \frac{9}{2}M) \implies h=4$ ($A_3$);
- $(4,4)$: $4(u+v) \in [8M, 9M) \implies h=8$ ($A_3$);
- $(1,2)$: $2v-u \in (\frac{7}{8}M, \frac{5}{4}M) \implies h=1$ ($A_3$), $2v+u \in [3M, \frac{27}{8}M) \implies h=3$ ($B_{1,2;3}$);
- $(2,4)$: $4v-2u \in (\frac{7}{4}M, \frac{5}{2}M) \implies h=2$ ($A_3$), $4v+2u \in [6M, \frac{27}{4}M) \implies h=6$ ($B_{1,2;3}$);
- $(1,4)$: $4v-u \in (\frac{23}{8}M, \frac{7}{2}M) \implies h=3$ ($4v - u = 3x \iff u + 3x = 4v$, count $B_{1,3;4}$), $4v+u \in [5M, \frac{45}{8}M) \implies h=5$ ($B_{1,4;5}$).

Summing $c_a c_b (-1)^{a+b} H_{2^a, 2^b} / (\|c\|_2^2 n)$ gives the exact formula. $\square$

**Chebyshev Path-Graph Eigenvector:** In the small-$\delta$ limit $c_h(\delta) \approx 2\delta$, the coefficient multiplying $-\frac{2\delta A_3(V)}{n}$ in the $J$-term dyadic kernel $D_J(x) = \sum_{j=0}^{J-1} (-1)^j c_j \sin(2\pi \cdot 2^j x)$ is the exact quadratic form of $I + A_{P_J}$ (where $A_{P_J}$ is the adjacency matrix of the $J$-vertex path graph), maximized at $c_j = \sin\!\left(\frac{\pi(j+1)}{J+1}\right)$ with gain factor $1 + 2\cos\!\left(\frac{\pi}{J+1}\right)$:
- $J = 1$: $1.000$ (PR #61 $S_V^2$);
- $J = 2$: $2.000$ ($D_2 = (1, -1)$);
- $J = 3$: $1 + \sqrt{2} = 2.414$ ($[1, -\sqrt{2}, 1]$, cleanly approximated in integers by **$D_3 = (5, -7, 5)$**!).

---

## 3. Theorem 2: Exact Odd vs. Even Sign-Locking Dichotomy (`HYPOTHESIS` + `REPRODUCED`)

Why not replace sines by zero-mean **even** antipodal cosines $E_2(x) := \cos(2\pi x) - \cos(4\pi x)$, which vanish to order $O(x^2)$ at $0$ and peak directly at the antipode $x = \frac{1}{2}$ with value $-2$?

### Theorem 2 (Exact Even Cancellation Identity on Every $\frac{5}{4}$-Flat Set)
For **every** finite $V \subset \mathbb{Z}_{>0}$ with $\max V < \frac{5}{4}\min V$ and $\delta \in (0, \frac{1}{2})$, the even kernel $E_2(x) = \cos(2\pi x) - \cos(4\pi x)$ satisfies
$$\mathbb{E}_{\mu_{E_2, V, 1}}[M_V(\delta)] = 2n\delta - \frac{2c_1(\delta) - c_2(\delta) - c_4(\delta)}{2}\frac{A_3(V)}{n} - c_3(\delta)\frac{B_{1,2;3}(V)}{n}.$$

*Proof.* Identical to Theorem 1A, except $2\cos(2\pi a u t)\cos(2\pi b v t) = \cos(2\pi(a u - b v)t) \mathbf{+} \cos(2\pi(a u + b v)t)$ flips the sign of every sum term $a u + b v$ from $-$ to $+$. Hence $H_{11}^{\mathrm{even}} = 2n^2\delta \mathbf{+} c_2 A_3$, $H_{22}^{\mathrm{even}} = 2n^2\delta \mathbf{+} c_4 A_3$, and $H_{12}^{\mathrm{even}} = c_1 A_3 \mathbf{+} c_3 B_{1,2;3}$, giving $(H_{11}^{\mathrm{even}} + H_{22}^{\mathrm{even}} - 2 H_{12}^{\mathrm{even}})/(2n)$. $\square$

**Why Odd Crushes Even:** At small $\delta$, $c_h(\delta) = 2\delta(1 - O(h^2\delta^2))$, so:
- In **Even $E_2$**: $2c_1 - c_2 - c_4 = O(\delta^3) \approx \mathbf{0}$ — the $A_3(V)$ gain **cancels to zero**!
- In **Odd $D_2$**: $2c_1 + c_2 + c_4 \approx \mathbf{8\delta}$ — all four $A_3(V)$ terms **lock constructively with the same negative sign**!

Check 1 (`REPRODUCED`) verifies **exact `Fraction` interval equality** (`lo == p_lo and hi == p_hi`) for all three formulas ($D_2$, $D_3$, $E_2$) simultaneously:
- `1D-AP (24)`: Odd $D_2 = \mathbf{0.6880} < 1$, Odd $D_3 = \mathbf{0.6399} < 1$ vs. Even $E_2 = 1.2522$ (FAILS!).
- `Rand 80%-dense (24)`: Odd $D_2 = \mathbf{0.9764} < 1$, Odd $D_3 = \mathbf{0.9465} < 1$ vs. Even $E_2 = 1.3992$ (FAILS!).

---

## 4. Theorem 3: Universal $D_3(5,-7,5)$ at Degree $m = 2$, Multi-Scale Product Quadrature, and Block-Bonferroni Fusion (`HYPOTHESIS` + `REPRODUCED`)

Fix the single universal 3-term integer odd kernel
$$D_3(x) := 5\sin(2\pi x) - 7\sin(4\pi x) + 5\sin(8\pi x).$$

### Theorem 3A (Universal $D_3(5,-7,5)$ Degree-$m=2$ Local Defect Across 1D–4D GAPs and Sparse Flat Sets, `REPRODUCED` Check 2)
Evaluated at $\delta_0 = \frac{1}{5n+1}$ in pure exact integer/`Fraction` arithmetic (via exact sparse inner-product convolution of $p_2 = S_{D_3}^2$ onto target harmonics $h v$), one fixed kernel crushes PR #61's uniform $S_V^4$ across every tested geometry:

| Base Template $A$ | PR #61 Uniform $S_V^4$ $\kappa_2$ | **PR #64 $D_3(5,-7,5)$ $\kappa_2$** | Gain / Milestone |
| --- | --- | --- | --- |
| `1D-AP (20)` | $\ge 0.4191$ | **$\mathbf{0.0587}$** | **$7.1\times$ lower** (beats AP $m=3$'s $0.200$ by $3.4\times$!) |
| `2D-GAP 5x5 (25)` | $\ge 0.8423$ (FAILS $< 0.50$) | **$\mathbf{0.2394} < 0.50$** | **$3.5\times$ lower** (half of PR #62 $m=3$'s $0.483$ at $m=2$!) |
| `3D-GAP 3x3x3 (27)` | $\ge 1.1802$ (FAILS $< 1$!) | **$\mathbf{0.4312} < 0.50$** | **First-ever 3D-GAP below PR #62's $< 0.50$ all-$\alpha$ threshold!** |
| `4D-GAP 3x3x2x2 (36)` | $\ge 1.2445$ (FAILS $< 1$!) | **$\mathbf{0.8226} < 1.00$** | **First-ever 4D-GAP certified $< 1$ at $m=2$!** |
| `Rand 30%-dense (24)` ($70\%$ deleted!) | $\ge 0.6254$ (FAILS $< 0.50$) | **$\mathbf{0.3817} < 0.50$** | **First-ever $70\%$-deleted random flat block below $< 0.50$!** |
| `Rand 12%-dense (24)` ($88\%$ deleted!) | $\ge 1.1228$ (FAILS $< 1$!) | **$\mathbf{0.9082} < 1.00$** | **Certifies $88\%$-deleted random flat blocks $< 1$ at $m=2$!** |

### Theorem 3B & 3C (Multi-Scale Dyadic Product Quadrature + Block-Bonferroni Fusion at Degree $m = 2$)
Let $V = B \sqcup R$ with $B = \bigsqcup_{j=1}^s B_j$, $B_j = d_j \cdot A_j$, and set
$$P_j^{(D_3, 2)}(t) := \frac{S_{D_3, B_j}(t)^4}{\int_{\mathbb{T}} S_{D_3, B_j}(u)^4\,du} \ge 0, \qquad \mathcal{P}(t) := \prod_{j=1}^s P_j^{(D_3, 2)}(t) \ge 0.$$
Every frequency of $P_j^{(D_3, 2)}$ lies in $d_j\mathbb{Z} \cap [-16\max B_j, 16\max B_j]$ (since $2m \max h = 4 \cdot 4 = 16$). By the exact dilation-factorization proof of PR #63 Theorem 3A, under the single scale-gap condition
$$d_{j+1} > H_B \max B_j + 16 \sum_{i=1}^j \max B_i \qquad (j = 1, \dots, s - 1)$$
(with $H_B > 16 \max_j (\max A_j / \min A_j)$), we obtain $\widehat{\mathcal{P}}(0) = 1$, exact low-harmonic factorization $\widehat{\mathcal{P}}(h v) = \widehat{P_{j_0}^{(D_3, 2)}}(h v)$ ($v \in B_{j_0}$, $1 \le |h| < H_B$), degree $K_{\mathcal{P}} = 16\sum_{j=1}^s \max B_j$, and the scale-invariant trapezoid bound
$$\mathbb{E}_{\mu_{\mathcal{P}}}[M_B(\delta_0)] \le U_B^{(D_3, 2)} := \sum_{j=1}^s \left(\mathbb{E}_{\mu_{D_3, A_j, 2}}\big[T_{\delta_0, \varepsilon_B}(A_j)\big] + \frac{2|A_j|}{\pi^2 \varepsilon_B (H_B - 1)}\right).$$
Therefore:
1. **Pure First-Moment (Theorem 3B, Zero $Q_5$/Combs):** If $\min R > K_{\mathcal{P}}$, then $\mathbb{E}_{\mu_{\mathcal{P}}}[M_R(\delta_0)] = 2|R|\delta_0$ identically (zero structure assumed on $R$), so $U_B^{(D_3, 2)} + 2|R|\delta_0 < 1 \implies g_V(\delta_0) > 0$.
2. **All-$\alpha$ Block-Bonferroni Fusion (Theorem 3C, via PR #62):** If $R = \bigsqcup_{a=1}^q u_a \cdot S_a$ satisfies $u_1 > K_{\mathcal{P}}$ and $u_{a+1} > H_R \sum_{i \le a} u_i + K_{\mathcal{P}}$ with $p_a \le \frac{1}{2}$ and $\Lambda_R \le 2$, then $\mathbb{E}_{\mu_{\mathcal{P}}}[\mathbf{1}_{M_V=0}] \ge L_{1/2}(\Lambda_R) - E_{\mathrm{tail}}(q, \eta) - U_B^{(D_3, 2)}$.

### Pure-`Fraction` Certified Multi-Scale Results (Checks 3–4, `REPRODUCED`)
Every multi-scale construction below chooses $3\min B_1 \mid d_j$ ($j \ge 2$) so the single-cluster probe $t = \frac{1}{3\min B_1}$ hits `min_dist == 0` on $B_2$ (and every base template is divisible by $2, 3, 4, 5, 6$, killing $t = 1/2 \dots 1/6$):

| Check | Multi-Scale Construction | $N = n + 1$ | Certified Bound (Pure `Fraction`) |
| --- | --- | --- | --- |
| **3A Pure First-Moment** | $5 \times \text{1D-AP}(20)$ $+$ **$87$ arbitrary shifted-Wills $R$ ($46.5\%$ arbitrary $R$!)** | $188$ | $\mathbb{E}_{\mu_{\mathcal{P}}}[M_V] \le \mathbf{0.96179} < 1$ |
| **3B Pure First-Moment** | $5 \times \text{4D-GAP }(3\times 3\times 2\times 2)$ $+$ $10$ arbitrary shifted-Wills $R$ | $191$ | $\mathbb{E}_{\mu_{\mathcal{P}}}[M_V] \le \mathbf{0.89134} < 1$ |
| **3C Pure First-Moment** | $5 \times \text{Rand }12\%\text{-dense}(24)$ $+$ $5$ arbitrary shifted-Wills $R$ | $126$ | $\mathbb{E}_{\mu_{\mathcal{P}}}[M_V] \le \mathbf{0.95612} < 1$ |
| **4A 3D-GAP Sweep** | $\alpha = 0.10, 0.25, 0.50, 0.75, 0.90$ ($90\%$ down to $10\%$ $R$) | $109$–$271$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge \mathbf{+0.1097}$ to $\mathbf{+0.4537} > 0$ |
| **4B 3D-GAP Cocktail** | $4 \times \text{3D-GAP }(3\times 3\times 3)$ $+$ $50\%$ 4-species cocktail $R$ ($108$) | $217$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge \mathbf{+0.14572} > 0$ |
| **4C 2D-GAP Cocktail** | $4 \times \text{2D-GAP }(5\times 5)$ $+$ $50\%$ 4-species cocktail $R$ ($100$) at $m=2$ | $201$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge \mathbf{+0.23955} > 0$ |
| **4D Sparse Random Cocktail** | $4 \times \text{Rand }30\%\text{-dense}(24)$ $+$ $50\%$ 4-species cocktail $R$ ($96$) | $193$ | $\mathbb{E}[\mathbf{1}_{M_V=0}] \ge \mathbf{+0.17057} > 0$ |

---

## 5. Honest Boundaries, Preserved Negative Findings, and Open Questions

1. **Even Antipodal Kernel Failure (`REPRODUCED`, Check 6A):** Both $E_2(x) = \cos(2\pi x) - \cos(4\pi x)$ ($\kappa_2 \ge 1.3878$) and $E_3(x) = 5\cos(2\pi x) - 8\cos(4\pi x) + 3\cos(6\pi x)$ ($\kappa_2 \ge 1.6298$) fail badly on 3D-GAP $3 \times 3 \times 3$ at $m = 2$, matching Theorem 2's algebraic cancellation proof.
2. **Flat-Ratio Identity Cutoff (`REPRODUCED`, Check 6B):** Theorem 1A's exact 2-term formula matches to exact `Fraction` equality on $\frac{5}{4}$-flat sets, and diverges on `{10..19}` (ratio $1.9$) where cross-harmonics enter (`1.0157` true vs `0.8025` formula).
3. **4D-GAP `< 0.50` & $6\%$-Dense Sparse Boundary (`REPRODUCED`, Check 6C):** Under $D_3(5,-7,5)$ at $m = 2$, `4D-GAP 3x3x2x2` achieves $\kappa_2 = 0.8226 < 1$ (multi-scale pure first-moment succeeds) but stays above PR #62's $0.50$ all-$\alpha$ fusion threshold; and `Rand 6%-dense (24)` stays $> 1$ (`1.1156`).
4. **Open Question (`OPEN QUESTION`):** How low in additive energy $E_4(V)/n^3$ can higher-order dyadic odd kernels $D_J$ (at $m = 2, 3$) push before meeting the dispersion/inverse threshold where low-energy sets are handled unconditionally without lacunary scale separation?

---

## 6. Reproducibility

```bash
python3 -W error research/dec16-dyadic-antiphase-quadrature-and-higher-dgap-lrc/check_dyadic_antiphase_quadrature_lrc.py
```

All 6 checks execute in $\approx 3.0\text{s}$ in pure Python standard library (`int`, `fractions.Fraction`) with zero external dependencies and zero floating-point trust in certification.
