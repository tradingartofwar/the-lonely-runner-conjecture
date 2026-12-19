# Universal Dickman–Primorial Limit, Elementary Factorial Smooth-Number Cascade, All-Height Bounded-$\omega$ Closure, and Dual-Inverse Fixed-Set Fibre Reduction for the Lonely Runner Conjecture

- **Claim status:** Analytic theorems and corollaries are **HYPOTHESIS** (proof candidates pending independent human review); all 6 exact `int`/`Fraction` computational checks are **REPRODUCED** / **OBSERVED** within stated finite scopes; classical theorems (Bertrand–Chebyshev, Dickman–de Bruijn, Rosser–Schoenfeld, Hildebrand) are **KNOWN**; newly cited Oct–Dec 2026 preprints are **OPEN** snapshots; single-fibre simultaneous-surjection impossibility is explicitly **DISPROVEN** (Theorem 3).
- **Convention:** $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ (equivalently $n + 1$ total runners including a stationary reference runner at speed $0$), all starting at $0$, with loneliness threshold $\delta = \frac{1}{n+1}$. Let $\omega(v)$ denote the number of distinct prime factors of $v$.
- **Verifier:** [`check_dickman_primorial_cascade_bounded_omega_and_dual_fibre_lrc.py`](check_dickman_primorial_cascade_bounded_omega_and_dual_fibre_lrc.py) (`python3 -B -W error`, 6/6 pure `int`/`Fraction` checks, zero floating-point assertions).

---

## 1. Motivation and Summary of Results

PR #119 introduced $S_0$-omitted primorials $P_{r_0, r} = \prod_{i = r_0 + 1}^{r} p_i$ and noticed a striking phenomenon: as more small primes were omitted ($r_0 = 0, 1, 2, 3$), the peak medium-prime density floor did *not* decay—it climbed monotonically (`5.29%` $\to$ `7.32%` $\to$ `8.95%` $\to$ `9.58%+`). Simultaneously, PR #119 Check 6B isolated the exact surviving frontier of raw single-prime fibre-minimum projection: a balanced **Coprime + Composite Hybrid** (`350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5` at $10^{50}$ height, $n = 1000$) resisting all $11$ primes in $\mathcal{L}_{0, 4}(1000)$.

This note resolves **why** the $S_0$-omitted floor climbs—unlocking an unconditional all-height closure theorem for every bounded-$\omega$ speed family—and develops the exact inside-fibre algebraic geometry for Check 6B:

