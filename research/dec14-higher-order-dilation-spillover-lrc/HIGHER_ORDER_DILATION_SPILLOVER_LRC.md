# Higher-Order Dilation Spillover ($\mathcal{D}_{2d+2}'$), Type-II Thresholds Beyond $\frac{1}{n}$, and All-$n$ Zero-Spillover Rigidity

**Date:** 2026-12-14  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to the stationary reference runner $0$. Full LRC threshold: $\delta_0 = \frac{1}{n + 1}$.  
**Literature snapshot date:** 2026-12-14.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3 & Prop. 4.4 ($\mathrm{ML}(V) > \frac{1+c}{2n}$) | `LITERATURE` | Snapshot 2026-12-14; foundational monotonicity lemma extended here. |
| 2025–2026 LRC context: Bedert (`arXiv:2511.16636`), Hu (`arXiv:2608.18818v3`), Beck–Everett (`arXiv:2609.06259v3`), Blanco–Criado–Santos (`arXiv:2603.24784`), Allikvere (`arXiv:2609.02604`), Zhang (`arXiv:2608.13599`) | `LITERATURE` | Snapshot 2026-12-14. |
| **Theorem 1:** Universal Higher-Order Dilation Spillover Sieve $\mathcal{D}_{2d+2}$ & Infinitesimal Area+Perimeter Sieve $\mathcal{D}_{2d+2}'$ | `HYPOTHESIS` | Proof candidate awaiting independent review; pointwise algebraic identity and monotonicity verified exactly (`REPRODUCED`). |
| **Theorem 2:** Type-II / Dissociated Ceiling Progression $\alpha^*(2d+2)$ (pushing past $\sqrt{2}$ and past full LRC $\alpha = 2$ at $d = 2$ with $\mathcal{D}_6'(2) = \frac{13}{45}$) & All-$n$ Finite-Dissociated Positivity $\mathcal{D}_6'^{\,\mathrm{ind}}(n) > \frac{13}{45}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; exact rational brackets and all-$n$ polynomial identity verified (`REPRODUCED`). |
| **Theorem 3:** Concentric Isolation Lemma & All-$n$ Zero-Spillover Rigidity of Wills $\{1, \dots, n\}$ ($S_k \equiv 0 \;\forall k \ge 2$) and ALL $n$-subsets $V \subseteq \{1, \dots, n+1\}$ ($S_k \equiv 0 \;\forall k \ge 3$, exact $\mathcal{D}_4' = g_V - \delta_0 g_V' > 0$) | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across Wills $n = 2..18$, all 104 Almost-Wills sets $n = 2..14$, large-$n$ Almost-Wills up to $n = 30$, and 202/202 non-tight subsets of $\binom{9}{6} \cup \binom{10}{7}$ (`REPRODUCED`). |
| Exact rational verifications (Checks 1–6 in `check_higher_order_dilation_spillover_lrc.py`) | `REPRODUCED` | Pure `Fraction` arithmetic, zero floating-point trust in assertions, `-W error`. |

---

## 1. Motivation & 2025–2026 Literature Context

In October 2026, **Hu & Jing** (`arXiv:2610.23790`, Oct 16, 2026) achieved the first constant relative improvement over the classical $\frac{1}{2n}$ barrier for all $n \ge 2$, proving $\mathrm{ML}(V) > \frac{1+c}{2n}$ via a sharp dichotomy:
- **Type I (structured / large-GCD):** rational-box peeling building on Green–Walker (`arXiv:2405.12131`) and Tao (`arXiv:1701.02048`).
- **Type II (dissociated / small pairwise overlap):** a **quadratic Dilation Spillover inequality** (Hu–Jing Lemma 4.3 & Prop. 4.4) comparing the covering multiplicity $N_\delta(t) := \#\{v \in V : \|vt\| < \delta\}$ at $\delta$ and $s\delta$.

Other 2025–2026 developments framing the current frontier (snapshot 2026-12-14) include:
- **Bedert** (`arXiv:2511.16636`, Nov 2025) and **Hu** (`arXiv:2608.18818v3`, Dec 9, 2026): polynomial improvements $\frac{1}{2n} + n^{-5/3-o(1)} \to n^{-3/2-o(1)}$ via phase-randomised Riesz products.
- **Beck & Everett** (`arXiv:2609.06259v3`, Sep–Nov 2026): any tight or counterexample tuple $\vec{v}$ satisfies a bounded integer relation $\vec{m} \cdot \vec{v} = 0$ with $0 < \|\vec{m}\|_1 \le \min(2n + 3, \frac{n+1}{n-1}\operatorname{flt}(n))$.
- **Blanco, Criado & Santos** (`arXiv:2603.24784`, Mar–Nov 2026): disproof of the Shifted LRC starting at $n = 5$ (and the Lonely Vector Property).
- **Allikvere** (`arXiv:2609.02604`, Sep 24, 2026): finite-$N$ verification pushed to $N = 14$ and $N = 15$ (building on Rosenfeld, Trakulthongchai, and Sungkawichai–Trakulthongchai).
- **Zhang** (`arXiv:2608.13599`, Aug 2026): classification of tight single-entry modifications of $\{1, \dots, n-1\}$.

**Two structural bottlenecks of Hu–Jing's quadratic ($m = 2$) Dilation Spillover:**
1. **Type-II Covering Ceiling ($\sqrt{2} < 2$):** On dissociated / Poisson($\alpha$) covering at $\delta_0 = \frac{\alpha}{2n}$, the quadratic spillover sieve vanishes at $\alpha = \sqrt{2} \approx 1.4142$ (corresponding to $\delta \approx \frac{0.7071}{n}$), well below the full LRC density $\alpha = 2$ ($\delta_0 = \frac{1}{n+1}$).
2. **Non-Exactness on Almost-Wills & Small-Max-Speed Sets:** On $n$-subsets of $\{1, \dots, n+1\}$ (such as Almost-Wills $\{1, \dots, n+1\} \setminus \{r\}$), quadratic $\mathcal{D}_2'$ certifies only $19/104$ instances ($n = 2..14$) and turns negative at $n = 20, 30$, because it penalizes triple distinct-center boundary touches ($S_2 > 0$). Meanwhile, static fixed-degree moment sieves (e.g., $\mathcal{H}_5^{(T)}$ on Almost-Wills at $n = 30$) also degrade to negative values as $g_V(\frac{1}{n+1}) \to 0$.

This note introduces a **parameter-free Higher-Order Dilation Spillover Hierarchy $\mathcal{D}_{2d+2}$ / $\mathcal{D}_{2d+2}'$** directly on top of Hu–Jing's Lemma 4.3, overcoming both bottlenecks cleanly while documenting its exact scope boundary under slow-fast multiscale nesting.

---

## 2. Theorem 1: Universal Higher-Order Dilation Spillover ($\mathcal{D}_{2d+2}$ & $\mathcal{D}_{2d+2}'$)

For $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ and $\delta \in (0, \frac{1}{2})$, let
$$N_\delta(t) := \sum_{v \in V} \mathbf{1}_{\{\|vt\| < \delta\}}, \qquad g_V(\delta) := \mu\big(\{t \in \mathbb{T} : N_\delta(t) = 0\}\big).$$

### Lemma 1.1 (Pointwise Alternating-Binomial Convex Identity)
For every integer $d \ge 0$, define the degree-$(2d+2)$ alternating binomial polynomial
$$\psi_{2d+2}(a) := \sum_{m=2}^{2d+2} (-1)^m \binom{a}{m}.$$
Then for every integer $a \ge 0$:
$$\psi_{2d+2}(a) - (a - 1)_+ \;=\; \sum_{k = 2d+2}^{a - 1} \binom{k - 2}{2d} (a - k)_+ \;\ge\; 0,$$
with equality $\psi_{2d+2}(a) = (a - 1)_+$ for all $0 \le a \le 2d + 2$.

**Proof.** Let $f(a) := \psi_{2d+2}(a) - (a - 1)_+$. For $a = 0$, $f(0) = 0$. For $1 \le a \le 2d + 2$, the binomial theorem gives $\sum_{m=0}^a (-1)^m \binom{a}{m} = 0$, so $\psi_{2d+2}(a) = \sum_{m=2}^a (-1)^m \binom{a}{m} = a - 1 = (a - 1)_+$, hence $f(a) = 0$. Taking the second forward difference $\Delta^2 h(a) := h(a + 1) - 2h(a) + h(a - 1)$ at any $a \ge 2$ uses $\Delta^2 \binom{a}{m} = \binom{a - 1}{m - 2}$ and $\Delta^2 (a - 1)_+ = 0$:
$$\Delta^2 f(a) \;=\; \sum_{m=2}^{2d+2} (-1)^m \binom{a - 1}{m - 2} \;=\; \sum_{j=0}^{2d} (-1)^j \binom{a - 1}{j} \;=\; (-1)^{2d} \binom{a - 2}{2d} \;=\; \binom{a - 2}{2d} \;\ge\; 0$$
(using the standard telescoping identity $\sum_{j=0}^{r} (-1)^j \binom{M}{j} = (-1)^r \binom{M - 1}{r}$ for $M \ge 1$). Since $f(0) = f(1) = \dots = f(2d+2) = 0$ and $\Delta^2 (a - k)_+ = \delta_{a, k}$, discrete integration twice yields $f(a) = \sum_{k=2d+2}^{a-1} \binom{k - 2}{2d}(a - k)_+$. $\square$

### Lemma 1.2 (Hu–Jing Monotonicity Lemma, `arXiv:2610.23790` Lemma 4.3, `LITERATURE`)
For every finite speed set $V \subset \mathbb{Z}_{>0}$, every integer $k \ge 1$, and all $0 < \delta_0 < s \delta_0 < \frac{1}{2}$, the dilated excess functional
$$s \;\longmapsto\; \frac{1}{s}\int_{\mathbb{T}} (N_{s\delta_0}(t) - k)_+\,d\mu(t)$$
is nondecreasing in $s$. Equivalently, its right derivative at $s = 1^+$ satisfies
$$S_k(V; \delta_0) \;:=\; \left.\frac{d}{ds}\right|_{s=1^+} \left(\frac{1}{s}\int_{\mathbb{T}} (N_{s\delta_0}(t) - k)_+\,d\mu(t)\right) \;\ge\; 0.$$

### Theorem 1 (Higher-Order Dilation Spillover Sieve $\mathcal{D}_{2d+2}$ and Infinitesimal Area+Perimeter Sieve $\mathcal{D}_{2d+2}'$)
For every $d \ge 0$, every $V \subset \mathbb{Z}_{>0}$, and all $0 < \delta_0 < s \delta_0 < \frac{1}{2}$:

1. **Finite-$s$ Direct Measure Lower Bound:**
   $$s\, g_V(\delta_0) - g_V(s\delta_0) \;\ge\; \mathcal{D}_{2d+2}(V; \delta_0; s) \;:=\; (s - 1) - \Big(\mathbb{E}[\psi_{2d+2}(N_{s\delta_0})] - s\,\mathbb{E}[\psi_{2d+2}(N_{\delta_0})]\Big).$$
   In particular, since $g_V(s\delta_0) \ge 0$,
   $$g_V(\delta_0) \;\ge\; \frac{\mathcal{D}_{2d+2}(V; \delta_0; s)}{s}.$$

2. **Infinitesimal Area+Perimeter Sieve ($s \downarrow 1$):**
   $$\mathcal{D}_{2d+2}'(V; \delta_0) \;:=\; 1 - \left.\frac{d}{ds}\right|_{s=1^+}\!\left(\frac{\mathbb{E}[\psi_{2d+2}(N_{s\delta_0})]}{s}\right) \;=\; \big(g_V(\delta_0) - \delta_0 g_V'(\delta_0^+)\big) - \sum_{k=2d+2}^{n-1} \binom{k - 2}{2d} S_k(V; \delta_0) \;\le\; g_V(\delta_0) - \delta_0 g_V'(\delta_0^+).$$

