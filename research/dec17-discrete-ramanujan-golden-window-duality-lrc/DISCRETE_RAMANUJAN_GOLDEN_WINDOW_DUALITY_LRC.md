# Discrete Ramanujan–Totient Measures $\nu_q^*$, Golden-Window Excess-Divisibility Duality, Exact All-$n$ `Almost-Wills` Closure, and the Discrete–Continuous Hybrid LRC Sieve

## 1. Question, Claim Status, and Conventions

- **Question:** Every continuous sieve $\mathbb{E}_\mu[P(M_V)] > 0$ with $d\mu \ll dt$ (PRs #62–#69) is structurally barred from certifying tight zero-measure sets like Wills $\{1, 2, \dots, n\}$ (where $g(V; \frac{1}{n+1}) = 0$) and loses margin on excess-divisible speed sets. What happens when we replace continuous measures by the **discrete Ramanujan–totient probability measure**
  $$\nu_q^* := \frac{1}{\varphi(q)} \sum_{\substack{1 \le a \le q \\ \gcd(a, q) = 1}} \delta_{a / q} \qquad \left(\widehat{\nu_q^*}(k) = \frac{c_q(k)}{\varphi(q)}\right)$$
  supported on primitive $q$-th roots of unity — and how does its **Golden Window** $q \in [n+1, 2n+1]$ interact as an exact structural dual with our continuous Sperner–Euler + degree-7 Bonferroni sieve (PRs #68–#69)?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Theorem 1 (Exact Closed-Form Collision Law $p_q(v)$, $g$-Divisor Annihilation, and Golden-Window Balls-into-Bins Identity on $\nu_q^*$):** `HYPOTHESIS` (exact elementary proofs below, awaiting independent review) + `REPRODUCED` (Check 1, pure `int`/`Fraction`).
  - **Theorem 2 (Tight-Set Elimination, Sharp Golden-Window Obstruction of `Almost-Wills`, and Exact Closed-Form All-$n$ Closure of `Almost-Wills` for Every $n \ge 2$):** `HYPOTHESIS` + `REPRODUCED` (Check 2, verified for ALL $n = 2..1000$ and 8 tight $g = 0$ sets up to Wills $n = 1000$).
  - **Theorem 3 (Excess-Divisibility Degree-1 Duality & Golden-Window Inverse Structural Theorem):** `HYPOTHESIS` + `REPRODUCED` (Check 3).
  - **Theorem 4 (Blind 2-Stage Discrete–Continuous Dual Certifier Across 16 Diverse Speed Families up to $N = 501$ + Independent Witnesses):** `REPRODUCED` (Checks 4–5, pure `int`/`Fraction`, `1.79s`).
  - **Honest Boundaries (Golden-Window Barrier on `Almost-Wills n = 100`, Continuous Barrier on Tight `Wills {1..15}`, Primorial Scaling on `Almost-Wills n = 30`):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$, collision count $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$.

---

## 2. Theorem 1: Exact Collision Law, $g$-Divisor Annihilation, & Golden-Window Balls-into-Bins (`HYPOTHESIS` + `REPRODUCED`)

For any integer $q \ge n + 1$, define the discrete collision radius $K_q := \lceil \frac{q}{n+1} \rceil - 1 \ge 0$ and Legendre's totient count $\Phi(x, M) := |\{1 \le k \le x : \gcd(k, M) = 1\}|$. Notice that $\nu_q^*$ is **intrinsically self-muting** at $t = 0$ and at every proper rational $a/d$ ($d \mid q, d < q$) because $\gcd(a, q) = 1$ excludes every proper divisor from its support.

### Theorem 1 (Exact Closed-Form Collision Law & Golden-Window Specialization)
1. **Exact Collision Probability for All $q \ge n + 1$ and All $v \in \mathbb{Z}_{>0}$:** Setting $g := \gcd(v, q)$,
   $$p_q(v) := \nu_q^*\!\left(\|v t\| < \frac{1}{n+1}\right) = \begin{cases} 1 & q \mid v, \\[4pt] 0 & K_q < g < q, \\[4pt] \dfrac{2\,\Phi\!\big(\lfloor K_q / g \rfloor,\; q / g\big)}{\varphi(q / g)} & 1 \le g \le K_q. \end{cases}$$
   In particular, **every runner $v$ with $K_q < \gcd(v, q) < q$ has identically zero collisions on $\nu_q^*$**.
2. **Exact Golden-Window Specialization ($q \in [n + 1, 2n + 1]$):** Here $K_{n+1} = 0$ and $K_q = 1$ for all $q \in [n + 2, 2n + 1]$. Hence every runner $v$ with $1 < \gcd(v, q) < q$ is automatically lonely at every atom of $\nu_q^*$, giving:
   $$\mathbb{E}_{\nu_{n+1}^*}\!\big[M_V(\cdot; \delta_0)\big] = c_V(n+1), \qquad \mathbb{E}_{\nu_q^*}\!\big[M_V(\cdot; \delta_0)\big] = c_V(q) + \frac{2\,|V_{\mathrm{cop}}(q)|}{\varphi(q)} \quad (n + 2 \le q \le 2n + 1),$$
   where $c_V(q) := |\{v \in V : q \mid v\}|$ and $V_{\mathrm{cop}}(q) := \{v \in V : \gcd(v, q) = 1\}$.
3. **Exact Golden-Window Balls-into-Bins Identity:** For any $q \in [n + 2, 2n + 1]$ with $c_V(q) = 0$, let $H_q := \frac{\varphi(q)}{2}$ be the number of unordered $\pm$-pairs in $(\mathbb{Z}/q\mathbb{Z})^\times / \{\pm 1\}$, let $N_{q, x} := |\{v \in V_{\mathrm{cop}}(q) : v \equiv \pm x \pmod q\}|$, and let $Z_0(q) := H_q\,\nu_q^*(M_V = 0)$ be the exact number of lonely $\pm$-pairs. Then
   $$Z_0(q) = \big(H_q - |V_{\mathrm{cop}}(q)|\big) + \sum_{x \in (\mathbb{Z}/q\mathbb{Z})^\times / \{\pm 1\}} (N_{q, x} - 1)_+.$$

*Proof.* For $a \in (\mathbb{Z}/q\mathbb{Z})^\times$, $\|v a / q\| < \frac{1}{n+1} \iff \min(r, q - r) \le K_q$ where $r = v a \bmod q$. As $a$ ranges uniformly over $(\mathbb{Z}/q\mathbb{Z})^\times$, $v a \bmod q$ ranges uniformly over the $\varphi(q/g)$ residues $k g \pmod q$ with $\gcd(k, q/g) = 1$. If $g = q$ then $r \equiv 0$ always ($p_q = 1$); if $K_q < g < q$ then every nonzero multiple of $g$ satisfies $\min(r, q - r) \ge g > K_q$ ($p_q = 0$); if $1 \le g \le K_q$ then exactly $2\,\Phi(\lfloor K_q / g \rfloor, q/g)$ values of $k$ satisfy $1 \le k g \le K_q$ or $q - K_q \le k g \le q - 1$, proving (1). Specializing to $K_q \in \{0, 1\}$ gives (2). For (3), when $c_V(q) = 0$ and $K_q = 1$, a coprime runner $v$ collides at $a/q$ iff $v a \equiv \pm 1 \pmod q \iff v \equiv \pm a^{-1} \pmod q$, so $M_V(a/q; \delta_0) = N_{q, a^{-1}}$. Summing the exact pointwise identity $\mathbf{1}_{m = 0} = 1 - m + (m - 1)_+$ over the $H_q$ unordered $\pm$-pairs yields (3). $\square$

---

## 3. Theorem 2: Breaking Face #1 of the Wall — Tight Sets ($g = 0$) & Exact Closed-Form All-$n$ `Almost-Wills` Closure (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 2 (Tight-Set Elimination, Sharp Golden-Window Obstruction, & Complete All-$n$ `Almost-Wills` Proof)
1. **Universal Tight-Set / Zero-Measure Elimination:** Every speed set $V$ avoiding multiples of $n + 1$ ($c_V(n+1) = 0$) — including **all Tight Wills sets $\{1, \dots, n\}$ ($n \ge 1$)** and all known $g = 0$ tight sets with $(n+1) \nmid v$ (such as `{1,3,4,7}`, `{1,2,3,5,7}`, `{1,2,4,5,7}`) — satisfies $\mathbb{E}_{\nu_{n+1}^*}[M_V(\cdot; \delta_0)] = 0$, certifying full LRC with lonely mass $+1$.
2. **Sharp Golden-Window Obstruction of `Almost-Wills`:** For **every integer $n \ge 2$**, $V = \{1, 2, \dots, n - 1, n + 1\}$ satisfies **$Z_0(q) = 0$ for EVERY $q \in [n + 1, 2n + 1]$**. Thus the Golden Window $[n+1, 2n+1]$ alone can never solve LRC even for a 1-element perturbation of Wills.
3. **Complete Closed-Form All-$n$ Closure of `Almost-Wills`:** For **every integer $n \ge 2$** and $V = \{1, 2, \dots, n - 1, n + 1\}$:
   - **(Odd $n$, Degree-1 Markov):** For every odd $n \ge 3$, $\mathbb{E}_{\nu_{2(n+1)}^*}[M_V(\cdot; \delta_0)] = 1 - \frac{1}{\varphi(n+1)} < 1$, certifying full LRC at degree 1 on the immediate next shell $q = 2(n+1) = 2n + 2$.
   - **(All $n \ge 2$, Explicit Closed-Form Atom):** Let $p := p_{\min}(n)$ be the least prime not dividing $n$, and let $k \in \{1, \dots, p - 1\}$ be the unique inverse $k n \equiv 1 \pmod p$. Then
     $$t_* := \frac{k(n + 1) - 1}{p(n + 1)} \in \operatorname{supp}\!\big(\nu_{p(n+1)}^*\big)$$
     satisfies $\min_{v \in V} \|v t_*\| \ge \frac{1}{n+1}$ unconditionally.
   - **(Zero-Defect Degree-7 Bonferroni on $\nu_{p(n+1)}^*$):** On $\nu_{p(n+1)}^*$, $\max_a M_V(a/q; \delta_0) \le p - 1$; hence whenever $p_{\min}(n) \in \{2, 3, 5\}$, the degree-7 tuned-root polynomial $P_7^{(8)}(M_V)$ has **identically zero defect** ($R_7^{(8)} \equiv 0$) and $\mathbb{E}_{\nu_{p(n+1)}^*}[P_7^{(8)}(M_V)] = \nu_{p(n+1)}^*(M_V = 0) > 0$!

*Proof.* Part (1) is immediate from Theorem 1(2). For Part (2), at $q = n + 1$ we have $n + 1 \in V$, so $Z_0(n+1) = 0$. For $n + 2 \le q \le 2n + 1$, every coprime pair $\{\pm x\} \subset (\mathbb{Z}/q\mathbb{Z})^\times / \{\pm 1\}$ has a representative $x \in \{1, \dots, \lfloor q/2 \rfloor\} \subseteq \{1, \dots, n\}$ with $\gcd(x, q) = 1$: if $x \le n - 1$ then $x \in V$; if $x = n$ then $q \in \{2n, 2n+1\}$, where $\gcd(n, 2n) = n > 1$ is impossible and at $q = 2n+1$ the element $n + 1 \equiv -n \pmod{2n+1}$ lies in $V$. Hence every bucket is hit and $Z_0(q) = 0$.

For Part (3), when $n \ge 3$ is odd, $n + 1$ is even so $\varphi(2(n+1)) = 2\varphi(n+1)$; at $q = 2(n+1)$ ($K_q = 1$), $v = n+1$ and every even $v$ have $g \ge 2$ (zero collisions!), while the remaining coprime runners in $\{1, \dots, n-1\}$ number exactly $\varphi(n+1) - 1$ (since $n$ is omitted), giving $\mathbb{E}[M_V] = \frac{2(\varphi(n+1)-1)}{2\varphi(n+1)} = 1 - \frac{1}{\varphi(n+1)} < 1$. For general $n \ge 2$, note $p = p_{\min}(n) \le n + 1$ because the smallest prime factor of $n + 1$ does not divide $n$. Setting $a_* := k(n+1) - 1$, we have $\gcd(a_*, n+1) = 1$ and $a_* = k n + k - 1 \equiv k \in \{1, \dots, p-1\} \pmod p$, so $t_* \in \operatorname{supp}(\nu_{p(n+1)}^*)$ and $\|(n+1) t_*\| = \|a_*/p\| \ge \frac{1}{p} \ge \frac{1}{n+1}$. For any $v \in \{1, \dots, n-1\}$, $v t_* = \frac{k v}{p} - \frac{v}{p(n+1)}$:
- If $p \mid v$: then $p \le v \le n - 1$, so $\|v t_*\| = \frac{v}{p(n+1)} \ge \frac{1}{n+1}$.
- If $p \nmid v$: write $k v \equiv r \in \{1, \dots, p-1\} \pmod p$. Since $0 < \frac{v}{p(n+1)} < \frac{1}{p}$, if $r \ge 2$ then $\frac{r}{p} - \frac{v}{p(n+1)} \in (\frac{1}{p}, \frac{p-1}{p})$, so $\|v t_*\| \ge \frac{1}{p} \ge \frac{1}{n+1}$. If $r = 1$, then $k v \equiv 1 \equiv k n \pmod p \implies v \equiv n \pmod p$; since $v \le n - 1$, this forces $v \le n - p$, so $n + 1 - v \ge p + 1 > p$, giving $\|v t_*\| = \frac{1}{p} - \frac{v}{p(n+1)} = \frac{n + 1 - v}{p(n+1)} > \frac{1}{n+1}$.

Finally, at $q = p(n+1)$ ($K_q = p - 1$), $v = n+1$ has $g = n+1 \ge p > K_q$ (never collides!), and for each $r \in \{1, \dots, p-1\}$ at most one $v \in \{1, \dots, n-1\}$ satisfies $v a \equiv \pm r \pmod{p(n+1)}$ (since $n - 1 < p(n+1)/2$), proving $M_V(a/q; \delta_0) \le p - 1$. $\square$

---

## 4. Theorem 3: Excess-Divisibility Duality & Golden-Window Inverse Structural Theorem (`HYPOTHESIS` + `REPRODUCED`)

### Theorem 3 (Exact Duality Between Discrete Ramanujan $\nu_q^*$ and Continuous Sieves)
1. **Universal $q = d p$ Excess-Divisibility Degree-1 Criterion:** For any integer $d \ge 2$ and any prime $p \in (\frac{n+1}{d}, \frac{2n+1}{d}]$ with $p \nmid d$ and $c_V(d p) = 0$, if
   $$|V_{\mathrm{cop}}(d)| < \frac{\varphi(d)(p - 1)}{2} \qquad \left(\text{asymptotically } \frac{|V_{\mathrm{cop}}(d)|}{n} < \frac{\varphi(d)}{d}\right),$$
   then $\mathbb{E}_{\nu_{d p}^*}[M_V(\cdot; \delta_0)] \le \frac{2|V_{\mathrm{cop}}(d)|}{\varphi(d)(p-1)} < 1$, certifying full LRC at **degree 1**. Crucially, excess divisibility by $d$ (which creates the worst rational spikes $a/d$ for continuous Lebesgue/Euler sieves) is **precisely what hands $\nu_{d p}^*$ an instant degree-1 victory**.
2. **Golden-Window Inverse Structural Theorem:** Conversely, if a speed set $V$ defeats **every** Golden-Window Ramanujan measure $\{\nu_q^* : q \in [n+1, 2n+1]\}$, then $V$ is unconditionally forced to satisfy:
   - **(I1)** $c_V(n+1) \ge 1$ ($V$ contains a multiple of $n + 1$);
   - **(I2)** **Quasi-uniformity across every clean $q \in [n+2, 2n+1]$:** $|V_{\mathrm{cop}}(q)| \ge \frac{\varphi(q)}{2}$ (ruling out excess divisibility by any small $d$);
   - **(I3)** **Rigid mod-$q$ anti-collision bound:** $\sum_x (N_{q, x} - 1)_+ \le |V_{\mathrm{cop}}(q)| - \frac{\varphi(q)}{2}$ on every clean $q \in [n+2, 2n+1]$ (in particular, **zero $\pm$-collisions** whenever $2n+1$ is prime and clean).

*Proof.* Immediate from Theorem 1(2)–(3) using $|V_{\mathrm{cop}}(d p)| \le |V_{\mathrm{cop}}(d)|$ and $\varphi(d p) = \varphi(d)(p - 1)$. $\square$

---

## 5. Theorem 4: Blind 2-Stage Discrete–Continuous Dual Certifier Across 16 Families (`REPRODUCED`)

Checks 4–5 run a completely blind 2-stage certifier (zero hardcoded labels!) in pure `int`/`Fraction` (`1.79s` total across all 6 checks!):
- **Stage 1A/1B:** Golden-Window discrete Ramanujan $\nu_q^*$ ($q \in [n+1, 2n+1]$) via Degree-1 Markov $\mathbb{E}[M_V] < 1$ and Balls-into-Bins $Z_0(q) > 0$.
- **Stage 2A/2B:** On true Golden-Window defeaters (`Almost-Wills n = 30, 50, 60`), **dual certification** by BOTH higher-window discrete $\nu_{p(n+1)}^*$ with $P_7^{(8)}$ (`Stage 2A`) AND continuous Sperner–Euler $d\varpi_{14, 2}^{\mathrm{top}}$ (`Z = 32`) with $P_7^{(6, 12)}$ (`Stage 2B`):

| Unlabeled Speed Family $V$ | $N$ | Blind Winning Stage | Certified Margin / Count | Witness $t_*$ (`min \|\|v t*\|\|`) |
| --- | :---: | --- | --- | --- |
| `Tight Wills n=15` ($g = 0$) | $16$ | `Stage1A-Markov` ($q = 16$) | $\mathbb{E}[M_V] = 0$ (lonely mass $+1$) | `1/16` (`1/16`) |
| `Tight {1,2,4,5,7}` ($g = 0$) | $6$ | `Stage1A-Markov` ($q = 6$) | $\mathbb{E}[M_V] = 0$ (lonely mass $+1$) | `1/6` (`1/6`) |
| **`Tight Wills n=500` ($g = 0$!)** | **$501$** | `Stage1A-Markov` ($q = 501$) | $\mathbb{E}[M_V] = 0$ (lonely mass $+1$) | `1/501` (`1/501`) |
| `Hidden-13 + (n+1)` ($n = 22$) | $23$ | `Stage1B-GW-Bins` ($q = 43$) | $Z_0 = 1/21$ | `20/43` (`2/43`) |
| `Hidden-101 + (n+1)` ($n = 31$) | $32$ | `Stage1B-GW-Bins` ($q = 61$) | $Z_0 = 1/30$ | `3/61` (`2/61`) |
| **`Hidden-1009 + (n+1)` ($n = 50$!)** | **$51$** | `Stage1B-GW-Bins` ($q = 99$) | $Z_0 = 1/30$ | `47/99` (`2/99`) |
| `Triple 13,17,19 + (n+1)` | $48$ | `Stage1B-GW-Bins` ($q = 49$) | $Z_0 = 2/21$ | `4/49` (`2/49`) |
| `Rand n=100 [100..600]` | $101$ | `Stage1A-Markov` ($q = 195$) | $\mathbb{E}[M_V] = 46/48 < 1$ | `73/195` (`2/195`) |
| `AP n=200 {200..399}` | $201$ | `Stage1B-GW-Bins` ($q = 401$) | $Z_0 = 1/200$ | `1/401` (`2/401`) |
| `Rand n=200 [200..1200]` | $201$ | `Stage1A-Markov` ($q = 201$) | $\mathbb{E}[M_V] = 0$ | `1/201` (`1/201`) |
| `2D-GAP 14x14` | $197$ | `Stage1B-GW-Bins` ($q = 231$) | $Z_0 = 1/60$ | `68/231` (`2/231`) |
| **`3D-GAP 6x6x6`** | **$217$** | `Stage1A-Markov` ($q = 430$) | $\mathbb{E}[M_V] = 83/84 < 1$ | `123/430` (`29/430`) |
| **`Primes(300)`** | **$301$** | `Stage1A-Markov` ($q = 301$) | $\mathbb{E}[M_V] = 0$ | `1/301` (`1/301`) |
| `Almost-Wills n=30` *(GW Defeater)* | $31$ | `Stage2A` ($q = 217$) + `Stage2B` ($S_{14,2}$) | `P7A8 = +0.00833` / `S14,2 = +0.00028` | `94/217` (`1/31`) |
| `Almost-Wills n=50` *(GW Defeater)* | $51$ | `Stage2A` ($q = 153$) + `Stage2B` ($S_{14,2}$) | `P7A8 = +0.02083` (0-defect!) / `+0.00069` | `52/153` (`1/51`) |
| `Almost-Wills n=60` *(GW Defeater)* | $61$ | `Stage2A` ($q = 427$) + `Stage2B` ($S_{14,2}$) | `P7A8 = +0.00278` / `S14,2 = +0.00049` | `121/427` (`1/61`) |

---

## 6. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 explicitly records three sharp boundaries:
1. **Golden-Window Boundary (Check 6A):** `Almost-Wills n = 100` has $Z_0(q) = 0$ on all $101/101$ moduli $q \in [101, 201]$ (confirming Theorem 2(2)).
2. **Continuous Zero-Measure Boundary (Check 6B):** On tight `Wills {1..15}` ($g = 0$), continuous $S_{12, 1} + P_7^{(6,12)}$ stays $\le -2.83 \times 10^{-5} < 0$, whereas discrete $\nu_{16}^*$ gives $\mathbb{E}[M_V] = 0$ ($+1$).
3. **Primorial Multi-Window Boundary (Check 6C):** On `Almost-Wills n = 30` ($30 = 2 \cdot 3 \cdot 5$), all six multiples $q = 31 m$ ($m = 1..6$) fail ($Z_0 = 0$) before $p_{\min}(30) = 7$ wins at $q = 217$; in general, $p_{\min}(n) = O(\ln n)$ grows slowly along primorials $n = p_k\#$.
4. **Open Question (The Remaining Bridge to General LRC):** Theorem 3(2) shows that any speed set $V$ defeating all Golden-Window measures $\{\nu_q^* : q \in [n+1, 2n+1]\}$ must be quasi-uniform across all clean small divisors $d$ and have rigid low mod-$q$ $\pm$-collisions. Proving rigorously that those exact Golden-Window inverse constraints (I1)–(I3) force **either** a higher-window $\nu_{p(n+1)}^*$ victory **or** a continuous Sperner–Euler $d\varpi_{Q,r}^{\mathrm{top}} + P_7$ victory for **every** arbitrary $V$ (including sets with astronomically large speeds where many Golden-Window moduli $q$ divide elements of $V$!) remains the central open bridge.

---

## 7. Related Literature & Reproducibility

- **LRC, Tight Sets, & Modular/Lonely-Prime Reductions:** Wills (1967), Betke–Wills (1972), Cusick (1973), Bienia–Goddyn–Gvozdjak–Sebő–Tarsi (1998), Bohman–Holzman (2001), Goddyn–Wong (2006), Tao (2018), Malikiosis–Santos–Schymura (2025), Rosenfeld (2025), Hu–Jing (2025).
- **Ramanujan Sums:** Ramanujan (1918), Hardy–Wright (*An Introduction to the Theory of Numbers*).
- **Reproducible command (`1.79s`, 6/6 checks, 100% pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec17-discrete-ramanujan-golden-window-duality-lrc/check_discrete_ramanujan_golden_window_duality_lrc.py
  ```
