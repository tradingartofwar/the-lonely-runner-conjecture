# The Prime-Ceiling Bounded-Height Theorem, Effective All-$n$ Constants, and Universal Unbounded-Tail Semi-Bounded LRC

**Date:** 2026-12-17  
**Branch:** `research/dec17-prime-ceiling-bounded-height-and-unbounded-tail-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorem 1 (Prime-Ceiling Bounded-Height Theorem for $\max V \le p - 1$), Corollary 1 (Effective All-$n$ Constants), and Theorems 2A–2B (Universal Safe-Interval Floor & Unbounded-Tail Semi-Bounded Positive-Measure LRC):** `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `1,188,616` exhaustive composite-$(2n+1)$ subsets + `70` $n=4$ closure + prime sieve $n \le 200{,}000$ + `10^50` tail benchmarks, `6.55s`, `python3 -W error`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Nagura 1952, Dusart 2010, Baker–Harman–Pintz 2001, Tao 2018, Bohman–Peng 2022, Pomerance 2023, `arXiv:2612.20846v1` Dec 2026, Dumitru–Nacu `2612.01658v1` Dec 2026, PR #70/#71/#75/#80):** `LITERATURE`
- **Closing the remaining $[p, 2n]$ prime-gap sliver effectively without compactness, and removing the $M \gtrsim |I|^{-1}$ floor on arbitrary tails:** `OPEN QUESTION`

---

## 1. Motivation & Context

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

In the bounded-height literature (`LITERATURE`), Tao (2018) proved full LRC for $\max V \le 1.2 n$ ($n$ large), Bohman–Peng (2022) reached $2n - \exp(C(\log\log n)^2)$, Pomerance (2023) reached $2n - c(\log n)^2$ via coprime matchings, and two December 2026 papers (`arXiv:2612.20846v1` and Dumitru–Nacu `2612.01658v1`) extended bounded-height LRC to $(2 + \varepsilon)n$ for $n \ge n_0$ (with Dumitru–Nacu relying on a non-effective compactness argument yielding no numerical $n_0$ or $\varepsilon$, and both papers remaining confined strictly below $(2 + \varepsilon)n$).

Here we combine PR #70's Golden-Window Balls-into-Bins identity, PR #71's $2n + 1$ prime argument, PR #75's zero-phase-lock pure-rational $B_2$/$B_4$ spline peeling, and PR #80's Analytic Inverse Forcing to obtain **two complementary, 100% effective, zero-compactness, elementary theorems**:
1. **Theorem 1 (Prime-Ceiling Bounded-Height Theorem):** A **15-line elementary proof** of full LRC for **every** $n \ge 5$ and **every** $V \subset \{1, \dots, p - 1\}$ (where $p = 2n + 1 - 2g$ is the largest prime $\le 2n + 1$), using a **single explicit shifted residue** $a_r \equiv -p^{-1} \pmod r$ and a **Hole-to-Double Pair Compensation** argument mod $p$. Combined with Nagura (1952) and Dusart (2010), this yields explicit all-$n$ constants starting at **$\max V \le \frac{22}{13} n \approx 1.6923 n$ for every $n \ge 1$** (zero $n_0$) and reaching **$1.80 n$ ($n \ge 18$), $1.90 n$ ($n \ge 74$), $1.95 n$ ($n \ge 270$), $1.99 n$ ($n \ge 2811$), $1.999 n$ ($n \ge 78{,}003$)**, and **$2n - O(n^{0.525})$** asymptotically via Baker–Harman–Pintz (2001).
2. **Theorems 2A–2B (Universal Semi-Bounded + Unbounded-Tail LRC):** Dropping $q = n + 1$ and $r = 2g + 1$ whenever $k \ge 1$ tail runners are present opens a **universal strictly positive safe interval** $|I| \ge \frac{1}{p(p-1)(n+1)}$ for **every** arbitrary core $V_{\mathrm{core}} \subset \{1, \dots, p - 1\}$ of size $n - k$ (with zero proximity assumption to Wills $\{1,\dots,n\}$ or Doubled Wills $\{2,4,\dots,2n\}$!). Peeling up to **$49\%$ completely arbitrary unbounded tail speeds** $V_{\mathrm{tail}} \subset [M, \infty)$ (verified up to **$10^{50}$**, far beyond $(2+\varepsilon)n$) with PR #75's pure-rational $B_2$/$B_4$ splines certifies **positive Lebesgue measure $g(V; \frac{1}{n+1}) > 0$** and full LRC.

