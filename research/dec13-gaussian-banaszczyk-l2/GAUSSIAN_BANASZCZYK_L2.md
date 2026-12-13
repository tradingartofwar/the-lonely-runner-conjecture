# A Gaussian–Banaszczyk $\ell_2$ Leave-One-Out Finite-Checking Theorem for the Lonely Runner Conjecture

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Lemmas 1, 3, 4, 5, Theorems 2 and 6, and Corollaries 6.1–6.3 below.  
- **Finite rational / pure-integer verifications (`REPRODUCED` / `OBSERVED`):** All exact checks in [`check_gaussian_banaszczyk_l2.py`](check_gaussian_banaszczyk_l2.py).  
- **Literature snapshot:** Checked December 13, 2026; no claim of priority or resolution of the general Lonely Runner Conjecture is made.

Run the complete pure-integer / exact rational verifier from the repository root (Python 3.10+, standard library only, ~3 seconds, zero uncertified floats):

```bash
python3 -W error research/dec13-gaussian-banaszczyk-l2/check_gaussian_banaszczyk_l2.py
```

---

## 1. Overview: from $\ell_\infty$ to $\ell_2$ via Jacobi Theta waves and 3-line Banaszczyk transference

Let $N \ge 4$ be the total number of runners, $k = N - 1$, and $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$. Write $H(d) := \sup_{t > 0} \min_{1 \le i \le k} \|t d_i\|$.

Using an $\ell_\infty$-supported kernel (such as Dolph–Chebyshev of degree $M_r$) inside the five-line Leave-One-Out Kernel Engine forces $N - 2$ linearly independent integer relations $m^{(1)}, \dots, m^{(N-2)} \in L := d^\perp \cap \mathbb{Z}^k$ with $\|m^{(r+1)}\|_\infty \le M_r = O(\delta_r^{-1} \ln(N / \delta_r))$, giving $\max_j |d_j| \le N^{\frac{3}{2} N + O(N \log\log N)}$ via row-wise Hadamard bounds.

Here we replace compactly supported trigonometric polynomials with the **periodized Gaussian (Jacobi Theta) kernel**
$$J_\sigma(u) := \sum_{n \in \mathbb{Z}} e^{-\sigma n^2} e^{2\pi i n u} = \sqrt{\frac{\pi}{\sigma}} \sum_{\ell \in \mathbb{Z}} e^{-\frac{\pi^2}{\sigma}(u - \ell)^2} \qquad (\sigma > 0).$$
Its $k$-fold product $W(x) = \prod_{i=1}^k J_\sigma(x_i - y_i)$ has Fourier weight $e^{-\sigma \|m\|_2^2}$ depending **purely on the Euclidean norm $\|m\|_2$**. Pairing the five-line Leave-One-Out Engine with a **three-line Poisson-summation proof of Banaszczyk's lattice tail bound** (Banaszczyk 1993, Lemma 1.5), a 12-line elementary Coalescing Lemma, and the exact lattice determinant identity $\det(d^\perp \cap \mathbb{Z}^k) = \|d\|_2$ yields **four simultaneous improvements** over the Dolph–Chebyshev $\ell_\infty$ bound:

1. **Tighter base ($\sqrt{\ln N}$ instead of $\ln N$):** Cuts the per-row factor by $\sqrt{\ln N}$, lowering the asymptotic bound from $N^{\frac{3}{2} N + N\log\log N + O(N)}$ to **$N^{\frac{3}{2} N + \frac{1}{2} N\log\log N + O(N)}$** (with zero ceiling-rounding loss).
2. **Direct Euclidean norm bound ($\|d\|_2$ instead of $\max_j |d_j|$):** Yields immediate corollaries for the full speed sum $\sum_{j=1}^{N-1} |d_j| \le \sqrt{N - 1}\, \|d\|_2$ and the speed product $\prod_{j=1}^{N-1} |d_j| \le (\|d\|_2 / \sqrt{N - 1})^{N - 1}$.
3. **Dramatically earlier universal crossovers (all from a single closed-form one-line formula, zero numerical optimization):**
   - Strictly beats Malikiosis–Santos–Schymura (`arXiv:2411.06903v2`, *FMS* 2025, $\binom{N}{2}^{N-2}$) on **$\|d\|_2$ for every $N \ge 7$** and on the **full speed sum $\sum_j |d_j|$ for every $N \ge 8$** (at $N = 100$: $10^{73.35}\times$ smaller; at $N = 1000$: $10^{1220}\times$ smaller).
   - Strictly beats Jaan Allikvere (`arXiv:2609.02604v2`, Sept 24, 2026) Remark 3.9's general Minkowski bound $\frac{N!(N-1)!}{2^{N-1}}$ on **$\|d\|_2$ for every $N \ge 133$** and on the **full speed sum $\sum_j |d_j|$ for every $N \ge 140$** (slashing the crossover from $N = 1859$ down to $N = 133/140$; at $N = 1000$: $10^{364}\times$ smaller).
   - Note explicitly where Allikvere's Theorem 3.8 (KZ-flag bound) remains sharper: for $N \le 26$ (where his ratio hypothesis $\min_i c_{i+1}/c_i > 4/3$ holds, before failing at $N = 27$), Theorem 3.8 gives much smaller finite-$N$ speed-product thresholds (e.g., $\ln(d_1 \cdots d_{14}) < 414.78$ at $N = 15$, compared to $710.75$ from our one-line formula and $810.07$ from MSS).
