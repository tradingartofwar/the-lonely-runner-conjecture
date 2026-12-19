# Universal $S_0$-Omitted Primorial Crossing, All-$n$ Medium-Prime Density Floors, and Primorial Fibre-Minimum Projection for the Lonely Runner Conjecture

- **Claim status:** Analytic theorems and corollaries are **HYPOTHESIS** (proof candidates pending independent human review); all exact `int`/`Fraction` checks are **REPRODUCED** / **OBSERVED** within their stated finite scopes; external theorems (Bertrand–Chebyshev, Mertens, Dai–Li–Li–Yi) are **KNOWN** / **OPEN** as cited.
- **Convention:** $n$ denotes the total number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ (equivalently $n+1$ total runners including a stationary reference runner at speed $0$), all starting at $0$, with loneliness threshold $\delta = \frac{1}{n+1}$.
- **Verifier:** [`check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py`](check_s0_omitted_primorial_medium_prime_floor_and_fibre_min_projection_lrc.py) (`python3 -B -W error`, 6/6 pure `int`/`Fraction` checks, zero floating-point assertions).

---

## 1. Motivation and Summary of Results

PR #115 established sharp hit caps on full primorial reduced-residue sets $R_q = \{a/q : \gcd(a, q) = 1\}$ for $q = P_r m \le p_{r+1}(n+1)$, forcing a linear density ($\approx 5.29\%$ at $r = 16$) of runners divisible by at least one small prime in $\{2, 3, \dots, p_r\}$. PRs #116–#118 attacked the surviving divisor-rich composite regime (Boss #2) via height-free CRT discrete sieves and CRT-Distortion (adapting Dai–Li–Li–Yi, `arXiv:2611.15110v1`, Nov 11, 2026).

Two sharp gaps remained after PR #118:

