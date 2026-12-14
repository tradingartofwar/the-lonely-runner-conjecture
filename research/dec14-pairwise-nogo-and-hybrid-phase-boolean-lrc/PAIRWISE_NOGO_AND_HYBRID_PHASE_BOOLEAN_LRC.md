# Universal Pairwise Overlap Bound, Degree-2 Boolean Sieve No-Go Theorem, and the Unified Phase–Boolean Hybrid Operator $\mathcal{S}_{\mathrm{hyb}, +}$

- **Date:** 2026-12-14
- **Branch:** `research/dec14-pairwise-nogo-and-hybrid-phase-boolean-lrc`
- **Claim status summary:**
  - Theorems 1, 2, and 3(a) (analytic statements and proofs below): **`HYPOTHESIS`** (proof candidates awaiting independent human review).
  - Exact pure-`Fraction` and pure-integer interval certifications (Checks 1–5 in [`check_pairwise_nogo_and_hybrid_phase_boolean_lrc.py`](check_pairwise_nogo_and_hybrid_phase_boolean_lrc.py), certifying **114/114** non-tight sets and **5/5** tight sets with zero floating-point trust): **`REPRODUCED`**.
  - Literature references (Perarnau–Serra survey `arXiv:2409.20160`, Aug 2025; Rosenfeld `arXiv:2509.14111`, Sept 2025; snapshot date 2026-12-14): **`LITERATURE`**.

---

## 1. Conventions and Motivation

Let $N = n + 1$ be the total number of runners ($n = k = N - 1 \ge 1$ moving runners relative to stationary runner $0$), all starting at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$ with distinct positive integer speeds $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$. For $\delta \in (0, 1/2)$, define $X_{v_j}(x) := \mathbf{1}_{\{\|v_j x\| < \delta\}}$, $N_\delta(x) := \sum_{j=1}^n X_{v_j}(x)$, $g(\delta) := \mu(\{x \in \mathbb{T} : N_\delta(x) = 0\})$, and $\mathrm{ML}(V) := \max_{x \in \mathbb{T}} \min_{v \in V} \|vx\|$. The full Lonely Runner Conjecture (LRC) asserts $\mathrm{ML}(V) \ge \delta_0 := \frac{1}{n + 1}$.

