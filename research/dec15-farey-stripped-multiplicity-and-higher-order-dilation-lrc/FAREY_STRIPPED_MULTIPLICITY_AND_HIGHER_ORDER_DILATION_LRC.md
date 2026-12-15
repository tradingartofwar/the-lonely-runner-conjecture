# The 4-Line GCD-Farey Stripped-Multiplicity Theorem, Exactness of Higher-Order Stripped Dilation ($\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}$), & Conquest of Slow–Fast and Divisor Walls at Full LRC

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1 < v_2 < \dots < v_n\}$ relative to the stationary reference runner $0$. Full LRC corresponds to $\delta_0 = \frac{1}{n + 1}$ (covering density $\alpha = 2 n \delta_0 = \frac{2n}{n+1} \uparrow 2$).  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Sections 3–4 (stripped multiplicity $M_\delta$ & spillover); companion repo PRs #41, #43, #47 | `LITERATURE` / `HYPOTHESIS` | Snapshot 2026-12-15; companion repo proof candidates remain `HYPOTHESIS`. |
| **Theorem 1 (4-Line GCD-Farey Stripped-Multiplicity Theorem):** Pairwise & triple GCD-Farey separation on surviving centers $c = a/q$, proving $\frac{q_j}{\min(\gcd(q_1,q_j), \gcd(q_j,q_{k+1}))} \ge \frac{1}{\delta}$ for every interior covering center and global ceiling $M_\delta(t) \le 2 + \#\{c = a/q \ni t : q \ge \frac{1}{\delta}\}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified across every active sub-interval of 6 diverse families (`REPRODUCED`). |
| **Theorem 2 (Universal Exactness of $\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}$ on Bounded-Max-Speed & Disjoint-Layer Sets):** 5-line proof that $\mathcal{D}_2'^{\,\mathrm{strip}}$ is 100% exact on `Wills {1..n}` & disjoint-layer rational boxes $A \cup p A$, and $\mathcal{D}_4'^{\,\mathrm{strip}}$ is 100% exact on ALL $n$-subsets of $\{1, \dots, n+1\}$ (all Almost-Wills sets) at full LRC $\delta_0 = \frac{1}{n+1}$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified in exact `Fraction` on `Wills(3..12)`, 3 disjoint-layer boxes, 78 Almost-Wills sets up to `n=20`, and `204/204` subsets of $\binom{9}{6} \cup \binom{10}{7}$ (`REPRODUCED`). |
| **Theorem 3 (Divisor-Set Multiplicity Collapse & Conquest of PR #41's Slow–Fast Walls at Full LRC):** Exact `max M <= 3` collapse & 100% exactness of $\mathcal{D}_4'^{\,\mathrm{strip}}$ across `Div(60..1260)` (`n = 12..36`); conquest of `{1..6}U{101..106}`, `{1..7}U{101..107}`, `{1..8}U{101..108}`, primes, shifted sets, & `60/60` exact random+slow-fast trials at full LRC | `REPRODUCED` | Exact pure-`Fraction` certificates using provably collision-free $\varepsilon = \frac{1}{10\,m_{\max}^2\,\mathrm{den}(\delta_0)}$ (`0` floating-point trust). |
| **Theorem 4 (Honest Scope Boundary):** Imbalanced fast cluster `{1..5}U{101..115}` (`n = 20`) reaches `max M = 12` and breaks $\mathcal{D}_4'^{\,\mathrm{strip}}, \mathcal{D}_6'^{\,\mathrm{strip}}, \mathcal{D}_8'^{\,\mathrm{strip}}$ at full LRC $\delta_0 = \frac{1}{21}$, recovering cleanly at $\alpha = 1.50$ ($\mathcal{D}_8'^{\,\mathrm{strip}} > 0$) and $\alpha = 1.20$ ($\mathcal{D}_4'^{\,\mathrm{strip}}, \mathcal{D}_6'^{\,\mathrm{strip}} > 0$, $\mathcal{D}_8'^{\,\mathrm{strip}}$ exact) | `REPRODUCED` | Isolates the exact remaining obstruction for degree-6 full-LRC sieves: unstripped high-denominator fast clusters inside a single slow interval. |

---

## 1. Motivation: Why Raw Higher-Order Spillover Failed on Slow–Fast & Large Divisor Sets

In PR #41, higher-order dilation spillover $\mathcal{D}_{2d+2}'$ on the raw multiplicity $N_\delta(t)$ pushed the Type-II dissociated ceiling past full LRC ($\alpha = 2.3264 > 2$ at $\mathcal{D}_6'$), **but failed dramatically** on:
- Slow–fast multiscale clusters like `{1..6} U {101..106}` and `{1..7} U {101..107}` (where raw $\mathcal{D}_4', \mathcal{D}_6', \mathcal{D}_8'$ plunged down to `-4.41`, `-16.18`, `-15.86`);
- Large divisor sets like `Div(720)` (`n = 30`) and `Div(1260)` (`n = 36`), where raw $\mathcal{D}_6'$ crashed to `-1.96` and `-2.39`.

The culprit was **Type-I concentric multiplicity stacking**: in raw $N_\delta$, all $n$ runners stack at $t = 0$ (and many stack at $1/2, 1/3, \dots$), inflating $N_\delta$ to $n$ whenever even one fast runner intersects a slow concentric cone.

Replacing $N_\delta$ by the **stripped multiplicity $M_\delta$** (retaining only the widest interval $B(m_q; \delta)$ at each reduced rational center $a / q \in \mathbb{T}$) eliminates concentric stacking completely — and obeys a **4-line GCD-Farey multiplicity ceiling** that collapses `max M` from `36` down to `2` or `3` on divisor sets and shatters PR #41's slow–fast walls at full LRC $\delta_0 = \frac{1}{n+1}$!

---

## 2. Theorem 1: The 4-Line GCD-Farey Stripped-Multiplicity Theorem

### Theorem 1 (GCD-Farey Separation & Interior-Denominator Law for $M_\delta$)
Let $V \subset \mathbb{Z}_{>0}$ be any finite speed set, $\delta \in (0, \frac{1}{2})$, and let $M_\delta(t)$ be the stripped multiplicity function of the surviving distinct-center intervals $I_c(\delta) := [c - \delta/m_q,\; c + \delta/m_q]$ indexed by reduced centers $c = a / q \in \mathbb{T}$, where $m_q := \min\{v \in V : q \mid v\} \ge q$.

1. **Pairwise GCD-Farey Separation:** Any two distinct surviving centers $c_1 = a_1/q_1 \ne c_2 = a_2/q_2$ satisfy $\|c_1 - c_2\|_{\mathbb{T}} \ge \frac{\gcd(q_1, q_2)}{q_1 q_2}$. Hence $I_{c_1}(\delta) \cap I_{c_2}(\delta) \ne \emptyset$ implies
   $$\frac{q_1 + q_2}{\gcd(q_1, q_2)} \;\ge\; \frac{1}{\delta} \qquad \left(\text{strictly } > \frac{1}{\delta} \text{ for open intervals}\right).$$
2. **Triple GCD-Farey Interior-Denominator Law (4-Line Proof):** Suppose $k + 1 \ge 3$ distinct surviving intervals $I_{c_1}(\delta), \dots, I_{c_{k+1}}(\delta)$ cover a common point $t \in \mathbb{T}$, ordered monotonically $c_1 < c_2 < \dots < c_{k+1}$ along the short arc of length $< \frac{1}{2}$ containing $t$. Then **every** interior center $c_j$ ($2 \le j \le k$) satisfies
   $$\frac{q_j}{\min\big(\gcd(q_1, q_j),\; \gcd(q_j, q_{k+1})\big)} \;\ge\; \frac{1}{\delta} \qquad \left(\text{in particular, } q_j \ge \frac{1}{\delta}\right).$$
3. **Global Multiplicity Ceiling:** For every $t \in \mathbb{T}$,
   $$M_\delta(t) \;\le\; 2 \;+\; \#\left\{c = \frac{a}{q} \text{ surviving center covering } t \text{ with } q \ge \frac{1}{\delta}\right\}.$$

**Proof.**
(1) Since $a_1/q_1 \ne a_2/q_2$ and $g := \gcd(q_1, q_2)$, writing $a_1/q_1 - a_2/q_2 = (a_1(q_2/g) - a_2(q_1/g))/\operatorname{lcm}(q_1, q_2)$ gives $\|c_1 - c_2\|_{\mathbb{T}} \ge \frac{1}{\operatorname{lcm}(q_1, q_2)} = \frac{g}{q_1 q_2}$. Overlap forces $\|c_1 - c_2\|_{\mathbb{T}} \le \frac{\delta}{m_{q_1}} + \frac{\delta}{m_{q_2}} \le \delta(\frac{1}{q_1} + \frac{1}{q_2}) = \frac{\delta(q_1 + q_2)}{q_1 q_2}$, cancelling $q_1 q_2$ gives (1).
(2) Fix any interior index $2 \le j \le k$. Since $t \in I_{c_1}(\delta) \cap I_{c_{k+1}}(\delta)$ and $c_1 < c_j < c_{k+1}$ along the short arc containing $t$, we have $c_{k+1} - c_1 = (c_{k+1} - t) + (t - c_1) \le \frac{\delta}{m_{q_1}} + \frac{\delta}{m_{q_{k+1}}} \le \delta(\frac{1}{q_1} + \frac{1}{q_{k+1}})$. On the other hand, by (1),
$$c_{k+1} - c_1 \;=\; (c_j - c_1) + (c_{k+1} - c_j) \;\ge\; \frac{\gcd(q_1, q_j)}{q_1 q_j} + \frac{\gcd(q_j, q_{k+1})}{q_j q_{k+1}} \;\ge\; \frac{\min(\gcd(q_1, q_j), \gcd(q_j, q_{k+1}))}{q_j}\left(\frac{1}{q_1} + \frac{1}{q_{k+1}}\right).$$
Dividing both sides by $\frac{1}{q_1} + \frac{1}{q_{k+1}} > 0$ yields (2).
(3) Every covering center except at most the two extreme centers $c_1, c_{k+1}$ is interior and thus satisfies $q_j \ge \frac{1}{\delta}$ by (2). $\square$

---

## 3. Theorem 2: Higher-Order Stripped Dilation ($\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}$) & All-$n$ Exactness Corollaries

### Theorem 2 (Exact Stripped Higher-Order Sieve & Bounded-Max-Speed Exactness)
For every integer $d \ge 0$, every finite $V \subset \mathbb{Z}_{>0}$, and every $\delta_0 \in (0, \frac{1}{2})$, define
$$\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}(V;\; \delta_0) \;:=\; 1 - \left.\frac{d}{ds}\right|_{s=1^+}\!\left(\frac{\mathbb{E}[\psi_{2d+2}(M_{s\delta_0})]}{s}\right), \qquad \psi_{2d+2}(a) := \sum_{m=2}^{2d+2} (-1)^m \binom{a}{m}.$$
1. **Universal Soundness:**
   $$\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}(V;\; \delta_0) \;=\; \big(g_V(\delta_0) - \delta_0 g_V'(\delta_0^+)\big) - \sum_{k = 2d+2}^{\max M - 1} \binom{k - 2}{2d} S_k^{\mathrm{strip}}(V; \delta_0) \;\le\; g_V(\delta_0) - \delta_0 g_V'(\delta_0^+),$$
   where $S_k^{\mathrm{strip}}(V; \delta_0) := \left.\frac{d}{ds}\right|_{s=1^+}\left(\frac{1}{s}\mathbb{E}[(M_{s\delta_0} - k)_+]\right) \ge 0$. In particular, $\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}(V; \delta_0) > 0 \implies g_V(\delta_0) > 0 \implies \mathrm{ML}(V) > \delta_0$.
