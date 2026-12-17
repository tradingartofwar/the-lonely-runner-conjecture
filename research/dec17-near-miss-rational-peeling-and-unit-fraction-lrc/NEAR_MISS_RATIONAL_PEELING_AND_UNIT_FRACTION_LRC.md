# Near-Miss Golden-Window Rational-Atom Peeling, Same-Sign Multi-Collider Escape, Complete Pure-$[2, 2n+1]$ Closure for $\{1, \dots, 2n\}$ ($n = 2..10$), and Distinct Unit-Fraction Sharpening

## 1. Question, Claim Status, and Conventions

- **Question:** PR #72's modular-interval peeling operated around sub-critical denominators $q \in \{2, \dots, n+1\}$ (requiring a scale gap between multiples and non-multiples of $q$), leaving interleaved speed sets open, while PR #71 needed moduli up to $3n+3$ for composite $2n+1$ subsets of $\{1, \dots, 2n\}$. Can we:
  1. Extend rational-atom interval peeling into the **Golden Window** $q \in [n+2, 2n+1]$ — turning **near-miss atoms** $a/q$ (where a small same-sign collider set $C_+(a)$ satisfies $v a \equiv +1 \pmod q$) into exact lonely times via a single rational shift $t_* = \frac{a}{q} + \varepsilon_{\mathrm{esc}}$, and generalizing to arbitrary mixed-sign multi-collider measure peeling around $a/q$?
  2. Close **100%** of all `250,950` $n$-subsets of $\{1, \dots, 2n\}$ ($n = 2..10$) **purely inside $[2, 2n+1]$** (never even needing $q = 2n+2$), close `Almost-Wills` ($n = 3..50$) inside $[n+2, 2n+1]$, and certify interleaved/scattered low-height speed sets where scale-gap peeling fails?
  3. Tighten PR #72's harmonic-sum peeling bound using the **distinctness of unit fractions** $\sum_{r \in R_q} \frac{1}{r} \le \frac{1}{q}(H_{m_1 + s - 1} - H_{m_1 - 1})$?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Theorem 1 (Golden-Window Universal Safe Clearance, Same-Sign Multi-Collider Escape, $q = n+2$ Corollary, & General Multi-Collider Peeling):** `HYPOTHESIS` (exact elementary proofs below, awaiting independent review) + `REPRODUCED` (Check 1).
  - **Theorem 2 (Complete Pure-$[2, 2n+1]$ Closure of All `250,950` Subsets of $\{1, \dots, 2n\}$ for $n = 2..10$ + Near-Miss Closure of `Almost-Wills` $n = 3..50$ & 6 Interleaved Sets):** `REPRODUCED` (Checks 2–3, pure `int`/`Fraction`).
  - **Theorem 3 (Distinct Unit-Fraction Harmonic Sharpening of Modular-Interval Peeling):** `HYPOTHESIS` + `REPRODUCED` (Checks 4–5).
  - **Honest Boundaries (Opposite-Sign 2-Collider Trap, Small-Collider vs. Huge-$M_S$ Barrier, Zero-Slack Tight Wills $g = 0$ Equality):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$.

---

## 2. Theorem 1: Golden-Window Safe Clearance, Same-Sign Multi-Collider Escape, & Multi-Collider Peeling (`HYPOTHESIS` + `REPRODUCED`)

Let $V \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set, let $q \in [n + 2, 2n + 1]$, and let $a \in (\mathbb{Z}/q\mathbb{Z})^\times$. Partition $V$ at $t_0 = a/q$ into:
- Exact-zero colliders $C_0(a) := \{v \in V : q \mid v\}$,
- Positive/negative near-miss colliders $C_+(a) := \{v \in V : v a \equiv +1 \pmod q\}$ and $C_-(a) := \{v \in V : v a \equiv -1 \pmod q\}$,
- The safe set $S(a) := V \setminus (C_0(a) \cup C_+(a) \cup C_-(a))$, with $M_S(a) := \max S(a)$.

### Theorem 1 (Universal Golden-Window Clearance & Multi-Collider Escape)
1. **Universal Strictly Positive Clearance:** Every $v \in S(a)$ satisfies $\frac{2}{q} \le \{v a / q\} \le 1 - \frac{2}{q}$, so the exact right and left clearance radii of $S(a)$ around $a/q$ satisfy
   $$\varepsilon^+\!\left(\frac{a}{q}\right) := \min_{v \in S(a)} \frac{1 - \delta_0 - \{v a / q\}}{v} \ge \frac{2n + 2 - q}{q(n + 1)\,M_S(a)} > 0, \qquad \varepsilon^-\!\left(\frac{a}{q}\right) := \min_{v \in S(a)} \frac{\{v a / q\} - \delta_0}{v} \ge \frac{2n + 2 - q}{q(n + 1)\,M_S(a)} > 0.$$
