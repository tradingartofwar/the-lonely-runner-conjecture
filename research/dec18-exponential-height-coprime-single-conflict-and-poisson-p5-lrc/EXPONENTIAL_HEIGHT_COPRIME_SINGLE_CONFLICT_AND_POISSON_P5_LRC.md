# Universal Single-Conflict Primes, the Exponential-Height Pairwise-Coprime Theorem, and the $+\frac{1}{9}$ Poisson $P_5^{\mathrm{skip}}$ Margin

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1, 2, 3, and 4 (Analytic Proofs):** `HYPOTHESIS` — complete elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact `Fraction` verification (`python3 -W error`, zero floating-point trust in any inequality, polynomial identity, witness, or continuous Lebesgue quadrature bound) passing all `6/6` checks (`30.90s`) alongside all `25/25` existing repository unit tests (`1.458s`).
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973); Chebyshev's $\psi(x)$ / primorial bounds; Korsky (`hexagon:2611.01001v1`, Nov 2026) asymptotic Poisson $e^{-2C}$ intuition; Poliakova (`arXiv:2609.23952`, Sep 2026); and prior repository milestones (PR #65 degree-5 tuned-root $P_5^{\mathrm{skip}}$, PR #85 $C^1$ local notch excision, PR #86 unaligned $1/v^2$ tent bound, PR #88 high-GCD arc swallowing).
- **Unbounded All-Giant Case-2 Pairwise-Coprime Bridge:** `OPEN QUESTION` — proving analytic $5$-body Fourier non-resonance on $\mathbb{T} \setminus [-\eta_0, \eta_0]$ when $v_1 = C_n$ and $> \frac{n}{2}$ odd pairwise-coprime speeds sit in the intermediate window $(\frac{n-1}{n+1} C_n, 5 C_n)$ (isolated in Check 6).

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $n$ distinct positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, threshold $\delta = \frac{1}{n+1}$, bad sets $B_v := \{t \in \mathbb{T} : \|vt\| < \delta\}$, and $g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}$.

In PR #88, Universal GCD Arc-Swallowing proved full LRC purely analytically for high-GCD families (divisor lattices, all $3$-smooth sets $X \ge 18$, general $\mathcal{P}$-smooth sets, and hybrid smooth cores + adversarial tails), leaving **pairwise-coprime / low-GCD speed sets** ($\gcd(v_i, v_j) = 1$) as the exact dual regime. Here we resolve pairwise-coprime and single-conflict speed sets up to **exponential height** $\frac{n-1}{n+1} C_n \sim e^{n/2}$ (plus up to $\lfloor \frac{n-1}{2} \rfloor$ arbitrary unbounded giant speeds) by elementary number theory, and establish the universal **$+\frac{1}{9}$ Poisson survival margin** for degree-5 tuned-root $P_5^{\mathrm{skip}}$ paired with a single $C^1$ origin notch.

---

## 2. Theorem 1: Universal Single-Conflict Prime Theorem (`HYPOTHESIS`)

**Theorem 1.** Let $n \ge 2$, let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ be **any** speed set (no pairwise-coprimality assumption on the other $n - 1$ speeds!), and suppose there exists a prime $p \le n$ dividing **at most one** element of $V$. Write $v_1$ for that unique element (if any) and $p^a \| v_1$ ($a \ge 0$, with $a = 0$ if $p$ divides none). Then full LRC ($\delta = \frac{1}{n+1}$) holds unconditionally with an explicit 1-line rational witness in every one of the following cases:
1. $a = 0$: witness $t = \frac{1}{p}$.
2. $a \ge 1$ and $p^{a+1} \le n + 1$: witness $t = \frac{1}{p^{a+1}}$.
3. $a \ge 1$, $p^{a+1} > n + 1$, and $\max_{v \in V \setminus \{v_1\}} v \le 2\!\left(\frac{1}{p} - \frac{1}{n + 1}\right) v_1$: witness $t = \frac{1}{p} + \frac{1}{2 v_1}$.

