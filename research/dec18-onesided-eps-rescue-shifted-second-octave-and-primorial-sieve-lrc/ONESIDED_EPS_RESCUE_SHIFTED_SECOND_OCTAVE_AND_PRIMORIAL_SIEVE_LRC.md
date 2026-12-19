# PR #111: One-Sided $\varepsilon$-Rescue, Shifted Second-Octave $q = 2p$ Kill Switch, Universal Multi-Octave Partial-GCD Formula, and the $P_r$-Primorial Octave Sieve

- **Date:** 2026-12-18
- **Status (`CLAIM_STATUS.md`):**
  - Analytic proofs (Theorems 1, 2, 3 and Corollaries 1A, 1B, 2A, 2B, 3A): **`HYPOTHESIS`** (elementary self-contained proof candidates pending independent human review).
  - Exact pure-`int`/`Fraction` computational verifications (`Check 1`–`Check 6`, `0.41s` under `python3 -W error`, zero floating-point trust): **`REPRODUCED` / `OBSERVED`**.
  - Prior-art references (Wills 1967, Bienia–Goddyn–Gvozdjak–Sebő–Tarsi 1998, Barajas–Serra 2008, Mertens 1874, PRs #70, #91, #96–#99, #105–#110): **`LITERATURE` / `KNOWN`** (with repository PRs remaining open pending review).
  - Remaining simultaneous small-prime-dense / multi-octave / large-spread boundary: **`OPEN QUESTION`**.

---

## 1. Motivation & Role in the Unified Architecture

PR #110 introduced the $q$-Shifted Origin-Ratio Theorem (Theorem 1) and the unshifted Second-Octave $\pm$-Pairing Law on $R_q = \{a/q : \gcd(a, q) = 1\}$ for $q \in [n + 2, 2n + 1]$ (Theorem 3). That left two crisp open boundaries (PR #110 §7):
1. **The $q \mid v$ barrier in the Second Octave:** In PR #110 Theorem 3, even a single speed $v_0$ divisible by $q = 2p$ killed all $\varphi(2p)$ points of $R_{2p}$ simultaneously ($0$ witnesses).
2. **Higher octaves ($j \ge 3$) & prime-rich / coprime-rich regimes:** Unshifted Second-Octave $R_q$ loses $2$ points per coprime runner, so on coprime-rich sets without $\pm$-collisions, $2n > \varphi(q)$ across the entire second octave.

This PR resolves both directions simultaneously with three completely elementary, zero-induction, zero-$w_A$, exact rational-witness theorems:

| Result | Mechanism | What It Certifies / Unlocks |
| :--- | :--- | :--- |
| **Theorem 1 & Cors 1A–1B** | **One-Sided $\varepsilon$-Rescue** on $R_q + \varepsilon$ ($q \in [n+2, \lfloor \frac{3(n+1)}{2}\rfloor]$) | Halves the coprime kill rate from **$2$ to $1$** inside the rescue window $I_{\mathrm{res}}(q, n)$ (aspect ratio $\Lambda(q, n) = \frac{2(n+1)-q}{q-(n+1)}$), caps arbitrary $10^{1000}$ outliers at **$\le 3$ hits**, certifies **outlier-tolerant dyadic bands** (`Cor 1A`, defeating PR #91, DP-DS, and PR #99), AND **closes PR #110 Check 6's $2p \mid v_0$ boundary** (`Cor 1B`: all $V_{\mathrm{div}}(2p)$ + small evens kill $0$ points on $R_{2p} + \varepsilon$!). |
| **Theorem 2 & Cors 2A–2B** | **Universal Multi-Octave Partial-GCD Formula** & **$P_r$-Primorial Octave Sieve** | Exact hit count $H_q(v) = \frac{\varphi(q)}{\varphi(q/g)} \cdot 2\phi_{q/g}\!\bigl(\lfloor\frac{q-1}{g(n+1)}\rfloor\bigr)$ across **all octaves $j \ge 1$**. When $P_r \mid q \le p_{r+1}(n+1)$, coprime runners still kill **only $2$ points** up to the $p_{r+1}$-th octave, achieving $C_r = \frac{p_{r+1}}{2}\prod_{i=1}^r(1 - 1/p_i) \to \infty$ (crossing **$1$ at $r = 4, P_4 = 210, C_4 = \frac{44}{35} = 1.25714 > 1$**). Elementary 5-line $7$-smooth proof certifies all coprime-to-$210$ sets (plus small-composite tolerance) for **every $n \ge 76$**; `Cor 2B` proves $2^2 \mid q$ shields $g = 2$ at $4$ hits. |
| **Theorem 3 & Cor 3A** | **Universal Exact $R_q$ Union Bound** & **Third-Octave $q = 2p$ Universal $2$-Hit Law** | Because $q = 2p$ is even, $k = 2$ is skipped in the **third octave** ($p \in (n+1, \frac{3(n+1)}{2}]$): BOTH coprime odds and evens ($2p \nmid v$) kill **at most $2$ points** while $p \mid v$ kills **$0$**, certifying whenever $U_p^{\pm}(V_{\mathrm{even}}/2) + U_{2p}^{\pm}(V_{\mathrm{odd}}^{\mathrm{cop}}) < \frac{p - 1}{2} \approx \frac{3}{4} n$. |

---

## 2. Notation & Conventions

Throughout, $n \ge 3$ is the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{\ge 1}$ satisfying $\gcd(V) = 1$, all starting at $0$, and $\delta := \frac{1}{n+1}$. For $x \in \mathbb{R}$, $\|x\|_{\mathbb{T}} := \min_{m \in \mathbb{Z}} |x - m|$. For any integer $q \ge 2$:
- $R_q := \{a / q : 1 \le a < q,\; \gcd(a, q) = 1\}$ has cardinality $|R_q| = \varphi(q)$, and $R_q + \varepsilon := \{a/q + \varepsilon : a/q \in R_q\}$.
- $V = V_{\mathrm{div}}(q) \sqcup V_{\mathrm{part}}(q) \sqcup V_{\mathrm{cop}}(q)$, where $V_{\mathrm{div}}(q) = \{v \in V : q \mid v\}$, $V_{\mathrm{part}}(q) = \{v \in V : 1 < \gcd(v, q) < q\}$, and $V_{\mathrm{cop}}(q) = \{v \in V : \gcd(v, q) = 1\}$.
- For integers $m \ge 0$ and $q' \ge 2$, $\phi_{q'}(m) := |\{1 \le k \le m : \gcd(k, q') = 1\}|$ (with $\phi_{q'}(0) = 0$).
- $P_r := \prod_{i=1}^r p_i$ denotes the $r$-th primorial ($P_1 = 2, P_2 = 6, P_3 = 30, P_4 = 210, \dots$), where $p_1 < p_2 < \dots$ are the primes.

---

## 3. Theorem 1 & Corollaries 1A–1B: One-Sided $\varepsilon$-Rescue & Shifted Second-Octave Sieve (`HYPOTHESIS`)

### Theorem 1 (One-Sided $\varepsilon$-Rescue Theorem)
Let $n \ge 3$, let $q$ be any integer satisfying
$$n + 2 \;\le\; q \;\le\; \left\lfloor \frac{3(n + 1)}{2} \right\rfloor,$$
and fix any shift $\varepsilon > 0$. Define the **One-Sided Rescue Window**
$$I_{\mathrm{res}}(q, n) := \left[\frac{1}{n + 1} - \frac{1}{q},\;\; \frac{2}{q} - \frac{1}{n + 1}\right] \subset \left(0, \frac{1}{2}\right),$$
which is nonempty because $q \le \frac{3(n+1)}{2}$ (with endpoint aspect ratio $\Lambda(q, n) := \dfrac{2(n + 1) - q}{q - (n + 1)} \ge 1$). Partition $V_{\mathrm{cop}}(q) = V_{\mathrm{res}} \sqcup V_{\mathrm{low}} \sqcup V_{\mathrm{out}}$ where:
- $V_{\mathrm{res}} := \{v \in V_{\mathrm{cop}}(q) : (v\varepsilon \bmod 1) \in I_{\mathrm{res}}(q, n) \cup (1 - I_{\mathrm{res}}(q, n))\}$,
- $V_{\mathrm{low}} := \{v \in V_{\mathrm{cop}}(q) \setminus V_{\mathrm{res}} : \|v\varepsilon\|_{\mathbb{T}} < \frac{1}{n+1} - \frac{1}{q}\}$,
- $V_{\mathrm{out}} := V_{\mathrm{cop}}(q) \setminus (V_{\mathrm{res}} \cup V_{\mathrm{low}})$.

Then on the shifted grid $R_q + \varepsilon$ (of size $\varphi(q)$):
1. **(Exact $1$-Hit Rescue Law):** Every $v \in V_{\mathrm{res}}$ kills **exactly $1$** point of $R_q + \varepsilon$ (cutting the $\varepsilon = 0$ kill rate in half!).
2. **(Low-Shift Law):** Every $v \in V_{\mathrm{low}}$ kills **at most $2$** points of $R_q + \varepsilon$.
3. **(Arbitrary-Height Universal $3$-Hit Law):** Every $v \in V_{\mathrm{out}}$ (regardless of how huge $v$ is!) kills **at most $3$** points of $R_q + \varepsilon$.
4. **(Partial-Divisor Law):** Every $v \in V_{\mathrm{part}}(q)$ with $g = \gcd(v, q)$ kills **$0$** points of $R_q + \varepsilon$ whenever $\|v\varepsilon\|_{\mathbb{T}} \le \frac{g}{q} - \frac{1}{n+1}$, and at most $\dfrac{\varphi(q)}{\varphi(q/g)} \left\lceil \dfrac{2 q}{g(n + 1)} \right\rceil$ points unconditionally.
5. **(Multiple-of-$q$ Excision Law):** Every $v \in V_{\mathrm{div}}(q)$ kills **$0$** points of $R_q + \varepsilon$ whenever $\|v\varepsilon\|_{\mathbb{T}} \ge \frac{1}{n+1}$.

#### Proof
Set $\delta = \frac{1}{n+1}$ and note $q \ge n + 2 \ge 5$, so $\frac{1}{q} < \delta \le \frac{3}{2q} < \frac{2}{q}$.
- **Claim (5):** For $v \in V_{\mathrm{div}}(q)$, $v(\frac{a}{q} + \varepsilon) \equiv v\varepsilon \pmod 1$ for every $a$, so $\|v(\frac{a}{q} + \varepsilon)\|_{\mathbb{T}} = \|v\varepsilon\|_{\mathbb{T}} \ge \delta$ uniformly across all $R_q + \varepsilon$.
- **Claim (3) & universal half of (4):** For any $v$ with $g = \gcd(v, q) < q$, let $q' = q / g$ and $v' = v / g$. As $a$ ranges over $(\mathbb{Z}/q\mathbb{Z})^\times$, $r \equiv v' a \pmod{q'}$ hits every element of $(\mathbb{Z}/q'\mathbb{Z})^\times$ exactly $\frac{\varphi(q)}{\varphi(q')}$ times. Writing $\theta = v\varepsilon \bmod 1$, the condition $\|\frac{r}{q'} + \theta\|_{\mathbb{T}} < \delta$ places $r$ inside an open interval of length $2 q' \delta = \frac{2q}{g(n+1)}$ modulo $q'$. An open interval $(A, B) \subset \mathbb{R}$ of length $L > 0$ contains at most $\lceil L \rceil$ integers (since $\lceil L \rceil + 1$ consecutive integers span length $\lceil L \rceil \ge L$). Thus at most $\lceil \frac{2q}{g(n+1)} \rceil$ residues $r \in \{0, \dots, q' - 1\}$ are hit; at $g = 1$, $L = \frac{2q}{n+1} \le 3$, yielding at most $\mathbf{3}$ hits for every $\theta \in \mathbb{R}$.
- **Zero-hit half of (4):** For $1 < g < q$, every $r \in (\mathbb{Z}/q'\mathbb{Z})^\times$ satisfies $\|\frac{r}{q'}\|_{\mathbb{T}} \ge \frac{1}{q'} = \frac{g}{q} > \delta$, so by the triangle inequality $\|\frac{r}{q'} + v\varepsilon\|_{\mathbb{T}} \ge \frac{g}{q} - \|v\varepsilon\|_{\mathbb{T}} \ge \delta$ whenever $\|v\varepsilon\|_{\mathbb{T}} \le \frac{g}{q} - \delta$.
- **Claim (1):** Let $v \in V_{\mathrm{res}}$ and $\theta = v\varepsilon \bmod 1$. By the symmetry $r \mapsto q - r$ on $(\mathbb{Z}/q\mathbb{Z})^\times$, assume without loss of generality that $\theta \in I_{\mathrm{res}}(q, n) = [\delta - \frac{1}{q},\; \frac{2}{q} - \delta]$. Check every $r \in \{1, \dots, q - 1\}$:
  - $r = 1$: $\delta \le \frac{1}{q} + \theta \le \frac{3}{q} - \delta \le 1 - \delta$ (using $q \ge 5 > 3$), so $\|\frac{1}{q} + \theta\|_{\mathbb{T}} \ge \delta$ (**rescued!**).
  - $2 \le r \le q - 2$: $\frac{r}{q} + \theta \ge \frac{2}{q} > \delta$, and $1 - (\frac{r}{q} + \theta) = \frac{q - r}{q} - \theta \ge \frac{2}{q} - (\frac{2}{q} - \delta) = \delta$, so every $r \in \{2, \dots, q - 2\}$ is safe.
  - $r = q - 1$: $\frac{q - 1}{q} + \theta \equiv -\frac{1}{q} + \theta \pmod 1$. Since $\delta - \frac{2}{q} \le -\frac{1}{q} + \theta \le \frac{1}{q} - \delta < 0$ and $\frac{2}{q} - \delta < \delta$ (as $q > n + 1$), we have $\|-\frac{1}{q} + \theta\|_{\mathbb{T}} = \frac{1}{q} - \theta < \delta$. Since $\gcd(q - 1, q) = 1$, $r = q - 1$ is always in $(\mathbb{Z}/q\mathbb{Z})^\times$, giving **exact hit count $1$**.