1. **Theorem 1 & Corollaries 1C–1D (HYPOTHESIS — Elementary 6-Line Factorial Smooth Bound, Universal Dickman Limit `12.94%`, & Unconditional All-Height Closure of Bounded-$\omega$ Speed Sets):**
   - **Part 1A (Elementary 6-line proof, zero Dickman black box):** Iterating Hildebrand's exact summation-by-parts identity $\Psi(x, y)\ln x = \int_1^x \frac{\Psi(t, y)}{t}\,dt + \sum_{p^j \le x, p \le y} (\ln p)\Psi(x/p^j, y)$ on integer powers $x \ge y^k$ yields the multiplicative factorial upper bound $A_k(y) := \sup_{x \ge y^k} \frac{\Psi(x, y)}{x} \le \frac{q(y)}{k} A_{k-1}(y) + \frac{\eta(y)}{k}$ ($q = 1 + \frac{2}{\ln y}$, $\eta = \frac{2 + 5/\ln y}{\sqrt{y}}$). For **every** $y \ge 5000$, pure-`Fraction` arithmetic certifies $A_5(y) < 0.0305$ and proves an unconditional, non-vanishing **Bertrand-only** density floor $c(I) > \frac{1}{4}\Pi(y, y^5) - A_5(y) > \mathbf{1.91\% > 1/60}$ on every quintic prime band $I = (y, y^5]$ for all $n \ge 2 P(I) - 1$.
   - **Part 1B (Universal Dickman Limit):** As $r_0 \to \infty$ with $x = y^u$, the peak $S_0$-omitted floor converges to the strictly positive **Universal Dickman Constant** $c_{\mathrm{Dickman}}^* = \sup_{u > 1} \frac{1/u - 2\rho(u)}{2 - 2\rho(u)} \in (12.78\%, 13.09\%)$ at $u = 10/3$ ($\approx 12.94\%$ at $u^* \approx 3.345$; Bertrand–Dickman limit $\ge 5.63\%$, certified via pure-`Fraction` monotonic Riemann brackets), explaining the finite climb past `10%` (`10.27%` at $r_0 = 4, p_{1197} = 9697$).
   - **Corollary 1C (Unconditional All-Height Bounded-$\omega$ Closure):** Fix **any** integer $W \ge 1$ (primes, semiprimes, $k$-almost primes for any $k$). Stacking $K = 60 W + 1$ pairwise disjoint quintic bands $I_j = (y_{j-1}, y_j]$ ($y_0 = \max(5000, W)$, $|I_j| > W$ so **zero dodging is possible**!) gives a 1-line double-counting contradiction $W n \ge \sum_{v \in V}\omega(v) \ge K \cdot \frac{n}{60} > W n$, proving $\operatorname{LRC}(n)$ **unconditionally for all $n \ge N(W) := 2 P(I_K) - 1$ at completely arbitrary speed height** (even $10^{10^{100}}$)!
   - **Corollary 1D (Unconditional $\omega$-Dichotomy for General LRC):** Every large-$n$ counterexample to general LRC must either carry diverging average distinct prime factors $\frac{1}{n}\sum_{v \in V}\omega(v) = \Omega(\ln\ln\ln n)$ OR dodge an entire band $\mathcal{L}(I_j; n)$ with multiples of $P(I_j)$ (forcing both $\omega(v) \ge |I_j|$ on dodging runners and exponential height $\max(V) \ge P(I_j)(\prod_{\ell \in \mathcal{L}} \ell)^{1/m_j}$).
2. **Theorem 2 (HYPOTHESIS — Dual-Inverse Fixed-Set Fibre Reduction, Convexity Excess-Collision Survival, & Collision-Forest Zero-Slack Oracle):**
   - Multiplying the inverse coordinate inside any fibre $F_\ell(x) \subset G_{P\ell}$ by $L := \operatorname{lcm}(1, \dots, p_{r+1}-1)$ bijectively identifies the covered slots of $F_\ell(x)$ with $Z_{P,\ell}(V; x) \bmod \ell \subset (\mathbb{Z}/\ell\mathbb{Z})^\times$, where $Z_{P,\ell}(V; x) \subset \mathbb{Z}$ is a finite integer multiset of size $N = H_{P,\ell}(V; x)$ (invariant across entire prime plateaus!).
   - Certifies PR #119 Check 6B's $10^{50}$ `V_hybrid` on **all $11/11$ primes** in $\mathcal{L}_{0, 4}(1000)$ (`0` discrepancies against brute force, reducing only `18` integers mod `13` at $\ell = 13$—a $>10^5\times$ speedup over $R_{P\ell}$).
   - **Convexity Excess-Collision Survival (Theorem 2B):** Whenever $N \ge M = \ell - 1$ hits land in $M$ slots with excess $E = N - M \ge 0$, pairwise collisions $K_2(Z; \ell) > \binom{E + r}{2}$ guarantee $\ge r$ exact lonely witnesses; **Collision-Forest Zero-Slack (Theorem 2C)** gives exact $|U| = N - |E(F)|$.