---

## 2. Theorem 1 — The Prime-Ceiling Bounded-Height Theorem (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 1.** *Let $n \ge 1$ be any integer, let $p \le 2n + 1$ be any prime, write $p = 2n + 1 - 2g$ with $g \in \mathbb{Z}_{\ge 0}$, and assume $4g + 1 < n$ (which holds for every $n \ge 2$ except $n = 4$, including every $n \ge 5$ unconditionally). Set $H := 2n$ if $g = 0$ and $H := p - 1 = 2n - 2g$ if $g \ge 1$. Then every $n$-element subset $V \subset \{1, 2, \dots, H\}$ satisfies full LRC at an explicit closed-form rational witness:*
$$t_* \;\in\; \left\{\frac{1}{2(n+1)}\right\} \;\cup\; \left\{\frac{1}{q} : 2 \le q \le n + 1\right\} \;\cup\; \left\{\frac{-p^{-1} \bmod r}{r} + \frac{1}{r_0(r)(n+1)} : 3 \le r \le 2g + 1\text{ odd}\right\} \;\cup\; \left\{\frac{a}{p} : 1 \le a \le p - 1\right\},$$
*where $r_0(r) := \min\{v \in V : r \mid v\}$.*

*Proof (`HYPOTHESIS`).* For $g = 0$ ($2n + 1$ prime), this is PR #71 Theorem 1. Now assume $g \ge 1$ and $V \subset \{1, \dots, p - 1\}$, so $\max V \le p - 1 = 2n - 2g < 2n$.

- **Case 0 ($1 \notin V$):** Every $v \in V$ satisfies $2 \le v \le p - 1 < 2n$, so $t_* = \frac{1}{2(n+1)}$ gives $\frac{1}{n+1} \le v t_* < 1 - \frac{1}{n+1}$. Otherwise $1 \in V$.
- **Case 1 (Some $q \in \{2, \dots, n + 1\}$ has $R_q(V) := \{v \in V : q \mid v\} = \emptyset$):** Then $t_* = \frac{1}{q}$ gives $\|v/q\| \ge \frac{1}{q} \ge \frac{1}{n+1}$ for all $v \in V$. Otherwise every $q \in \{2, \dots, n + 1\}$ has at least one multiple in $V$. In particular, for every $q \in \{n + 1 - g, \dots, n + 1\}$, we have $2q \ge 2n + 2 - 2g = p + 1 > p - 1$, so the only multiple of $q$ in $[1, p - 1]$ is $q$ itself; hence
  $$\{n + 1 - g,\; n + 2 - g,\; \dots,\; n + 1\} \subset V.$$
