# Analytic Spike-Packing Bounds, Height-Free GCD-Variance, and Polynomial-Height Bohr Design Caps

**Date:** 2026-12-17  
**Branch:** `research/dec17-analytic-spike-packing-gcd-variance-and-bohr-design-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–4** (Parseval–Cauchy–Schwarz GCD-Covariance & Height-Free Variance/Cantelli, Symmetric CRT Pair-Folding & $r$-Wise Polynomial-Height Zone-2 Bohr Design Caps, Zone-1 Primorial Prime Budget & Unbounded-Height Sperner Collapse, and Exact Single-Angle Mass Retention): `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `1.89s`, `python3 -W error`, zero float trust in math):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Corrádi 1969, Tao 2018, Bedert 2025, Hu–Jing 2025, PRs #44, #68–#82):** `LITERATURE`
- **Closing the sub-$\sqrt{2n}$ medium-spike window $K \in [10, \lfloor \sqrt{2n} \rfloor]$ for degree-7 $P_7$ and proving an unconditional all-$n$ analytic lower bound on $\int_0^1 W_{\mathrm{E5++}} P_7 > 0$:** `OPEN QUESTION`

---

## 1. Motivation: Attacking the Core Analytic Bottleneck of `Engine 5++`

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

In PRs #80 and #82, we built `Engine 5++`: a blind Dual-Zone adaptive Sperner–Euler + frequency-1 Bohr zero weight $W_{\mathcal{A},\mathcal{B}}$ together with pure-integer adaptive dyadic quadrature that rigorously proves continuous positive measure $\int_0^1 W_{\mathcal{A},\mathcal{B}} P_7(M_V)\,dt > 0$ on 10- and 11-barrier bosses. Both PRs flagged the exact remaining analytic bottleneck toward a general theorem:

> **For an arbitrary $n$-element speed set $V \subset \mathbb{Z}_{>0}$, how many high-multiplicity collision spikes ($M_V(a/q) \ge K$) can coexist across Zones 1 and 2 — and how small is the continuous measure of $\{t \in \mathbb{T} : M_V(t) \ge K\}$?**

This package proves four explicit analytic bounds answering this question — from **height-free** $L^2$ GCD-energy bounds to **arbitrary polynomial-height** $H < \frac{1}{2}(n+2)^r$ Bohr design caps — and isolates the exact sub-$\sqrt{2n}$ gap that remains.

---

## 2. Theorem 1 — Exact Parseval–Cauchy–Schwarz GCD-Covariance & Height-Free Variance (`HYPOTHESIS` / `REPRODUCED`)

Define the **scale-invariant normalized GCD-energy** of $V$:
$$\mathcal{G}_2(V) \;:=\; \sum_{\substack{u, v \in V \\ u \neq v}} \frac{\gcd(u, v)^2}{u v} \;=\; \sum_{\substack{u, v \in V \\ u \neq v}} \frac{1}{(u/\gcd(u,v))\,(v/\gcd(u,v))}.$$

**Theorem 1.** *For **every** $n \ge 1$, **every** $n$-element set $V \subset \mathbb{Z}_{>0}$ (no height bound!), and **every** $\delta \in (0, \frac{1}{2})$:*
1. *(Pairwise GCD-Covariance):* For any $u, v \in \mathbb{Z}_{>0}$ with $g = \gcd(u, v)$, $a = u/g$, $b = v/g$,
   $$\left|\operatorname{Cov}\!\big(B_u(\delta), B_v(\delta)\big)\right| \;\le\; \frac{\sqrt{2\|a\delta\|(1 - 2\|a\delta\|)\,\cdot\,2\|b\delta\|(1 - 2\|b\delta\|)}}{a b} \;\le\; \min\!\left(\frac{1}{4 a b},\;\; \frac{2\delta}{\sqrt{a b}}\right),$$
   with **exact zero-slack equality** at $a = b = 1, \delta = \frac{1}{4}$.
2. *(Height-Free Universal Variance & Cantelli Spike-Measure Bound):* With $\mu = \mathbb{E}[M_V] = \frac{2n}{n+1} < 2$,
   $$\operatorname{Var}(M_V) \;\le\; \frac{2n(n - 1)}{(n + 1)^2} + \frac{1}{4}\,\mathcal{G}_2(V) \;<\; 2 + \frac{1}{4}\,\mathcal{G}_2(V),$$
   and for every spike threshold $K > \mu$ (in particular $K = 10$ for $P_7$),
   $$\operatorname{meas}\!\big\{t \in \mathbb{T} : M_V(t) \ge K\big\} \;\le\; \frac{\operatorname{Var}(M_V)}{\operatorname{Var}(M_V) + (K - \mu)^2} \;<\; \frac{2 + \frac{1}{4}\mathcal{G}_2(V)}{(K - 2)^2}.$$