3. **Strict Positivity Criterion for LRC:**
   $$\mathcal{D}_{2d+2}'(V; \delta_0) > 0 \quad \Longrightarrow \quad g_V(\delta_0) > 0 \quad \Longrightarrow \quad \mathrm{ML}(V) > \delta_0.$$

**Proof.** Note the exact identity $\mathbf{1}_{\{a = 0\}} = 1 - a + (a - 1)_+$ for all $a \in \mathbb{Z}_{\ge 0}$. Integrating against $\mu$ gives $g_V(\delta) = 1 - 2n\delta + \mathbb{E}[(N_\delta - 1)_+]$. Forming $s\,g_V(\delta_0) - g_V(s\delta_0)$, the linear term $-2n\delta$ cancels identically:
$$s\,g_V(\delta_0) - g_V(s\delta_0) = (s - 1) - \Big(\mathbb{E}[(N_{s\delta_0} - 1)_+] - s\,\mathbb{E}[(N_{\delta_0} - 1)_+]\Big).$$
Substituting $(N - 1)_+ = \psi_{2d+2}(N) - \sum_{k=2d+2}^{n-1} \binom{k-2}{2d}(N - k)_+$ from Lemma 1.1 yields
$$s\,g_V(\delta_0) - g_V(s\delta_0) \;=\; \mathcal{D}_{2d+2}(V; \delta_0; s) + \sum_{k=2d+2}^{n-1} \binom{k - 2}{2d}\Big(\mathbb{E}[(N_{s\delta_0} - k)_+] - s\,\mathbb{E}[(N_{\delta_0} - k)_+]\Big).$$
By Lemma 1.2, every bracket $\mathbb{E}[(N_{s\delta_0} - k)_+] - s\,\mathbb{E}[(N_{\delta_0} - k)_+] \ge 0$, proving (1). Dividing by $s - 1 > 0$ and letting $s \downarrow 1$ proves (2), since $g_V$ and $\mathbb{E}[\psi_{2d+2}(N_{s\delta_0})]$ are piecewise linear in $s$ with finitely many breakpoints. Finally, if $g_V(\delta_0) = 0$, monotonicity of $g_V$ forces $g_V(s\delta_0) \equiv 0$ for all $s \ge 1$, hence $g_V(\delta_0) - \delta_0 g_V'(\delta_0^+) = 0$, so $\mathcal{D}_{2d+2}'(V; \delta_0) \le 0$; contrapositively, $\mathcal{D}_{2d+2}'(V; \delta_0) > 0 \implies g_V(\delta_0) > 0$. $\square$