4. **Holds for both minimal counterexamples and tight clocks ($H(d) = 1/N$)** and automatically proves rationality of every real clock with $H(d) \le 1/N$.

---

## 2. Lemma 1 — Elementary Tail Bound for the Jacobi Theta Kernel

Define the absolute constant
$$C_0 := \frac{2}{\sqrt{\pi}\,(1 - e^{-4})} \in (1.149432,\, 1.149433).$$

### Statement

Let $\delta \in (0, 1/2)$, $k \ge 3$, and set $y := \frac{2 C_0 k}{\delta}$, $x := \ln y + \frac{1}{2}\ln(2 \ln y)$, and $\sigma := \frac{\pi^2 \delta^2}{x} > 0$. Then:
1. For every $\sigma > 0$ with $x = \frac{\pi^2 \delta^2}{\sigma} \ge 1$,
   $$\eta(J_\sigma, \delta) := \sup_{\|u\| \ge \delta} J_\sigma(u) \;\le\; \frac{C_0}{\delta}\, \sqrt{x}\, e^{-x}.$$
2. With the choice $x = \ln y + \frac{1}{2}\ln(2 \ln y)$ above, $x > 3$ and $k \cdot \eta(J_\sigma, \delta) < \frac{1}{2}$.

### Proof

1. By $1$-dimensional Poisson summation, $J_\sigma(u) = \sqrt{\frac{\pi}{\sigma}} \sum_{\ell \in \mathbb{Z}} e^{-a(u - \ell)^2}$ where $a := \frac{\pi^2}{\sigma} = \frac{x}{\delta^2} > 4 x \ge 4$. Since $J_\sigma$ is even and $1$-periodic, take $u \in [\delta, 1/2]$. Check every $\ell \in \mathbb{Z}$:
   - $\ell = 0$: $|u| \ge \delta \implies e^{-a u^2} \le e^{-a \delta^2}$.
   - $\ell = 1$: $|u - 1| = 1 - u \ge \frac{1}{2} > \delta \implies e^{-a(1 - u)^2} < e^{-a \delta^2}$.
   - $\ell \ge 2$: set $j = \ell - 1 \ge 1$; then $|u - \ell| = \ell - u \ge \ell - \frac{1}{2} > j + \delta$, and $(j + \delta)^2 = j^2 + 2j\delta + \delta^2 > \delta^2 + j$, so $e^{-a(u - \ell)^2} < e^{-a(\delta^2 + j)}$.
   - $\ell \le -1$: set $j = |\ell| \ge 1$; then $|u - \ell| = u + j \ge j + \delta$, so again $e^{-a(u - \ell)^2} < e^{-a(\delta^2 + j)}$.

   Summing over all $\ell \in \mathbb{Z}$ gives
   $$\sum_{\ell \in \mathbb{Z}} e^{-a(u - \ell)^2} \;\le\; 2 e^{-a \delta^2} \sum_{j=0}^\infty e^{-a j} = \frac{2 e^{-a \delta^2}}{1 - e^{-a}} < \frac{2 e^{-x}}{1 - e^{-4}}.$$
   Multiplying by $\sqrt{\frac{\pi}{\sigma}} = \frac{\sqrt{x}}{\sqrt{\pi}\,\delta}$ yields $\eta(J_\sigma, \delta) \le \frac{C_0}{\delta} \sqrt{x}\, e^{-x}$.