*Proof (`HYPOTHESIS`).* Writing $B_1(t) = 2\delta + \sum_{k \neq 0} \frac{\sin(2\pi k \delta)}{\pi k} e^{2\pi i k t}$, Parseval's identity gives $2\sum_{m=1}^\infty \frac{\sin^2(2\pi m x)}{\pi^2 m^2} = 2\|x\|(1 - 2\|x\|) \le \frac{1}{4}$ for every $x \in \mathbb{R}$. Since $B_u(t) B_v(t)$ depends only on $g t \pmod 1$, rescaling $s = g t$ reduces to coprime $(a, b)$, whose cross-Fourier terms match only on $k_1 a = k_2 b \iff k_1 = m b, k_2 = m a$:
$$\operatorname{Cov}(B_a, B_b) = \frac{2}{a b}\sum_{m=1}^\infty \frac{\sin(2\pi m b \delta)\sin(2\pi m a \delta)}{\pi^2 m^2}.$$
Applying Cauchy–Schwarz to this sum yields (1) (and $2\|x\|(1 - 2\|x\|) \le \min(\frac{1}{4}, 2|x|)$ gives the two closed-form upper bounds). Summing over all $u, v \in V$ gives $\operatorname{Var}(M_V) \le n \cdot 2\delta(1 - 2\delta) + \frac{1}{4}\mathcal{G}_2(V)$, and Cantelli's one-sided inequality gives the continuous spike-measure cap. $\square$

`Check 1` (`REPRODUCED`) verifies all `184` exact coprime $(a, b, \delta)$ pairs (zero slack at $a = b = 1, \delta = \frac{1}{4}$) and computes exact continuous $\operatorname{Var}(M_V)$ on Wills $\{1..20\}$ (`3.7566 <= 9.4517`), Primes $\{p_1..p_{20}\}$ (`1.7955 <= 2.3703`, Cantelli $P(M \ge 10) \le 0.0349$), and Lacunary $\{2^0..2^{19}\}$ (`3.7705 <= 10.7234`) in pure `Fraction` arithmetic.

---

## 3. Theorem 2 — Symmetric CRT Pair-Folding & $r$-Wise Polynomial-Height Zone-2 Bohr Design Caps (`HYPOTHESIS` / `REPRODUCED`)

Let $V \subset \{1, \dots, H\}$ ($|V| = n$) and let $M_{\mathrm{Bohr}}(K; V)$ denote the number of distinct Zone-2 primes $q \in (n + 1, 2n + 1]$ carrying a non-multiple Bohr spike $S_q = \{v \in V : a_q v \equiv \pm 1 \pmod q\}$ of size $|S_q| \ge K$.

**Theorem 2.**
1. *(Symmetric CRT Folding, 2A):* For every integer $r \ge 2$ and any $r$ distinct Zone-2 primes $q_1, \dots, q_r \in (n + 1, 2n + 1]$,
   $$H \;<\; \frac{(n + 2)^r}{2} \quad\Longrightarrow\quad \left|S_{q_1} \cap \dots \cap S_{q_r}\right| \;\le\; \lambda_r \;:=\; 2^{r - 1}.$$
   In particular, for **quadratic height** $H < \frac{1}{2}(n + 2)^2$, every pair of distinct Zone-2 prime Bohr spikes satisfies $|S_{q_i} \cap S_{q_j}| \le \mathbf{2}$, and for **cubic height** $H < \frac{1}{2}(n + 2)^3$, every triple satisfies $|S_{q_i} \cap S_{q_j} \cap S_{q_k}| \le \mathbf{4}$.
2. *(Quadratic-Height Corrádi–Johnson Cap, $r = 2$, 2B):* For $H < \frac{1}{2}(n + 2)^2$ ($\lambda_2 = 2$) and every $K > \sqrt{2n}$,
   $$M_{\mathrm{Bohr}}(K; V) \;\le\; \left\lfloor \frac{n(K - 2)}{K^2 - 2n} \right\rfloor.$$
   For proportional spikes $K = \alpha n$, this yields the sharp $O(1)$ cap $\lfloor 1/\alpha \rfloor$ for large $n$ (at $n = 100$: $M_{\mathrm{Bohr}}(20) \le 9$, $M_{\mathrm{Bohr}}(30) \le 4$, $M_{\mathrm{Bohr}}(50) \le 2$ — **exact zero-slack sharpness**!).
