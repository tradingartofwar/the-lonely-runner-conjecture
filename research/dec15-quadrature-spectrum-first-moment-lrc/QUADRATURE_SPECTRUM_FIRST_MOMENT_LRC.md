# Quadrature-Spectrum Measures, Exact Energy-AP Identities, and Multi-Scale First-Moment Full LRC

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner Conjecture (LRC) threshold $\delta_0 = \frac{1}{n+1}$, bad-runner count
$$M_\delta(t) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}, \qquad g_V(\delta) := \operatorname{meas}\big(\{t \in \mathbb{T} : M_\delta(t) = 0\}\big),$$
where $\|x\| := \operatorname{dist}(x, \mathbb{Z})$.

## Claim Status Summary

| Result | Status | Scope & Verification |
| :--- | :--- | :--- |
| **Theorem 1A–1C** (Exact All-$V$ $m=1$, Flat-Band All-$m$, and Phase-Defect Integral Identities) | `HYPOTHESIS` (algebraic proofs unreviewed); identities `REPRODUCED` | Exact integer/Laurent identities verified for $m = 1, 2, 3$ across symmetric, asymmetric, and non-flat sets in `check_quadrature_spectrum_first_moment_lrc.py` (Check 1). |
| **Theorem 2A–2B** (Exact AP Polynomials, All-$n$ Flat-AP / 2D-GAP Limits, Universal $R_{4,4} \le n E_4$) | `HYPOTHESIS` (proofs unreviewed); polynomials & bounds `REPRODUCED` | Exact polynomials verified for $n = 1\dots 18$, uniform ratio $\ge \frac{26}{11}$ up to $n = 100$, pure-`Fraction` bounds up to $n = 1000$, 2D-GAPs up to $10 \times 10$, shifted primes, two-block $\rho = 0.10$, AP+Sidon (Check 2). |
| **Theorem 3** (Multi-Scale Product Quadrature-Spectrum Theorem via Trapezoid Majorant) | `HYPOTHESIS` (proof unreviewed); certificates `REPRODUCED` | Pure-`Fraction` certified for $s = 2, 3, 5, 10$ scales (up to $N = 201$ total runners) with $33.3\%$–$35.0\%$ arbitrary Wills-like remainders $R$, plus a 3-scale mixed-species hybrid (2D-GAP + shifted primes + AP + $R$, $n = 56$) with zero combs and zero $Q_5$ (Check 3). |
| **Theorem 4** (Unpartitioned Wide-Ratio Single-Measure $S_V^{2m}$ Full-LRC Certifications) | `REPRODUCED` | Pure-`Fraction` interval certification of $\mathbb{E}_{\mu_{S, m}}[M_{\delta_0}] < 1$ on wide-ratio multi-scale hybrids (up to $5270\times$ span), $100\%$ doubling prime pairs, and $100\%$ 4-quadruplets where single-band $t = \frac{1}{3\min V}$ fails (Check 4), counterchecked by explicit rational witnesses $t_* \in \mathbb{Q}$ (Check 5). |
| **Honest Boundaries** (Wills $T_3 > 0$, Sidon low-$E_4$, single-octave triviality guardrail) | `REPRODUCED` | Exact `Fraction` lower bounds on Wills $\{1\dots 15\}, \{1\dots 20\}$ ($> 2.32$) and Sidon/sparse sets ($> 1.68$), plus explicit single-octave triviality guardrail (Check 6). |
| **Literature Snapshot (2026-12-15)** | `LITERATURE` | Allikvere (`arXiv:2609.02604v2`, Sept 2026) finite-$N$ frontier ($N \le 16$); *Reflections and lonely runners* (`arXiv:2612.20846v1`, Dec 2026) general-$n$ for $\max V \le (2+\varepsilon)n$; Bedert (`arXiv:2511.16636`, 2025) $\mathrm{ML}(V) \ge \frac{1}{2n} + n^{-5/3-o(1)}$ via Riesz products. |

---

## 1. Motivation: From Quadrature Peaks to One-Line First-Moment Full LRC

In PR #60 (*3D Helix Quadrature Peak Theorem*), the odd sine sum
$$S_V(t) := \sum_{v \in V} \sin(2\pi v t) = \operatorname{Im} F_V(t), \qquad F_V(t) := \sum_{v \in V} e^{2\pi i v t},$$
was shown unconditionally to achieve a large peak whenever $E_4(V)$ is large, because $\int_{\mathbb{T}} S_V^2 |F_V|^2\,dt = \frac{1}{2}(E_4(V) - Q_4(V)) > \frac{1}{7} E_4(V)$ with zero 3-body sum penalty $T_3(V)$.

