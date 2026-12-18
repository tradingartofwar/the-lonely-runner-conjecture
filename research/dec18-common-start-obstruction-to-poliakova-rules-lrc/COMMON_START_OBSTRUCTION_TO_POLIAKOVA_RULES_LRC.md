# Common-Start Obstruction to Poliakova Local Uniform Rules, Exact Open Escape Windows, and Small-Shift Rigidity

**Date:** 2026-12-18  
**Branch:** `research/dec18-common-start-obstruction-to-poliakova-rules-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1A–1C and 2A–2B** (Universal Impossibility of Unshifted Uniform Rules on Wills and Doubled Wills, Universal $\frac{1}{2(N+1)}$ Small-Shift Stability Ball, Exact Zero-Slack Open Escape Windows $I_{\mathrm{W}}(r)$ and $I_{\mathrm{DW}}(r)$, and Reciprocal-Sum Obstruction for Arbitrary $N$-Dependent Unshifted Accelerations): `HYPOTHESIS` (self-contained elementary proofs pending independent human review)
- **Exact pure-`int`/`Fraction` certificates (`6/6` checks, `2.93s`, `python3 -W error`, zero floating-point trust) — including exact reproduction of Poliakova's `9->8` (`n = 95`) and `19->17` (`n = 118`) shifted counterexamples, zero-shift shattering across all 5 Poliakova Table-1 rules + `n = 80` `6->5` + multi-scale `n = 478`, and exact shift-homotopy knife-edge rigidity:** `REPRODUCED`
- **Literature context (Wills 1968, Cusick 1973, Goddyn–Wong 2006, Blanco–Criado–Santos `arXiv:2603.24784` Mar 2026, Zhang `arXiv:2608.13599` Oct 2026, Poliakova `arXiv:2609.23952` Sep 2026):** `LITERATURE`
- **Excluding arbitrary high-index ($r > N/2$) $N$-dependent unshifted runner-saving replacements ($|A(N)| < |R(N)|$) on Wills $\{1, \dots, N\}$:** `OPEN QUESTION`

---

## 1. Motivation: Turning the Shifted-LRC Barrier Into a Common-Start Microscope

In September 2026, Daria Poliakova (`arXiv:2609.23952`) proved that the **Shifted Lonely Runner Conjecture (SLR)** fails **linearly** in $n$: writing $\inf_{v, s} \max_t \min_{1 \le i \le n} \|s_i + v_i t\| = \frac{1}{n + 1 + E_n}$, she proved $E_n \ge \lfloor n / 287 \rfloor$ (and $E_n \ge 1$ for all $n \ge 95$) by starting from the tight unshifted configuration **Doubled Wills** $\{2, 4, \dots, 2N\}$ ($\delta = \frac{1}{N+1}$) and applying **runner-saving local uniform rules** $(R, S, A)$ at disjoint coprime scales $b_1, \dots, b_m$.

This establishes a sharp **Shift-Invariance Barrier**: any proof of classical LRC must explicitly exploit **common start ($s_i = 0$)**. Here we turn Poliakova's own mechanism into a diagnostic microscope and prove **exactly why common start ($s_i = 0$) — and in fact an entire $\frac{1}{2(N+1)}$ small-shift stability ball around it — completely forbids every uniform replacement rule**, even with arbitrarily negative gain ($|A| \gg |R|$), and enforces exact open escape windows and reciprocal-speed obstructions on arbitrary $N$-dependent unshifted accelerations.

---

## 2. Theorems 1A–1C: Universal Impossibility of Unshifted & Small-Shift Uniform Rules (`HYPOTHESIS`)

### Theorem 1A (Doubled Wills $\{2, 4, \dots, 2N\}$ — Poliakova's Setting)
Let $R \subset 2\mathbb{Z}_{>0}$ be **any nonempty** finite set of even velocities and let $A \subset \mathbb{Z}_{>0} \setminus R$ be **any** finite set of positive integer velocities (odd or even, of **any** cardinality $|A| \ge 0$). Put $r := \min R \ge 2$ and $M_A := \max(A \cup \{0\})$. Then for **every** integer
$$N \ge \max\!\bigl(4,\; 2r,\; M_A + r\bigr),$$
the unshifted configuration $V(N) := (\{2, 4, \dots, 2N\} \setminus R) \cup A$ ($s_i = 0$) is **never** a $\frac{1}{N+1}$-cover: at the explicit rational time $t_* := \frac{1}{r} + \frac{3}{4 r (N + 1)}$,
$$\min_{v \in V(N)} \|v\, t_*\| \;\ge\; \min\!\left(\frac{3}{2(N + 1)},\;\; \frac{1}{2r},\;\; \frac{1}{r} - \frac{3 M_A}{4 r (N + 1)}\right) \;>\; \frac{1}{N + 1}.$$

### Theorem 1B (Standard Wills $\{1, 2, \dots, N\}$)
Let $R \subset \mathbb{Z}_{>0}$ be **any nonempty** finite set, $r := \min R \ge 1$, $A \subset \mathbb{Z}_{>0} \setminus R$ finite, and $M_A := \max(A \cup \{0\})$. Then for **every** $N \ge \max(4,\, 4r,\, M_A + r)$, $V(N) := (\{1, \dots, N\} \setminus R) \cup A$ ($s_i = 0$) satisfies at $t_* := \frac{1}{r} + \frac{3}{4 r (N + 1)}$:
$$\min_{v \in V(N)} \|v\, t_*\| \;\ge\; \min\!\left(\frac{3}{2(N + 1)},\;\; \frac{1}{4r},\;\; \frac{1}{r} - \frac{3 M_A}{4 r (N + 1)}\right) \;>\; \frac{1}{N + 1}.$$

### Theorem 1C (Universal $\frac{1}{2(N+1)}$ Small-Shift Stability Ball Around Common Start)
Under Theorem 1A with $N \ge \max(4,\, 3r,\, M_A + 2r)$ (or Theorem 1B with $N \ge \max(4,\, 6r,\, M_A + 2r)$), we have $\min_{v \in V(N)} \|v t_*\| \ge \frac{3}{2(N + 1)}$ — a full **`+50%`** clearance margin above $\frac{1}{N + 1}$. Consequently, for **every** shift vector $s \in \mathbb{T}^{|V(N)|}$ satisfying $\max_i \|s_i\| < \frac{1}{2(N + 1)}$,
$$\min_{i} \|s_i + v_i t_*\| > \frac{1}{N + 1},$$
so **no** local uniform rule can survive without injecting macroscopic shifts $\ge \frac{1}{2(N + 1)}$ (and $O(1)$ shifts on $A$ and $S$ in Poliakova's rules).

### Proof of Theorems 1A–1C
Let $t_* := \frac{1}{r} + \frac{3}{4 r (N + 1)}$. We check every $v \in V(N)$:
1. *Retained multiples $v \in V_0(N) \setminus R$ with $r \mid v$:* Since $v \neq r$ and $v \ge r$, write $v = m r$ with $m \ge 2$. Then $v t_* = m + \frac{3m}{4(N + 1)}$, whose fractional part is $\ge \frac{3}{2(N+1)} > \frac{1}{N+1}$. On $\{1..N\}$, $m \le N/r \implies \frac{3m}{4(N+1)} < \frac{3}{4r} \le \frac{3}{4} \le 1 - \frac{1}{N+1}$ (as $N \ge 4$); on $\{2..2N\}$, $r \ge 2$ and $m \le 2N/r \implies \frac{3m}{4(N+1)} < \frac{3}{2r} \le \frac{3}{4} \le 1 - \frac{1}{N+1}$. Thus $\|v t_*\| \ge \frac{3}{2(N+1)}$.
2. *Retained non-multiples $v \in V_0(N) \setminus R$ with $r \nmid v$:*
   - On $\{2..2N\}$: since both $v$ and $r$ are even, $\|v/r\| \ge \frac{2}{r}$, while $0 < \frac{3v}{4r(N+1)} < \frac{3}{2r}$, giving $\|v t_*\| \ge \frac{2}{r} - \frac{3}{2r} = \frac{1}{2r}$ ($> \frac{1}{N+1}$ for $N \ge 2r$, and $\ge \frac{3}{2(N+1)}$ for $N \ge 3r$).
   - On $\{1..N\}$: $\|v/r\| \ge \frac{1}{r}$, while $0 < \frac{3v}{4r(N+1)} < \frac{3}{4r}$, giving $\|v t_*\| \ge \frac{1}{4r}$ ($> \frac{1}{N+1}$ for $N \ge 4r$, and $\ge \frac{3}{2(N+1)}$ for $N \ge 6r$).
3. *Added speeds $a \in A$ ($a \neq r$):*
   - If $r \mid a$: $a = m r$ with $2 \le m \le M_A / r$, giving $\frac{3}{2(N+1)} \le \frac{3m}{4(N+1)} \le \frac{3 M_A}{4r(N+1)} < \frac{3}{4} \le 1 - \frac{1}{N+1}$ (since $M_A \le N$ and $N \ge 4$), so $\|a t_*\| \ge \frac{3}{2(N+1)}$.
   - If $r \nmid a$: $\|a/r\| \ge \frac{1}{r}$, giving $\|a t_*\| \ge \frac{1}{r} - \frac{3 M_A}{4r(N+1)}$, which strictly exceeds $\frac{1}{N+1}$ whenever $4(N + 1) > 3 M_A + 4r$ (guaranteed by $N \ge M_A + r$) and is $\ge \frac{3}{2(N+1)}$ whenever $4(N + 1) \ge 3 M_A + 6r$ (guaranteed by $N \ge M_A + 2r$).

Finally, by the triangle inequality $\|s_i + v_i t_*\| \ge \|v_i t_*\| - \|s_i\|$, Theorem 1C follows immediately. $\square$

---

## 3. Theorems 2A–2B: Exact Zero-Slack Escape Windows & Obstruction to Arbitrary $N$-Dependent Accelerations (`HYPOTHESIS`)

What if the added set $A(N) = \{a_1(N), \dots, a_m(N)\} \subset \mathbb{Z}_{>0} \setminus R$ is allowed to depend **arbitrarily** on $N$ (with unbounded velocities $a_j(N) \to \infty$, as in Goddyn–Wong 2006 and Zhang `arXiv:2608.13599` 2026)?

### Theorem 2A (Exact Zero-Slack Open Escape Windows for Retained Runners)
1. *(Wills $\{1, \dots, N\}$)* For any nonempty $R \subset \{1, \dots, N\}$ with $r := \min R \le \frac{N}{2}$ and $N > 2(r - 1)$, every retained runner $v \in \{1, \dots, N\} \setminus R$ satisfies $\|v t\| > \frac{1}{N + 1}$ throughout the entire open interval
   $$I_{\mathrm{W}}(r) := \left(\frac{1}{r} + \frac{1}{2 r(N + 1)},\;\; \frac{1}{r} + \frac{1 - (r - 1)/N}{r(N + 1)}\right), \qquad |I_{\mathrm{W}}(r)| = \frac{\frac{1}{2} - \frac{r - 1}{N}}{r(N + 1)} > 0,$$
   with exact zero slack at the left endpoint (attained by $v = 2r$) and at the right endpoint whenever $N \equiv -1 \pmod r$ (attained by $v = N$).
2. *(Doubled Wills $\{2, 4, \dots, 2N\}$)* For any nonempty even $R \subset \{2, \dots, 2N\}$ with $r := \min R \le N$ and $N > r - 2$, every retained even runner $v \in \{2, \dots, 2N\} \setminus R$ satisfies $\|v t\| > \frac{1}{N + 1}$ throughout
   $$I_{\mathrm{DW}}(r) := \left(\frac{1}{r} + \frac{1}{2 r(N + 1)},\;\; \frac{1}{r} + \frac{1 - (r - 2)/(2N)}{r(N + 1)}\right), \qquad |I_{\mathrm{DW}}(r)| = \frac{\frac{1}{2} - \frac{r - 2}{2N}}{r(N + 1)} > 0.$$

### Theorem 2B (Reciprocal-Sum & One-Entry Tight Acceleration Obstruction)
Let $A(N) \subset \mathbb{Z}_{>0} \setminus R$ be **any** $m$-element set of arbitrary $N$-dependent velocities ($s_i = 0$), and let $I \in \{I_{\mathrm{W}}(r),\, I_{\mathrm{DW}}(r)\}$ have length $L > 0$, $\delta = \frac{1}{N + 1}$.
1. *(Reciprocal-Sum Criterion)* Applying PR #86 Theorem 2A (flat TV bound) to each $a \in A(N)$ on $I$,
   $$\frac{2 m}{N + 1} + \frac{2\delta(1 - 2\delta)}{L} \sum_{a \in A(N)} \frac{1}{a} < 1 \quad\Longrightarrow\quad g\!\left(V'(N);\; \frac{1}{N + 1}\right) \ge L\left(1 - \frac{2m}{N + 1} - \frac{2\delta(1 - 2\delta)}{L}\sum_{a \in A(N)} \frac{1}{a}\right) > 0.$$
   Hence **any** unshifted $\frac{1}{N+1}$-cover replacing $R$ by $m$ speeds $A(N)$ with $r = \min R \le \frac{N}{2}$ on Wills must satisfy $\sum_{a \in A(N)} \frac{1}{a} \ge \frac{(1 - 2m/(N+1))(1/2 - (r-1)/N)}{2 r (1 - 2\delta)}$.
2. *(One-Entry Tight Acceleration Ceiling)* When $m = 1$ and $A(N) = \{a\}$ with **any** single integer $a > N$, no single bad arc of $B_a$ (width $\frac{2}{a(N+1)} < \frac{2}{N(N+1)}$) can cover $I_{\mathrm{W}}(r)$ whenever $\frac{1/2 - (r - 1)/N}{r} > \frac{2}{N}$, i.e., whenever
   $$r < \frac{N + 2}{6}.$$
   Thus every tight one-entry unshifted acceleration of $\{1, \dots, N\}$ replacing $r$ by $a > N$ must delete a speed $r \ge \left\lceil \frac{N + 2}{6} \right\rceil$.

### Proof of Theorems 2A–2B
Write $t = \frac{1}{r} + \frac{\alpha}{r(N+1)}$ with $\alpha \in (\frac{1}{2}, 1 - \frac{r - 1}{N})$ on Wills. For $v = k r$ ($2 \le k \le N/r$), $\frac{1}{N+1} < \frac{k \alpha}{N+1} < \frac{N - r + 1}{r(N+1)} \le \frac{N}{N+1} = 1 - \frac{1}{N+1}$. For $r \nmid v$ ($d = v \bmod r \le r - 1$), $\frac{1}{r} < \frac{d}{r} + \frac{v \alpha}{r(N+1)} < 1 - \frac{1}{r} + \frac{N(1 - (r-1)/N)}{r(N+1)} = 1 - \frac{1}{N+1}$. The Doubled Wills check is identical using $d \le r - 2$ and $v \le 2N$. Part 2B(1) follows directly from PR #86 Theorem 2A ($\operatorname{meas}(B_a \cap I) \le 2\delta L + \frac{2\delta(1-2\delta)}{a}$). For Part 2B(2), adjacent bad arcs of $B_a$ are separated by a gap $\frac{1 - 2\delta}{a} > 0$, so $B_a$ can cover the open interval $I_{\mathrm{W}}(r)$ only if a single bad arc of width $\frac{2}{a(N+1)}$ has length $\ge |I_{\mathrm{W}}(r)|$; for $a > N$ this fails whenever $\frac{1/2 - (r-1)/N}{r} > \frac{2}{N} \iff r < \frac{N + 2}{6}$. $\square$

---

## 4. Reproduced Pure-`int`/`Fraction` Certificates (`REPRODUCED`, 6/6 Checks in `2.93s`)

Running `python3 -W error research/dec18-common-start-obstruction-to-poliakova-rules-lrc/check_common_start_obstruction_to_poliakova_rules_lrc.py` certifies all `6/6` checks with zero floating-point trust:

### Check 3 & Check 4: Exact Reproduction of Poliakova's Shifted Covers vs. Unshifted Shattering

| Rule & Source | $N$ | $n$ | Gain | Shifted $\lambda = 1$: $g(\frac{1}{N+1})$ | Unshifted $\lambda = 0$: $\min\|v t_*\|$ at $t_* = \frac{1}{r} + \frac{3}{4r(N+1)}$ | Unshifted $g(\frac{1}{n+1})$ |
|---|---:|---:|---:|---:|---:|---:|
| **Poliakova `9->8`** (`arXiv:2609.23952` Thm 7) | 96 | 95 | 1 | **`0` (EXACT cover!)** | **`3/194`** (`1.500x` $\frac{1}{97}$!) | **`0.009275`** (`40` intervals) |
| **Poliakova `19->17`** (Table 1, best $C = \frac{1}{224}$) | 120 | 118 | 2 | **`0` (EXACT cover!)** | **`3/242`** (`1.500x` $\frac{1}{121}$!) | **`0.019078`** (`258` intervals) |
| **Poliakova `15->14`** (Table 1, $L = 240$) | 120 | 119 | 1 | — | **`3/242`** (`1.500x`!) | $> 0$ |
| **Poliakova `16->14`** (Table 1, $L = 384$) | 192 | 190 | 2 | — | **`3/386`** (`1.500x`!) | $> 0$ |
| **Poliakova `24->21`** (Table 1, $L = 432$) | 216 | 213 | 3 | — | **`3/434`** (`1.500x`!) | $> 0$ |
| **Dec 2026 `6->5`** ($n = 80$, $L = 120$) | 81 | 80 | 1 | — | **`3/164`** (`1.500x`!) | $> 0$ |
| **Multi-Scale Poliakova $b \in \{1, 5\}$** | 480 | 478 | 2 | — | **`3/962`** (`1.500x`!) | $> 0$ |

### Check 5: Exact Linear Shift Homotopy $s_i(\lambda) = \lambda s_i$ on Poliakova `9->8` ($n = 95, \delta = \frac{1}{97}$)

| Homotopy Scale $\lambda$ | `0.00` (Common Start) | `0.25` | `0.50` | `0.75` | `0.90` | **`0.99`** | `1.00` (Poliakova) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Uncovered measure $g(\frac{1}{97})$ | `0.009864` | `0.024639` | `0.018013` | `0.027039` | `0.029971` | **`0.005225`** | **`0.000000`** |
| Open uncovered intervals | `104` | `174` | `122` | `178` | `210` | **`64`** | **`0`** |

Even retaining **99%** of Poliakova's exact shifts (`lam = 0.99`) breaks the cover into `64` open intervals (`g = 0.005225 > 0`), confirming knife-edge rational phase-lock rigidity: Poliakova's shifted anti-correlation requires exact $O(1)$ rational phase cancellations ($\frac{1}{4}$, $\frac{1+\delta}{2}$) that are structurally incompatible with common start $s_i = 0$ and its $\frac{1}{2(N+1)}$ stability ball.

### Checks 1 & 2 (Summary)
- **Check 1:** Certifies Theorem 1A–1C on a negative-gain Doubled Wills test ($|R| = 1, r = 6, |A| = 50$ odd speeds, $N = 261$: `min_dist = 3/524`, surviving adversarial shifts $\pm 0.49\delta$ with `0.007595 > 0.003817`) and Standard Wills ($r \in \{1, 3, 7\}$).
- **Check 2:** Certifies exact zero-slack open escape windows $I_{\mathrm{W}}(r)$ and $I_{\mathrm{DW}}(r)$ ($N \in \{20, 30, 50, 100\}$), certifies Wills $\{1..100\} \setminus \{1..4\}$ + `10` arbitrary $N$-dependent speeds up to $10^{50} + 7$ (`E_TV = 0.30547 < 1`, `g > 3.438e-03`, exact witness inside $I_{\mathrm{W}}(1)$), and verifies the exact 1-entry tight ceiling $r < (N + 2)/6$ across $N \in \{12, 30, 60, 100\}$.

---

## 5. Honest Boundary & Open Frontier (`Check 6`, `OPEN QUESTION`)

Check 6 explicitly verifies the classical high-index **Goddyn–Wong (2006)** infinite family of tight 1-entry unshifted accelerations $N = 6k + 1$, replacing $r = N - 1 > N / 2$ with $a = 2(N - 1)$:
- **$N = 7$ ($r = 6 \to 12$):** $g(> \frac{1}{8}) = 0$ (strictly tight!), isolated witness $t = \frac{1}{8}$ (`min_dist == 1/8`, gain $= 0$);
- **$N = 13$ ($r = 12 \to 24$):** $g(> \frac{1}{14}) = 0$ (strictly tight!), isolated witness $t = \frac{1}{14}$ (gain $= 0$);
- **$N = 19$ ($r = 18 \to 36$):** $g(> \frac{1}{20}) = 0$ (strictly tight!), isolated witness $t = \frac{1}{20}$ (gain $= 0$).

Because $r = N - 1 > \frac{N}{2}$, $2r \notin \{1, \dots, N\}$, escaping Theorem 2A's escape window — **yet preserving gain $= 0$ ($|A| = |R|$) and keeping the isolated lonely point $\frac{1}{N+1}$ intact**. Whether **any** high-index ($r > N/2$) $N$-dependent unshifted replacement on $\{1, \dots, N\}$ can ever achieve positive runner-saving gain $|A(N)| < |R(N)|$ (which would directly disprove LRC!) remains `OPEN QUESTION` — now sharply isolated to the upper half $R(N) \subset (\frac{N}{2}, N]$!

---

## 6. Reproducibility

```bash
python3 -W error research/dec18-common-start-obstruction-to-poliakova-rules-lrc/check_common_start_obstruction_to_poliakova_rules_lrc.py
python3 -m unittest discover -s tests
```