2. **Same-Sign Multi-Collider Escape:** Suppose $C_0(a) = C_-(a) = \emptyset$ and $C_+(a) \neq \emptyset$ (in particular, **every** 1-collider atom $N_{q, b} = 1$ with $a \equiv v_*^{-1} \pmod q$). Setting $\varepsilon_{\mathrm{esc}} := \frac{q - (n + 1)}{q(n + 1)\min C_+(a)}$, the single shifted rational time $t_* := \frac{a}{q} + \varepsilon_{\mathrm{esc}}$ satisfies $\min_{v \in V} \|v t_*\| \ge \frac{1}{n+1}$ whenever
   $$\varepsilon_{\mathrm{esc}} \le \min\!\left(\varepsilon^+\!\left(\frac{a}{q}\right),\; \frac{1 - \delta_0 - \frac{1}{q}}{\max C_+(a)}\right),$$
   which holds unconditionally whenever $\min C_+(a) \ge \frac{q - (n + 1)}{2n + 2 - q} M_S(a)$ and $\frac{\max C_+(a)}{\min C_+(a)} \le \frac{q n - (n + 1)}{q - (n + 1)}$.
3. **Sharp $q = n + 2$ Corollary:** At $q = n + 2$, $q - (n+1) = 1$ and $2n + 2 - q = n$, so **any** single collider $v_* \ge \frac{M_S(a)}{n}$ immediately certifies full LRC at $t_* = \frac{a}{n+2} + \frac{1}{(n+1)(n+2)v_*}$.
4. **General Mixed-Sign Multi-Collider Measure Peeling:** Even when $C(a) := C_0(a) \cup C_+(a) \cup C_-(a)$ has mixed signs and/or multiples of $q$, $S(a)$ is lonely on the entire interval $I_q(a) := [\frac{a}{q} - \varepsilon^-(a/q), \, \frac{a}{q} + \varepsilon^+(a/q)]$, and applying PR #71 Lemma 3A / PR #72 Theorem 1 yields positive lonely measure inside $I_q(a)$ whenever
   $$\frac{2 |C(a)|}{n + 1} + \frac{2(n - 1)}{|I_q(a)|(n + 1)^2} \sum_{r \in C(a)} \frac{1}{r} < 1.$$

*Proof.* Since $q \le 2n + 1 < 2(n+1)$, we have $\frac{2}{q} > \frac{1}{n+1} = \delta_0$; every $v \in S(a)$ has $(v a \bmod q) \in \{2, \dots, q - 2\}$, giving $\frac{2}{q} \le \{v a / q\} \le 1 - \frac{2}{q}$ and hence $\varepsilon^{\pm}(a/q) \ge \frac{2/q - 1/(n+1)}{M_S(a)} = \frac{2n+2-q}{q(n+1)M_S(a)} > 0$. Under $C_0 = C_- = \emptyset$, every $v \in C_+(a)$ starts at $\{v a / q\} = \frac{1}{q}$ and moves to $\frac{1}{q} + v \varepsilon_{\mathrm{esc}} \ge \frac{1}{q} + \frac{q - (n+1)}{q(n+1)} = \frac{1}{n+1}$ while remaining $\le \frac{1}{q} + (\max C_+(a))\varepsilon_{\mathrm{esc}} \le 1 - \delta_0$; meanwhile every $v \in S(a)$ stays in $[\delta_0, 1 - \delta_0]$ since $\varepsilon_{\mathrm{esc}} \le \varepsilon^+(a/q)$. Part (3) substitutes $q = n + 2$, and Part (4) sums Lemma 3A over $r \in C(a)$ on $I_q(a)$. $\square$

---

## 3. Theorem 2: Complete Pure-$[2, 2n+1]$ Closure for $\{1, \dots, 2n\}$ ($n = 2..10$) & Interleaved Closures (`REPRODUCED`)