A far simpler consequence emerges when we use the nonnegative trigonometric polynomials $S_V(t)^{2m}$ ($m \ge 1$) directly as **probability densities** on $\mathbb{T}$:
$$d\mu_{S, m}(t) := \frac{S_V(t)^{2m}}{\int_{\mathbb{T}} S_V(u)^{2m}\,du}\,dt.$$
Because $M_\delta(t) \in \mathbb{Z}_{\ge 0}$ is integer-valued and $d\mu_{S, m} \ll dt$, the **one-line first-moment inequality**
$$\mathbb{E}_{\mu_{S, m}}\big[M_{\delta_0}\big] < 1 \quad \Longrightarrow \quad \mu_{S, m}\big(\{t \in \mathbb{T} : M_{\delta_0}(t) = 0\}\big) > 0 \quad \Longrightarrow \quad g_V(\delta_0) > 0$$
certifies **full LRC at $\delta_0 = \frac{1}{n+1}$** with zero higher moments, zero window cutoffs, zero $B$-spline combs, and zero $Q_5$ dispersion machinery.

Crucially, we also enforce a strict **triviality guardrail**: on a *single* octave $V \subset [M, 2M)$, the single point $t = \frac{1}{3M}$ trivially yields $\|v t\| \in [\frac{1}{3}, \frac{2}{3})$, so $\mathrm{ML}(V) \ge \frac{1}{3} \ge \frac{1}{n+1}$ for all $n \ge 2$. Therefore, single-band bounds (Theorems 1B and 2) are **local building blocks**; the genuine non-trivial LRC reach of this note lies in **Theorem 3** (multi-scale products $\prod_{j=1}^s S_{B_j}(t)^{2m}$ across **arbitrarily many scales $s \ge 1$** plus up to **$36.8\%$ completely arbitrary remainders $R$**, with zero exponential $\ell^1$-norm blowup in $s$) and **Theorem 4** (unpartitioned wide-ratio certifications up to $5270\times$ span where $t = \frac{1}{3\min V}$ and $t = \frac{1}{q}$ fail).

---

## 2. Theorem 1: Exact All-$V$, All-$m$, and Phase-Defect Identities (`HYPOTHESIS`)

Recall the Fourier expansion of $M_\delta(t)$ for $0 < \delta < \frac{1}{2}$:
$$M_\delta(t) = 2 n \delta + \sum_{v \in V} \sum_{h = 1}^{\infty} c_h(\delta)\big(e^{2\pi i h v t} + e^{-2\pi i h v t}\big), \qquad c_h(\delta) := \frac{\sin(2\pi h \delta)}{\pi h}.$$

### Theorem 1A (Universal $m = 1$ Identity — Arbitrary $V \subset \mathbb{Z}_{>0}$)

For **every** finite $V \subset \mathbb{Z}_{>0}$ of size $n$ and every $0 < \delta < \frac{1}{2}$, $\int_{\mathbb{T}} S_V(t)^2\,dt = \frac{n}{2}$ unconditionally, and
$$\mathbb{E}_{\mu_{S, 1}}[M_\delta] = 2 n \delta + \frac{1}{n}\sum_{h = 1}^{\infty} c_h(\delta)\big(2 D_h(V) - A_h(V)\big),$$
where
$$D_h(V) := \#\{(u, w, v) \in V^3 : u - w = h v\}, \qquad A_h(V) := \#\{(u, w, v) \in V^3 : u + w = h v\}.$$

**Proof.** Expand $S_V(t)^2 = -\frac{1}{4}\sum_{u, w \in V} (e^{2\pi i u t} - e^{-2\pi i u t})(e^{2\pi i w t} - e^{-2\pi i w t}) = \frac{n}{2} + \frac{1}{4}\sum_{u \ne w}(e^{2\pi i (u-w)t} + e^{-2\pi i(u-w)t}) - \frac{1}{4}\sum_{u, w}(e^{2\pi i(u+w)t} + e^{-2\pi i(u+w)t})$. Multiplying by $\frac{2}{n} M_\delta(t)$ and integrating over $\mathbb{T}$ matches frequency $+h v$ (and symmetrically $-h v$) against $u - w = h v$ (contributing $+\frac{1}{2n} \cdot 2 \cdot 2 c_h(\delta) = +\frac{2}{n} c_h(\delta)$ per ordered solution) and against $u + w = h v$ (contributing $-\frac{1}{n} c_h(\delta)$ per ordered solution). $\square$

**Immediate Consequences:**
1. **Exact $T_3$ Sum-Rich Barrier ($h = 1$):** Since $u - w = v \iff w + v = u$, $D_1(V) = A_1(V) = T_3^{\mathrm{ord}}(V) := \#\{(a, b, c) \in V^3 : a + b = c\}$. Thus the $h = 1$ term is $+\frac{c_1(\delta)}{n} T_3^{\mathrm{ord}}(V) \ge 0$, explaining analytically why sum-rich sets such as Wills $\{1, \dots, n\}$ push $\mathbb{E}_{\mu_{S, 1}}[M_{\delta_0}] > 2$.
2. **Exact Octave Reduction ($\max V < 2\min V$):** When $\max V < 2\min V$, every difference satisfies $|u - w| < \min V$, so $D_h(V) = 0$ for all $h \ge 1$; also $A_1(V) = 0$ and $A_h(V) = 0$ for all $h \ge 4$. Since $A_2(V) = n + 2\,\mathrm{AP}_3(V)$ where $\mathrm{AP}_3(V) := \#\{u < v < w : u + w = 2 v\}$ and $c_3(\delta) \ge 0$ for $0 < \delta \le \frac{1}{6}$,
   $$\mathbb{E}_{\mu_{S, 1}}[M_\delta] = 2 n \delta - c_2(\delta)\!\left(1 + \frac{2\,\mathrm{AP}_3(V)}{n}\right) - \frac{c_3(\delta)}{n} A_3(V) \le 2 n \delta - c_2(\delta)\!\left(1 + \frac{2\,\mathrm{AP}_3(V)}{n}\right).$$

