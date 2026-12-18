# Audit and Corrections Record for Pillars 1–5 (PRs #81–#89)

**Date:** 2026-12-18  
**Branch:** `research/dec18-audit-and-corrections-prs-81-89-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Audit of analytic proofs in PRs #81–#89 and corrected distribution-free subharmonic measure budget (Theorem 1):** `HYPOTHESIS` (self-contained analytic proofs pending independent human review)
- **Exact pure-`int`/`Fraction` refutations, corrections, positive confirmations, and Wills $g = 0$ diagnostic (`6/6` checks, `python3 -W error`, zero float trust):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Balister–Bollobás–Morris–Sahasrabudhe–Tiba 2022, Alon–Bucić–Davies 2026, Poliakova 2026, PRs #81–#89):** `LITERATURE`
- **Two-Tier Bridge combining discrete modular anchoring ($g = 0$ safe) with continuous BBMST / collar peeling ($g > 0$) across the remaining intermediate-GCD core:** `OPEN QUESTION`

---

## 1. Purpose and Audit Methodology

Following repository evidence discipline (`AGENTS.md`: *"Preserve counterexamples and corrections rather than silently rewriting history"*), we paused after shipping Pillars 1–5 (PRs #81–#89) to conduct a line-by-line audit of every theorem statement, proof step, quantifier, and computational boundary across all nine packages.

All conventions remain standard: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|v t\| < \delta}$, $M_V(t) := \sum_{v \in V} B_v(t)$, and $g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}$.

---

## 2. Audit Outcome Matrix (PRs #81–#89)

| Package | Audited Theorems | Audit Status | Notes |
|---|---|---|---|
| **PR #81** | Theorems 1, 2A, 2B | **Airtight** (`HYPOTHESIS`) | All 4 cases ($g = 0, 1, \ge 2$) and $+2$ slack verified. |
| **PR #82** | Theorems 1–4 | **Airtight** (`HYPOTHESIS`) | Adaptive dyadic interval bounds & Zone-2 equivalence verified. |
| **PR #83** | Theorems 1–4 | **Airtight + Stronger** (`HYPOTHESIS`) | Corrádi–Johnson $L \le \lfloor\sqrt{n}\rfloor$ also covers multiple angles at the same prime $q$ (Check 5). |
| **PR #84** | Theorems 1A, 1B, 2 | **Airtight** (`HYPOTHESIS`) | Factorial quotients, Vandermonde caps, and $K_{\mathrm{bal}} \ge 2\sqrt{n}$ verified. |
| **PR #85** | Theorems 1A, 1B, 2 | **Airtight** (`HYPOTHESIS`) | Beta mass cap, $C^1$ notch $O(k^{-3})$ decay, and $2\times$ Bohr width verified. |
| **PR #85** | **Theorem 3 (Part 3)** | **BUG FOUND & FIXED** (Correction 1) | Claimed $\lceil M_j/c\rceil + 1$ subharmonic cap fails on sparse $m \equiv 0 \pmod c$ clusters; replaced by airtight $O(n^{-1/2})$ budget ($< \frac{2}{\sqrt{n}}$ for all $n \ge 13$). |
| **PR #86** | Theorems 1–3 | **Airtight + Minor Polish** (Correction 4) | Theorem 1 Part 1 `eps_j < P_{j-1}(B^(j))/tau_j` should be `<=` (strict iff `eps_j > 0`); $Z_j > 0$ unaffected. |
| **PR #87** | Theorems 1A, 1B, 2A, 2B, 3 | **Airtight** (`HYPOTHESIS`) | Perturbation descent, finite termination mod $\mathbb{Z}^k$, Abel-summation coercivity, transfers, and dichotomy verified. |
| **PR #88** | Theorems 1–4 | **Airtight** (`HYPOTHESIS`) | Exact covariance law, 4-line GCD Arc-Swallowing, divisor lattices, all-$X \ge 18$ 3-smooth, and tail theorem verified. |
| **PR #89** | Theorems 1, 3, 4 | **Airtight + Sharper** (`HYPOTHESIS`) | Theorem 3 $V_{\mathrm{med}}$ cap actually holds up to $\frac{n-1}{2n} v_1$ (Check 5). |
| **PR #89** | **Theorem 2 (Part 2)** | **MISSING QUALIFIER FIXED** (Correction 2) | Statement omitted "$n \ge 5$" for prime powers (proof noted it); $n = 3, 4$ counterexamples verified in Check 2. |
| **PR #89** | **Check 6 Benchmark** | **DIAGNOSIS RECORDED** (Correction 3) | `n = 10` `{360, 367..419}` had $v_{\max}/v_{\min} \le 10$ (trivially closed by $t = \frac{1}{360 \cdot 11}$); true scale-spread $n = 20$ monster built in Check 3. |

---

## 3. Correction 1: Refutation & Airtight Fix of PR #85 Theorem 3 (Part 3)

### Explicit Refutation of the Original Subharmonic Cap (`REPRODUCED`, Check 1)
In PR #85 Theorem 3 (Part 3), the proof bounded the number of runners in a Zone-2 prime-Bohr cluster $S_j = \{m q_j + r_\pm \in V\}$ ($H < \frac{1}{2}(n+2)^2$) colliding at an order-$c$ subharmonic echo $t = a' / (c q_j)$ ($2 \le c \le \frac{n+1}{2}$) by $\lceil M_j / c \rceil + 1$. That implicitly assumed the quotients $m$ of $S_j$ are uniformly distributed modulo $c$, which is **false** for sparse subsets $S_j$ concentrated on a single residue class $m \equiv m_0 \pmod c$.

Check 1 explicitly constructs two counterexamples inside $n = 100, q = 103, a = 5, H_{\max} = \frac{1}{2}(102)^2 - 1 = 5{,}201$ ($r_+ = 62, r_- = 41$):
- **$c = 2$ refutation:** $S_{\mathrm{mod2}} = \{2\ell \cdot 103 + 62 : 0 \le \ell \le 24\}$ ($M_j = 25$, $\max = 5{,}006 \le 5{,}201$) achieves **`25/25` collisions** at $t = \frac{113}{206}$ ($\gcd(113, 206) = 1$), violating the claimed cap $\lceil 25 / 2 \rceil + 1 = 14$.
- **$c = 3$ refutation:** $S_{\mathrm{mod3}} = \{3\ell \cdot 103 + 62 : 0 \le \ell \le 16\} \cup \{(3\ell + m_0^-) \cdot 103 + 41 : 0 \le \ell \le 7\}$ ($M_j = 25$, $\max = 5{,}006 \le 5{,}201$) achieves **`25/25` collisions** at $t = \frac{5}{309}$ ($\gcd(5, 309) = 1$), violating the claimed cap $\lceil 25 / 3 \rceil + 1 = 10$.

### Corrected Theorem 1 (Distribution-Free Subharmonic $C^1$-Notch Measure Budget, `HYPOTHESIS`)
*Let $n \ge 13$, $H < \frac{1}{2}(n + 2)^2$, and let $S_1, \dots, S_L$ ($L \le \lfloor \sqrt{n} \rfloor$) be all Zone-2 prime-Bohr clusters at threshold $K_{\mathrm{bal}}(n) = 3 d_{\mathrm{bal}}(n) + 1 \ge 2\sqrt{n}$ (PR #84 Theorem 2). Then:*
1. *(Distribution-Free Order-$c$ Collision Cap)* For every cluster $S_j$, every subharmonic order $c \in \{2, \dots, \lfloor \frac{n+1}{2} \rfloor\}$, and every $a'$ with $\gcd(a', c q_j) = 1$,
   $$M_{S_j}\!\left(\frac{a'}{c q_j}\right) \le \min\!\left(M_j,\; 2\left\lceil \frac{\lfloor (n + 1)/2 \rfloor + 1}{c} \right\rceil\right) \le \frac{n + 1}{c} + 2.$$
   Consequently, every order-$c$ echo ($2 \le c \le \lfloor \frac{n+1}{2} \rfloor$) of $S_j$ attaining $M_{S_j}(a'/(c q_j)) \ge K_{\mathrm{bal}}(n)$ satisfies
   $$c \le C_{\max}(n) := \left\lfloor \frac{n + 1}{K_{\mathrm{bal}}(n) - 2} \right\rfloor.$$
2. *(Universal $O(n^{-1/2})$ Excised $C^1$-Notch Measure)* Assigning each primary spike and each order-$c$ ($1 \le c \le C_{\max}(n)$) subharmonic echo pair a $C^1$ local notch of half-width $\eta_{j, c} = \frac{1}{c q_j (n + 1)}$ uses total excised Lebesgue measure
   $$\mathcal{E}_{\mathrm{sub}}(n) \le \frac{6 \lfloor \sqrt{n} \rfloor}{(n + 2)(n + 1)}\, C_{\max}(n)^2 < \frac{2}{\sqrt{n}} \qquad \text{for ALL } n \ge 13,$$
   with sharp asymptotic envelope $\mathcal{E}_{\mathrm{sub}}(n) \le \frac{3}{2\sqrt{n}} + O(n^{-1}) \longrightarrow 0$ as $n \to \infty$.

**Proof.**
1. Every $v = m q_j + r_\pm \in S_j$ satisfies $0 \le m \le \lfloor H / q_j \rfloor \le \lfloor \frac{n + 1}{2} \rfloor$ (at most $A := \lfloor \frac{n + 1}{2} \rfloor + 1$ integer quotients per sign $\pm$). For $2 \le c \le \frac{n + 1}{2}$, the bad interval width $\frac{2 c q_j}{n + 1} \le q_j$ captures at most one residue class $m \equiv m_0^\pm \pmod c$ per sign, hence at most $\lceil A / c \rceil$ elements per sign and at most $2 \lceil A / c \rceil \le 2 \cdot \frac{A + c - 1}{c} = \frac{2 \lfloor (n+1)/2 \rfloor}{c} + 2 \le \frac{n + 1}{c} + 2$ total runners in $S_j$. Setting $\frac{n + 1}{c} + 2 \ge K_{\mathrm{bal}}(n)$ yields $c \le C_{\max}(n)$.
2. By PR #85 Theorem 3's exact $c(2c - 1)$ pair count and odd-number sum $\sum_{c=1}^{C_{\max}} (2c - 1) = C_{\max}^2$, each spike $S_j$ uses total $C^1$ notch measure $\le \frac{6 C_{\max}^2}{q_j (n + 1)} \le \frac{6 C_{\max}^2}{(n + 2)(n + 1)}$. Summing over $L \le \lfloor \sqrt{n} \rfloor$ spikes gives the exact rational bound. For all $n \ge 56$, since $K_{\mathrm{bal}}(n) \ge 2\sqrt{n}$ and $1 - \frac{1}{\sqrt{n}} > \frac{\sqrt{3}}{2}$,
   $$\frac{6 \lfloor \sqrt{n} \rfloor}{(n + 2)(n + 1)} \left(\frac{n + 1}{2\sqrt{n} - 2}\right)^2 < \frac{3}{2\sqrt{n}\,(1 - 1/\sqrt{n})^2} < \frac{2}{\sqrt{n}}.$$
   The finite range $13 \le n \le 55$ (together with $n \le 10{,}000$) is certified in exact rational arithmetic in Check 1 (global maximum $\sqrt{n}\,\mathcal{E}_{\mathrm{sub}}(n) = 1.92308 < 2$ at $n = 25$). $\square$

*(Scope note: For orders $c > \frac{n + 1}{2}$, $c q_j > \frac{1}{2} n^2 > H$, so each colliding residue mod $c$ occurs at most once among the $A < c$ quotients, capping collisions at $2\lceil \frac{2c}{n+1}\rceil$; high-order $c \gtrsim n^{3/2}$ echoes belong to Zone-3+ denominators already flagged as `OPEN QUESTION` in PR #85 Section 6.)*

---

## 4. Corrections 2, 3, & 4 and Positive Confirmations

### Correction 2 — PR #89 Theorem 2 Statement Qualifier ($n \ge 5$ for Prime Powers, `REPRODUCED`, Check 2)
- In PR #89 Theorem 2 (Part 2), the proof noted "$n \ge 5$ since $6 \mid C_n$" for prime powers, while the theorem statement omitted "$n \ge 5$".
- Check 2 verifies that $C_3 = C_4 = 4 = 2^2$ is a prime power, and both $V = \{3, 4, 5\}$ ($n = 3$) and $V = \{3, 4, 5, 11\}$ ($n = 4$) are pairwise-coprime prime-power sets that enter Case 2 (`0` misses in $q = 2..n+1$) and fail Branch 3's midpoint $t = \frac{5}{8}$ ($\min_i \|v_i \cdot \frac{5}{8}\| = \frac{1}{8} < \frac{1}{n+1}$).
- **Exact corrected scope:** Case 1 holds unconditionally for arbitrary-height **primes** at all $n \ge 3$ ($4 \mid C_n$ is composite), and for arbitrary-height **prime powers** at all **$n \ge 5$** ($6 \mid C_n \implies \omega(C_n) \ge 2$). (Full LRC for $n = 3, 4$ is classical literature.)

### Correction 3 — PR #89 Check 6 Benchmark Diagnosis & True Scale-Spread Monster (`REPRODUCED`, Check 3)
- PR #89 Check 6's `n = 10` Case-2 set $\{360, 367, 373, 379, 383, 389, 397, 401, 409, 419\}$ satisfies $v_{\max} / v_{\min} = \frac{419}{360} \le 10$, so $t = \frac{1}{360 \cdot 11}$ certifies it directly ($\min \|v t\| = \frac{1}{11}$).
- Check 3 constructs a **genuine** scale-spread Case-2 pairwise-coprime monster at $n = 20$ ($C_{20} = 5{,}040$, $v_{\min} = 11$, $v_{\max} = 5{,}179$, ratio $470.8 \gg 20$) that simultaneously defeats $t = \frac{1}{11 \cdot 21}$, all $q = 2..21$, PR #89 Branch 3's midpoint $\frac{1}{2} + \frac{1}{10{,}080}$, and PR #89 Theorem 3 (`15 > 9` odd speeds exceed $C_{20}$). Check 3 also previews that the boundary witness $t = \frac{1}{2} + \frac{1}{21 \cdot 5{,}040}$ immediately certifies it ($\min \|v t\| = \frac{1}{21}$), motivating our next PR.

### Correction 4 — PR #86 Theorem 1 (Part 1) Zero-Blocking Boundary (`REPRODUCED`, Check 4)
- In PR #86 Theorem 1 (Part 1), the statement $\varepsilon_j < \mathbb{P}_{j-1}(B^{(j)}) / \tau_j$ fails trivially as $0 < 0$ when $\mathbb{P}_{j-1}(B^{(j)}) = 0$ (hence $\varepsilon_j = 0$). The exact statement is $\varepsilon_j \le \mathbb{P}_{j-1}(B^{(j)}) / \tau_j$, strict whenever $\varepsilon_j > 0$; non-collapse $Z_j = 1 - \varepsilon_j > 0$ holds unconditionally whenever $\mathbb{P}_{j-1}(B^{(j)}) < \tau_j$.

### Positive Audit Confirmations & Wills $g = 0$ Measure-Wall Diagnostic (`REPRODUCED`, Checks 5 & 6)
- **Check 5A:** Confirms all `325/325` distinct angle pairs at $q = 53$ ($n = 50$) satisfy $|S_{q, a_1} \cap S_{q, a_2}| = 0 \le 2$, confirming PR #83 / PR #85's $L \le \lfloor\sqrt{n}\rfloor$ cap holds for total `(q, +-a)` spikes including multiple angles at one prime.
- **Check 5B:** Confirms PR #89 Theorem 3's $V_{\mathrm{med}}$ cap holds up to the strictly wider threshold $\frac{n - 1}{2n} v_1$ (verified for $n \in \{10, 20, 50, 100\}$).
- **Check 6 (`OPEN QUESTION` framing):** Certifies on Wills $\{1..n\}$ ($n \in \{20, 60, 100\}$) that continuous-measure bounds ($g > 0$, e.g. PR #88 `1.1879..1.2046 > 1`) necessarily fail because $g(\{1..n\}; \frac{1}{n+1}) = 0$, while discrete modular witnesses ($t = \frac{1}{n+1}$) succeed at isolated tight points — establishing the Two-Tier Bridge (discrete modular anchoring + continuous BBMST/collar peeling) as the clean next target.

---

## 5. Reproducibility

```bash
python3 -W error research/dec18-audit-and-corrections-prs-81-89-lrc/check_audit_and_corrections_prs_81_89_lrc.py
python3 -m unittest discover -s tests
```