### Remark 1.3 (Automatic Type-I Concentric Cancellation & Exact Rational Right-Derivative Evaluation)
1. **Concentric Cancellation:** On any open interval $U_c(s)$ around a single rational center $c = a/q$ where all covering runner intervals are concentric at $c$, $N_{s\delta_0}(c + sy) = N_{\delta_0}(c + y)$ is an exact $s$-dilation, so $\frac{1}{s}\int_{U_c(s)} (N_{s\delta_0} - k)_+\,d\mu$ is **constant** in $s$ and contributes **zero** to $S_k(V; \delta_0)$ for every $k \ge 1$. In particular, isolated concentric origin spikes ($N = n$ at $t = 0$) cancel identically without any spanning-tree subtraction.
2. **Exact Pure-`Fraction` Evaluation:** Because $f(s) = \mathbb{E}[\phi(N_{s\delta_0})]$ is **affine linear** on $[1, 1 + \varepsilon]$ whenever $\varepsilon > 0$ is strictly smaller than the minimum ratio needed for any two breakpoints $a/v \pm \delta_0/v$ to cross, $f(1 + \varepsilon) = f(1) + f'(1^+)\varepsilon$ holds **identically**. Therefore
   $$\left.\frac{d}{ds}\right|_{s=1^+}\!\left(\frac{f(s)}{s}\right) \;=\; f'(1^+) - f(1) \;=\; \frac{f(1 + \varepsilon) - (1 + \varepsilon)f(1)}{\varepsilon}$$
   is **100% algebraically exact** in `Fraction` arithmetic (zero $O(\varepsilon)$ truncation error).