3. *(Arbitrary Polynomial-Height $r$-Wise Jensen Cap, $r \ge 2$, 2C):* For **every** fixed $r \ge 2$ and $H < \frac{1}{2}(n + 2)^r$ ($\lambda_r = 2^{r-1}$), letting $M := M_{\mathrm{Bohr}}(K; V)$ and $\bar{d} := \frac{M K}{n}$,
   $$n \prod_{j=0}^{r-1}(\bar{d} - j)_+ \;\le\; 2^{r-1} \prod_{j=0}^{r-1}(M - j).$$
   In particular, for every proportional spike threshold $K = \alpha n$ with $\alpha > (2^{r-1}/n)^{1/r}$,
   $$M_{\mathrm{Bohr}}(\alpha n; V) \;\le\; \left\lfloor \frac{r - 1}{\alpha - (2^{r - 1} / n)^{1/r}} \right\rfloor \;=\; O_{r, \alpha}(1) \qquad\text{(independent of } n\text{!)}.$$

*Proof (`HYPOTHESIS`).*
- *Part 2A:* By CRT, the $2^r$ simultaneous congruence classes $v \equiv \pm c_j \pmod{q_j}$ ($1 \le j \le r$) modulo $Q := q_1 \cdots q_r \ge (n + 2)^r$ partition into $2^{r-1}$ additive-inverse pairs $\{x, Q - x\}$ with $x + (Q - x) = Q$. Since $H < Q/2$, at most one element of each pair can lie in $[1, H]$, leaving at most $2^{r-1}$ solutions.
- *Parts 2B–2C:* Let $d_v := |\{i \in [1, M] : v \in S_{q_i}\}|$, so $\frac{1}{n}\sum_v d_v \ge \frac{M K}{n} = \bar{d}$. The function $g_r(x) := \prod_{j=0}^{r-1}(x - j)$ for $x \ge r - 1$ (and $0$ on $[0, r - 1]$) is continuous and convex on $[0, \infty)$ with $g_r(d) = r!\binom{d}{r}$ for all $d \in \mathbb{Z}_{\ge 0}$. By double counting and Jensen's inequality,
  $$2^{r-1} \prod_{j=0}^{r-1}(M - j) \;\ge\; r!\sum_{i_1 < \dots < i_r} |S_{q_{i_1}} \cap \dots \cap S_{q_{i_r}}| \;=\; \sum_{v \in V} g_r(d_v) \;\ge\; n\,g_r(\bar{d}).$$
  For $r = 2$, $n \bar{d}(\bar{d} - 1) \le 2 M(M - 1)$ rearranges directly to Part 2B; for general $r \ge 2$, using $\prod_{j=0}^{r-1}(\bar{d} - j) \ge (\bar{d} - r + 1)^r$ and $\prod_{j=0}^{r-1}(M - j) \le M^r$ yields Part 2C. $\square$

`Check 2` (`REPRODUCED`) exhaustively verifies Part 2A at $r = 2$ ($n = 20, 50, 100$) and $r = 3$ ($n = 50, H = 70{,}303$), and certifies the exact $r = 3$ Jensen cap $M_{\mathrm{Bohr}}(300) \le 8$ at $n = 1000, H < 5.03 \times 10^8$.

---

## 4. Theorem 3 — Zone-1 Primorial Prime Budget, Disjointness, & Unbounded Sperner Collapse (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 3.** *For every $n \ge 2$, every $V \subset \{1, \dots, H\}$ ($|V| = n$), and every $Q, K \ge 2$:*
1. *(Primorial Prime-Factor Budget, 3A):* Letting $\Omega_{\ge Q}(H) := \max\{m \ge 0 : \prod_{i=1}^m p_{\ge Q, i} \le H\}$, every $v \le H$ has at most $\Omega_{\ge Q}(H)$ distinct prime factors $\ge Q$, so
   $$\left|\mathcal{P}_K^{(\ge Q)}(V)\right| \;\le\; \left\lfloor \frac{n \cdot \Omega_{\ge Q}(H)}{K} \right\rfloor.$$
   (For $Q = 13$: $13 \cdot 17 \cdot 19 = 4{,}199$ and $13 \cdot 17 \cdot 19 \cdot 23 = 96{,}577$, giving $\Omega_{\ge 13}(H) \le 2$ for $H \le 4{,}198$ and $\le 3$ for $H \le 96{,}576$.)
2. *(Large-Prime Disjointness, 3B):* For primes $p > \sqrt{H}$, the multiple sets $R_p(V)$ are pairwise disjoint, so $|\mathcal{P}_K^{(> \sqrt{H})}(V)| \le \lfloor n / K \rfloor$ (sharp).
3. *(Unbounded-Height Sperner Collapse, 3C):* Even when $H \to \infty$ allows arbitrarily many hot primes $|\mathcal{P}_K(V)| \to \infty$ (via a common divisor $P = \prod_{i=1}^M p_i$ dividing $n - 1$ runners with $\gcd(V) = 1$), every maximal element $q \in \mathcal{A}_K(V) := \max_{\mid} \{d \ge 2 : |R_d(V)| \ge K\}$ satisfies $q = \gcd(R_q(V))$, collapsing all $M$ primes to a single antichain element $\{P\}$ (and $V = \{1\} \cup P \cdot \{1, \dots, n-1\}$ is immediately certified by $t_* = \frac{\lfloor P/2 \rfloor}{P} + \frac{1}{P(n+1)}$).