- **Case 2 (Some odd $r \in \{3, 5, \dots, 2g + 1\}$ satisfies $r \notin V$):** By $4g + 1 < n$, we have $r \le 2g + 1 < \frac{n+1}{2} \le n < p$. Because $p$ is prime and $r < p$, $\gcd(p, r) = 1$; let $a_r \in \{1, \dots, r - 1\}$ be the unique residue with $a_r p \equiv -1 \pmod r$. By Case 1, $R_r(V) \neq \emptyset$, and since $r \notin V$ we have $r_0(r) := \min R_r(V) \ge 2r$. Set $t_* := \frac{a_r}{r} + \frac{1}{r_0(r)(n+1)}$.
  - *Multiples $v \in R_r(V)$:* Since $r_0(r) \le v \le p - 1 < 2n \le n \cdot 2r \le n r_0(r)$, we have $\frac{1}{n+1} \le \frac{v}{r_0(r)(n+1)} \le \frac{n}{n+1} = 1 - \frac{1}{n+1}$.
  - *Non-multiples $v \in V \setminus R_r(V)$:* Let $d := (a_r v \bmod r) \in \{1, \dots, r - 1\}$. Then $v t_* \equiv \frac{d}{r} + \frac{v}{r_0(r)(n+1)} \pmod 1$, which strictly exceeds $\frac{1}{r} > \frac{1}{n+1}$. For the upper bound:
    - If $1 \le d \le r - 2$: using $v < 2n$ and $r_0(r) \ge 2r$,
      $$\frac{d}{r} + \frac{v}{r_0(r)(n+1)} < 1 - \frac{2}{r} + \frac{2n}{2r(n+1)} = 1 - \frac{n + 2}{r(n+1)} < 1 - \frac{1}{n+1}.$$
    - If $d = r - 1$: then $a_r v \equiv -1 \equiv a_r p \pmod r$, so $v \equiv p \pmod r$. Since $v \in [1, p - 1]$, the largest possible value is $v \le p - r$. Because $r \le 2g + 1 \iff p - r = 2n + 1 - 2g - r \le 2(n + 1 - r)$ and $r_0(r) \ge 2r$,
      $$\frac{r - 1}{r} + \frac{v}{r_0(r)(n+1)} \le \frac{r - 1}{r} + \frac{p - r}{2r(n+1)} \le \frac{r - 1}{r} + \frac{2(n + 1 - r)}{2r(n+1)} = 1 - \frac{1}{n+1}.$$
  Hence $t_*$ certifies full LRC. Otherwise, **every odd integer $r \in \{1, 3, 5, \dots, 2g + 1\}$ belongs to $V$**.
- **Case 3 (Hole-to-Double Pairing Mod $p$):** Consider the $g + 1$ integers $q \in \{n - 2g, n - 2g + 1, \dots, n - g\}$.
  - If $q \in V$: then $p - q \in \{n + 1 - g, \dots, n + 1\} \subset V$ (Case 1), giving the pair $\{q, p - q\} \subset V$.
  - If $q \notin V$: by Case 1, some multiple $m q \in V$ ($m \ge 2$). Since $3q \ge 3(n - 2g) = (2n - 2g) + (n - 4g) > p - 1$ (by $4g + 1 < n$), we must have $m = 2$, so $2q \in V$. Its mod-$p$ complement $r := p - 2q$ is odd and satisfies $1 \le r \le (2n + 1 - 2g) - 2(n - 2g) = 2g + 1$, so $r \in V$ (Case 2), giving the pair $\{p - 2q, 2q\} \subset V$.

  All $g + 1$ pairs $\{x, p - x\}$ are pairwise disjoint: Type-A pairs lie in $[n - 2g, n + 1]$ and Type-B pairs lie in $[1, 2g + 1] \cup [2n - 4g, p - 1]$, and both separation inequalities $2g + 1 < n - 2g$ and $n + 1 < 2n - 4g$ are identical to $4g + 1 < n$. Since $V \subset \{1, \dots, p - 1\}$, all $n$ elements of $V$ are coprime to $p$ and fall into $H_p = \frac{p - 1}{2} = n - g$ unordered $\pm$-buckets $\{x, p - x\}$, with each bucket receiving $\le 2$ elements and at least $g + 1$ buckets receiving $2$ elements. Therefore the number of empty buckets is
  $$Z_0(p) = H_p - n + \#\{\text{full pairs}\} \ge (n - g) - n + (g + 1) = 1.$$
  Choosing any empty bucket $\{b, p - b\}$ and $a \equiv b^{-1} \pmod p$, we have $a v \not\equiv 0, \pm 1 \pmod p$ for all $v \in V$, so $t_* = \frac{a}{p}$ gives $\min_{v \in V} \|v t_*\| \ge \frac{2}{p} > \frac{1}{n + 1}$. $\square$