This note accomplishes two complementary objectives:
1. **Completing the Twin No-Go Boundary (Theorem 1):** In PR #34 we proved that no single-frequency linear Toeplitz tilt $T_{\{0, k\}}$ can ever certify full LRC for any $n \ge 3$. Here we prove the exact **Boolean counterpart**: for every $n \ge 4$, every distinct speed pair satisfies $\mathbb{E}[X_u X_v] \le \frac{1}{n + 1}$, which proves in three lines that **no** degree-2 Boolean sieve with non-negative pair weights $b_{ij} \ge 0$ (including every Hunter–Worsley spanning-tree or fractional-forest Bonferroni bound) can ever certify full LRC for any $n \ge 4$ (sharp at $n = 3$, where $V = \{1, 5, 25\}$ achieves $+\frac{1}{10} > 0$). Together, these two theorems prove mathematically why **both** multi-mode phase interference and degree-$\ge 3$ Boolean coupling are strictly necessary.
2. **Grand Unification of PR #35 and PR #36 (Theorems 2–3):** We unify PR #35's phase-resolved Fourier operator $\mathcal{S}_{+, 1}$ and PR #36's $\pi$-free Boolean–Hankel sieve $\mathcal{M}_5$ into a single **Unified Phase–Boolean Hybrid Operator** $\mathcal{S}_{\mathrm{hyb}, +}(V; \delta)$. It simultaneously inherits:
   - the **non-decaying $\frac{1}{9}$ dissociated floor** for all $n \ge 3$ (curing PR #35's $O(1/\sqrt{n})$ decay);
   - the **zero critical threshold gap** ($\varepsilon_{\mathrm{crit}} = 0$) near $\mathbf{A}_2$-exact tight families (curing PR #35's $\varepsilon_{\mathrm{crit}} > 0$);
   - **phase resolution on razor-thin near-tight sets** (`Almost-Wills [1..19, 21]`, `[1..29, 31]`, curing PR #36's $n = 20$ failure of $\mathcal{M}_5$);
   - and **strict positive cross-coupling synergy** beating PR #35 on **16/16** tested non-tight benchmarks (up to `+0.1142` gain on `Rand 15 in [1..45]`).

---

## 2. Theorem 1 (`HYPOTHESIS`): Universal Pairwise Overlap Bound and Degree-2 Non-Negative Boolean Sieve No-Go Theorem

Let $B_2(t) := t^2 - t + \frac{1}{6}$ on $[0, 1]$. For any two distinct positive integers $u < v$ with $g := \gcd(u, v)$, $a := u / g < b := v / g$ ($\gcd(a, b) = 1$, $b \ge 2$), and any $\delta \in (0, 1/2)$, the exact pairwise overlap is given by the $\pi$-free Bernoulli identity
$$\mathbb{E}\big[X_u X_v\big] = \mathbb{E}\big[X_a X_b\big] = 4\delta^2 + \frac{B_2\big(\{(b - a)\delta\}\big) - B_2\big(\{(b + a)\delta\}\big)}{a b}.$$

### Statement

1. **(Universal Pairwise Overlap Bound — All $n \ge 4$.)** Let $\delta_0 = \frac{1}{n + 1}$. For **every** $n \ge 4$ ($\delta_0 \le \frac{1}{5}$) and **every** pair of distinct positive integers $u < v$,
   $$\mathbb{E}\big[X_u X_v\big] \;\le\; \frac{1}{n + 1}.$$
   Equality holds for $n \ge 5$ if and only if $v = 2u$ (i.e., $(a, b) = (1, 2)$), and at $n = 4$ ($\delta_0 = \frac{1}{5}$) if and only if $(a, b) \in \{(1, 2), (1, 6)\}$. The threshold $n \ge 4$ is sharp: at $n = 2$, $\mathbb{E}[X_1 X_4] = \frac{1}{2} > \frac{1}{3}$; at $n = 3$, $\mathbb{E}[X_1 X_5] = \frac{3}{10} > \frac{1}{4}$.

2. **(Universal Degree-2 Non-Negative Boolean Sieve No-Go Theorem — All $n \ge 4$, Sharp at $n = 3$.)** Let $n \ge 4$ and let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ be **arbitrary**. Suppose
   $$f(X_1, \dots, X_n) := 1 + \sum_{i = 1}^{n} a_i X_i + \sum_{1 \le i < j \le n} b_{ij} X_i X_j \qquad (a_i \in \mathbb{R},\; b_{ij} \ge 0)$$
   is **any** degree-2 Boolean sieve with non-negative pair weights satisfying $f(\vec{x}) \le \mathbf{1}_{\{\vec{x} = \vec{0}\}}$ for all $\vec{x} \in \{0, 1\}^n$ (in particular, any Hunter–Worsley spanning-tree or fractional-forest Bonferroni bound). Then at $\delta_0 = \frac{1}{n + 1}$,
   $$\mathbb{E}\big[f(X_{v_1}, \dots, X_{v_n})\big] \;\le\; 0.$$
   Thus no non-negative degree-2 Boolean sieve can ever certify strict full LRC for any $n \ge 4$. Sharpness at $n = 3$: on $V = \{1, 5, 25\}$ at $\delta_0 = \frac{1}{4}$, the spanning tree $T = \{(1, 5), (5, 25)\}$ yields $1 - 6(\frac{1}{4}) + 2(\frac{3}{10}) = +\frac{1}{10} > 0$.

### Proof

**(1)** Let $a < b$ be coprime ($a \ge 1, b \ge 2$) and $\delta = \frac{1}{n + 1} \le \frac{1}{5}$.
- *Case 1: $(a + b)\delta \le 1$.* Then $(b - a)\delta$ and $(b + a)\delta$ both lie in $[0, 1]$, so $B_2((b-a)\delta) - B_2((b+a)\delta) = \big((b-a)^2 - (b+a)^2\big)\delta^2 + 2a\delta = 2 a \delta - 4 a b \delta^2$, giving
  $$\mathbb{E}[X_a X_b] = 4\delta^2 + \frac{2 a \delta - 4 a b \delta^2}{a b} = \frac{2\delta}{b} \;\le\; \delta,$$
  with equality if and only if $b = 2$ (hence $(a, b) = (1, 2)$).
- *Case 2: $(a + b)\delta > 1$ (so $a + b \ge n + 2$).* Since $B_2(t) = (t - \frac{1}{2})^2 - \frac{1}{12} \in [-\frac{1}{12}, \frac{1}{6}]$, we have $B_2(s) - B_2(t) \le \frac{1}{4}$ for all $s, t \in [0, 1]$, whence $\mathbb{E}[X_a X_b] \le 4\delta^2 + \frac{1}{4ab}$.
  - If $a = 1$: then $b \ge n + 1 = \frac{1}{\delta}$.
    - For $n \ge 5$ ($\delta \le \frac{1}{6}$): $\mathbb{E}[X_1 X_b] \le 4\delta^2 + \frac{\delta}{4} = \delta(4\delta + \frac{1}{4}) \le \frac{11}{12}\delta < \delta$.
    - For $n = 4$ ($\delta = \frac{1}{5}$): $b \ge 5$. At $b = 5$, $\{(b-1)\delta\} = \frac{4}{5}$ and $\{(b+1)\delta\} = \frac{1}{5}$ give $B_2(4/5) = B_2(1/5)$, so $\mathbb{E}[X_1 X_5] = \frac{4}{25} < \frac{1}{5}$. At $b = 6$, $B_2(0) - B_2(2/5) = \frac{6}{25}$ gives $\mathbb{E}[X_1 X_6] = \frac{4}{25} + \frac{1}{25} = \frac{1}{5} = \delta$. For $b \ge 7$, $\mathbb{E}[X_1 X_b] \le \frac{4}{25} + \frac{1}{28} = \frac{137}{700} < \frac{1}{5}$.
  - If $a \ge 2$: since $2 \le a < b$ and $a + b \ge n + 2$, we have $b \ge \lceil (n + 3)/2 \rceil$, so $ab \ge 2b \ge n + 3 > \frac{1}{\delta}$. For $n \ge 5$, $\mathbb{E}[X_a X_b] < 4\delta^2 + \frac{\delta}{4} < \delta$; for $n = 4$, $a + b \ge 6$ with $2 \le a < b$ forces $ab \ge 2 \cdot 4 = 8$, giving $\mathbb{E}[X_a X_b] \le \frac{4}{25} + \frac{1}{32} = \frac{153}{800} < \frac{1}{5}$.

**(2)** Evaluating $f(\vec{x}) \le \mathbf{1}_{\{\vec{x} = \vec{0}\}}$ at each basis vector $\vec{x} = e_i$ gives $1 + a_i \le 0$, i.e., $a_i \le -1$. Evaluating at the all-ones vector $\vec{x} = \mathbf{1}$ gives $1 + \sum_{i=1}^n a_i + \sum_{i < j} b_{ij} \le 0$, so $\sum_{i < j} b_{ij} \le -\sum_{i=1}^n a_i - 1$. Using $\mathbb{E}[X_{v_i}] = 2\delta_0$, $b_{ij} \ge 0$, and Part (1) ($\mathbb{E}[X_{v_i} X_{v_j}] \le \delta_0$ for all $n \ge 4$),
$$\mathbb{E}[f] = 1 + 2\delta_0 \sum_{i=1}^n a_i + \sum_{i < j} b_{ij}\,\mathbb{E}[X_{v_i} X_{v_j}] \;\le\; 1 + 2\delta_0 \sum_{i=1}^n a_i + \delta_0\!\left(-\sum_{i=1}^n a_i - 1\right) = 1 - \delta_0 + \delta_0 \sum_{i=1}^n a_i \;\le\; 1 - (n + 1)\delta_0 = 0. \quad \square$$

---

## 3. Theorem 2 (`HYPOTHESIS`): The Unified Phase–Boolean Hybrid Operator $\mathcal{S}_{\mathrm{hyb}, +}(V; \delta)$

Let $\mathcal{B}_+ := \{1\} \cup \{\sqrt{2}\cos(2\pi v_j x)\}_{j=1}^n$ be the $(n + 1)$-dimensional orthonormal even cosine basis on $\mathcal{K}_V = \{0\} \cup (\pm V)$, and define the $(3n + 1)$-dimensional even companion space
$$\mathcal{U}_+(V; \delta) \;:=\; \mathrm{span}_{\mathbb{R}}\Big(\big\{\phi \cdot N_\delta : \phi \in \mathcal{B}_+\big\} \;\cup\; \big\{X_{v_j} : 1 \le j \le n\big\} \;\cup\; \big\{X_{v_j} N_\delta : 1 \le j \le n\big\}\Big).$$
Observe that **every** function $\eta \in \mathcal{U}_+(V; \delta)$ is real, even, and **vanishes identically on $\{N_\delta = 0\}$**. Define the exact Gram/coupling matrices
$$(A_0)_{r, s} := \int_{\mathbb{T}} (1 - N_\delta)\,\phi_r \phi_s\, dx, \qquad B_{r, c} := \int_{\mathbb{T}} (N_\delta - 1)\,\phi_r \eta_c\, dx, \qquad D_{c, d} := \int_{\mathbb{T}} (N_\delta - 1)\,\eta_c \eta_d\, dx,$$
and the **Unified Phase–Boolean Hybrid Operator** (of size $(n + 1) \times (n + 1)$):
$$\mathcal{S}_{\mathrm{hyb}, +}(V; \delta) \;:=\; A_0 \;+\; B\, D^+\, B^T.$$

### Statement

For every finite $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ and every $\delta \in (0, 1/2)$:

1. **(Variational Representation & Exact Soundness.)** For every unit $\vec{c}_0 \in \mathbb{R}^{n+1}$ with $f_0 = \sum_{r=0}^n c_{0, r} \phi_r \in \mathrm{span}(\mathcal{B}_+)$,
   $$\vec{c}_0^T\, \mathcal{S}_{\mathrm{hyb}, +}(V; \delta)\, \vec{c}_0 \;=\; \max_{\eta \in \mathcal{U}_+(V; \delta)} \int_{\mathbb{T}} (1 - N_\delta(x))\,\big(f_0(x) + \eta(x)\big)^2\, dx \;\le\; \int_{\mathbb{T}} f_0(x)^2\,\mathbf{1}_{\{N_\delta(x) = 0\}}\, dx = g_{f_0}(\delta).$$
   In particular, $\lambda_{\max}(\mathcal{S}_{\mathrm{hyb}, +}(V; \delta)) > 0$ strictly certifies $\mathrm{ML}(V) > \delta$, while every tight or counterexample set ($\mathrm{ML}(V) \le \delta$) satisfies $\mathcal{S}_{\mathrm{hyb}, +}(V; \delta) \preceq 0$.

2. **(Simultaneous Dominance Over PR #35 and PR #36.)** For every $V$ and $\delta \in (0, 1/2)$,
   $$\lambda_{\max}\big(\mathcal{S}_{\mathrm{hyb}, +}(V; \delta)\big) \;\ge\; \max\!\Big(\lambda_{\max}\big(\mathcal{S}_{+, 1}(V; \delta)\big),\;\; \mathcal{M}_5(V; \delta)\Big).$$
   Consequently, $\mathcal{S}_{\mathrm{hyb}, +}$ simultaneously inherits:
   - **(a) Non-decaying $\frac{1}{9}$ dissociated floor:** For every $n \ge 3$ and every $5$-dissociated $V$, $\lambda_{\max}(\mathcal{S}_{\mathrm{hyb}, +}(V; \delta_0)) \ge \mathcal{M}_5(V; \delta_0) > \frac{1}{9}$ (never decaying to $0$ as $n \to \infty$);
   - **(b) Zero critical threshold gap:** On any tight family at $\delta_* = \mathrm{ML}(V)$ satisfying $-\mathbf{1} \in \operatorname{col}(\mathbf{A}_2(V; \delta_*))$ and $\mathcal{F}_{\ge 2}(V; \delta_* - \varepsilon) \subseteq \mathcal{F}_{\ge 2}(V; \delta_*)$, $\lambda_{\max}(\mathcal{S}_{\mathrm{hyb}, +}(V; \delta_* - \varepsilon)) \ge g(\delta_* - \varepsilon) > 0$ for all sufficiently small $\varepsilon > 0$ (zero gap $\varepsilon_{\mathrm{crit}} = 0$, whereas PR #35's $\mathcal{S}_{+, 1}$ has $\varepsilon_{\mathrm{crit}} > 0$);
   - **(c) Phase resolution on razor-thin near-tight sets:** Inherits every strict pass of $\mathcal{S}_{+, 1}$ (including `Almost-Wills [1..19, 21]` and `[1..29, 31]`, where $\mathcal{M}_5$ alone fails).

### Proof

**(1)** On $\{N_\delta = 0\}$, every $\eta \in \mathcal{U}_+$ vanishes identically, so $(1 - N_\delta)(f_0 + \eta)^2 = f_0^2 = f_0^2 \mathbf{1}_{\{N_\delta = 0\}}$. On $\{N_\delta \ge 1\}$, $1 - N_\delta \le 0$, so $(1 - N_\delta)(f_0 + \eta)^2 \le 0$. Expanding $\int (1 - N_\delta)(f_0 + \eta)^2 = \vec{c}_0^T A_0 \vec{c}_0 - 2 \vec{c}_0^T B \vec{\eta} - \vec{\eta}^T D \vec{\eta}$, since $D$ is the Gram matrix of $\{\eta_c\}$ in $L^2(\mathbb{T}, (N_\delta - 1)_+\, dx)$ and $B^T \vec{c}_0$ is the inner product of $\{\eta_c\}$ with $f_0$ in that same Hilbert space, $B^T \vec{c}_0 \in \mathrm{range}(D)$ unconditionally; maximizing over $\vec{\eta}$ yields $\vec{c}_0^T (A_0 + B D^+ B^T) \vec{c}_0$ at $\vec{\eta} = -D^+ B^T \vec{c}_0$.

**(2)** Restricting $\eta$ to the subspace $\mathrm{span}(\mathcal{B}_+ \cdot N_\delta) \subset \mathcal{U}_+$ recovers $\vec{c}_0^T \mathcal{S}_{+, 1} \vec{c}_0$ identically, so $\mathcal{S}_{\mathrm{hyb}, +} \succeq \mathcal{S}_{+, 1}$ in the Löwner order. Restricting $f_0 = e_0 \equiv 1$ ($\|e_0\|_2 = 1$) and $\eta$ to $\mathrm{span}\{X_{v_j}, X_{v_j} N_\delta\} \subset \mathcal{U}_+$ yields $e_0^T \mathcal{S}_{\mathrm{hyb}, +} e_0 \ge \mathcal{M}_5(V; \delta)$. Properties (a), (b), and (c) then follow immediately from PR #36 Theorems 1–2 and PR #35 Theorem 1. $\square$

---

## 4. Theorem 3 (`HYPOTHESIS` / `REPRODUCED`): 100% Pure-Integer Certification & Cross-Coupling Synergy

Floating-point Jacobi is used **solely** as an untrusted heuristic proposer to produce quantized integer data $(g_0, g_1, \vec{u}, \vec{w})$ (even cosine amplitudes + integer Boolean weights). On each exact rational breakpoint interval $(x_i, x_{i+1})$ with active set $S_i$ ($|S_i| = a_i$) and $\beta_i := \sum_{j \in S_i} (u_j + w_j a_i) \in \mathbb{Z}$, the hybrid integrand decomposes cleanly into:
$$(1 - a_i)\big(f_0 + a_i f_1 + \beta_i\big)^2 = (1 - a_i)(f_0 + a_i f_1)^2 + 2(1 - a_i)\beta_i(f_0 + a_i f_1) + (1 - a_i)\beta_i^2,$$
certified in **100% outward-rounded integer intervals** (`S = 10^18`, self-certified 1-ulp Machin $\pi$, 10-step alternating Taylor bounds, exact summation-by-parts — independently cross-checked in Check 2 against direct segment-by-segment integration!).

### Exact Reproduced Results (`REPRODUCED`, 28.21s total)

1. **Zero-Gap Synergy Proof (Check 3):**
   - `Sporadic [1, 3, 4, 7]` at $\delta = \frac{1}{5} - 10^{-5}$: PR #35 $\mathcal{S}_{+, 1} = -2.76 \times 10^{-5}$ (FAIL); PR #36 $\mathcal{M}_5 = g = 3.452 \times 10^{-5}$; **$\mathcal{S}_{\mathrm{hyb}, +} \ge +4.122 \times 10^{-5}$** (strictly beating **both**!).
   - `Wills [1..6]` at $\delta = \frac{1}{7} - 10^{-5}$: PR #36 $\mathcal{M}_5 = g = 4.900 \times 10^{-5}$; **$\mathcal{S}_{\mathrm{hyb}, +} \ge +1.354 \times 10^{-4}$** ($2.76\times$ higher than $\mathcal{M}_5$!).
2. **20 Canonical + Extreme Benchmarks — 16/16 Non-Tight PASS AND 16/16 Strictly Beat PR #35 $\mathcal{S}_{+, 1}$ (Check 4):**

| Benchmark | Exact $\mathcal{S}_{\mathrm{hyb}, +}$ lower ($g_{f_0}$) | Gain over PR #35 $\mathcal{S}_{+, 1}$ | Status |
|---|---:|---:|---|
| `Wills [1..6]` (tight) | `-0.000020` (`0.0000`) | — | Tight $\le 0$ |
| `Wills [1..10]` (tight) | `-0.000072` (`0.0000`) | — | Tight $\le 0$ |
| `Sporadic [1, 3, 4, 7]` (tight) | `+0.000000` (`0.0000`) | — | Tight $\le 0$ |
| `Sporadic [1, 3, 4, 5, 9]` (tight) | `+0.000000` (`0.0000`) | — | Tight $\le 0$ |
| `Almost-Wills [1..5, 7]` | **`+0.088734`** (`0.0890`) | `+0.0015` | PASS (99.7% of $g_{f_0}$) |
| `Almost-Wills [1..9, 11]` | **`+0.079001`** (`0.0816`) | `+0.0062` | PASS |
| `Almost-Wills [1..19, 21]` ($n = 20$) | **`+0.023612`** (`0.0301`) | `+0.0052` | PASS (cures $\mathcal{M}_5$ fail!) |
| `Almost-Wills [1..29, 31]` ($n = 30$) | **`+0.004527`** (`0.0062`) | `+0.0001` | PASS |
| `Primes n=10` | **`+0.132627`** (`0.1521`) | `+0.0112` | PASS |
| `Primes n=12` | **`+0.177309`** (`0.1999`) | `+0.0096` | PASS |
| `2-rough n=10` | **`+0.489085`** (`0.5229`) | **`+0.0987`** | PASS |
| `Dense 12 in [1..35]` | **`+0.330096`** (`0.3615`) | **`+0.0594`** | PASS |
| `Rand 15 in [1..45]` | **`+0.366228`** (`0.4167`) | **`+0.1142`** | PASS |
| `Rand 20 in [1..60]` | **`+0.262180`** (`0.2990`) | `+0.0233` | PASS |
| `2 Wills progs 11\|17` | **`+0.330252`** (`0.3849`) | `+0.0286` | PASS |
| `2D GAP 17a+29b+5p` | **`+0.318191`** (`0.3609`) | **`+0.0452`** | PASS |
| `12-SymGAP+5p` | **`+0.156561`** (`0.1914`) | `+0.0221` | PASS |
| `Lacunary n=6` | **`+0.342705`** (`0.3742`) | `+0.0060` | PASS |
| `Coprime primes n=10` | **`+0.321866`** (`0.4179`) | **`+0.0504`** | PASS |
| `Perturbed [100, 300, 400, 701]` | **`+0.199380`** (`0.2012`) | `+0.0133` | PASS (99.1% of $g_{f_0}$) |

3. **Exhaustive $\binom{9}{6} = 84$ & 15 Seeded Random Sets (Check 5):**
   - `C(9,6) = 84` in `[1..9]`: **83/83** non-tight PASS (`min = +0.044071`), `1/1` tight $\le 0$ (`2.59s`).
   - 15 seeded random sets across `[1..20]`, `[1..36]`, `[1..100]`: **15/15 (100%)** pure-integer certified (`min = +0.16553`).

---

## 5. What Remains Uncertain

1. **General-Conjecture Analytic Bridge:** While $\mathcal{S}_{\mathrm{hyb}, +}$ now unifies all three major desiderata (non-decaying $\frac{1}{9}$ dissociated floor, zero gap near $\mathbf{A}_2$-exact tight sets, and phase resolution up to $n = 30$ near-tight families) and achieves `114/114` pure-integer certification with `16/16` strict synergy over PR #35, proving $\lambda_{\max}(\mathcal{S}_{\mathrm{hyb}, +}(V; \delta_0)) > 0$ analytically for every non-tight $V$ at arbitrary $n$ remains open.
2. **Signed Degree-2 Boolean Sieves:** Theorem 1(2) applies to all non-negative pair-weight degree-2 Boolean sieves ($b_{ij} \ge 0$); whether arbitrary signed $b_{ij} \in \mathbb{R}$ can ever beat $0$ on $n \ge 4$ is not ruled out by the 3-line proof above.
3. **Independent Review:** All analytic proofs in Theorems 1–3 are currently `HYPOTHESIS` and require independent human review before promotion.