### Theorem 1B (Exact Flat-Band All-$m$ Master Identity)

Let $m \ge 1$ and suppose $V \subset \mathbb{Z}_{>0}$ satisfies $\max V < \left(1 + \frac{1}{2m}\right)\min V$. Then for every $0 < \delta < \frac{1}{2}$:
1. $\displaystyle \int_{\mathbb{T}} S_V(t)^{2m}\,dt = \frac{1}{4^m}\binom{2m}{m} E_{2m}(V)$, where $E_{2m}(V) := \int_{\mathbb{T}} |F_V(t)|^{2m}\,dt$.
2. Only the even harmonics $h = 2 r$ ($r = 1, \dots, m$) contribute to $\mathbb{E}_{\mu_{S, m}}[M_\delta]$:
   $$\mathbb{E}_{\mu_{S, m}}[M_\delta] = 2 n \delta + 2 \sum_{r = 1}^{m} (-1)^r \frac{\binom{2m}{m - r}}{\binom{2m}{m}}\, c_{2r}(\delta)\,\frac{R_{m+r,\, m-r}(V)}{E_{2m}(V)},$$
   where
   $$R_{m+r,\, m-r}(V) := \#\left\{(v_1, \dots, v_{m+r}, w_1, \dots, w_{m-r}, v) \in V^{2m+1} : \sum_{i=1}^{m+r} v_i - \sum_{j=1}^{m-r} w_j = 2 r v\right\}.$$
3. At $m = 2$, using the double-angle identity $c_4(\delta) = \frac{\sin(8\pi\delta)}{4\pi} = c_2(\delta)\cos(4\pi\delta)$:
   $$\mathbb{E}_{\mu_{S, 2}}[M_\delta] = 2 n \delta - \frac{c_2(\delta)}{3 E_4(V)}\Big(4 R_{3,3}(V) - \cos(4\pi\delta)\,R_{4,4}(V)\Big),$$
   with $R_{3,3}(V) = \#\{v_1 + v_2 + v_3 = v_4 + 2 v\}$ and $R_{4,4}(V) = \#\{v_1 + v_2 + v_3 + v_4 = 4 v\}$.

**Proof.** By the binomial theorem,
$$S_V(t)^{2m} = \frac{(-1)^m}{4^m}\big(F_V(t) - \overline{F_V(t)}\big)^{2m} = \frac{1}{4^m}\binom{2m}{m} |F_V(t)|^{2m} + \frac{2}{4^m}\sum_{r = 1}^{m} (-1)^r \binom{2m}{m - r}\operatorname{Re}\!\big(F_V(t)^{m+r}\overline{F_V(t)}^{\,m-r}\big).$$
Write $M = \min V$ and $\max V = (1 + \eta)M$ with $0 \le \eta < \frac{1}{2m}$. Every frequency $k$ in $F_V^{m+r}\overline{F_V}^{\,m-r}$ satisfies
$$(2r - (m - r)\eta) M \le k \le (2r + (m + r)\eta) M.$$
For $r = 0$, $|k| \le m \eta M < \frac{1}{2} M < \min V$, so $r = 0$ hits no $h v$ ($h \ge 1$) and its sole $k = 0$ term yields $\frac{1}{4^m}\binom{2m}{m} E_{2m}(V)$. For $1 \le r \le m$, $(m + r - 1)\eta < 1$ implies $(2r - 1)(1 + \eta) M < (2r - (m - r)\eta) M$, and $(m + r)\eta < 1$ implies $(2r + (m + r)\eta) M < (2r + 1) M$; hence $k = h v$ ($v \in V$) is possible **only** for $h = 2 r$, giving exact count $R_{m+r, m-r}(V)$ for each $+2 r v$ and symmetrically $-2 r v$. Dividing by $\frac{1}{4^m}\binom{2m}{m} E_{2m}(V)$ yields the stated formula. $\square$

### Theorem 1C (Exact Nonnegative Phase-Defect Integral Identity)