- **Check 2 (Complete Pure-$[2, 2n+1]$ Closure — Zero Need for $q = 2n + 2$!):** Combining sub-critical $[2, n+1]$, pure Golden Window $[n+2, 2n+1]$, and 1-step Near-Miss Golden-Window Shifting **strictly inside $[n+2, 2n+1]$** certifies **ALL `250,950 / 250,950` (`100.00%`)** $n$-subsets of $\{1, \dots, 2n\}$ across $n = 2..10$ — including closing **all 28/28** pure-$[2, 15]$ defeaters at $n = 7$ and **all 244/244** pure-$[2, 21]$ defeaters at $n = 10$!
- **Check 3 (`Almost-Wills` & Interleaved Benchmarks):**
  - Certifies **48/48** `Almost-Wills {1..n-1, n+1}` ($n = 3..50$, every one of which defeats 100% of pure discrete atoms in $[n+1, 2n+1]$) purely via Near-Miss Shifting inside $[n+2, 2n+1]$.
  - Certifies **6/6** interleaved / scattered low-height speed sets (including PR #71 Check 6C's failure `{1..25, 31..35}` at $q = 36 \to t_* = 187/217$, `AP {10..39}` at $q = 40 \to t_* = 373/1147$, and `2D-GAP 5x6 + 31` at $q = 35 \to t_* = 63/2201$).

---

## 4. Theorem 3: Distinct Unit-Fraction Harmonic Sharpening of Modular-Interval Peeling (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 3 (Logarithmic Distinct Unit-Fraction Ceiling)
Let $R_q = \{q m_1 < q m_2 < \dots < q m_s\} \subset \mathbb{Z}_{>0}$ be any set of $s \ge 1$ distinct multiples of $q$ with minimum multiple $q m_1 = \min R_q$. Then $m_i \ge m_1 + i - 1$ for every $1 \le i \le s$, and hence
$$\sum_{r \in R_q} \frac{1}{r} \le \frac{1}{q}\sum_{j = m_1}^{m_1 + s - 1} \frac{1}{j} = \frac{H_{m_1 + s - 1} - H_{m_1 - 1}}{q} < \frac{1}{q}\ln\!\left(\frac{m_1 + s - \frac{1}{2}}{m_1 - \frac{1}{2}}\right),$$
strictly sharpening the linear bound $\frac{s}{q m_1}$ in PR #72 Theorem 3A (and yielding a strictly weaker scale-gap requirement between $V_{\mathrm{non}}$ and $R_q$ whenever $s \ge 2$).

*Proof.* Since $m_1 < m_2 < \dots < m_s$ are distinct positive integers, $m_i \ge m_1 + i - 1$, giving the exact rational harmonic sum inequality; by strict convexity of $x \mapsto 1/x$ on $(0, \infty)$, $\frac{1}{j} < \int_{j - 1/2}^{j + 1/2} \frac{dx}{x}$ for every $j \ge 1$, and summing from $j = m_1$ to $m_1 + s - 1$ telescopes to $\ln(\frac{m_1 + s - 1/2}{m_1 - 1/2})$. $\square$

Check 4–5 (`REPRODUCED`) certifies 3 explicit speed sets where the naive linear bound exceeds $1$ (`1.0205`, `1.0242`, `1.0333`) while the distinct unit-fraction bound certifies full LRC strictly $< 1$ (`0.9792`, `0.9885`, `0.9627`) with explicit pure-`Fraction` witnesses (`28619/57828`, `2155/4343`, `1862/5673`).

---

## 5. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 explicitly preserves three sharp boundaries:
1. **Opposite-Sign 2-Collider Trap (Check 6A):** On `Almost-Wills n = 11` at $t_0 = 1/13$, $C_+(1) = \{1\}$ and $C_-(1) = \{12\}$ occur simultaneously, blocking both right and left shifts at $1/13$ (proving why $C_-(a) = \emptyset$ is structurally essential in Theorem 1(2)).
2. **Small-Collider vs. Huge-$M_S$ Boundary (Check 6B):** When a single collider $v_* = 1$ faces $M_S \approx 10^4$ at $q = n + 2$, $\varepsilon_{\mathrm{esc}} = 7.58 \times 10^{-3} > \varepsilon^+(a/q) = 7.58 \times 10^{-6}$, so 1-step shift fails at that atom.
3. **Zero-Slack Tight Wills Boundary (Check 6C):** On Tight `Wills {1..15}` ($g = 0$), Near-Miss Shifting at $q = 17, a = 1$ hits **exact zero-slack equality** $\varepsilon_{\mathrm{esc}} = \varepsilon_{\mathrm{cap}} = \frac{1}{16 \cdot 17}$, landing right on the isolated lonely time $t_* = \frac{1}{17} + \frac{1}{16 \cdot 17} = \frac{1}{16}$ (zero open-interval width!).
4. **Open Question:** Determining whether pure $[2, 2n+1]$ + 1-step Near-Miss Golden-Window Shifting closes **all** $n$-subsets of $\{1, \dots, 2n\}$ for every $n \ge 1$ (beyond our exhaustive $n = 2..10$ proof) — and extending near-miss peeling to arbitrary high-height speed sets where opposite-sign colliders appear across most Golden-Window moduli — remains open.

---

## 6. Related Literature & Reproducibility

- **LRC & Bounded-Height / Modular Methods:** Wills (1967), Betke–Wills (1972), Cusick (1973), Bienia et al. (1998), Bohman–Holzman–Kleitman (2001), Tao (2018), Bohman–Peng (2022), Pomerance (2023), Malikiosis–Santos–Schymura (2025), `arXiv:2612.20846v1` (Dec 13, 2026), Dumitru–Nacu `2612.01658v1` (Dec 15–16, 2026).
- **Reproducible command (`3.33s`, 6/6 checks, 100% pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec17-near-miss-rational-peeling-and-unit-fraction-lrc/check_near_miss_rational_peeling_and_unit_fraction_lrc.py
  ```