- **Claim (2):** For $v \in V_{\mathrm{low}}$, assume by symmetry $0 \le \theta < \delta - \frac{1}{q}$. For every $2 \le r \le q - 2$, $\frac{r}{q} + \theta \ge \frac{2}{q} > \delta$ and $1 - (\frac{r}{q} + \theta) \ge \frac{2}{q} - \theta > \frac{2}{q} - (\delta - \frac{1}{q}) = \frac{3}{q} - \delta \ge \delta$ (since $q \le \frac{3(n+1)}{2}$). Thus only $r \in \{1, q - 1\}$ can be hit (at most $2$ points). $\square$

### Corollary 1A (Outlier-Tolerant Band Certification)
Let $q \in (n + 1, \lfloor \frac{3(n+1)}{2} \rfloor]$ be prime with $q \nmid v$ for all $v \in V$. Suppose $V$ contains a band $V_{\mathrm{res}} \subset [X, \Lambda(q, n) X]$ for some $X > 0$, together with $m_{\mathrm{low}}$ arbitrarily small speeds $< X$ and $m_{\mathrm{out}}$ arbitrarily large speeds $> \Lambda(q, n) X$ (no upper bound). Setting $\varepsilon := \frac{\frac{1}{n+1} - \frac{1}{q}}{X}$, if
$$m_{\mathrm{low}} + 2\, m_{\mathrm{out}} \;<\; \varphi(q) - n,$$
then $R_q + \varepsilon$ contains at least $\varphi(q) - n - m_{\mathrm{low}} - 2 m_{\mathrm{out}} \ge 1$ exact $\frac{1}{n+1}$-lonely witnesses.
*(For $q \approx \frac{4}{3} n$, $\Lambda(q, n) \approx 2$ and $\varphi(q) - n \approx \frac{n}{3}$: a single dyadic octave $[X, 2X]$ tolerates up to $\frac{n}{6}$ arbitrarily huge $10^{1000}$ outliers or $\frac{n}{3}$ arbitrarily tiny outliers with zero scale gaps and zero divisibility hypotheses!)*