For **every** finite set $A \subset \mathbb{Z}$ (no symmetry assumed) and every integer $m \ge 1$, the exact small-$\delta$ slope
$$\mathcal{K}_m(A) := n + 2\sum_{r = 1}^{m} (-1)^r \frac{\binom{2m}{m - r}}{\binom{2m}{m}}\frac{R_{m+r,\, m-r}(A)}{E_{2m}(A)}$$
is translation-invariant and satisfies the exact nonnegative identity
$$\mathcal{K}_m(A) = \frac{4^m}{\binom{2m}{m} E_{2m}(A)}\int_{\mathbb{T}} \sum_{a \in A}\left(\sum_{b \in A} \sin\big(2\pi(b - a)t\big)\right)^{2m} dt = \frac{4^m}{\binom{2m}{m}}\,\mathbb{E}_{t \sim \nu_{A, m}}\!\left[\sum_{a \in A} \sin^{2m}\!\big(\arg F_A(t) - 2\pi a t\big)\right] \ge 0,$$
where $d\nu_{A, m}(t) := \frac{|F_A(t)|^{2m}\,dt}{\int_{\mathbb{T}} |F_A|^{2m}}$.

**Proof.** Writing $R_{m+r, m-r}(A) = \int_{\mathbb{T}} F_A(t)^{m+r}\overline{F_A(t)}^{\,m-r}\overline{F_A(2 r t)}\,dt$ and summing over $r = -m, \dots, m$ (with $r = 0$ giving $n E_{2m}(A)$):
$$\sum_{r = -m}^{m} (-1)^r \binom{2m}{m - r} F_A(t)^{m+r}\overline{F_A(t)}^{\,m-r}\sum_{a \in A} e^{-2\pi i (2r) a t} = \sum_{a \in A} (-1)^m\big(F_A(t)e^{-2\pi i a t} - \overline{F_A(t)}e^{2\pi i a t}\big)^{2m} = 4^m \sum_{a \in A}\Big(\operatorname{Im}\big(e^{-2\pi i a t}F_A(t)\big)\Big)^{2m}.$$
Integrating over $\mathbb{T}$ and noting $\operatorname{Im}(e^{-2\pi i a t} F_A(t)) = \sum_{b \in A} \sin(2\pi(b-a)t) = |F_A(t)|\sin(\arg F_A(t) - 2\pi a t)$ proves both equalities. $\square$

*(Remark: Theorem 1C explains geometrically why $\mathcal{K}_m(A)$ decays exponentially in $m$ for structured clusters: as $m$ grows, $d\nu_{A, m}$ concentrates near $t = 0$ where $|F_A(t)| \approx n$ and $\arg F_A(t) - 2\pi a t \approx 2\pi(\bar{a} - a)t$ is small, suppressing $\sin^{2m}$ exponentially while $\frac{4^m}{\binom{2m}{m}} \sim \sqrt{\pi m}$ grows only polynomially.)*

---

## 3. Theorem 2: Exact AP Polynomials, 2D-GAP Limit $\frac{5}{6}$, and Universal $m = 2$ Criterion (`HYPOTHESIS`)

### Theorem 2A (Exact AP Polynomials and Local Quadrature Factors)

For any $n$-element arithmetic progression $A = \{M + a d : 0 \le a < n\}$ ($d \ge 1$):
$$E_4(A) = \frac{2 n^3 + n}{3}, \qquad R_{3,3}(A) = \frac{11 n^4 + 4 n^2 + 9\,\mathbf{1}_{n\text{ odd}}}{24}, \qquad R_{4,4}(A) = \frac{n^4 + \varepsilon_4(n)}{4},$$
where $\varepsilon_4(n) = 0$ ($n \equiv 0 \bmod 4$), $3$ ($n \equiv 1, 3 \bmod 4$), and $-8$ ($n \equiv 2 \bmod 4$). Consequently:
1. **Uniform Lower Bound (all $n \ge 1$):**
   $$4 R_{3,3}(A) - R_{4,4}(A) = \frac{19 n^4 + 8 n^2 + \tau_4(n)}{12} \quad (\tau_4(n) \in \{0, 9, 24, 9\}),$$
   so
   $$\frac{4 R_{3,3}(A) - R_{4,4}(A)}{n E_4(A)} = \frac{19 n^4 + 8 n^2 + \tau_4(n)}{8 n^4 + 4 n^2} \ge \frac{26}{11} > 2.3636 \qquad (\forall n \ge 1),$$
   with limit $\frac{19}{8} = 2.375$ as $n \to \infty$ (attaining minimum $\frac{26}{11}$ at $n = 4$).
2. **Flat-AP $m = 1$ Threshold:** When $\max A < 2\min A$, $\mathbb{E}_{\mu_{S, 1}}[M_{1/(n+1)}] = \frac{2n}{n+1} - c_2(\frac{1}{n+1})\big(1 + \frac{2\lfloor(n-1)^2/4\rfloor}{n}\big) = 1 - \frac{1}{n+1} + \frac{8\pi^2}{3(n+1)^2} + O(n^{-3})$, which exceeds $1$ for $n \le 22$ and is **strictly $< 1$ for all $n \ge 23$**.
3. **Flat-AP $m = 2$ Threshold:** When $\max A < \frac{5}{4}\min A$, $\mathbb{E}_{\mu_{S, 2}}[M_{1/(n+1)}] < 1$ for **all $n \ge 5$**, converging to
   $$\lim_{n \to \infty} \mathbb{E}_{\mu_{S, 2}}[M_{1/(n+1)}] = 2 - \frac{8}{3}\cdot\frac{11}{16} + \frac{2}{3}\cdot\frac{3}{8} = \frac{5}{12} \approx 0.4167.$$