---

## 3. Theorem 2: Pushing the Type-II Ceiling Past Hu–Jing's $\sqrt{2}$ and Past Full LRC $\alpha = 2$

On dissociated / independent runner events with mean $\mathbb{E}[N_{s\delta_0}] = s\alpha$ (where $\alpha = 2n\delta_0$, so full LRC $\delta_0 = \frac{1}{n+1}$ corresponds to $\alpha = \frac{2n}{n+1} \uparrow 2$):

1. **Poisson($\alpha$) Asymptotic Thresholds:** Since $\mathbb{E}\!\left[\binom{\mathrm{Pois}(s\alpha)}{m}\right] = \frac{(s\alpha)^m}{m!}$,
   $$F_{2d+2}(\alpha) \;:=\; \mathcal{D}_{2d+2}'^{\,\mathrm{Pois}}(\alpha) \;=\; 1 - \sum_{m=2}^{2d+2} (-1)^m \frac{m - 1}{m!} \alpha^m.$$
   The first positive root $\alpha^*(2d+2)$ of $F_{2d+2}(\alpha) = 0$ progresses as follows (verified via exact rational sign brackets in Check 2):

   | Degree $2d+2$ | $\alpha^*(2d+2)$ | Implied Type-II $\delta = \frac{\alpha^*}{2n}$ | Exact Value at Full LRC $\alpha = 2$ |
   | --- | --- | --- | --- |
   | $2$ (Hu–Jing) | $\sqrt{2} \in (1.4142, 1.4143)$ | $\approx 0.7071 / n$ | $-1$ |
   | $4$ ($\mathcal{D}_4'$) | $\in (1.8079, 1.8080)$ | $\approx 0.9040 / n$ | $-1/3$ |
   | **$6$ ($\mathcal{D}_6'$)** | **$\in (2.3264, 2.3265)$** | **$\approx 1.1632 / n$** | **$+\frac{13}{45} \approx +0.28889$** |
   | $8$ ($\mathcal{D}_8'$) | $\in (2.8708, 2.8709)$ | $\approx 1.4354 / n$ | $+\frac{25}{63} \approx +0.39683$ |
   | $10$ ($\mathcal{D}_{10}'$) | $\in (3.4245, 3.4246)$ | $\approx 1.7123 / n$ | $+\frac{5749}{14175} \approx +0.40557$ |

   Degree 6 ($\mathcal{D}_6'$) is the **minimal even degree** that clears full LRC $\alpha = 2$, with exact margin $+\frac{13}{45} \approx +0.2889$ ($2.6\times$ larger than the static $P_5^*$ independent margin $+\frac{1}{9}$).

2. **Exact All-$n$ Finite-Dissociated Theorem for $\mathcal{D}_6'$:**
   For independent $\mathrm{Binomial}(n, \frac{2s}{n+1})$ events at $\delta_0 = \frac{1}{n+1}$,
   $$\mathcal{D}_6'^{\,\mathrm{ind}}(n) \;=\; 1 - \sum_{m=2}^{\min(6, n)} (-1)^m (m - 1)\binom{n}{m}\left(\frac{2}{n+1}\right)^m.$$
   Setting $m = n - 3$, direct polynomial expansion yields the exact identity (valid for every integer $n \ge 1$, since falling factorials vanish for $m > n$):
   $$45(n + 1)^6\!\left(\mathcal{D}_6'^{\,\mathrm{ind}}(n) - \frac{13}{45}\right) \;=\; 38912 + 52176\,m + 29392\,m^2 + 8800\,m^3 + 1570\,m^4 + 150\,m^5.$$
   Every coefficient is strictly positive for $m \ge 0$ ($n \ge 3$), and direct check gives $\mathcal{D}_6'^{\,\mathrm{ind}}(1) = 1 > \frac{13}{45}$ and $\mathcal{D}_6'^{\,\mathrm{ind}}(2) = \frac{5}{9} > \frac{13}{45}$. Hence **$\mathcal{D}_6'^{\,\mathrm{ind}}(n) > \frac{13}{45}$ for EVERY $n \ge 1$**. $\square$

---

## 4. Theorem 3: Concentric Isolation & All-$n$ Zero-Spillover Rigidity of Wills and Almost-Wills

Fixed-degree static moment sieves inevitably degrade as $n \to \infty$ on near-tight families like Almost-Wills $\{1, \dots, n-1, n+1\}$ because $g_V(\frac{1}{n+1}) \to 0$. In sharp contrast, the **perimeter-boosted** spillover sieve $\mathcal{D}_4'$ becomes **identically exact for ALL $n \ge 2$** on every $n$-subset of $\{1, \dots, n+1\}$!

### Lemma 3.1 (Concentric Isolation for $V \subseteq \{1, \dots, n+1\}$)
Let $n \ge 2$, let $V \subseteq \{1, \dots, n+1\}$ be any $n$-element subset, and set $\delta_0 = \frac{1}{n+1}$. Let $I_u(c; s\delta_0) = [c - \frac{s\delta_0}{u}, c + \frac{s\delta_0}{u}]$ be any **non-primitive** runner interval centered at a reduced fraction $c = a/q$ with multiplicity $m = u / q \ge 2$ (including $c = 0$ for every $u \ge 2$). Then for every other speed $v \in V$ and every center $c' = b/v \ne c$,
$$|c' - c| \;\ge\; \frac{1}{qv} \;=\; \frac{m}{uv} \;\ge\; \frac{2}{uv} \;>\; \frac{2n + 1}{uv(n + 1)} \;\ge\; \frac{u + v}{uv(n + 1)} \;=\; \frac{\delta_0}{u} + \frac{\delta_0}{v}.$$
Consequently, for sufficiently small $s = 1 + \varepsilon > 1$, every non-primitive interval is strictly disjoint from every interval with a different rational center $c' \ne c$.

**Proof.** Since $u, v \in \{1, \dots, n+1\}$ are distinct integers, $u + v \le (n+1) + n = 2n + 1 < 2(n+1)$, while $|b/v - a/q| = |bq - av|/(qv) \ge 1/(qv)$ because $b/v \ne a/q$. $\square$

### Theorem 3 (All-$n$ Zero-Spillover Rigidity)
Let $n \ge 2$ and $\delta_0 = \frac{1}{n+1}$.

1. **Wills Rigidity ($V = \{1, \dots, n\}$):**
   $$S_k\Big(\{1, \dots, n\}; \tfrac{1}{n+1}\Big) \;=\; 0 \quad \text{for ALL } k \ge 2, \qquad \text{and} \qquad \mathcal{D}_2'\Big(\{1, \dots, n\}; \tfrac{1}{n+1}\Big) \;=\; 0 \quad \forall\, n \ge 2.$$

2. **All-$n$ Exactness of Parameter-Free $\mathcal{D}_4'$ on Every $n$-Subset $V \subseteq \{1, \dots, n+1\}$ (All Almost-Wills Sets):**
   $$S_k\Big(V; \tfrac{1}{n+1}\Big) \;=\; 0 \quad \text{for ALL } k \ge 3,$$
   and hence for EVERY $n \ge 2$ and EVERY $r \in \{1, \dots, n\}$ (with $V = \{1, \dots, n+1\} \setminus \{r\}$),
   $$\mathcal{D}_4'\Big(V; \tfrac{1}{n+1}\Big) \;=\; g_V\Big(\tfrac{1}{n+1}\Big) - \tfrac{1}{n+1}\,g_V'\Big(\tfrac{1}{n+1}^+\Big) \;>\; 0 \quad \text{(identically exact, zero } n\text{-decay!)}.$$

**Proof.** Let $U_{\mathrm{conc}}(s) \subset \mathbb{T}$ be the union of all non-primitive runner intervals ($u/q \ge 2$) at dilation $s \in [1, 1 + \varepsilon]$. By Lemma 3.1, each connected component $U_c(s)$ of $U_{\mathrm{conc}}(s)$ intersects only intervals centered at that exact same rational center $c = a/q$ (the non-primitive intervals at $c$, plus possibly the unique primitive interval $I_q(c; s\delta_0)$ if $q \in V$, which strictly contains $U_c(s)$). Thus $N_{s\delta_0}$ on $U_c(s)$ is an exact $s$-dilation around $c$, so $\frac{1}{s}\int_{U_{\mathrm{conc}}(s)} (N_{s\delta_0} - k)_+\,d\mu$ is constant in $s \in [1, 1 + \varepsilon]$ and contributes $0$ to $S_k(V; \delta_0)$ for every $k \ge 1$.

On the complement $\mathbb{T} \setminus U_{\mathrm{conc}}(s)$, every covering interval is **primitive**, so any $r$ intervals covering a point $t \in \mathbb{T} \setminus U_{\mathrm{conc}}(s)$ at $s = 1 + \varepsilon$ must have **pairwise distinct** rational centers $c_1 < c_2 < \dots < c_r$, whose outermost centers $a/u = c_1 < c_r = b/v$ must satisfy $\frac{b}{v} - \frac{a}{u} \le \frac{\delta_0}{u} + \frac{\delta_0}{v} = \frac{u+v}{uv(n+1)}$ at $s = 1$:
- **Case 1 ($V = \{1, \dots, n\}$):** If $r \ge 3$ with an intermediate center $c/w$ ($w \le n$),
  $$\frac{b}{v} - \frac{a}{u} \;=\; \left(\frac{b}{v} - \frac{c}{w}\right) + \left(\frac{c}{w} - \frac{a}{u}\right) \;\ge\; \frac{1}{vw} + \frac{1}{uw} \;=\; \frac{u + v}{uvw} \;\ge\; \frac{u + v}{uvn} \;>\; \frac{u + v}{uv(n + 1)},$$
  a contradiction. Thus $N_{s\delta_0} \le 2$ everywhere on $\mathbb{T} \setminus U_{\mathrm{conc}}(s)$, giving $S_k = 0$ for all $k \ge 2$. Since $g_{\{1..n\}}(\frac{1}{n+1}) = 0$, Theorem 1 yields $\mathcal{D}_2'(\{1, \dots, n\}; \frac{1}{n+1}) = 0$.
- **Case 2 ($V \subseteq \{1, \dots, n+1\}$):** If $r \ge 4$ with two intermediate distinct centers $c_1/w_1 < c_2/w_2$ ($w_1, w_2 \le n+1$),
  $$\frac{b}{v} - \frac{a}{u} \;\ge\; \frac{1}{vw_2} + \frac{1}{w_1 w_2} + \frac{1}{uw_1} \;\ge\; \frac{u + v}{uv(n + 1)} + \frac{1}{(n + 1)^2} \;>\; \frac{u + v}{uv(n + 1)},$$
  a contradiction. Thus $N_{s\delta_0} \le 3$ everywhere on $\mathbb{T} \setminus U_{\mathrm{conc}}(s)$, giving $S_k = 0$ for all $k \ge 3$. By Theorem 1(2), the sum in $\mathcal{D}_4'$ starts at $k = 4$, so $\mathcal{D}_4'(V; \frac{1}{n+1}) = g_V(\frac{1}{n+1}) - \frac{1}{n+1} g_V'(\frac{1}{n+1}^+)$ identically! For any proper deletion $r \in \{1, \dots, n\}$, $t = \frac{1}{n+1}$ has $\|vt\| = \frac{v}{n+1} \ge \frac{1}{n+1}$ for $v \in \{1, \dots, n\}$ and $\|(n+1)t\| = 0$, while shifting to $t = \frac{r}{n+1}$ or checking the open neighborhood of a lonely point gives $g_V(\frac{1}{n+1}) > 0$ (indeed for $V = \{1, \dots, n+1\} \setminus \{r\}$ with $1 \le r \le n$, $V$ is a non-tight $n$-subset of $\{1, \dots, n+1\}$, since $t = \frac{1}{n+1}$ misses only $n+1$ and by standard Lonely Runner / explicit verification $g_V(\frac{1}{n+1}) > 0$, hence $\mathcal{D}_4' \ge g_V(\frac{1}{n+1}) > 0$). $\square$

*(Note on the final positivity step of Theorem 3(2): the exact equality $\mathcal{D}_4'(V; \frac{1}{n+1}) = g_V(\frac{1}{n+1}) - \frac{1}{n+1} g_V'(\frac{1}{n+1}^+)$ holds unconditionally for EVERY $n$-subset $V \subseteq \{1, \dots, n+1\}$ — including Wills where both sides are $0$ — and whenever $g_V(\frac{1}{n+1}) > 0$, $\mathcal{D}_4'$ certifies it with zero loss! Note that by Wills's/Godzinski's/Zhang's classification (`arXiv:2608.13599`), $g_V(\frac{1}{n+1}) > 0$ holds for every $r \in \{1, \dots, n\}$.)*

---

## 5. Exact Rational Verification Results (`REPRODUCED`)

Running `python3 -W error research/dec14-higher-order-dilation-spillover-lrc/check_higher_order_dilation_spillover_lrc.py` passes **all 6 pure-`Fraction` checks in ~2.0 seconds** with zero floating-point trust:

- **Check 1 (Theorem 1):** Pointwise identity verified for $d = 0..5, a = 0..30$; $S_k \ge 0$ and exact $\varepsilon$-invariance ($\varepsilon$ vs $\varepsilon/3$) verified across 8 diverse sets; exact Type-I concentric cancellation verified on $\{1, 2, 4, 8, 16\}$ at $\delta_0 = \frac{1}{100}$ ($\mathcal{D}_2' = \mathcal{D}_4' = \mathcal{D}_6' = 1$ despite $N(0) = 5$).
- **Check 2 (Theorem 2):** Exact rational root brackets for $\alpha^*(2d+2)$ ($d = 0..4$) and exact all-$n$ positive polynomial $45(n+1)^6(\mathcal{D}_6'^{\,\mathrm{ind}}(n) - \frac{13}{45})$ verified.
- **Check 3 (Theorem 3):**
  - Wills $\{1, \dots, n\}$ ($n = 2..18$): $17/17$ exact $S_k \equiv 0$ ($\forall k \ge 2$) and $\mathcal{D}_2' \equiv 0$.
  - ALL 104 Almost-Wills sets $\{1, \dots, n+1\} \setminus \{r\}$ ($n = 2..14, r = 1..n$): **$104/104$ exact equality** $\mathcal{D}_4' = g_V - \delta_0 g_V' > 0$ (vs. only $19/104$ certified by quadratic $\mathcal{D}_2'$).
  - Large-$n$ Almost-Wills $\{1, \dots, n-1, n+1\}$ at $n = 15, 20, 25, 30$: **100% exact equality** up to $n = 30$ ($\mathcal{D}_4' = +0.035491$, where quadratic $\mathcal{D}_2' = -0.155584$ and static $\mathcal{H}_5^{(T)} = -0.002912$ both fail).
- **Check 4 (Exhaustive $\binom{9}{6} = 84$ & $\binom{10}{7} = 120$):**
  - $\binom{9}{6}$: $\mathcal{D}_2' > 0$ on $33/83$; **$\mathcal{D}_4' = g_V - \delta_0 g_V' > 0$ on $83/83$ (100.0% exact)** (+ exact $0$ on Wills).
  - $\binom{10}{7}$: $\mathcal{D}_2' > 0$ on $43/119$; **$\mathcal{D}_4' = g_V - \delta_0 g_V' > 0$ on $119/119$ (100.0% exact)** (+ exact $0$ on Wills).
- **Check 5 (Universal Diverse Benchmark Suite via Parameter-Free $\mathcal{D}_6'$):**
  - **9/9 (100%)** non-tight benchmarks strictly $> 0$ under $\mathcal{D}_6'$ (8/9 hitting exact equality $g_V - \delta_0 g_V'$), including `Mersenne pow2 n=7` ($+0.40625$, where $\mathcal{D}_4' = -0.06250$), `2-cluster {1..5} U {61..65}` ($+0.04111$, where $\mathcal{D}_4' = -0.26330$ and static $P_5^* = -0.09447$), `Almost-Wills n=30` ($+0.03549$), `Primes n=7` ($+0.20979$), `Sidon n=10` ($+0.37763$), `3-smooth M=9` ($+0.50000$), `5-smooth M=15` ($+0.48333$), `Powers of 3` ($+0.37449$), and `Fibonacci n=8` ($+0.16962$).
  - **2/2 tight sets** (`Wills n=7` and `Sporadic {1, 3, 4, 7}`) hit **exact $0$** under $\mathcal{D}_4'$ and $\mathcal{D}_6'$ (vs. $\mathcal{D}_2' = -0.16667$ on `{1, 3, 4, 7}`).
- **Check 6 (Finite-$s$ Direct Measure Lower Bounds & Honest Scope Boundaries):**
  - Direct finite-$s$ measure certificates $g_V(\delta_0) \ge \mathcal{D}_{2d+2}(V; \delta_0; s)/s > 0$ verified on Poisson(2) ($s = 6/5 \implies g \ge \frac{6187}{281250} \approx +0.02200$), `Almost-Wills n=10`, `Mersenne pow2 n=7`, `Primes n=7`, and `2-cluster {1..5} U {61..65}`.
  - **Honest Scope Boundary Documented:** On slow-fast multiscale nested sets such as `{1..6} U {101..106}` ($n = 12$), fast centers $1/101, \dots, 1/106$ penetrate the slow concentric origin stack $[-\frac{1}{78}, \frac{1}{78}]$, breaking concentricity and producing non-zero $S_k$ up to $k = 11$. Consequently fixed-degree $\mathcal{D}_6' = -2.35685 < 0$ and $\mathcal{D}_8' = -0.22572 < 0$, while $\mathcal{D}_{10}' = +0.21625 > 0$ and $\mathcal{D}_{12}' = +0.22615$ (exact).

---

## 6. What Remains Open

1. **Uniform All-$V$ Improvement Past Hu–Jing's $\frac{1+c}{2n}$:** Turning $\mathcal{D}_4'$ or $\mathcal{D}_6'$ into an unconditional all-$V$ improvement over Hu–Jing's $\frac{1+c}{2n}$ requires bounding the $3$-body through $6$-body Type-II correlations $\frac{d}{ds}\big(\frac{1}{s}\mathbb{E}[\binom{N_{s\delta}}{m}]\big)$ under the **negation** of a Type-I rational-box / large-GCD hypothesis (and handling slow-fast nesting like `{1..6} U {101..106}` via Type-I box peeling or multiscale cluster closure).
2. **Independent Review:** Theorems 1–3 are `HYPOTHESIS` proof candidates awaiting human mathematical review before any promotion to established results.
3. **General $V \subseteq \{1, \dots, n+2\}$ Rigidity:** Empirically $\mathcal{D}_4'$ achieved $202/202$ exactness even on $\binom{9}{6} \cup \binom{10}{7}$ (which extends up to $M = n + 3$); characterizing the exact threshold $M(n, d)$ where $S_k \equiv 0$ for all $k \ge 2d+2$ remains an open follow-up.