2. Since $k \ge 3$ and $\delta < 1/2$, we have $y = \frac{2 C_0 k}{\delta} > 12 C_0 > 13.79 > e^2$, so $z := \ln y > 2.62$ and $x = z + \frac{1}{2}\ln(2z) > 3.4 > 1$. Since $\frac{1}{2}\ln(2z) < z$ (as $2z < e^{2z}$ for all $z > 0$),
   $$\frac{e^x}{\sqrt{x}} = y \sqrt{\frac{2z}{z + \frac{1}{2}\ln(2z)}} \;>\; y = \frac{2 C_0 k}{\delta},$$
   hence $k \cdot \eta(J_\sigma, \delta) \le \frac{C_0 k}{\delta} \frac{\sqrt{x}}{e^x} < \frac{1}{2}$. $\square$

---

## 3. Theorem 2 — Leave-One-Out $\ell_2$ Relative-Mass Inequality

### Statement

Let $N \ge 3$, $k = N - 1$, and $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$ satisfy $H(d) \le \frac{1}{N}$. Let $y \in \mathbb{R}^k$ satisfy $\min_{1 \le i \le k} \|y_i\| \ge \frac{1}{N} + \delta$ with $\delta \in (0, 1/2)$, and let $\sigma > 0$ satisfy $k \cdot \eta(J_\sigma, \delta) < 1$. Define
$$L := \{m \in \mathbb{Z}^k : m \cdot d = 0\}, \qquad L_{\mathrm{good}} := \{m \in L : m \cdot y \in \mathbb{Z}\}, \qquad L_{\mathrm{bad}} := L \setminus L_{\mathrm{good}}.$$
Then
$$\frac{\sum_{m \in L_{\mathrm{bad}}} e^{-\sigma \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma \|m\|_2^2}} \;\ge\; \frac{1 - k \cdot \eta(J_\sigma, \delta)}{2 - k \cdot \eta(J_\sigma, \delta)}.$$
In particular, if $k \cdot \eta(J_\sigma, \delta) < \frac{1}{2}$, then the relative Gaussian mass of $L_{\mathrm{bad}}$ is strictly greater than $\frac{1}{3}$.

### Proof

Define $W(x) := \prod_{i=1}^k J_\sigma(x_i - y_i)$ and $W_{\setminus j}(x) := \prod_{i \ne j} J_\sigma(x_i - y_i)$ ($1 \le j \le k$). Since $H(d) \le \frac{1}{N}$ (and $\|{-t d_i}\| = \|t d_i\|$, $\|0\| = 0$), for every $t \in \mathbb{R}$ there exists $\ell = \ell(t)$ with $\|t d_\ell\| \le \frac{1}{N}$, hence $\|t d_\ell - y_\ell\| \ge \delta$ and $J_\sigma(t d_\ell - y_\ell) \le \eta := \eta(J_\sigma, \delta)$. Since $W_{\setminus j} > 0$,
$$W(t d) \;\le\; \eta \sum_{j=1}^k W_{\setminus j}(t d) \qquad (\forall\, t \in \mathbb{R}).$$
Because $\sum_{n \in \mathbb{Z}} e^{-\sigma n^2} < \infty$, the Fourier series of $W$ and $W_{\setminus j}$ converge absolutely and uniformly on $\mathbb{R}^k$, permitting term-by-term ergodic averaging $\mathbb{E}_t[e^{2\pi i (m \cdot d) t}] = \mathbf{1}_{m \in L}$. Using $L = -L$ (so sine terms cancel) and noting that each $m \in L$ with Hamming weight $w(m) := |\{i : m_i \ne 0\}|$ appears in precisely $k - w(m)$ of the products $W_{\setminus j}$, subtracting $\eta \sum_j \mathbb{E}_t[W_{\setminus j}(td)]$ from $\mathbb{E}_t[W(td)]$ gives
$$\sum_{m \in L} \big(1 - (k - w(m))\eta\big)\, e^{-\sigma \|m\|_2^2} \cos(2\pi m \cdot y) \;\le\; 0.$$
Since $k \eta < 1$, every weight satisfies $0 < 1 - k\eta \le 1 - (k - w(m))\eta \le 1$. On $L_{\mathrm{good}}$, $\cos(2\pi m \cdot y) = 1$; on $L_{\mathrm{bad}}$, $\cos(2\pi m \cdot y) \ge -1$. Hence
$$(1 - k\eta) \sum_{m \in L_{\mathrm{good}}} e^{-\sigma \|m\|_2^2} \;\le\; \sum_{m \in L_{\mathrm{bad}}} e^{-\sigma \|m\|_2^2}.$$
Adding $(1 - k\eta) \sum_{m \in L_{\mathrm{bad}}} e^{-\sigma \|m\|_2^2}$ to both sides and dividing by $(2 - k\eta) \sum_{m \in L} e^{-\sigma \|m\|_2^2} > 0$ yields the claimed inequality. Since $u \mapsto \frac{1 - u}{2 - u}$ decreases on $[0, 1)$, $k\eta < \frac{1}{2}$ gives $> \frac{1}{3}$. $\square$