### Proof of Theorem 1
1. If $p \nmid v$ for all $v \in V$, then $\|v / p\| \ge \frac{1}{p} > \frac{1}{n + 1}$ for all $v \in V$.
2. If $p^a \| v_1$ and $p^{a+1} \le n + 1$, then $p^{a+1} \nmid v_1$, and since $p \nmid v$ for all $v \in V \setminus \{v_1\}$, $p^{a+1} \nmid v$ for all $v \in V$. Thus $\|v / p^{a+1}\| \ge \frac{1}{p^{a+1}} \ge \frac{1}{n + 1}$ for all $v \in V$.
3. Put $t = \frac{1}{p} + \frac{1}{2 v_1}$. Since $p \mid v_1$, $\frac{v_1}{p} \in \mathbb{Z}$, so $v_1 t = \frac{v_1}{p} + \frac{1}{2} \equiv \frac{1}{2} \pmod 1$ and $\|v_1 t\| = \frac{1}{2} \ge \frac{1}{n + 1}$. For every $v \in V \setminus \{v_1\}$, $p \nmid v$ gives $\|v / p\| \ge \frac{1}{p}$, and the triangle inequality gives
   $$\|v t\| \ge \left\|\frac{v}{p}\right\| - \frac{v}{2 v_1} \ge \frac{1}{p} - \frac{v}{2 v_1} \ge \frac{1}{n + 1}. \qquad \square$$

---

## 3. Theorem 2: Exponential-Height Pairwise-Coprime Lonely Runner Theorem (`HYPOTHESIS`)

**Definition.** For every integer $n \ge 3$, define the **composite-and-small-prime LCM**
$$C_n := \operatorname{lcm}\!\Bigl(\{1, 2, \dots, n + 1\} \setminus \bigl\{\text{primes } p \in (\tfrac{n+1}{2},\, n + 1]\bigr\}\Bigr).$$
Note $\log C_n = \psi(n + 1) - (\theta(n + 1) - \theta(\frac{n+1}{2})) = \theta(\frac{n+1}{2}) + O(\sqrt{n}) \sim \frac{n}{2}$, so $C_n$ grows **exponentially** in $n$ (`360` at $n = 10$, `5,040` at $n = 20$, `1.081e+07` at $n = 30$, `1.124e+12` at $n = 50$, **`1.859e+22`** at $n = 100$).

**Theorem 2.** Let $n \ge 3$ and let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ be **any pairwise-coprime** speed set ($\gcd(v_i, v_j) = 1$ for all $i \ne j$).
1. *(Structural Dichotomy)* Either (Case 1) there exists $q \in \{2, 3, \dots, n + 1\}$ dividing **no** element of $V$ (so $t = \frac{1}{q}$ immediately certifies full LRC), **or** (Case 2) $V$ contains a unique even element $v_{\mathrm{even}} \in V$, every integer in $\{1, \dots, n+1\}$ that is composite or $\le \frac{n+1}{2}$ divides $v_{\mathrm{even}}$ — hence **$C_n \mid v_{\mathrm{even}}$** — and every other speed $v \in V \setminus \{v_{\mathrm{even}}\}$ is odd with all prime factors $> \frac{n + 1}{2}$.
2. *(Exponential-Height Full LRC)* Consequently, **every** pairwise-coprime speed set $V$ satisfying
   $$\max\bigl(V \setminus \{v_{\max}\}\bigr) \le \frac{n - 1}{n + 1}\, C_n$$
   (in particular, every pairwise-coprime set with $\max V \le \frac{n-1}{n+1} C_n$, and every set of $n$ distinct primes or prime powers of arbitrary height!) satisfies full LRC with an explicit 1-line witness: either $t = \frac{1}{q}$ ($q \le n+1$) or $t = \frac{1}{2} + \frac{1}{2 v_{\mathrm{even}}}$.