`Check 3` (`REPRODUCED`) verifies the primorial cap, attains exact large-prime sharpness (`10 == floor(100/10)` at $H = 2500$), and certifies Unbounded Sperner Collapse at $P > 10^{36}$ (`25` hot primes $\to$ antichain size `1`, exact 1-line witness).

---

## 5. Theorem 4 — Exact Single-Angle Mass Retention & Continuous Triple-Zone Mega-Boss Certification (`HYPOTHESIS` / `REPRODUCED`)

- **Theorem 4A (Exact Mass Floor of $Z_{\pm \alpha}$):** For a single frequency-1 parabolic factor, $\int_0^1 (4u(1-u))^2\,du = \frac{8}{15}$. For the symmetric paired Bohr zero $Z_{\pm \alpha}(t) = (4\{t-\alpha\}(1-\{t-\alpha\}))^2 (4\{t+\alpha\}(1-\{t+\alpha\}))^2$ ($\alpha \in (0, \frac{1}{2})$), `Check 4` (`REPRODUCED`) integrates the piecewise degree-8 polynomial exactly in pure `Fraction` arithmetic, certifying the exact global minimum at maximally separated zeros $\alpha = \frac{1}{4}$:
  $$\min_{\alpha \in [0, 1/2]} \int_0^1 Z_{\pm \alpha}(t)\,dt \;=\; \int_0^1 Z_{\pm 1/4}(t)\,dt \;=\; \frac{103}{630} \;\approx\; 0.163492,$$
  with canonical Bohr angles retaining `0.260–0.405` of total mass.
- **Theorem 4B (Triple-Zone Mega-Boss Continuous Proof, `Check 5`, `REPRODUCED`):** On an $n = 100$ Triple-Zone Mega-Boss inside quadratic height (`max V = 1636 < 4199 < 5201`) carrying **three simultaneous spikes** — Zone-1 hidden divisor $|R_{13}| \ge 24$, Zone-2 Bohr #1 at $37/103$ (`M = 29`, $|R_{103}| = 0$), and Zone-2 Bohr #2 at $38/107$ (`M = 29`, $|R_{107}| = 0$):
  - Analytic caps hold with room to spare (`1 <= 20` Zone-1 primes, `2 <= 5` Zone-2 $K \ge 25$ spikes).
  - PR #80 divisor-only `Engine 5+` (antichain `[7..12, 26]`) crashes deeply at both $103$ (`-22.80`) and $107$ (`-46.11`).
  - Blind Dual-Zone `Engine 5++` detects all three spikes and proves the **TRUE CONTINUOUS LEBESGUE INTEGRAL**
    $$\int_0^1 W_{\mathrm{E5++}}(t)\,P_7(M_V(t))\,dt \;\ge\; +5.6688 \times 10^{-4} \;>\; 0 \quad\Longrightarrow\quad g\!\left(V;\; \frac{1}{101}\right) \;\ge\; 5.6688 \times 10^{-4} \;>\; 0$$
    across `15,694` adaptive pure-integer cells — without searching for any witness!

---

## 6. Honest Exact Boundaries (`Check 6`, `REPRODUCED` & `OPEN QUESTION`)

1. **Zero-Slack Sharpness of Corrádi–Johnson (`Check 6A`):** At $n = 100, H < 5{,}202, K = 50$, two disjoint 50-runner halves for $q_1 = 103$ and $q_2 = 107$ (`max V = 2676`) attain `M_Bohr(50) = 2 == floor(100*48 / 2300)` with **zero slack**.
2. **The Exact Sub-$\sqrt{2n}$ Analytic Bridge (`Check 6B`, `OPEN QUESTION`):** For degree-7 $P_7$, spikes turn negative starting at $K = 10$, whereas pairwise quadratic-height CRT ($\lambda_2 = 2$) activates strictly above $K > \sqrt{2n}$ (`K >= 15` at $n = 100$). Closing the medium-spike window $K \in [10, \lfloor \sqrt{2n} \rfloor]$ — either via higher-degree Bonferroni polynomials (pushing the defect threshold past $\sqrt{2n}$) or additive-energy control on medium spikes — together with extending spike-packing caps beyond polynomial height remains the core `OPEN QUESTION`.

---

## 7. Reproducibility

```bash
python3 -W error research/dec17-analytic-spike-packing-gcd-variance-and-bohr-design-lrc/check_analytic_spike_packing_gcd_variance_and_bohr_design_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `1.89s`, plus `25/25` repository tests in `1.43s`).
