# Exact 4-Modulus Bounded-$2n$ Proof ($2n+1$ Prime), Sharp Period-Remainder Bounds, and Unbounded-Height Wills Replacement Theorems

## 1. Question, Literature Context (Dec 2026 Snapshot), and Claim Status

- **Question:** Two recent December 2026 preprints — *Reflections and lonely runners* (`arXiv:2612.20846v1`, Dec 13, 2026) and Dumitru–Nacu (*The lonely runner conjecture for speeds slightly above twice the number of runners*, `2612.01658v1` / Palomar, Dec 15–16, 2026) — extend Tao's $1.2n$, Bohman–Peng's $2n - e^{C(\log\log n)^2}$, and Pomerance's $2n - C'(\log n)^2$ height bounds to $(2 + \varepsilon)n$ for sufficiently large $n \ge n_0$ via compactness stability around the two templates $\{1, \dots, n\}$ and $\{2, 4, \dots, 2n\}$ plus replacement stability up to $\alpha n$ replacements **subject to an upper height cap** $\max V \le \frac{7}{3}n$. Can our discrete Ramanujan–totient framework (PR #70) provide **completely effective, finite-$n$ results** complementing both halves of that frontier:
  1. An **elementary 4-modulus proof** of full LRC for all $V \subset \{1, \dots, 2n\}$ whenever $2n + 1$ is prime (valid for **every** $n \ge 1$ with no $n_0$!), plus exhaustive pure-integer certification of all `250,950` $n$-subsets of $\{1, \dots, 2n\}$ for $n = 2..10$?
  2. **Effective, zero-upper-bound replacement theorems** for Tight Wills $\{1, \dots, n\}$ and Doubled Wills $\{2, 4, \dots, 2n\}$ — allowing **unbounded replacement speeds** $r \in \mathbb{Z}_{>0}$ (even $r = 10^{50}$ or $10^{1000}$, with **no** $\frac{7}{3}n$ cap!) for arbitrary 1-replacements at any $\gcd(j, n+1) = 1$ and for up to **$45\%$ congruence-block / top-block replacements** via a sharp harmonic-mean criterion?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Literature Snapshot (Dec 2026):** `LITERATURE` — Tao (2018), Bohman–Peng (2022), Pomerance (2023), Malikiosis–Santos–Schymura (2025), `arXiv:2612.20846v1` (Dec 13, 2026), Dumitru–Nacu `2612.01658v1` (Dec 15–16, 2026). (Note: the $v_n \le 2n$ case for $2n+1$ prime is also closely related to classical modular reflection/transversal arguments; we present it here as an explicit 4-modulus specialization of PR #70's Balls-into-Bins identity and exhaustively verify all $n = 2..10$.)
  - **Theorem 1 (4-Modulus Proof for $V \subset \{1, \dots, 2n\}$, $2n+1$ Prime + Exhaustive $n = 2..10$):** `HYPOTHESIS` + `REPRODUCED` (Check 1, `250,950/250,950` subsets).
  - **Theorem 2 (Exact Unbounded 1-Replacement Theorem for Tight Wills, all $\gcd(j, n+1) = 1$, arbitrary $r \in \mathbb{Z}_{>0}$):** `HYPOTHESIS` + `REPRODUCED` (Check 2, `2,448` instances up to $r = 10^{50}$).
  - **Lemma 3A & Theorem 3B (Sharp Period-Remainder Bound & Unbounded $k$-Replacement Harmonic-Mean Theorem for Wills & Doubled Wills):** `HYPOTHESIS` + `REPRODUCED` (Checks 3–5, up to $45\%$ replacement & $r = 10^{50}$ with explicit pure-`Fraction` witnesses inside $I_a$).
  - **Honest Boundaries (Lemma 3A Zero-Slack Sharpness, Composite $2n+1$ Survivor at $n = 7$, Scattered Low-Height Boundary):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$.

---

## 2. Theorem 1: Exact 4-Modulus Proof for $V \subset \{1, \dots, 2n\}$ ($2n+1$ Prime) & Exhaustive $n = 2..10$ (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 1 (Effective 4-Modulus Theorem for Prime $2n + 1$)
For **every** integer $n \ge 1$ such that $2n + 1$ is prime, and **every** $n$-element subset $V \subset \{1, 2, \dots, 2n\}$, there exists a rational lonely time $t_* = a/q$ with $q \in \{n,\; n+1,\; 2n+1,\; 2n+2\}$ satisfying $\min_{v \in V} \|v t_*\| \ge \frac{1}{n+1}$.

*Proof.* Consider four exhaustive cases:
1. If $1 \notin V$: then $2 \le v \le 2n$ for all $v \in V$, so at $t_* = \frac{1}{2n+2}$, $\frac{1}{n+1} = \frac{2}{2n+2} \le \frac{v}{2n+2} \le \frac{2n}{2n+2} = 1 - \frac{1}{n+1}$, hence $\|v t_*\| \ge \frac{1}{n+1}$.
2. If $n + 1 \notin V$: since $\max V \le 2n < 2(n+1)$, no element of $V$ is divisible by $n+1$, so $t_* = \frac{1}{n+1}$ gives $\|v t_*\| \ge \frac{1}{n+1}$.
3. If $n \notin V$ and $2n \notin V$: no element of $V$ is divisible by $n$, so $t_* = \frac{1}{n}$ gives $\|v t_*\| \ge \frac{1}{n} > \frac{1}{n+1}$.
4. Otherwise, $1 \in V$, $n + 1 \in V$, and at least one of $\{n, 2n\}$ lies in $V$. Set $q = 2n + 1$ (prime, so $\gcd(v, q) = 1$ for all $v \in V$ and $H_q = \frac{q-1}{2} = n$). If $2n \in V$, then $1 + 2n = q \implies 2n \equiv -1 \pmod q$; if $n \in V$, then $n + (n+1) = q \implies n+1 \equiv -n \pmod q$. In either case, at least one unordered $\pm$-bucket in $(\mathbb{Z}/q\mathbb{Z})^\times / \{\pm 1\}$ receives $\ge 2$ elements of $V$. By PR #70 Theorem 1(3) (Golden-Window Balls-into-Bins),
   $$Z_0(2n+1) = (n - n) + \sum_{x=1}^n (N_{q, x} - 1)_+ \ge 1,$$
   so there exists an empty bucket $b \in \{1, \dots, n\}$, and $t_* = a / (2n+1)$ with $a \equiv b^{-1} \pmod{2n+1}$ satisfies $\min_{v \in V} \|v t_*\| \ge \frac{2}{2n+1} > \frac{1}{n+1}$. $\square$

Check 1 (`REPRODUCED`) exhaustively certifies **all `250,950` $n$-subsets** of $\{1, \dots, 2n\}$ across $n = 2..10$:
- Prime $2n+1$ ($n \in \{2, 3, 5, 6, 8, 9\}$): **100%** certified by the 4 moduli $\{n, n+1, 2n+1, 2n+2\}$ alone!
- Composite $2n+1$ ($n \in \{4, 7, 10\}$): **100%** certified by the discrete Ramanujan shell $\bigcup_{q=2}^{3n+3} \nu_q^*$ (max $q$ needed: `10` at $n=4$, `19` at $n=7$, `28` at $n=10$).

---

## 3. Theorem 2: Exact Unbounded 1-Replacement Theorem for Tight Wills (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 2 (Unconditional Unbounded 1-Replacement at Every Coprime Index $j$)
Let $n \ge 2$ be any integer, let $j \in \{1, \dots, n\}$ satisfy $\gcd(j, n+1) = 1$ (which holds for **all** $j \in \{1, \dots, n\}$ whenever $n + 1$ is prime), and let $r \in \mathbb{Z}_{>0}$ be **any** positive integer (no upper bound on $r$). Let $a \in \{1, \dots, n\}$ be the unique residue satisfying $a j \equiv -1 \pmod{n+1}$. Then $V = (\{1, \dots, n\} \setminus \{j\}) \cup \{r\}$ satisfies full LRC at the explicit closed-form rational time:
$$t_* = \begin{cases}
\dfrac{1}{n+1} & \text{if } (n+1) \nmid r, \\[8pt]
\dfrac{a}{n+1} + \dfrac{1}{n(n+1)} & \text{if } r = m(n+1) \text{ with } 1 \le m \le n - 1, \\[8pt]
\dfrac{a}{n+1} + \dfrac{1}{2 r} & \text{if } r = m(n+1) \text{ with } m \ge n.
\end{cases}$$

*Proof.* If $(n+1) \nmid r$, then $c_V(n+1) = 0$ and $t_* = \frac{1}{n+1}$ works. Otherwise write $r = m(n+1)$ ($m \ge 1$) and consider $t = \frac{a}{n+1} + \varepsilon$ for $\varepsilon \in [0, \frac{1}{n(n+1)}]$. For every surviving runner $v \in \{1, \dots, n\} \setminus \{j\}$, writing $r_v := (a v \bmod (n+1))$, we have $r_v \in \{1, \dots, n - 1\}$ (since $r_v = n \iff a v \equiv -1 \equiv a j \pmod{n+1} \iff v = j$, which was deleted!). Hence
$$\frac{1}{n+1} \le \frac{r_v}{n+1} \le \frac{r_v}{n+1} + v \varepsilon \le \frac{n - 1}{n+1} + \frac{n}{n(n+1)} = \frac{n}{n+1} = 1 - \frac{1}{n+1},$$
so every $v \in \{1, \dots, n\} \setminus \{j\}$ is lonely on the entire closed interval $I_j := [\frac{a}{n+1}, \frac{a}{n+1} + \frac{1}{n(n+1)}]$. For the replacement runner $r = m(n+1)$:
- If $1 \le m \le n - 1$, setting $\varepsilon = \frac{1}{n(n+1)}$ gives $r t_* = m a + \frac{m}{n}$, so $\|r t_*\| = \|\frac{m}{n}\| \ge \frac{1}{n} > \frac{1}{n+1}$.
- If $m \ge n$, then $\varepsilon = \frac{1}{2r} = \frac{1}{2 m (n+1)} \in (0, \frac{1}{n(n+1)}]$ lies inside $I_j$ and gives $r t_* = m a + \frac{1}{2}$, so $\|r t_*\| = \frac{1}{2} \ge \frac{1}{n+1}$. $\square$

Check 2 (`REPRODUCED`) certifies all `2,448` instances across $n = 2..30$, every $\gcd(j, n+1) = 1$, and $r$ up to $10^{50}$.

---

## 4. Lemma 3A & Theorem 3B: Sharp Period-Remainder Bound & Unbounded $k$-Replacement Harmonic-Mean Theorem (`HYPOTHESIS` + `REPRODUCED`)

### Lemma 3A (Sharp Period-Remainder Bad-Measure Bound)
For every closed interval $I \subset \mathbb{R}$, every integer $r \ge 1$, and every $\delta \in (0, \frac{1}{2})$, letting $B_r(\delta) := \{t \in \mathbb{R} : \|r t\| < \delta\}$,
$$\operatorname{meas}\!\big(B_r(\delta) \cap I\big) \le 2\delta |I| + \frac{2\delta(1 - 2\delta)}{r},$$
and this constant $2\delta(1 - 2\delta)$ is **sharp** (attained with equality whenever $r I = [-\delta, m + \delta]$ for any integer $m \ge 0$).

*Proof.* Write $r |I| = q + \theta$ with $q = \lfloor r |I| \rfloor \in \mathbb{Z}_{\ge 0}$ and $\theta \in [0, 1)$. Splitting $I$ into $q$ full periods of length $\frac{1}{r}$ (contributing exactly $\frac{2\delta q}{r}$) plus a remainder interval $J$ of length $\frac{\theta}{r} < \frac{1}{r}$ (contributing at most $\min(\frac{\theta}{r}, \frac{2\delta}{r})$), the excess over $2\delta |I| = \frac{2\delta q + 2\delta\theta}{r}$ is at most
$$\frac{1}{r}\Big(\min(\theta, 2\delta) - 2\delta\theta\Big) = \begin{cases} \frac{\theta(1 - 2\delta)}{r} \le \frac{2\delta(1 - 2\delta)}{r} & \text{if } \theta \le 2\delta, \\ \frac{2\delta(1 - \theta)}{r} \le \frac{2\delta(1 - 2\delta)}{r} & \text{if } \theta \ge 2\delta, \end{cases}$$
with equality at $\theta = 2\delta$ when $r J = [-\delta, \delta] \pmod 1$. $\square$

### Theorem 3B (Effective Unbounded $k$-Replacement Theorem for Wills & Doubled Wills)
Let $n \ge 2$, $\delta_0 = \frac{1}{n+1}$, $a \in (\mathbb{Z}/(n+1)\mathbb{Z})^\times$, and let $D \subset \{1, \dots, n\}$ be any deleted set of size $k$ containing an $a$-congruence $L$-block $\{d_1, \dots, d_L\}$ satisfying $a d_s \equiv -s \pmod{n+1}$ ($1 \le s \le L$). Let $R = \{r_1, \dots, r_k\} \subset \mathbb{Z}_{>0}$ be **any** $k$ arbitrary unbounded replacement speeds, and set $V = (\{1, \dots, n\} \setminus D) \cup R$.
1. All surviving runners in $\{1, \dots, n\} \setminus D$ are lonely on the closed interval $I_a := [\frac{a}{n+1}, \frac{a}{n+1} + \varepsilon_{\max}]$, where $\varepsilon_{\max} = \frac{L}{(n - L)(n + 1)}$ when $D = \{n - L + 1, \dots, n\}$ ($a = 1$) and $\varepsilon_{\max} \ge \frac{L}{n(n+1)}$ in general.
2. By Lemma 3A and the union bound on $I_a$, $V$ has **positive lonely measure** inside $I_a$ whenever
   $$\frac{2 k}{n + 1} + \frac{2(n - 1)}{|I_a|(n + 1)^2} \sum_{r \in R} \frac{1}{r} < 1, \qquad g(V; \delta_0) \ge \left(1 - \frac{2 k}{n + 1} - \frac{2(n - 1)}{|I_a|(n + 1)^2} \sum_{r \in R} \frac{1}{r}\right)|I_a| > 0.$$
3. **Immediate Effective Corollaries (ALL $n \ge 2$, ZERO Upper Bound on $\max R$!):** For top-$k$ replacement $D = \{n - k + 1, \dots, n\}$ ($L = k$, $|I_1| = \frac{k}{(n-k)(n+1)}$), letting $H(R) := k / \sum_{r \in R} r^{-1}$ be the harmonic mean of $R$, the condition becomes $\frac{2k}{n+1} + \frac{2(n-1)(n-k)}{(n+1) H(R)} < 1$, which holds unconditionally whenever:
   - $k \le \frac{n}{4}$ (**$25\%$ replaced**) and $H(R) > 3 n$;
   - $k \le \frac{n}{3}$ (**$33.3\%$ replaced**) and $H(R) > 4 n$;
   - $k \le 0.45 n$ (**$45\%$ replaced**) and $H(R) > 11 n$.
4. **Doubled Wills $\{2, 4, \dots, 2n\}$:** By rescaling $t \mapsto t/2$, deleting $\{2(n-L+1), \dots, 2n\}$ opens $I_1^{\mathrm{dbl}} = [\frac{1}{2(n+1)}, \frac{n}{2(n-L)(n+1)}]$ of length $\frac{L}{2(n-L)(n+1)}$, giving the identical harmonic-mean criterion with factor $2$ on $\sum r^{-1}$.

*Proof.* Every $v \in \{1, \dots, n\} \setminus D$ has $r_v = (a v \bmod (n+1)) \in \{1, \dots, n - L\}$, so $v \varepsilon \le \frac{n - r_v}{n+1}$ holds for $\varepsilon \le \frac{L}{n(n+1)}$ (and for $a = 1$, $v \le n - L$ and $n - r_v = n - v \ge L$, so $\min_{1 \le v \le n-L} \frac{n - v}{v} = \frac{L}{n - L}$ gives $\varepsilon_{\max} = \frac{L}{(n-L)(n+1)}$). Applying Lemma 3A to each $r \in R$ with $\delta_0 = \frac{1}{n+1}$ ($1 - 2\delta_0 = \frac{n-1}{n+1}$) and summing over $r \in R$ gives (2)–(4). $\square$

---

## 5. Pure-`Fraction` Verification & Constructive Witnesses (Checks 3–5, `REPRODUCED`)

| Unbounded Replacement Family $V$ (Arbitrary $R$ up to $10^{50}$!) | Thm 3B `bad_ub` | Exact Union on $I_a$ | Certified $g(V) \ge$ | Witness $t_* \in I_a$ (`min \|\|v t*\|\|`) |
| --- | :---: | :---: | :---: | :---: |
| `Wills n=20`, **25%** top-5 ($r \in [81, 10^{50}]$) | `0.6057 < 1` | `0.5198` | `7.62e-03 > 0` | `16/315` (`16/315 >= 1/21`) |
| `Wills n=60`, **33%** top-20 (mults of $61$ + primes $> 4n$) | `0.7299 < 1` | `0.6557` | `2.82e-03 > 0` | `21/1220` (`21/1220 >= 1/61`) |
| `Wills n=100`, **40%** top-40 (mults of $101$ + $10^{20..50}$) | `0.8231 < 1` | `0.7924` | `1.37e-03 > 0` | `77/7575` (`77/7575 >= 1/101`) |
| `Wills n=100`, **45%** top-45 (mults of $101$ + $10^{30..50}$) | `0.9171 < 1` | `0.8913` | `8.81e-04 > 0` | `119/11110` (`119/11110 >= 1/101`) |
| `Wills n=30`, $a = 7$ congruence 6-block (**20%**, $r \le 10^{50}$) | `0.4625 < 1` | `0.3898` | `3.94e-03 > 0` | `351/1550` (`59/1550 >= 1/31`) |
| `Doubled Wills n=40`, **25%** top-10 (even/odd $r \le 10^{15}$) | `0.6676 < 1` | `0.4821` | `2.11e-03 > 0` | `31/2460` (`31/1230 >= 1/41`) |

---

## 6. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 explicitly preserves three boundaries:
1. **Lemma 3A Exact Sharpness (Check 6A):** At $r = 7, \delta = \frac{1}{11}, |I| = \frac{1 + 2\delta}{r}$, exact bad measure equals the Lemma 3A bound `4/77` with **zero slack**.
2. **Composite $2n+1$ Boundary (Check 6B):** At $n = 7$ ($2n+1 = 15$ composite), $V = (1, 5, 6, 7, 8, 11, 13)$ defeats every modulus $q \in [2, 16]$ (first winning at $q = 19$), showing that Theorem 1's 4-modulus proof genuinely requires $2n+1$ prime.
3. **Scattered Low-Height Replacement Boundary (Check 6C):** When $k = 5$ scattered deletions leave only $L = 1$ and the replacements are low-height near $n + 1$ (`{21..25}` at $n = 20$), Theorem 3B's union bound reaches `7.9788 > 1` — cleanly marking the boundary between our unbounded high-height replacement theorem (no upper cap on $R$, requires $H(R) > C n$ or congruence block $L$) and Dumitru–Nacu's bounded-height ($\le \frac{7}{3} n$) regime.
4. **Open Question:** Extending Theorem 1 effectively to all composite $2n + 1$ for every $n \ge 1$ (without compactness) and merging our unbounded-height replacement theorem (Theorem 3B) with arbitrary scattered deletions remain open targets.

---

## 7. Related Literature & Reproducibility

- **Bounded-Height & Finite-Checking LRC:** Bohman–Holzman–Kleitman (2001), Tao (2018), Bohman–Peng (2022), Pomerance (2023), Malikiosis–Santos–Schymura (2025), *Reflections and lonely runners* (`arXiv:2612.20846v1`, Dec 13, 2026), Dumitru–Nacu (*The lonely runner conjecture for speeds slightly above twice the number of runners*, `2612.01658v1` / Palomar, Dec 15–16, 2026).
- **Reproducible command (`1.44s`, 6/6 checks, 100% pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec17-bounded-2n-and-unbounded-wills-replacement-lrc/check_bounded_2n_and_unbounded_wills_lrc.py
  ```