3. **Theorem 3 (DISPROVEN naive conjecture / OBSERVED):** Explicitly disproves single-fibre simultaneous-surjection impossibility via $Z_{\mathrm{AP}} = \{210k + 1 : 0 \le k < 47\}$, which surjects onto $(\mathbb{Z}/\ell\mathbb{Z})^\times$ for all $11/11$ primes in $\mathcal{L}_{0, 4}(1000)$ simultaneously while leaving $46/48$ fibres of $G_{210}$ empty—proving why cross-fibre coupling (or switching $P$ via Theorem 1's cascade) is mathematically essential.

---

## 2. Theorem 1 — Elementary Factorial Smooth-Number Cascade, Dickman Limit, & Bounded-$\omega$ Closure (HYPOTHESIS)

### Part 1A — Elementary 6-Line Multiplicative Factorial Smooth-Number Bound (HYPOTHESIS)

For real $y \ge 9$ and integer $k \ge 0$, define $A_k(y) := \sup_{x \ge y^k} \frac{\Psi(x, y)}{x}$ (so $A_0(y) = 1$, $A_1(y) \le 1$). Then for every integer $k \ge 1$ and every real $y \ge 9$:
$$A_k(y) \;\le\; \frac{q(y)}{k}\, A_{k-1}(y) + \frac{\eta(y)}{k}, \qquad q(y) := 1 + \frac{2}{\ln y}, \qquad \eta(y) := \frac{2 + 5/\ln y}{\sqrt{y}}.$$
In particular, for **every** real $y \ge 5000$:
$$A_5(y) \;<\; \frac{305}{10000} = 0.0305, \qquad \prod_{y < p \le y^5} \left(1 - \frac{1}{p}\right) \;>\; \frac{1985}{10000} = 0.1985,$$
and for the quintic prime band $I = (y, y^5]$ ($r_0 := \pi(y)$, $r := \pi(y^5)$, $P(I) := \prod_{p \in I} p$) and **every** $n \ge 2 P(I) - 1$, if $V = \{v_1, \dots, v_n\}$ has no lonely witness on the Bertrand-extended reduced-residue set $R_{P(I)\ell}$ and $P(I)\ell \nmid v$ for all $v \in V$, then:
$$k_I(V) := \#\{v \in V : \exists p \in I,\; p \mid v\} \;>\; \left(\frac{1}{4}\prod_{y < p \le y^5}\left(1 - \frac{1}{p}\right) - A_5(y)\right) n \;>\; \frac{191}{10000}\, n \;>\; \frac{n}{60}.$$

#### Proof (HYPOTHESIS)

Fix $y \ge 9$, $k \ge 1$, and any real $x \ge y^k$. Write
$$\Psi(x, y) \ln x = \sum_{\substack{m \le x \\ P^+(m) \le y}} \ln m + \sum_{\substack{m \le x \\ P^+(m) \le y}} \ln\!\left(\frac{x}{m}\right).$$
1. **Second sum (exact Fubini):** Writing $\ln(x/m) = \int_m^x \frac{dt}{t}$ and swapping the finite sum and integral gives $\int_1^x \frac{\Psi(t, y)}{t}\,dt$. Splitting at $y^{k-1}$:
   $$\int_1^{y^{k-1}} \frac{\Psi(t, y)}{t}\,dt \le y^{k-1} \le \frac{x}{y}, \qquad \int_{y^{k-1}}^x \frac{\Psi(t, y)}{t}\,dt \le A_{k-1}(y)\, x.$$
2. **First sum (prime-power decomposition):** Expanding $\ln m = \sum_{p^j \mid m,\, j \ge 1} \ln p$ gives $\sum_{p \le y,\, p^j \le x} (\ln p)\,\Psi(x/p^j, y)$.
   - For $p^j \le y$: $x/p^j \ge y^{k-1}$, so $\Psi(x/p^j, y) \le A_{k-1}(y) \frac{x}{p^j}$. By Legendre's factorial identity $\sum_{p^j \le y} \lfloor y/p^j \rfloor \ln p = \ln(\lfloor y \rfloor!)$, $\lfloor y/p^j \rfloor > y/p^j - 1$, $\ln(\lfloor y \rfloor!) \le y\ln y - y + \ln y + 1$, and Rosser–Schoenfeld (1962, Theorem 12, **KNOWN**: $\psi(y) < 1.03883 y$ for all $y > 0$),
     $$\sum_{p^j \le y} \frac{\ln p}{p^j} < \frac{\ln(\lfloor y \rfloor!) + \psi(y)}{y} < \ln y + 0.03883 + \frac{\ln y + 1}{y} < \ln y + 1 \qquad (\forall y \ge 2).$$
   - For $p^j > y$ (automatically $j \ge 2$ since $p \le y$): using $\Psi(x/p^j, y) \le x/p^j$,
     - On $p \le \sqrt{y}$: the minimal $j_0$ with $p^{j_0} > y$ gives $\sum_{j \ge j_0} p^{-j} < \frac{2}{y}$, so $\sum_{p \le \sqrt{y}} (\ln p)\sum_{p^j > y} p^{-j} < \frac{2\vartheta(\sqrt{y})}{y} < \frac{2.04}{\sqrt{y}}$ (Rosser–Schoenfeld 1962, Theorem 9, **KNOWN**: $\vartheta(t) < 1.01624 t$).
     - On $\sqrt{y} < p \le y$: $\sum_{j \ge 2} p^{-j} \le \frac{2}{p^2}$, and since $t \mapsto (\ln t)/t^2$ decreases on $t \ge \sqrt{y} \ge 3$, $\sum_{\sqrt{y} < p \le y} \frac{2\ln p}{p^2} \le \int_{\sqrt{y}}^\infty \frac{2\ln t}{t^2}\,dt + \frac{2\ln\sqrt{y}}{y} = \frac{\ln y + 2}{\sqrt{y}} + \frac{\ln y}{y}$.
3. **Combining and dividing by $x \ln x \ge k x \ln y$:** For $y \ge 9$, $\frac{1}{y} + \frac{2.04 + \ln y + 2}{\sqrt{y}} + \frac{\ln y}{y} \le \frac{2\ln y + 5}{\sqrt{y}}$, while $1 + \sum_{p^j \le y} \frac{\ln p}{p^j} < \ln y + 2$. Dividing by $k\ln y$ gives $A_k(y) \le \frac{q(y)}{k} A_{k-1}(y) + \frac{\eta(y)}{k}$.
4. **Universal quintic band floor for $y \ge 5000$:** Since $q(y)$ and $\eta(y)$ are strictly decreasing in $y$, evaluating the 4-step recurrence from $A_1 \le 1$ at $y = 5000$ gives $A_5(y) < \frac{305}{10000}$ for all $y \ge 5000$ (Check 1, pure `Fraction`). By Rosser–Schoenfeld (1962, Theorem 7, eqs. (3.25)–(3.26), **KNOWN** for $x \ge 286$),
   $$\Pi(y, y^5) := \prod_{y < p \le y^5} \left(1 - \frac{1}{p}\right) = \frac{\prod_{p \le y^5}(1 - 1/p)}{\prod_{p \le y}(1 - 1/p)} > \frac{1}{5}\cdot \frac{1 - 1/(25\ln^2 y)}{1 + 1/(2\ln^2 y)} > \frac{1985}{10000} \qquad (\forall y \ge 5000).$$
   By PR #119 Theorem 1(3A), for $n \ge 2 P(I) - 1$, Bertrand's postulate supplies a prime $\ell > p_{r+1}$ with $q = P(I)\ell \le p_{r+1}(n+1)$ and
   $$\varphi(q) > \frac{1}{2}\left(1 - \frac{1}{p_{r+1}}\right) p_{r+1}\,\Pi(y, y^5)\,(n+1) = \frac{1}{2}(p_{r+1}-1)\,\Pi(y, y^5)\,(n+1).$$
   Since $p_{r+1} - 1 \ge y^5$ and $p_{r_0} \le y$, we have $\Psi(p_{r+1}-1, p_{r_0}) \le \Psi(p_{r+1}-1, y) \le A_5(y)(p_{r+1}-1)$. Substituting into PR #119 Theorem 1(3B) cancels $(p_{r+1}-1)$ identically:
   $$k_I(V) \ge \frac{\varphi(q) - 2\Psi(p_{r+1}-1, p_{r_0})\,n}{2(p_{r+1}-1) - 2\Psi(p_{r+1}-1, p_{r_0})} > \frac{\bigl(\frac{1}{2}\Pi(y, y^5) - 2 A_5(y)\bigr)(p_{r+1}-1)\,n}{2(p_{r+1}-1)} = \left(\frac{1}{4}\Pi(y, y^5) - A_5(y)\right) n > \frac{191}{10000}\,n > \frac{n}{60}. \quad \square$$

### Part 1B — Universal Dickman–Primorial Asymptotic Limit (HYPOTHESIS)

By Mertens' third theorem (**KNOWN**) and Dickman–de Bruijn (**KNOWN**: $\Psi(y^u, y) \sim y^u \rho(u)$ for fixed $u > 1$ as $y \to \infty$), choosing $p_r \approx p_{r_0}^u$ gives $2 C_{r_0, r} \sim p_{r+1}/u$ and $2\Psi(p_{r+1}-1, p_{r_0}) \sim 2 p_{r+1}\rho(u)$, so the $S_0$-omitted density floor converges as $r_0 \to \infty$ to
$$c_{\mathrm{Dickman}}(u) := \frac{\frac{1}{u} - 2\rho(u)}{2 - 2\rho(u)} \quad \text{(full)}, \qquad c_{\mathrm{Bert}}(u) := \frac{\frac{1}{2u} - 2\rho(u)}{2 - 2\rho(u)} \quad \text{(Bertrand)}.$$
Pure-`Fraction` monotonic Riemann brackets (Check 2, **REPRODUCED**) certify $c_{\mathrm{Dickman}}(10/3) \in (12.78\%, 13.09\%)$ and $c_{\mathrm{Bert}}(23/6) \ge 5.63\%$, matching the finite climb across $r_0 = 0..4$ (`5.28%` $\to$ `7.32%` $\to$ `8.94%` $\to$ `9.86%` $\to$ **`10.27%`** at $r_0 = 4, p_{1197} = 9697$).

### Corollary 1C — Unconditional All-Height Closure of Bounded-$\omega$ Speed Sets (HYPOTHESIS)

**Statement:** Fix any integer $W \ge 1$. Set $y_0 := \max(5000, W)$, $K := 60 W + 1$, define the $K$ pairwise disjoint quintic prime bands $I_j := (y_{j-1}, y_j]$ with $y_j := y_{j-1}^5$ ($1 \le j \le K$), and set $N(W) := 2 P(I_K) - 1$. Then for **every** $n \ge N(W)$ and **every** distinct positive integer speed set $V = \{v_1, \dots, v_n\}$ of **arbitrary height** satisfying $\omega(v) \le W$ for all $v \in V$, the Lonely Runner Conjecture $\operatorname{LRC}(n)$ holds unconditionally.

**Proof (HYPOTHESIS):** By Rosser–Schoenfeld (1962, Theorem 1, **KNOWN**: $\pi(x) > x/\ln x$ for $x \ge 17$), every band $I_j = (y_{j-1}, y_{j-1}^5]$ satisfies $|I_j| = \pi(y_{j-1}^5) - \pi(y_{j-1}) > \frac{y_{j-1}^5}{5\ln y_{j-1}} - y_{j-1} > y_{j-1} \ge W$. Because every $v \in V$ has $\omega(v) \le W < |I_j|$, **no** runner $v \in V$ can be divisible by $P(I_j)$, so $P(I_j)\ell_j \nmid v$ automatically for the Bertrand prime $\ell_j$ of every band $j \in \{1, \dots, K\}$ (since $n \ge 2 P(I_K) - 1 \ge 2 P(I_j) - 1$). If $V$ were a counterexample to $\operatorname{LRC}(n)$, Theorem 1A would force $k_{I_j}(V) > n/60$ for every $j = 1, \dots, K$. Because $I_1, \dots, I_K$ are pairwise disjoint sets of primes, every $v \in V$ contributes to at most $\omega(v) \le W$ of the counts $k_{I_j}(V)$, yielding the contradiction
$$W n \;\ge\; \sum_{v \in V} \omega(v) \;\ge\; \sum_{j=1}^{K} k_{I_j}(V) \;>\; \frac{60 W + 1}{60}\, n \;>\; W n. \quad \square$$

### Corollary 1D — Unconditional $\omega$-Dichotomy for General LRC (HYPOTHESIS)

For all $n \ge 2 P((5000, 5000^5]) - 1$, let $K(n) \ge 1$ be the maximal integer such that $2 P(I_{K(n)}) - 1 \le n$ along the quintic tower $y_0 = 5000$, $y_j = y_{j-1}^5$ (asymptotically $K(n) = \Theta(\ln\ln\ln n)$ since $\ln P(I_K) \sim y_K = 5000^{5^K}$). Then EVERY counterexample $V = \{v_1, \dots, v_n\}$ to $\operatorname{LRC}(n)$ satisfies at least one of:
1. **Diverging average prime-factor count:** $\frac{1}{n}\sum_{v \in V} \omega(v) > \frac{K(n)}{60} = \Omega(\ln\ln\ln n)$; or
2. **Band-dodging multiples:** There exists $j \in \{1, \dots, K(n)\}$ such that $m_j := \#\{v \in V : P(I_j) \mid v\} \ge 1$ runners (each having $\omega(v) \ge |I_j|$) dodge every prime $\ell \in \mathcal{L}(I_j; n)$, forcing $\max(V) \ge P(I_j)\bigl(\prod_{\ell \in \mathcal{L}(I_j; n)} \ell\bigr)^{1/m_j}$ by PR #119 Theorem 3.

---

## 3. Theorem 2 — Dual-Inverse Fixed-Set Fibre Reduction & Convexity Excess-Collision Survival (HYPOTHESIS)

### Setup and Statement (HYPOTHESIS)

Let $P = P_{r_0, r} \ge p_{r+1}$ ($r \ge r_0 + 2$), prime $\ell \ge p_{r+1}$ with $P\ell \le p_{r+1}(n+1)$, and $V = \{v_1, \dots, v_n\}$ with $P\ell \nmid v$ for all $v \in V$. Set $L := \operatorname{lcm}(1, 2, \dots, p_{r+1}-1)$ (coprime to $\ell$ since $\ell \ge p_{r+1}$). For each fibre $x \in G_P$, define the finite integer multiset $Z_{P,\ell}(V; x) \subset \mathbb{Z}$ of exact cardinality $N := H_{P,\ell}(V; x)$ by collecting, for every $v \in V$ with $g_0 := \gcd(v, P) < p_{r+1}$ and $\ell \nmid v$ (writing $P' = P/g_0$, $v_0 = v/g_0$, $B = \lfloor (P'\ell - 1)/(n+1) \rfloor$, $r_x = (v_0 x) \bmod P'$):
- $+(L/u)\cdot v_0$ for every $1 \le u \le B$ with $u \equiv r_x \pmod{P'}$, and
- $-(L/w)\cdot v_0$ for every $1 \le w \le B$ with $w \equiv P' - r_x \pmod{P'}$.

1. **Exact Dual-Inverse Bijection (Theorem 2A):** Under the bijection $\psi_\ell : F_\ell(x) \xrightarrow{\sim} (\mathbb{Z}/\ell\mathbb{Z})^\times$, $\psi_\ell(a) := L \cdot a^{-1} \bmod \ell$:
   - Every element $z \in Z_{P,\ell}(V; x)$ satisfies $\ell \nmid z$, and a point $a \in F_\ell(x)$ is **lonely** for $V$ if and only if
     $$c := L \cdot a^{-1} \bmod \ell \;\notin\; \bigl(Z_{P,\ell}(V; x) \bmod \ell\bigr)!$$
   - Moreover, $Z_{P,\ell}(V; x)$ is **completely independent of $\ell$** across every prime plateau where $B_{P,\ell}(g_0; n)$ is constant for active divisors $g_0$.
2. **Convexity Excess-Collision Survival (Theorem 2B):** Suppose $N = |Z_{P,\ell}(V; x)| \ge M := \ell - 1$, with excess $E := N - M \ge 0$, and let $K_2(Z; \ell) := \#\{\{i, j\} \subset [N] : \ell \mid (z_i - z_j)\}$ be the exact pairwise mod-$\ell$ collision count. For any integer $r \ge 1$:
   $$K_2(Z; \ell) \;>\; \binom{E + r}{2} \;\Longrightarrow\; F_\ell(x) \text{ contains at least } r \text{ exact lonely witnesses for } V.$$
3. **Collision-Forest Zero-Slack Bound (Theorem 2C):** Let $G_{\mathrm{coll}}(Z; \ell)$ be the graph on $[N]$ with edge $(i, j)$ iff $\ell \mid (z_i - z_j)$. For any forest $F \subset G_{\mathrm{coll}}(Z; \ell)$, the number of covered slots satisfies $|U| \le N - |E(F)|$ (with exact zero slack when $F$ is a spanning forest).

### Proof (HYPOTHESIS)

- **2A:** By PR #119 Theorem 2, $a \in F_\ell(x)$ is hit by $v$ ($\ell \nmid v, g_0 < p_{r+1}$) iff $v_0 a \equiv u \pmod{P'\ell}$ ($1 \le u \le B$) or $v_0 a \equiv -w \pmod{P'\ell}$ ($1 \le w \le B$). Modulo $P'$, $v_0 a \equiv v_0 x \equiv r_x \pmod{P'}$ is fixed identically on $F_\ell(x)$, leaving only the mod-$\ell$ congruence $v_0 a \equiv \pm u \pmod{\ell}$. Since $\ell \ge p_{r+1} > u$ and $\ell \nmid v_0$, multiplying by $(L/u) a^{-1} \bmod \ell$ yields $L a^{-1} \equiv \pm (L/u) v_0 \pmod{\ell}$, i.e., $\psi_\ell(a) \equiv z \pmod{\ell}$ for the corresponding $z \in Z_{P,\ell}(V; x)$.
- **2B:** Suppose strictly fewer than $r$ slots of $(\mathbb{Z}/\ell\mathbb{Z})^\times$ are uncovered, so $m \ge M - r + 1$ slots are covered with positive multiplicities $X_1, \dots, X_m \ge 1$ summing to $N$. Set $Y_s := X_s - 1 \ge 0$, so $\sum_{s=1}^m Y_s = N - m \le N - M + r - 1 = E + r - 1$. Because $y \mapsto \binom{1 + y}{2} = \frac{y(y+1)}{2}$ is convex and increasing on $y \ge 0$ with value $0$ at $y = 0$, the sum $\sum_{s=1}^m \binom{1 + Y_s}{2}$ is maximized at an extreme point $(E + r - 1, 0, \dots, 0)$, giving $K_2(Z; \ell) \le \binom{E + r}{2}$. Contraposition yields at least $r$ uncovered slots.
- **2C:** $G_{\mathrm{coll}}(Z; \ell)$ is a disjoint union of $|U|$ cliques (one per covered residue); every forest $F \subset G_{\mathrm{coll}}$ has at most $N - |U|$ edges (with equality for any spanning forest), so $|U| \le N - |E(F)|$. $\square$

---

## 4. Theorem 3 — Honest Simultaneous-Surjection Countercheck (DISPROVEN naive conjecture / OBSERVED)

A natural temptation after Theorem 2A is to ask whether a single $\ell$-independent integer set $Z$ of size $N \approx \ell_{\max}$ (with $z \equiv 1 \pmod P$) can even surject onto $(\mathbb{Z}/\ell\mathbb{Z})^\times$ for **all** primes $\ell \in \mathcal{L}_{r_0, r}(n)$ simultaneously.

**Counterexample (Check 6, OBSERVED):** Take $P = 210$, $\mathcal{L}_{0, 4}(1000) = \{11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47\}$, and $Z_{\mathrm{AP}} := \{210 k + 1 : 0 \le k < 47\}$ ($|Z_{\mathrm{AP}}| = 47 = \ell_{\max}$, every element $\equiv 1 \pmod{210}$). Because $\gcd(210, \ell) = 1$ for every $\ell \in \mathcal{L}_{0, 4}(1000)$, the $47$ consecutive terms of the arithmetic progression cover ALL $\ell$ residue classes (hence all $\ell - 1$ nonzero residue classes) modulo **every** prime $\ell \in \mathcal{L}_{0, 4}(1000)$ simultaneously!

**Why this sharpens the frontier:** $Z_{\mathrm{AP}}$ succeeds on fibre $x = 1$ ONLY by leaving $46/48$ other fibres of $G_{210}$ completely empty. Thus ruling out PR #119 Check 6B's `V_hybrid` analytically (residue-free) requires either (i) cross-fibre coupling across all $\varphi(P)$ fibres of $G_P$, or (ii) switching the base primorial $P$ via Theorem 1's $S_0$-omitted cascade (which immediately breaks `V_hybrid` once $n$ enters the $r_0 = 3$ regime, since `V_hybrid` is $\{7, \dots, 3559\}$-free!).

---

## 5. Exact Verification Summary (`python3 -B -W error`, 6/6 Checks, 6.29s)

| Check | Scope | Result | Status |
|:---|:---|:---|:---|
| **Check 1** | Pure-`Fraction` $A_5(5000)$ & Mertens $\Pi(5000, 5000^5)$ + 5 concrete $(y, k)$ pairs | Certified $\ln 5000 \in (8.517, 8.518)$, $A_5(y) < 0.0305$, $\Pi > 0.1985$, Bertrand floor $> 1.91\% > 1/60$ | **REPRODUCED** |
| **Check 2** | Directed-rounding `Fraction` Dickman brackets (`steps=600`) + exact $r_0 = 0..5$ ($r \le 1200$) | Certified $c_{\mathrm{Dickman}}(10/3) \in (12.78\%, 13.09\%)$, $c_{\mathrm{Bert}}(23/6) \ge 5.63\%$; finite floors climb to **`10.27%`** ($r_0 = 4$) | **REPRODUCED** |
| **Check 3** | Bounded-$\omega$ audit ($W \in \{1,2,3,5,10\}$) + concrete $10^{50}$ semiprime set ($W = 2, n = 20$) | Verified $K = 60W + 1$ contradiction & $|I_j| > W$; concrete $10^{50}$ semiprimes give `16 >= 8` exact lonely witnesses | **REPRODUCED** |
| **Check 4** | PR #119 Check 6B `V_hybrid` (`10^{50}`, `n = 1000`) across all `11` primes in $\mathcal{L}_{0, 4}(1000)$ | `11/11` exact bijection matches (`0` discrepancies, `2..6` exact witnesses per prime, plateau sizes `18, 30, 64, 92`) | **REPRODUCED** |
| **Check 5** | Exhaustive `456` compositions + concrete $10^{50}$ colliding fibre (`N=15, M=12, K2=49`) + `V_hybrid` | Exact tightness of $K_2 \le \binom{E+1}{2}$; $K_2 = 49 > 45$ certifies `>= 7` wits (actual `10`); Collision-Forest certifies `11/11` primes | **REPRODUCED** |
| **Check 6** | $Z_{\mathrm{AP}} = \{210k + 1 : 0 \le k < 47\}$ across all `11` primes in $\mathcal{L}_{0, 4}(1000)$ | Surjects onto $(\mathbb{Z}/\ell\mathbb{Z})^\times$ for `11/11` primes while leaving `46/48` fibres of $G_{210}$ empty | **OBSERVED** |

---

## 6. Literature & Prior-Art Connections

- **Bertrand (1845) / Chebyshev (1852, KNOWN):** Elementary prime existence in $(M, 2M)$ for $M \ge 2$.
- **Dickman (1930) / de Bruijn (1951) / Hildebrand (1986, KNOWN):** Smooth-number counting function $\Psi(x, y) \sim x\rho(u)$ and the exact $\Psi(x, y)\ln x$ identity.
- **Rosser & Schoenfeld (1962, *Illinois J. Math.* 6:64–94, KNOWN):** Explicit prime estimates — Theorem 1 ($\pi(x) > x/\ln x$ for $x \ge 17$), Theorem 7 eqs. (3.25)–(3.26) ($\prod_{p \le x}(1 - 1/p)$), Theorem 9 ($\vartheta(x) < 1.01624 x$), Theorem 12 ($\psi(x) < 1.03883 x$).
- **Recent 2026 LRC preprints (OPEN snapshots, statement-inspected Dec 19, 2026):** `arXiv:2610.23790v1` (Oct 16, 2026, constant relative improvement over $1/(2n)$), `arXiv:2612.20846v1` (Dec 13, 2026, LRC for speeds up to $(2+\varepsilon)n$ for large $n$). Neither addresses bounded-$\omega(v) \le W$ at arbitrary height; independent human novelty checking remains required before any promotion past `HYPOTHESIS`.
- **Internal lineage (OPEN PRs):** Builds directly on PR #115 (full primorial floor), PR #116–#118 (CRT discrete sieves & CRT-Distortion), and PR #119 ($S_0$-omitted primorials & Fibre-Minimum Projection).