4. **Proper 2D-GAP $L_1 \times L_2$ Limit:** For any proper 2D-GAP $G = \{M + d_1 a + d_2 b : 0 \le a < L_1, 0 \le b < L_2\}$ with no cross-wrap and $\max G < \frac{5}{4}\min G$, the additive counts factor multiplicatively: $E_4(G) = E_4(L_1)E_4(L_2)$, $R_{3,3}(G) = R_{3,3}(L_1)R_{3,3}(L_2)$, $R_{4,4}(G) = R_{4,4}(L_1)R_{4,4}(L_2)$, giving
   $$\lim_{L_1, L_2 \to \infty} \mathbb{E}_{\mu_{S, 2}}[M_{1/(L_1 L_2 + 1)}] = 2 - \frac{8}{3}\left(\frac{11}{16}\right)^2 + \frac{2}{3}\left(\frac{3}{8}\right)^2 = \frac{5}{6} < 1.$$
   More generally, for a proper $D$-GAP at degree $m$, the continuous limit is $2 + 4\sum_{r=1}^m (-1)^r \frac{\binom{2m}{m-r}}{\binom{2m}{m}} I_m(2r)^D$ where $I_m(2r) = \frac{\int_{\mathbb{R}} \operatorname{sinc}(x)^{2m}\operatorname{sinc}(2rx)\,dx}{\int_{\mathbb{R}}\operatorname{sinc}(x)^{2m}\,dx}$; numerical evaluation gives $< 1$ for $D = 3$ at $m = 3$ ($\approx 0.776$) and $D = 4, 5$ at $m = 4$ ($\approx 0.742, 0.953$).

### Theorem 2B (Universal 1-Line Cauchy–Schwarz Bound $R_{4,4}(V) \le n E_4(V)$)

For **every** finite set $V \subset \mathbb{Z}_{>0}$ of size $n$:
$$R_{4,4}(V) = \sum_{v \in V} \sum_{s} r_{V+V}(s)\,r_{V+V}(4v - s) \le \sum_{v \in V} \sum_{s} r_{V+V}(s)^2 = n\,E_4(V).$$
Consequently, for any flat-band block $B$ ($\max B < \frac{5}{4}\min B$) and any $\delta \in (0, \frac{1}{8})$:
$$\mathbb{E}_{\mu_{S_B, 2}}[M_B(\delta)] \le 2 |B| \delta - \frac{c_2(\delta)}{3 E_4(B)}\big(4 R_{3,3}(B) - R_{4,4}(B)\big) \le 2 |B| \delta - \frac{c_2(\delta)}{3}\!\left(\frac{4 R_{3,3}(B)}{E_4(B)} - |B|\right).$$
*(In particular, non-AP dense blocks such as shifted primes, two-block density-$\rho$ sets, and AP+Sidon mixtures all have local defect well below $1$ at $m = 2$, ready to plug directly into Theorem 3.)*

---

## 4. Theorem 3: Multi-Scale Product Quadrature-Spectrum Theorem (`HYPOTHESIS`)

This is the main non-trivial theorem of this note. Unlike periodic $B$-spline combs (whose $\ell^1$ norm $\prod_{j=1}^s \frac{8}{3 w_j}$ grows exponentially in the number of scales $s$), a product of nonnegative quadrature densities $\prod_{j=1}^s P_j(t)$ remains a **probability density**, so **every single Fourier coefficient satisfies $|\widehat{\prod P_j}(k)| \le 1$ independently of $s$**.

### Theorem 3 (Arbitrarily Many Scales $s \ge 1$ + Up to $36.8\%$ Arbitrary Remainder, Zero Combs, Zero $Q_5$)

Let $V = B_1 \sqcup \dots \sqcup B_s \sqcup R \subset \mathbb{Z}_{>0}$ ($n = |V|$, $\delta_0 = \frac{1}{n+1}$) and fix $m \ge 1$ (take $m = 2$ for the explicit corollary below). For each $j = 1, \dots, s$:
- assume $\max B_j < \left(1 + \frac{1}{2m+1}\right)\min B_j$,
- let $d_j := \gcd\{b - b' : b, b' \in B_j\}$ and $L_j := \min\!\left(d_j,\; \left\lfloor \frac{\min B_j}{2m+1}\right\rfloor\right)$,
- define the normalized quadrature density $P_j(t) := \frac{S_{B_j}(t)^{2m}}{\int_{\mathbb{T}} S_{B_j}^{2m}} \ge 0$.

