# Analytic Inverse Forcing from Engines 1–4 Failure, Degree-7 Defect-to-Spike Thresholds, and Blind Adaptive Divisor-Triggered Sperner–Euler Antichain Lifting

**Date:** 2026-12-17  
**Branch:** `research/dec17-inverse-forcing-and-adaptive-sperner-euler-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–3** (Forced Small-Multiple Spectrum, Bounded-Height Rigidity for $H < 2n$, Prime-Weighted Sum Bound, Degree-7 Defect-to-Spike Forcing, and Exact-vs-Bohr $q \le n + 1$ Classification): `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `2.70s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #68–#79):** `LITERATURE`
- **Global all-$n$ analytic bound on $|\mathcal{A}(V)|$ and continuous $\mathbb{E}_{W_{\mathcal{A}(V)}}[P_7] > 0$:** `OPEN QUESTION`

---

## 1. Motivation: Attacking the Inverse Bridge

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

In PR #79, our 5-engine unified blind certifier certified `13/13 = 100%` of our structural and adversarial benchmarks (up to the 9-Barrier `HyperOmega`), leaving two sharp mathematical questions:
1. **What exact arithmetic structure is forced on $V$ when Engines 1 and 2 fail?**
2. **What happens when an adversary plants hidden high-multiplicity divisors $q_* > Q = 12$ (a 10-Barrier Boss that breaks fixed `W_12^top` by `-23,744`), and how does the exact $P_7$ defect identity close the loop?**

This package answers both questions with exact analytic theorems and pure-integer verifications.

---

## 2. Theorem 1 — Analytic Inverse Forcing & Bounded-Height Rigidity (`HYPOTHESIS` / `REPRODUCED`)

Let $V \subset [1, H]$ ($|V| = n$) defeat Engine 1 (Zero-Collision for $q \in [2..n+1]$) and Engine 2 (PR #79 Multi-Modulus Slow-Band Annihilation). Write $r_0(q) := \min\{v \in V : q \mid v\}$ and $r_{\max}(q) := \max\{v \in V : q \mid v\}$.

**Theorem 1.**
1. **Forced Small-Multiple Spectrum (1A):** For every integer $q \in \{2, \dots, n\}$ satisfying $r_{\max}(q) \le n r_0(q)$,
   $$r_0(q) \;<\; \frac{q}{n + 1 - q}\cdot H.$$
2. **Exact Bounded-Height Rigidity Theorem for $H < 2n$ (1B):** If $V \subset [1, H]$ with $H < 2n$ defeats Engines 1 and 2, then **every single integer**
   $$q \in \left\{2, 3, \dots, \left\lfloor n + 1 - \frac{H}{2} \right\rfloor\right\}$$
   is **forced to belong to $V$** with zero exceptions.
3. **Prime-Weighted Deduplicated Sum Bound (1C):** For every prime $p \le n$ with $r_{\max}(p) \le n r_0(p)$, letting $M_p(c) := \max\{v \in S_p : v \equiv c \pmod p\}$ (or $0$ if empty),
   $$\sum_{c=1}^{p-1} M_p(c) \;>\; \frac{(p - 1)(n + 1 - p)}{n + 1}\cdot r_0(p).$$

*Proof of Theorem 1 (`HYPOTHESIS`).*
- *Part 1A:* Contrapositive of PR #79 Corollary 1A: if $r_0(q) \ge \frac{q}{n + 1 - q} H$ and $r_{\max}(q) \le n r_0(q)$, then $\max(S_q) \le H \le \frac{n + 1 - q}{q} r_0(q)$, so $t_* = \frac{1}{q} + \frac{\delta}{r_0(q)}$ certifies full LRC for $V$.
- *Part 1B:* Since $H < 2n$, for every $q \ge 2$ we have $r_{\max}(q) \le H < 2n \le n q \le n r_0(q)$ automatically. For every $q \le n + 1 - \frac{H}{2}$, Part 1A gives $r_0(q) < \frac{q}{n + 1 - q} H \le \frac{q}{H/2} H = 2q$. Since $q \mid r_0(q)$ and $0 < r_0(q) < 2q$, we must have $r_0(q) = q \in V$.
- *Part 1C:* Failure of Engine 2 at prime $p$ implies failure of PR #79 Theorem 2 at $\tau = \frac{\delta}{r_0(p)}$, forcing $\sum_{c=1}^{p-1} \max(0, \lceil \theta + x_c \rceil - 1) \ge p - 1$ where $\theta = \frac{p}{n + 1} \in (0, 1)$ and $x_c = \frac{M_p(c)}{r_0(p)}$. For every $\theta \in (0, 1)$ and every $x \ge 0$, $\max(0, \lceil \theta + x \rceil - 1) \le \frac{x}{1 - \theta}$ (strict for $x > 0$: if $m = \lceil \theta + x \rceil - 1 \ge 1$, then $x > m - \theta$, so $\frac{x}{1 - \theta} > \frac{m - \theta}{1 - \theta} = m + \frac{(m-1)\theta}{1 - \theta} \ge m$). Summing over $c$ yields $p - 1 < \frac{1}{1 - \theta}\sum_c \frac{M_p(c)}{r_0(p)}$, which rearranges to Part 1C. $\square$

`Check 1` verifies the ceiling inequality across `1,900` $(\theta, x)$ pairs, verifies Bounded-Height Rigidity at $H = 150$ ($q \in \{2..26\}$), and confirms Part 1C across 7 primes on the 10-Barrier Boss.

---

## 3. Theorem 2 — Exact Degree-7 Defect-to-Spike Forcing & Exact-vs-Bohr Classification (`HYPOTHESIS` / `REPRODUCED`)

Let $P_7(m) := (1 - m)\prod_{r \in \{3, 4, 5, 6, 8, 9\}} (1 - \frac{m}{r})$ and define the non-negative defect $R_7(m) := \mathbf{1}_{m = 0} - P_7(m) \ge 0$.

**Theorem 2.**
1. **Exact Defect Profile:** $R_7(m) = 0$ identically on $\{0, 1, 3, 4, 5, 6, 8, 9\}$, $R_7(2) = \frac{7}{180} \approx 0.0389$, $R_7(7) = \frac{1}{90} \approx 0.0111$, and $R_7(m)$ explodes for $m \ge 10$ ($R_7(10) = \frac{7}{12}$, $R_7(30) = 217{,}718$, $R_7(54) = 25{,}385{,}675$).
2. **Spike-Forcing Criterion:** For any probability measure $\mu$ on $\mathbb{T}$, $\mu(M_V = 0) = \mathbb{E}_\mu[P_7(M_V)] + \mathbb{E}_\mu[R_7(M_V)]$. Thus whenever $\mu(M_V = 0) > \frac{7}{180}\mu(M_V = 2) + \frac{1}{90}\mu(M_V = 7)$ and $\mathbb{E}_\mu[P_7(M_V)] \le 0$, $\operatorname{supp}(\mu)$ is **forced** to contain high-multiplicity spikes $M_V(t) \ge 10$.
3. **Sharp Exact-vs-Bohr Boundary (`Check 6A`):** For **every** rational $a/q$ with $q \le n + 1$ ($\gcd(a, q) = 1$),
   $$\|v \cdot \tfrac{a}{q}\| < \frac{1}{n + 1} \quad\Longleftrightarrow\quad q \mid v.$$
   Hence **100% of all Farey collision spikes with denominator $q \le n + 1$ are exact-multiple spikes $|R_q(V)| \ge 10$** — approximate-divisor (Bohr) non-multiple spikes only begin strictly above $q > n + 1$ (verified at $q = 103$, where `20/20` non-multiples $v \equiv \pm 1 \pmod{103}$ collide at $t = \frac{1}{103}$).

---

## 4. Theorem 3 — Blind Adaptive Divisor-Triggered Sperner–Euler Antichain Lifting (`Engine 5+`, `REPRODUCED`)

Motivated directly by Theorem 2 (Parts 2 & 3), `Engine 5+` performs a blind $O(n)$ scan of divisors $q > Q = 12$ for hot multiples $|R_q(V)| \ge 10$, prunes $\{7, 8, 9, 10, 11, 12\} \cup \mathcal{H}_{10}(V)$ to its **minimal Sperner antichain** $\mathcal{A}(V)$ under divisibility (preserving 100% of order-2 Farey zeros!), and evaluates the zero-trig pure-integer Parabolic Sperner–Euler weight $W_{\mathcal{A}(V)}(t) = \prod_{q \in \mathcal{A}(V)} (4\{qt\}(1 - \{qt\}))^2$:

| 10-Barrier Boss ($n = 100$, `E1 = None`, `E2 = None`) | Fixed `W_12^top` $\mathbb{E}[P_7]$ (`max_M`) | Blind Sperner Antichain $\mathcal{A}(V)$ | Adaptive `E5+` $\mathbb{E}[P_7]$ (`max_M`) | Capture $\frac{\mathbb{E}[P_7]}{P(M=0)}$ | Exact Witness $t_*$ |
|---|---:|---|---:|---:|---|
| **Hidden-13** (`|R_13|=54`, incl. `169`, `max=15977`) | **`-23,743.82`** (`54`) | `[7..12, 39, 52, 65]` (`+3` factors!) | **`+0.0805`** (`10`) | **`88.5%`** | `47/2600` |
| **Dual-Hidden 13 & 17** (`|R_13|=28, |R_17|=29`) | **`-110.31`** (`28`) | `[7..12, 26, 39, 51, 65, 68]` (`+5` factors!) | **`+0.1402`** (`11`) | **`90.4%`** | `59/2600` |

On `Hidden-13`, adding just **3** Sperner-pruned factors `[39, 52, 65]` collapses $\mathbb{E}[R_7]$ by **`2,283,000x`** (`23,743.86 -> 0.0104`) and flips $\mathbb{E}[P_7]$ from **`-23,743.82`** straight to **`+0.0805 > 0`**!

---

## 5. Honest Open Frontier (`Check 6B`, `OPEN QUESTION`)

While `Engine 5+` closes even single- and dual-hidden-divisor 10-barrier bosses cleanly, an unconditional all-$n$ proof of general LRC still requires bounding $|\mathcal{A}(V)|$ (including any approximate-divisor Bohr spikes at $q > n + 1$) and proving continuous $\mathbb{E}_{W_{\mathcal{A}(V)}}[P_7(M_V)] > 0$ analytically whenever Engines 1–4 fail.

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-inverse-forcing-and-adaptive-sperner-euler-lrc/check_inverse_forcing_and_adaptive_sperner_euler_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `2.70s`, plus `25/25` repository tests).
