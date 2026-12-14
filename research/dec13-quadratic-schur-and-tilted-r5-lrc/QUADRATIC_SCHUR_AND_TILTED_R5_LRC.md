# Positive-$M_4$ Zero-$C_2$ Degree-5 Sieves ($Z_5^+$), Exact $r$-Body Convolution Lines, Quadratic-Schur Full LRC, and Arbitrary-Fraction Tilted $R_5$

- **Date:** December 13, 2026
- **Claim status:**
  - Theorems 1–4: `HYPOTHESIS` (complete analytic proof candidates awaiting independent human review).
  - Exact rational/integer verifications in [`check_quadratic_schur_and_tilted_r5_lrc.py`](check_quadratic_schur_and_tilted_r5_lrc.py): `REPRODUCED` / `OBSERVED` (100% pure `fractions.Fraction` and integer arithmetic; zero uncertified floating-point assertions).
  - External literature references (snapshot as of December 13, 2026): `LITERATURE`.
- **Convention:** Throughout this note, $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner at speed $0$. In the repository's total-runner convention ($N$ total runners, $k = N - 1$ moving runners), $n = k = N - 1$, and the full Lonely Runner Conjecture (LRC) threshold is $\delta_0 = \frac{1}{n + 1} = \frac{1}{N}$. All runners start at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$.

---

## Motivation: Pinching the Middle Gap from Both Sides Simultaneously

PR #29 and PR #30 exposed two complementary boundaries in the structure-vs.-randomness bridge for the general Lonely Runner Conjecture:

1. **From below (Pseudorandom side, PR #29):** The degree-3 zero-$C_2$ sieve $Q_{m^*}$ has pure independent budget $\Theta(1/n)$ at full LRC $\delta = \frac{1}{n + 1}$, which caps its Schur-triple tolerance at $\frac{4}{9}\, n = \Theta(n)$ — a full factor of $n$ short of the $\Theta(n^2)$ Balog–Szemerédi–Gowers / Freiman–Ruzsa threshold!
2. **From above (Structured-core side, PR #30):** Chamber-conditioned tilted $Q_{13/4}$ required a $2$-dimensional GAP core of size $n_1 \ge \lceil n/4 \rceil$ (at least $25\%$ of the runners) to drop the tail density below $\lambda = \frac{3}{2}$, and did not cover general $1$-dimensional arithmetic progression cores $q \cdot \{1, \dots, m\}$ with a dispersed tail.

This note breaks **both** barriers simultaneously using degree-5 zero-sieves:

1. **Theorem 1 (`HYPOTHESIS`):** Gives a 1-line rational parametrization $u_2(s) = \frac{s + 8}{4 s^2 + 58 s + 209},\; u_1(s) = s\, u_2(s)$ of the entire zero-$C_2$ degree-5 conic, discovers the exact finite-$n$ 4-body identity $a_{M_4}(n) = -u_2(2 u_1 + 19 u_2) + \frac{50 u_2^2}{n + 1}$ (proving $a_{M_4}(n) > 0$ for **all** $n \ge 5$ whenever $s \le -19/2$!), and isolates the positive-$M_4$ zero-$C_2$ witness **$Z_5^+$ at $s = -16$** ($u_1 = \frac{128}{305},\; u_2 = -\frac{8}{305}$), which achieves peak asymptotic Schur capacity $\frac{3487}{54432}\, n^2 \approx 0.06406\, n^2$ on $\{a_{C_2} = 0,\; a_{M_4} > 0\}$ while turning every positive 4-body additive quadruple ($v_1 + v_2 = v_3 + v_4$) into a **helpful** positive contribution!
2. **Theorem 2 (`HYPOTHESIS`):** Proves the exact $r$-fold Irwin–Hall convolution identity $T_r^{\mathrm{line}}(\vec{k}; \delta) = (X^{*r})(0) - (2\delta)^r$ for every unit-height $r$-body syzygy $\vec{k} \in \{\pm 1\}^r$ and $\delta \le \frac{1}{2r}$ (explicitly $2\delta - 4\delta^2$, $3\delta^2 - 8\delta^3$, $\frac{16}{3}\delta^3 - 16\delta^4 > 0$, $\frac{115}{12}\delta^4 - 32\delta^5 > 0$ for $r = 2, 3, 4, 5$), plus the universal $\pi$-free upper bound $|T_r^{\mathrm{line}}(k_1, \dots, k_r; \delta)| \le \frac{(2\delta)^{r - 2}}{3 a_{r-1} a_r}$ and guaranteed positivity for all symmetric 4-body relations $a(v_1 \pm v_2) = b(v_3 \pm v_4)$.
3. **Theorem 3 (`HYPOTHESIS`):** Certifies three new explicit **full LRC** ($\mathrm{ML}(V) > \frac{1}{n + 1}$) theorems in 100% pure `Fraction` arithmetic:
   - **Part A (Quadratic-Schur + Cubic-Quadruple + Quartic-5-Tuple Full LRC, all $n \ge 20$):** Breaks PR #29's $\Theta(n)$ ceiling by a full factor of $n$, tolerating up to **$\lfloor n^2 / 50 \rfloor$ Schur triples** ($\Lambda_3(V) = 1$, $w_1 w_2 \ge 10000 n^2$), up to **$\lfloor n^3 / 40 \rfloor$ completely arbitrary 4-body relations** (zero structure assumption on bad 4-tuples, exploiting $\mathbb{E}[X_1 X_2 X_3 X_4] \ge 0$!), and up to **$\lfloor n^4 / 1000 \rfloor$ 5-body relations** (each containing a good 4-tuple), with linear height $420 n$ on remaining 5-tuples!
   - **Part B (Arbitrary-Fraction 2D GAP Core + Dispersed Tail Full LRC, all $n \ge 12$):** Replaces PR #30's tilted $Q_{13/4}$ by tilted $R_5$ (universal floor $\frac{1}{9}$ for **all** $0 \le n_2 \le n$), eliminating the $25\%$ core-size threshold completely and working for **any** $0 \le n_1 \le n$!
   - **Part C (Arbitrary-Size 1D Arithmetic Progression Core $q \cdot \{1, \dots, m\}$ + Dispersed Tail Full LRC, all $n \ge 12$):** Covers any 1D Wills progression core up to $m \le \lfloor 3n / 4 \rfloor$ (containing up to $\sim 0.14\, n^2$ Schur triples!) via 1D tilted $R_5$.
4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Live uniform exact sweep-line evaluation of $Z_5^+$ ($s = -16$) across **8 hard Schur-dense benchmarks** (`Primes n=10, 12`, `2-rough n=10`, `5-rough n=10`, three dense subsets of $[1..35]$–$[1..50]$ with up to 10 Schurs and 35 additive quadruples, and PR #30's hybrid 2D GAP B1): $Q_{m^*}$ and $Z_5$ fail on **all 8/8**, $R_5$ fails on **6/8**, yet **$Z_5^+$ strictly certifies full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ uniformly on all 8/8**!

---

## Theorem 1 (`HYPOTHESIS`): Rational Parametrization of the Zero-$C_2$ Degree-5 Conic, Exact $a_{M_4}(n)$ Sign-Flip Identity, and $Z_5^+$

For $(u_1, u_2) \in \mathbb{R}^2$, consider the degree-5 zero-sieve polynomial
$$
P_{u_1, u_2}(a) := -(a - 1)(1 - u_1 a - u_2 a^2)^2 = 1 - a + \sum_{k=2}^5 c_k a^{\underline{k}} \;\le\; \mathbf{1}_{a = 0} \qquad (\forall\, a \in \mathbb{Z}_{\ge 0}).
$$
For $N_\delta = \sum_{i=1}^n X_i$ with $p = 2\delta = \frac{2}{n + 1}$ and centered indicators $Y_i = X_i - p$, expand $\mathbb{E}[P_{u_1, u_2}(N_\delta)] = P_{u_1, u_2}^{\mathrm{indep}}(n, \delta) + a_{C_2}(n) C_2 + a_{T_3}(n) T_3 + a_{M_4}(n) M_4 + a_{M_5} M_5$, where $M_r := \sum_{\text{distinct } i_1, \dots, i_r} \mathbb{E}[Y_{i_1} \cdots Y_{i_r}]$ ($C_2 = M_2$, $T_3 = M_3$).

1. **Exact 1-line rational parametrization of the zero-$C_2$ conic.** At the Poisson limit $\lambda = 2$,
   $$
   a_{C_2}(u_1, u_2) = 2 u_1 + 16 u_2 - 8 u_1^2 - 116 u_1 u_2 - 418 u_2^2.
   $$
   Every rational point $(u_1, u_2) \ne (0, 0)$ on $a_{C_2} = 0$ is uniquely parametrized by the rational slope $s = u_1 / u_2 \in \mathbb{Q}$ via
   $$
   u_2(s) = \frac{s + 8}{4 s^2 + 58 s + 209}, \qquad u_1(s) = s\, u_2(s).
   $$
2. **Exact finite-$n$ 4-body sign-flip identity.** For **every** $(u_1, u_2) \in \mathbb{R}^2$ and every integer $n \ge 5$,
   $$
   a_{M_4}(n) = -u_2 (2 u_1 + 19 u_2) + \frac{50 u_2^2}{n + 1}, \qquad a_{M_5} = -u_2^2.
   $$
   In particular, along the zero-$C_2$ conic we have $a_{M_4}(\infty) = -u_2(s)^2 (2 s + 19)$, so **every** $s < -\frac{19}{2}$ yields $a_{M_4}(\infty) > 0$, and **every** $s \le -\frac{19}{2}$ satisfies $a_{M_4}(n) > 0$ strictly for **all** finite $n \ge 5$.
3. **The positive-$M_4$ zero-$C_2$ witness $Z_5^+$ ($s = -16$).** Setting $s = -16$ yields $(u_1, u_2) = \big(\frac{128}{305}, -\frac{8}{305}\big)$ with exact falling-factorial expansion
   $$
   Z_5^+(a) = 1 - a + \frac{43232}{93025} a^{\underline{2}} - \frac{2448}{18605} a^{\underline{3}} + \frac{1472}{93025} a^{\underline{4}} - \frac{64}{93025} a^{\underline{5}} \;\le\; \mathbf{1}_{a = 0}
   $$
   and exact Poisson(2) invariants:
   $$
   \mathrm{Pure} = \frac{3487}{93025} \approx 0.03748, \quad a_{C_2} = 0, \quad a_{T_3} = -\frac{3024}{93025}, \quad a_{M_4} = +\frac{832}{93025} > 0, \quad a_{M_5} = -\frac{64}{93025},
   $$
   giving asymptotic Schur-triple capacity $\frac{3487}{18 \cdot 3024}\, n^2 = \frac{3487}{54432}\, n^2 \approx 0.06406\, n^2$ at full LRC $\delta = \frac{1}{n + 1}$.
4. **Universal finite-$n$ Newton forward-difference certificates (all $n \ge 5$).** For **every** integer $n \ge 5$ at $\delta = \frac{1}{n + 1}$:
   $$
   R_5^{\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) > \frac{1}{9}, \qquad Z_5^{+,\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) > \frac{3487}{93025}, \qquad a_{C_2}(Z_5^+;\; n) > 0.
   $$

### Proof of Theorem 1

**Part 1.** Evaluating $P_{u_1, u_2}(a)$ at $a = 0, \dots, 5$ and taking Newton forward differences yields the exact falling-factorial coefficients $c_5 = -u_2^2$, $c_4 = -9 u_2^2 - 2 u_1 u_2$, $c_3 = -19 u_2^2 - 10 u_1 u_2 - u_1^2 + 2 u_2$, and $c_2 = -8 u_2^2 - 8 u_1 u_2 - 2 u_1^2 + 2 u_1 + 4 u_2$. Direct substitution into $a_{C_2} = c_2 + 6 c_3 + 24 c_4 + 80 c_5$ yields $2 u_1 + 16 u_2 - 8 u_1^2 - 116 u_1 u_2 - 418 u_2^2$. Substituting $u_1 = s u_2$ and dividing by $u_2 \ne 0$ solves linearly for $u_2(s) = \frac{2 s + 16}{8 s^2 + 116 s + 418} = \frac{s + 8}{4 s^2 + 58 s + 209}$.

**Part 2.** Comparing leading powers in $-(a - 1)(1 - u_1 a - u_2 a^2)^2 = -u_2^2 a^5 + (u_2^2 - 2 u_1 u_2) a^4 + O(a^3)$ with $a^5 = a^{\underline{5}} + 10 a^{\underline{4}} + O(a^3)$ gives $c_5 = -u_2^2$ and $c_4 = -10 u_2^2 + (u_2^2 - 2 u_1 u_2) = -9 u_2^2 - 2 u_1 u_2$. In $\mathbb{E}[N_\delta^{\underline{5}}]$, the $M_4$-coefficient is $5(n - 4)p = \frac{10(n - 4)}{n + 1} = 10 - \frac{50}{n + 1}$, so
$$
a_{M_4}(n) = c_4 + \left(10 - \frac{50}{n + 1}\right) c_5 = (-9 u_2^2 - 2 u_1 u_2 - 10 u_2^2) + \frac{50 u_2^2}{n + 1} = -u_2 (2 u_1 + 19 u_2) + \frac{50 u_2^2}{n + 1}.
$$
Substituting $u_1 = s u_2$ gives $-u_2^2 (2 s + 19) + \frac{50 u_2^2}{n + 1}$, which is strictly positive for all $n \ge 5$ whenever $s \le -19/2$ and $u_2 \ne 0$.

**Parts 3–4.** Direct rational arithmetic at $s = -16$ gives $(u_1, u_2) = (\frac{128}{305}, -\frac{8}{305})$ and all listed fractions. For Part 4, clearing denominators expresses $9(n + 1)^5(R_5^{\mathrm{indep}}(n, \frac{1}{n+1}) - \frac{1}{9})$ (degree 4), $93025(n + 1)^5(Z_5^{+,\mathrm{indep}}(n, \frac{1}{n+1}) - \frac{3487}{93025})$ (degree 4), and $93025(n + 1)^3 a_{C_2}(Z_5^+; n)$ (degree 2) as polynomials in $m := n - 5 \ge 0$; exact Newton forward differences at $n = 5$ are all strictly positive ($[\frac{544}{3}, \frac{1120}{3}, \frac{992}{3}, \frac{472}{3}, 32]$, $[42896928, 43267938, 25830172, 8511336, 1199664]$, and $[2647680, 631328, 68928]$ respectively), certifying strict positivity for all $n \ge 5$. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Exact $r$-Fold Convolution Identity for Unit-Height $r$-Body Syzygy Lines

For any $r \ge 2$, $\vec{k} = (k_1, \dots, k_r) \in (\mathbb{Z} \setminus \{0\})^r$ with sorted magnitudes $1 \le a_1 \le \dots \le a_r$, and $\delta \in (0, 1/2)$, define the $r$-body syzygy-line cumulant $T_r^{\mathrm{line}}(\vec{k}; \delta) := \sum_{m \ne 0} \prod_{i=1}^r \widehat{Y}(m k_i)$.

1. **Exact Irwin–Hall convolution formula for unit-height syzygies.** For every $\vec{k} \in \{\pm 1\}^r$ and every $\delta \in (0, \frac{1}{2r}]$,
   $$
   T_r^{\mathrm{line}}(\vec{k};\; \delta) = (X^{*r})(0) - (2\delta)^r = \frac{2^{r - 1}}{(r - 1)!}\, \delta^{r - 1} \sum_{j = 0}^{\lfloor r/2 \rfloor} (-1)^j \binom{r}{j} \left(\frac{r}{2} - j\right)^{r - 1} - (2\delta)^r.
   $$
   Explicitly:
   - $r = 2$: $2\delta - 4\delta^2$ ($\delta \le 1/4$);
   - $r = 3$: $3\delta^2 - 8\delta^3$ ($\delta \le 1/6$, extends to $\delta \le 1/3$ by PR #29 Theorem 1);
   - $r = 4$ (additive quadruples $v_1 + v_2 = v_3 + v_4$): $\frac{16}{3}\delta^3 - 16\delta^4 > 0$ ($\delta \le 1/8$);
   - $r = 5$ ($v_1 + v_2 + v_3 = v_4 + v_5$): $\frac{115}{12}\delta^4 - 32\delta^5 > 0$ ($\delta \le 1/10$).
2. **Guaranteed positivity of symmetric 4-body syzygy lines.** Whenever $(|k_1|, |k_2|, |k_3|, |k_4|) = (a, a, b, b)$ (every symmetric relation $a(v_1 \pm v_2) = b(v_3 \pm v_4)$), $T_4^{\mathrm{line}}(\vec{k}; \delta) = \sum_{m \ne 0} \widehat{Y}(m a)^2 \widehat{Y}(m b)^2 \ge 0$ (strictly positive unless $2 a \delta \in \mathbb{Z}$ or $2 b \delta \in \mathbb{Z}$).
3. **Universal $\pi$-free upper bound.** For all $r \ge 2$, all $1 \le a_1 \le \dots \le a_r$, and all $\delta \in (0, 1/2)$,
   $$
   \big|T_r^{\mathrm{line}}(k_1, \dots, k_r;\; \delta)\big| \;\le\; \frac{(2\delta)^{r - 2}}{3\, a_{r - 1} a_r}.
   $$

### Proof of Theorem 2

**Part 1.** Since $\widehat{Y}(-m) = \widehat{Y}(m)$, signs of $k_i \in \{\pm 1\}$ drop out and $T_r^{\mathrm{line}}(\vec{k}; \delta) = \sum_{m \ne 0} \widehat{Y}(m)^r = (Y^{*r})(0)$ (as $\widehat{Y}(0) = 0$ and the $r$-fold periodic convolution $Y^{*r}$ is continuous for $r \ge 2$ with absolutely summable Fourier series). Writing $Y = X - 2\delta$ and noting that $X * 1 \equiv 2\delta$ on $\mathbb{T}$, every term $(X^{*j} * 1^{*(r - j)})(0)$ with $0 \le j \le r - 1$ equals $(2\delta)^j$, so
$$
(Y^{*r})(0) = (X^{*r})(0) + \sum_{j = 0}^{r - 1} \binom{r}{j} (-2\delta)^{r - j} (2\delta)^j = (X^{*r})(0) - (2\delta)^r.
$$
Since $r \delta \le 1/2$, the linear support $[-r\delta, r\delta]$ of $\mathbf{1}_{(-\delta, \delta)}^{*r}$ does not wrap around $\mathbb{T}$, so $(X^{*r})(0)$ equals the classical Irwin–Hall density of the sum of $r$ independent $\mathrm{Unif}(-\delta, \delta)$ variables evaluated at $0$, yielding the stated formula and exact closed forms for $r = 2, 3, 4, 5$.

**Parts 2–3.** Part 2 is immediate from $\widehat{Y}(-m) = \widehat{Y}(m) \in \mathbb{R}$. For Part 3, bound $|\widehat{Y}(m a_i)| \le 2\delta$ for $i = 1, \dots, r - 2$, $|\widehat{Y}(m a_{r-1})| \le \frac{1}{\pi |m| a_{r-1}}$, $|\widehat{Y}(m a_r)| \le \frac{1}{\pi |m| a_r}$, and sum using $\sum_{m \ne 0} \frac{1}{\pi^2 m^2} = \frac{1}{3}$. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Quadratic-Schur Full LRC and Arbitrary-Fraction Tilted $R_5$

1. **Part A — Explicit Quadratic-Schur, Cubic-Quadruple, and Quartic-5-Tuple Full LRC (all $n \ge 20$).** Let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ ($n \ge 20$) satisfy:
   - The unordered triples partition as $\binom{V}{3} = \mathcal{S}_3 \sqcup \mathcal{G}_3$ with $|\mathcal{S}_3| \le \lfloor n^2 / 50 \rfloor$, where every $\{v_1, v_2, v_3\} \in \mathcal{S}_3$ is a Schur triple $w_1 + w_2 = w_3$ (after dividing by $\gcd(v_1, v_2, v_3)$) with $w_1 w_2 \ge 10000 n^2$, and every triple in $\mathcal{G}_3$ has $R(v_1, v_2, v_3) \ge 420 n$;
   - The unordered 4-tuples partition as $\binom{V}{4} = \mathcal{B}_4 \sqcup \mathcal{G}_4$ with $|\mathcal{B}_4| \le \lfloor n^3 / 40 \rfloor$ (**completely arbitrary** 4-body relations!) and $R(v_1, \dots, v_4) \ge 420 n$ on $\mathcal{G}_4$;
   - The unordered 5-tuples partition as $\binom{V}{5} = \mathcal{B}_5 \sqcup \mathcal{G}_5$ with $|\mathcal{B}_5| \le \lfloor n^4 / 1000 \rfloor$, where every 5-tuple in $\mathcal{B}_5$ contains at least one 4-tuple from $\mathcal{G}_4$, and every 5-tuple in $\mathcal{G}_5$ has $R(v_1, \dots, v_5) \ge 420 n$.

   Then $\mathbb{E}[R_5(N_{1/(n+1)})] > 0$, certifying **strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$** (with **zero** separate hypothesis on pairwise GCDs $\Lambda_2$!).

2. **Part B — Arbitrary-Fraction 2D GAP Core ($0 \le n_1 \le n$) + Dispersed Tail Full LRC (all $n \ge 12$).** Let $n \ge 12$ and $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ ($n = n_1 + n_2$, **any** $0 \le n_1 \le n$), where $V_{\mathrm{core}}$ lies in a 2D non-negative GAP $\{\vec{a} \cdot \vec{\alpha} : 0 \le a_j \le L_j,\; \vec{a} \ne \vec{0}\}$ with $L_1 + L_2 + 1 \le \frac{n + 1}{2}$ and $L_{\max} := \max(L_1, L_2)$. If $R_{\mathrm{mod}}(\alpha_1, \alpha_2; v) \ge 500 L_{\max}$ for every $v \in V_{\mathrm{tail}}$ and $R(\alpha_1, \alpha_2, v_1, \dots, v_5) \ge \max(500 L_{\max},\; 500 n)$ for every 5 distinct speeds in $V_{\mathrm{tail}}$ (and $R(\alpha_1, \alpha_2) \ge 500 L_{\max}$ if $n_2 < 5$), then $\int_{\mathbb{T}} w(x)\, R_5(N_{1/(n+1)}^{\mathrm{tail}}(x))\, dx > 0$, certifying **$\mathrm{ML}(V) > \frac{1}{n + 1}$**.

3. **Part C — Arbitrary-Size 1D Arithmetic Progression Core $q \cdot \{1, \dots, m\}$ ($1 \le m \le \lfloor 3n/4 \rfloor$) + Dispersed Tail Full LRC (all $n \ge 12$).** Let $n \ge 12$ and $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ where $V_{\mathrm{core}} \subseteq \{q, 2q, \dots, m q\}$ for some $q \ge 1$ and $1 \le m \le \lfloor 3n / 4 \rfloor$. If $\frac{v}{\gcd(q, v)} \ge 350 m$ for every $v \in V_{\mathrm{tail}}$ and $R(q, v_1, \dots, v_5) \ge \max(350 m,\; 380 n)$ for every 5 distinct speeds in $V_{\mathrm{tail}}$, then $\int_{\mathbb{T}} \Lambda_r(q x - \theta^*)\, R_5(N_{1/(n+1)}^{\mathrm{tail}}(x))\, dx > 0$, certifying **$\mathrm{ML}(V) > \frac{1}{n + 1}$**.

### Proof of Theorem 3

**Part A.** First, for every pair $\{v_i, v_j\} \subset V$, choose any third speed $v_k \in V$. If $\{v_i, v_j, v_k\} \in \mathcal{G}_3$, then $R(v_i, v_j) \ge R(v_i, v_j, v_k) \ge 420 n$. If $\{v_i, v_j, v_k\} \in \mathcal{S}_3$ (a reduced Schur triple $w_1 + w_2 = w_3$ with $w_1 < w_2 < w_3$ and $w_1 w_2 \ge 10000 n^2$), then $\gcd(w_1, w_2) = \gcd(w_1, w_3) = \gcd(w_2, w_3) = 1$, so $R(v_a, v_b) \in \{w_2, w_3\} > \sqrt{w_1 w_2} \ge 100 n$. Thus $\Lambda_2(V) \ge 100 n$ automatically!

Expand $\mathbb{E}[R_5(N_\delta)] = R_5^{\mathrm{indep}}(n, \frac{1}{n + 1}) + \mathrm{Err}$ using $R_5(a) = 1 - a + \frac{77}{162} a^{\underline{2}} - \frac{23}{162} a^{\underline{3}} + \frac{1}{36} a^{\underline{4}} - \frac{1}{324} a^{\underline{5}}$ and Theorem 1(4) ($R_5^{\mathrm{indep}}(n, \frac{1}{n+1}) > \frac{1}{9}$ for all $n \ge 5$):
- **$r = 2$ (positive $c_2 = \frac{77}{162}$):** By PR #25 Theorem 3(1), $\mathbb{E}[X_i X_j] - p^2 \ge -\frac{2\delta}{\Lambda_2(V)} \ge -\frac{2}{(n + 1) \cdot 100 n}$, costing at most $\frac{77}{162} n(n - 1) \frac{2}{100 n(n + 1)} < \frac{77}{8100}$.
- **$r = 3$ (negative $c_3 = -\frac{23}{162}$):** Good triples $\mathcal{G}_3$ use PR #25 Theorem 3(2) ($\eta_3 = \frac{1}{490}$, $h_3 = 210 n$, $\delta h_3 \ge \frac{20}{21} \cdot 210$). Each Schur triple in $\mathcal{S}_3$ uses $\mathbb{E}[X_1 X_2 X_3] - p^3 = T_3 + p(\mathbb{E}[Y_1 Y_2] + \mathbb{E}[Y_1 Y_3] + \mathbb{E}[Y_2 Y_3]) \le 3\delta^2 + \frac{2}{3 \cdot 10000 n^2} + \frac{12\delta^2}{100 n}$ (via PR #29 Theorems 1–2 and PR #25 Theorem 3(1)); summing over $6|\mathcal{S}_3| \le \frac{6 n^2}{50}$ ordered triples and using $n^2 \delta^2 < 1$ bounds the Schur error by $\frac{23}{27 \cdot 50}(3 + \frac{1}{15000} + \frac{12}{2000})$.
- **$r = 4$ (positive $c_4 = \frac{1}{36}$):** Good 4-tuples $\mathcal{G}_4$ use PR #25 Theorem 3(2) lower bound ($\eta_4 = \frac{1}{305}$). Every bad 4-tuple in $\mathcal{B}_4$ satisfies $\mathbb{E}[X_1 X_2 X_3 X_4] \ge 0$ trivially, so its deficit below $p^4$ is at most $p^4 = \frac{16}{(n + 1)^4}$; summing over $24|\mathcal{B}_4| \le \frac{24 n^3}{40}$ ordered 4-tuples costs at most $\frac{1}{36} \cdot \frac{24 n^3}{40} \cdot \frac{16}{(n + 1)^4} < \frac{32}{3 \cdot 40 \cdot 20}$.
- **$r = 5$ (negative $c_5 = -\frac{1}{324}$):** Good 5-tuples $\mathcal{G}_5$ use PR #25 Theorem 3(2) upper bound ($\eta_5 = \frac{1}{224}$). Every bad 5-tuple in $\mathcal{B}_5$ contains a good 4-tuple from $\mathcal{G}_4$, so $\mathbb{E}[X_1 \cdots X_5] \le \mathbb{E}[X_1 \cdots X_4] \le p^4(1 + U_4(\eta_{4, \mathrm{up}}))$ ($\eta_{4, \mathrm{up}} = \frac{1}{308}$); summing over $120 |\mathcal{B}_5| \le \frac{120 n^4}{1000}$ costs at most $\frac{160}{27 \cdot 1000}(1 + U_4)$.

Exact `Fraction` evaluation certifies $|\mathrm{Err}| \le 0.110082 < \frac{1}{9} \approx 0.111111$ for all $n \ge 20$.

**Parts B & C.** By PR #28 Theorem 3 ($\frac{\partial}{\partial \mu_j} R_5^{\mathrm{indep}} \le -\frac{877}{10125} < 0$ on $[0, \frac{2}{n}]^n$) together with Theorem 1(4), for **every** $n \ge 5$ and **every** $0 \le n_2 \le n$,
$$
R_5^{\mathrm{indep}}\!\left(n_2, \frac{1}{n + 1}\right) \;\ge\; R_5^{\mathrm{indep}}\!\left(n, \frac{1}{n + 1}\right) \;>\; \frac{1}{9}.
$$
In Part B ($d = 2$), PR #30 Theorem 1A gives $r_j \ge \frac{1}{8 L_{\max}}$; applying PR #30 Theorem 2A/2B/2C ($r = 0, 1, \dots, 5$, $h_r = H / (r + 1)$) with $C_L = C_7 = 500$ and $\vec{\eta} = (\frac{1}{305}, \frac{1}{231}, \frac{1}{179}, \frac{1}{154})$ certifies $|\mathrm{Err}| \le 0.107253 < \frac{1}{9}$ for all $n \ge 12$. In Part C ($d = 1$), $q x \in (\delta, \frac{1 - \delta}{m})$ dodges all of $q \cdot \{1, \dots, m\}$ with midpoint $\theta^* = \frac{\delta + (1 - \delta)/m}{2}$ and half-width $r = \frac{n - m}{2 m (n + 1)} \ge \frac{3}{26 m}$ (for $m \le \frac{3}{4} n, n \ge 12$), so $r^{-2} \le \frac{676}{9} m^2$, $E_{\mathrm{vol}} = 0$, $R_{\mathrm{mod}}(q; v) = \frac{v}{\gcd(q, v)}$, and PR #30 Theorem 2B/2C ($h_r = H / r$) with $C_1 = 350, C_6 = 380$ and $\vec{\eta} = (\frac{1}{349}, \frac{1}{234}, \frac{1}{171}, \frac{1}{140})$ certifies $|\mathrm{Err}| \le 0.095864 < \frac{1}{9}$ for all $n \ge 12$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS` / `REPRODUCED`): Live Uniform Certifications of $Z_5^+$ on Eight Hard Schur-Dense Benchmarks

Running `python3 -W error research/dec13-quadratic-schur-and-tilted-r5-lrc/check_quadratic_schur_and_tilted_r5_lrc.py` completes in `~0.32s` using 100% pure `Fraction` / integer arithmetic and reproduces exact uniform sweep-line evaluations at full LRC $\delta = \frac{1}{n + 1}$ across eight hard Schur- and quadruple-dense speed sets:

| Speed set $V$ (uniform evaluation at $\delta = \frac{1}{n + 1}$) | $n$ | Schurs $S$ | Quads $Q_4$ | Exact $g$ | $Q_{m^*}$ | $R_5$ | $Z_5$ | **$Z_5^+$ ($s = -16$)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Primes $[2..29]$ | 10 | 4 | 19 | $0.0757$ | $-0.3407$ | $-0.0979$ | $-0.2758$ | **$+0.0024$** |
| Primes $[2..37]$ | 12 | 5 | 38 | $0.0861$ | $-0.4244$ | $-0.4074$ | $-0.8695$ | **$+0.0298$** |
| $2$-rough $[1, 3, \dots, 19]$ | 10 | 0 | 50 | $0.1179$ | $-0.4376$ | $-0.1301$ | $-0.3819$ | **$+0.0299$** |
| $5$-rough $[1, 7, \dots, 37]$ | 10 | 0 | 27 | $0.1379$ | $-0.1831$ | $+0.0009$ | $-0.1298$ | **$+0.0768$** |
| Dense subset in $[1..40]$ | 10 | 3 | 9 | $0.1574$ | $-0.3077$ | $+0.0061$ | $-0.1508$ | **$+0.0511$** |
| Dense subset in $[1..50]$ | 12 | 7 | 19 | $0.1151$ | $-0.3100$ | $-0.2810$ | $-0.6524$ | **$+0.0469$** |
| Dense subset in $[1..35]$ | 12 | 10 | 35 | $0.1803$ | $-0.4780$ | $-0.4072$ | $-0.9672$ | **$+0.0836$** |
| PR #30 B1 (2D GAP + 5 primes) | 13 | 9 | 21 | $0.1430$ | $-0.1992$ | $-0.1712$ | $-0.4462$ | **$+0.0631$** |

Because $Z_5^+$ places its outer double root near $a \approx 13.09$ (suppressing the $x = 0$ collision spike where $N_\delta(0) = n$), annihilates $a_{C_2} = 0$, and flips $a_{M_4} = +\frac{832}{93025} > 0$ (so all $Q_4$ additive quadruples actively assist it), it certifies strict full LRC on **all 8/8** benchmarks where $Q_{m^*}$ and $Z_5$ fail on 8/8 and $R_5$ fails on 6/8.

---

## Literature Context (Snapshot as of December 13, 2026)

- **Syzygy & additive-energy thresholds:** Bedert (*arXiv:2511.16636*, Nov 2025) requires full $2$-dissociativity (zero Schur triples, zero additive quadruples). Theorem 3A proves explicit full LRC while tolerating **$\Omega(n^2)$ Schur triples**, **$\Omega(n^3)$ arbitrary 4-body relations** (matching the exact Balog–Szemerédi–Gowers additive-energy scaling!), and **$\Omega(n^4)$ 5-body relations**.
- **Bounded / progression cores:** Tao (2018), Bohman–Peng (2022), Pomerance, and Perarnau–Serra (2025) treat compact bounded speed sets; Theorems 3B–3C show that *any* 2D GAP core (of arbitrary fraction $0 \le n_1 \le n$) or *any* 1D progression core $q \cdot \{1, \dots, m\}$ ($m \le \frac{3}{4} n$) embedded inside a dispersed speed set is handled directly by tilted $R_5$.
- **Open boundary:** Theorem 3A still assumes linear syzygy height ($420 n$) on the non-exceptional 5-tuples and $w_1 w_2 \ge 10000 n^2$ on Schur triples; connecting the failure of $Z_5^+$ / $R_5$ directly to quantitative BSG + Freiman–Ruzsa extraction of a core satisfying Theorems 3B–3C remains the central next step toward closing the general conjecture.