### Proof of Theorem 2
1. If some $q \in \{2, \dots, n + 1\}$ divides no $v \in V$, then $\|v / q\| \ge \frac{1}{q} \ge \frac{1}{n + 1}$ for all $v \in V$. Otherwise every $q \in \{2, \dots, n + 1\}$ divides some $v \in V$. Since $V$ is pairwise coprime, at most one element of $V$ is even; as $2 \in \{2, \dots, n+1\}$, there is a unique even $v_{\mathrm{even}} \in V$.
   - For every $m \in \{1, \dots, \lfloor \frac{n+1}{2} \rfloor\}$, $2m \in \{2, \dots, n+1\}$ is even, so $2m$ must divide $v_{\mathrm{even}}$; hence every $m \le \frac{n+1}{2}$ divides $v_{\mathrm{even}}$.
   - For every composite $q \in \{4, \dots, n+1\}$, $q$ has a prime factor $p \le \sqrt{n+1} \le \frac{n+1}{2}$ (valid for all $n \ge 3$), so $p \mid v_{\mathrm{even}}$. Since $\gcd(v, v_{\mathrm{even}}) = 1$ for all $v \ne v_{\mathrm{even}}$, $q$ cannot divide any other element of $V$, so $q \mid v_{\mathrm{even}}$.
   Taking least common multiples gives $C_n \mid v_{\mathrm{even}}$, and pairwise coprimality forces all prime factors of every $v \in V \setminus \{v_{\mathrm{even}}\}$ to exceed $\frac{n+1}{2}$.
2. If Case 2 holds, $v_{\mathrm{even}} \ge C_n$, so either $v_{\mathrm{even}} = v_{\max}$ (giving $\max_{v \ne v_{\mathrm{even}}} v \le \frac{n-1}{n+1} C_n \le \frac{n-1}{n+1} v_{\mathrm{even}}$) or $v_{\max} > v_{\mathrm{even}} \ge C_n$ (contradicting $\max(V \setminus \{v_{\max}\}) \le \frac{n-1}{n+1} C_n < C_n$!). Applying Theorem 1 (Branch 3 with $p = 2$, $2(\frac{1}{2} - \frac{1}{n+1}) = \frac{n-1}{n+1}$) gives the exact witness $t = \frac{1}{2} + \frac{1}{2 v_{\mathrm{even}}}$. (For primes or prime powers of arbitrary height, $C_n \mid v_{\mathrm{even}}$ is impossible for $n \ge 5$ since $6 \mid C_n$ has two distinct prime factors, so Case 1 always holds!) $\square$

---

## 4. Theorem 3: Unbounded-Height Pairwise-Coprime Hybrid Tent-Peeling (`HYPOTHESIS`)

**Theorem 3.** In Case 2 of Theorem 2 ($n \ge 3$, $v_1 = v_{\mathrm{even}} \ge C_n$), partition $V \setminus \{v_1\} = V_{\mathrm{med}} \sqcup V_{\mathrm{giant}}$ where every $v \in V_{\mathrm{med}}$ satisfies $v \le \frac{n - 1}{2(n + 1)} v_1$ and $|V_{\mathrm{giant}}| = k \le \lfloor \frac{n - 1}{2} \rfloor$. If the giant odd speeds satisfy
$$\sum_{v \in V_{\mathrm{giant}}} \left(\frac{v_1}{v}\right)^2 < \frac{(1 - 2\delta)(n + 1 - 2k)}{2},$$
then full LRC holds unconditionally with positive Lebesgue measure $g(V; \frac{1}{n+1}) > 0$ inside the safe interval $I_1 := \left(\frac{1}{2} + \frac{\delta}{v_1},\; \frac{1}{2} + \frac{1 - \delta}{v_1}\right)$.

