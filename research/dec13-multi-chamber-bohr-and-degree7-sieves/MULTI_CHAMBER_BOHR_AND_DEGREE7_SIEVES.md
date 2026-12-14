# Universal Closed-Form Hankel–Stieltjes Poisson Law ($\mathcal{H}_{2k + 1}$), Multi-Chamber Inductive Block Tilting, and Degree-7 Sieves Breaking `Almost-Wills [1..9, 11]`

- **Date:** December 13, 2026
- **Claim status:**
  - Theorems 1–4: `HYPOTHESIS` (complete analytic proof candidates awaiting independent human review).
  - Exact rational/integer verifications in [`check_multi_chamber_bohr_and_degree7_sieves.py`](check_multi_chamber_bohr_and_degree7_sieves.py): `REPRODUCED` / `OBSERVED` (100% pure `fractions.Fraction` and integer arithmetic; zero uncertified floating-point assertions).
  - External literature references (snapshot as of December 13, 2026): `LITERATURE`.
- **Convention:** Throughout this note, $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner at speed $0$. In the repository's total-runner convention ($N$ total runners, $k = N - 1$ moving runners), $n = k = N - 1$, and the full Lonely Runner Conjecture (LRC) threshold is $\delta_0 = \frac{1}{n + 1} = \frac{1}{N}$. All runners start at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$.

---

## Overview

This note resolves two natural next questions left open by PRs #26–#31:

1. **Theorem 1 (`HYPOTHESIS`) — Universal Closed-Form Hankel–Stieltjes Poisson Law (all $k \ge 1$):** Proves in 6 lines via generating functions and shifted Charlier polynomials that for **every** order $k \ge 1$ and **every** $\lambda > 0$,
   $$
   \mathcal{H}_{2k + 1}\big(\mathrm{Pois}(\lambda)\big) = \frac{k + 1 - \lambda}{D_k(\lambda)}, \qquad D_k(\lambda) := \sum_{j = 0}^k \frac{k + 1 - j}{j!}\, \lambda^j,
   $$
   with explicit closed-form optimal witness $r_k^*(a; \lambda) = \frac{1}{D_k(\lambda)} \sum_{m = 0}^k (-1)^m \binom{a}{m} D_{k - m}(\lambda)$, exact root $\lambda = k + 1$ (reaching $\delta = \frac{k + 1}{2 n}$ without dilation), and exponential convergence to $e^{-\lambda}$ as $k \to \infty$. At $k = 3, \lambda = 2$, the optimal degree-7 witness $R_7$ achieves $\frac{3}{23} \approx 0.130435$ ($96.4\%$ of $e^{-2}$) with **exact $a_{M_4}(R_7) = 0$**.
2. **Theorem 2 (`HYPOTHESIS`) — Multi-Chamber Product Tilting & Inductive Multi-Block Full LRC:** Eliminates the single-core restriction of PRs #30–#31 by lifting **$K \ge 2$ simultaneous structured cores** into $\mathbb{T}^K$ via $w(x) = \prod_{j=1}^K \Lambda_{r_j}(q_j x - \theta_j^*)$:
   - **Part A ($K$-Progression Full LRC with exact $(K - 1)$-cancellation):** For $V = \bigsqcup_{j=1}^K q_j \cdot \{1, \dots, m\}$ ($n = K m$, $\Theta(n^2)$ Schur triples and $\Lambda_2 = 2$ inside every block), the $(K - 1)$ factors in $r_j = \frac{K - 1}{2(n + 1)}$ and $h = \frac{R(q_1, \dots, q_K)}{K - 1}$ cancel identically, proving strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ whenever $R(q_1, \dots, q_K) \ge 2\sqrt{2(K - 1)}\,(n + 1)$ (and at $K = 2$, just $R(q_1, q_2) \ge \frac{6}{5}(n + 1)$ for two giant progressions of size $n/2$ each containing $\sim \frac{n^2}{8}$ Schur triples!).
   - **Part B (Inductive Multi-Block Full LRC via Rosenfeld 2025):** For **any** $K \ge 2$ arbitrary finite blocks $A_1, \dots, A_K$ ($m_j = |A_j| < n = \sum m_j$, zero progression or syzygy assumption!) where each $A_j$ individually satisfies LRC (unconditional for all $m_j \le 7$ by Rosenfeld 2025), each block opens an explicit lonely interval of half-width $r_j = \frac{n - m_j}{(m_j + 1)(n + 1)\max(A_j)} > 0$, certifying strict full LRC $\mathrm{ML}(\bigsqcup q_j A_j) > \frac{1}{n + 1}$ whenever $\prod_{j=1}^{K-1}(1 + \frac{1}{r_j^2 h^2}) < 2$.
   - **Part C (Multi-Core + Tail & $2^K$-Chamber Sign Freedom):** Adding an arbitrary or dispersed tail $V_{\mathrm{tail}}$ runs tilted Markov or tilted $R_5$ on $w(x)\, dx$, and for symmetric cores ($-A_j = A_j \bmod 1$), all $2^K$ sign chambers $(\pm \theta_1^*, \dots, \pm \theta_K^*)$ are valid.