---

## 4. Lemma 3 — Three-Line Banaszczyk Lattice Tail Bound

*(Classical result: W. Banaszczyk, Math. Ann. 296 (1993), Lemma 1.5; included below with a self-contained three-line proof.)*

### Statement

Let $L \subset \mathbb{R}^k$ be a discrete lattice of rank $n_0 \le n$ ($n \ge 1$), let $\sigma > 0$, and let $\rho > 0$ satisfy $c := \frac{\sigma \rho^2}{n} > \frac{1}{2}$. Then
$$\frac{\sum_{m \in L,\, \|m\|_2 \ge \rho} e^{-\sigma \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma \|m\|_2^2}} \;\le\; \left(2 e c\, e^{-2 c}\right)^{n / 2}.$$
In particular, for $n = N - 2 \ge 2$, setting $a_N := \frac{2 \ln 3}{n}$ and
$$c_N := \frac{1 + a_N + \sqrt{2 a_N + a_N^2}}{2} \;>\; \frac{1}{2}$$
guarantees $\left(2 e c_N\, e^{-2 c_N}\right)^{n/2} < \frac{1}{3}$.

### Proof

If $n_0 = 0$, then $L = \{0\}$ and the left-hand side is $0$. Assume $1 \le n_0 \le n$, identify $V := \operatorname{span}_{\mathbb{R}}(L) \cong \mathbb{R}^{n_0}$ with its Euclidean metric, and let $L^* = \{x \in V : x \cdot m \in \mathbb{Z}\ \forall m \in L\}$ be its dual lattice. Set $1 - t := \frac{1}{2c} \in (0, 1)$. By $n_0$-dimensional Poisson summation on $L \subset V$, since $\frac{\pi^2}{(1 - t)\sigma} > \frac{\pi^2}{\sigma}$ makes every dual term smaller,
$$\frac{\sum_{m \in L} e^{-(1-t)\sigma \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma \|m\|_2^2}} = (1 - t)^{-n_0/2} \frac{\sum_{x \in L^*} e^{-\frac{\pi^2}{(1-t)\sigma}\|x\|_2^2}}{\sum_{x \in L^*} e^{-\frac{\pi^2}{\sigma}\|x\|_2^2}} \;\le\; (1 - t)^{-n_0/2} \;\le\; (1 - t)^{-n/2} = (2c)^{n/2}.$$
Therefore
$$\frac{\sum_{m \in L,\, \|m\|_2 \ge \rho} e^{-\sigma \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma \|m\|_2^2}} \;\le\; e^{-t \sigma \rho^2} \frac{\sum_{m \in L} e^{-(1-t)\sigma \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma \|m\|_2^2}} \;\le\; e^{-cn + \frac{n}{2}} (2c)^{n/2} = \left(2 e c\, e^{-2c}\right)^{n/2}.$$
For $c = c_N$, write $2 c_N = 1 + \varepsilon_N$ with $\varepsilon_N = a_N + \sqrt{2 a_N + a_N^2} > 0$, which satisfies $\frac{\varepsilon_N^2}{2(1 + \varepsilon_N)} = a_N = \frac{2 \ln 3}{n}$. Because $h(x) := x - 1 - \ln x - \frac{(x - 1)^2}{2x}$ satisfies $h(1) = 0$ and $h'(x) = \frac{(x - 1)^2}{2x^2} > 0$ on $x > 1$, we have $2 c_N - 1 - \ln(2 c_N) > \frac{\varepsilon_N^2}{2(1 + \varepsilon_N)} = \frac{2\ln 3}{n}$, whence $(2 e c_N e^{-2 c_N})^{n/2} = \exp(-\frac{n}{2}(2 c_N - 1 - \ln(2 c_N))) < \frac{1}{3}$. $\square$