**Proof.** On $I_1$ (length $L_1 = \frac{1 - 2\delta}{v_1}$), $v_1 t \in (\frac{v_1}{2} + \delta, \frac{v_1}{2} + 1 - \delta)$ (since $4 \mid v_1 \implies \frac{v_1}{2} \in \mathbb{Z}$), so $\|v_1 t\| > \delta$. For every odd $v \in V_{\mathrm{med}}$, $v t \equiv \frac{1}{2} + v(t - \frac{1}{2}) \pmod 1$ with $0 < v(t - \frac{1}{2}) < \frac{n - 1}{2(n+1)} = \frac{1}{2} - \delta$, so $\|v t\| > \delta$ everywhere on $I_1$. Applying PR #86 Theorem 2B (unaligned tent bound on $I_1$) to each $v \in V_{\mathrm{giant}}$ gives
$$\mathbb{E}_{w_{\mathrm{tent}, I_1}}[M_{V_{\mathrm{giant}}}] \le 2\delta k + \sum_{v \in V_{\mathrm{giant}}} \frac{2\delta(1 - 2\delta)}{(v L_1)^2} = \frac{2k}{n+1} + \frac{2\delta}{1 - 2\delta}\sum_{v \in V_{\mathrm{giant}}} \left(\frac{v_1}{v}\right)^2 < 1,$$
proving $g(V; \frac{1}{n+1}) > 0$ inside $I_1$. $\square$

---

## 5. Theorem 4: Exact $P_5^{\mathrm{skip}}$ Binomial Expansion & Universal $+\frac{1}{9}$ Survival Margin (`HYPOTHESIS`)

**Theorem 4.** For PR #65's degree-5 tuned-root Bonferroni polynomial $P_5^{\mathrm{skip}}(m) := \prod_{r \in \{1, 3, 4, 5, 6\}}(1 - \frac{m}{r})$:
1. *(Exact Binomial Basis)* For every real $m$,
   $$P_5^{\mathrm{skip}}(m) = 1 - \binom{m}{1} + \frac{14}{15}\binom{m}{2} - \frac{4}{5}\binom{m}{3} + \frac{3}{5}\binom{m}{4} - \frac{1}{3}\binom{m}{5}.$$
2. *(Exact All-$n \ge 6$ Survival Margin)* For $n$ independent Bernoulli($\frac{2}{n+1}$) indicators ($M_{\mathrm{ind}} \sim \operatorname{Bin}(n, \frac{2}{n+1})$),
   $$45(n + 1)^5\!\left(\mathbb{E}\bigl[P_5^{\mathrm{skip}}(M_{\mathrm{ind}})\bigr] - \frac{1}{9}\right) = 6 n^4 - 46 n^3 + 114 n^2 - 274 n + 40$$
   $$= 6(n - 6)^4 + 98(n - 6)^3 + 582(n - 6)^2 + 1310(n - 6) + 340 > 0 \qquad \text{for ALL } n \ge 6,$$
   with $\lim_{n \to \infty} \mathbb{E}[P_5^{\mathrm{skip}}(M_{\mathrm{ind}})] = \frac{1}{9}$ ($67\%$ wider than classical degree-5 Bonferroni $\frac{1}{15}$, sharp at $n = 5$ where $Q(5) = -480$). Consequently, for any speed set $V$ ($n \ge 6$) and arbitrary shifts $s \in \mathbb{T}^n$, if the $2$- to $5$-body correlation sum $\sum_{r=2}^5 c_r \sum_{|S|=r}(\mathbb{E}[\prod_{v \in S} B_v^{(s_v)}] - (2\delta)^r)$ exceeds $-\frac{1}{9}$, then $g(V, s; \frac{1}{n+1}) > 0$.

**Proof.** Both sides of (1) are degree-5 polynomials matching at $m = 0, 1, 2, 3, 4, 5$ ($1, 0, -\frac{1}{15}, 0, 0, 0$). Evaluating $\sum_{r=0}^5 c_r \binom{n}{r} (\frac{2}{n+1})^r - \frac{1}{9}$ over the common denominator $45(n + 1)^5$ yields the exact degree-4 numerator polynomial $Q(n) = 6n^4 - 46n^3 + 114n^2 - 274n + 40 = 6(n - 6)^4 + 98(n - 6)^3 + 582(n - 6)^2 + 1310(n - 6) + 340$, which is strictly positive for all $n \ge 6$. $\square$