2. **Exactness on $\max(V) < \frac{1}{\delta_0}$ (e.g., Wills $\{1..n\}$ at $\delta_0 = \frac{1}{n+1}$):** By Theorem 1(3), $M_{s\delta_0}(t) \le 2$ for all $s \in [1, 1+\varepsilon)$, so $S_k^{\mathrm{strip}} = 0$ for all $k \ge 2$ and **even degree-2 $\mathcal{D}_2'^{\,\mathrm{strip}}(V; \delta_0) = g_V(\delta_0) - \delta_0 g_V'(\delta_0^+)$ is 100% exact**.
3. **5-Line All-$n$ Exactness on ALL $n$-Subsets of $\{1, \dots, n+1\}$ (All Almost-Wills Sets):** For $V \subset \{1, \dots, n+1\}$ ($n \ge 3$) at $\delta_0 = \frac{1}{n+1}$ and $s \in [1, \frac{n+1}{n})$, the only denominator with $q \ge \frac{1}{s\delta_0}$ is $q = n+1$. Since distinct centers of $q = n+1$ have distance $\ge \frac{1}{n+1}$ while their radii sum to $\frac{2 s}{(n+1)^2} < \frac{1}{n+1}$ (for $n \ge 3$), at most **one** center with $q = n+1$ covers any point $t$. By Theorem 1(3), $M_{s\delta_0}(t) \le 3$ everywhere, hence $S_k^{\mathrm{strip}} = 0$ for all $k \ge 4$, and **$\mathcal{D}_4'^{\,\mathrm{strip}}(V; \frac{1}{n+1}) = g_V(\frac{1}{n+1}) - \frac{1}{n+1} g_V'(\frac{1}{n+1}^+)$ is 100% exact for all $n \ge 3$**!
4. **Disjoint-Layer Rational Boxes:** For $V = A \cup p A$ with $A \subset \{1..k\}$, $p > 2k$, and $\delta_0 \le \frac{1}{2k}$, every pair inside $A$ and every pair inside $p A$ has reduced sum $< \frac{1}{\delta_0}$ (hence is disjoint), while every center of $p A$ with $p \nmid q$ is stripped by $A$. Thus at most one interval from $A$ and one from $p A$ can meet at any $t$, forcing $M_\delta(t) \le 2$ and making **$\mathcal{D}_2'^{\,\mathrm{strip}}$ 100% exact**.