---

## 5. Supporting Lemmas (Self-Contained)

### Lemma 4 (Elementary Coalescing Lemma)

*(Prior related statements: Yi–Gill–Bu `arXiv:2610.40694v2` Lemma 11.2; Giri–Kravitz `arXiv:2603.24784` / Allikvere `arXiv:2609.02604v2` Lemma 3.3.)*

Let $k \ge 2$ and let $U \subseteq \mathbb{R}^k$ be a rational subspace of codimension $s$ ($0 \le s \le k - 1$) containing at least one nowhere-zero real vector $d \in U \cap (\mathbb{R} \setminus \{0\})^k$. Then $U$ contains an integer vector $w \in U \cap (\mathbb{Z} \setminus \{0\})^k$ whose absolute values $\{|w_1|, \dots, |w_k|\}$ take at most $s + 1$ distinct positive values.

**Proof.** Since $U$ is rational and no coordinate hyperplane contains $U$, $U \cap (\mathbb{Q} \setminus \{0\})^k$ is nonempty. Pick $w \in U \cap (\mathbb{Q} \setminus \{0\})^k$ minimizing the number $p$ of distinct positive values $0 < \alpha_1 < \dots < \alpha_p$ of $|w_i|$, with classes $E_t = \{i : |w_i| = \alpha_t\}$ and signs $\sigma_i = \operatorname{sgn}(w_i)$. If $p \ge s + 2$, the subspace $V_w = \{x \in U : \sigma_i x_i = \sigma_j x_j\ \forall t,\ \forall i, j \in E_t\}$ has $\dim(V_w) \ge (k - s) - (k - p) = p - s \ge 2$, so there exists $z \in V_w \cap \mathbb{Q}^k$ not proportional to $w$. Letting $q_t := \sigma_i z_i / \alpha_t$ on $E_t$ and picking $t_{\min} = \arg\min q_t \ne t_{\max} = \arg\max q_t$: if $t_{\max} < t_{\min}$, set $z^* = z - q_{t_{\min}} w$ (so $r_t = q_t - q_{t_{\min}} \ge 0$, $r_{t_{\min}} = 0$, $r_{t_{\max}} > 0$) and $\tau_* = (\alpha_{t_{\min}} - \alpha_{t_{\max}})/(\alpha_{t_{\max}} r_{t_{\max}}) \in \mathbb{Q}_{>0}$; if $t_{\min} < t_{\max}$, symmetrically set $z^* = q_{t_{\max}} w - z$ and $\tau_* = (\alpha_{t_{\max}} - \alpha_{t_{\min}})/(\alpha_{t_{\min}} r_{t_{\min}}) \in \mathbb{Q}_{>0}$. In both cases $w' = w + \tau_* z^* \in V_w \cap \mathbb{Q}^k$ has $\sigma_i w'_i = \alpha_t(1 + \tau_* r_t) \ge \alpha_t > 0$ for all $i$ and merges $E_{t_{\min}}$ and $E_{t_{\max}}$, contradicting minimality of $p$. Clearing denominators yields $w \in U \cap (\mathbb{Z} \setminus \{0\})^k$. $\square$

### Lemma 5 (Lattice Determinant Identity)

For every primitive integer vector $d \in (\mathbb{Z} \setminus \{0\})^k$ ($\gcd(d_1, \dots, d_k) = 1$), the $(k - 1)$-dimensional lattice $L = d^\perp \cap \mathbb{Z}^k$ has covolume $\det(L) = \|d\|_2$.

**Proof.** By Bézout's identity for $\gcd(d_1, \dots, d_k) = 1$, there exists $u \in \mathbb{Z}^k$ with $u \cdot d = 1$. Every $z \in \mathbb{Z}^k$ decomposes uniquely as $(z - (z \cdot d)u) + (z \cdot d)u \in L \oplus \mathbb{Z} u$, so adjoining $u$ to a $\mathbb{Z}$-basis $b_1, \dots, b_{k-1}$ of $L$ gives a $\mathbb{Z}$-basis of $\mathbb{Z}^k$ spanning volume $1$. On the other hand, that $k$-dimensional parallelotope equals base volume $\det(L)$ times height $\frac{|u \cdot d|}{\|d\|_2} = \frac{1}{\|d\|_2}$, so $1 = \det(L) / \|d\|_2$. $\square$

