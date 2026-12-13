# Universal KZ-Flag Shape Factors ($N = 14 \dots 26$), Modular Invisibility Obstructions, and Unconditional Sub-Union-Bound Collapse

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, 3, Lemmas 1.1–1.2, and Corollaries 1.1, 2.1–2.3, 3.1 below.  
- **Finite rational / pure-integer verifications (`REPRODUCED` / `OBSERVED`):** All exact checks in [`check_frontier_kz_and_obstructions.py`](check_frontier_kz_and_obstructions.py) (runs in `< 1` second, standard library only, zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026; no claim of priority or resolution of the general Lonely Runner Conjecture is made.

Run the complete pure-integer / exact rational verifier from the repository root:

```bash
python3 -W error research/dec13-frontier-kz-and-obstructions/check_frontier_kz_and_obstructions.py
```

---

## 1. Overview

This note advances three distinct fronts of the Lonely Runner Conjecture (conventions: $N$ total runners, $n = N - 1$ nonzero relative speeds $d_1, \dots, d_n$, all starting at $0$):

1. **Universal Shape-Factor Theorem & Certified KZ-Flag Bounds for $N = 14 \dots 26$ (Section 2):**
   Jaan Allikvere (`arXiv:2609.02604v2`, September 24, 2026) proved $\mathrm{LRC}(14)$ and $\mathrm{LRC}(15)$ via his KZ-flag speed-product theorem (Theorem 3.8), establishing the ellipsoidal shape-factor bound $R_n(\mathbf{x}) < r_n$ only by hand for $n = 13$ ($R_{13} < 101/200$) and $n = 14$ ($R_{14} < 1/2$).
   - We prove **uniformly for every $n \ge 9$** that $\max_{\mathbf{x} \in \Delta_n} R_n(\mathbf{x}) = n / \sqrt{H_n(t_0(n))}$, where $t_0(n)$ is the unique positive root of the cubic $(n - 1)(2n - 3)t^3 + (2n - 5)t^2 + (n - 5)t - 1 = 0$, and prove **$R_n(\mathbf{x}) < \frac{1}{2}$ for every $n \ge 14$** (with $\max R_n \to 1/e$).
   - Combining this with Allikvere's Theorem 3.8 across the entire regime $14 \le N \le 26$ where $\min_i c_{i+1}/c_i > 4/3$ holds yields **pure-integer certified speed-product thresholds and exact prime cutoffs for every $N \in \{14, \dots, 26\}$**, including the live open world-frontier case **$N = 16$** ($n = 15$): $\ln(v_1 \cdots v_{15}) < 496.67$, net threshold $483.18$ after $\operatorname{lcm}(2, \dots, 16) = 720{,}720$, requiring **93 primes above $16$ (up to $p = 523$)** vs. $958.5$ from Malikiosis–Santos–Schymura (`arXiv:2411.06903v2`, *FMS* 2025).
2. **Modular Invisibility & Generalized Composite Shifting Obstructions for Strict Counterexamples $H < 1/N$ (Section 3):**
   Directly targeting the boundary-contact gap between tight clocks ($H = 1/N$) and strict counterexamples ($H < 1/N$), we prove that on every modulus $D \in \{N + 1, \dots, 2 N\}$, all runners with $1 < \gcd(d_i, D) < D$ are completely invisible at every unit time $a/D$ ($a \in \mathbb{Z}_D^\times$), forcing either $D \mid d_i$ for some $i$ or a complete unit-pair cover of $\mathbb{Z}_D^\times / \{\pm 1\}$ (at least $\varphi(D)/2$ coprime speeds), paired with a 4-line Generalized Composite Shifting Lemma.
3. **Unconditional Structural Collapse & Sub-Union-Bound Rationality (Section 4):**
   Dropping the inductive assumption $\mathrm{LRC}(m)$ ($m < N$) from our Gaussian–Banaszczyk $\ell_2$ Leave-One-Out engine completely yields: (a) unconditional half-rank $\ell_2$-short relation collapse at $1/N$ for every $N \ge 4$, and (b) unconditional full-rank rationality and an exact $N^{\frac{3}{2} N + o(N \log N)}$ bound for every clock with $H(d) \le \lambda < \frac{1}{2(N - 2)}$ (strictly above the trivial union bound $\frac{1}{2(N - 1)}$), using an exact telescoping identity $\prod_{r=0}^{N-3} (\frac{1}{2(r+1)} - \frac{1}{2(N-1)})^{-1} = (2(N - 1))^{N - 2}$.

---

## 2. Theorem 1 — Universal Shape-Factor Theorem & Certified KZ-Flag Thresholds ($N = 14 \dots 26$)

Following Allikvere (`arXiv:2609.02604v2`, Section 3.5), for $n \ge 3$ and $\mathbf{x} \in \Delta_n := \{\mathbf{x} \in \mathbb{R}_{>0}^n : \sum_i x_i = 1\}$, set $u_i := x_i / \max_j x_j \in (0, 1]$, $q(u) := 1 + 2u - u^2$, $a(u) := q(u) / u^{2/n}$, $w(u) := u^2 / q(u)$, and
$$R_n(\mathbf{x}) := \frac{n \left(\prod_{i=1}^n x_i\right)^{1/n}}{\left(\prod_{i=1}^n q(u_i) \cdot \sum_{i=1}^n \frac{x_i^2}{q(u_i)}\right)^{1/2}} = \frac{n}{\sqrt{H_n(\mathbf{u})}}, \qquad H_n(\mathbf{u}) := \left(\sum_{i=1}^n w(u_i)\right) \prod_{i=1}^n a(u_i).$$
For $n \ge 7$, let $\alpha_n := \frac{(n - 2) - \sqrt{(n - 2)^2 - 4(n - 1)}}{2(n - 1)} \in (0, 1)$ be the smaller positive root of $(n - 1)u^2 - (n - 2)u + 1 = 0$.

### Statement

1. **(Universal $1$-variable reduction for all $n \ge 9$):** For every $n \ge 9$, the global minimum of $H_n(\mathbf{u})$ on $\{\mathbf{u} \in (0, 1]^n : \max_i u_i = 1\}$ is attained when exactly one coordinate equals $1$ and the remaining $n - 1$ coordinates equal the unique positive root $t_0(n) \in (0, \alpha_n)$ of the strictly increasing cubic
   $$P_n(t) := (n - 1)(2n - 3) t^3 + (2n - 5) t^2 + (n - 5) t - 1 = 0.$$
   Hence
   $$\max_{\mathbf{x} \in \Delta_n} R_n(\mathbf{x}) = \frac{n}{\sqrt{H_n(t_0(n))}}, \qquad H_n(t) = \frac{\big(1 + 2t + (2n - 3)t^2\big)\, q(t)^{n - 2}}{t^{2(n - 1)/n}}.$$
2. **(Universal bound $R_n(\mathbf{x}) < \frac{1}{2}$ for all $n \ge 14$):** For every $n \ge 14$ and every $\mathbf{x} \in \Delta_n$, $R_n(\mathbf{x}) < \frac{1}{2}$ (and $\lim_{n \to \infty} \max_{\mathbf{x} \in \Delta_n} R_n(\mathbf{x}) = \frac{1}{e}$).

### Proof

1. **Interior coordinates coincide (valid for all $n \ge 7$):** As in Allikvere Lemma 3.7, $H_n(\mathbf{u}) \to \infty$ as any $u_i \to 0^+$, so a minimizer exists. Varying a single interior coordinate $u \in (0, 1)$ with $C := \sum_{j \ne i} w(u_j) > 0$ gives $\frac{n}{2} u^{1 + 2/n} \phi'(u) = -[C\{(n - 1)u^2 - (n - 2)u + 1\} - (n - 1)u^2]$, which has a unique root in $(0, 1)$ lying inside $(0, \alpha_n)$. At any interior critical point, writing $A := \sum_i w(u_i)$,
   $$g_n(u) := \frac{q(u)\{1 - (n - 2)u + (n - 1)u^2\}}{n\, u^2(1 + u)} = \frac{1}{A}.$$
   A direct expansion shows $n u^3(1 + u)^2 g_n'(u) = -Q_n(u)$, where
   $$Q_n(u) := 2 - (n - 7)u - (2n - 8)u^2 - (4n - 6)u^3 + 2(n - 1)u^4 + (n - 1)u^5.$$
   - At $n = 7$: $\alpha_7 = 1/3$, and $Q_7(u) > 2 - 6(1/9) - 22(1/27) = 14/27 > 0$ on $(0, 1/3)$.
   - For every $n \ge 8$: evaluating $(n - 1)u^2 - (n - 2)u + 1$ at $u = \frac{1}{n - 4}$ gives $\frac{7 - n}{(n - 4)^2} < 0$ (while at $u = 0$ it is $+1 > 0$), so $\alpha_n < \frac{1}{n - 4}$. Dropping the positive $u^4, u^5$ terms on $(0, \alpha_n)$ yields
     $$Q_n(u) \;>\; 2 - \frac{n - 7}{n - 4} - \frac{2(n - 4)}{(n - 4)^2} - \frac{4n - 6}{(n - 4)^3} \;>\; 2 - 1 - \frac{1}{2} - \frac{1}{2} = 0$$
     (since $\frac{2}{n - 4} \le \frac{1}{2}$ and $\frac{4n - 6}{(n - 4)^3} \le \frac{26}{64} < \frac{1}{2}$ for all $n \ge 8$).
   Thus $g_n$ is strictly decreasing on $(0, \alpha_n)$ for all $n \ge 7$, forcing all interior coordinates of a minimizer to share one common value $t \in (0, \alpha_n)$.

2. **Ruling out $k \ge 2$ coordinates equal to $1$ (for all $n \ge 9$):** Since $(\ln a(u))' = \frac{-2((n - 1)u^2 - (n - 2)u + 1)}{n u q(u)}$, $a(u)$ decreases on $(0, \alpha_n)$, increases to a local maximum, and decreases to $a(1) = 2$, so $\min_{u \in (0, 1]} a(u) = \min(a(\alpha_n), 2)$. Moreover, evaluating $(n - 1)u^2 - (n - 2)u + 1$ at $u = \frac{1}{n - 2}$ gives $\frac{n - 1}{(n - 2)^2} > 0$, so $\alpha_n \in (\frac{1}{n - 2}, \frac{1}{n - 4})$ for all $n \ge 8$. Whenever $a(\alpha_n) < 2$, if $k \ge 2$ coordinates equal $1$, then $H_n(\mathbf{u}) \ge \frac{k}{2} 2^k a(\alpha_n)^{n - k} \ge 4\, a(\alpha_n)^{n - 2}$. Comparing against the $k = 1$ upper bound $H_n(t_0(n)) \le H_n(\alpha_n) = (1 + \frac{2(n - 1)\alpha_n^2}{q(\alpha_n)}) a(\alpha_n)^{n - 1}$, cancelling $a(\alpha_n)^{n - 2}$ shows $H_n|_{k \ge 2} > H_n|_{k = 1}$ whenever
   $$a(\alpha_n) < 2 \qquad \text{and} \qquad \left(1 + \frac{2(n - 1)\alpha_n^2}{q(\alpha_n)}\right) a(\alpha_n) < 4.$$
   Using $\alpha_n \in (\frac{1}{n - 2}, \frac{1}{n - 4})$, both inequalities are certified directly via exact integer powers for $9 \le n \le 35$ (and hold for all $n \ge 35$ since $a(\alpha_n) < (1 + \frac{2}{n - 4})(n - 2)^{2/n}$ and $1 + \frac{2(n - 1)}{(n - 4)^2}$ are both strictly decreasing, verified at $n = 35$).

3. **Uniqueness of $t_0(n)$ and proof of $R_n < \frac{1}{2}$ for all $n \ge 14$:** For $k = 1$, logarithmic differentiation of $H_n(t)$ gives $\frac{n t q(t)(1 + 2t + (2n - 3)t^2)}{2} (\ln H_n(t))' = P_n(t)$, which is strictly increasing on $(0, \infty)$ for all $n \ge 6$ with $P_n(0) = -1 < 0 < P_n(\alpha_n)$, giving a unique minimizer $t_0(n) \in (0, \alpha_n)$. For $14 \le n \le 35$, exact rational root bracketing and exact integer-power comparisons certify $H_n(t_0(n)) > 4 n^2$ (hence $R_n < 1/2$). For **every $n \ge 35$** and any $t = s/n \in (0, \alpha_n)$, we have $s < \frac{n}{n - 4} \le \frac{35}{31} < 1.2$, so $\ln(1 + \frac{2s}{n} - \frac{s^2}{n^2}) \ge \frac{2s}{n} - \frac{3s^2}{n^2}$ gives $(n - 2)\ln q(s/n) > 2s - \frac{4s + 3s^2}{n} > 2s - \frac{10}{n}$. Since $s \mapsto e^{2s} s^{-2(1 - 1/n)}$ attains its global minimum at $s = 1 - \frac{1}{n}$ with value $> e^{2 - 2/n}$,
   $$\frac{H_n(s/n)}{n^2} \;>\; n^{-2/n} e^{2 - 12/n},$$
   which is strictly increasing for all $n \ge 3$ and exceeds $4$ at $n = 35$ (pure-integer certified: $2 - \frac{12}{35} - \frac{2\ln 35}{35} > 2\ln 2$). $\square$

### Corollary 1.1 — Certified KZ-Flag Speed-Product Thresholds for All $N \in \{14, \dots, 26\}$

Because Allikvere's ratio hypothesis $\min_{1 \le i < n - 1} c_{i+1}/c_i > 4/3$ holds for every $n \le 25$ ($N \le 26$) and fails at $n = 26$ ($N = 27$), combining Theorem 1 with Allikvere's Theorem 3.8 and forced divisibility $\operatorname{lcm}(2, \dots, N) \mid v_1 \cdots v_n$ gives the following pure-integer certified thresholds (`check_frontier_kz_and_obstructions.py`):

| $N$ | $n = N - 1$ | Certified $r_n > \max R_n$ | $\ln A_n$ UB | $\ln(v_1 \cdots v_n)$ UB | Net threshold after $\operatorname{lcm}(2, \dots, N)$ | Primes $p > N$ needed | Max prime $p_{\max}$ |
| ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: |
| $14$ | $13$ | $5043/10000$ | $29.48$ | $341.01$ | $328.22$ | $67$ | $367$ |
| $15$ | $14$ | $1239/2500$ | $32.96$ | $414.66$ | $401.86$ | $79$ | $439$ |
| **$16$** | **$15$** | **$4881/10000$** | **$36.54$** | **$496.67$** | **$483.18$** | **$93$** | **$523$** |
| $17$ | $16$ | $2407/5000$ | $40.21$ | $587.25$ | $570.93$ | $106$ | $617$ |
| $18$ | $17$ | $1189/2500$ | $43.97$ | $686.61$ | $670.29$ | $121$ | $719$ |
| $19$ | $18$ | $4703/10000$ | $47.81$ | $794.90$ | $775.64$ | $136$ | $827$ |
| $20$ | $19$ | $291/625$ | $51.73$ | $912.32$ | $893.05$ | $154$ | $953$ |
| $21$ | $20$ | $4613/10000$ | $55.72$ | $1039.01$ | $1019.74$ | $172$ | $1069$ |
| $22$ | $21$ | $2287/5000$ | $59.79$ | $1175.13$ | $1155.87$ | $191$ | $1217$ |
| $23$ | $22$ | $4539/10000$ | $63.92$ | $1320.83$ | $1298.43$ | $211$ | $1373$ |
| $24$ | $23$ | $2253/5000$ | $68.12$ | $1476.24$ | $1453.84$ | $232$ | $1523$ |
| $25$ | $24$ | $1119/2500$ | $72.38$ | $1641.50$ | $1617.49$ | $254$ | $1669$ |
| $26$ | $25$ | $278/625$ | $76.70$ | $1816.74$ | $1792.73$ | $278$ | $1873$ |

*(Note: At $N = 14, 15$ these agree with and slightly tighten Allikvere's $341.032$ and $414.779$ via sharper $4$-digit rational $r_n$. At the open world frontier $N = 16$, MSS gives $\ln(v_1 \cdots v_{15}) < 958.5$; Corollary 1.1 nearly halves it to $496.67$.)*

---

## 3. Theorem 2 — Modular Invisibility & Generalized Composite Shifting (Boundary-Contact Obstructions)

Unlike continuous Fourier bounds (which cannot distinguish $H(d) = 1/N$ from $H(d) < 1/N$), discrete divisibility at $D \in \{N, \dots, 2 N\}$ strictly separates strict counterexamples ($H < 1/N$) from tight clocks ($H = 1/N$):

### Statement (Modular Invisibility & Forced-Unit-Cover Theorem)

Let $N \ge 4$ and let $d = (d_1, \dots, d_{N - 1}) \in \mathbb{Z}_{>0}^{N - 1}$ be a **strict counterexample** to $\mathrm{LRC}(N)$ ($H(d) < 1/N$). Then for **every integer $D \in \{N + 1, \dots, 2 N\}$**, at every unit time $t = a / D$ ($a \in \mathbb{Z}_D^\times$), every runner $d_i$ with $1 < \gcd(d_i, D) < D$ satisfies $\|a d_i / D\| \ge \frac{2}{D} \ge \frac{1}{N}$ (hence is **invisible** at all unit times on $\mathbb{Z}_D$). Consequently, for every $D \in \{N + 1, \dots, 2 N\}$, **either**:
1. $D \mid d_i$ for some $i \in \{1, \dots, N - 1\}$, **or**
2. the speeds coprime to $D$ cover **all** $\frac{1}{2}\varphi(D)$ pairs $\{\pm u\} \in \mathbb{Z}_D^\times / \{\pm 1\}$ (forcing at least $\frac{1}{2}\varphi(D)$ speeds coprime to $D$ and at most $N - 1 - \frac{1}{2}\varphi(D)$ speeds sharing any prime factor with $D$).

### Proof

Fix $D \in \{N + 1, \dots, 2 N\}$ and $a \in \mathbb{Z}_D^\times$. Since $\frac{2}{D} \ge \frac{1}{N}$, failing $\|a d_i / D\| \ge \frac{1}{N}$ requires $a d_i \equiv -1, 0, \text{ or } +1 \pmod D$. Because $\gcd(a, D) = 1$:
- $a d_i \equiv 0 \pmod D \iff D \mid d_i$;
- $a d_i \equiv \pm 1 \pmod D \iff \gcd(d_i, D) = 1$ and $a \equiv \pm d_i^{-1} \pmod D$.

Thus no runner with $1 < \gcd(d_i, D) < D$ can satisfy $\|a d_i / D\| < \frac{1}{N}$ at any $a \in \mathbb{Z}_D^\times$. If $D \nmid d_i$ for all $i$, then every unit pair $\{\pm a\} \in \mathbb{Z}_D^\times / \{\pm 1\}$ must equal $\{\pm d_i^{-1}\}$ for some runner $d_i$ coprime to $D$. $\square$

### Corollaries 2.1–2.3

- **Corollary 2.1 (Power-of-2 & Prime-Power Dichotomies):** Let $2^e$ be the unique power of $2$ in $(N, 2 N]$. In any strict counterexample, either $2^e \mid d_i$ for some $i$, or at least $2^{e - 2} > N / 4$ speeds are odd and hit every odd pair $\{\pm 1, \pm 3, \dots, \pm(2^{e-1}-1)\} \pmod{2^e}$. Likewise for $D = 2N$ (if $N = 2^m$, either $2N \mid d_i$ or at least $N / 2$ speeds are odd and hit every odd pair mod $2N$), and for every prime $p \in (N, 2N)$ (either $p \mid d_i$ or $d \bmod p$ covers all $(p - 1)/2$ pairs; for $p = 2N - 1$ prime, such as $p = 31$ at $N = 16$, this forces either $p \mid d_i$ or $d \equiv (\pm 1, \dots, \pm(N - 1)) \pmod p$).
- **Corollary 2.2 ($N = 16$ profile):** For any strict counterexample at $N = 16$ ($k = 15$), in addition to $\operatorname{lcm}(2, \dots, 16) = 720{,}720 \mid \prod d_i$, every $D \in \{17, \dots, 32\}$ not dividing some $d_i$ forces full unit-pair coverage — e.g., $D = 31$ forces all $15$ pairs; $D = 29$ forces $14$; $D = 23$ forces $11$; $D = 25$ forces $10$ (at most $5$ multiples of $5$); $D = 27$ forces $9$ (at most $6$ multiples of $3$); $D = 32$ forces $8$ odd pairs (at most $7$ even speeds).
- **Corollary 2.3 (Generalized Composite Shifting Lemma):** Assume $\mathrm{LRC}(m)$ for all $m < N$, and let $V = \{d_1, \dots, d_{N-1}\}$. If an integer $g \ge 2$ divides a proper nonempty subset $V_{\mathrm{div}} = \{d \in V : g \mid d\}$ and the remaining speeds $V_{\mathrm{rem}} = V \setminus V_{\mathrm{div}}$ satisfy
  $$\sum_{d \in V_{\mathrm{rem}}} \frac{1}{g_d} \left\lceil \frac{2 g_d}{N} \right\rceil \;<\; 1 \qquad \left(g_d := \frac{g}{\gcd(g, d)} \ge 2\right),$$
  then $V$ satisfies $\mathrm{LRC}(N)$. *(Proof: By $\mathrm{LRC}(|V_{\mathrm{div}}| + 1)$, pick $t_0$ with $\min_{d \in V_{\mathrm{div}}} \|t_0 d\| \ge \frac{1}{|V_{\mathrm{div}}| + 1} > \frac{1}{N}$. All $g$ shifts $t_0 + a / g$ ($0 \le a < g$) preserve $t_0 d \bmod 1$ on $V_{\mathrm{div}}$, while each $d \in V_{\mathrm{rem}}$ visits a $g_d$-point equally spaced grid on $\mathbb{T}$, hitting the open arc $(-1/N, 1/N)$ of length $2/N$ at most $\lceil 2 g_d / N \rceil$ times out of $g_d$. By the union bound, some $a \in \{0, \dots, g - 1\}$ avoids $(-1/N, 1/N)$ for every $d \in V_{\mathrm{rem}}$.)*

---

## 4. Theorem 3 — Unconditional Structural Collapse & Sub-Union-Bound Rationality (Zero Induction)

Dropping the inductive assumption $\mathrm{LRC}(m)$ ($m < N$) from our Gaussian–Banaszczyk $\ell_2$ Leave-One-Out engine (replacing $\mathrm{LRC}(q + 1)$ by the 1-line trivial union bound $\operatorname{ML}(u_1, \dots, u_q) \ge \frac{1}{2 q}$ on the coalesced vector $w \in U_r$ with $q \le r + 1$ distinct positive integers) yields two **100% unconditional** theorems for all $N \ge 4$:

1. **(Unconditional Half-Rank $\ell_2$-Collapse at $1/N$):** Without assuming $\mathrm{LRC}(m)$ for any $m < N$, every real vector $d \in (\mathbb{R} \setminus \{0\})^{N - 1}$ with $H(d) \le \frac{1}{N}$ satisfies at least $\lfloor (N - 1)/2 \rfloor$ linearly independent integer relations $m^{(1)}, \dots, m^{(\lfloor (N-1)/2 \rfloor)} \in d^\perp \cap \mathbb{Z}^{N - 1}$ with
   $$\|m^{(r + 1)}\|_2 \;<\; \frac{\sqrt{c_N (N - 2)\, x_r}}{\pi \left(\frac{1}{2(r + 1)} - \frac{1}{N}\right)} \qquad \left(0 \le r \le \left\lfloor \frac{N - 3}{2} \right\rfloor\right).$$
2. **(Unconditional Full-Rank Rationality & Finite Checking Below $\frac{1}{2(N - 2)}$):** For every $N \ge 4$ and every threshold $\lambda \in (0, \frac{1}{2(N - 2)})$ (note $\frac{1}{2(N - 2)} > \frac{1}{2(N - 1)}$ is strictly above the trivial union bound!), for all $r = 0, \dots, N - 3$ we have $\delta_r(\lambda) := \frac{1}{2(r + 1)} - \lambda > 0$. Running the Gaussian–Banaszczyk $\ell_2$ induction through all $N - 2$ steps proves **unconditionally** that every real vector $d \in (\mathbb{R} \setminus \{0\})^{N - 1}$ with $H(d) \le \lambda$ is a real scalar multiple of a primitive integer vector $d^{\mathrm{prim}}$ with
   $$\|d^{\mathrm{prim}}\|_2 \;<\; \prod_{r=0}^{N-3} \frac{\sqrt{c_N (N - 2)\, x_r(\lambda)}}{\pi\, \delta_r(\lambda)}.$$
   In particular, at the trivial union bound $\lambda = \frac{1}{2(N - 1)}$, the slack reciprocals telescope identically to
   $$\prod_{r=0}^{N-3} \frac{1}{\frac{1}{2(r + 1)} - \frac{1}{2(N - 1)}} \;=\; \prod_{r=0}^{N-3} \frac{2(r + 1)(N - 1)}{N - 2 - r} \;=\; \big(2(N - 1)\big)^{N - 2},$$
   giving an unconditional $N^{\frac{3}{2} N + \frac{1}{2} N \log\log N + O(N)}$ rationality and norm bound with zero inductive assumptions.
