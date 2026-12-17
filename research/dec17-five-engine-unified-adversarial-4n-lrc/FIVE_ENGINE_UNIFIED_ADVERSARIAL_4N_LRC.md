# Multi-Prime Slow-Band Annihilation, Deduplicated Pigeonhole Clearance, and the 5-Engine Unified Blind Certifier Across 13 Adversarial Benchmarks

**Date:** 2026-12-17  
**Branch:** `research/dec17-five-engine-unified-adversarial-4n-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1 & 2** (Multi-Modulus Slow-Band Annihilation, Narrow-Band Universal Corollary, and Deduplicated Prime-$p$ Pigeonhole Clearance): `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `13/13 = 100%` blind certified, `3.77s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #68–#78):** `LITERATURE`
- **All-$n$ Inverse Theorem connecting Engines 1–4 failure to Engine 5 positivity:** `OPEN QUESTION`

---

## 1. Motivation: Stress-Testing the Combined 78-PR Arsenal

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

Across PRs #68–#78 we built five distinct certification engines covering tight/bounded sets (PR #70, #73), scale-split and two-sided modular Hann/Squared-Hann peeling (PR #75, #76), localized Bonferroni $P_3^{(b)}$/GCD transfer (PR #77), rigid-arc & phase-collapse AP/2D-GAP blocks (PR #78), and Sperner–Euler antichain degree-5/7 sieves (PR #68, #69).

In PR #78 (`Check 6C`) we identified the exact remaining frontier: high-rank unstructured dense speed sets hitting all $n - 1$ divisors $q \in \{2..n\}$, with no $3.6\times$ scale gap and no large AP/2D-GAP block. In this package we:
1. Prove **two sharp new analytic theorems** (**Multi-Modulus Slow-Band Annihilation** and **Deduplicated Prime-$p$ Pigeonhole Clearance**) that close even **6-, 7-, and 8-barrier adversarial bosses** in closed form;
2. Introduce a **100% pure-rational Parabolic Sperner–Euler Top-Half Weight** $W_Q^{\mathrm{top}}(t) := \prod_{q = \lfloor Q/2 \rfloor + 1}^{Q} (4\{qt\}(1 - \{qt\}))^2$ (exact order-2 vanishing at every Farey fraction $a/d$ for $1 \le d \le Q$, **zero trig**); and
3. Assemble all 5 engines into a **strictly blind pure-`Fraction` certifier** and stress-test it against **13 structural and purpose-built adversarial benchmarks** culminating in a **9-Barrier Hyper-Omega-Boss** engineered specifically to defeat Engines 1, 2, 3, and 4 simultaneously.

---

## 2. Theorem 1 — Multi-Modulus Slow-Band Annihilation & Narrow-Band Corollary (`HYPOTHESIS` / `REPRODUCED`)

Fix $q \in \{2, \dots, n + 1\}$ and coprime $a \in \{1, \dots, q - 1\}$. Let $R_q := \{v \in V : q \mid v\}$, $S_q := V \setminus R_q$, and
$$\varepsilon_q^+(a) := \min_{v \in S_q} \frac{1 - \delta - \frac{(va) \bmod q}{q}}{v}.$$

**Theorem 1 (Multi-Modulus Slow-Band Annihilation).**
1. If $R_q = \emptyset$, then $t_* = \frac{a}{q}$ certifies full LRC for $V$.
2. If $R_q \ne \emptyset$ with $r_0 := \min(R_q)$, $r_{\max} := \max(R_q)$, and
   $$\frac{r_{\max}}{r_0} \;\le\; n \qquad\text{AND}\qquad r_0 \cdot \varepsilon_q^+(a) \;\ge\; \delta,$$
   then the **single explicit closed-form rational**
   $$t_* := \frac{a}{q} + \frac{\delta}{r_0} = \frac{a r_0 (n + 1) + q}{q r_0 (n + 1)}$$
   satisfies $\|v t_*\| \ge \delta$ for **every** $v \in V$.

*Proof (`HYPOTHESIS`).* For every $v \in S_q$, since $0 < \frac{\delta}{r_0} \le \varepsilon_q^+(a)$ and $(va)\bmod q \ge 1 \ge q\delta$, the fractional part of $v t_*$ lies in $[\frac{1}{q}, 1 - \delta] \subseteq [\delta, 1 - \delta]$, so $\|v t_*\| \ge \delta$. For every $r \in R_q$, $r t_* = \frac{r}{q}a + \frac{r}{r_0}\delta \equiv \frac{r}{r_0}\delta \pmod 1$. Since $1 \le \frac{r}{r_0} \le \frac{r_{\max}}{r_0} \le n$, we have $\delta \le \frac{r}{r_0}\delta \le n\delta = 1 - \delta$, so $\|r t_*\| \ge \delta$. $\square$

**Corollary 1A (Universal Narrow-Band Law).** For any $q \in \{2, \dots, n\}$, if $r_{\max} \le n r_0$ and $\max(S_q) \le \frac{n + 1 - q}{q} r_0$, then **every** coprime $a \in \{1, \dots, q - 1\}$ yields an exact lonely witness $t_* = \frac{a}{q} + \frac{\delta}{r_0}$ (since $\varepsilon_q^+(a) \ge \frac{1/q - \delta}{\max(S_q)} = \frac{n + 1 - q}{q(n+1)\max(S_q)} \ge \frac{\delta}{r_0}$). `Check 1` verifies all `46/46` anchors at $q = 47$ on `SuperBoss-D` (`{101} U {100001..100099}`, $1000\times$ blowup) and on the $10^{30}$-scale band $[10^{30}+1, 10^{30}+100]$.

---

## 3. Theorem 2 — Deduplicated Prime-$p$ Pigeonhole Clearance Theorem (`HYPOTHESIS` / `REPRODUCED`)

Let $p \le n + 1$ be prime and $\tau > 0$. For each nonzero residue class $c \in \{1, \dots, p - 1\}$, define $M_p(c) := \max\{v \in S_p : v \equiv c \pmod p\}$ (or $0$ if empty).

**Theorem 2.** There is **guaranteed** to exist an anchor $a \in \{1, \dots, p - 1\}$ with $\varepsilon_p^+(a) \ge \tau$ whenever
$$\sum_{c=1}^{p-1} \max\!\Big(0,\; \Big\lceil p\big(\delta + M_p(c)\tau\big) \Big\rceil - 1\Big) \;<\; p - 1.$$

*Proof (`HYPOTHESIS`).* All $v \in S_p$ with $v \equiv c \pmod p$ share the same residue $(ca) \bmod p$, so $M_p(c)$ strictly dominates all smaller elements of class $c$. Class $c$ fails right clearance $\tau$ at anchor $a$ iff $(ca)\bmod p > p(1 - \delta - M_p(c)\tau)$, i.e., iff $k := p - ((ca)\bmod p) \in \{1, \dots, p - 1\}$ satisfies $k < p(\delta + M_p(c)\tau)$, which holds for exactly $\max(0, \lceil p(\delta + M_p(c)\tau) \rceil - 1)$ values of $a \in \{1, \dots, p - 1\}$ since $p$ is prime. Summing over all $c$ and applying the pigeonhole principle yields the theorem. $\square$

`Check 2` verifies Theorem 2 on `Almost-Wills n=100` (`bad_sum = 99 < 100`) and on a duplicate-residue benchmark where the naive undeduplicated sum fails (`147 >= 100`) while the deduplicated sum certifies (`98 < 100`).

---

## 4. The 5-Engine Unified Blind Certifier (`13/13 = 100%` Certified, `Checks 3–5`, `REPRODUCED`)

Given ONLY an unlabeled $n = 100$ speed set $V$, the certifier runs strictly blind in order:
1. **Engine 1 (PR #70):** Zero-collision $q \in [2..n+1]$ + exact discrete Ramanujan–totient $\nu_q^*$ over $[n+1..2n+1]$.
2. **Engine 2 (PR #79 Theorems 1 & 2):** Multi-prime residue-optimized slow-band annihilation $t_* = \frac{a}{p} + \frac{\delta}{r_0}$.
3. **Engine 3 (PR #75 + PR #76):** Scale-split $J_1(M)$ & two-sided / slow-excised modular Hann peeling.
4. **Engine 4 (PR #77 + PR #78):** GCD-decoupled zero-error transfer, rigid-arc consecutive block, and phase-collapse AP.
5. **Engine 5 (PR #68/#69 Pure-Rational Parabolic Sperner–Euler Sieve):** Exact pure-integer Parabolic Sperner–Euler Top-Half Weight $W_{12}^{\mathrm{top}}(t) = \prod_{q=7}^{12} (4\{qt\}(1 - \{qt\}))^2$ with tuned-root $P_5^{(3,6)}$ and $P_7$ on $\mathcal{G}_{2400}$.

| Benchmark ($n = 100$) | Height $\max(V)$ | Blind Certifying Engine | Verified $\min\|vt_*\|$ |
|---|---:|---|---:|
| `B01-TightWills-100` ($g = 0$) | `100` | `E1-ZeroColl(q=101)` | `0.00990` |
| `B02-AlmostWills-100` | `101` | `E1-ZeroColl(q=100)` | `0.01000` |
| `B03-6Barrier-Boss1-H400` (all 100 divs + 22 primes) | `396` | `E1-NuQ(q=201, E=0.909)` | `0.01493` |
| `B04-6Barrier-Boss2-H350` (all 100 divs + 22 primes) | `350` | `E1-NuQ(q=201, E=0.985)` | `0.01493` |
| `B05-7Barrier-SuperBoss-A` (all 100 divs, kills $p=101$) | `400` | `E2-PrimeExc(p=47, a=1, |Rp|=2)` | `0.00990` |
| `B06-7Barrier-SuperBoss-D` (`101 + [100001..100099]`) | `100099` | `E1-ZeroColl(q=100)` *(+ E2 Narrow-Band)* | `0.01000` |
| `B07-7Barrier-SuperBoss-E` (97 scrambled residues mod 101) | `5349` | `E1-ZeroColl(q=4)` *(+ E2 `p=97`)* | `0.25000` |
| `B08-72pctEven-ScaleSplit` (`72%` even) | `1570` | `E1-ZeroColl(q=57)` *(+ E3 verified)* | `0.01754` |
| `B09-HighHeight-Sub2xGap` (`1.88x < 2`) | `1924` | `E1-ZeroColl(q=72)` *(+ E3 verified)* | `0.01389` |
| `B10-85pctAP-ZeroGap` (`85%` AP, 0 gap) | `2452` | `E1-ZeroColl(q=29)` *(+ E4 verified)* | `0.03448` |
| `B11-80pctTightWills-GCD` (`80%` Tight Wills) | `2080` | `E1-ZeroColl(q=81)` *(+ E4 verified)* | `0.01235` |
| `B12-8Barrier-OmegaBoss` (all 100 divs + all 46 primes $\le 199$) | `3650` | **`E2-PrimeExc(p=101, a=33, |Rp|=1)`** | `0.00990` |
| **`B13-9Barrier-HyperOmega`** (defeats E1, E2, E3, AND E4!) | `15712` | **`E5-SpernerEulerW12(P5=+0.0116, P7=+0.0929)`** | **`0.01083`** |

**Highlight on `B13-9Barrier-HyperOmega` (`Check 5`):** Purpose-built with all 100 divisors $q \in \{2..101\}$ hit, all 46 primes $\le 199$ present, 6 dense geometric bands up to `15712`, and max consecutive ratio `1.419 < 1.5`, so **Engines 1, 2, 3, and 4 ALL return `None`** — yet **Engine 5** certifies it in pure integer arithmetic with $\mathbb{E}_{W_{12}^{\mathrm{top}}}[P_5^{(3,6)}] = +0.0116 > 0$, $\mathbb{E}_{W_{12}^{\mathrm{top}}}[P_7] = +0.0929 > 0$, and exact witness $t_* = \frac{31}{2400}$ ($\min\|vt_*\| = 0.010833 \ge \frac{1}{101}$)!

---

## 5. Exact Complementarity & The Open Inverse Bridge (`Check 6`, `REPRODUCED` / `OPEN QUESTION`)

- **Exact Complementarity (`Check 6A`):** Tight Wills `{1..100}` defeats Engine 5 (`g = 0`, both $P_5, P_7 < 0$ on $W_{12}^{\mathrm{top}}$) and is closed instantaneously by Engine 1 (`q = 101`); conversely, `9-Barrier Hyper-Omega` defeats Engines 1–4 and is closed by Engine 5 (`P_7 = +0.0929 > 0`).
- **The Exact Remaining Open Bridge to General LRC (`Check 6B`, `OPEN QUESTION`):** While our 5 engines certified `13/13 = 100%` of our structural and adversarial gauntlet, an unconditional all-$n$ proof of general LRC still requires an **analytic Inverse Theorem**: proving that any arbitrary speed set $V$ simultaneously defeating Engines 1–4 (all divisors $2..n+1$ hit, all primes $p \le n+1$ blocked from slow-band excision, no scale-split gap, no large AP/2D-GAP/GCD block) is forced to have bounded low-Farey spike energy so that Engine 5 ($\mathbb{E}_{d\varpi_Q^{\mathrm{top}}}[P_7(M_V)] > 0$) holds unconditionally for some $Q = Q(n)$.

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-five-engine-unified-adversarial-4n-lrc/check_five_engine_unified_adversarial_4n_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `3.77s`, plus `25/25` repository tests).