Fix any trapezoid ramp $\varepsilon \in (0, \frac{1}{2} - \delta_0)$ and integer harmonic cutoff $H \ge 2$, and assume the **Scale-Gap Hypotheses**:
1. $L_{j+1} > H \max B_j + 2 m \sum_{i = 1}^{j} \max B_i$ for all $j = 1, \dots, s - 1$;
2. $\min R > 2 m \sum_{i = 1}^{s} \max B_i$ (if $R \ne \emptyset$).

Then $d\mu_{\mathcal{P}, m}(t) := \left(\prod_{j=1}^s P_j(t)\right) dt$ is an **exact** probability measure on $\mathbb{T}$, and
$$\mathbb{E}_{\mu_{\mathcal{P}, m}}\big[M_V(\delta_0)\big] \le 2 |R| \delta_0 + \sum_{j = 1}^{s}\left[|B_j|\!\left(2\delta_0 + \varepsilon + \frac{2}{\pi^2 \varepsilon (H - 1)}\right) + 2\sum_{r = 1}^{m} (-1)^r \frac{\binom{2m}{m - r}}{\binom{2m}{m}}\,\widehat{T}_{\delta_0, \varepsilon}(2 r)\,\frac{R_{m+r,\, m-r}(B_j)}{E_{2m}(B_j)}\right],$$
where $\widehat{T}_{\delta, \varepsilon}(h) := \frac{\sin(\pi h(2\delta + \varepsilon))\,\sin(\pi h \varepsilon)}{\pi^2 h^2 \varepsilon}$.

**Proof.**
1. *Frequency floor of $\mathcal{F}_j := \operatorname{supp}(\widehat{P_j})$:* Every nonzero $k \in \mathcal{F}_j$ arises from $F_{B_j}^{m+r}\overline{F_{B_j}}^{\,m-r}$ ($r \in \{-m, \dots, m\}$). For $r = 0$, $k \in d_j\mathbb{Z} \setminus \{0\} \implies |k| \ge d_j \ge L_j$. For $r \ne 0$, $|k| \ge 2\min B_j - m\operatorname{diam}(B_j) > \min B_j > L_j$. Also $\mathcal{F}_j \subset [-2m\max B_j, 2m\max B_j]$.
2. *Exact normalization:* If $\sum_{j=1}^s k_j = 0$ with $k_j \in \mathcal{F}_j$ not all zero, let $r$ be the largest index with $k_r \ne 0$. Then $|k_r| \ge L_r > 2m\sum_{i < r} \max B_i \ge |\sum_{i < r} k_i|$, contradiction. Hence $\widehat{\prod P_j}(0) = \prod \widehat{P_j}(0) = 1$, and $\prod P_j \ge 0$ is a probability density.
3. *Exact remainder mean:* For every $v \in R$ and $h \ge 1$, $h v \ge \min R > 2m\sum_{i=1}^s \max B_i \ge \max \operatorname{supp}(\widehat{\prod P_j})$, so $\mathbb{E}_{\mu_{\mathcal{P}, m}}[M_R(\delta_0)] = 2|R|\delta_0$ identically.
4. *Exact low-harmonic factorization on $B_{j_0}$ ($1 \le |h| < H$):* Suppose $v \in B_{j_0}$, $1 \le |h| < H$, and $\sum_{j=1}^s k_j = h v$ with $k_j \in \mathcal{F}_j$. Let $r$ be the largest index with $k_r \ne 0$.
   - If $r > j_0$: $|k_r| \ge L_r > H\max B_{r-1} + 2m\sum_{i < r} \max B_i \ge |h| v + |\sum_{i < r} k_i|$, impossible.
   - If $r < j_0$: $|\sum_{i < j_0} k_i| \le 2m\sum_{i < j_0} \max B_i < L_{j_0} < |h| v$, impossible.
   - Thus $r = j_0$. Suppose $k_{j_0} \ne h v$ (so some $k_i \ne 0$ for $i < j_0$). Write $k_{j_0} \in \operatorname{supp}(F_{B_{j_0}}^{m+q}\overline{F_{B_{j_0}}}^{\,m-q})$ for some $q \in \{-m, \dots, m\}$. If $h = 2 q$, then $k_{j_0} - h v \in d_{j_0}\mathbb{Z}\setminus\{0\} \implies |k_{j_0} - h v| \ge d_{j_0} \ge L_{j_0}$. If $h \ne 2 q$, then since $\operatorname{diam}(B_{j_0}) < \frac{\min B_{j_0}}{2m+1}$, every frequency in the $2q$-band stays at distance $> \frac{\min B_{j_0}}{2m+1} \ge L_{j_0}$ from every multiple $h v$ ($h \ne 2q$). In both cases $|k_{j_0} - h v| \ge L_{j_0} > 2m\sum_{i < j_0}\max B_i \ge |\sum_{i < j_0} k_i|$, contradiction! Hence $k_{j_0} = h v$ and $k_i = 0$ for all $i \ne j_0$, so $\widehat{\prod P_j}(h v) = \widehat{P_{j_0}}(h v)$ identically for all $1 \le |h| < H$.