### Corollary 1B (Shifted Second-Octave $q = 2p$ Kill Switch — Closing PR #110 Check 6's $2p \mid v_0$ Boundary)
Let $p$ be a prime with $\frac{n+1}{2} < p \le \frac{3(n+1)}{4}$, so $q := 2p \in [n + 2, \lfloor \frac{3(n+1)}{2} \rfloor]$, $\varphi(2p) = p - 1$, and $\frac{\varphi(2p)}{\varphi(p)} = 1$. Suppose $V_{\mathrm{div}}(2p) \neq \emptyset$ and $v_{\max}(2p) / v_{\min}(2p) \le n$ (automatic whenever $|V_{\mathrm{div}}(2p)| = 1$). Set $\varepsilon := \frac{1}{(n + 1) v_{\min}(2p)}$. Then on $R_{2p} + \varepsilon$:
1. Every $v \in V_{\mathrm{div}}(2p)$ kills **$0$** points (since $\frac{1}{n+1} \le v\varepsilon \le \frac{n}{n+1}$).
2. Every even $v \in V_{\mathrm{even}} \setminus V_{\mathrm{div}}(2p)$ with $v \le \frac{n + 1 - p}{p}\, v_{\min}(2p)$ kills **$0$** points; every larger even runner (even $10^{1000}$!) kills **at most $2$** points (since $\frac{\varphi(2p)}{\varphi(p)} = 1$ and $\frac{2p}{n+1} < 2$).
3. Every odd multiple of $p$ kills **$0$** points if $v \le \frac{(n+1)p - 2p}{2p} v_{\min}(2p) = \frac{n - 1}{2} v_{\min}(2p)$, and every coprime odd runner kills **$1, 2,$ or at most $3$** points according to Theorem 1.