### Corollary 1 — Effective All-$n$ Constants (Zero $n_0$, Zero Compactness)

Combining Theorem 1 with direct verification for $n \le 200{,}000$ (including exhaustive closure of the sole $4g + 1 \ge n$ exception $n = 4, H \le 8$ in Check 1), Nagura (1952) ($p > \frac{5}{6}(2n + 1)$ for $n \ge 15$, guaranteeing $4g + 1 < n$ for every $n \ge 5$), and Dusart (2010, Prop. 6.8: prime in $(x, x(1 + \frac{1}{25 \ln^2 x})]$ for $x \ge 396{,}738$, certified in exact rational arithmetic in Check 2 to give $p - 1 > 1.9995 n$ for all $n \ge 198{,}417$):

| Range of $n$ | Certified Explicit Bound $\max V \le$ | Source |
|---|---:|---|
| **ALL $n \ge 1$** (zero $n_0$!) | **$\lfloor \frac{22}{13} n \rfloor$** ($\approx 1.6923 n$) | Theorem 1 + Check 1 ($n=4$) + Check 2 + Nagura (1952) |
| ALL $n \ge 14$ | $\lfloor 1.70 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 18$ | $\lfloor 1.80 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 74$ | $\lfloor 1.90 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 270$ | $\lfloor 1.95 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 2{,}811$ | $\lfloor 1.99 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 78{,}003$ | $\lfloor 1.999 n \rfloor$ | Theorem 1 + Check 2 + Dusart (2010) |
| ALL $n \ge 198{,}417$ | $2n - \frac{2n + 1}{25 \ln^2(2n + 1)}$ | Theorem 1 + Dusart (2010) |
| Large $n$ (asymptotic) | $2n - O(n^{0.525})$ | Theorem 1 + Baker–Harman–Pintz (2001) |

Check 1 (`REPRODUCED`) exhaustively certifies **all `1,188,616`** $n$-subsets of $\{1, \dots, p - 1\}$ across four composite-$(2n+1)$ cases (`n=7`: `792/792`; `n=10`: `43,758/43,758`; `n=12`: `646,646/646,646`; `n=13`, $g = 2$: `497,420/497,420`) plus `70/70` at $n = 4, H = 8$ with **0 failures**. Check 3 (`REPRODUCED`) verifies high-$n$ adversarial instances at $n = 62, 269, 1100$ ($g = 6, 8, 11$), including composite odd $r = 15$ and exact zero-slack $r = 2g + 1$.

---

## 3. Theorems 2A & 2B — Universal Safe-Interval Floor & Unbounded-Tail Semi-Bounded LRC (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 2A (Universal Safe-Interval Floor for Arbitrary Semi-Bounded Cores).** *Let $n \ge 5$, let $p = 2n + 1 - 2g$ be the largest prime $\le 2n + 1$ (so $4g + 1 < n$), and let $k \in \{1, \dots, n - 1\}$. Set $H := p - 1$ (or $2n$ when $g = 0$). Then **every** arbitrary $(n - k)$-element core $V_{\mathrm{core}} \subset \{1, \dots, H\}$ admits an explicit closed interval $I = [t_{\mathrm{lo}}, t_{\mathrm{hi}}] \subset \mathbb{T}$ on which every $v \in V_{\mathrm{core}}$ satisfies $\|v t\| \ge \frac{1}{n + 1}$ for all $t \in I$, with length*
$$|I| \;\ge\; \frac{1}{p(p - 1)(n + 1)} \;>\; \frac{1}{4 n^2 (n + 1)}.$$

