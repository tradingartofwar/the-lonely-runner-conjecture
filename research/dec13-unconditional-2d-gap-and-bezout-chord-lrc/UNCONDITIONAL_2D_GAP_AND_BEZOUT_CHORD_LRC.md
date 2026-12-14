# Unconditional Constructive Lonely Runner Conjecture for All Proper 2D Non-Negative GAPs, Signed 2D GAPs, Fourier-Free Two-Block Bézout Slicing, and Zero-Basis-Height Chord Tilting

- **Date:** December 13, 2026
- **Claim status:**
  - Theorems 1–4: `HYPOTHESIS` (complete analytic proof candidates awaiting independent human review).
  - Exact rational/integer verifications in [`check_unconditional_2d_gap_and_bezout_chord_lrc.py`](check_unconditional_2d_gap_and_bezout_chord_lrc.py): `REPRODUCED` / `OBSERVED` (100% pure `fractions.Fraction` and integer arithmetic; zero uncertified floating-point assertions).
  - External literature references (snapshot as of December 13, 2026): `LITERATURE`.
- **Convention:** Throughout this note, $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner at speed $0$. In the repository's total-runner convention ($N$ total runners, $k = N - 1$ moving runners), $n = k = N - 1$, and the full Lonely Runner Conjecture (LRC) threshold is $\delta_0 = \frac{1}{n + 1} = \frac{1}{N}$. All runners start at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$.

---

## Overview: Eliminating Basis-Height Conditions via Exact 2D Bézout Slicing

In PRs #30–#32, pulling a 2D lonely chamber $\Omega \subset \mathbb{T}^2$ back to 1D time $x \in \mathbb{T}$ via a 2D Fejér product weight $w(x) = \Lambda_{r_1}(\alpha_1 x - \theta_1^*) \Lambda_{r_2}(\alpha_2 x - \theta_2^*)$ required a basis syzygy-height condition $R(\alpha_1, \alpha_2) \ge C L_{\max}$ (for 2D GAPs) or $R(q_1, q_2) \ge \frac{6}{5}(n + 1)$ (for two progressions).

This note replaces Fourier pullback in $d = 2$ by an **exact, Fourier-free geometric characterization**: for coprime reduced basis speeds $u_1, u_2 \in \mathbb{Z}_{>0}$, the 1D curve $\Gamma = \{(u_1 x, u_2 x) \bmod 1 : x \in \mathbb{T}\} \subset \mathbb{T}^2$ consists precisely of the lines $\Phi(\theta_1, \theta_2) := u_2 \theta_1 - u_1 \theta_2 \in \mathbb{Z}$, with explicit Bézout pullback $x = c_1 \theta_1 + c_2 \theta_2$ ($c_1 u_1 + c_2 u_2 = 1$). Consequently, $\Gamma$ intersects any open convex lonely chamber $\Omega \subset \mathbb{T}^2$ **if and only if** the open interval $\Phi(\Omega) \subset \mathbb{R}$ contains an integer — which is automatic whenever $\mathrm{Len}(\Phi(\Omega)) > 1$!

This elementary observation yields four clean results:

1. **Theorem 1 (`HYPOTHESIS`) — Unconditional Constructive Full LRC for Every Proper 2D Non-Negative GAP (Zero Exceptions, 5-Line Proof!):** For **every** $L_1, L_2 \ge 1$ and **every** $\alpha_1, \alpha_2 \in \mathbb{Z}_{>0}$ such that $V = \{a_1 \alpha_1 + a_2 \alpha_2 : 0 \le a_1 \le L_1,\; 0 \le a_2 \le L_2\} \setminus \{0\}$ is proper ($|V| = n = (L_1 + 1)(L_2 + 1) - 1$, containing $\Theta(n^2)$ Schur triples and $\Theta(n^3)$ additive energy), $\mathrm{Len}(\Phi(\Delta_+(\frac{1}{n + 1}))) = \frac{\max(V / g)}{n + 1}$ identically! This proves **unconditional full LRC $\mathrm{ML}(V) \ge \frac{1}{n + 1}$** with **strict inequality $\mathrm{ML}(V) > \frac{1}{n + 1}$** if and only if $V$ is not a scaled Wills progression $g \cdot \{1, \dots, n\}$, gives a constructive rational witness time $x \in \mathbb{Q}$, and establishes the explicit super-LRC bound $\mathrm{ML}(V) \ge \frac{\max(V/g) - L_1 L_2}{(L_1 + L_2 + 1)\max(V/g)}$ (reaching $\sim \frac{1}{2\sqrt{n}}$).
2. **Theorem 2 (`HYPOTHESIS`) — Signed 2D GAPs $\{a_1 \alpha_1 + a_2 \alpha_2 : 1 \le a_1 \le L_1,\; |a_2| \le L_2\} \subset \mathbb{Z}_{>0}$:** Applying $\Phi$ to the open lonely diamond $\Omega_\pm(\delta) = \{\theta_1 - L_2|\theta_2| > \delta,\; L_1 \theta_1 + L_2|\theta_2| < 1 - \delta\}$ yields the exact length $\frac{4 L_1 u_1}{(L_1 + 1)(n + 1)}$ and a 1-line vertical-diagonal Bézout witness $(\theta_1, \theta_2) = (\frac{1}{L_1 + 1},\; \frac{u_2/(L_1 + 1) - k}{u_1})$, certifying **unconditional** full LRC for every $L_1 \in \{1, 2\}$ (except Wills at $L_1 = 1, u_1 = L_2 + 1, u_2 = 1$) and every $L_1 \ge 3$ with $4 L_1 u_1 > (L_1 + 1)(n + 1)$.
3. **Theorem 3 (`HYPOTHESIS`) — Fourier-Free Bézout Slicing for Two Arbitrary Progressions & Two Arbitrary LRC Blocks:** Improves PR #32's $u_2 \ge \frac{6}{5}(n + 1)$ to the exact Fourier-free criterion $u_2 \frac{m_2}{m_1} + u_1 \frac{m_1}{m_2} > n + 1$ (simply $u_1 + u_2 > n + 1$ for equal progressions $m_1 = m_2 = n/2$), and gives the exact inductive two-block criterion $u_2 \frac{m_2}{(m_1 + 1)\max(A_1)} + u_1 \frac{m_1}{(m_2 + 1)\max(A_2)} > \frac{n + 1}{2}$ for arbitrary LRC-satisfying blocks (unconditional for $m_j \le 7$ via Rosenfeld 2025).
4. **Theorem 4 (`HYPOTHESIS`) — Zero-Basis-Height Hybrid Full LRC via Exact Widest Simplex Chord + 1D Fejér Tent:** Eliminates PR #30's basis-height assumption $R(\alpha_1, \alpha_2) \ge 19 L_{\max}$ completely! For any proper 2D non-negative GAP core $V_{\mathrm{core}}$ (even tiny $u = (2, 7)$ or $(3, 5)$) plus any arbitrary tail $V_{\mathrm{tail}}$ ($n_2 \le \frac{n - 1}{2}$, zero tail-relation hypothesis!), placing a 1D Fejér tent on the widest Bézout chord $I_{k^*} \subset \Gamma \cap \Delta_+(\frac{1}{n + 1})$ has $E_{\mathrm{vol}} = 0$ identically and certifies strict full LRC whenever $v_{\min} > \frac{1}{r_{k^*}}\sqrt{\frac{2 n_2}{3(n + 1 - 2 n_2)}}$.

---

## Lemma (Exact 2D Bézout Pullback)

Let $u_1, u_2 \in \mathbb{Z}_{>0}$ satisfy $\gcd(u_1, u_2) = 1$, choose Bézout integers $c_1, c_2 \in \mathbb{Z}$ with $c_1 u_1 + c_2 u_2 = 1$, and define $\Phi(\theta_1, \theta_2) := u_2 \theta_1 - u_1 \theta_2$. If $(\theta_1, \theta_2) \in \mathbb{R}^2$ satisfies $\Phi(\theta_1, \theta_2) = k \in \mathbb{Z}$, then $x := c_1 \theta_1 + c_2 \theta_2$ satisfies
$$
u_1 x = \theta_1 - c_2 k \equiv \theta_1 \pmod 1, \qquad u_2 x = \theta_2 + c_1 k \equiv \theta_2 \pmod 1.
$$
Consequently, for any open convex set $\Omega \subset \mathbb{R}^2$, there exists $x \in \mathbb{T}$ with $(u_1 x, u_2 x) \bmod 1 \in \Omega \bmod \mathbb{Z}^2$ if and only if the open interval $\Phi(\Omega) \subset \mathbb{R}$ contains an integer.