---

## 6. Theorem 6 — Gaussian–Banaszczyk $\ell_2$ Finite-Checking Theorem

### Statement

Let $N \ge 4$, $k = N - 1$, $n = N - 2$, and assume $\mathrm{LRC}(m)$ holds for all runner counts $2 \le m \le N - 1$. Let $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$ be any real relative-speed vector with **no strict opening** at $1/N$, i.e., $H(d) \le \frac{1}{N}$ (covering both minimal counterexamples and tight clocks). Define
$$\bar{z}_N^{\mathrm{G}} := \ln(2 C_0 N (N - 1)) + \frac{\ln(N - 1)}{N - 2}, \qquad \bar{x}_N := \bar{z}_N^{\mathrm{G}} + \frac{1}{2}\ln(2 \bar{z}_N^{\mathrm{G}}),$$
with $C_0 = \frac{2}{\sqrt{\pi}(1 - e^{-4})}$ and $c_N$ as in Lemma 3.

Then:
1. **(Full-rank $\ell_2$-short relation basis & automatic rationality):** $L = d^\perp \cap \mathbb{Z}^k$ has full rank $N - 2$, so $d$ is a real scalar multiple of a primitive integer vector $d^{\mathrm{prim}} \in (\mathbb{Z} \setminus \{0\})^k$, and $L$ contains $N - 2$ linearly independent vectors $m^{(1)}, \dots, m^{(N-2)}$ with
   $$\|m^{(r+1)}\|_2 \;<\; \rho_r := \frac{\sqrt{c_N (N - 2)\, x_r}}{\pi \delta_r} \qquad (r = 0, 1, \dots, N - 3),$$
   where $\delta_r = \frac{1}{r + 2} - \frac{1}{N}$, $y_r = \frac{2 C_0 (N - 1)}{\delta_r}$, and $x_r = \ln y_r + \frac{1}{2}\ln(2 \ln y_r)$.
2. **(Closed-form $\ell_2$ master bound):** Every primitive integer representative $d \in (\mathbb{Z} \setminus \{0\})^k$ satisfies
   $$\|d\|_2 \;<\; B_{\mathrm{GB}}(N) \;:=\; (N - 1) \left(\frac{\sqrt{c_N\, \bar{x}_N}}{\pi}\, N \sqrt{N - 2}\right)^{N - 2} \;=\; N^{\frac{3}{2} N + \frac{1}{2} N \log\log N + O(N)}.$$

### Proof

1. **Inductive construction:** Suppose $m^{(1)}, \dots, m^{(r)} \in L$ ($0 \le r \le N - 3$) are linearly independent integer relations orthogonal to $d$. Let $U_r := \{x \in \mathbb{R}^k : m^{(a)} \cdot x = 0\ (1 \le a \le r)\}$. Since $d \in U_r$ is nowhere-zero, Lemma 4 supplies $w \in U_r \cap (\mathbb{Z} \setminus \{0\})^k$ with $q \le r + 1 \le N - 2$ distinct absolute values $u_1 < \dots < u_q$. By $\mathrm{LRC}(q + 1)$, there exists $\tau > 0$ with $\min_j \|\tau u_j\| \ge \frac{1}{q + 1} \ge \frac{1}{r + 2}$. Setting $y := \tau w \in U_r$, we have $\min_i \|y_i\| \ge \frac{1}{r + 2} = \frac{1}{N} + \delta_r$, and every $m \in \operatorname{span}_{\mathbb{R}}(m^{(1)}, \dots, m^{(r)})$ satisfies $m \cdot y = 0 \in \mathbb{Z}$, hence lies in $L_{\mathrm{good}}$.

   With $\sigma_r = \frac{\pi^2 \delta_r^2}{x_r}$, Lemma 1 gives $k \cdot \eta(J_{\sigma_r}, \delta_r) < \frac{1}{2}$, so Theorem 2 yields
   $$\frac{\sum_{m \in L_{\mathrm{bad}}} e^{-\sigma_r \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma_r \|m\|_2^2}} \;>\; \frac{1}{3}.$$
   Since $L \subset d^\perp$ has rank $n_0 \le k - 1 = N - 2$, Lemma 3 with $\rho_r = \sqrt{c_N (N - 2) / \sigma_r}$ gives
   $$\frac{\sum_{m \in L,\, \|m\|_2 \ge \rho_r} e^{-\sigma_r \|m\|_2^2}}{\sum_{m \in L} e^{-\sigma_r \|m\|_2^2}} \;<\; \frac{1}{3}.$$
   Therefore $L_{\mathrm{bad}}$ cannot be contained in $\{m \in L : \|m\|_2 \ge \rho_r\}$: there exists $m^{(r+1)} \in L_{\mathrm{bad}}$ (hence $m^{(r+1)} \notin \operatorname{span}_{\mathbb{R}}(m^{(1)}, \dots, m^{(r)})$) with $\|m^{(r+1)}\|_2 < \rho_r$. Running $r = 0, \dots, N - 3$ yields $N - 2$ linearly independent vectors in $L$, proving $\operatorname{rank}(L) = N - 2$ and hence rationality of $d$.