5. *Trapezoid majorant and high-harmonic tail:* Define the piecewise-linear even trapezoid $T_{\delta_0, \varepsilon}(x)$ equal to $1$ on $\|x\| \le \delta_0$, $0$ on $\|x\| \ge \delta_0 + \varepsilon$, and linear on $[\delta_0, \delta_0 + \varepsilon]$. Then $\mathbf{1}_{\|x\| < \delta_0} \le T_{\delta_0, \varepsilon}(x)$, $\widehat{T}_{\delta_0, \varepsilon}(0) = 2\delta_0 + \varepsilon$, and integration by parts gives $\widehat{T}_{\delta_0, \varepsilon}(h) = \frac{\sin(\pi h(2\delta_0+\varepsilon))\sin(\pi h \varepsilon)}{\pi^2 h^2 \varepsilon}$ for $h \ne 0$, whence $|\widehat{T}_{\delta_0, \varepsilon}(h)| \le \frac{1}{\pi^2 \varepsilon h^2}$. Since $\prod P_j \ge 0$ has integral $1$, $|\widehat{\prod P_j}(h v)| \le 1$ for every $h$, so
   $$\left|\sum_{|h| \ge H} \widehat{T}_{\delta_0, \varepsilon}(h)\,\widehat{\prod P_j}(h v)\right| \le \frac{2}{\pi^2 \varepsilon}\sum_{h = H}^{\infty} \frac{1}{h^2} < \frac{2}{\pi^2 \varepsilon (H - 1)}.$$
   Combining the low-harmonic exact terms (supported solely on $h = \pm 2 r$ by Theorem 1B) with the tail bound and summing over $v \in B_1 \sqcup \dots \sqcup B_s$ completes the proof. $\square$

### Corollary 3A (All-$s$ Multi-Scale APs + Up to $36.8\%$ Arbitrary Remainder at $m = 2$)

Choosing $m = 2$, $\varepsilon = \frac{1}{100(n+1)}$, and $H = 2000(n+1)^2$, the combined trapezoid-ramp and tail overhead across all $n$ runners is at most $\frac{1}{100} + \frac{2 \cdot 100}{\pi^2 \cdot 2000} < 0.021$. By Theorem 2A, each AP block $B_j$ contributes at most $\approx \frac{5}{12}\frac{|B_j|}{n+1}$, while $R$ contributes $\frac{2|R|}{n+1}$. Thus full LRC $g_V(\frac{1}{n+1}) > 0$ follows in **one line** for **any number of scales $s \ge 1$** and **any completely arbitrary remainder $R$** (including dense Wills-like or 5-syzygy-saturated remainders) up to $|R| / n < \frac{7}{19} \approx 36.8\%$ (asymptotically, and certified explicitly at $35.0\%$ for $s = 10$, $N = 201$ runners in Check 3). At $m = 3$, the AP factor drops from $\frac{5}{12} \approx 0.417$ to $\approx 0.196$, raising the arbitrary-remainder ceiling to $\approx 44.5\%$.

---

## 5. Exact Pure-`Fraction` Verification Summary (`REPRODUCED`)

Running `python3 -W error research/dec15-quadrature-spectrum-first-moment-lrc/check_quadrature_spectrum_first_moment_lrc.py` certifies all 6 check suites with zero floating-point trust (exact integer Laurent polynomials and certified alternating-Taylor `Fraction` sine enclosures):

- **Check 1 (Theorems 1A–1C):** Exact integer/Fraction verification of universal $m = 1$, flat-band $m = 2, 3$, and the nonnegative Phase-Defect Integral Identity $\mathcal{K}_m(A)$ on both symmetric and asymmetric sets.
- **Check 2 (Theorems 2A–2B):** Exact AP polynomials ($n = 1\dots 18$), uniform lower bound $\ge \frac{26}{11}$ ($n = 1\dots 100$), exact flat-AP thresholds ($m = 1$: fails at $n = 22$ with `1.003406`, passes $n = 23\dots 1000$; $m = 2$: fails at $n = 4$ with `1.223127`, passes $n = 5\dots 1000$, reaching `0.416272 -> 5/12`), 2D-GAP $L \times L$ ($L = 3, 4, 5, 6, 10$, limit $\frac{5}{6}$), shifted primes ($n = 30$: `0.673569`), two blocks $\rho = 0.10$ ($n = 40$: `0.815893`), and `20 AP + 20 Sidon` ($n = 40$: `0.732621`).
- **Check 3 (Theorem 3 Multi-Scale Product Quadrature, zero combs, zero $Q_5$):**
  - `2 scales (10+10) + 10 Wills-like R (33.3%)`: $\mathbb{E}_\mu[M_{\delta_0}] \le 0.937854 < 1$.
  - `3 scales (10x3) + 15 Wills-like R (33.3%)`: $\mathbb{E}_\mu[M_{\delta_0}] \le 0.939519 < 1$.
  - `5 scales (10x5) + 25 Wills-like R (33.3%)`: $\mathbb{E}_\mu[M_{\delta_0}] \le 0.943300 < 1$.
  - `10 scales (13x10) + 70 Wills-like R (35.0%, N = 201 runners)`: $\mathbb{E}_\mu[M_{\delta_0}] \le 0.974723 < 1$.
  - `Mixed 3-scale (2D-GAP 4x4 + 16 shifted primes + 12 AP + 12 R, n = 56)`: $\mathbb{E}_\mu[M_{\delta_0}] \le 0.948129 < 1$.
