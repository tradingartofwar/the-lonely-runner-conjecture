# Sperner–Euler Top-Half Antichain Measures $d\varpi_{Q, r}^{\mathrm{top}}$, Exact Degree-7 Defect & Inverse Structural Theorems, and $V$-Adaptive Certifications up to $N = 301$ Runners

## 1. Question, Claim Status, and Conventions

- **Question:** In PR #68, fixed Euler–Dedekind measures $d\varpi_Q$ reached $N = 201$ on `Primes(200)` and `Almost-Wills` $n = 50$, but failed on dense `AP {200..399}` at $Q = 8$ (Check 6C: `-4.08`) and fail catastrophically on any set with a hidden prime divisor $D > Q$. Can we:
  1. **Eliminate the redundant middle band** of $\eta_Q(z) = \prod_{q=1}^Q (1 - z^q)$ via the **Sperner–Euler top-half antichain** $\alpha_{Q, r}(z) := \big(\prod_{q=1}^r (1 - z^q)\big)\big(\prod_{q = \lfloor Q/2 \rfloor + 1}^Q (1 - z^q)\big)$, preserving **100% of the Farey rational zeros** $\mathcal{F}_Q = \{a/d : 1 \le d \le Q\}$ while collapsing the Parseval norm $Z$ by **$4\times$–$20\times$**?
  2. Prove **exact pointwise & torus-integral defect identities** and an **exact Parseval–Bonferroni inverse structural theorem** explaining what arithmetic structure $V$ is forced to carry whenever $\mathbb{E}_\mu[P_7(M_V)] \le 0$?
  3. Combine $d\varpi_{Q, r}^{\mathrm{top}}$ with **data-driven $V$-adaptive / tensor-dilated divisor muting** to close PR #68's `AP {200..399}` boundary, certify dense $N \approx 200$–$217$ families, `Almost-Wills` up to **$n = 80$**, **`Primes(300)` at $N = 301$ runners**, and adversarial hidden-divisor traps (`Hidden-13`, `Hidden-101`, `Twin 17 & 29`, `Triple 13, 17, 19`) in zero-float-trust pure `int`/`Fraction` arithmetic?
- **Claim status (per `CLAIM_STATUS.md`):**
  - **Theorem 1 (Sperner–Euler Top-Half Antichain Vanishing Order, Pentagonal Finite-Difference Parseval Collapse, & Tensor Dilation-Invariance):** `HYPOTHESIS` (exact algebraic proofs below, awaiting independent review) + `REPRODUCED` (Check 1, exact integer cyclotomic divisibility & Parseval norms).
  - **Theorem 2 (Exact Degree-7 Defect Identities & Parseval–Bonferroni Inverse Structural Forcing):** `HYPOTHESIS` + `REPRODUCED` (Check 2, exact pointwise & torus-integral pure-`int`/`Fraction` verification).
  - **Theorem 3 (Unpartitioned Pure-Integer $d\varpi_{Q, r}^{\mathrm{top}} + P_7$ Certifications up to $N = 301$ Runners & `Almost-Wills` $n = 80$):** `REPRODUCED` (Check 3 + Check 5 witnesses).
  - **Theorem 4 (Automatic Data-Driven $V$-Adaptive & Tensor-Dilated Divisor Muting on Adversarial Hidden-Divisor Traps):** `REPRODUCED` (Check 4 + Check 5 witnesses).
  - **Honest Boundaries (Tight `Wills {1..15}`, `Almost-Wills n = 90` under `S16`, Fixed-$Q$ Impossibility on `Hidden-101`):** `REPRODUCED` (Check 6).
  - **General LRC for all $n$ and arbitrary $V$:** `OPEN QUESTION`.
- **Standard convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$, collision multiplicity $M_V(t; \delta) := \sum_{v \in V} \mathbf{1}_{\|v t\| < \delta}$.

---

## 2. Theorem 1: Sperner–Euler Top-Half Antichain Measures & Tensor Dilation-Invariance (`HYPOTHESIS` + `REPRODUCED`)