**Proof.** (1) Identical to PR #41 Theorem 1, replacing $N_{s\delta_0}$ by the fixed-center proportionally dilating stripped family $M_{s\delta_0}$ (which satisfies $\mathbf{1}_{M_\delta = 0} = \mathbf{1}_{N_\delta = 0}$ and PR #43's Master Convex Contraction Theorem for every $(M - k)_+$). Parts (2)–(4) follow immediately from Theorem 1(3) and Lemma 1.1 of PR #41 (since $M \le 2d+2$ implies $S_k^{\mathrm{strip}} = 0$ for all $k \ge 2d+2$). $\square$

---

## 4. Theorems 3 & 4: Exact Rational Verification, Slow–Fast / Divisor Conquests, & Honest Scope Boundary (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_farey_stripped_multiplicity_and_higher_order_dilation_lrc.py` pass under `-W error` with zero floating-point trust (using provably collision-free exact $\varepsilon = \frac{1}{10\,m_{\max}^2\,\mathrm{den}(\delta_0)}$, cross-checked against $\varepsilon / 2$):

- **Check 1 (Theorem 1):** Global ceiling $M_\delta(t) \le 2 + \#\{q \ge 1/\delta \ni t\}$ and triple GCD-Farey law verified on every active sub-interval across 6 diverse families, plus exact $\varepsilon$ vs. $\varepsilon/2$ invariance.
- **Check 2 (Theorem 2):** `Wills {1..n}` (`n = 3..12`) and 3 disjoint-layer boxes `{1..k} U p*{1..k}` (`k = 4, 5, 6`) all achieve `max M <= 2` and 100% exact $\mathcal{D}_2'^{\,\mathrm{strip}}$; all 78 tested Almost-Wills sets (`n = 3..11` exhaustive + `n = 15, 20`) and **204/204** exhaustive subsets of $\binom{9}{6} \cup \binom{10}{7}$ achieve 100% exact $\mathcal{D}_4'^{\,\mathrm{strip}}$.
- **Check 3 (Theorem 3a — Divisor-Set Multiplicity Collapse):** Across `Div(60), Div(120), Div(240), Div(360), Div(720), Div(840), Div(1260)` (`n = 12..36` at full LRC $\delta_0 = \frac{1}{n+1}$), raw multiplicity $N = 12..36$ collapses to **`max M <= 3`** (`max M == 2` up to `Div(720)` at $\delta_0$), making $\mathcal{D}_4'^{\,\mathrm{strip}}$ **100% exact** on all `7/7` sets — even on `Div(720)` and `Div(1260)` where raw $\mathcal{D}_6'$ fails (`-1.9528`, `-2.3841`).
- **Check 4 (Theorem 3b — Slow–Fast Wall Conquests at Full LRC):**
  - `{1..6} U {101..106}`: raw $\mathcal{D}_4' = -2.6674, \mathcal{D}_6' = -2.3568$ $\longrightarrow$ **$\mathcal{D}_4'^{\,\mathrm{strip}} = +0.1315, \mathcal{D}_6'^{\,\mathrm{strip}} = +0.2206, \mathcal{D}_8'^{\,\mathrm{strip}} = +0.2262$ (EXACT!)**
  - `{1..7} U {101..107}`: raw $\mathcal{D}_4' = -4.4092, \mathcal{D}_6' = -16.1758$ $\longrightarrow$ **$\mathcal{D}_4'^{\,\mathrm{strip}} = +0.0812, \mathcal{D}_6'^{\,\mathrm{strip}} = +0.1900, \mathcal{D}_8'^{\,\mathrm{strip}} = +0.2122$ (EXACT!)**
  - `{1..8} U {101..108}`: raw $\mathcal{D}_4' = -4.2634, \mathcal{D}_6' = -10.3967$ $\longrightarrow$ **$\mathcal{D}_6'^{\,\mathrm{strip}} = +0.1569, \mathcal{D}_8'^{\,\mathrm{strip}} = +0.2161$!**
  - `{1..6} U {201..206}` and `3-Cluster {1..4} U {31..34} U {211..214}`: both conquered at $\mathcal{D}_4'^{\,\mathrm{strip}} > 0$.