---

## 6. Reproduced Pure-`int`/`Fraction` Certificates & Honest Boundary (`REPRODUCED` / `OPEN QUESTION`)

Running `python3 -W error research/dec18-exponential-height-coprime-single-conflict-and-poisson-p5-lrc/check_exponential_height_coprime_single_conflict_and_poisson_p5_lrc.py` certifies all `6/6` checks in `30.90s` (zero float trust), alongside `25/25` repo unit tests (`1.458s`):

| Check | Instance / Theorem | Exact Verified Certificate |
|---|---|---|
| **Check 1** (Thm 1) | `n = 50` high-GCD non-coprime single-conflict sets | All 3 branches certified (`1/5`, `1/8`, `64001/128000`, `27001/81000`) |
| **Check 2** (Thm 2) | Worst-case Case-2 pairwise-coprime sets (`n = 10..100`) | All `q = 2..n+1` defeated; 1-line `1/2 + 1/(2*C_n)` certified up to `C_100 = 1.859e+22` (23 digits!) |
| **Check 3** (Thm 3) | `n = 50` Case-2 Coprime + 24 giant prime powers up to `3.26e+63` | `sum (C_50/v)^2 = 9.801e-06 < 1.441` $\implies$ `E_tent <= 0.94118 < 1` + explicit witness in $I_1$! |
| **Check 4** (Thm 4) | Exact $P_5^{\mathrm{skip}}$ binomial + all-$n \ge 6$ polynomial proof | Exact identity verified `n = 6..1000` (sharp at `n = 5: Q(5) = -480`, `min = 0.111243 > 1/9`) |
| **Check 5A** (Thm 5) | `First 100 Primes {2..541}` (single $C^1$ origin notch, `98.50%` of $\mathbb{T}$) | **TRUE CONTINUOUS INTEGRAL** $\ge +0.04009 > 0$ (`zero_meas >= 0.0661`, `255,870` cells) |
| **Check 5B** (Thm 5) | `100 Primes >= 101` (single $C^1$ origin notch, `99.70%` of $\mathbb{T}$) | **TRUE CONTINUOUS INTEGRAL** $\ge +0.06373 > 0$ (`zero_meas >= 0.0900`, `272,722` cells) |
| **Check 6** (Boundary) | `n = 10` All-Giant Case-2 Monster (`C_10 = 360`, all 9 odd speeds in `[367, 407]`) | All `q = 2..11` & `1/2 + 1/(2*C_10)` fail; single origin notch (`99.25%` of $\mathbb{T}$) + $P_5^{\mathrm{skip}}$ proves **TRUE CONTINUOUS INTEGRAL** $\ge +0.08395 > 0$ (`zero_meas >= 0.1149`, `186,226` cells)! |

### Exact Remaining Open Bridge for Pairwise-Coprime Sets (`OPEN QUESTION`)
The **only** pairwise-coprime speed sets not yet settled purely analytically by Theorems 2 and 3 are Case-2 sets ($v_1 \ge C_n \sim e^{n/2}$) where **more than $\frac{n}{2}$** odd speeds exceed $\frac{n - 1}{n + 1} v_1$ (such as Check 6's Monster). Check 6 shows that even there, a single origin notch + $P_5^{\mathrm{skip}}$ yields a huge continuous positive integral (`+0.08395`, near the $+\frac{1}{9}$ Poisson limit). Proving an analytic $5$-body Fourier non-resonance bound on $\mathbb{T} \setminus [-\eta_0, \eta_0]$ for arbitrary unbounded Case-2 coprime sets is the exact remaining bridge to a completely unconditional all-height Pairwise-Coprime Lonely Runner Theorem.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-exponential-height-coprime-single-conflict-and-poisson-p5-lrc/check_exponential_height_coprime_single_conflict_and_poisson_p5_lrc.py
python3 -m unittest discover -s tests
```