For integers $Q \ge 2$ and $0 \le r \le \lfloor Q/2 \rfloor$, define the **Sperner–Euler index set** $S_{Q, r} := \{1, \dots, r\} \cup \{\lfloor Q/2 \rfloor + 1, \dots, Q\}$, the **Sperner–Euler polynomial**
$$\alpha_{Q, r}(z) := \prod_{q \in S_{Q, r}} (1 - z^q), \qquad Z_{Q, r}^{\mathrm{top}} := \|\alpha_{Q, r}\|_2^2 = \sum_{m \ge 0} [z^m]\alpha_{Q, r}(z)^2,$$
and the normalized probability measure $d\varpi_{Q, r}^{\mathrm{top}}(t) := \frac{1}{Z_{Q, r}^{\mathrm{top}}}\big|\alpha_{Q, r}(e^{2\pi i t})\big|^2\,dt$ on $\mathbb{T}$.

### Theorem 1 (Exact Farey Annihilation, Parseval Collapse, & Tensor Dilation-Invariance)
1. **Exact Full-Farey Cyclotomic Vanishing Order:** For **every** integer $d \in \{1, \dots, Q\}$ and every primitive rational $a/d$ ($\gcd(a, d) = 1$), the cyclotomic polynomial $\Phi_d(z)$ divides $\alpha_{Q, r}(z)$ with exact multiplicity
   $$m_d(Q, r) = \left\lfloor \frac{r}{d} \right\rfloor + \left\lceil \frac{\lfloor Q/d \rfloor}{2} \right\rceil \ge 1,$$
   and hence $d\varpi_{Q, r}^{\mathrm{top}}$ vanishes at $t = a/d$ to exact order $2 m_d(Q, r) \ge 2$ — annihilating the **exact same full Farey set** $\mathcal{F}_Q = \{a/d : 1 \le d \le Q\}$ as the full Euler product $\eta_Q(z) = \prod_{q=1}^Q (1 - z^q)$ while deleting the entire redundant middle band $\{r + 1, \dots, \lfloor Q/2 \rfloor\}$.
2. **Exact Degree & Pentagonal Finite-Difference Parseval Collapse:** The degree drops by $\approx 25\%$ to $\deg(\alpha_{Q, r}) = \frac{r(r+1)}{2} + \frac{Q(Q+1)}{2} - \frac{\lfloor Q/2 \rfloor(\lfloor Q/2 \rfloor + 1)}{2}$, while keeping the low finite-difference band $\prod_{q=1}^r (1 - z^q)$ cancels adjacent coefficients of $\prod_{q=\lfloor Q/2 \rfloor+1}^Q (1 - z^q)$ and collapses $Z_{Q, r}^{\mathrm{top}}$ by **$2.8\times$ to $20.25\times$** below $Z_Q$ (Check 1, `REPRODUCED`):
   - $(Q, r) = (8, 1)$: $Z = 12$ vs. $34$ ($2.83\times$), deg $27$ vs. $36$
   - $(Q, r) = (10, 1)$: $Z = 16$ vs. $64$ (**$4.00\times$**), deg $41$ vs. $55$ (`31` cosines)
   - $(Q, r) = (12, 1)$: $Z = 30$ vs. $116$ (**$3.87\times$**), deg $58$ vs. $78$ (`49` cosines)
   - $(Q, r) = (14, 2)$: $Z = 32$ vs. $208$ (**$6.50\times$**), deg $80$ vs. $105$ (`68` cosines)
   - $(Q, r) = (16, 2)$: $Z = 44$ vs. $410$ (**$9.32\times$**), deg $103$ vs. $136$ (`79` cosines)
   - $(Q, r) = (20, 3)$: $Z = 80$ vs. $1620$ (**$20.25\times$!**), deg $161$ vs. $210$ (`144` cosines)