- **Check 5 (Theorem 3c):** `First 12/20 primes`, `Primes {101..173}`, `Shifted {50..69}`, `PR47 Raw CE n=12`, and `60/60` exact random + slow-fast trials (`n = 6, 8, 10`) all strictly positive at full LRC $\delta_0 = \frac{1}{n+1}$.
- **Check 6 (Theorem 4 — Honest Scope Boundary):** Imbalanced fast cluster `{1..5} U {101..115}` (`n = 20`) reaches `max M = 12` at full LRC $\delta_0 = \frac{1}{21}$ where $\mathcal{D}_4'^{\,\mathrm{strip}}, \mathcal{D}_6'^{\,\mathrm{strip}}, \mathcal{D}_8'^{\,\mathrm{strip}}$ turn negative (`-1.1745, -2.1042, -0.8474`), recovering cleanly at $\alpha = 1.50$ ($\mathcal{D}_8'^{\,\mathrm{strip}} = +0.3430$) and $\alpha = 1.20$ ($\mathcal{D}_4'^{\,\mathrm{strip}} = +0.3928, \mathcal{D}_6'^{\,\mathrm{strip}} = +0.5750, \mathcal{D}_8'^{\,\mathrm{strip}} = +0.6429$ exact).

---

## 5. Next Frontier: Stripped Higher-Order Sieves + Local Box Peeling

Theorem 1 and Check 6 pinpoint the **exact** remaining obstruction to $\mathcal{D}_6'^{\,\mathrm{strip}}$ at full LRC: a dense cluster of high-denominator ($q \ge \frac{1}{\delta_0}$) fast speeds piling up inside a single slow interval (like $B(1; \frac{1}{21})$ on `{1..5} U {101..115}`). Combining $\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}$ with **PR #42's local box-peeling** (restricting $M_\delta$ to the complement of the few widest slow intervals, where the fast cluster can no longer stack on top of $B(1; \delta_0)$) — or averaging $\mathcal{D}_4'^{\,\mathrm{strip}}$ over $\delta \in [\delta_0, \Lambda\delta_0]$ — is the natural next strike.