- **Check 4 (Theorem 4 Unpartitioned Wide-Ratio Pure-`Fraction` Certifications — all breaking $t = \frac{1}{3\min V}$):**
  - `10 AP(200) + 10 AP(50400) [252x span]`: $m = 2$, `0.840138 < 1`.
  - `15 AP(200) + 5 sparse(50k) [280x span]`: $m = 2$, `0.866299 < 1`.
  - `20 AP(200) + 10 sparse(50k) [280x span]`: $m = 2$, `0.984223 < 1`.
  - `16 AP(5000, d=17) + 4 Wills{1..4} [5270x span]`: $m = 2$ ($S_B^4$), `0.593227 < 1`.
  - `100% Doubling 8 prime pairs [2.95x span]`: $m = 3$, `0.590994 < 1`.
  - `100% 4-Quadruplets 4 scales [3.03x span]`: $m = 3$, `0.784246 < 1`.
  - `Convolved S_B1^4 * S_B2^4 on 10+10+10 R [5000x span]`: `0.912093 < 1`.
- **Check 5 (Independent Rational Witness Countercheck):** Explicit rational lonely times $t_* \in \{\frac{6}{211}, \frac{1}{503}, \frac{13}{211}, \frac{4}{211}\}$ independently certify $\min_{v \in V} \|v t_*\| \ge \frac{1}{n+1}$ directly in pure `Fraction` arithmetic.
- **Check 6 (Honest Boundaries & Guardrail):**
  - **6A (Sum-Rich Tight Sets):** Wills $\{1\dots 15\}$ (`m=1: 2.393751`, `m=2: 2.320239`) and Wills $\{1\dots 20\}$ (`m=1: 2.422976`, `m=2: 2.342938`) stay $> 2$ due to $+c_1(\delta_0) T_3^{\mathrm{ord}}(V)/n > 0$; indeed, no absolutely continuous measure $d\mu \ll dt$ can give $\mathbb{E}_\mu[M_{\delta_0}] < 1$ on Wills because $g_{\mathrm{Wills}}(\delta_0) = 0$ (closed instead by Pillar III Left-Contraction $\mathcal{L}_2^-$, PR #53).
  - **6B (Low-Energy Sidon / Sparse Sets):** Sidon-16 (`1.684645`) and Sparse Random `[100..100k]` (`1.681624`) stay $> 1.5$ because $E_4(V) = O(n^2) \implies R_{3,3}/(n E_4) = O(1/n) \to 0$ (closed instead by Pillar IV Dispersion / $Q_5$, PRs #54–#55, #58, where low $E_4$ is the easiest regime).
  - **6C (Triviality Guardrail):** Confirms that a single octave $V \subset [M, 2M)$ is trivially solved by $t = \frac{1}{3M}$, whereas the multi-scale sets in Checks 3–4 break both $t = \frac{1}{3\min V}$ and $t = \frac{1}{q}$ for all $q \in \{2, 3, 4, 5, 6\}$.

---

## 6. What Remains Uncertain (`OPEN QUESTION`)

1. **Independent Proof Review:** Theorems 1–3 are analytic derivations verified on finite instances and symbolic identities (`HYPOTHESIS`), not yet independently peer-reviewed or formalized in Lean 4.
2. **Product Quadrature + $Q_5$ Fusion for $|R| > 37\%$ (`OPEN QUESTION`):** Theorem 3 handles arbitrarily many scales $s \ge 1$ with an arbitrary remainder $R$ up to $|R| \lesssim 36.8\%$ ($m = 2$) or $44.5\%$ ($m = 3$) using only the **first moment**. When $|R| > 50\%$ (up to $99\%$ of runners) and $R$ has low 5-body syzygy rank, pairing the nonnegative Product Quadrature measure $d\mu_{\mathcal{P}, m}$ (which avoids the exponential $\ell^1$ blowup of $B$-spline combs!) with degree-5 $Q_5$ / Block-Bonferroni dispersion on $R$ is the direct next step.
3. **Intermediate-Energy / Scale-Tangled Regime (`OPEN QUESTION`):** Sets with $n^2 \ll E_4(V) \ll n^3$ that lack a lacunary multi-scale decomposition covering $> 50\%$ of $V$ and still exceed the $Q_5$ rank budget remain open for the full all-$V$ conjecture.