1. **Omitting small primes ($S_0 = \{2\}$, $\{2, 3\}$, $\{2, 3, 5\}$, ...):** Any speed set containing a majority of even speeds (such as PR #114's $g = 2$ core + $45\%\text{–}49\%$ odd-prime tail) already satisfies PR #115's small-prime floor via the prime $2$ alone. Can one force linear density strictly *outside* $S_0 = \{p_1, \dots, p_{r_0}\}$ at arbitrary speed height?
2. **Mod-$\ell$-blind fibre concentration on $G_{P \ell} \cong G_P \times (\mathbb{Z}/\ell\mathbb{Z})^\times$:** When $q = P \cdot \ell$ is a prime-extended primorial, the raw additive union bound on $R_q$ averages hits across all $\varphi(P)$ fibres of $G_P$ and fails badly whenever hits concentrate on heavy fibres—or when $\ell$ is pushed up to $\ell_{\max}$ where medium divisors $g_0 \mid P$ become active.

This note proves three elementary, height-free theorems closing both gaps and isolating the exact remaining uniform-flatness frontier:

- **Theorem 1 (HYPOTHESIS — Universal $S_0$-Omitted Primorial Crossing, Bertrand All-$n$ Zero-Escape Closure, & Medium-Prime Density Floor):**
  Omitting $S_0 = \{p_1, \dots, p_{r_0}\}$ multiplies $\varphi(P_{r_0, r})/P_{r_0, r}$ by $\prod_{i=1}^{r_0} \frac{p_i}{p_i - 1}$ while keeping coprime hits bounded by $2\Psi(p_{r+1}-1, p_{r_0}) = O_{r_0}((\ln p_{r+1})^{r_0})$. Because $2 C_{r_0, r} = \Omega_{r_0}(p_{r+1}/\ln p_r)$, every $r_0 \ge 0$ crosses at an explicit finite $r^*(r_0)$ ($r^*(0..3) = 4, 12, 30, 62$) and achieves a **100% elementary Bertrand-only all-$n \ge 2 P_{r_0, r} - 1$ Zero-Escape Closure** at $r_{\mathrm{bert}}(0..3) = 9, 30, 91, 205$. In particular, $r_0 = 1$ (odd primorials) crosses at $r^*(1) = 12$ ($p_{12} = 37$) and forces a **`7.32%`** medium-prime density strictly inside $[3, 491]$ at $r = 94$ (and **`8.94%+`** inside $[5, 2579]$ for $r_0 = 2$, **`9.58%+`** inside $[7, 3559]$ for $r_0 = 3$).
- **Theorem 2 & Corollaries 2A–2B (HYPOTHESIS — Primorial Fibre-Minimum Projection & Small-$\ell$ Zero-Hit Drop-Out):**
  For any squarefree $P = P_{r_0, r} \ge p_{r+1}$ ($r \ge r_0 + 2$) and any prime $\ell \ge p_{r+1}$ with $P\ell \le p_{r+1}(n+1)$ and $P\ell \nmid v$, the exact fibre hit count $\#(S_{P\ell}(v) \cap F_\ell(x))$ equals a 1-line integer formula $h_{P,\ell}(v; x)$ with **zero dependence on $v \bmod \ell$**, bounded above by the $\ell$-independent envelope $h_P(v; x)$. Taking the minimum fibre $x^* \in G_P$ certifies an entire band of primes $\ell \in [H_{\min}(V; P) + 2, \lfloor \frac{p_{r+1}(n+1)}{P} \rfloor]$ simultaneously (beating raw union by $3.53\times$ in Check 4), while sweeping $h_{P, \ell}$ downward to small $\ell \in \mathcal{L}_{r_0, r}(n)$ silences every divisor $g_0 \ge \frac{P\ell}{n+1}$ (**Corollary 2B — Small-$\ell$ Zero-Hit Drop-Out**), certifying pure $\{2, 3, 5, 7\}$-composite $10^{50}$ Boss #2 instances that completely defeat $\ell_{\max}$ (Check 6A).
- **Theorem 3 (HYPOTHESIS / OBSERVED — Prime-Extended Multi-Modulus Exhaustion Cost, $\varphi(P)\times$ Fibre-Restricted Oracle, & Honest Frontier):**
  Dodging all primes $\ell \in \mathcal{L}_{r_0, r}(n)$ with $m_r$ multiples of $P_{r_0, r}$ forces $\max(V) \ge P_{r_0, r} \cdot (\prod_{\ell \in \mathcal{L}} \ell)^{1/m_r}$ ($> 10^{52}$ for $m_4 = 2$ at $n = 5000$). Even when $H_{\min}(V; P) \ge \ell - 1$, searching only the single $(\ell - 1)$-point fibre $F_\ell(x^*)$ ($\varphi(P) = 48\times$ faster than $R_{P\ell}$) locates $8$ exact verified lonely witnesses on heavy $10^{50}$ Boss #2 (`avg = 90`, `H_min = 78 > 46`). Finally, Check 6B exhibits the **exact surviving uniform-flatness frontier**: a balanced **coprime + composite hybrid** (`350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5` at $10^{50}$ height, $n = 1000$) that resists both small-$\ell$ drop-out and large-$\ell$ projection across all $11$ primes in $\mathcal{L}_{0, 4}(1000)$ (`min / (ell - 1) >= 3/2`).

---

## 2. Theorem 1 — Universal $S_0$-Omitted Primorial Crossing & All-$n$ Medium-Prime Density Floor (HYPOTHESIS)

### Notation

Let $p_1 < p_2 < \dots$ be the sequence of primes ($p_1 = 2, p_2 = 3, \dots$). Fix an integer $r_0 \ge 0$ (omitted prefix $S_0 := \{p_1, \dots, p_{r_0}\}$, with $S_0 = \emptyset$ and $p_0 := 1$ when $r_0 = 0$) and $r > r_0$. Define:
$$P_{r_0} := \prod_{i=1}^{r_0} p_i \quad (P_0 := 1), \qquad P_{r_0, r} := \prod_{i = r_0 + 1}^{r} p_i,$$
$$2 C_{r_0, r} := p_{r+1} \frac{\varphi(P_{r_0, r})}{P_{r_0, r}} = p_{r+1} \prod_{i = r_0 + 1}^{r} \left(1 - \frac{1}{p_i}\right).$$
For any finite set of primes $\mathcal{P}$ and real $x \ge 1$, let $\Psi(x; \mathcal{P}) := \#\{1 \le u \le x : p \mid u \implies p \in \mathcal{P}\}$, and abbreviate $\Psi(x, p_{r_0}) := \Psi(x; S_0)$ (with $\Psi(x, 1) = 1$).

For any modulus $q \ge 2$ and positive integer $v$ with $q \nmid v$, define the open-arc hit count on $R_q := \{a/q : a \in (\mathbb{Z}/q\mathbb{Z})^\times\}$ at threshold $\delta = \frac{1}{n+1}$:
$$H_q(v; n) := \#\left\{a \in (\mathbb{Z}/q\mathbb{Z})^\times : \left\|\frac{v a}{q}\right\|_{\mathbb{R}/\mathbb{Z}} < \frac{1}{n+1}\right\}.$$

### Statement (HYPOTHESIS)

Let $r_0 \ge 0$, $r > r_0$, $n \ge 1$, and let $q = P_{r_0, r} \cdot m$ satisfy $\gcd(m, P_{r_0}) = 1$ and $q \le p_{r+1}(n+1)$.

1. **Exact $S_0$-Omitted Hit Caps & Zero-Hit Laws:** For any positive integer $v$ with $g := \gcd(v, q) < q$ and $q' := q/g$:
   - **(a) Coprime / $S_0$-smooth runners ($g = 1$, including arbitrary products $2^{a_1}\cdots p_{r_0}^{a_{r_0}}\cdot M$ with $\gcd(M, q) = 1$):**
     $$H_q(v; n) \le 2\Psi(p_{r+1} - 1, p_{r_0}).$$
   - **(b) Intermediate divisors ($1 < g < p_{r+1}$):**
     $$H_q(v; n) \le 2(p_{r+1} - 1),$$
     and when $q$ is squarefree, this sharpens to
     $$H_q(v; n) \le 2\varphi(g) \cdot \Psi\!\left(\left\lfloor \frac{p_{r+1}-1}{g}\right\rfloor;\; S_0 \cup \{p : p \mid g\}\right) \le 2(p_{r+1} - 1).$$
   - **(c) Large divisors ($p_{r+1} \le g < q$):** $H_q(v; n) = 0$.
   - **(d) High-prime extension zero-hit law:** If $m = 1$ or every prime factor of $m$ satisfies $p \ge p_{r+1}$ (i.e., $P^-(m) \ge p_{r+1}$), then EVERY runner $v$ with $\gcd(v, P_{r_0, r}) = 1$ and $\gcd(v, m) > 1$ has $g = \gcd(v, m) \ge p_{r+1}$ and hence $H_q(v; n) = 0$. Moreover, if $q = P_{r_0, r}\cdot \ell$ with prime $\ell > p_r$ and $n \ge P_{r_0, r} - 1$, then EVERY runner with $\ell \mid v$ and $P_{r_0, r} \nmid v$ has $q' = P_{r_0, r}/g_0 \le n+1$ and hence $H_q(v; n) = 0$.

2. **Existence of Finite Crossings $r^*(r_0)$ and Bertrand Crossings $r_{\mathrm{bert}}(r_0)$:** For every fixed $r_0 \ge 0$, there exist finite integers $r^*(r_0) \le r_{\mathrm{bert}}(r_0)$ such that:
   $$2 C_{r_0, r} > 2\Psi(p_{r+1} - 1, p_{r_0}) \quad \text{at } r = r^*(r_0), \qquad \frac{1}{2}\left(1 - \frac{1}{p_{r+1}}\right) 2 C_{r_0, r} > 2\Psi(p_{r+1} - 1, p_{r_0}) \quad \text{at } r = r_{\mathrm{bert}}(r_0).$$
   Specifically (Check 2, **REPRODUCED**):
   - $r_0 = 0$ ($S_0 = \emptyset$): $r^*(0) = 4$ ($p_4 = 7$), $r_{\mathrm{bert}}(0) = 9$ ($p_9 = 23$);
   - $r_0 = 1$ ($S_0 = \{2\}$): $r^*(1) = 12$ ($p_{12} = 37$), $r_{\mathrm{bert}}(1) = 30$ ($p_{30} = 113$);
   - $r_0 = 2$ ($S_0 = \{2, 3\}$): $r^*(2) = 30$ ($p_{30} = 113$), $r_{\mathrm{bert}}(2) = 91$ ($p_{91} = 467$);
   - $r_0 = 3$ ($S_0 = \{2, 3, 5\}$): $r^*(3) = 62$ ($p_{62} = 293$), $r_{\mathrm{bert}}(3) = 205$ ($p_{205} = 1259$).

3. **Two Unconditional Consequences for $V = \{v_1, \dots, v_n\}$:** Let $k_{(p_{r_0}, p_r]}(V) := \#\{v \in V : \gcd(v, P_{r_0, r}) > 1\}$.
   - **(3A) Elementary Bertrand All-$n$ Zero-Escape Closure:** For any $r_0 \ge 0$ and any $r \ge r_{\mathrm{bert}}(r_0)$ satisfying $\frac{1}{2}(1 - \frac{1}{p_{r+1}}) 2 C_{r_0, r} \ge 2\Psi(p_{r+1}-1, p_{r_0})$, EVERY $(p_{r_0}, p_r]$-free speed set $V$ of size $n \ge 2 P_{r_0, r} - 1$ (with arbitrary powers of $2, \dots, p_{r_0}$ and arbitrary prime factors $> p_r$ at arbitrary height) satisfies $\operatorname{LRC}(n)$ unconditionally, with at least one exact lonely witness on $R_{P_{r_0, r}\ell}$ for a Bertrand prime $\ell \in (\frac{p_{r+1}(n+1)}{2 P_{r_0, r}}, \frac{p_{r+1}(n+1)}{P_{r_0, r}}]$.
   - **(3B) Medium-Prime Density Floor Strictly Outside $S_0$:** For any $q = P_{r_0, r} \cdot m \le p_{r+1}(n+1)$ with $m = 1$ or $P^-(m) \ge p_{r+1}$, if $q \nmid v$ for all $v \in V$ and $R_q$ contains no lonely witness for $V$, then
     $$k_{(p_{r_0}, p_r]}(V) \ge \left\lceil \frac{\varphi(q) - 2\Psi(p_{r+1}-1, p_{r_0})\, n}{2(p_{r+1}-1) - 2\Psi(p_{r+1}-1, p_{r_0})} \right\rceil.$$

### Proof (HYPOTHESIS)

**Part 1:** As $a$ ranges over $(\mathbb{Z}/q\mathbb{Z})^\times$, the reduced residue $u := (v/g)a \bmod q'$ covers $(\mathbb{Z}/q'\mathbb{Z})^\times$ uniformly with exact multiplicity $\varphi(q)/\varphi(q')$. Since $\|va/q\|_{\mathbb{R}/\mathbb{Z}} = \|u/q'\|_{\mathbb{R}/\mathbb{Z}} < \frac{1}{n+1}$ holds iff $1 \le u \le B(g)$ or $q' - B(g) \le u \le q' - 1$ where $B(g) := \lfloor \frac{q' - 1}{n+1} \rfloor$, and $B(g) < \frac{q'}{n+1} \le \frac{q'}{2}$ for all $n \ge 1$ keeps the two intervals disjoint, we have the exact identity
$$H_q(v; n) = 2 \frac{\varphi(q)}{\varphi(q')} \#\{1 \le u \le B(g) : \gcd(u, q') = 1\}.$$
- For **(a)** ($g = 1$): $q' = q \le p_{r+1}(n+1)$ gives $B(1) \le p_{r+1} - 1$ and $\varphi(q)/\varphi(q') = 1$. Any $1 \le u \le p_{r+1} - 1$ with $\gcd(u, q) = 1$ cannot be divisible by any prime in $(p_{r_0}, p_r]$ (since $P_{r_0, r} \mid q$) nor by any prime $\ge p_{r+1}$ (since $u < p_{r+1}$). Thus every prime factor of $u$ lies in $S_0$, yielding $H_q(v; n) \le 2\Psi(p_{r+1}-1, p_{r_0})$.
- For **(b)** ($1 < g < p_{r+1}$): Since $p_{r+1}$ is prime, $p_{r+1}/g \notin \mathbb{Z}$, so $\frac{q'-1}{n+1} < \frac{p_{r+1}}{g}$ implies $B(g) \le \lfloor \frac{p_{r+1}}{g} \rfloor = \lfloor \frac{p_{r+1}-1}{g} \rfloor$. Using $\varphi(q)/\varphi(q') \le g$ gives $H_q(v; n) \le 2g \lfloor \frac{p_{r+1}-1}{g} \rfloor \le 2(p_{r+1}-1)$. When $q$ is squarefree, $\gcd(g, q') = 1$, so $\varphi(q)/\varphi(q') = \varphi(g)$, and any $1 \le u \le \lfloor (p_{r+1}-1)/g \rfloor$ coprime to $q'$ can only have prime factors in $S_0 \cup \{p : p \mid g\}$.
- For **(c)** ($p_{r+1} \le g < q$): $q' = q/g \le \frac{p_{r+1}(n+1)}{p_{r+1}} = n+1 \implies B(g) = 0 \implies H_q(v; n) = 0$.
- For **(d)**: If $P^-(m) \ge p_{r+1}$, $\gcd(v, P_{r_0, r}) = 1$, and $\gcd(v, m) > 1$, then $g = \gcd(v, m) \ge p_{r+1}$ (and $g < q$ since $P_{r_0, r} > 1$ does not divide $v$), so **(c)** gives $H_q(v; n) = 0$. If $q = P_{r_0, r}\ell$, $\ell \mid v$, $P_{r_0, r} \nmid v$, and $n \ge P_{r_0, r} - 1$, then $q' = P_{r_0, r}/g_0 \le P_{r_0, r} \le n+1 \implies B(g) = 0 \implies H_q(v; n) = 0$.

**Part 2:** Every $p_{r_0}$-smooth integer $u \le x$ is uniquely indexed by exponents $(e_1, \dots, e_{r_0})$ with $0 \le e_i \le \lfloor \log_{p_i} x \rfloor$, so $\Psi(x, p_{r_0}) \le \prod_{i=1}^{r_0} (1 + \log_{p_i} x) = O_{r_0}((\ln x)^{r_0})$. Meanwhile, by Mertens' third theorem (1874, **KNOWN**), $\prod_{i=1}^{r} (1 - 1/p_i) \sim e^{-\gamma}/\ln p_r$, so
$$2 C_{r_0, r} = \frac{P_{r_0}}{\varphi(P_{r_0})} p_{r+1} \prod_{i=1}^{r} \left(1 - \frac{1}{p_i}\right) = \Omega_{r_0}\!\left(\frac{p_{r+1}}{\ln p_r}\right).$$
Since $x / \ln x$ strictly dominates $(\ln x)^{r_0}$ as $x \to \infty$, both crossings $r^*(r_0)$ and $r_{\mathrm{bert}}(r_0)$ exist for every fixed $r_0 \ge 0$.

**Part 3:**
- **(3A)** Let $n \ge 2 P_{r_0, r} - 1$, so $Y := \frac{p_{r+1}(n+1)}{P_{r_0, r}} \ge 2 p_{r+1}$ and $X := \lfloor Y \rfloor \ge 2 p_{r+1}$. Set $M := \lfloor X/2 \rfloor \ge p_{r+1} \ge 2$. By Bertrand's postulate (Chebyshev 1852, **KNOWN**), there exists a prime $\ell$ with $M < \ell < 2M \le X$. Then: (i) $\ell \ge M+1 > p_{r+1} > p_r$, so $\gcd(\ell, P_r) = 1$ and $1 - 1/\ell > 1 - 1/p_{r+1}$; (ii) $q := P_{r_0, r}\ell \le P_{r_0, r} X \le p_{r+1}(n+1)$; and (iii) since $Y < X+1 \le 2M + 2$, we have $\ell \ge M + 1 > Y/2 = \frac{p_{r+1}(n+1)}{2 P_{r_0, r}}$. Because $V$ is $(p_{r_0}, p_r]$-free, $P_{r_0, r} \nmid v$ (so $q \nmid v$) for every $v \in V$; by Parts 1(a) and 1(d), every $v \in V$ satisfies $H_q(v; n) \le 2\Psi(p_{r+1}-1, p_{r_0})$. On the other hand,
  $$\varphi(q) = \varphi(P_{r_0, r})\ell\left(1 - \frac{1}{\ell}\right) > \frac{\varphi(P_{r_0, r})}{P_{r_0, r}} \frac{p_{r+1}(n+1)}{2} \left(1 - \frac{1}{p_{r+1}}\right) = \frac{1}{2}\left(1 - \frac{1}{p_{r+1}}\right) 2 C_{r_0, r} (n+1) \ge 2\Psi(p_{r+1}-1, p_{r_0})(n+1) > \sum_{v \in V} H_q(v; n),$$
  leaving at least one uncovered point $a/q \in R_q$, which is an exact lonely witness for $V$.
- **(3B)** Partition $V$ into $V_{\mathrm{med}} = \{v \in V : \gcd(v, P_{r_0, r}) > 1\}$ (size $k_{(p_{r_0}, p_r]}$) and $V_{\mathrm{free}} = V \setminus V_{\mathrm{med}}$. Under $q \nmid v$ for all $v \in V$, Parts 1(a), 1(b), 1(d) give $H_q(v; n) \le 2\Psi(p_{r+1}-1, p_{r_0})$ for all $v \in V_{\mathrm{free}}$ and $H_q(v; n) \le 2(p_{r+1}-1)$ for all $v \in V_{\mathrm{med}}$. If $R_q$ is completely covered, then $\varphi(q) \le (n - k_{(p_{r_0}, p_r]}) 2\Psi(p_{r+1}-1, p_{r_0}) + k_{(p_{r_0}, p_r]} 2(p_{r+1}-1)$. Since $p_{r_0 + 1} \le p_r < p_{r+1}$ is not $p_{r_0}$-smooth, $\Psi(p_{r+1}-1, p_{r_0}) < p_{r+1}-1$, so the denominator is strictly positive and yields the stated ceiling. $\square$

### Exact Crossing & Peak Density Table (Check 2, REPRODUCED)

| $r_0$ | Omitted $S_0$ | First crossing $r^*(r_0)$ ($p_r, p_{r+1}$) | Bertrand all-$n$ $r_{\mathrm{bert}}(r_0)$ ($p_r, p_{r+1}$) | Best floor in $r \le 499$ | Medium-prime band $(p_{r_0}, p_r]$ |
|---:|:---|:---|:---|:---|:---|
| $0$ | $\emptyset$ | $r = 4$ ($7, 11$) | $r = 9$ ($23, 29$) | `5.2887%` at $r = 16$ ($p_{16} = 53$) | $[2, 53]$ |
| $1$ | $\{2\}$ | $r = 12$ ($37, 41$) | $r = 30$ ($113, 127$) | `7.3221%` at $r = 94$ ($p_{94} = 491$) | $[3, 491]$ |
| $2$ | $\{2, 3\}$ | $r = 30$ ($113, 127$) | $r = 91$ ($467, 479$) | `8.9474%` at $r = 376$ ($p_{376} = 2579$) | $[5, 2579]$ |
| $3$ | $\{2, 3, 5\}$ | $r = 62$ ($293, 307$) | $r = 205$ ($1259, 1277$) | `9.5823%` at $r = 499$ ($p_{499} = 3559$) | $[7, 3559]$ |

*Note on $r_0 = 1$ concrete window (Check 3, **REPRODUCED**):* At $P_{1, 12} = 3\cdot 5\cdots 37 = 3{,}710{,}369{,}067{,}405$, $\varphi(P_{1, 12}) = 1{,}103{,}619{,}686{,}400$, and $2\Psi(40, 2) = 12$, the single modulus $q = P_{1, 12}$ unconditionally certifies EVERY $\{3, 5, \dots, 37\}$-free speed set (including arbitrary $g = 2$ cores + $49.9\%$ odd-prime tails of $10^{10000}$ height) across all $1{,}471{,}500{,}678$ consecutive runner counts $n \in [90{,}496{,}806{,}522,\; 91{,}968{,}307{,}199]$, with $17{,}658{,}008{,}136$ guaranteed lonely witnesses at $n_{\min}$.

---

## 3. Theorem 2 — Primorial Fibre-Minimum Projection & Small-$\ell$ Zero-Hit Drop-Out (HYPOTHESIS)

### Setup

Let $P = P_{r_0, r}$ with $r \ge r_0 + 2$ (so $P$ is squarefree and $P \ge p_{r-1} p_r \ge 2 p_r > p_{r+1}$ by Bertrand's postulate). Let $\ell \ge p_{r+1}$ be a prime satisfying $P\ell \le p_{r+1}(n+1)$ (note that $P p_{r+1} \le P\ell \le p_{r+1}(n+1)$ automatically implies $P \le n + 1$!). By CRT, $G_{P\ell} := (\mathbb{Z}/P\ell\mathbb{Z})^\times \cong G_P \times (\mathbb{Z}/\ell\mathbb{Z})^\times$ partitions into $\varphi(P)$ fibres of size $\ell - 1$:
$$F_\ell(x) := \{a \in G_{P\ell} : a \equiv x \pmod P\}, \qquad x \in G_P.$$
For any positive integer $v$ with $P\ell \nmid v$, let $g_0 := \gcd(v, P)$, $P' := P/g_0$, and define:
$$B_{P,\ell}(g_0; n) := \left\lfloor \frac{P'\ell - 1}{n+1} \right\rfloor, \qquad B_{\max}(g_0) := \left\lfloor \frac{p_{r+1} - 1}{g_0} \right\rfloor.$$
For $g_0 < p_{r+1}$ (hence $P' \ge 2$) and $x \in G_P$, let $r_x := ((v/g_0)x) \bmod P' \in \{1, \dots, P'-1\}$, and define the **$\ell$-exact fibre hit formula** (when $\ell \nmid v$, else $0$) and its **$\ell$-independent upper envelope**:
$$h_{P,\ell}(v; x) := \begin{cases} 0 & \text{if } g_0 \ge p_{r+1} \text{ or } \ell \mid v, \\ \mathcal{C}(B_{P,\ell}(g_0; n), r_x, P') + \mathcal{C}(B_{P,\ell}(g_0; n), P' - r_x, P') & \text{otherwise}, \end{cases}$$
$$h_P(v; x) := \begin{cases} 0 & \text{if } g_0 \ge p_{r+1}, \\ \mathcal{C}(B_{\max}(g_0), r_x, P') + \mathcal{C}(B_{\max}(g_0), P' - r_x, P') & \text{otherwise}, \end{cases}$$
where $\mathcal{C}(B, r, M) := 0$ if $B < r$ and $1 + \lfloor (B - r)/M \rfloor$ if $B \ge r$.

Define the total fibre loads $H_{P,\ell}(V; x) := \sum_{v \in V} h_{P,\ell}(v; x)$ and $H_P(V; x) := \sum_{v \in V} h_P(v; x)$, with minima $H_{\min}(V; P, \ell) := \min_{x \in G_P} H_{P,\ell}(V; x)$ and $H_{\min}(V; P) := \min_{x \in G_P} H_P(V; x)$.

### Statement (HYPOTHESIS)

Under the hypotheses $P = P_{r_0, r} \ge p_{r+1}$, prime $\ell \ge p_{r+1}$, $P\ell \le p_{r+1}(n+1)$, and $P\ell \nmid v$ for all $v \in V$:

1. **Exact Fibre-Hit Identity:** For EVERY $v \in V$ and EVERY $x \in G_P$,
   $$\#\bigl(S_{P\ell}(v) \cap F_\ell(x)\bigr) = h_{P,\ell}(v; x) \le h_P(v; x),$$
   where $h_{P, \ell}(v; x)$ (on $\ell \nmid v$) and $h_P(v; x)$ depend on $v$ ONLY through $v \bmod P$ (zero dependence on $v \bmod \ell$!).
2. **Fibre-Minimum Witness Certification (Corollary 2A):** Let $x^* \in \arg\min_{x \in G_P} H_{P,\ell}(V; x)$. Then the fibre $F_\ell(x^*) \subset R_{P\ell}$ contains at least $(\ell - 1) - H_{\min}(V; P, \ell) \ge (\ell - 1) - H_{\min}(V; P)$ exact lonely witnesses. In particular:
   - If $H_{\min}(V; P) < \ell - 1$, then $\operatorname{LRC}(n)$ holds unconditionally, AND every dodge-free prime $\ell \in [H_{\min}(V; P) + 2,\; \lfloor \frac{p_{r+1}(n+1)}{P} \rfloor]$ is certified simultaneously with zero knowledge of $v \bmod \ell$.
   - This strictly dominates the additive union bound on $R_{P\ell}$ whenever $H_P(V; x)$ is non-constant across $G_P$.
3. **Small-$\ell$ Zero-Hit Drop-Out (Corollary 2B):** At any prime $\ell \in \mathcal{L}_{r_0, r}(n) := \{\text{prime } \ell \ge p_{r+1} : P\ell \le p_{r+1}(n+1)\}$, every runner $v \in V$ with $\gcd(v, P) \ge \frac{P\ell}{n+1}$ satisfies $B_{P,\ell}(g_0; n) = 0$ and contributes **zero** to $H_{P,\ell}(V; x)$ for every $x \in G_P$. Consequently, sweeping $\ell$ downward in $\mathcal{L}_{r_0, r}(n)$ silences all medium divisors $g_0 \ge \frac{P\ell}{n+1}$ at the cost of a smaller fibre $\ell - 1$.
4. **Uniform Flatness Obstruction:** Any counterexample $V$ avoiding $P\ell \mid v$ for all $\ell \in \mathcal{L}_{r_0, r}(n)$ must satisfy the simultaneous flatness constraints
   $$H_{P,\ell}(V; x) \ge \ell - 1 \qquad \text{for EVERY } x \in G_P \text{ and EVERY } \ell \in \mathcal{L}_{r_0, r}(n).$$

### Proof (HYPOTHESIS)

Fix $v \in V$ with $P\ell \nmid v$ and $x \in G_P$.
- If $\ell \mid v$, then $P \nmid v$, so $g = g_0\ell$ and $q' = P' \le P \le n+1$, giving $B(g) = 0$ and $\#(S_{P\ell}(v) \cap F_\ell(x)) = 0 = h_{P,\ell}(v; x) \le h_P(v; x)$.
- If $\ell \nmid v$ and $g_0 \ge p_{r+1}$ (including $g_0 = P$ since $P \ge p_{r+1}$), then $q' = P'\ell \le \frac{p_{r+1}(n+1)}{p_{r+1}} = n+1$, so $B(g_0) = 0$ and $\#(S_{P\ell}(v) \cap F_\ell(x)) = 0 = h_{P,\ell}(v; x) = h_P(v; x)$.
- If $\ell \nmid v$ and $1 \le g_0 < p_{r+1}$, then $P' = P/g_0 \ge 2$, $v_0 := v/g_0$ satisfies $\gcd(v_0, P'\ell) = 1$, and $B := B_{P,\ell}(g_0; n) \le B_{\max}(g_0) \le p_{r+1} - 1 < \ell$ (using $p_{r+1}/g_0 \notin \mathbb{Z}$ for $1 < g_0 < p_{r+1}$). For $a \in F_\ell(x)$, $a \equiv x \pmod P$ fixes $a \bmod P'$ uniquely, while $a \bmod \ell$ ranges over $(\mathbb{Z}/\ell\mathbb{Z})^\times$. By CRT ($\gcd(P, \ell) = 1$), $a \mapsto u := (v_0 a) \bmod (P'\ell)$ is a bijection from $F_\ell(x)$ onto $\{u \in \{1, \dots, P'\ell - 1\} : u \equiv r_x \pmod{P'},\; \ell \nmid u\}$. Since $B < \frac{P'\ell}{n+1} \le \frac{P'\ell}{2}$, the hit intervals $[1, B]$ and $[P'\ell - B, P'\ell - 1]$ are disjoint; and since $B < \ell$, NO integer $u \in [1, B]$ and NO $w = P'\ell - u \in [1, B]$ is divisible by $\ell$. Thus the exact hit count on $F_\ell(x)$ is $\#\{1 \le u \le B : u \equiv r_x \pmod{P'}\} + \#\{1 \le w \le B : w \equiv P' - r_x \pmod{P'}\} = \mathcal{C}(B, r_x, P') + \mathcal{C}(B, P' - r_x, P') = h_{P,\ell}(v; x) \le h_P(v; x)$.

Summing over $v \in V$ gives $\#(\bigcup_{v \in V} S_{P\ell}(v) \cap F_\ell(x)) \le H_{P,\ell}(V; x) \le H_P(V; x)$, immediately yielding Corollaries 2A, 2B, and Part 4. $\square$

---

## 4. Theorem 3 — Prime-Extended Multi-Modulus Exhaustion Cost, $\varphi(P)\times$ Fibre-Restricted Oracle, & Honest Frontier (HYPOTHESIS / OBSERVED)

### Statement (HYPOTHESIS)

Let $P = P_{r_0, r} \ge p_{r+1}$ ($r \ge r_0 + 2$) and $\mathcal{L}_{r_0, r}(n) = \{\text{prime } \ell \ge p_{r+1} : P\ell \le p_{r+1}(n+1)\}$.

1. **Multi-Prime Dodge Height Floor:** Let $m_r := \#\{v \in V : P \mid v\}$. If every prime $\ell \in \mathcal{L}_{r_0, r}(n)$ is dodged (i.e., for each $\ell \in \mathcal{L}_{r_0, r}(n)$, some $v \in V$ satisfies $P\ell \mid v$), then $m_r \ge 1$ and
   $$\prod_{\substack{v \in V \\ P \mid v}} \frac{v}{P} \;\ge\; \prod_{\ell \in \mathcal{L}_{r_0, r}(n)} \ell \qquad \Longrightarrow \qquad \max(V) \;\ge\; P \cdot \left(\prod_{\ell \in \mathcal{L}_{r_0, r}(n)} \ell\right)^{1/m_r}.$$
   *Proof:* The primes in $\mathcal{L}_{r_0, r}(n)$ are distinct, so if each $\ell$ divides at least one quotient $v/P$ ($v \in V, P \mid v$), their product divides the product of those $m_r$ quotients, which is bounded above by $(\max(V)/P)^{m_r}$. $\square$

2. **$\varphi(P)\times$ Fibre-Restricted Fast Oracle (OBSERVED):** Even when $H_{\min}(V; P, \ell) \ge \ell - 1$ (so Theorem 2's pigeonhole bound does not certify automatically), restricting exact rational witness verification to the minimum-load fibre $F_\ell(x^*)$ reduces the search space by a factor of $\varphi(P)$ ($48\times$ at $P_4 = 210$) while concentrating on the lowest-density slice of $R_{P\ell}$. On the heavy $10^{50}$ Boss #2 benchmark in Check 5 (`n = 1000`, `raw sum = 4320`, `avg = 90`, `H_min = 78 > 46` at $x^* = 17$), searching only the $46$ points of $F_{47}(17)$ finds **$8$ exact verified lonely witnesses**.

---

## 5. Exact Verification Summary (`python3 -B -W error`, 6/6 Checks, 5.34s)

| Check | Scope | Result | Status |
|:---|:---|:---|:---|
| **Check 1** | 6 squarefree $S_0$-omitted moduli (`82` proper divisors) + non-squarefree $m = p_4^2 = 49$ (`q = 735`) | Exact brute-force match on $H_q(1) \le 2\Psi$, squarefree sharpening, $S_0$-powers, and $0$-hit laws | **REPRODUCED** |
| **Check 2** | Pure `Fraction` sweep $r_0 \in \{0, 1, 2, 3\}$, $r \le 499$ | Exact $r^*(0..3) = 4, 12, 30, 62$, Bertrand $r_{\mathrm{bert}}(0..3) = 9, 30, 91, 205$, floors `5.2887%`, `7.3221%`, `8.9474%`, `9.5823%` | **REPRODUCED** |
| **Check 3** | $P_{1, 12} = 3{,}710{,}369{,}067{,}405$, Bertrand $P_{1, 30}$, and concrete $10^{50}$ $\{2,3,5,7\}$-free set on $R_{210}$ | Exact zero-escape window width `1,471,500,678` (`surplus = 17,658,008,136`), Bertrand `14.4610 > 14`, `20 >= 8` witnesses | **REPRODUCED** |
| **Check 4** | `2,328` brute-force $(v, x)$ fibre checks + $10^{50}$ skewed Boss #2 (`n = 1000`, `P_4 = 210`) | `0` discrepancies; raw union fails `3.53x` (`7800 > 2208`), yet `H_min = 22` certifies all `6` primes `[29..47]` (`28 >= 24` on $F_{47}(1)$) | **REPRODUCED** |
| **Check 5** | $\mathcal{L}_{0, 4}(2000)$ (`23` primes, `39` digits), $\mathcal{L}_{0, 4}(5000)$ (`51` primes, `101` digits) + heavy $10^{50}$ Boss #2 | `m_4 = 2` dodge forces $\max(V) > 10^{52}$ at $n = 5000$; $48\times$ fibre search on $F_{47}(17)$ finds `8` exact witnesses despite `H_min = 78 > 46` | **OBSERVED** |
| **Check 6** | Pure `{2,3,5,7}` $10^{50}$ Boss #2 (Part A) + Coprime+Composite Hybrid (Part B) across all $11$ primes in $\mathcal{L}_{0, 4}(1000)$ | Part A: Small-$\ell$ drop-out at $\ell = 11, 13$ silences all `750` $g_0 \ge 3$ runners (`H_min = 6 < 10`, beating raw union `500 > 480`). Part B: Hybrid (`350, 250, 200, 200`) defeats all $11$ primes (`min/(ell-1) >= 3/2`) | **OBSERVED** |

---

## 6. Honest Remaining Frontier (OPEN)

Check 6B isolates the exact remaining obstruction for raw fibre-minimum projection across $\mathcal{L}_{r_0, r}(n)$:

- **Uniform-Flatness Coprime + Composite Hybrid (OPEN):** When $V$ mixes a substantial coprime fraction ($g_0 = 1$, which remains active even at the smallest primes $\ell \approx p_{r+1}$) with uniformly distributed small-divisor runners ($g_0 \in \{2, 3, 5\}$, which drive up fibre load at large $\ell$), every individual prime $\ell \in \mathcal{L}_{r_0, r}(n)$ can satisfy $H_{P, \ell}(V; x) \ge \ell - 1$ at every $x \in G_P$ (`min / (ell - 1) >= 3/2` across all $11$ primes in Check 6B).
- **Why this sharpens the next attack (OPEN):** Because the runners with $\ell \nmid v$ participate simultaneously across EVERY $\ell \in \mathcal{L}_{r_0, r}(n)$, defeating ALL fibres $F_\ell(x)$ across all $\ell \in \mathcal{L}_{r_0, r}(n)$ requires the residues $\{v \bmod \ell\}$ to tile $(\mathbb{Z}/\ell\mathbb{Z})^\times$ with near-zero overlap on EVERY prime $\ell$ simultaneously—an algebraic/CRT overlap constraint directly connecting Theorem 2's fibre projection to PR #117–#118's Adaptive-$\delta^*$ CRT-Distortion and PR #116's Discrete Overlap Sieve inside a single fibre $F_\ell(x^*)$.

---

## 7. Literature & Prior-Art Connections

- **Bertrand's Postulate (Chebyshev 1852, KNOWN):** Elementary prime existence in $(M, 2M)$ for all $M \ge 2$; powers Theorem 1(3A) with zero asymptotic error terms.
- **Mertens' Third Theorem (Mertens 1874, KNOWN):** $\prod_{p \le x} (1 - 1/p) \sim e^{-\gamma}/\ln x$; guarantees finite crossings $r^*(r_0)$ and $r_{\mathrm{bert}}(r_0)$ for every fixed $r_0 \ge 0$.
- **Dai, Li, Li, & Yi (`arXiv:2611.15110v1`, Nov 11, 2026, OPEN preprint):** CRT Distortion on product residue groups; directly complements Theorem 2 when $H_{\min}(V; P, \ell) \ge \ell - 1$.
- **Internal lineage (OPEN PRs):** Extends PR #115 (full primorial density floor), PR #116 (squarefree primorial cap & multi-modulus stacking), and PRs #117–#118 (CRT-Distortion & Audit #5 Adaptive-$\delta^*$ oracle).