3. **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`) — Live Exact 2-Chamber Multi-Progression & Inductive Multi-Block Certifications:** Certifies strict full LRC via exact piecewise-quadratic Simpson integration on (M1) two full Wills progressions $11 \cdot [1..6] \sqcup 17 \cdot [1..6]$ where **all** of $Q_{m^*}, R_5, Z_5^+$ fail, (M2) two progressions + 5-prime tail using opposite-sign chamber $(\frac{1}{8}, -\frac{1}{8})$ achieving exact equality between tilted Markov and tilted lonely measure ($+0.5017$), and (M3) two scaled copies of the irregular tight Wills family $T_1 = [1, 3, 4, 7]$.
4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`) — Breaking `Almost-Wills [1..9, 11]` via Degree-7 Sieves:** Breaks the hardest open benchmark from PR #31 (`Almost-Wills [1..9, 11]`, 20 Schur triples, 46 additive quadruples, $g(\frac{1}{11}) = 0.01233$, where every degree-3 and degree-5 sieve failed) using both exact $\mathcal{H}_7$ ($+0.00590$, 47.9% of $g$) and the explicit integer-root witnesses $W_{7, (2, 6, 10)}$ ($+0.00236$) and $W_{7, (3, 6, 10)}$ ($+0.00025$), with both witnesses simultaneously certifying all five hard benchmarks tested.

---

## Theorem 1 (`HYPOTHESIS`): Universal Closed-Form Hankel–Stieltjes Poisson Law ($\mathcal{H}_{2k + 1}$, All $k \ge 1$)

Recall from PR #26 Theorem 3 that for any integer $k \ge 1$ and any $\mathbb{Z}_{\ge 0}$-valued random variable $X$ with finite moments of order $2k + 1$,
$$
\mathcal{H}_{2k + 1}(X) := \sup_{\substack{\deg r \le k \\ r(0) = 1}} \mathbb{E}\big[-(X - 1)\, r(X)^2\big] \;\le\; \mathbb{P}(X = 0).
$$
For every integer $n \ge 0$ and $\lambda > 0$, define the partial-sum polynomial
$$
D_n(\lambda) := \sum_{j = 0}^n \frac{n + 1 - j}{j!}\, \lambda^j \qquad (D_0(\lambda) = 1).
$$
Then for **every** integer $k \ge 1$ and **every** $\lambda > 0$:

1. **Exact optimal witness polynomial.** The unique maximizer $r_k^*(\cdot; \lambda)$ of $\mathcal{H}_{2k + 1}(\mathrm{Pois}(\lambda))$ is
   $$
   r_k^*(a;\; \lambda) = \frac{q_k(a;\; \lambda)}{D_k(\lambda)}, \qquad q_k(a;\; \lambda) := \sum_{m = 0}^k (-1)^m \binom{a}{m} D_{k - m}(\lambda).
   $$
   Moreover, for every integer $a \ge 2$, $q_k(a; \lambda)$ equals the shifted $k$-th Charlier polynomial
   $$
   q_k(a;\; \lambda) = \sum_{j = 0}^k \frac{\lambda^j}{j!}\, (-1)^{k - j} \binom{a - 2}{k - j}.
   $$
