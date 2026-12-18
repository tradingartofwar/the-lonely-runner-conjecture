# PR #110: The $q$-Shifted Origin-Ratio Theorem, Exact $k_q = 1$ Divisibility-LCM Exponential Height Floor, and Second-Octave $\pm$-Pairing / $q = g p$ Sub-$50\%$ Kill Switches

- **Date:** 2026-12-18
- **Status (`CLAIM_STATUS.md`):**
  - Analytic proofs (Theorems 1, 1B, 2, 3 and Corollaries 2A, 3A, 3B): **`HYPOTHESIS`** (elementary self-contained proof candidates pending independent human review).
  - Exact pure-`int`/`Fraction` computational verifications (`Check 1`–`Check 6`, `0.39s` under `python3 -W error`, zero floating-point trust): **`REPRODUCED` / `OBSERVED`**.
  - Prior-art references (Wills 1967, Bienia–Goddyn–Gvozdjak–Sebő–Tarsi 1998, Barajas–Serra 2008, Beck–Everett 2026, PRs #70, #91, #105, #106, #107, #108, #109): **`LITERATURE` / `KNOWN`** (with repository PRs remaining open pending review).
  - Remaining simultaneous prime-covering / spread-ratio boundary: **`OPEN QUESTION`**.

---

## 1. Motivation & Role in the Unified Architecture

Across PRs #105–#109, the unified Hodge-dual zonotope program split the Lonely Runner Conjecture sharply at the $50\%$ collinearity boundary:
- Whenever no line carries $> n/2$ speeds ($m_{\max}(C) \le n/2$), shift-invariant $k$-D torus Barthe scaling and affine-invariant $M$-ellipsoid transfer (PRs #105, #107, audited in PR #108) certify full Shifted LRC without full spark.
- When a single common-divisor core $V_{\mathrm{div}}(g)$ dominates ($k^* = 1$, $s = 0$), PR #109 closed small-$g$ cores at arbitrarily large $\max A = 10^{1000}$ when the non-divisible tail is bounded by $|T| = O(\sqrt{n})$ (Parseval–Bernoulli, Thm 1) or satisfies $q_0 \mid p_v$ (Exact Zero-Error Tiling, Thm 2).

PR #109 Check 6 isolated two sharp remaining obstacles in the small-$g$, common-start ($s = 0$) regime:
1. **Interleaved, large-tail small-$g$ cores** (e.g., $g = 2$ with $\approx 40\%$ odd runners and multiples of $n + 1$ defeating PR #70 $\nu_{n+1}^*$, with $\max(V)/\min(V) > n$ defeating PR #91's $q = 1$ origin-ratio bound).
2. **Sub-$50\%$ small-prime cores** (e.g., $g = 3$ carrying $35\%$ of the runners, strictly below the $50\%$ majority threshold of PRs #105, #107, and #109).

This PR establishes three completely elementary, zero-induction, zero-$w_A$, exact rational-witness theorems that attack both obstacles directly and extract an exponential divisibility floor on any hypothetical counterexample:

| Result | Mechanism | What It Certifies / Forces |
| :--- | :--- | :--- |
| **Theorem 1 & 1B** | $q$-Shifted Origin-Ratio $t^*(q) = \frac{1}{q} + \frac{1}{(n+1)v_{\min}(q)}$ & $\tau_{\min}(q)$ Upgrade | Generalizes PR #91 from $q = 1$ to **all $q \in \{1, \dots, n\}$**; crushes interleaved $10^{50}$ bosses where $\max(V)/\min(V) \gg n$ and $(n+1) \mid v_0$. |
| **Theorem 2 & Cor 2A** | Exact $k_q = 1$ Divisibility-LCM vs. Blossoming Floor | If $|V_{\mathrm{div}}(q)| = 1$, any counterexample satisfies $\max(V) > (n + 1 - q)\,L_{\lfloor(n+1)/q\rfloor}$ ($> 3.068 \times 10^{23}$ at $n = 100, q = 2$); two-sided bracket on $k_p$. |
| **Theorem 3 & Cors 3A–3B** | Second-Octave $\pm$-Pairing ($q \in [n+2, 2n+1]$) & $q = gp$ Kill Switch | Every $1 < \gcd(v, q) < q$ runner kills **0** of $\varphi(q)$ reduced points; every coprime runner kills **at most 2** (paired via $\pm v \bmod q$). Certifies up to $\frac{p-1}{2} \approx \frac{n}{2}$ odd runners at $q = 2p$ AND **sub-$50\%$** cores ($35\%$ multiples of $3$ at $q = 3p$, $n = 100$)! Forces combined First+Second-Octave $\operatorname{lcm}(V_{\mathrm{even}}) \ge 2.324 \times 10^{40}$ at $n = 100, |V_{\mathrm{odd}}| = 20$. |

---

## 2. Notation & Conventions

Throughout, $n \ge 3$ is the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{\ge 1}$ satisfying $\gcd(V) = 1$, all starting at $0$, and $\delta = \frac{1}{n+1}$. For $x \in \mathbb{R}$, $\|x\|_{\mathbb{T}} = \min_{m \in \mathbb{Z}} |x - m|$. For any integer $q \ge 2$:
- $V_{\mathrm{div}}(q) := \{v \in V : q \mid v\}$, $k_q := |V_{\mathrm{div}}(q)|$, and $U_q := \{v / q : v \in V_{\mathrm{div}}(q)\}$.
- $V_{\mathrm{non}}(q) := \{v \in V : q \nmid v\} = V \setminus V_{\mathrm{div}}(q)$ (nonempty whenever $q \ge 2$ since $\gcd(V) = 1$).
- When $V_{\mathrm{div}}(q) \neq \emptyset$: $v_{\min}(q) := \min V_{\mathrm{div}}(q)$, $v_{\max}(q) := \max V_{\mathrm{div}}(q)$, and $M_{\mathrm{non}}(q) := \max V_{\mathrm{non}}(q)$.
- $L_m := \operatorname{lcm}(1, 2, \dots, m)$ for $m \ge 1$.
- $R_q := \{a / q : 1 \le a < q,\; \gcd(a, q) = 1\}$, with $|R_q| = \varphi(q)$.

---

## 3. Theorem 1 & Theorem 1B: The $q$-Shifted Origin-Ratio Theorem (`HYPOTHESIS`)

### Theorem 1 ($q$-Shifted Origin-Ratio Theorem)
Let $n \ge 3$, $q \in \{2, \dots, n\}$, and suppose $V_{\mathrm{div}}(q) \neq \emptyset$. Set
$$t^*(q) := \frac{1}{q} + \frac{1}{(n + 1) v_{\min}(q)}.$$
If
1. $\dfrac{v_{\max}(q)}{v_{\min}(q)} \le n$, and
2. $v_{\min}(q) \ge \max_{v \in V_{\mathrm{non}}(q)} \dfrac{v}{(n + 1)\|v / q\|_{\mathbb{T}} - 1}$,

then $\min_{v \in V} \|v\, t^*(q)\|_{\mathbb{T}} \ge \dfrac{1}{n + 1}$, so $\operatorname{LRC}(n)$ holds unconditionally for $V$ at the single explicit rational time $t^*(q)$.

In particular, since $\|v / q\|_{\mathbb{T}} \ge \frac{1}{q}$ for every $v \in V_{\mathrm{non}}(q)$ and $q \le n$, condition (2) is implied uniformly by
$$v_{\min}(q) \ge \frac{q}{n + 1 - q}\, M_{\mathrm{non}}(q).$$

#### Proof (3 lines)
- **Divisible runners ($v \in V_{\mathrm{div}}(q)$):** Write $v = q u$ with $u \in \mathbb{Z}_{\ge 1}$. Then
  $$v\, t^*(q) = u + \frac{v}{(n + 1) v_{\min}(q)} \equiv \frac{v}{(n + 1) v_{\min}(q)} \pmod{1}.$$
  By condition (1), $1 \le \frac{v}{v_{\min}(q)} \le n$, so $\frac{1}{n+1} \le \frac{v}{(n+1)v_{\min}(q)} \le \frac{n}{n+1} = 1 - \frac{1}{n+1}$. Hence $\|v\, t^*(q)\|_{\mathbb{T}} \ge \frac{1}{n+1}$.
- **Non-divisible runners ($v \in V_{\mathrm{non}}(q)$):** Since $q \nmid v$ and $q \le n$, we have $\|v / q\|_{\mathbb{T}} \ge \frac{1}{q} > \frac{1}{n+1}$, so $(n+1)\|v/q\|_{\mathbb{T}} - 1 \ge \frac{n+1-q}{q} > 0$. By the triangle inequality on $\mathbb{T}$ and condition (2),
  $$\|v\, t^*(q)\|_{\mathbb{T}} = \left\|\frac{v}{q} + \frac{v}{(n+1)v_{\min}(q)}\right\|_{\mathbb{T}} \ge \left\|\frac{v}{q}\right\|_{\mathbb{T}} - \frac{v}{(n+1)v_{\min}(q)} \ge \frac{1}{n+1}.$$
Thus every runner in $V = V_{\mathrm{div}}(q) \sqcup V_{\mathrm{non}}(q)$ is $\frac{1}{n+1}$-lonely at $t^*(q)$. $\square$

> **Why Theorem 1 beats PR #91 and PR #70 simultaneously:** At $q = 2$, the uniform condition is merely $\min V_{\mathrm{even}} \ge \frac{2}{n - 1} \max V_{\mathrm{odd}}$, permitting $V_{\mathrm{odd}}$ to be up to $\frac{n - 1}{2}\times$ **larger** than $\min V_{\mathrm{even}}$ and completely interleaved with $V_{\mathrm{even}}$ (zero scale gap, $\max(V)/\min(V) \gg n$), even when $(n + 1) \mid v$ for some $v \in V_{\mathrm{even}}$ (Check 1A–1B).

### Theorem 1B (General First-Lonely-Time $\tau_{\min}(q)$ Upgrade)
Suppose $q \in \{2, \dots, n\}$, $V_{\mathrm{div}}(q) \neq \emptyset$, and $\tau_0 > 0$ is **any** positive $\frac{1}{n+1}$-lonely time of $U_q = V_{\mathrm{div}}(q) / q$, i.e., $\min_{u \in U_q} \|u \tau_0\|_{\mathbb{T}} \ge \frac{1}{n+1}$. If
$$\tau_0 \le \min_{v \in V_{\mathrm{non}}(q)} \frac{q\bigl(\|v / q\|_{\mathbb{T}} - \frac{1}{n+1}\bigr)}{v}$$
(in particular, if $M_{\mathrm{non}}(q) \le \dfrac{n + 1 - q}{(n + 1)\,\tau_0}$), then $t := \dfrac{1}{q} + \dfrac{\tau_0}{q}$ satisfies $\min_{v \in V} \|v t\|_{\mathbb{T}} \ge \dfrac{1}{n+1}$.

#### Proof
For $v = q u \in V_{\mathrm{div}}(q)$, $v t = u + u\tau_0 \equiv u\tau_0 \pmod{1}$, so $\|v t\|_{\mathbb{T}} = \|u\tau_0\|_{\mathbb{T}} \ge \frac{1}{n+1}$. For $v \in V_{\mathrm{non}}(q)$, $\|v t\|_{\mathbb{T}} \ge \|v / q\|_{\mathbb{T}} - \frac{v \tau_0}{q} \ge \frac{1}{n+1}$ directly by the hypothesis on $\tau_0$ (and $\frac{1}{q} - \frac{M_{\mathrm{non}}(q)\tau_0}{q} \ge \frac{1}{n+1} \iff M_{\mathrm{non}}(q) \le \frac{n+1-q}{(n+1)\tau_0}$). Setting $\tau_0 = \frac{1}{(n+1)\min U_q} = \frac{q}{(n+1)v_{\min}(q)}$ recovers Theorem 1. $\square$

---

## 4. Theorem 2 & Corollary 2A: Exact $k_q = 1$ Divisibility-LCM Exponential Height Floor (`HYPOTHESIS`)

### Lemma 2.1 (First-Octave Divisibility-LCM Law)
Let $V$ be any counterexample to $\operatorname{LRC}(n)$ ($n \ge 3$) and let $q \in \{2, \dots, n\}$. Then
$$q\, L_{\lfloor (n + 1) / q \rfloor} \;\Big|\; \operatorname{lcm}\bigl(V_{\mathrm{div}}(q)\bigr),$$
equivalently $L_{\lfloor (n + 1) / q \rfloor} \mid \operatorname{lcm}(U_q)$. In particular, $k_q = |V_{\mathrm{div}}(q)| \ge 1$ for every $q \in \{2, \dots, n + 1\}$.

#### Proof
For any integer $m \in \{1, 2, \dots, \lfloor (n+1)/q \rfloor\}$, set $r := q m \le n + 1$ and evaluate at $t = 1/r$. Every runner $v \in V$ with $r \nmid v$ satisfies $\|v / r\|_{\mathbb{T}} \ge \frac{1}{r} \ge \frac{1}{n+1}$. Since $V$ is a counterexample, $t = 1/r$ is not $\frac{1}{n+1}$-lonely, so there exists $v \in V$ with $r = q m \mid v$. Then $v \in V_{\mathrm{div}}(q)$ and $m \mid (v/q) \in U_q$. Since this holds for every $1 \le m \le \lfloor (n+1)/q \rfloor$, we obtain $L_{\lfloor (n+1)/q \rfloor} \mid \operatorname{lcm}(U_q)$, i.e., $q\, L_{\lfloor (n+1)/q \rfloor} \mid \operatorname{lcm}(V_{\mathrm{div}}(q))$. $\square$

### Theorem 2 (Exact $k_q = 1$ Divisibility-LCM vs. Blossoming Exponential Height Floor)
Let $V$ be any counterexample to $\operatorname{LRC}(n)$ ($n \ge 3$) and let $q \in \{2, \dots, n\}$. If $k_q = |V_{\mathrm{div}}(q)| = 1$ with $V_{\mathrm{div}}(q) = \{v_0\}$, then
$$q\, L_{\lfloor (n + 1) / q \rfloor} \;\le\; v_0 \;<\; \frac{q}{n + 1 - q}\, M_{\mathrm{non}}(q),$$
and therefore
$$\max(V) \;\ge\; M_{\mathrm{non}}(q) \;>\; (n + 1 - q)\, L_{\lfloor (n + 1) / q \rfloor}.$$

#### Proof
Since $V_{\mathrm{div}}(q) = \{v_0\}$ has cardinality $1$, Lemma 2.1 gives $q\, L_{\lfloor (n+1)/q \rfloor} \mid v_0$, hence $v_0 \ge q\, L_{\lfloor (n+1)/q \rfloor}$. Simultaneously, $v_{\max}(q) / v_{\min}(q) = v_0 / v_0 = 1 \le n$, so hypothesis (1) of Theorem 1 holds automatically. Since $V$ is a counterexample, Theorem 1's uniform hypothesis (2) must fail: $v_0 < \frac{q}{n + 1 - q} M_{\mathrm{non}}(q)$. Combining the two inequalities yields $M_{\mathrm{non}}(q) > (n + 1 - q)\, L_{\lfloor (n+1)/q \rfloor}$. $\square$

### Corollary 2A (Two-Sided Divisibility-Multiplicity Bracket)
Let $V$ be any counterexample to $\operatorname{LRC}(n)$ ($n \ge 3$) with $H := \max V_{\mathrm{div}}(q) \le \max(V)$. For every $q \in \{2, \dots, n\}$,
$$\left(\frac{H}{q}\right)^{k_q} \;\ge\; \prod_{u \in U_q} u \;\ge\; \operatorname{lcm}(U_q) \;\ge\; L_{\lfloor (n + 1) / q \rfloor},$$
so $k_q \ge \left\lceil \dfrac{\ln L_{\lfloor (n + 1) / q \rfloor}}{\ln(H / q)} \right\rceil$ (whenever $H > q$). If in addition $V$ is a **minimal counterexample** to $\operatorname{LRC}(n)$ (so $\operatorname{LRC}(m)$ holds for all $m < n$) and $p \le \frac{n+1}{2}$ is prime, combining with PR #106 Corollary 2A (prime fiber-pigeonhole: $k_p \le n - p$) gives the exact two-sided bracket:
$$\left\lceil \frac{\ln L_{\lfloor (n + 1) / p \rfloor}}{\ln(H / p)} \right\rceil \;\le\; k_p \;\le\; n - p.$$

---

## 5. Theorem 3 & Corollaries 3A–3B: Second-Octave $\pm$-Pairing Obstruction & $q = g p$ Sub-$50\%$ Kill Switch (`HYPOTHESIS`)

### Theorem 3 (Second-Octave $\pm$-Pairing Obstruction)
Let $n \ge 3$ and let $q$ be any integer in the **second octave**
$$n + 2 \;\le\; q \;\le\; 2n + 1$$
such that $q \nmid v$ for all $v \in V$. Consider the $\varphi(q)$ reduced rational times $R_q = \{a / q : 1 \le a < q,\; \gcd(a, q) = 1\}$. Then:
1. **(Exact $0$-Hit Law for Partial Divisors):** Every $v \in V$ with $1 < \gcd(v, q) < q$ satisfies $\|v \cdot (a/q)\|_{\mathbb{T}} \ge \frac{2}{q} > \frac{1}{n+1}$ for **all** $a/q \in R_q$, hence kills **0** points of $R_q$.
2. **(Exact $2$-Hit $\pm$-Pairing Law for Coprime Runners):** Every $v \in V$ with $\gcd(v, q) = 1$ kills **exactly 2** points of $R_q$, namely $a \equiv \pm v^{-1} \pmod{q}$. In particular, any two coprime runners with $v_i \equiv \pm v_j \pmod{q}$ kill the **exact same pair** of points in $R_q$.
3. **(Exact Witness Count):** Letting $U_q^{\pm}(V)$ denote the number of distinct unordered sign-classes $\{\pm v \bmod q\}$ among $\{v \in V : \gcd(v, q) = 1\}$, the set $R_q$ contains at least
   $$\varphi(q) - 2\, U_q^{\pm}(V)$$
   exact $\frac{1}{n+1}$-lonely witnesses for $V$. Hence $U_q^{\pm}(V) < \dfrac{\varphi(q)}{2}$ certifies $\operatorname{LRC}(n)$ unconditionally with at least $2$ explicit witnesses of denominator $q$.

#### Proof
Because $n + 2 \le q \le 2n + 1$, we have strict inequalities on both sides:
$$\frac{1}{q} \;<\; \frac{1}{n + 1} \;=\; \delta \;<\; \frac{2}{q}.$$
Fix $v \in V$ (so $q \nmid v$) and let $g = \gcd(v, q) \in \{1, \dots, q - 1\}$.
- **Case 1 ($1 < g < q$):** Write $v = g v'$ and $q = g q'$ with $q' \ge 2$ and $\gcd(v', q') = 1$. For any $a$ with $\gcd(a, q) = 1$, we have $\gcd(a, q') = 1$, so $q' \nmid v' a$. Thus $\frac{v a}{q} = \frac{v' a}{q'} \notin \mathbb{Z}$, giving $\|v a / q\|_{\mathbb{T}} \ge \frac{1}{q'} = \frac{g}{q} \ge \frac{2}{q} > \delta$.
- **Case 2 ($g = 1$):** Multiplication by $v$ is a bijection on $(\mathbb{Z}/q\mathbb{Z})^\times$. For $r \in \{1, \dots, q - 1\}$, $\|r / q\|_{\mathbb{T}} = \frac{\min(r, q - r)}{q} < \delta$ holds if and only if $\min(r, q - r) = 1$, i.e., $r \equiv \pm 1 \pmod q$ (using $\frac{1}{q} < \delta < \frac{2}{q}$). Since $q \ge n + 2 \ge 5$, $+1 \not\equiv -1 \pmod q$ and $\gcd(\pm 1, q) = 1$, so $v a \equiv \pm 1 \pmod q$ has exactly two solutions $a \equiv \pm v^{-1} \pmod q$ in $(\mathbb{Z}/q\mathbb{Z})^\times$, depending only on $\{\pm v \bmod q\}$.

Counting the surviving elements of $R_q$ yields $|R_q \cap G(V; \delta)| \ge \varphi(q) - 2 U_q^{\pm}(V)$, and since $\varphi(q)$ is even for all $q \ge 3$, $U_q^{\pm}(V) < \varphi(q)/2$ implies $\varphi(q) - 2 U_q^{\pm}(V) \ge 2$. $\square$

### Corollary 3A (Second-Octave $q = g p$ Kill Switch — Including Sub-$50\%$ Cores & Combined First+Second-Octave Primorial Floor)
Let $g \ge 2$ be prime and let $p \neq g$ be any prime satisfying $\dfrac{n + 1}{g} < p \le \dfrac{2n + 1}{g}$ (so $q := g p \in [n + 2, 2n + 1]$ and $\varphi(gp) = (g - 1)(p - 1)$). If $g p \nmid v$ for all $v \in V$:
1. Every $v \in V_{\mathrm{div}}(g)$ satisfies $1 < \gcd(v, gp) < gp$ and kills **0** points of $R_{gp}$.
2. If $|V_{\mathrm{non}}(g)| < \dfrac{(g - 1)(p - 1)}{2}$ (equivalently, $|V_{\mathrm{div}}(g)| > n - \dfrac{(g - 1)(p - 1)}{2} \approx \dfrac{n}{g}$ as $p \to \frac{2n+1}{g}$), then $\operatorname{LRC}(n)$ holds unconditionally with at least $(g - 1)(p - 1) - 2|V_{\mathrm{non}}(g)| \ge 2$ exact witnesses in $R_{gp}$, with **zero dependence on $w_A$, $\max A$, or $\operatorname{LRC}(m)$ induction**.
3. **(Bertrand $g = 2$ Combined First+Second-Octave Floor):** At $g = 2$, on any counterexample $V$ to $\operatorname{LRC}(n)$ with $|V_{\mathrm{odd}}| = r$, combining Lemma 2.1 (First Octave: $2\, L_{\lfloor(n+1)/2\rfloor} \mid \operatorname{lcm}(V_{\mathrm{even}})$) with Corollary 3A (Second Octave: $2p \mid \operatorname{lcm}(V_{\mathrm{even}})$ for every prime $p \in (\max(\frac{n+1}{2}, 2r + 1), n]$) forces:
   $$2 \cdot L_{\lfloor (n + 1) / 2 \rfloor} \cdot \prod_{\substack{\max\!\left(\frac{n+1}{2},\, 2r + 1\right) < p \le n \\ p \text{ prime}}} p \;\;\Big|\;\; \operatorname{lcm}(V_{\mathrm{even}}).$$
   In particular, whenever $|V_{\mathrm{odd}}| \le \frac{n - 1}{4}$, the two octaves glue seamlessly with zero gap, forcing $2 \prod_{p \le n} p \mid \operatorname{lcm}(V_{\mathrm{even}})$ (exponential growth $e^{(1 - o(1)) n}$).

> **Breaking the $50\%$ Barrier (`Check 5B`):** At $g = 3, n = 100, p = 67$ ($q = 201 = 2n + 1$, $\varphi(201) = 132$), $\frac{\varphi(201)}{2} = 66$. Thus **only $35$ multiples of $3$ ($35\%$ — strictly sub-$50\%$!)** avoiding $201$, paired with $65$ chaotic non-multiples of $3$ up to $10^{50}$, immediately trigger $26$ exact $\frac{1}{101}$-lonely witnesses in $R_{201}$!

### Corollary 3B (Prime $q = 2n + 1$ $\pm$-Distinctness Rigidity)
If $q = 2n + 1$ is prime and $(2n + 1) \nmid v$ for all $v \in V$, then $\frac{\varphi(q)}{2} = n$. Hence **any single $\pm$-collision** $v_i \equiv \pm v_j \pmod{2n + 1}$ ($i \neq j$) forces $U_{2n+1}^{\pm}(V) \le n - 1 < n$ and certifies $\operatorname{LRC}(n)$ immediately with at least $2$ exact witnesses in $R_{2n+1}$. Equivalently, any counterexample avoiding multiples of $2n + 1$ must occupy all $n$ unordered residue pairs $\{\pm 1, \pm 2, \dots, \pm n\} \pmod{2n + 1}$ bijectively.

---

## 6. Exact Computational Verification (`REPRODUCED` / `OBSERVED`)

Run command (zero floating-point trust in assertions; strict warnings enabled):
```bash
python3 -W error research/dec18-q-shifted-origin-lcm-floor-and-second-octave-bertrand-lrc/check_q_shifted_origin_lcm_floor_and_second_octave_bertrand_lrc.py
```

| Check | Scope & Exact Result (`0.39s` total) |
| :--- | :--- |
| **Check 1 (Thm 1)** | **1A ($q=2, n=20$, interleaved, $\max/\min = 50 > 20$, $21 \mid v_0$):** Defeats PR #91, PR #70 $\nu_{21}^*$, PR #105, PR #107, yet $t^*(2) = \frac{1}{2} + \frac{1}{21 \cdot 1000020}$ certifies $\min \|v t^*\|_{\mathbb{T}} = 0.047619 \ge 1/21$. **1B ($q = 3, 5, n = 24$, ALL-$10^{50}$ interleaved, $\max/\min > 100 > 24$):** Certified at $t^*(q)$ with $\min \|v t^*\|_{\mathbb{T}} = 0.040000 \ge 1/25$. |
| **Check 2 (Thm 1B)** | $U_2 = \{100, 200, 300, 400, 1100\}$ (ratio $11 > 10$, basic $t^*(2)$ fails with distance $0$): $\tau_0 = 1/1000$ certifies $V_{\mathrm{even}} \cup \{101, 251, 401, 607, 811\}$ at $t = 1001/2000$ ($\min = 0.09450 \ge 1/11$). |
| **Check 3 (Thm 2 & Cor 2A)** | Exact $k_2 = 1$ height floors: $n=10 \Rightarrow > 540$; $n=20 \Rightarrow > 4.788 \times 10^4$; $n=40 \Rightarrow > 9.079 \times 10^9$; $n=100 \Rightarrow > 3.068 \times 10^{23}$ ($k_3=1 \Rightarrow > 1.415 \times 10^{16}$). At $H = n^3$: $k_2 \in [4, 98]$ at $n = 100$. Direct $n=10$ check certifies $v_0 = 120$ with $V_{\mathrm{odd}} \le 539$ at $t = 661/1320$. |
| **Check 4 (Thm 3 & Cor 3B)** | **4A:** Exhaustively verified $0$-hit law (`362/362` partial-gcd $v$) and exact $2$-hit $\pm$-pairing law (`618/618` coprime $v$) across ALL $q = 6 \dots 45$. **4B:** $n=20, q=41$, ALL-$10^{50}$ speeds with one $\pm$-collision mod $41$ ($U_{41}^{\pm} = 19 < 20$) certifies $2$ exact witnesses (e.g., $t = 2/41$). |
| **Check 5 (Cor 3A)** | **5A ($g=2, n=40, p=37, q=74$):** $23$ chaotic even speeds up to $10^{50}$ + $17$ odd speeds ($42.5\%$ odd!) $\implies 0$ hits from every even speed, $10$ exact $1/41$-lonely witnesses (e.g., $t = 1/74$). **5B ($g=3$ SUB-$50\%$, $n=100, p=67, q=201$):** ONLY $35$ multiples of $3$ ($35\%$) + $65$ chaotic non-multiples $\implies 0$ hits from every multiple of $3$, $26$ exact $1/101$-lonely witnesses (e.g., $t = 2/201$). |
| **Check 6 (Boundary)** | Combined First+Second-Octave $\operatorname{lcm}(V_{\mathrm{even}})$ floor: $n=40, |V_{\mathrm{odd}}|=10 \Rightarrow \ge 3.562 \times 10^{14}$; $n=100, |V_{\mathrm{odd}}|=20 \Rightarrow \ge 2.324 \times 10^{40}$. |

---

## 7. Honest Remaining Boundaries (`OPEN QUESTION`)

1. **Simultaneous Prime-Covering & Large Spread-Ratio Core:** A hypothetical counterexample with a small-$g$ core (e.g., $g = 2$ with $|V_{\mathrm{odd}}| = r < (n-1)/2$) can evade both Theorem 1 and Corollary 3A only if $V_{\mathrm{even}}$ **simultaneously** (i) contains a multiple of $2p$ for every prime $p \in (\max(\frac{n+1}{2}, 2r+1), n]$ (forcing $\operatorname{lcm}(V_{\mathrm{even}}) \ge 2 L_{\lfloor(n+1)/2\rfloor} \prod p$), (ii) has spread ratio $v_{\max}(2)/v_{\min}(2) > n$ (or $v_{\min}(2) < \frac{2}{n-1} M_{\mathrm{non}}(2)$), and (iii) resists PR #105/#107/#109 periodic coupling and DP-DS.
2. **Third-Octave ($q \in [2n+2, 3n+2]$) & Multi-Octave Weighted Sieves:** In the second octave, each coprime runner kills at most $2$ points; in the third octave ($\frac{2}{q} < \delta < \frac{3}{q}$), every $g = \gcd(v, q) \ge 3$ runner still kills $0$ points while $g = 2$ kills at most $2$ points and $g = 1$ kills at most $4$ points. Extending the $\pm$-pairing / partial-gcd zero-hit accounting to higher octaves and combining with PR #70's weighted discrete Ramanujan–Totient measures $\nu_q^*$ is an immediate open direction.
3. **Relation to Literature (`LITERATURE`):** The classical $t = 1/q$ divisibility forcing for $q \le n+1$ (Lemma 2.1's base step) and prime-denominator tests are classical folklore in Lonely Runner (cf. Wills 1967, Bienia et al. 1998, Barajas–Serra 2008). Theorem 1's $q$-shifted origin-ratio formula, Theorem 2's coupling of Lemma 2.1 with Theorem 1 to force exponential height at $k_q = 1$, and Theorem 3 / Corollary 3A's partial-gcd zero-hit + $\pm$-pairing accounting across $q = gp \in [n+2, 2n+1]$ are formulated here as self-contained `HYPOTHESIS` candidates pending independent literature cross-check and human review.