3. **Exact Dilation-Invariance & Tensor Factorization:** For any integer $D \ge 1$ and any polynomial $\eta(z) \in \mathbb{Z}[z]$, $\|\eta(z^D)\|_2^2 = \|\eta(z)\|_2^2$. Moreover, for any two polynomials $\eta_1, \eta_2 \in \mathbb{Z}[z]$ with $D > \deg(\eta_1)$, the monomials $z^{m_1 + D m_2}$ have zero index collisions, yielding the exact tensor factorization
   $$\big\|\eta_1(z)\,\eta_2(z^D)\big\|_2^2 = \|\eta_1\|_2^2 \cdot \|\eta_2\|_2^2.$$
   In particular, $\big\|(1 - z)(1 - z^2)\,\alpha_{7, 1}(z^D)\big\|_2^2 = 4 \times 12 = \mathbf{48}$ for **every** integer $D \ge 4$ (verified in Check 1 for $D \in \{4, 13, 101, 1009\}$), muting every dilated rational $a/(D q)$ ($1 \le q \le 7$) as well as $t = 0, \frac{1}{2}$ at **constant Parseval norm 48 regardless of how large $D$ is**.

*Proof.* Since $1 - z^q = \prod_{d \mid q} \Phi_d(z)$, the multiplicity of $\Phi_d(z)$ in $\alpha_{Q, r}(z)$ equals the number of multiples of $d$ in $S_{Q, r}$: namely $\lfloor r/d \rfloor$ in $\{1, \dots, r\}$ plus $\lfloor Q/d \rfloor - \lfloor \lfloor Q/2 \rfloor / d \rfloor = \lfloor Q/d \rfloor - \lfloor Q/(2d) \rfloor = \lceil \lfloor Q/d \rfloor / 2 \rceil$ in $\{\lfloor Q/2 \rfloor + 1, \dots, Q\}$. Because $1 \le d \le Q \implies \lfloor Q/d \rfloor \ge 1$, this sum is always $\ge 1$. Dilation invariance holds because $z^m \mapsto z^{Dm}$ is an injection on exponents; when $D > \deg(\eta_1)$, every integer $m$ has at most one representation $m = m_1 + D m_2$ with $0 \le m_1 \le \deg(\eta_1)$, so $[z^{m_1 + D m_2}](\eta_1(z)\eta_2(z^D)) = ([z^{m_1}]\eta_1)([z^{m_2}]\eta_2)$, whose squares sum to $\|\eta_1\|_2^2 \|\eta_2\|_2^2$. $\square$

---

## 3. Theorem 2: Exact Degree-7 Defect Identities & Parseval–Bonferroni Inverse Forcing (`HYPOTHESIS` + `REPRODUCED`)

Define the nonnegative degree-7 **tail defect functions**
$$R_7^{(b)}(m) := \mathbf{1}_{m \ge 6}\,\frac{6(m - b)^2}{b^2\,m}\binom{m}{6}, \qquad R_7^{(b_1, b_2)}(m) := \mathbf{1}_{m \ge 4}\,\frac{4(m - b_1)^2(m - b_2)^2}{b_1^2 b_2^2\,m}\binom{m}{4}.$$

### Theorem 2 (Exact Defect Identities & Parseval–Bonferroni Inverse Structural Forcing)
For **every** finite speed set $V \subset \mathbb{Z}_{>0}$, **every** threshold $\delta > 0$, and **every** probability measure $\mu$ on $\mathbb{T}$:
1. **Exact Pointwise & Torus-Integral Defect Identities:** For all $m \in \mathbb{Z}_{\ge 0}$, $\mathbf{1}_{m=0} = P_7^{(b)}(m) + R_7^{(b)}(m)$ and $\mathbf{1}_{m=0} = P_7^{(b_1, b_2)}(m) + R_7^{(b_1, b_2)}(m)$. Integrating against $\mu$,
   $$\mu\big(M_V(\cdot; \delta) = 0\big) = \mathbb{E}_\mu\big[P_7^{(b)}(M_V)\big] + \mathbb{E}_\mu\big[R_7^{(b)}(M_V)\big], \qquad \mu\big(M_V(\cdot; \delta) = 0\big) = \mathbb{E}_\mu\big[P_7^{(b_1, b_2)}(M_V)\big] + \mathbb{E}_\mu\big[R_7^{(b_1, b_2)}(M_V)\big].$$
   In particular, the sieve is **exact** ($\mathbb{E}_\mu[P_7] = \mu(M_V = 0)$) if and only if $M_V \in \{0, 1, 2, 3, 4, 5, b\}$ (for Family A) or $M_V \in \{0, 1, 2, 3, b_1, b_2\}$ (for Family B) $\mu$-almost everywhere.