2. **Universal closed-form Poisson value.**
   $$
   \mathcal{H}_{2k + 1}\big(\mathrm{Pois}(\lambda)\big) = \frac{k + 1 - \lambda}{D_k(\lambda)} = \frac{k + 1 - \lambda}{\sum_{j = 0}^k \frac{k + 1 - j}{j!}\, \lambda^j}.
   $$
   In particular, $\mathcal{H}_{2k + 1}(\mathrm{Pois}(\lambda)) > 0 \iff \lambda < k + 1$ (reaching $\delta = \frac{k + 1}{2 n}$ without dilation!), and as $k \to \infty$, $\mathcal{H}_{2k + 1}(\mathrm{Pois}(\lambda)) \to e^{-\lambda}$ for every $\lambda > 0$.
3. **Explicit degree-7 witness $R_7$ ($k = 3, \lambda = 2$).** At $k = 3, \lambda = 2$, $D_3(2) = \frac{46}{3}$, $r_3^*(a; 2) = 1 - \frac{17}{23} a + \frac{15}{92} a^2 - \frac{1}{92} a^3$, and $R_7(a) := -(a - 1) r_3^*(a; 2)^2 \le \mathbf{1}_{a = 0}$ achieves $\mathbb{E}[R_7(\mathrm{Pois}(2))] = \frac{3}{23} \approx 0.130435$ ($96.4\%$ of $e^{-2}$) with exact 4-body cumulant coefficient $a_{M_4}(R_7;\; \lambda = 2) = 0$.

### Proof of Theorem 1

**Step 1 (Generating function for $q_k$).** Since $\sum_{n = 0}^\infty D_n(\lambda) x^n = \frac{e^{\lambda x}}{(1 - x)^2}$ (as $[x^n] \frac{e^{\lambda x}}{(1 - x)^2} = \sum_{j=0}^n \frac{\lambda^j}{j!}(n - j + 1) = D_n(\lambda)$), we have for every $a \in \mathbb{Z}_{\ge 0}$,
$$
q_k(a;\; \lambda) = [x^k]\left(\frac{e^{\lambda x}}{(1 - x)^2}\, (1 - x)^a\right).
$$
In particular, $q_k(0; \lambda) = D_k(\lambda)$ (so $r_k^*(0; \lambda) = 1$), and for every integer $a \ge 2$, cancelling $(1 - x)^2$ gives
$$
q_k(a;\; \lambda) = [x^k]\Big(e^{\lambda x} (1 - x)^{a - 2}\Big) = \sum_{j = 0}^k \frac{\lambda^j}{j!}\, (-1)^{k - j} \binom{a - 2}{k - j}.
$$