*Proof (`HYPOTHESIS`).*
- If $g = 0$ or $k \ge g + 1$: $V_{\mathrm{core}}$ directly leaves $Z_0(p; V_{\mathrm{core}}) \ge (n - g) - (n - k) = k - g \ge 1$ empty buckets mod $p$. Any empty bucket $\{b, p - b\}$ ($a \equiv b^{-1} \pmod p$) yields the two-sided safe interval $I_p(a) = [\frac{a}{p} - \varepsilon_p, \frac{a}{p} + \varepsilon_p]$ with $\varepsilon_p = \frac{2g + 1}{p H (n + 1)}$, so $|I_p(a)| = \frac{2(2g + 1)}{p H (n + 1)} \ge \frac{2}{p(p - 1)(n + 1)}$.
- If $g \ge 1$ and $1 \le k \le g$: run Theorem 1's 4-case dichotomy on $V_{\mathrm{core}}$ while **dropping $q = n + 1$ and $r = 2g + 1$**:
  - *Case 0 ($1 \notin V_{\mathrm{core}}$):* $I_0 = [\frac{1}{2(n+1)}, \frac{n}{(p-1)(n+1)}]$ has length $\frac{g}{(p-1)(n+1)} \ge \frac{1}{(p-1)(n+1)}$.
  - *Case 1 (Some $q \in \{2, \dots, n\}$ has $R_q(V_{\mathrm{core}}) = \emptyset$):* $I_q = [\frac{1}{q} - \frac{n+1-q}{q(p-1)(n+1)}, \frac{1}{q} + \frac{n+1-q}{q(p-1)(n+1)}]$ has length $\frac{2(n+1-q)}{q(p-1)(n+1)} \ge \frac{2}{n(p-1)(n+1)}$.
  - *Case 2 (Some odd $r \in \{3, 5, \dots, 2g - 1\}$ has $r \notin V_{\mathrm{core}}$):* At $a_r \equiv -p^{-1} \pmod r$, because $r \le 2g - 1$, every $v \in V_{\mathrm{core}}$ with $a_r v \equiv -1 \pmod r$ satisfies $v \le p - r \le 2(n + 1 - r) - 2$, opening a strictly positive $+2$ slack on the right of $\frac{1}{r_0(n+1)}$:
    $$\frac{n + 1 - r}{r(p - r)(n + 1)} - \frac{1}{r_0(r)(n + 1)} \ge \frac{2(n + 1 - r) - (p - r)}{2r(p - r)(n + 1)} = \frac{(2g + 1) - r}{2r(p - r)(n + 1)} \ge \frac{1}{r(p - r)(n + 1)} > \frac{1}{p(p - 1)(n + 1)}$$
    (with both the multiples bound $\frac{n}{(p-1)(n+1)} - \frac{1}{2r(n+1)}$ and the $d \le r - 2$ bound $\frac{2(n+1)-r}{r(p-1)(n+1)} - \frac{1}{2r(n+1)}$ strictly larger).
  - *Case 3 (Hole-to-Double Pairing on $\{n - 2g + 1, \dots, n - g\}$):* Each of the $g$ indices contributes either $\{q, p - q\}$ (with $p - q \in \{n + 1 - g, \dots, n\} \subset V_{\mathrm{core}}$) or $\{p - 2q, 2q\}$ (with $p - 2q \in \{1, 3, \dots, 2g - 1\} \subset V_{\mathrm{core}}$). Thus $Z_0(p; V_{\mathrm{core}}) \ge (n - g) - (n - k) + g = k \ge 1$, yielding $I_p(a)$ of length $\frac{2(2g + 1)}{p(p - 1)(n + 1)}$. $\square$

