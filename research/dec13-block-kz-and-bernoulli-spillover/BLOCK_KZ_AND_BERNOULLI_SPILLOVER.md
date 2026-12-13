# Universal Hermite–Block-KZ Finite Checking ($N \ge 14$) and Exact Bernoulli–Spillover Linear Cancellation ($\to \frac{1}{\sqrt{2}\, n}$)

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, 3 and Corollaries 1.1, 3.1, 3.2, 3.3 below.  
- **Finite rational / pure-integer verifications (`REPRODUCED` / `OBSERVED`):** All exact certifications in [`check_block_kz_and_bernoulli_spillover.py`](check_block_kz_and_bernoulli_spillover.py) (standard library only, fixed-point scale $10^{20}$ outward-rounded integers + exact `Fraction`, zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026, incorporating Jaan Allikvere (`arXiv:2609.02604v2`, Sept 24, 2026), Guillem Perarnau & Oriol Serra (`arXiv:1407.3381v3`, *EJC* 2016), and Xiyu Hu & Yifan Jing (`arXiv:2610.23790v1`, Oct 16, 2026). No claim of priority or resolution of the general Lonely Runner Conjecture is made.

Run the complete pure-integer / exact rational verifier from the repository root:

```bash
python3 -W error research/dec13-block-kz-and-bernoulli-spillover/check_block_kz_and_bernoulli_spillover.py
```

---

## 1. Overview

This note establishes two self-contained advances across the two active analytical frontiers of the Lonely Runner Conjecture (conventions: $N$ total runners, $n = N - 1$ distinct positive integer relative speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$, all starting at $0$, $\mathrm{ML}(V) := \max_{t \in \mathbb{T}} \min_{v \in V} \|t v\|$):

1. **Part I — Breaking Allikvere's $N = 26$ KZ-Flag Barrier for All $N \ge 14$ (Theorem 1):**
   Allikvere's KZ-flag finite-checking bound (`arXiv:2609.02604v2`, Theorem 3.8) requires the pairwise ratio condition $\min_{1 \le i < n-1} c_{i+1}/c_i > 4/3$, which fails permanently starting at $N = 27$ ($n = 26$, $\min c_{i+1}/c_i \approx 1.3188 < 4/3$). Beyond $N = 26$, Allikvere fell back to his Remark 3.9 bound $N!(N-1)!/2^{N-1}$, while our earlier Gaussian–Banaszczyk $\ell_2$ bound (PR #17) overtook Remark 3.9 starting at $N = 133$, leaving an unimproved gap for $27 \le N \le 132$.
   - Exploiting the **full Korkine–Zolotarev Hermite block inequalities** $d_i \le \gamma_{r - i + 1} (\prod_{k=i}^r d_k)^{1/(r - i + 1)}$ ($1 \le i \le r \le n - 1$) on the projected sublattices yields a **4-line, zero-casework implicit lower-bound recursion** $F_r \le \prod_{k=1}^r d_k$ valid for **every $N \ge 4$**.
   - Combined with our uniform shape-factor bound $R_n(\mathbf{x}) < \frac{1}{2}$ for all $n \ge 14$ (PR #18, Theorem 1), this closes the entire $N = 27 \dots 132$ gap and beats Allikvere Remark 3.9 (even after dividing Remark 3.9 by $n$ via AM–GM!) across **every single $N \ge 14$** — and even beats PR #17's Gaussian–Banaszczyk bound all the way past $N = 1200$ before PR #17's superior $N^{\frac{3}{2} N + o(N \log N)}$ asymptotic exponent takes over. For instance, on the speed product $v_1 \cdots v_n$, Theorem 1 beats Remark 3.9 by factors exceeding $10^{185}$ at $N = 27$, $10^{3800}$ at $N = 100$, and $10^{40{,}300}$ at $N = 300$.

2. **Part II — Exact Bernoulli–Ramp Cancellation in Hu–Jing Spillover ($\to \frac{1}{\sqrt{2}\, n}$) (Theorems 2–3 & Corollaries 3.1–3.3):**
   On October 16, 2026, Xiyu Hu and Yifan Jing (`arXiv:2610.23790v1`) broke the 60-year $\frac{1}{2n}$ barrier by proving $\mathrm{ML}(V) > \frac{1 + c}{2n}$ for a small absolute constant $c > 0$, combining Type-I common-center overlap with a Type-II **Dilation Spillover Inequality** (Proposition 4.4):
   $$Q_V(s \delta_0) - s\, Q_V(\delta_0) \;\ge\; 2\big(w_V(s \delta_0) - s\, w_V(\delta_0)\big) \qquad (s = \delta_1 / \delta_0 \ge 1).$$
   In their Lemma 3.3, Hu and Jing bounded each distinct-center pair overlap $q_\delta(u, v)$ by $4\delta^2 - \frac{4\delta}{H(u,v)} \le q_\delta(u, v) \le 4\delta^2$ ($H(u,v) = \max(u,v)/\gcd(u,v)$), leaving an $O(\delta/H)$ linear error per pair.
   - Using a **5-line exact ramp decomposition** $F(x) = (b - x)_+ - (a - x)_+$ (Theorem 2), we obtain the exact closed-form identity
     $$q_\delta(u, v) \;=\; 4\delta^2 - \frac{2\delta}{H} + \frac{\theta_b(1 - \theta_b) - \theta_a(1 - \theta_a)}{H L}, \qquad H = \frac{\max(u,v)}{\gcd(u,v)},\;\; L = \frac{\min(u,v)}{\gcd(u,v)},$$
     with $\theta_b = \{\delta(H + L)\}$, $\theta_a = \{\delta(H - L)\}$ (which recovers Perarnau–Serra `arXiv:1407.3381v3` Proposition 7 upon restoring the common-center term $F(0) = \frac{2\delta}{H}$).
   - **Exact Linear Cancellation (Theorem 3):** Substituting Theorem 2 into Hu–Jing Proposition 4.4 **cancels the entire linear $-\frac{2\delta}{H(u,v)}$ term identically to zero** in $Q_V(s\delta_0) - s\, Q_V(\delta_0)$! What remains is solely the quadratically smaller bilinear error $\min\!\left(\frac{1}{4 H L},\, \frac{2\delta}{H}\right)$, plus exact vanishing $q_\delta(u, v) = 0$ whenever $H + L \le \frac{1}{\delta}$.
   - **Optimizing $s$ pushes the Type-II spillover ceiling from $\frac{1 + c}{2n}$ all the way to $\frac{1}{\sqrt{2}\, n} \approx \frac{0.7071}{n}$** (41.4% above $\frac{1}{2n}$):
     - **Every set $V$ of $n$ distinct primes** (even the first $n$ primes $\{p_1, \dots, p_n\}$, which are neither lacunary nor dissociated!) satisfies $\mathrm{ML}(V) \ge \frac{1}{\sqrt{2}\, n} - O\!\left(\frac{1}{n}\sqrt{\frac{\ln\ln n}{\ln n}}\right)$, with pure-integer certified bounds already beating $\frac{1}{2n}$ at $n = 100$ ($\ge 0.5064/n$), $n = 200$ ($\ge 0.5162/n$), and $n = 300$ ($\ge 0.5212/n$), and prime squares $\{p_1^2, \dots, p_n^2\}$ beating $\frac{1}{2n}$ already at $n = 10$ ($\ge 0.5329/n$) and reaching $\ge 0.6290/n$ at $n = 100$.
     - For **general $V$** and every $\alpha \in [1, \sqrt{2})$, $\mathrm{ML}(V) \le \frac{\alpha}{2n}$ forces a quantitative lower bound on the **bilinear** reduced-product spillover tail (not merely $H(u, v) \le C n$).

---

## 2. Part I — Theorem 1: Universal Hermite–Block-KZ Finite-Checking Bound ($N \ge 14$)

### Setup and Recall

Let $N \ge 4$, $n = N - 1$, and assume $\mathrm{LRC}(m)$ holds for all $2 \le m \le N - 1$. Let $v = (v_1, \dots, v_n) \in \mathbb{Z}_{>0}^n$ be a primitive speed tuple ($\gcd(v_1, \dots, v_n) = 1$) with $\mathrm{ML}(v) \le \frac{1}{N}$. Following Allikvere (`arXiv:2609.02604v2`, Sections 3.4–3.5), in the ellipsoidal metric $\|\cdot\|_{E_v}$ on $v^\perp \cong \mathbb{R}^{n - 1}$, let $b_1, \dots, b_{n - 1}$ be a **Korkine–Zolotarev (KZ)-reduced basis** of the projected lattice $\tilde{\Lambda} = D \pi_{v^\perp}(\mathbb{Z}^n)$ with Gram–Schmidt orthogonalization $b_1^*, \dots, b_{n - 1}^*$ and squared lengths $d_i := \|b_i^*\|_{E_v}^2 > 0$. Then:

1. **Determinant–product identity (Allikvere Section 3.5):**
   $$(v_1 \cdots v_n)^{1/n} \;=\; \frac{R_n(\mathbf{x})}{n \cdot \left(\prod_{k=1}^{n - 1} d_k\right)^{1/2}},$$
   where $\mathbf{x} \in \Delta_n$ and our PR #18 Theorem 1 proves $R_n(\mathbf{x}) < \frac{1}{2}$ uniformly for every $n \ge 14$.
2. **Coalescing prefix lower bounds (Allikvere Section 3.4):** For every $r \in \{1, \dots, n - 1\}$,
   $$\sum_{i=1}^r d_i \;\ge\; B_r \;:=\; \left(\frac{2 r}{N(N - r)}\right)^2.$$
3. **Full Hermite–KZ block inequalities:** For every $1 \le i \le r \le n - 1$, let $\pi_i$ denote orthogonal projection onto $\operatorname{span}(b_1, \dots, b_{i-1})^\perp$. By definition of KZ-reduction, $b_i^*$ is a shortest nonzero vector of $\pi_i(\tilde{\Lambda})$. Since $\pi_i(\operatorname{span}_{\mathbb{Z}}(b_i, \dots, b_r))$ is a sublattice of $\pi_i(\tilde{\Lambda})$ of rank $L = r - i + 1$ and covolume $\left(\prod_{k=i}^r d_k\right)^{1/2}$, Hermite's theorem yields
   $$d_i \;=\; \|b_i^*\|_{E_v}^2 \;\le\; \gamma_{r - i + 1} \left(\prod_{k=i}^r d_k\right)^{\frac{1}{r - i + 1}} \qquad (\forall\, 1 \le i \le r \le n - 1),$$
   where $\gamma_L$ denotes Hermite's constant in dimension $L$. We use exact classical values for $1 \le L \le 8$:
   $$\gamma_1 = 1,\;\; \gamma_2 = \frac{2}{\sqrt{3}},\;\; \gamma_3 = 2^{1/3},\;\; \gamma_4 = \sqrt{2},\;\; \gamma_5 = 8^{1/5},\;\; \gamma_6 = \left(\frac{64}{3}\right)^{1/6},\;\; \gamma_7 = 64^{1/7},\;\; \gamma_8 = 2,$$
   and Blichfeldt's classical bound (1929) for all $L \ge 9$:
   $$\gamma_L \;\le\; \bar{\gamma}_L \;:=\; \frac{2}{\pi} \Gamma\!\left(2 + \frac{L}{2}\right)^{2/L}.$$

### Statement (Theorem 1 — Universal Hermite–Block-KZ Recursion)

Fix any $N \ge 4$ ($n = N - 1$) and any upper bounds $\bar{\gamma}_L \ge \gamma_L$ ($1 \le L \le n - 1$). Define the positive sequence $F_0, F_1, \dots, F_{n - 1}$ recursively by $F_0 := 1$, and for each $r = 1, 2, \dots, n - 1$, let $F_r > 0$ be the unique positive root of the strictly increasing continuous function
$$\Psi_r(X) \;:=\; \sum_{i=1}^r \bar{\gamma}_{r - i + 1} \left(\frac{X}{F_{i - 1}}\right)^{\frac{1}{r - i + 1}} \;=\; B_r.$$
Then for **every** positive sequence $d_1, \dots, d_{n - 1} > 0$ satisfying (2) and (3):
$$\prod_{k=1}^r d_k \;\ge\; F_r \qquad \text{for every } r = 1, 2, \dots, n - 1.$$
Consequently, assuming $\mathrm{LRC}(m)$ for all $2 \le m \le N - 1$, every primitive counterexample or tight clock $v = (v_1, \dots, v_n)$ at $N = n + 1 \ge 15$ satisfies (using $R_n < \frac{1}{2}$ from PR #18 Theorem 1):
$$(v_1 \cdots v_n)^{1/n} \;<\; \frac{1}{2 n}\, F_{n - 1}^{-1/2},$$
with no pairwise ratio hypothesis ($\min c_{i+1}/c_i > 4/3$) required at any $N$.

### Proof

Proceed by strong induction on $r \in \{0, 1, \dots, n - 1\}$ with $P_r := \prod_{k=1}^r d_k$ ($P_0 := 1$). The base case $r = 0$ is trivial ($P_0 = 1 = F_0$). For $r \ge 1$, assume $P_m \ge F_m$ for all $0 \le m \le r - 1$. Combining (2), (3), and the inductive hypothesis $P_{i - 1} \ge F_{i - 1}$ (which increases each summand since $P_{i - 1}$ sits in the denominator with positive exponent $\frac{1}{r - i + 1}$):
$$B_r \;\le\; \sum_{i=1}^r d_i \;\le\; \sum_{i=1}^r \bar{\gamma}_{r - i + 1} \left(\frac{P_r}{P_{i - 1}}\right)^{\frac{1}{r - i + 1}} \;\le\; \sum_{i=1}^r \bar{\gamma}_{r - i + 1} \left(\frac{P_r}{F_{i - 1}}\right)^{\frac{1}{r - i + 1}} \;=\; \Psi_r(P_r).$$
Since $\Psi_r(X)$ is continuous and strictly increasing on $(0, \infty)$ with $\lim_{X \to 0^+} \Psi_r(X) = 0$ and $\lim_{X \to \infty} \Psi_r(X) = \infty$, the equation $\Psi_r(F_r) = B_r$ has a unique solution $F_r > 0$, and $\Psi_r(P_r) \ge B_r = \Psi_r(F_r)$ implies $P_r \ge F_r$. Setting $r = n - 1$ and substituting into the determinant–product identity (1) completes the proof. $\square$

### Corollary 1.1 — Pure-Integer Certified Bounds Closing the $N = 27 \dots 132$ Gap

Pure-integer outward-rounded certification (`check_block_kz_and_bernoulli_spillover.py`, scale $10^{20}$, certifying $\Psi_r(\hat{F}_r) \le B_r \implies F_r \ge \hat{F}_r$ at every step $r$ so rounding error only loosens the final bound) establishes the following bounds on $\frac{1}{n}\ln(v_1 \cdots v_n)$ (comparing against Allikvere Remark 3.9 divided by $n$ via AM–GM, $\ln\frac{N!(N-1)!}{n \cdot 2^{N-1}}$, and PR #17 Gaussian–Banaszczyk $\ln\frac{B_{\mathrm{GB}}(N)}{\sqrt{n}}$):

| $N$ | $n$ | Theorem 1 (`BlockKZ`) $\frac{1}{n}\ln(v_1 \cdots v_n)$ UB | PR #17 (`GB`) UB | Allikvere Rem. 3.9 $/ n$ UB | Product factor saved over Rem. 3.9 $/ n$ |
| ---: | ---: | ---: | ---: | ---: | :---: |
| $27$ | $26$ | **$88.09$** | $119.27$ | $104.54$ | $> 10^{185}$ |
| $30$ | $29$ | **$103.40$** | $138.00$ | $122.45$ | $> 10^{239}$ |
| $40$ | $39$ | **$158.23$** | $203.74$ | $186.26$ | $> 10^{474}$ |
| $50$ | $49$ | **$217.71$** | $273.56$ | $255.19$ | $> 10^{797}$ |
| $75$ | $74$ | **$381.49$** | $460.96$ | $443.87$ | $> 10^{2004}$ |
| $100$ | $99$ | **$561.27$** | $661.91$ | $649.66$ | $> 10^{3800}$ |
| $150$ | $149$ | **$954.46$** | $1091.52$ | $1096.75$ | $> 10^{9200}$ |

*(Combined three-regime global finite-checking envelope: PR #18 + Allikvere Theorem 3.8 for $14 \le N \le 26$; Theorem 1 `BlockKZ` for $27 \le N \le 1200+$; PR #17 `Gaussian–Banaszczyk` $N^{\frac{3}{2} N + o(N \log N)}$ asymptotically as $N \to \infty$, since `BlockKZ` has asymptotic exponent $2.0$ while `GB` has exponent $1.5$.)*

---

## 3. Part II — Theorems 2–3: Exact Bernoulli–Ramp Identity & Linear Cancellation in Hu–Jing Spillover

### Notation (Following Hu & Jing `arXiv:2610.23790v1`)

For $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ ($n \ge 2$) and $0 < \delta < 1/2$, write $B(v; \delta) = \bigcup_{0 \le j < v} I_{v, j}(\delta)$ with $I_{v, j}(\delta) = \{t \in \mathbb{T} : \|t - j/v\| \le \delta/v\}$, $N_\delta(t) = \sum_{v \in V} \mathbf{1}_{B(v; \delta)}(t)$, $w_V(\delta) = \int_{\mathbb{T}} (N_\delta - 1)_+\, d\mu$, and for distinct $u, v \in V$:
$$q_\delta(u, v) \;:=\; \sum_{\substack{0 \le a < u,\; 0 \le b < v \\ a/u \ne b/v}} \mu\!\big(I_{u, a}(\delta) \cap I_{v, b}(\delta)\big), \qquad Q_V(\delta) \;:=\; \sum_{\substack{u, v \in V \\ u \ne v}} q_\delta(u, v).$$
Write $g = \gcd(u, v)$, $L = L(u, v) := \min(u, v)/g$, and $H = H(u, v) := \max(u, v)/g$ (so $1 \le L < H$ and $\gcd(L, H) = 1$).

### Theorem 2 — Exact Bernoulli–Ramp Identity for Distinct-Center Pair Overlaps

For **every** pair of distinct positive integers $u \ne v$ and **every** $\delta \in (0, 1/2)$, set $\theta_b := \{\delta(H + L)\} \in [0, 1)$ and $\theta_a := \{\delta(H - L)\} \in [0, 1)$. Then:
1. **(Exact closed-form identity):**
   $$q_\delta(u, v) \;=\; 4\delta^2 - \frac{2\delta}{H} + \frac{\theta_b(1 - \theta_b) - \theta_a(1 - \theta_a)}{H L} \;=\; 4\delta^2 - \frac{2\delta}{H} + \frac{B_2(\theta_a) - B_2(\theta_b)}{H L},$$
   where $B_2(x) = x^2 - x + \frac{1}{6}$ is the second Bernoulli polynomial.
2. **(Sharp bilinear error & exact vanishing):** Writing $E_{u, v}(\delta) := q_\delta(u, v) - \left(4\delta^2 - \frac{2\delta}{H}\right)$, we have
   $$\big|E_{u, v}(\delta)\big| \;\le\; \min\!\left(\frac{1}{4 H L},\;\; \frac{2\delta}{H}\right) \qquad (\forall\, \delta \in (0, 1/2)),$$
   and moreover $q_\delta(u, v) = 0$ whenever $\delta \le \frac{1}{H + L}$.

### Proof

By measure-preserving pullback $t \mapsto g t$ on $\mathbb{T}$ (Hu–Jing Lemma 3.3), $q_\delta(u, v) = q_\delta(L, H)$, where $\gcd(L, H) = 1$ and $1 \le L < H$. Putting $\Delta := \frac{1}{L H}$, $a := \delta(\frac{1}{L} - \frac{1}{H}) = \delta(H - L)\Delta$, and $b := \delta(\frac{1}{L} + \frac{1}{H}) = \delta(H + L)\Delta$, the overlap length $F(x) := \mu([-\frac{\delta}{L}, \frac{\delta}{L}] \cap [x - \frac{\delta}{H}, x + \frac{\delta}{H}])$ on $x \ge 0$ satisfies the exact ramp identity
$$F(x) \;=\; (b - x)_+ - (a - x)_+ \qquad (\forall\, x \ge 0),$$
and $q_\delta(L, H) = 2\sum_{j \ge 1} F(j\Delta)$ with $F(0) = b - a = \frac{2\delta}{H}$.

For any single ramp $R_c(x) := (c - x)_+$ with $c = (m + \theta)\Delta$ ($m = \lfloor c/\Delta \rfloor \in \mathbb{Z}_{\ge 0}$, $\theta = \{c/\Delta\} \in [0, 1)$), a direct arithmetic-progression sum gives the exact trapezoidal quadrature formula
$$\Delta\left(\frac{1}{2} R_c(0) + \sum_{j = 1}^m R_c(j\Delta)\right) - \int_0^\infty R_c(x)\, dx \;=\; \Delta^2\left(\frac{m^2}{2} + m\theta + \frac{\theta}{2} - \frac{(m + \theta)^2}{2}\right) \;=\; \frac{\theta(1 - \theta)}{2}\,\Delta^2.$$
Subtracting the formula for $c = a$ ($\theta = \theta_a$) from $c = b$ ($\theta = \theta_b$), using $\int_0^\infty F(x)\, dx = \frac{b^2 - a^2}{2} = \frac{2\delta^2}{L H} = 2\delta^2\Delta$, and multiplying by $2/\Delta = 2 H L$ yields
$$F(0) + 2\sum_{j \ge 1} F(j\Delta) - 4\delta^2 \;=\; \frac{\theta_b(1 - \theta_b) - \theta_a(1 - \theta_a)}{H L}.$$
Subtracting $F(0) = \frac{2\delta}{H}$ proves (1) (and adding $F(0)$ back recovers Perarnau–Serra `arXiv:1407.3381v3` Proposition 7). For (2): since $\theta(1 - \theta) \in [0, \frac{1}{4}]$ on $[0, 1)$, we get $|E_{u, v}(\delta)| \le \frac{1}{4 H L}$; the second bound $|E_{u, v}(\delta)| \le \frac{2\delta}{H}$ is equivalent to Hu–Jing Lemma 3.3 ($4\delta^2 - \frac{4\delta}{H} \le q_\delta(u, v) \le 4\delta^2$); and if $\delta \le \frac{1}{H + L}$, then $b \le \Delta$, so $F(j\Delta) = 0$ for every $j \ge 1$, giving $q_\delta(u, v) = 0$. $\square$

---

### Theorem 3 — Exact Linear-Term Cancellation & $\frac{1}{\sqrt{2}\, n}$ Bilinear Spillover Bound

Let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ ($n \ge 3$), $\alpha \in (0, \sqrt{2})$, $\delta_0 := \frac{\alpha}{2 n}$, and $s \in (1, \frac{n}{\alpha})$ (so $s \delta_0 < \frac{1}{2}$). For each ordered pair $u \ne v$ in $V$ (with $L = L(u, v), H = H(u, v)$), define the 3-case bilinear spillover bound
$$\Psi_{u, v}(\delta_0, s) \;:=\; \begin{cases} 0 & \text{if } H + L \le \frac{1}{s \delta_0}, \\[4pt] \min\!\left(4 s^2 \delta_0^2,\; \max\!\left(0,\; 4 s^2 \delta_0^2 - \frac{2 s \delta_0}{H} + \min\!\left(\frac{1}{4 H L},\, \frac{2 s \delta_0}{H}\right)\right)\right) & \text{if } \frac{1}{s \delta_0} < H + L \le \frac{1}{\delta_0}, \\[6pt] 4(s^2 - s)\delta_0^2 + \min\!\left(\frac{1}{4 H L},\, \frac{2 s \delta_0}{H}\right) + s \min\!\left(\frac{1}{4 H L},\, \frac{2 \delta_0}{H}\right) & \text{if } H + L > \frac{1}{\delta_0}. \end{cases}$$
Then:
1. **(Exact 3-case spillover refutation):** If there exists $s \in (1, \frac{n}{\alpha})$ such that
   $$\sum_{\substack{u, v \in V \\ u \ne v}} \Psi_{u, v}(\delta_0, s) \;<\; 2(s - 1),$$
   then $\mathrm{ML}(V) > \frac{\alpha}{2 n}$.
2. **(Closed-form global bilinear bound):** In particular, writing $E_V(\delta) := \sum_{u \ne v} \min\!\left(\frac{1}{4 H(u,v) L(u,v)},\, \frac{2\delta}{H(u,v)}\right)$ (which satisfies $E_V(\delta) \le \frac{1}{4}\mathcal{E}(V)$ where $\mathcal{E}(V) := \sum_{u \ne v} \frac{\gcd(u,v)^2}{u v}$), whenever $\mathrm{ML}(V) \le \frac{\alpha}{2 n}$ we must have, for **every** $s \in (1, \frac{n}{\alpha})$,
   $$2(s - 1) \;\le\; \alpha^2\left(1 - \frac{1}{n}\right) s(s - 1) \;+\; E_V(s \delta_0) \;+\; s\, E_V(\delta_0).$$

### Proof

Assume for contradiction that $\mathrm{ML}(V) \le \delta_0 = \frac{\alpha}{2 n}$, so $\bigcup_{v \in V} B(v; \delta_0) = \mathbb{T}$. By Hu–Jing (`arXiv:2610.23790v1`, Proposition 4.4), for every $s \in (1, \frac{n}{\alpha})$,
$$2(s - 1) \;\le\; Q_V(s \delta_0) - s\, Q_V(\delta_0) \;=\; \sum_{u \ne v} \big(q_{s\delta_0}(u, v) - s\, q_{\delta_0}(u, v)\big).$$
We bound each summand $q_{s\delta_0}(u, v) - s\, q_{\delta_0}(u, v)$ by Theorem 2:
- **Case 1 ($H + L \le \frac{1}{s\delta_0}$):** Both $s\delta_0 \le \frac{1}{H+L}$ and $\delta_0 \le \frac{1}{H+L}$, so $q_{s\delta_0}(u, v) = q_{\delta_0}(u, v) = 0 = \Psi_{u, v}(\delta_0, s)$.
- **Case 2 ($\frac{1}{s\delta_0} < H + L \le \frac{1}{\delta_0}$):** Here $q_{\delta_0}(u, v) = 0$, while $q_{s\delta_0}(u, v) \le 4 s^2 \delta_0^2$ and $q_{s\delta_0}(u, v) = 4 s^2 \delta_0^2 - \frac{2 s \delta_0}{H} + E_{u, v}(s\delta_0) \le \Psi_{u, v}(\delta_0, s)$.
- **Case 3 ($H + L > \frac{1}{\delta_0}$):** By Theorem 2(1), the linear $-\frac{2 s \delta_0}{H}$ terms **cancel identically**:
  $$q_{s\delta_0}(u, v) - s\, q_{\delta_0}(u, v) \;=\; 4(s^2 - s)\delta_0^2 + E_{u, v}(s\delta_0) - s\, E_{u, v}(\delta_0) \;\le\; \Psi_{u, v}(\delta_0, s).$$
Summing over all ordered pairs $u \ne v$ yields (1). Applying the Case 3 cancellation bound globally across all $n(n - 1)$ ordered pairs (valid unconditionally by Theorem 2(1)–(2)) yields (2). $\square$

---

### Corollaries 3.1–3.3

#### Corollary 3.1 (Explicit Closed-Form Bound via $\mathcal{E}(V)$ and $\mathcal{G}(V)$)
For every $n \ge 3$ and every $V$ of size $n$ (setting $a := \sqrt{1 - 1/n}$):
1. **(Pure Hu–Jing GCD-energy form, optimizing $s = \frac{\sqrt{2}}{a\alpha}$):** With $\mathcal{G}(V) := \frac{1}{n}\sum_{u \ne v} \frac{\gcd(u,v)}{\max(u,v)}$,
   $$\mathrm{ML}(V) \;\ge\; \frac{1}{n\left(a\sqrt{2} + \mathcal{G}(V) + \sqrt{2 a\sqrt{2}\,\mathcal{G}(V) + \mathcal{G}(V)^2}\right)}.$$
2. **(Bilinear energy form, optimizing $s$ in Theorem 3(2) with $E_V(\delta) \le \frac{1}{4}\mathcal{E}(V)$):** For every $s \in (1, \frac{n}{\alpha})$, $\mathrm{ML}(V) \le \frac{\alpha}{2n}$ requires $\alpha^2 a^2 s + \frac{s+1}{4(s-1)}\mathcal{E}(V) \ge 2$. In particular, whenever $\mathcal{E}(V) < \frac{4}{3}$, taking $s = 1 + \sqrt{\frac{\mathcal{E}(V)}{2 a^2 \alpha^2}}$ shows that $\mathcal{E}(V) \to 0 \implies \mathrm{ML}(V) \ge \frac{1 - o(1)}{\sqrt{2}\, n}$.

#### Corollary 3.2 (Uniform $\frac{1}{\sqrt{2}\, n}$ Lower Bound for **All** Sets of $n$ Distinct Primes)
For **every** set $V = \{q_1 < q_2 < \dots < q_n\}$ of $n \ge 3$ distinct primes (not necessarily lacunary and not necessarily dissociated — in particular, the first $n$ primes $\{p_1, \dots, p_n\}$!),
$$\mathrm{ML}(V) \;\ge\; \frac{1}{\sqrt{2}\, n} - O\!\left(\frac{1}{n}\sqrt{\frac{\ln\ln n}{\ln n}}\right) \;\approx\; \frac{0.7071}{n}.$$
**Proof.** Since $q_i \ge p_i$ (the $i$-th prime) and $\gcd(q_i, q_j) = 1$ for $i \ne j$, monotonicity of $(x, y) \mapsto \min(\frac{1}{4 x y}, \frac{2\delta}{y})$ gives $E_V(\delta) \le 2 \sum_{1 \le i < j \le n} \min(\frac{1}{4 p_i p_j}, \frac{2\delta}{p_j})$. For $\delta = c/n$ ($c = \Theta(1)$), set $T := \frac{1}{8\delta} = \frac{n}{8c}$:
- For $p_i \le T$: $\sum_{p_i \le T,\; i < j \le n} \frac{2\delta}{p_j} \le 2\delta\,\pi(T)\sum_{j=1}^n \frac{1}{p_j} \ll \frac{c}{n}\cdot \frac{n}{c\ln n}\cdot \ln\ln n = O(\frac{\ln\ln n}{\ln n})$ by Chebyshev and Mertens.
- For $p_i > T$: $\sum_{T < p_i < p_j \le p_n} \frac{1}{4 p_i p_j} \le \frac{1}{8}\left(\sum_{T < p \le p_n} \frac{1}{p}\right)^2 = O\!\left(\left(\frac{\ln\ln n}{\ln n}\right)^2\right)$ by Mertens (since $p_n \sim n \ln n$ gives $\ln\frac{\ln p_n}{\ln T} = O(\frac{\ln\ln n}{\ln n})$).

Thus $E_V(\delta_0) + E_V(s\delta_0) = O(\frac{\ln\ln n}{\ln n})$. Substituting $s = 1 + \sqrt{\frac{\ln\ln n}{\ln n}}$ into Theorem 3(2) yields $\alpha^2 \ge 2 - O\!\left(\sqrt{\frac{\ln\ln n}{\ln n}}\right)$, hence $\mathrm{ML}(V) \ge \frac{1}{\sqrt{2}\, n} - O\!\left(\frac{1}{n}\sqrt{\frac{\ln\ln n}{\ln n}}\right)$. $\square$

*(Pure-integer certified finite-$n$ prime lower bounds from Theorem 3(1) in [`check_block_kz_and_bernoulli_spillover.py`](check_block_kz_and_bernoulli_spillover.py): $\{p_1, \dots, p_{100}\}$ satisfies $\mathrm{ML} \ge 0.506/n$; $\{p_1, \dots, p_{200}\}$ satisfies $\mathrm{ML} \ge 0.516/n$; $\{p_1, \dots, p_{300}\}$ satisfies $\mathrm{ML} \ge 0.521/n$; and prime squares $\{p_1^2, \dots, p_n^2\}$ beat $\frac{1}{2n}$ already at $n = 10$ ($\ge 0.532/n$) and reach $\ge 0.629/n$ at $n = 100$.)*

#### Corollary 3.3 (General Bilinear Necessary Condition up to $\frac{1}{\sqrt{2}\, n}$)
For **every** $n \ge 3$, **every** set $V$ of $n$ distinct positive integers, and **every** $\alpha \in [1, \sqrt{2})$: if $\mathrm{ML}(V) \le \frac{\alpha}{2 n}$, then for every $s \in (1, \frac{n}{\alpha})$,
$$E_V\!\left(\frac{s\alpha}{2n}\right) + s\, E_V\!\left(\frac{\alpha}{2n}\right) \;\ge\; (s - 1)\left(2 - \alpha^2 s\left(1 - \frac{1}{n}\right)\right).$$
Choosing $s = \frac{1}{2}\left(1 + \frac{2}{\alpha^2(1 - 1/n)}\right) > 1$ forces $E_V(\frac{s\alpha}{2n}) + s E_V(\frac{\alpha}{2n}) \ge \frac{(2 - \alpha^2(1 - 1/n))^2}{4 \alpha^2 (1 - 1/n)} > 0$. Thus any speed set failing $\mathrm{ML}(V) > \frac{\alpha}{2n}$ for $\alpha < \sqrt{2}$ must carry a uniform positive amount of **bilinear** reduced-product energy $\min(\frac{1}{4 H L}, \frac{2\delta}{H})$ — strictly sharpening Hu–Jing's height condition $H(u, v) \le C n$ across the entire interval $[\frac{1}{2n}, \frac{1}{\sqrt{2}\, n})$.