2. **Inverse Multiplicity & Arithmetic Syzygy-Energy Forcing:** Let $\mu$ have trigonometric degree $\le D$ (so $|\widehat{\mu}(k)| \le 1$ and $\widehat{\mu}(k) = 0$ for $|k| > D$), and let $P_7(m) = \sum_{j=0}^7 (-1)^j \gamma_j \binom{m}{j}$ have independent-Bernoulli main term $M_0(n) := \sum_{j=0}^7 (-1)^j \gamma_j \binom{n}{j}(2\delta_0)^j > 0$. Writing $\Delta_j^{(\mu)}(V) := \mathbb{E}_\mu[\binom{M_V}{j}] - \binom{n}{j}(2\delta_0)^j$ and the $D$-band $j$-body harmonic syzygy energy $\mathcal{E}_j^{(D)}(V; \delta_0) := \sum_{|S|=j}\sum_{h \in (\mathbb{Z}\setminus\{0\})^j, \, |\sum h_i v_i| \le D} \prod_{i=1}^j |c_{h_i}(\delta_0)|$:
   $$\mathbb{E}_\mu\big[P_7(M_V)\big] \le 0 \quad \Longrightarrow \quad \begin{cases}
   \text{(i) } \mathbb{E}_\mu[R_7(M_V)] \ge \mu(M_V = 0)\;\;(\text{forcing } M_V \ge 6 \text{ or } 4 \text{ outside }\operatorname{Zero}(\mu)\text{ whenever }\mu(M_V=0)>0),\\[3pt]
   \text{(ii) } \sum_{j=1}^7 (-1)^{j-1} \gamma_j \Delta_j^{(\mu)}(V) \ge M_0(n) \implies \sum_{j=1}^7 \gamma_j \mathcal{E}_j^{(D)}(V; \delta_0) \ge M_0(n)\;\;(\text{e.g. } > \frac{2}{15}\text{ for }P_7^{(8)}).
   \end{cases}$$

*Proof.* For $m \ge 6$, $(m-1)(m-2)(m-3)(m-4)(m-5) = \frac{720}{m}\binom{m}{6}$, so $-P_7^{(b)}(m) = \frac{720(m-b)^2}{120 b^2 m}\binom{m}{6} = R_7^{(b)}(m)$; for $m = 0$, $P_7^{(b)}(0) = 1$ and $R_7^{(b)}(0) = 0$; for $1 \le m \le 5$, both vanish. Family B follows identically from $(m-1)(m-2)(m-3) = \frac{24}{m}\binom{m}{4}$. Part 2(i) is immediate from Part 1. For Part 2(ii), expanding $\mathbb{E}_\mu[P_7(M_V)] = M_0(n) + \sum_{j=1}^7 (-1)^j \gamma_j \Delta_j^{(\mu)}(V) \le 0$ gives $\sum_{j=1}^7 (-1)^{j-1}\gamma_j \Delta_j^{(\mu)}(V) \ge M_0(n)$; by Parseval on $\mathbf{1}_{\|v t\| < \delta_0} = 2\delta_0 + \sum_{h \neq 0} c_h e^{2\pi i h v t}$ and $|\widehat{\mu}(k)| \le \mathbf{1}_{|k| \le D}$, $|\Delta_j^{(\mu)}(V)| \le \mathcal{E}_j^{(D)}(V; \delta_0)$. $\square$

In Check 2 (`REPRODUCED` in pure `int`/`Fraction`), on `Hidden-13` (`{1, 2} U 13*{1..19}`):
- Fixed $d\varpi_7$: $\mu(M_V = 0) = 0.02420 = \mathbb{E}[P_7^{(6, 12)}] + \mathbb{E}[R_7^{(6, 12)}] = -7.12235 + 7.14656$.
- Tensor-dilated $D = 13$ (`Z = 48`): $\mu(M_V = 0) = 0.02306 = \mathbf{+0.02303} + \mathbf{2.56 \times 10^{-5}}$ — a **`279,000x` collapse** of the defect $\mathbb{E}[R_7]$!