Hence full $\operatorname{LRC}(n)$ holds unconditionally whenever
$$2\,|V_{\mathrm{even}}^{\mathrm{big}}| + |V_{\mathrm{odd}}^{\mathrm{res}}| + 2\,|V_{\mathrm{odd}}^{\mathrm{low}}| + 3\,|V_{\mathrm{odd}}^{\mathrm{out}}| \;<\; p - 1.$$

---

## 4. Theorem 2 & Corollaries 2A–2B: Universal Multi-Octave Partial-GCD Formula & The $P_r$-Primorial Octave Sieve (`HYPOTHESIS`)

### Theorem 2 (Universal Multi-Octave Partial-GCD Formula)
Let $n \ge 3$, let $q \ge 2$ be **any** integer (any octave $j \ge 1$), and let $v \in V$ satisfy $g := \gcd(v, q) < q$. Set $q' := q / g \ge 2$ and $m(q, g) := \left\lfloor \dfrac{q - 1}{g(n + 1)} \right\rfloor$. Then the **exact** number of points of $R_q$ killed by $v$ is:
$$H_q(v) \;=\; \frac{\varphi(q)}{\varphi(q')} \cdot 2\,\phi_{q'}\!\bigl(m(q, g)\bigr),$$
with $H_q(v) = 0$ whenever $g \ge \frac{q}{n + 1}$ (i.e., $m(q, g) = 0$). Moreover, any two runners $v_1, v_2$ with $\gcd(v_1, q) = \gcd(v_2, q) = g$ and $\frac{v_1}{g} \equiv \pm \frac{v_2}{g} \pmod{q'}$ kill the **exact same subset** of $R_q$.

#### Proof
Write $v = g v'$ with $\gcd(v', q') = 1$. As $a$ runs over $(\mathbb{Z}/q\mathbb{Z})^\times$, $r \equiv v' a \pmod{q'}$ visits each element of $(\mathbb{Z}/q'\mathbb{Z})^\times$ exactly $\frac{\varphi(q)}{\varphi(q')}$ times. An element $r \in (\mathbb{Z}/q'\mathbb{Z})^\times$ satisfies $\|r / q'\|_{\mathbb{T}} < \frac{1}{n+1}$ if and only if
$$1 \;\le\; \min(r, q' - r) \;<\; \frac{q'}{n + 1} = \frac{q}{g(n + 1)} \;\Longleftrightarrow\; 1 \;\le\; \min(r, q' - r) \;\le\; \left\lfloor \frac{q - 1}{g(n + 1)} \right\rfloor = m(q, g).$$
Because $n \ge 3$, we have $m(q, g) < \frac{q'}{n + 1} \le \frac{q'}{4} < \frac{q'}{2}$, so the sets $\{k : 1 \le k \le m(q, g),\; \gcd(k, q') = 1\}$ and $\{q' - k : 1 \le k \le m(q, g),\; \gcd(k, q') = 1\}$ are **strictly disjoint** subsets of $(\mathbb{Z}/q'\mathbb{Z})^\times$, each of cardinality $\phi_{q'}(m(q, g))$. Multiplying by the fiber multiplicity $\frac{\varphi(q)}{\varphi(q')}$ gives $H_q(v) = \frac{\varphi(q)}{\varphi(q')} \cdot 2 \phi_{q'}(m(q, g))$. Since the set $\{\pm k \bmod q'\}$ is invariant under negation, $v_1' \equiv \pm v_2' \pmod{q'}$ produces the exact same hit set in $R_q$. $\square$

### Corollary 2A (Primorial Octave Collapse & Universal All-$n \ge 76$ Coprime-to-$210$ Certification Theorem)
Let $P_r = \prod_{i=1}^r p_i$ be the $r$-th primorial and $p_{r+1}$ the next prime.
1. **(Multi-Octave Collapse to $2$ Hits):** For **any** integer $q$ with $P_r \mid q$ and $q \le p_{r+1}(n + 1)$, we have $m(q, 1) \le p_{r+1} - 1$. Since every integer $2 \le k \le p_{r+1} - 1$ shares a prime factor with $P_r \mid q$, $\phi_q(m(q, 1)) = 1$, so **every runner coprime to $q$ kills exactly $2$ points of $R_q$**, all the way up to the $p_{r+1}$-th octave!
2. **(Divergent Primorial Constant $C_r \to \infty$):** Taking $q \approx p_{r+1}(n + 1)$ with $q / P_r$ $p_r$-smooth gives $\frac{\varphi(q)/2}{n} \to C_r := \frac{p_{r+1}}{2} \prod_{i=1}^r (1 - \frac{1}{p_i}) \sim \frac{e^{-\gamma}}{2}\frac{p_{r+1}}{\ln p_r} \to \infty$ (Mertens' theorem, `LITERATURE`), crossing **$1$ at $r = 4$ ($P_4 = 210, p_5 = 11$): $C_4 = \frac{44}{35} = 1.25714 > 1$**.
3. **(Constructive All-$n \ge 76$ Coprime-to-$210$ Theorem — 5-Line Proof):** For **every** integer $n \ge 76$, there exists a $7$-smooth multiple $m = 2^k s$ ($s \in \{4, 5, 6, 7, 8\}$) such that $q := 210 m$ satisfies $q \le 11(n + 1)$ and $\varphi(q) = 48 m > 2n$:
   - For $76 \le n \le 95$: take $m = 4$ ($q = 840 \le 11 \times 77 = 847$, $\varphi(840) = 192 > 2 \times 95 = 190$).
   - For $n \ge 96$: let $y = \frac{n}{24} \ge 4$ and let $k \ge 0$ be unique with $y / 2^k \in [4, 8)$. Since consecutive ratios among $\{4, 5, 6, 7, 8\}$ are at most $\frac{5}{4}$, there exists $s \in \{5, 6, 7, 8\}$ with $\frac{y}{2^k} < s \le \frac{5}{4}\frac{y}{2^k}$. Setting $m = 2^k s$ ($7$-smooth!) gives $\varphi(210 m) = 48 m > 48 y = 2n$ and $210 m \le 210 \cdot \frac{5}{4} \cdot \frac{n}{24} = \frac{1050}{96} n < 11 n < 11(n + 1)$ (as $1050 < 1056 = 11 \times 96$).

   Consequently, for every $n \ge 76$, **every** speed set $V$ coprime to $210$ (regardless of height $10^{1000}$, additive quadruples, or resonances!) is certified by $R_q$ with $\ge \varphi(q) - 2n \ge 2$ exact witnesses — and the surplus slack $\varphi(q) - 2n$ additionally certifies mixed sets containing small-prime composites whenever $\sum_{v \in V} H_q(v) < \varphi(q)$!

### Corollary 2B (Square-Power Primorial Shielding $2^2 \mid q$)
If $2 P_r \mid q$ (so $2^2 \mid q$) and $q \le p_{r+1}(n + 1)$, then for every $v$ with $\gcd(v, q) = 2$, $q' = q / 2$ is **still** divisible by $P_r$, and $m(q, 2) \le \frac{p_{r+1} - 1}{2} < p_{r+1}$, so $\phi_{q/2}(m(q, 2)) = 1$ and $\frac{\varphi(q)}{\varphi(q/2)} = 2$. Hence $H_q(v) = \mathbf{4}$ unconditionally regardless of how large $r$ is (dropping from $6$ at $q = 1050$ where $2^1 \parallel q$ down to $4$ at $q = 420$ and $q = 2100$!).

---

## 5. Theorem 3 & Corollary 3A: Universal Multi-Octave Union Bound & Third-Octave $q = 2p$ Law (`HYPOTHESIS`)

### Theorem 3 (Universal Exact $R_q$ Multi-Octave Union Bound)
For any $n \ge 3$ and any $q \ge 2$ with $q \nmid v$ for all $v \in V$, let $U_q^{\pm}(g; V)$ be the number of distinct unordered residue pairs $\{\pm (v/g) \bmod (q/g)\}$ among $\{v \in V : \gcd(v, q) = g\}$. Then $R_q$ contains at least
$$\varphi(q) - \sum_{\substack{g \mid q \\ g < q / (n + 1)}} \frac{\varphi(q)}{\varphi(q / g)} \cdot 2\,\phi_{q / g}\!\left(\left\lfloor \frac{q - 1}{g(n + 1)} \right\rfloor\right) U_q^{\pm}(g; V)$$
exact $\frac{1}{n+1}$-lonely witnesses for $V$.

### Corollary 3A (Third-Octave $q = 2p$ Universal $2$-Hit Law)
Let $p$ be any prime in the **third octave** $n + 1 < p \le \frac{3(n + 1)}{2}$, so $q := 2p \in (2(n+1), 3(n+1)]$, $\varphi(2p) = p - 1$, and assume $2p \nmid v$ for all $v \in V$. Then by Theorem 2:
- Every coprime odd runner ($g = 1$): $m(2p, 1) = 2$, but $2 \mid 2p$ skips $k = 2$, so $\phi_{2p}(2) = 1 \implies$ **$H_{2p}(v) = 2$**!
- Every even runner ($g = 2, q' = p$): $m(2p, 2) = 1$, $\frac{\varphi(2p)}{\varphi(p)} = 1 \implies$ **$H_{2p}(v) = 2$**!
- Every odd multiple of $p$ ($g = p, q' = 2$): $m(2p, p) = 0 \implies$ **$H_{2p}(v) = 0$**!

Hence $R_{2p}$ contains at least $(p - 1) - 2\bigl(U_p^{\pm}(V_{\mathrm{even}}/2) + U_{2p}^{\pm}(V_{\mathrm{odd}}^{\mathrm{cop}})\bigr)$ exact $\frac{1}{n+1}$-lonely witnesses — certifying $\operatorname{LRC}(n)$ unconditionally whenever $U_p^{\pm}(V_{\mathrm{even}}/2) + U_{2p}^{\pm}(V_{\mathrm{odd}}^{\mathrm{cop}}) < \frac{p - 1}{2} \approx \frac{3}{4} n$!

---

## 6. Exact Computational Verification (`REPRODUCED` / `OBSERVED`)

Run command (zero floating-point trust in assertions; strict warnings enabled):
```bash
python3 -W error research/dec18-onesided-eps-rescue-shifted-second-octave-and-primorial-sieve-lrc/check_onesided_eps_rescue_shifted_second_octave_and_primorial_sieve_lrc.py
```

| Check | Scope & Exact Result (`0.41s` total) |
| :--- | :--- |
| **Check 1 (Thm 1)** | Exhaustive across $n = 10, 15, 20$, all $q \in [n+2, \lfloor 3(n+1)/2 \rfloor]$: `138/138` EXACT-1 HIT on both $+$ and $1-$ rescue windows, `92/92` $\le 2$ HITS on low window, `437/437` $\le 3$ HITS on arbitrary-$\theta$ grid. |
| **Check 2 (Cor 1A)** | $n = 30, q = 41$ ($\varphi = 40, \Lambda = 2.10$): $24$ speeds in $[10^{50}, 2\times 10^{50}]$ (containing 3-APs & quadruples) + $3$ tiny $\{1, 2, 3\}$ + $3$ huge $10^{100}$ outliers $\implies m_{\mathrm{low}} + 2 m_{\mathrm{out}} = 9 < 10$ certifies **$11$ exact $\frac{1}{31}$-lonely witnesses**. |
| **Check 3 (Cor 1B)** | $n = 40, q = 58$ with **$3$ multiples of $58$** (PR #110 Thm 3 gets `0/28` witnesses!) + $28$ other evens spanning $[2, 2\times 10^{49}]$ + $9$ huge $10^{100}$ coprime odds $\implies$ shifted $R_{58} + \varepsilon$ gives $0$ hits from ALL $31$ evens and certifies **$19$ exact $\frac{1}{41}$-lonely witnesses**. |
| **Check 4 (Thm 2 & Cors 2A–2B)** | `588/588` exact matches of Theorem 2 across octaves $1 \dots 6$ ($q = 6 \dots 60$); constructive $7$-smooth $P_4 = 210$ proof verified on ALL `425/425` values $n \in [76, 500]$; concrete $n = 100, q = 1050$ ($95$ $10^{50}$ coprimes + $5$ composites $\gcd = 2, 2, 3, 5, 7$) certifies **$196$ exact $\frac{1}{101}$-lonely witnesses**; `Cor 2B` $2^2$-shielding verified ($H_{1050}(2) = 6 \to H_{420}(2) = H_{2100}(2) = 4$). |
| **Check 5 (Thm 3 & Cor 3A)** | `22/22` exact Third-Octave $q = 2p$ (`2/2/0`-hit) pairs across $n = 10 \dots 20$; concrete $n = 20, q = 58$ mixed $10$ even + $10$ odd ALL-$10^{50}$ benchmark ($U^{\pm} = 6 + 7 = 13 < 14$) certifies **$8$ exact $\frac{1}{21}$-lonely witnesses** (e.g. $t = 3/58$). |
| **Check 6 (Scaling & Boundary)** | Exact rational primorial constants $C_1 = \frac{3}{4}, C_2 = \frac{5}{6}, C_3 = \frac{14}{15} < 1$, crossing $1$ at $C_4 = \frac{44}{35} = 1.25714 > 1$, up to $C_8 = \frac{635904}{323323} = 1.96678$. |

---

## 7. Honest Remaining Boundaries (`OPEN QUESTION`)

1. **The Triple-Squeeze Core:** A hypothetical counterexample evading all of PR #110–#111 must simultaneously (a) have dense multiplicity on small primes $\{2, 3, 5, 7\}$ (defeating the $P_r$-Primorial Octave Sieve), (b) spread across $> \Lambda$ octaves with no dense dyadic cluster (defeating Corollary 1A), and (c) hit every prime $2p$ in the Second Octave with either large spread ratio $v_{\max}(2p)/v_{\min}(2p) > n$ or large even tail $> \frac{n+1-p}{p} v_{\min}(2p)$ (defeating Corollary 1B).
2. **Shifted $P_r$-Primorial Sieve ($R_{P_r m} + \varepsilon$) & Multi-Prime Weighting:** Applying Theorem 1's $+\varepsilon$ shift to higher-octave primorial grids $R_{P_r m} + \varepsilon$ (and combining with PR #70's Ramanujan–Totient weights $\nu_q^*$) is a clean next direction for attacking sets where $P_r m \mid v$ occurs.
3. **Prior-Art Note (`LITERATURE`):** First-octave rational tests $t = 1/q$ ($q \le n + 1$) and Mertens' primorial product asymptotic are classical; the One-Sided $\varepsilon$-Rescue halving law (Theorem 1), the Shifted Second-Octave $q = 2p$ $2p \mid v_0$ closure (Corollary 1B), and the constructive $7$-smooth $P_4 = 210$ Primorial Octave Sieve (Theorem 2 & Corollaries 2A–2B) are recorded here as self-contained `HYPOTHESIS` candidates pending independent literature cross-check and human review.