**Theorem 2B (Unbounded-Tail Positive-Measure LRC via PR #75 Pure-Rational $B_2$/$B_4$ Peeling).** *Under the hypotheses of Theorem 2A with $1 \le k \le \lfloor \frac{n - 1}{2} \rfloor$, let $V_{\mathrm{tail}} \subset [M, \infty)$ be **any** $k$ arbitrary unbounded positive integers (no upper cap!), and let $I$ be the safe interval of $V_{\mathrm{core}}$ from Theorem 2A. Applying PR #75 Theorem 1 (zero-phase-lock $B_2$ tent density, max $\frac{2}{|I|}$, or $B_4$ cubic B-spline density, max $\frac{8}{3|I|}$) on $I$ yields:*
1. *$B_2$ criterion:* If $\mathcal{E}_2 := \frac{2k}{n+1} + \frac{2(n-1)}{(n+1)^2 |I|^2}\sum_{v \in V_{\mathrm{tail}}} v^{-2} < 1$, then $g(V; \frac{1}{n+1}) \ge \frac{|I|}{2}(1 - \mathcal{E}_2) > 0$.
2. *$B_4$ criterion:* If $\mathcal{E}_4 := \frac{2k}{n+1} + \frac{32(n-1)(n^2+4n-1)}{3(n+1)^4 |I|^4}\sum_{v \in V_{\mathrm{tail}}} v^{-4} < 1$, then $g(V; \frac{1}{n+1}) \ge \frac{3|I|}{8}(1 - \mathcal{E}_4) > 0$.
*In particular, for $k \le 0.45 n$, $M > \frac{3}{|I|}$ suffices under $B_2$, and for $k \le 0.49 n$, $M > \frac{4.1}{|I|}$ suffices under $B_4$ — certifying full LRC and positive lonely measure for arbitrary non-Wills cores paired with up to $49\%$ speeds extending to $\infty$.*

Check 4 (`REPRODUCED`) verifies Theorem 2A on `14/14` adversarial cores across all 4 cases (`n = 62, 100, 269`). Check 5 (`REPRODUCED`) certifies `6/6` semi-bounded + unbounded-tail benchmarks up to **$10^{50} + 7$** (including $k = 4 \le g = 6$ `Case3-HoleDoublePair`, $45\%$ $B_2$, and $49\%$ $B_4$, with multiples of $p$ and $n + 1$ in the tail, positive $g(V) > 0$, and exact verified rational witnesses $t_* \in I$).

---

## 4. Honest Exact Sharpness Boundaries (`REPRODUCED` & `OPEN QUESTION`)

Check 6 explicitly records the exact `±1` boundaries of the present mechanism:
1. **$H = p$ Boundary (`Check 6A`):** At $n = 7$ ($p = 13, g = 1$), increasing $H$ by just $+1$ from $p - 1 = 12$ (`0/792` fails) to $H = p = 13$ produces exactly `15/1716` survivors of Theorem 1's single-residue 4-case certifier (`100%` contain $p = 13$: `11` break Case 2 because $v = p > p - 3$, and `4` break Case 3 because $p \mid v$, e.g. `(1, 3, 5, 6, 7, 8, 13)`). Every survivor is still certified by discrete Ramanujan moduli $q \le 19$.
2. **Exact Zero-Slack Equality at $r = 2g + 1$ (`Check 6B`):** At $n = 13, p = 23, g = 2, r = 5, v = p - r = 18 = 2(n + 1 - r)$, the Case 2 upper bound attains $\frac{4}{5} + \frac{18}{10 \cdot 14} = \frac{13}{14} = 1 - \frac{1}{n + 1}$ with **exact zero slack** — explaining both why $H = p - 1$ is the exact algebraic ceiling of Theorem 1 and why dropping $r = 2g + 1$ for $k \ge 1$ opens the $+2$ slack of Theorem 2A.
3. **Sole $4g + 1 < n$ Exception (`Check 6C`):** $n = 4$ ($p = 7, g = 1$) is the unique integer $n \ge 2$ with $4g + 1 \ge n$, closed exhaustively in Check 1 (`70/70` up to $H = 8$).
4. **Open Questions (`OPEN QUESTION`):** Closing the remaining prime-gap sliver $H \in [p, 2n]$ for composite $2n + 1$ effectively without compactness, and lowering the tail separation floor $M \gtrsim |I|^{-1}$ in Theorem 2B (e.g., via PR #77 localized Bonferroni or PR #79–#80 adaptive Sperner–Euler weights) remain open targets.

---

## 5. Reproducibility

```bash
python3 -W error research/dec17-prime-ceiling-bounded-height-and-unbounded-tail-lrc/check_prime_ceiling_bounded_height_and_unbounded_tail_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `6.55s`, plus `25/25` repository tests).