---

## 4. Theorem 3: Unpartitioned Pure-Integer Sperner–Euler Certifications up to $N = 301$ & `Almost-Wills` $n = 80$ (`REPRODUCED`)

Using zero-float-trust pure-integer fixed-point arithmetic (`SCALE = 10^18`, Machin-certified $\pi$, 19th-order alternating Taylor), Checks 3 and 5 certify all 8 large-$N$ unpartitioned benchmarks below — closing PR #68's `AP {200..399}` boundary, pushing `Almost-Wills` from $n = 50$ to **$n = 80$**, certifying dense `AP`/`Rand`/`2D-GAP`/`3D-GAP` up to **$N = 217$**, and certifying **`Primes(300)` at $N = 301$ runners** (`270,849` half-interval jumps, `Z = 16`, only `31` cosines!):

| Unpartitioned Speed Family $V$ | $N$ | Sperner–Euler Measure ($Z$) | Certified Pure-`int`/`Fraction` Enclosure | Independent Witness $t_*$ |
| --- | :---: | :---: | :---: | :---: |
| `Almost-Wills {1..59, 61}` | $61$ | $S_{14, 2}$ (`Z=32`) | `P7A(8)=[+0.00025,+0.00025]`, `P7B(5,10)=[+0.00048,+0.00048]`, `P7B(6,12)=[+0.00049,+0.00049]` | `121/427` ($\min = 1/61$) |
| `Almost-Wills {1..69, 71}` | $71$ | $S_{16, 2}$ (`Z=44`) | `P7A(8)=[+0.00038,+0.00038]`, `P7B(5,10)=[+0.00031,+0.00031]` | `70/213` ($\min = 1/71$) |
| **`Almost-Wills {1..79, 81}`** | **$81$** | $S_{16, 2}$ (`Z=44`) | **`P7B(5,10) = [+0.00011, +0.00011] > 0`** | `82/243` ($\min = 1/81$) |
| **`AP n=200 {200..399}`** *(closes PR #68 6C!)* | **$201$** | $S_{12, 1}$ (`Z=30`) | **`P7B(6,12) = [+0.08872, +0.08875] > 0`** | `1/401` ($\min = 2/401$) |
| `Rand n=200 [200..1200]` | **$201$** | $S_{12, 1}$ (`Z=30`) | **`P7B(6,12) = [+0.09214, +0.09218] > 0`** | `1/201` ($\min = 1/201$) |
| `2D-GAP 14x14` | $197$ | $S_{12, 1}$ (`Z=30`) | **`P7B(6,12) = [+0.08034, +0.08038] > 0`** | `68/231` ($\min = 2/231$) |
| **`3D-GAP 6x6x6`** | **$217$** | $S_{14, 2}$ (`Z=32`) | **`P7B(6,12) = [+0.07275, +0.07283] > 0`** | `3/220` ($\min = 1/110$) |
| **`Primes(300)` ($N = 301$!)** | **$301$** | $S_{10, 1}$ (`Z=16`) | **`P7A(8)=[+0.10185,+0.10361]`, `P7B(6,12)=[+0.09857,+0.09899]`** | `1/301` ($\min = 1/301$) |

---

## 5. Theorem 4: Automatic $V$-Adaptive & Tensor-Dilated Divisor Muting (`REPRODUCED`)

Given an unlabeled speed set $V$, `auto_sperner_euler_selector(V, base_Q=7)` scans all divisors $d > 7$ dividing $\ge 25\%$ of $V$, extracts a maximal divisibility antichain, and automatically selects:
- **Tensor-dilated Sperner–Euler** $[1, 2] \cup D \cdot S_{7, 1}$ (`Z = 48`) when a dominant hidden divisor $D$ divides $\ge 60\%$ of $V$, or
- **Selective Sperner–Euler** $S_{7, 1} \cup \mathcal{S}_{\mathrm{det}}(V)$ when multiple heavy divisors appear.

Checks 4–5 (`REPRODUCED`, pure `int`/`Fraction`) certify 4/4 adversarial hidden-divisor traps where fixed $d\varpi_7$ fails catastrophically:

| Adversarial Trap $V$ | $n$ | Fixed $d\varpi_7$ (`P7B(6,12)`) | Automatic Mode & Detected Divisors | **Certified `P7B(6,12)` (Pure `int`)** | Witness $t_*$ |
| --- | :---: | :---: | --- | :---: | :---: |
| `Hidden-13`: `{1,2} U 13*{1..19}` | $21$ | `-7.1224` (FAIL) | `tensor-dilated` `[(13, 19)]` (`Z=48`) | **`[+0.02303, +0.02303] > 0`** | `1/22` |
| `Hidden-101`: `{1,2} U 101*{1..28}` | $30$ | `-176.0916` (FAIL) | `tensor-dilated` `[(101, 28)]` (`Z=48`) | **`[+0.01377, +0.01377] > 0`** | `1/31` |
| `Twin 17 & 29`: `{1} U 17*{1..15} U 29*{1..15}` | $31$ | `-0.4254` (FAIL) | `selective` `[(17, 15), (29, 15)]` (`Z=44`) | **`[+0.17552, +0.17552] > 0`** | `1/32` |
| `Triple 13, 17, 19`: `{1} U {13,17,19}*{1..15}` | $46$ | `-0.9813` (FAIL) | `selective` `[(13, 17), (17, 15), (19, 15)]` (`Z=36`) | **`[+0.22234, +0.22234] > 0`** | `1/47` |

---

## 6. Honest Boundaries & Open Questions (`REPRODUCED` + `OPEN QUESTION`)

Check 6 preserves three exact limitations:
1. **Tight Wills $g = 0$ Boundary (Check 6A):** On tight `Wills {1..15}` ($g = 0$), both `P7A(8)` (`<= -9.79e-07 < 0`) and `P7B(6, 12)` (`<= -2.83e-05 < 0`) stay strictly negative under $S_{12, 1}$ — forcing the Check 2C inverse resonance sum $\ge 0.134447 > M_0(15) > \frac{2}{15}$.
2. **Scaling Boundary at `Almost-Wills n = 90` (Check 6B):** Under fixed $S_{16, 2}$ (`Z = 44`), `Almost-Wills {1..89, 91}` turns negative (`[-0.000429, -0.000429] < 0`), showing that fixed $Q = 16$ runs out between $n = 80$ and $n = 90$.
3. **Fixed-$Q$ Impossibility vs. Hidden Prime Divisors (Check 6C):** `Hidden-101` crashes at `-176.0916` under fixed $d\varpi_7$, proving why **no fixed-$Q$ universal measure** can defeat arbitrary hidden divisors without $V$-adaptive muting.
4. **Open Question:** Turning Theorem 2's inverse syzygy-energy forcing ($\sum_{j=1}^7 \gamma_j \mathcal{E}_j^{(D)}(V; \delta_0) \ge M_0(n)$) into an **unconditional all-$V$ structural dichotomy** (proving that whenever $V$-adaptive Sperner–Euler muting still fails, $V$ must contain a rigid arithmetic core yielding an explicit lonely time $t_*$) remains the central open bridge to the general Lonely Runner Conjecture.

---

## 7. Related Literature & Reproducibility

- **LRC & Bonferroni / Fourier Sieves:** Wills (1967), Cusick (1973), Betke–Wills (1972), Tao (2018), Malikiosis–Santos–Schymura (2025), Hu–Jing (2025).
- **Euler Pentagonal Number Theorem & Sperner's Theorem:** Euler (1750); Sperner (1928); Andrews, *The Theory of Partitions* (1976).
- **Reproducible command (`324.01s`, 6/6 checks, 100% pure `int`/`Fraction`, zero floats in math):**
  ```bash
  python3 -W error research/dec16-sperner-euler-antichain-and-inverse-defect-lrc/check_sperner_euler_antichain_inverse_lrc.py
  ```