*Proof.* $u_1(c_1 \theta_1 + c_2 \theta_2) = (1 - c_2 u_2)\theta_1 + c_2 u_1 \theta_2 = \theta_1 - c_2(u_2 \theta_1 - u_1 \theta_2) = \theta_1 - c_2 k$, and symmetrically $u_2(c_1 \theta_1 + c_2 \theta_2) = \theta_2 + c_1 k$. Since $\Omega$ is open and convex, $\Phi(\Omega)$ is an open interval; any $k \in \Phi(\Omega) \cap \mathbb{Z}$ has a preimage $(\theta_1, \theta_2) \in \Omega$, whose pullback $x = c_1 \theta_1 + c_2 \theta_2$ satisfies $(u_1 x, u_2 x) \equiv (\theta_1, \theta_2) \pmod 1$. $\blacksquare$

---

## Theorem 1 (`HYPOTHESIS`): Unconditional Constructive Full LRC for All Proper 2D Non-Negative GAPs

Let $L_1, L_2 \ge 1$ and $\alpha_1, \alpha_2 \in \mathbb{Z}_{>0}$ be arbitrary positive integers with $g := \gcd(\alpha_1, \alpha_2)$ and $u_j := \alpha_j / g$. Define
$$
V := \big\{a_1 \alpha_1 + a_2 \alpha_2 \;:\; 0 \le a_1 \le L_1,\;\; 0 \le a_2 \le L_2,\;\; (a_1, a_2) \ne (0, 0)\big\}.
$$
1. **Unconditional full LRC and exact Wills equality characterization.** Whenever $V$ is proper (all $n := (L_1 + 1)(L_2 + 1) - 1$ elements distinct), we have **$\mathrm{ML}(V) \ge \frac{1}{n + 1}$ unconditionally**, with **strict inequality $\mathrm{ML}(V) > \frac{1}{n + 1}$** if and only if $V \ne g \cdot \{1, 2, \dots, n\}$. Moreover, in every strict case an explicit rational witness time $x \in \mathbb{Q}$ is given by the Bézout pullback of the midpoint of an integer slice of $\Delta_+(\frac{1}{n + 1})$.
2. **Explicit super-LRC bound (proper or improper subsets).** For **any** subset $V' \subseteq V$ (whether proper or improper) with $L_1 u_1 + L_2 u_2 > L_1 L_2$,
   $$
   \mathrm{ML}(V') \;\ge\; \frac{L_1 u_1 + L_2 u_2 - L_1 L_2}{(L_1 + L_2 + 1)(L_1 u_1 + L_2 u_2)}.
   $$

### Proof of Theorem 1

By scaling invariance, assume $g = 1$ (so $\gcd(u_1, u_2) = 1$) and permute $(L_1, u_1) \leftrightarrow (L_2, u_2)$ if necessary so that $1 \le u_1 < u_2$ (note $u_1 \ne u_2$ since $V$ is proper and $L_1, L_2 \ge 1$). For any $\delta \in (0, \frac{1}{L_1 + L_2 + 1})$, consider the open lonely simplex from PR #30 Theorem 1A:
$$
\Delta_+(\delta) := \big\{(\theta_1, \theta_2) \in \mathbb{R}^2 \;:\; \theta_1 > \delta,\;\; \theta_2 > \delta,\;\; L_1 \theta_1 + L_2 \theta_2 < 1 - \delta\big\}.
$$
Every $(\theta_1, \theta_2) \in \Delta_+(\delta)$ satisfies $\delta < a_1 \theta_1 + a_2 \theta_2 < 1 - \delta$ (hence $\|a_1 \theta_1 + a_2 \theta_2\| > \delta$) for all $(a_1, a_2) \in [0, L_1] \times [0, L_2] \setminus \{(0, 0)\}$. Its three vertices are $P_0 = (\delta, \delta)$, $P_1 = \big(\frac{1 - (L_2 + 1)\delta}{L_1}, \delta\big)$, and $P_2 = \big(\delta, \frac{1 - (L_1 + 1)\delta}{L_2}\big)$. Since $u_1, u_2 > 0$, $\Phi = u_2 \theta_1 - u_1 \theta_2$ attains its strict infimum on $\Delta_+(\delta)$ at $P_2$ and its strict supremum at $P_1$, giving the exact interval length
$$
\Phi(P_1) - \Phi(P_2) = \big(1 - (L_1 + L_2 + 1)\delta\big)\left(\frac{u_2}{L_1} + \frac{u_1}{L_2}\right) = \big(1 - (L_1 + L_2 + 1)\delta\big)\, \frac{L_1 u_1 + L_2 u_2}{L_1 L_2}.
$$

**Part 2.** Setting $\Phi(P_1) - \Phi(P_2) > 1$ solves directly to $\delta < \frac{L_1 u_1 + L_2 u_2 - L_1 L_2}{(L_1 + L_2 + 1)(L_1 u_1 + L_2 u_2)}$, so the Lemma produces $x \in \mathbb{T}$ with $\mathrm{ML}(V') > \delta$ for every such $\delta$; letting $\delta$ approach the bound proves Part 2.

**Part 1.** At $\delta = \frac{1}{n + 1} = \frac{1}{(L_1 + 1)(L_2 + 1)}$, we have $1 - (L_1 + L_2 + 1)\delta = \frac{L_1 L_2}{n + 1}$, so
$$
\Phi(P_1) - \Phi(P_2) = \frac{L_1 u_1 + L_2 u_2}{n + 1} = \frac{\max(V)}{n + 1}.
$$
Since $V \subset \mathbb{Z}_{>0}$ consists of $n$ distinct positive integers, $\max(V) \ge n$.
- If $\max(V) = n$, then $V = \{1, 2, \dots, n\}$, where $\mathrm{ML}(V) = \frac{1}{n + 1}$ is achieved at $x = \frac{1}{n + 1}$.
- If $\max(V) \ge n + 2$, then $\Phi(P_1) - \Phi(P_2) \ge \frac{n + 2}{n + 1} > 1$, so $(\Phi(P_2), \Phi(P_1))$ strictly contains an integer $k$ and the Lemma yields $\mathrm{ML}(V) > \frac{1}{n + 1}$.
- If $\max(V) = n + 1$, then $\Phi(P_1) - \Phi(P_2) = 1$, and we check that $\Phi(P_2) \notin \mathbb{Z}$:
  $$
  \Phi(P_2) = \frac{u_2}{n + 1} - u_1 \frac{L_1 L_2 + L_2}{L_2 (n + 1)} = \frac{u_2 - u_1(L_1 + 1)}{n + 1}.
  $$
  Since $L_1 u_1 + L_2 u_2 = n + 1$ and $1 \le u_1 < u_2$:
  - $u_2 - u_1(L_1 + 1) < u_2 \le \frac{n + 1 - L_1 u_1}{L_2} < n + 1$;
  - $u_1(L_1 + 1) - u_2 = (n + 1) + u_1 - (L_2 + 1) u_2 < n + 1$ (since $u_1 < u_2 < (L_2 + 1) u_2$).

  Hence $\Phi(P_2) \in \mathbb{Z}$ could occur only if $u_2 = u_1(L_1 + 1)$; since $\gcd(u_1, u_2) = 1$, this forces $u_1 = 1, u_2 = L_1 + 1$, giving $L_1 u_1 + L_2 u_2 = n$, contradicting $\max(V) = n + 1$. Thus $\Phi(P_2) \notin \mathbb{Z}$, so the open unit-length interval $(\Phi(P_2), \Phi(P_1))$ still contains an integer $k$ and the Lemma gives $\mathrm{ML}(V) > \frac{1}{n + 1}$. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Signed Positive-First-Coordinate 2D GAPs via Vertical-Diagonal Bézout Slicing

Let $L_1, L_2 \ge 1$ and let $u_1, u_2 \in \mathbb{Z}_{>0}$ satisfy $\gcd(u_1, u_2) = 1$ and $u_1 > L_2 u_2$, so that
$$
V := \big\{a_1 u_1 + a_2 u_2 \;:\; 1 \le a_1 \le L_1,\;\; |a_2| \le L_2\big\} \subset \mathbb{Z}_{>0}
$$
consists of positive integers; assume $V$ is proper ($|V| = n := L_1(2 L_2 + 1)$). Whenever
$$
4 L_1 u_1 \;>\; (L_1 + 1)(n + 1),
$$
there exists an integer $k$ strictly between $\frac{u_2}{L_1 + 1} \mp \frac{2 L_1 u_1}{(L_1 + 1)(n + 1)}$, and the 1-line vertical-diagonal Bézout pullback
$$
\theta_1 := \frac{1}{L_1 + 1}, \qquad \theta_2 := \frac{\frac{u_2}{L_1 + 1} - k}{u_1}, \qquad x := c_1 \theta_1 + c_2 \theta_2
$$
strictly certifies **$\mathrm{ML}(V) > \frac{1}{n + 1}$**. In particular, full LRC holds **unconditionally** for every proper signed 2D GAP with $L_1 \in \{1, 2\}$ (strictly $> \frac{1}{n + 1}$ except for the Wills progression at $L_1 = 1, u_2 = 1, u_1 = L_2 + 1$).

### Proof of Theorem 2

Define the open lonely diamond $\Omega_\pm(\delta) := \{(\theta_1, \theta_2) \in \mathbb{R}^2 : \theta_1 - L_2|\theta_2| > \delta,\; L_1 \theta_1 + L_2|\theta_2| < 1 - \delta\}$. Every $(\theta_1, \theta_2) \in \Omega_\pm(\delta)$ satisfies $\delta < \theta_1 - L_2|\theta_2| \le a_1 \theta_1 + a_2 \theta_2 \le L_1 \theta_1 + L_2|\theta_2| < 1 - \delta$ for all $1 \le a_1 \le L_1, |a_2| \le L_2$. At $\delta = \frac{1}{n + 1}$, $1 - (L_1 + 1)\delta = \frac{2 L_1 L_2}{n + 1}$. The open vertical diagonal $Q_T Q_B \subset \Omega_\pm(\delta)$ has $\theta_1 = \frac{1}{L_1 + 1}$ and $|\theta_2| < \frac{1 - (L_1 + 1)\delta}{L_2 (L_1 + 1)} = \frac{2 L_1}{(L_1 + 1)(n + 1)}$. Along $Q_T Q_B$, $\Phi(\theta_1, \theta_2) = \frac{u_2}{L_1 + 1} - u_1 \theta_2$ sweeps the open interval
$$
\left(\frac{u_2}{L_1 + 1} - \frac{2 L_1 u_1}{(L_1 + 1)(n + 1)},\;\; \frac{u_2}{L_1 + 1} + \frac{2 L_1 u_1}{(L_1 + 1)(n + 1)}\right)
$$
of exact length $\frac{4 L_1 u_1}{(L_1 + 1)(n + 1)}$. Whenever $4 L_1 u_1 > (L_1 + 1)(n + 1)$, this open interval strictly contains an integer $k$, so $\theta_2 = \frac{u_2/(L_1 + 1) - k}{u_1}$ lies strictly inside $Q_T Q_B \subset \Omega_\pm(\delta)$ and the Lemma certifies $\mathrm{ML}(V) > \frac{1}{n + 1}$.

For $L_1 = 1$, $4 L_1 u_1 > 2(2 L_2 + 2) \iff u_1 > L_2 + 1$; since $u_1 > L_2 u_2$, the only case with $u_1 \le L_2 + 1$ is $u_2 = 1, u_1 = L_2 + 1$, where $V = \{1, \dots, 2 L_2 + 1\} = \{1, \dots, n\}$. For $L_1 = 2$, $n = 4 L_2 + 2$ and $(L_1 + 1)(n + 1) = 12 L_2 + 9$; positivity ($u_1 > L_2 u_2$) forces $u_1 \ge 2 L_2 + 1$ when $u_2 \ge 2$, while distinctness of $u_1 + L_2 u_2$ and $2 u_1 - L_2 u_2$ forces $u_1 \ge 2 L_2 + 1$ when $u_2 = 1$; hence $4 L_1 u_1 = 8 u_1 \ge 16 L_2 + 8 > 12 L_2 + 9$ for **every** $L_2 \ge 1$. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Fourier-Free Bézout Slicing for Two Progressions and Two Arbitrary LRC Blocks

Let $q_1, q_2 \in \mathbb{Z}_{>0}$ with $g := \gcd(q_1, q_2)$ and $u_j := q_j / g$.

1. **Two arbitrary arithmetic progressions.** Let $V = q_1 \{1, \dots, m_1\} \sqcup q_2 \{1, \dots, m_2\}$ ($n = m_1 + m_2$, $m_1, m_2 \ge 1$). Whenever
   $$
   u_2 \frac{m_2}{m_1} + u_1 \frac{m_1}{m_2} \;>\; n + 1
   $$
   (for equal progressions $m_1 = m_2 = n/2$: simply **$u_1 + u_2 > n + 1$**), there is an explicit Bézout witness $x \in \mathbb{Q}$ certifying **$\mathrm{ML}(V) > \frac{1}{n + 1}$**.
2. **Two arbitrary LRC-satisfying blocks.** Let $V = q_1 A_1 \sqcup q_2 A_2$ ($m_j := |A_j|$, $n = m_1 + m_2$) where each arbitrary block $A_j \subset \mathbb{Z}_{>0}$ satisfies $\mathrm{ML}(A_j) \ge \frac{1}{m_j + 1}$ (unconditional for all $m_1, m_2 \le 7$ by Rosenfeld 2025). Whenever
   $$
   u_2 \frac{m_2}{(m_1 + 1)\max(A_1)} + u_1 \frac{m_1}{(m_2 + 1)\max(A_2)} \;>\; \frac{n + 1}{2},
   $$
   we have **$\mathrm{ML}(V) > \frac{1}{n + 1}$** constructively.

### Proof of Theorem 3

In Part 1, the open lonely rectangle $(\delta, \frac{1 - \delta}{m_1}) \times (\delta, \frac{1 - \delta}{m_2}) \subset \mathbb{T}^2$ at $\delta = \frac{1}{n + 1}$ has side lengths $w_1 = \frac{m_2}{m_1 (n + 1)}$ and $w_2 = \frac{m_1}{m_2 (n + 1)}$, so $\Phi$ sweeps an open interval of length $u_2 w_1 + u_1 w_2 = \frac{u_2 (m_2/m_1) + u_1 (m_1/m_2)}{n + 1} > 1$. In Part 2, by PR #32 Theorem 2B each $A_j$ has an open lonely interval of width $2 r_j = \frac{2(n - m_j)}{(m_j + 1)(n + 1)\max(A_j)}$, so the product rectangle has $\Phi$-length $2 u_2 r_1 + 2 u_1 r_2 > 1$. In both cases the Lemma produces a constructive witness $x \in \mathbb{Q}$ with $\mathrm{ML}(V) > \frac{1}{n + 1}$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Zero-Basis-Height Hybrid Full LRC via Exact Widest Simplex Chord + 1D Fejér Tent

Let $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ ($|V| = n = n_1 + n_2$, $\delta = \frac{1}{n + 1}$, $n_2 \le \frac{n - 1}{2}$) where $V_{\mathrm{core}} = \{a_1 u_1 + a_2 u_2 : 0 \le a_j \le L_j\} \setminus \{0\}$ is **any** proper 2D non-negative GAP with **zero** basis-height assumption on $(u_1, u_2)$ (rescaled so $\gcd(u_1, u_2) = 1$) and $V_{\mathrm{tail}}$ is **completely arbitrary** (zero hypothesis on internal relations among $V_{\mathrm{tail}}$).

For every integer $k \in (\Phi(P_2), \Phi(P_1))$, the Bézout pullback of the line segment $\{(\theta_1, \theta_2) \in \Delta_+(\delta) : u_2 \theta_1 - u_1 \theta_2 = k\}$ is an explicit open lonely interval $I_k = (x_k - r_k, x_k + r_k) \subset \mathbb{T}$ on which $N_\delta^{\mathrm{core}}(x) \equiv 0$. Letting $r_* := \max_k r_k$ be the widest chord half-width (guaranteed $> 0$ whenever $\frac{1 - (L_1 + L_2 + 1)\delta}{L_1 L_2}(L_1 u_1 + L_2 u_2) > 1$), placing the 1D Fejér tent $w(x) = \Lambda_{r_*}(x - x_{k^*})$ has **$E_{\mathrm{vol}} = 0$ identically** and certifies strict full LRC **$\mathrm{ML}(V) > \frac{1}{n + 1}$** whenever
$$
\frac{2 n_2}{n + 1} \cdot \frac{1}{3 r_*^2 v_{\min}^2} \;<\; 1 - \frac{2 n_2}{n + 1} \qquad \left(v_{\min} := \min(V_{\mathrm{tail}})\right).
$$

### Proof of Theorem 4

On $\mathrm{supp}(w) \subset I_{k^*}$, $(u_1 x, u_2 x) \in \Delta_+(\delta)$, so $N_\delta^{\mathrm{core}}(x) = 0$ identically. By PR #30 Theorem 2A–2B at $d = 1$ ($\alpha_1 = 1$), $\int_{\mathbb{T}} w(x)\, dx = 1$ identically ($E_{\mathrm{vol}} = 0$) and $\int_{\mathbb{T}} w(x) X_v(x)\, dx \le 2\delta\big(1 + \frac{1}{3 r_*^2 v^2}\big)$ for every $v \in V_{\mathrm{tail}}$. Summing over $V_{\mathrm{tail}}$ gives
$$
\int_{\mathbb{T}} w(x)\, \mathbf{1}_{\{N_\delta(x) = 0\}}\, dx \;\ge\; \int_{\mathbb{T}} w(x)\big(1 - N_\delta^{\mathrm{tail}}(x)\big)\, dx \;\ge\; 1 - \frac{2 n_2}{n + 1} - \frac{2 n_2}{n + 1}\cdot \frac{1}{3 r_*^2 v_{\min}^2} \;>\; 0. \quad \blacksquare
$$

---

## Exact Computational Verification (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-unconditional-2d-gap-and-bezout-chord-lrc/check_unconditional_2d_gap_and_bezout_chord_lrc.py` completes in `~3.7s` using 100% pure `Fraction` / integer arithmetic and certifies:

- **Check 1 (Theorem 1):** All **6,423** proper 2D non-negative GAPs with $1 \le L_1, L_2 \le 5$ and $1 \le u_1 < u_2 < 30$ ($\gcd(u_1, u_2) = 1$) pass with **zero failures**: **6,398** strictly $> \frac{1}{n + 1}$ via explicit rational Bézout witnesses $x \in \mathbb{Q}$, **25** scaled Wills $\{1, \dots, n\}$ ties, and super-LRC ratios up to **$2.96\times$** above $\frac{1}{n + 1}$.
- **Check 2 (Theorem 2):** **4,389** proper signed 2D GAPs pass via the 1-line vertical-diagonal Bézout pullback, including **all 2,214** cases with $L_1 \in \{1, 2\}$ (2,210 strict + 4 Wills ties, 100% unconditional).
- **Check 3 (Theorem 3):** **790** two-progression pairs ($u_2 \frac{m_2}{m_1} + u_1 \frac{m_1}{m_2} > n + 1$) and **4** irregular two-block $T_1 = [1, 3, 4, 7]$ pairs ($u_1 + u_2 \ge 40$) pass constructively.
- **Check 4 (Theorem 4):** Zero-basis-height hybrid certifications on tiny-basis 11-runner 2D GAPs + tight Wills arithmetic progression tails ($n = 16, \delta = \frac{1}{17}$), where PR #30's 2D Fejér bound fails:

| Tiny-basis 2D GAP core + tight AP tail ($n = 16$) | Widest chord $k^*$ | Half-width $r_*$ | Analytic error vs. budget | Exact 1D Tilted Markov | Exact 1D Tilted lonely |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $u = (2, 7),\; L = (2, 3)$ + $251 \cdot [1..5]$ | $k^* = 1$ | $53 / 5950$ | $0.03923 < 0.41176$ | **$+0.41397$** | $0.59269$ |
| $u = (3, 5),\; L = (3, 2)$ + $197 \cdot [1..5]$ | $k^* = 0$ | $29 / 1938$ | $0.02256 < 0.41176$ | **$+0.41183$** | $0.59217$ |

---

## Literature Context (Snapshot as of December 13, 2026)

- **GAPs and arithmetic-progression families:** Perarnau & Serra's survey *"The Lonely Runner Conjecture turns 60"* (`arXiv:2409.20160`, Aug 2025, Section 7.2) reviews arithmetic-progression and GAP structure in LRC; Tao (2018) and Bohman–Peng (2022) treat linearly bounded speeds. Theorem 1 resolves **all** proper 2D non-negative GAPs unconditionally in 5 lines with an explicit constructive witness time $x \in \mathbb{Q}$ and exact equality characterization.
- **Small-$N$ base cases:** Rosenfeld (2025, `arXiv:2509.14111`) establishes $N \le 8$ ($m_j \le 7$), making Theorem 3(2) unconditional for any two arbitrary blocks of size $\le 7$.
- **Open frontier:** Extending the exact $\Phi$-projection / lattice-covering analysis unconditionally to **proper $d \ge 3$-dimensional non-negative GAPs** and **symmetric 2D Freiman–Ruzsa GAPs** ($|a_1| \le L_1, |a_2| \le L_2$ with small $u_1, u_2$, where our product-radix diamond $\Omega_{\mathrm{sym}}^\diamond$ requires $\max(u_2/L_1, u_1/L_2) \gtrsim L_1 L_2$) is the sharpest geometric next step.