2. **Determinant + Hadamard + telescoping closure:** For a primitive representative $d \in (\mathbb{Z} \setminus \{0\})^k$, $L' := \bigoplus_{r=0}^{N-3} \mathbb{Z} m^{(r+1)} \subseteq L$ is a full-rank sublattice, so Lemma 5 and Hadamard's inequality give
   $$\|d\|_2 = \det(L) \;\le\; \det(L') \;\le\; \prod_{r=0}^{N-3} \|m^{(r+1)}\|_2 \;<\; \prod_{r=0}^{N-3} \rho_r = \left(\frac{\sqrt{c_N (N - 2)}}{\pi}\right)^{N - 2} \left(\prod_{r=0}^{N-3} \frac{1}{\delta_r}\right) \left(\prod_{r=0}^{N-3} x_r\right)^{1/2}.$$
   Using the exact telescoping factorial identity
   $$\prod_{r=0}^{N-3} \frac{1}{\delta_r} = \prod_{r=0}^{N-3} \frac{N(r + 2)}{N - r - 2} = (N - 1)\, N^{N - 2},$$
   together with AM–GM on $x_0, \dots, x_{N-3}$ and Jensen's inequality for the concave function $z \mapsto z + \frac{1}{2}\ln(2z)$, we obtain $(\prod_{r=0}^{N-3} x_r)^{1/2} \le \bar{x}_N^{(N - 2)/2}$, giving $\|d\|_2 < B_{\mathrm{GB}}(N)$. $\square$

### Corollaries 6.1–6.3 (Certified by `check_gaussian_banaszczyk_l2.py`)

- **Corollary 6.1 (Universal comparison with Malikiosis–Santos–Schymura):**
  - $\|d\|_2 < B_{\mathrm{GB}}(N) < \binom{N}{2}^{N - 2}$ for **every $N \ge 7$**, and
  - $\sum_{j=1}^{N-1} |d_j| \le \sqrt{N - 1}\, \|d\|_2 < \sqrt{N - 1}\, B_{\mathrm{GB}}(N) < \binom{N}{2}^{N - 2}$ for **every $N \ge 8$**.
  *(Proof: pure-integer certified individually for $7 \le N \le 30$; for all $N \ge 25$, $(N - 1)^{3/(2(N-2))} < 1.24$, $c_N < 0.78$, and $\bar{x}_N < 2.5\ln N + 1$, reducing $\sqrt{N - 1}\, B_{\mathrm{GB}}(N) < \binom{N}{2}^{N - 2}$ to $\frac{2.48^2 \cdot 0.78}{\pi^2}(2.5\ln N + 1) < N - 1$, certified at $N = 25$ with strictly positive derivative for all $N \ge 2$.)*

- **Corollary 6.2 (Universal comparison with Allikvere Remark 3.9):**
  - $\|d\|_2 < B_{\mathrm{GB}}(N) < \frac{N!(N - 1)!}{2^{N - 1}}$ for **every $N \ge 133$**, and
  - $\sum_{j=1}^{N-1} |d_j| \le \sqrt{N - 1}\, \|d\|_2 < \frac{N!(N - 1)!}{2^{N - 1}}$ for **every $N \ge 140$**.
  *(Proof: pure-integer certified individually for $133 \le N \le 205$; for all $N \ge 200$, Stirling gives $\frac{N!(N-1)!}{2^{N-1}} > \frac{\pi N^4}{e^4}(\frac{N^2}{2e^2})^{N-2}$, $(N-1)^{3/2} < \frac{\pi N^4}{e^4}$, $c_N < 0.62$, and $\bar{x}_N < 2.5\ln N + 1$, reducing the $(N-2)$-th root comparison to $\frac{4 e^4}{\pi^2}\cdot 0.62 \cdot (2.5\ln N + 1) < N$, certified at $N = 200$ with strictly positive derivative for all $N \ge 200$.)*

- **Corollary 6.3 (Speed-product bound):** By AM–GM applied to $d_1^2, \dots, d_{N-1}^2$,
  $$\prod_{j=1}^{N-1} |d_j| \;\le\; \left(\frac{\|d\|_2}{\sqrt{N - 1}}\right)^{N - 1} \;<\; \left(\frac{B_{\mathrm{GB}}(N)}{\sqrt{N - 1}}\right)^{N - 1}.$$

---

## 7. Pure-integer certified comparison table and open boundary

All numbers below are certified in [`check_gaussian_banaszczyk_l2.py`](check_gaussian_banaszczyk_l2.py) at pure-integer scale $10^{20}$ (zero uncertified floats):

| $N$ | $\log_{10}\binom{N}{2}^{N-2}$ (MSS) | $\log_{10}\frac{N!(N-1)!}{2^{N-1}}$ (Allikvere Rem. 3.9) | $\log_{10} B_{\mathrm{GB}}(N)$ ($\|d\|_2$, ours) | $\log_{10}(\sqrt{N-1}\, B_{\mathrm{GB}}(N))$ ($\sum |d_j|$, ours) | $\ln\prod |d_j|$ UB (Cor. 6.3) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **$7$** | $6.61$ | $4.75$ | **$6.46$** | $6.84$ | $83.80$ |
| **$8$** | $8.68$ | $6.20$ | **$8.20$** | **$8.63$** | $125.43$ |
| $10$ | $13.23$ | $9.41$ | $11.98$ | $12.46$ | $238.36$ |
| $14$ | $23.51$ | $16.82$ | $20.38$ | $20.94$ | $593.35$ |
| $15$ | $26.28$ | $18.84$ | $22.62$ | $23.19$ | $710.75$ |
| $20$ | $41.02$ | $29.75$ | $34.50$ | $35.14$ | $1481.26$ |
| $50$ | $148.23$ | $112.52$ | $119.80$ | $120.64$ | $13420.85$ |
| $100$ | $362.07$ | $284.14$ | $288.72$ | $289.71$ | $65587.25$ |
| **$133$** | $516.58$ | $410.48$ | **$410.48$** | $411.54$ | $124438.31$ |
| **$140$** | $550.36$ | $438.27$ | **$437.07$** | **$438.14$** | $139546.31$ |
| $200$ | $851.17$ | $687.59$ | $673.77$ | $674.92$ | $308203.95$ |
| $500$ | $2537.83$ | $2115.26$ | $1998.22$ | $1999.57$ | $2294384.24$ |
| $1000$ | $5687.14$ | $4831.48$ | $4467.02$ | $4468.52$ | $10271966.03$ |

### Remaining open boundary (`OPEN`)

1. **Boundary contact vs. strict failure:** Theorem 6 treats $H(d) = 1/N$ (tight clocks such as $\{1, \dots, N-1\}$) and $H(d) < 1/N$ (strict counterexamples) identically. Separating exact boundary contact from strict failure inside this short-relation regime remains the central open obstacle to proving the general Lonely Runner Conjecture.
2. **Eliminating the residual $\sqrt{\ln N}$ factor or breaking below $N^{\frac{3}{2} N}$:** Notice that $\sqrt{c_N\, \bar{x}_N} = O(\sqrt{\ln N})$ arises because the $k$-term leave-one-out union bound forces $\eta < 1/(2k)$. Whether a non-union-bound analytic kernel or a global extension of Allikvere's KZ-flag minimization past $N = 26$ can remove the $\sqrt{\ln N}$ factor (to $N^{\frac{3}{2} N + O(N)}$) — or whether joint geometry of the $N - 2$ short relations can break the $\frac{3}{2}$ exponent itself — remains open.
