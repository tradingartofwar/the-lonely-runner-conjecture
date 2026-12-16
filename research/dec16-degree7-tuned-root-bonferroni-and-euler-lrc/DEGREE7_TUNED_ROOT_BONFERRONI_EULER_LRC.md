# Degree-7 Tuned-Root Bonferroni Families $P_7^{(b)}(m)$ & $P_7^{(b_1, b_2)}(m)$, Universal Simplex Envelopes, and Euler–Dedekind $d\varpi_Q$ Certifications up to $N = 201$ Runners

## 1. Question, Claim Status, and Conventions

- **Question:** Can we upgrade the degree-5 tuned-root Bonferroni family $P_5^{(b)}(m)$ (PR #65) to **degree 7** — capturing $> 98.5\%$ of the infinite-series $\operatorname{Poisson}(2)$ ceiling $e^{-2}$ while also constructing double-root tail-damped degree-7 polynomials that slash 7-body weights by $6.17\times$ and high-$m$ tails by $11\times$ — prove **exact universal simplex lower envelopes** on $[0, \frac{1}{2}]^q$ at raw degree $(7, 6)$ with zero subdivision, and combine them with the finite Euler–Dedekind $q$-Pochhammer measures $d\varpi_Q$ (PR #67) to close `Almost-Wills {1..49, 51}` ($n = 50$) and push unpartitioned pure-integer full LRC certifications up to **$N = 201$ runners** (`Primes(200)`)?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Theorems 1–2 (Degree-7 Tuned-Root Bonferroni Families A & B, Closed-Form Binomial Weights, $\operatorname{Poisson}(2)$ Ceiling, & Finite-$n$ Main Term):** `HYPOTHESIS` (elementary algebraic proof below, awaiting independent review) + `REPRODUCED` (Check 1, pure `int`/`Fraction`).
  - **Theorem 3 (Universal Simplex Lower Envelopes on $[0, \frac{1}{2}]^q$ — Analytic Maclaurin Bound for ALL Real $b \ge 4$ + 480-Cell Raw-Degree $(7, 6)$ 2D Bernstein Certificates):** `HYPOTHESIS` + `REPRODUCED` (Check 2, 480/480 exact `Fraction` cells, zero subdivision).
  - **Theorem 4A (Fixed-Degree $D_7 = 28$ Dispersion Orthogonality Upgraded to Degree 7 on an $N = 201$ 4-Species Cocktail):** `HYPOTHESIS` + `REPRODUCED` (Check 3).
  - **Theorem 4B (Unpartitioned Pure-Integer $d\varpi_Q + P_7$ Certifications up to $N = 201$ Runners & `Almost-Wills` $n = 50$ + Independent Rational Witnesses):** `REPRODUCED` (Checks 4–5, pure `int`/`Fraction` at `SCALE = 10^18`, Machin-certified $\pi$, 19th-order alternating Taylor).
  - **Honest Boundaries (Tight Wills $g = 0$, Tail-Damping Dichotomy at $n = 100$, and $N = 201$ `AP {200..399}` Scaling Boundary at $Q = 8$):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$, collision multiplicity $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$.

---

## 2. Theorem 1: Degree-7 Tuned-Root Bonferroni Family A ($P_7^{(b)}(m)$) — Capturing $98.52\%$ of $e^{-2}$ (`HYPOTHESIS` + `REPRODUCED`)

For any real parameter $b > 0$, define the degree-7 polynomial
$$P_7^{(b)}(m) := \frac{(1 - m)(2 - m)(3 - m)(4 - m)(5 - m)(b - m)^2}{120\,b^2}.$$

### Theorem 1 (Pointwise Validity, Exact Decompositions, and Unique Global $\operatorname{Poisson}(2)$ Maximum at $b = 8$)
For every real $b > 0$:
1. **Pointwise Indicator Minorant:** $P_7^{(b)}(0) = 1$, $P_7^{(b)}(m) = 0$ for $m \in \{1, 2, 3, 4, 5\}$, and $P_7^{(b)}(m) \le 0$ for every integer $m \ge 6$. Hence $P_7^{(b)}(m) \le \mathbf{1}_{m = 0}$ for all $m \in \mathbb{Z}_{\ge 0}$, so $\mathbb{E}_\mu[P_7^{(b)}(M_V(\cdot; \delta_0))] > 0$ certifies full LRC for any probability measure $\mu$ on $\mathbb{T}$.
2. **Exact Classical-Bonferroni and Binomial Decompositions:** Writing $\Psi_k(m) := \sum_{j=0}^k (-1)^j \binom{m}{j}$,
   $$P_7^{(b)}(m) = \frac{42}{b^2}\,\Psi_7(m) + \frac{6(2b - 13)}{b^2}\,\Psi_6(m) + \frac{(b - 6)^2}{b^2}\,\Psi_5(m) = \sum_{j=0}^5 (-1)^j \binom{m}{j} + \frac{12(b - 3)}{b^2}\binom{m}{6} - \frac{42}{b^2}\binom{m}{7}.$$
3. **Exact $\operatorname{Poisson}(2)$ Margin & Unique Global Optimum:** For $M \sim \operatorname{Poisson}(2)$,
   $$\mathbb{E}_{\mathrm{Pois}(2)}\big[P_7^{(b)}(M)\big] = \frac{1}{15} + \frac{16(b - 4)}{15 b^2} = \frac{b^2 + 16 b - 64}{15 b^2} > 0 \quad \forall\, b > 4(\sqrt{2} - 1) \approx 1.6569,$$
   attaining its **unique global maximum at $b = 8$**:
   $$\mathbb{E}_{\mathrm{Pois}(2)}\big[P_7^{(8)}(M)\big] = \frac{2}{15} = 0.133333\dots = \mathbf{98.52\%}\text{ of } e^{-2} = 0.135335\dots,$$
   with $\gamma_6 = \frac{15}{16}$ and $\gamma_7 = \frac{21}{32}$ — strictly beating classical $\Psi_7$ on **both** Poisson margin ($\frac{2}{15} = 0.13333$ vs. $\frac{41}{315} = 0.13016$) and 7-body weight ($\frac{21}{32} = 0.65625$ vs. $1$).

*Proof.* For $m \in \{1,\dots,5\}$, $\prod_{r=1}^5 (r - m) = 0$; for $m \ge 6$, all five factors $(r - m)$ are negative so their product is strictly negative while $(b - m)^2 \ge 0$, proving (1). The quadratic identity $(b - m)^2 = (6 - m)(7 - m) + (2b - 13)(6 - m) + (b - 6)^2$ multiplied by $\frac{1}{120 b^2}\prod_{r=1}^5 (r - m)$ immediately produces the $\Psi_7, \Psi_6, \Psi_5$ expansion because $\Psi_k(m) = \frac{1}{k!}\prod_{r=1}^k (r - m)$. Collecting $\binom{m}{j}$ coefficients gives $\gamma_0 = \dots = \gamma_5 = 1$, $\gamma_6 = \frac{42 + 6(2b - 13)}{b^2} = \frac{12(b - 3)}{b^2}$, and $\gamma_7 = \frac{42}{b^2}$. Substituting $\mathbb{E}_{\mathrm{Pois}(2)}[\binom{M}{j}] = \frac{2^j}{j!}$ yields $\frac{1}{15} + \frac{12(b-3)}{b^2}\frac{64}{720} - \frac{42}{b^2}\frac{128}{5040} = \frac{1}{15} + \frac{16(b-4)}{15b^2}$, whose derivative $\frac{16(8 - b)}{15 b^3}$ vanishes uniquely at $b = 8$. $\square$

---

## 3. Theorem 2: Double-Root Tail-Damped Family B ($P_7^{(b_1, b_2)}(m)$) (`HYPOTHESIS` + `REPRODUCED`)

For any real $b_1, b_2 > 0$, set $S := b_1 + b_2$, $P := b_1 b_2$, $q(m) := (b_1 - m)^2 (b_2 - m)^2$, and define
$$P_7^{(b_1, b_2)}(m) := \frac{(1 - m)(2 - m)(3 - m)(b_1 - m)^2(b_2 - m)^2}{6\,b_1^2 b_2^2}.$$

### Theorem 2 (Double-Root Tail Damping & Exact Closed-Form Binomial Weights)
1. **Pointwise Indicator Minorant:** $P_7^{(b_1, b_2)}(0) = 1$, $P_7^{(b_1, b_2)}(m) = 0$ for $m \in \{1, 2, 3\}$, and $P_7^{(b_1, b_2)}(m) \le 0$ for all integers $m \ge 4$. Hence $P_7^{(b_1, b_2)}(m) \le \mathbf{1}_{m = 0}$ for all $m \in \mathbb{Z}_{\ge 0}$.
2. **Exact Closed-Form Binomial Decomposition:** Writing $P_7^{(b_1, b_2)}(m) = \sum_{j=0}^7 (-1)^j \gamma_j \binom{m}{j}$,
   $$\gamma_0 = \gamma_1 = \gamma_2 = \gamma_3 = 1, \qquad \gamma_4 = 1 - \frac{q(4)}{P^2}, \qquad \gamma_5 = 1 - \frac{5 q(4) - 4 q(5)}{P^2},$$
   $$\gamma_6 = \frac{120(2S - 15)}{P^2}, \qquad \gamma_7 = \frac{840}{P^2}.$$
3. **Exact $\operatorname{Poisson}(2)$ Margin:**
   $$\mathbb{E}_{\mathrm{Pois}(2)}\big[P_7^{(b_1, b_2)}(M)\big] = \frac{1}{15} + \frac{10 q(4) - 16 q(5) + 160(2S - 17)}{15 P^2}.$$
   In particular (Check 1, `REPRODUCED`):
   - **`P7B(5, 10)`:** $\gamma = \big[1, 1, 1, 1, \frac{616}{625}, \frac{116}{125}, \frac{18}{25}, \frac{42}{125}\big]$, $\mathbb{E}_{\mathrm{Pois}(2)} = \frac{247}{1875} = 0.131733$ (**$97.34\%$** of $e^{-2}$!), $|P_7^{(5,10)}(20)|$ is **$3.00\times$ smaller** than $|P_7^{(8)}(20)|$.
   - **`P7B(6, 12)`:** $\gamma = \big[1, 1, 1, 1, \frac{77}{81}, \frac{1025}{1296}, \frac{35}{72}, \frac{35}{216}\big]$ ($\gamma_7 = 0.1620$ — **$6.17\times$ smaller** than classical $\Psi_7$!), $\mathbb{E}_{\mathrm{Pois}(2)} = \frac{125}{972} = 0.128601$ (**$95.02\%$** of $e^{-2}$!), $|P_7^{(6,12)}(20)|$ is **$11.16\times$ smaller** than $|P_7^{(8)}(20)|$.

*Proof.* Pointwise sign follows from $(1-m)(2-m)(3-m) < 0$ for $m \ge 4$ and $q(m) \ge 0$. Because $P_7^{(b_1, b_2)}(m)$ agrees with $\Psi_3(m)$ at $m = 0, 1, 2, 3$, we have $\gamma_0 = \gamma_1 = \gamma_2 = \gamma_3 = 1$. Evaluating $P_7^{(b_1, b_2)}(m) = \Psi_3(m) + \gamma_4 \binom{m}{4} - \gamma_5 \binom{m}{5} + \gamma_6 \binom{m}{6} - \gamma_7 \binom{m}{7}$ at $m = 4$ gives $-1 + \gamma_4 = -\frac{q(4)}{P^2}$; at $m = 5$ gives $-4 + 5\gamma_4 - \gamma_5 = -\frac{4 q(5)}{P^2}$. Comparing the top two powers of $m$ in $-\frac{m^3 - 6m^2 + 11m - 6}{6 P^2}(m^4 - 2Sm^3 + \dots) = -\frac{m^7 - (2S+6)m^6 + \dots}{6 P^2}$ against $-\frac{\gamma_7}{5040}(m^7 - 21 m^6 + \dots) + \frac{\gamma_6}{720} m^6$ gives $\gamma_7 = \frac{840}{P^2}$ and $\frac{\gamma_6}{720} = \frac{2S + 6 - 21}{6 P^2} = \frac{2S - 15}{6 P^2} \implies \gamma_6 = \frac{120(2S - 15)}{P^2}$. Substituting $\frac{2^j}{j!}$ yields (3). $\square$

---

## 4. Theorem 3: Universal Simplex Lower Envelopes on $[0, \frac{1}{2}]^q$ (`HYPOTHESIS` + `REPRODUCED`)

Let $L_{1/2}(\Lambda; v_4)$ be the piecewise-linear function on $\Lambda \in [0, 2]$ interpolating the five vertices
$$(0, 1),\qquad \left(\tfrac{1}{2}, \tfrac{1}{2}\right),\qquad \left(1, \tfrac{1}{4}\right),\qquad \left(\tfrac{3}{2}, \tfrac{1}{8}\right),\qquad \big(2, v_4\big).$$

### Theorem 3 (Two-Line Analytic Maclaurin Bound for ALL Real $b \ge 4$ + Raw-Degree 2D Bernstein Envelopes)
1. **Family A — Exact Analytic Dominance over $\Psi_5$ for ALL Real $b \ge 4$:** For **every real $b \ge 4$**, every $q \ge 1$, and every $p \in [0, \frac{1}{2}]^q$ with $\sum_{a=1}^q p_a = \Lambda \in [0, 2]$,
   $$P_7^{(b)}(p) = \Psi_5(p) + \frac{6}{b^2}\Big(2(b - 3)\,e_6(p) - 7\,e_7(p)\Big) \ge \Psi_5(p) + \frac{12(b - 4)}{b^2}\,e_6(p) \ge \Psi_5(p) \ge L_{1/2}\!\left(\Lambda; \tfrac{1}{16}\right).$$
   Thus Family A preserves the **exact full PR #62 vertex $v_4 = \frac{1}{16}$ (zero vertex drop!)** and strictly dominates $\Psi_5(p)$ whenever $b > 4$ and $q \ge 6$.
2. **Independent 480-Cell Raw-Degree $(7, 6)$ 2D Bernstein Certificates (Families A & B):** For every $b \in \{6, 7, 8, 9, 10, 12\}$ ($v_4 = \frac{1}{16}$) and for the double-root Family B pairs $(5, 10)$ ($v_4 = \frac{\gamma_4}{16} = \frac{77}{1250}$) and $(6, 12)$ ($v_4 = \frac{\gamma_4}{16} = \frac{77}{1296}$), every $q \ge 1$, and every $p \in [0, \frac{1}{2}]^q$ with $\sum p_a = \Lambda \in [0, 2]$,
   $$P_7(p) \ge L_{1/2}(\Lambda; v_4).$$

*Proof.* For (1), every 7-subset $\{i_1 < \dots < i_7\} \subseteq \{1, \dots, q\}$ appears exactly $7$ times in $\sum_{a=1}^q p_a e_6(p_{-a})$, so
$$7\,e_7(p) = \sum_{a=1}^q p_a e_6(p_{-a}) \le \sum_{a=1}^q p_a e_6(p) = \Lambda\,e_6(p) \le 2\,e_6(p).$$
Hence $2(b - 3) e_6(p) - 7 e_7(p) \ge 2(b - 4) e_6(p) \ge 0$ for all $b \ge 4$; combining with PR #62 Theorem 1A ($\Psi_5(p) \ge L_{1/2}(\Lambda; \frac{1}{16})$) proves (1). For (2) (essential for Family B, where $\gamma_4 < 1$), the Karamata/extremal reduction on $\{p \in [0, \frac{1}{2}]^q : \sum p_a = \Lambda\}$ reduces each interval $\Lambda \in [\frac{k+j}{2}, \frac{k+j+1}{2}]$ ($0 \le k + j \le 3$) to $p = ((\frac{1}{2})^k, (r/m)^m)$ with $w = \frac{1}{m} \in [0, \frac{1}{7}]$ plus discrete $m \in \{1, 2, 3, 4, 5, 6\}$ ($j \le m - 1$). Check 2 (`REPRODUCED`) certifies in pure `Fraction` arithmetic that all **60 cells per polynomial** (**480/480 cells total** across all 8 polynomials) have nonnegative 2D Bernstein coefficients at raw degree $(7, 6)$ with **zero subdivision**. $\square$

---

## 5. Theorem 4: Fixed-Degree $D_7 = 28$ Fusion & Unpartitioned Pure-Integer $d\varpi_Q + P_7$ Certifications up to $N = 201$ (`REPRODUCED`)

### 5.1 Theorem 4A — Fixed-Degree $D_7 = 28$ Dispersion Orthogonality Upgraded to Degree 7 (Check 3)
On an explicit **$N = 201$ 4-species cocktail** (`Pure-Wills {1..30}` $+$ `3D-GAP 4x4x4` $+$ `AP {100..155}` $+$ `2D-GAP 5x10`, $n = 200$, $u_1 = 29 > D_7 = 28$, $\Lambda = 1.5422 \le 2$), exact Cubic $B$-Spline tail bounds weighted by $\gamma_d$ ($d \le 7$) certify:
- `P7A(8)`: $L_{1/2} = 0.11973$, $E_{\mathrm{tail}} = 3.75 \times 10^{-3}$, net $\ge \mathbf{+0.11598} > 0$.
- `P7B(5, 10)`: $L_{1/2} = 0.11965$, $E_{\mathrm{tail}} = 3.74 \times 10^{-3}$, net $\ge \mathbf{+0.11591} > 0$.
- `P7B(6, 12)`: $L_{1/2} = 0.11947$, $E_{\mathrm{tail}} = 3.72 \times 10^{-3}$, net $\ge \mathbf{+0.11574} > 0$.

### 5.2 Theorem 4B — Unpartitioned Pure-Integer $d\varpi_Q + P_7$ Certifications up to $N = 201$ & `Almost-Wills` $n = 50$ (Checks 4–5)
Using zero-float-trust pure-integer fixed-point interval arithmetic (`SCALE = 10^18`, Machin-certified $\pi$, 19th-order alternating Taylor with width $< 5 \times 10^{-14}$), exact single-pass summation by parts over the rational jump points of $M_V(t; \delta_0)$ on $(0, \frac{1}{2})$ certifies all 8 large-$n$ unpartitioned benchmarks below — closing PR #67's open `Almost-Wills {1..49, 51}` ($n = 50$) boundary, boosting $N = 101$ margins by **$3.1\times$–$13.0\times$**, and certifying **`Primes(200)` at $N = 201$ runners** (`111,439` half-interval jumps)! Notably, **`P7B(5, 10)` alone certifies 8/8 benchmarks simultaneously**:

| Unpartitioned Speed Family $V$ | $N$ | $Q$ | `P7A(8)` (Pure `int`/`Fraction`) | **`P7B(5, 10)`** (Pure `int`/`Fraction`) | **`P7B(6, 12)`** (Pure `int`/`Fraction`) | Independent Witness $t_*$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Almost-Wills {1..29, 31}` | $31$ | $7$ | `[+0.00127, +0.00127]` | **`[+0.00126, +0.00126]`** | `[+0.00126, +0.00126]` | `94/217` ($\min = 1/31$) |
| `Almost-Wills {1..39, 41}` | $41$ | $10$ | `[+0.00244, +0.00244]` | **`[+0.00244, +0.00244]`** | `[+0.00244, +0.00244]` | `40/123` ($\min = 1/41$) |
| **`Almost-Wills {1..49, 51}`** | $51$ | $10$ | **`[+0.00084, +0.00084]`** | **`[+0.00038, +0.00038]`** | `[-0.00072, -0.00072]` | `52/153` ($\min = 1/51$) |
| `Primes(100)` | $101$ | $7$ | **`[+0.10120, +0.10120]`** | **`[+0.10034, +0.10034]`** | `[+0.09814, +0.09814]` | `5/119` ($\min = 2/119$) |
| `Rand n=100 [100..600]` | $101$ | $7$ | `[-0.03362, -0.03362]` | **`[+0.10026, +0.10026]`** | **`[+0.12134, +0.12134]`** ($3.1\times$ PR #67) | `25/106` ($\min = 1/53$) |
| `AP n=100 {100..199}` | $101$ | $7$ | `[-0.10609, -0.10609]` | **`[+0.09084, +0.09084]`** | **`[+0.10414, +0.10414]`** ($13.0\times$ PR #67) | `1/201` ($\min = 2/201$) |
| `2D-GAP 10x10` | $101$ | $7$ | `[-0.14557, -0.14557]` | **`[+0.08411, +0.08411]`** | **`[+0.11350, +0.11350]`** ($10.8\times$ PR #67) | `2/105` ($\min = 2/105$) |
| **`Primes(200)` ($N = 201$!)** | **$201$** | $8$ | **`[+0.10017, +0.10027]`** | **`[+0.09919, +0.09924]`** | **`[+0.09660, +0.09662]`** | `1/201` ($\min = 1/201$) |

---

## 6. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 explicitly preserves three structural boundaries:
1. **Tight Wills $g = 0$ Boundary (Check 6A):** On tight `Wills {1..15}` where $g(V; \frac{1}{16}) = 0$, both `P7A(8)` (`[-0.000000, -0.000000] < 0`) and `P7B(6, 12)` (`[-0.000001, -0.000001] < 0`) stay strictly negative under $d\varpi_7$, as mathematically required for any positive-measure sieve.
2. **Tail-Damping Dichotomy at $N = 101$ (Check 6B):** At $Q = 7$, single-root `P7A(8)` turns strictly negative on `Rand n=100` (`-0.03362`), `AP n=100` (`-0.10609`), and `2D-GAP 10x10` (`-0.14557`) because unmuted $q = 8, 9$ collisions produce $m \approx 12$–$20$ spikes amplified by $P_7^{(8)}(20) = -26{,}163$, whereas double-root `P7B(6, 12)` ($11.16\times$ smaller tail at $m = 20$) certifies all three above `+0.104`! This cleanly demonstrates why **double-root tail damping** is structurally essential at degree 7.
3. **$Q$-vs-$n$ Scaling Boundary at $N = 201$ (Check 6C):** Dense `AP {200..399}` ($n = 200$) stays strictly negative under $d\varpi_8 + P_7^{(6, 12)}$ (`[-4.08261, -4.08259] < -3`) because $q = 9, 10, 11$ collisions (missed by $Q = 8$) reach $m \approx 20$.
4. **Open Question:** Extending fixed-$Q$ Euler–Dedekind $d\varpi_Q$ + tuned-root $P_7$ certifications to an unconditional all-$V$ theorem still requires an inverse/dichotomy theorem controlling arbitrary unmuted high-$q$ resonances (when $Q = O(1)$ cannot mute every $q \le n/3$) or pairing $d\varpi_Q$ with a sparse-vs-structured decomposition.

---

## 7. Related Literature & Verification

- **Classical Bonferroni & LRC:** Wills (1967), Cusick (1973), Betke–Wills (1972), Tao (2018), Malikiosis–Santos–Schymura (2025), Hu–Jing (2025).
- **Euler Pentagonal Number Theorem & $q$-Pochhammer products:** Euler (1750); Andrews, *The Theory of Partitions* (1976).
- **Reproducible command (`76.89s`, 6/6 checks, pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec16-degree7-tuned-root-bonferroni-and-euler-lrc/check_degree7_tuned_root_bonferroni_euler_lrc.py
  ```