**Step 2 (Exact Euler–Lagrange orthogonality).** Let $X \sim \mathrm{Pois}(\lambda)$. Because $\mathrm{span}\{a, \dots, a^k\} = \mathrm{span}\{a^{\underline{1}}, \dots, a^{\underline{k}}\}$, $r_k^* = q_k / D_k$ is the unique global maximizer of $\mathbb{E}[-(X - 1) r(X)^2]$ (whose Hessian is positive definite by PR #26 Theorem 3) iff
$$
\mathbb{E}\big[(X - 1)\, X^{\underline{\ell}}\, q_k(X;\; \lambda)\big] = 0 \qquad (\forall\, \ell = 1, 2, \dots, k).
$$
For each $\ell \in \{1, \dots, k\}$, $(a - 1) a^{\underline{\ell}}$ vanishes at $a \in \{0, 1\}$ and factors as $a(a - 1)\, Q_{\ell - 1}(a - 2)$ for a polynomial $Q_{\ell - 1}$ of degree $\ell - 1 \le k - 1$. Using the Poisson shift identity $\mathbb{E}[X(X - 1) f(X - 2)] = \lambda^2 \mathbb{E}[f(X)]$, it suffices to show $\mathbb{E}[X^{\underline{s}}\, q_k(X + 2; \lambda)] = 0$ for all $0 \le s \le k - 1$. Form the generating function $G(t) := \mathbb{E}[(1 + t)^X q_k(X + 2; \lambda)]$. Using $\mathbb{E}[(1 + t)^X \binom{X}{r}] = \frac{(\lambda(1 + t))^r}{r!} e^{\lambda t}$ and Step 1:
$$
G(t) = e^{\lambda t} \sum_{j = 0}^k \frac{\lambda^j}{j!} (-1)^{k - j} \frac{(\lambda(1 + t))^{k - j}}{(k - j)!} = e^{\lambda t} \frac{\lambda^k}{k!} \big(1 - (1 + t)\big)^k = e^{\lambda t} \frac{(-\lambda t)^k}{k!}.
$$
Since $G(t)$ vanishes to order $k$ at $t = 0$, every derivative $G^{(s)}(0) = \mathbb{E}[X^{\underline{s}}\, q_k(X + 2; \lambda)]$ ($0 \le s \le k - 1$) is identically $0$.

**Step 3 (Exact value).** Since $r_k^*(a) - 1 \in \mathrm{span}\{a, \dots, a^k\}$, Step 2 gives $\mathbb{E}[(X - 1) r_k^*(X) (r_k^*(X) - 1)] = 0$, hence $\mathcal{H}_{2k + 1}(\mathrm{Pois}(\lambda)) = -\frac{1}{D_k(\lambda)} \mathbb{E}[(X - 1) q_k(X; \lambda)]$. Taking expectation of Step 1's generating function and using $\mathbb{E}[(1 - x)^X] = e^{-\lambda x}$, $\mathbb{E}[X(1 - x)^X] = \lambda(1 - x) e^{-\lambda x}$ yields exact cancellation $e^{\lambda x} e^{-\lambda x} = 1$:
$$
\sum_{k = 0}^\infty \Big(-\mathbb{E}\big[(X - 1) q_k(X;\; \lambda)\big]\Big) x^k = -\frac{e^{\lambda x}}{(1 - x)^2} \big(\lambda(1 - x) - 1\big) e^{-\lambda x} = \frac{1}{(1 - x)^2} - \frac{\lambda}{1 - x} = \sum_{k = 0}^\infty (k + 1 - \lambda) x^k.
$$
Reading off the coefficient of $x^k$ gives $-\mathbb{E}[(X - 1) q_k(X; \lambda)] = k + 1 - \lambda$, completing Parts 1–2. Part 3 follows by direct rational evaluation at $k = 3, \lambda = 2$. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Multi-Chamber Product Tilting and Inductive Multi-Block Full LRC

Let $K \ge 2$ and let $q_1 < q_2 < \dots < q_K$ be distinct positive integer scales with syzygy height $R := R(q_1, \dots, q_K)$ and $h := \frac{R}{K - 1}$.

1. **Part A — $K$-Progression Full LRC with Exact $(K - 1)$-Cancellation.** Let $V = \bigsqcup_{j=1}^K q_j \cdot \{1, \dots, m\}$ ($n = K m$, containing $K \lfloor m^2 / 4 \rfloor = \Theta(n^2)$ Schur triples and $\Lambda_2(V) = 2$ inside every block). Then:
   - **Full LRC ($\mathrm{ML}(V) > \frac{1}{n + 1}$):** Setting $r_j = \frac{n - m}{2 m (n + 1)} = \frac{K - 1}{2(n + 1)}$ and $\theta_j^* = \frac{\delta + (1 - \delta)/m}{2}$, the product $r_j h = \frac{R}{2(n + 1)}$ is **independent of $K$**, and $\mathrm{ML}(V) > \frac{1}{n + 1}$ holds unconditionally whenever
     $$
     R(q_1, \dots, q_K) \;\ge\; 2\sqrt{2(K - 1)}\,(n + 1).
     $$
     At $K = 2$ (two giant Wills progressions of size $n/2$ each, containing $\sim \frac{n^2}{8}$ Schur triples), the sharper $d = 2$ bound $\frac{1}{3 r_1^2 u_2^2} < 1$ reduces this to
     $$
     R(q_1, q_2) = \frac{\max(q_1, q_2)}{\gcd(q_1, q_2)} \;\ge\; \frac{6}{5}(n + 1).
     $$
   - **Super-LRC ($\mathrm{ML}(V) > \frac{K}{2 n}$):** At $\delta = \frac{K}{2 n} < \frac{1}{m + 1}$ (when $m \ge 2$), $r_j = \frac{1 - (m + 1)\delta}{2 m} = \frac{n - K}{4 m n} \ge \frac{K}{8 n}$ (for $m \ge 2$), so $R(q_1, \dots, q_K) \ge 8\sqrt{2}\,(K - 1)^{3/2} \frac{n}{K}$ certifies **$\mathrm{ML}(V) > \frac{K}{2 n}$**!

2. **Part B — Inductive Multi-Block Full LRC (Zero Progression Assumption!).** Let $V = \bigsqcup_{j=1}^K q_j A_j$ ($n = \sum_{j=1}^K m_j$, $m_j := |A_j| < n$) where each arbitrary block $A_j \subset \mathbb{Z}_{>0}$ individually satisfies LRC ($\mathrm{ML}(A_j) \ge \frac{1}{m_j + 1}$, which holds unconditionally whenever $m_j \le 7$ by Rosenfeld 2025, `arXiv:2509.14111`, or whenever $A_j$ is any progression, smooth set, or GAP). Define the induced open-chamber half-widths at $\delta = \frac{1}{n + 1}$:
   $$
   r_j := \frac{n - m_j}{(m_j + 1)(n + 1) \max(A_j)} \;>\; 0 \qquad (j = 1, \dots, K).
   $$
   Whenever $\prod_{j=1}^{K - 1} \big(1 + \frac{1}{r_j^2 h^2}\big) < 2$ (and at $K = 2$, whenever $r_1 u_2 > \frac{1}{\sqrt{3}}$ or $r_1 r_2 u_1 u_2 > \frac{1}{\sqrt{45}}$), we have **$\mathrm{ML}(V) > \frac{1}{n + 1}$ strictly**.

3. **Part C — Multi-Core + Tail Hybrid & $2^K$-Chamber Sign Freedom.** If $V = \bigsqcup_{j=1}^K q_j A_j \sqcup V_{\mathrm{tail}}$, then for every sign vector $\vec{\sigma} \in \{\pm 1\}^K$, the $K$-chamber product weight $w_{\vec{\sigma}}(x) := \prod_{j=1}^K \Lambda_{r_j}(q_j x - \sigma_j \theta_j^*) \ge 0$ annihilates all $K$ structured blocks identically on $\mathrm{supp}(w_{\vec{\sigma}})$, and combining PR #30 Theorem 2 with tilted Markov ($|V_{\mathrm{tail}}| \le \frac{n - 1}{2}$) or tilted $R_5$ (any $|V_{\mathrm{tail}}|$) certifies full LRC directly.

### Proof of Theorem 2

**Part A.** On $\mathrm{supp}(\Lambda_{r_j}(q_j x - \theta_j^*))$, $q_j x \in (\delta, \frac{1 - \delta}{m}) \pmod 1$, so every $a \in \{1, \dots, m\}$ satisfies $\|a q_j x\| > \delta$. By PR #30 Theorem 2A, $\int_{\mathbb{T}} w(x)\, dx > 0$ whenever $\prod_{j=1}^{K - 1}(1 + \frac{1}{r_j^2 h^2}) < 2$. For $r_j h = \frac{R}{2(n + 1)} \ge \sqrt{2(K - 1)}$, we have $\frac{1}{r_j^2 h^2} \le \frac{1}{2(K - 1)}$; setting $m' := K - 1 \ge 1$, the elementary binomial bound
$$
\left(1 + \frac{1}{2 m'}\right)^{m'} = 1 + \frac{1}{2} + \sum_{j = 2}^{m'} \frac{(m')^{\underline{j}}}{(m')^j} \frac{1}{2^j j!} \;<\; \frac{3}{2} + \sum_{j = 2}^\infty \frac{1}{2^j \cdot 2} \;=\; \frac{7}{4} \;<\; 2
$$
certifies $\int_{\mathbb{T}} w(x)\, dx > 0$, hence $\mathrm{ML}(V) > \frac{1}{n + 1}$. At $K = 2$, $r_1 = \frac{1}{2(n + 1)}$ and $u_2 = R(q_1, q_2) \ge \frac{6}{5}(n + 1)$ gives $\frac{1}{3 r_1^2 u_2^2} \le \frac{4}{3 \cdot (6/5)^2} = \frac{100}{108} < 1$. The super-LRC case follows identically from $r_j h \ge \frac{K}{8 n} \cdot \frac{R}{K - 1} \ge \sqrt{2(K - 1)}$.

**Parts B & C.** For each $j$, pick $\theta_j^* \in \mathbb{T}$ with $\|a \theta_j^*\| \ge \frac{1}{m_j + 1}$ for all $a \in A_j$ (possible since $\mathrm{ML}(A_j) \ge \frac{1}{m_j + 1}$). For every $|\theta - \theta_j^*| < r_j$ and every $a \in A_j$,
$$
\|a \theta\| \;\ge\; \|a \theta_j^*\| - a |\theta - \theta_j^*| \;>\; \frac{1}{m_j + 1} - \max(A_j) r_j \;=\; \frac{1}{n + 1}.
$$
Because $\|-a \theta\| = \|a \theta\|$, $-\theta_j^*$ has the identical open lonely interval of half-width $r_j$, yielding $2^K$ valid sign chambers $\vec{\sigma} \odot \vec{\theta}^*$. Applying PR #30 Theorem 2A gives Part B, and applying tilted Markov / tilted $R_5$ on $\mathrm{supp}(w_{\vec{\sigma}})$ gives Part C. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS` / `REPRODUCED`): Live Exact 2-Chamber Multi-Progression & Inductive Multi-Block Certifications

Exact piecewise-quadratic Simpson integration in `check_multi_chamber_bohr_and_degree7_sieves.py` certifies strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ on three concrete multi-block speed sets where uniform sieves fail:

| Multi-block speed set $V$ | Uniform $Q_{m^*}$ | Uniform $R_5$ | Uniform $Z_5^+$ | **2-Chamber Tilt** | Tilted lonely measure |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **M1** ($n = 12$): $11 \cdot [1..6] \sqcup 17 \cdot [1..6]$ (2 Wills progs) | $-0.3648$ | $-0.0347$ | $-0.0038$ | **$+0.9279$** | $0.9279$ (exact!) |
| **M2** ($n = 15$): $11 \cdot [1..5] \sqcup 17 \cdot [1..5] \sqcup \{41,47,53,59,61\}$ | $-0.3154$ | $-0.7528$ | $+0.0606$ | **$+0.5017$** (Markov at $(\frac{1}{8}, -\frac{1}{8})$) | $0.5017$ (exact!) |
| **M3** ($n = 8$): $5 \cdot T_1 \sqcup 47 \cdot T_1$ ($T_1 = [1, 3, 4, 7]$) | $-0.0974$ | $+0.0658$ | $+0.0074$ | **$+0.5780$** | $0.5780$ (exact!) |

Notice that on **M1**, *all three* uniform sieves ($Q_{m^*}, R_5, Z_5^+$) fail, yet both exact 2-chamber tilting ($+0.9279$) and Theorem 2A's analytic threshold ($17 > \frac{6}{5} \cdot 13 = 15.6$) certify full LRC. On **M2**, using the opposite-sign chamber $(\frac{1}{8}, -\frac{1}{8})$ avoids the resonant mode $-5 \cdot 11 - 4 \cdot 17 = -3 \cdot 41$ and makes tilted Markov **identically equal** to the tilted lonely measure ($+0.5017$). On **M3**, both exact tilting ($+0.5780$) and Theorem 2B's analytic bound certify two scaled copies of the irregular tight Wills set $T_1 = [1, 3, 4, 7]$.

---

## Theorem 4 (`HYPOTHESIS` / `REPRODUCED`): Breaking `Almost-Wills [1..9, 11]` via Degree-7 Sieves

Define the degree-7 integer-root zero-sieve polynomials $W_{7, (r_1, r_2, r_3)}(a) := -(a - 1) \prod_{j=1}^3 (1 - a / r_j)^2 \le \mathbf{1}_{a = 0}$. Running `python3 -W error research/dec13-multi-chamber-bohr-and-degree7-sieves/check_multi_chamber_bohr_and_degree7_sieves.py` completes in `~0.30s` with 100% pure `Fraction` arithmetic and certifies:

| Benchmark speed set $V$ at $\delta = \frac{1}{n + 1}$ | Exact $g(\delta)$ | Exact $\mathcal{H}_7$ (% of $g$) | **$W_{7, (2, 6, 10)}$** | **$W_{7, (3, 6, 10)}$** |
| :--- | :---: | :---: | :---: | :---: |
| **`Almost-Wills [1..9, 11]`** ($n = 10$, 20 Schurs, 46 quads) | $0.01233$ | **$+0.00590$** (47.9%) | **$+0.00236$** | **$+0.00025$** |
| `Almost-Wills [1..5, 7]` ($n = 6$) | $0.01633$ | **$+0.01595$** (97.7%) | **$+0.01213$** | **$+0.00422$** |
| `Primes n = 10` ($[2..29]$) | $0.07574$ | **$+0.06935$** (91.6%) | **$+0.06183$** | **$+0.06292$** |
| `Primes n = 12` ($[2..37]$) | $0.08611$ | **$+0.07547$** (87.6%) | **$+0.02420$** | **$+0.05632$** |
| `Dense 12 in [1..35]` ($n = 12$, 10 Schurs, 35 quads) | $0.18030$ | **$+0.16725$** (92.8%) | **$+0.10522$** | **$+0.14741$** |

In particular, `Almost-Wills [1..9, 11]` — which defeated every degree-3 and degree-5 sieve ($Q_{m^*} = -0.9172$, $R_5 = -0.4021$, $Z_5 = -0.8704$, $Z_5^+ = -0.1084$) — is strictly certified at full LRC by $\mathcal{H}_7$, $W_{7, (2, 6, 10)}$, and $W_{7, (3, 6, 10)}$.

---

## Literature Context (Snapshot as of December 13, 2026)

- **Small-$N$ base cases for Theorem 2B:** Rosenfeld (2025, `arXiv:2509.14111`) establishes LRC for all $N \le 8$ ($m_j \le 7$ moving runners), making Theorem 2B unconditional for arbitrary unions of $K$ blocks of size $\le 7$ at well-separated scales.
- **Orthogonal-polynomial moment bounds:** Theorem 1 identifies the exact Poisson($\lambda$) extremizers of the Hankel–Stieltjes zero-sieve hierarchy $\mathcal{H}_{2k + 1}$ as shifted Charlier polynomials, giving an elementary closed form for every $k \ge 1$.
- **Open boundary:** Combining Theorem 1's degree-$2k + 1$ hierarchy with Theorem 2's multi-chamber tilting reduces the remaining general-conjecture gap to a single structural question: when a speed set fails uniform $Z_5^+$ / $\mathcal{H}_7$ **and** fails multi-chamber tilting, how tightly must its speeds compress into a *single* low-rank progression/GAP whose basis scales themselves have low syzygy height?
