# Higher-Dimensional Torus Chambers, $\pi$-Free Fejér Pullbacks, and Chamber-Conditioned Tilted Sieves for Hybrid Lonely Runner Speed Sets

- **Date:** December 13, 2026
- **Claim status:**
  - Theorems 1–4: `HYPOTHESIS` (complete analytic proof candidates awaiting independent human review).
  - Exact rational/integer verifications in [`check_torus_chamber_and_tilted_sieve_lrc.py`](check_torus_chamber_and_tilted_sieve_lrc.py): `REPRODUCED` / `OBSERVED` (100% pure `fractions.Fraction` and integer arithmetic; zero uncertified floating-point assertions).
  - External literature references (snapshot as of December 13, 2026): `LITERATURE`.
- **Convention:** Throughout this note, $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner at speed $0$. In the repository's total-runner convention ($N$ total runners, $k = N - 1$ moving runners), $n = k = N - 1$, and the full Lonely Runner Conjecture (LRC) threshold is $\delta_0 = \frac{1}{n + 1} = \frac{1}{N}$. All runners start at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$.

---

## Motivation: Breaking Out of Uniform Averaging via Higher-Dimensional Lifting

Every uniform moment sieve on $\mathbb{T}$ (including PR #26's zero-$C_2$ sieve $Q_{m^*}$ and degree-5 Hankel witness $R_5$, PR #27's $Z_5$, and PR #29's Schur-tolerant bounds) averages over uniform Lebesgue measure $dx$ on $\mathbb{T}$. Whenever a speed set $V$ contains a **dense structured core** $V_{\mathrm{core}}$ — such as a $d$-dimensional generalized arithmetic progression (GAP) with $\Theta(n^2)$ Schur triples and $\Theta(n^3)$ additive energy, the exact structural object produced by Balog–Szemerédi–Gowers and Freiman–Ruzsa — uniform averaging is overwhelmed and both $Q_{m^*}$ and $R_5$ turn sharply negative.

This note introduces **Chamber-Conditioned (Tilted) Sieving** by lifting the 1D time variable $x \in \mathbb{T}$ into the **$d$-dimensional torus $\mathbb{T}^d$** spanned by the basis frequencies $\vec{\alpha} = (\alpha_1, \dots, \alpha_d)$ of $V_{\mathrm{core}}$:

1. **Theorem 1 (`HYPOTHESIS`):** Proves that dense $d$-dimensional GAPs ($d \ge 2$) are *easier*, not harder, once lifted to $\mathbb{T}^d$:
   - **Non-negative $d$-dimensional GAPs** ($0 \le a_j \le L_j$, size up to $n = \prod(L_j + 1) - 1$) admit an explicit open lonely simplex $\Delta_+(\delta)$ and inscribed open box in $\mathbb{T}^d$ clearing $\delta$ up to $\frac{1}{\sum L_j + 1} \sim \frac{1}{d\, n^{1/d}}$ (beating $\frac{1}{n + 1}$ by a polynomial factor $\sim \frac{n^{1 - 1/d}}{d}$).
   - **Symmetric Freiman–Ruzsa $d$-dimensional GAPs** ($|a_j| \le L_j$ mod $\pm 1$, size up to $n = \frac{\prod(2 L_j + 1) - 1}{2}$) admit an elementary 4-line **product-radix dial** $\theta_k^* = \prod_{j=k}^d (L_j + 1)^{-1}$ achieving $\mathrm{ML}_{\mathbb{T}^d} \ge \frac{1}{\prod(L_j + 1)} > \frac{1}{n + 1}$ for **every** $d \ge 2$ and **every** $L_1, \dots, L_d \ge 1$ (beating $\frac{1}{n + 1}$ by at least $\frac{5}{4}$ and asymptotically by **$2^{d - 1}$**!), together with an explicit open lonely box around $\vec{\theta}^*$.
2. **Theorem 2 (`HYPOTHESIS`):** Pulls any open lonely box $\Omega = \prod_{j=1}^d (\theta_j^* - r_j, \theta_j^* + r_j) \subset \mathbb{T}^d$ back to 1D time $\mathbb{T}$ via the non-negative **Fejér-tent product weight** $w(x) := \prod_{j=1}^d \Lambda_{r_j}(\alpha_j x - \theta_j^*)$, proving exact $\pi$-free bounds for: (A) total chamber mass $\int_{\mathbb{T}} w(x)\, dx$, (B) **zero-smoothing** tilted single-runner expectations $\int_{\mathbb{T}} w(x) \mathbf{1}_{B(v; \delta)}(x)\, dx$ governed by the modular syzygy height $R_{\mathrm{mod}}(\vec{\alpha}; v)$, and (C) tilted $r$-body correlations $\int_{\mathbb{T}} w(x) \prod_{i=1}^r \mathbf{1}_{B(v_i; \delta)}(x)\, dx$ via joint $(d + r)$-body syzygy height $R(\vec{\alpha}, v_1, \dots, v_r)$.
3. **Theorem 3 (`HYPOTHESIS`):** Combines Theorems 1–2 with pointwise zero-sieves on the tilted measure $w(x)\, dx$ (where $N_\delta^{\mathrm{core}}(x) \equiv 0$, completely annihilating all $\Theta(n_1^2)$ Schur triples of $V_{\mathrm{core}}$!) to prove explicit **full LRC** ($\mathrm{ML}(V) > \frac{1}{n + 1}$) for hybrid speed sets $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ in three regimes:
   - **Part A:** Pure $d$-dimensional GAP super-LRC;
   - **Part B (Macroscopic GAP core + completely arbitrary tail via tilted Markov):** ZERO hypothesis on internal relations among $V_{\mathrm{tail}}$! For $d = 2$ non-negative GAPs with $S + 1 \le \frac{n + 1}{2}$, sublinear $R, R_{\mathrm{mod}} \ge 19 L_{\max}$ suffices when $n_2 \le \lfloor n/3 \rfloor$, and $R, R_{\mathrm{mod}} \ge 9 L_{\max} \sqrt{n + 1}$ suffices all the way up to $n_2 \le \lfloor (n - 1)/2 \rfloor$ ($n \ge 4$);
   - **Part C (Sub-half GAP core $n_1 \ge \lceil n/4 \rceil$ + 75% dispersed tail via tilted zero-$C_2$ sieve $Q_{13/4}$):** Chamber-conditioning drops the tail density to $\lambda_{\mathrm{tail}} \le \frac{3}{2}$, giving a universal $\Theta(1)$ floor $\frac{47}{338}$ and certifying full LRC for all $n \ge 12$ at **linear** joint 5-body syzygy height $\max(220 L_{\max},\; 110 n)$!
4. **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`):** Five concrete live hybrid speed sets (with 6–24 Schur triples) where uniform $Q_{m^*}$ and uniform $R_5$ fail badly — including a tight arithmetic progression tail, a symmetric 12-runner Freiman–Ruzsa 2D GAP core, and a sub-half 2D GAP core where even tilted Markov fails — yet exact piecewise-quadratic Simpson integration of our tilted sieves strictly certifies full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ in 100% pure `Fraction` arithmetic.

---

## Notation

For $t \in \mathbb{R}$, let $\|t\| := \min_{m \in \mathbb{Z}} |t - m| \in [0, 1/2]$. For $\delta \in (0, 1/2)$ and $v \in \mathbb{Z}_{>0}$, define $B(v; \delta) := \{x \in \mathbb{T} : \|v x\| < \delta\}$ and $X_v(x) := \mathbf{1}_{B(v; \delta)}(x)$. For a tuple of positive integers $\vec{s} = (s_1, \dots, s_m)$, let
$$
R(\vec{s}) := \min\!\left\{\|\vec{c}\|_\infty : \vec{c} \in \mathbb{Z}^m \setminus \{\vec{0}\},\;\; \sum_{i=1}^m c_i s_i = 0\right\}
$$
denote its linear syzygy height. For a basis $\vec{\alpha} = (\alpha_1, \dots, \alpha_d) \in \mathbb{Z}_{>0}^d$ and any $v \in \mathbb{Z}_{>0}$, define the **modular syzygy height**
$$
R_{\mathrm{mod}}(\vec{\alpha};\; v) := \min\!\left\{\|\vec{m}\|_\infty : \vec{m} \in \mathbb{Z}^d \setminus \{\vec{0}\},\;\; v \mid (\vec{m} \cdot \vec{\alpha})\right\}.
$$
For $r \in (0, 1/2]$, define the $1$-periodic **Fejér tent** $\Lambda_r(u) := \frac{1}{r}\max(0, 1 - \|u\|/r)$ on $\mathbb{T}$, satisfying $\Lambda_r \ge 0$, $\mathrm{supp}(\Lambda_r) \subset (-r, r)$, $\int_{\mathbb{T}} \Lambda_r(u)\, du = 1$, and exact non-negative Fourier coefficients
$$
\widehat{\Lambda_r}(0) = 1, \qquad \widehat{\Lambda_r}(m) = \left(\frac{\sin(\pi m r)}{\pi m r}\right)^2 \in \left[0,\; \min\!\left(1,\; \frac{1}{\pi^2 r^2 m^2}\right)\right] \quad (m \ne 0).
$$

---

## Theorem 1 (`HYPOTHESIS`): Higher-Dimensional GAP Lonely Chambers (Non-Negative and Symmetric Freiman–Ruzsa GAPs)

Let $d \ge 2$ and let $L_1, \dots, L_d \ge 1$ be positive integers.

1. **Part A — Full non-negative $d$-dimensional GAP.** Let $B_+(L_1, \dots, L_d) := \prod_{j=1}^d \{0, 1, \dots, L_j\} \setminus \{\vec{0}\}$ (of cardinality $n_+ := \prod_{j=1}^d (L_j + 1) - 1$) and $S := \sum_{j=1}^d L_j$. For every $\delta \in \big(0, \frac{1}{S + 1}\big)$:
   - The open $d$-simplex
     $$
     \Delta_+(\delta) := \left\{\vec{\theta} \in \mathbb{T}^d \;:\; \theta_j > \delta \;(\forall\, j),\quad \sum_{j=1}^d L_j \theta_j < 1 - \delta\right\}
     $$
     has exact volume $\mathrm{Vol}_{\mathbb{T}^d}(\Delta_+(\delta)) = \frac{(1 - (S + 1)\delta)^d}{d! \prod_{j=1}^d L_j} > 0$, and every $\vec{\theta} \in \Delta_+(\delta)$ satisfies $\|\vec{a} \cdot \vec{\theta}\| > \delta$ for **all** $\vec{a} \in B_+(L_1, \dots, L_d)$.
   - In particular, the inscribed open box $\Omega_+(\delta) := \prod_{j=1}^d (\theta_j^* - r_j, \theta_j^* + r_j) \subset \Delta_+(\delta)$ with
     $$
     r_j := \frac{1 - (S + 1)\delta}{2 d L_j}, \qquad \theta_j^* := \delta + r_j \qquad (j = 1, \dots, d)
     $$
     is a strictly lonely chamber for $B_+(L_1, \dots, L_d)$ at threshold $\delta$ (valid all the way up to $\delta < \frac{1}{S + 1} \sim \frac{1}{d\, n_+^{1/d}}$ when $L_1 = \dots = L_d$).

2. **Part B — Full symmetric Freiman–Ruzsa $d$-dimensional GAP.** Let $B_{\mathrm{sym}}(L_1, \dots, L_d) := \big(\prod_{j=1}^d \{-L_j, \dots, L_j\} \setminus \{\vec{0}\}\big) / \{\pm 1\}$ (of cardinality $n_{\mathrm{sym}} := \frac{\prod_{j=1}^d (2 L_j + 1) - 1}{2}$). Set
   $$
   M_k := \prod_{j=k}^d (L_j + 1), \qquad \theta_k^* := \frac{1}{M_k} \qquad (k = 1, \dots, d).
   $$
   Then:
   - For **every** $\vec{a} \in \prod_{j=1}^d \{-L_j, \dots, L_j\} \setminus \{\vec{0}\}$,
     $$
     \|\vec{a} \cdot \vec{\theta}^*\| \;\ge\; \frac{1}{M_1} \;=\; \frac{1}{\prod_{j=1}^d (L_j + 1)}.
     $$
   - For **every** $d \ge 2$ and **every** $L_1, \dots, L_d \ge 1$, this strictly beats the full LRC threshold $\frac{1}{n_{\mathrm{sym}} + 1}$:
     $$
     \frac{1 / M_1}{1 / (n_{\mathrm{sym}} + 1)} \;=\; \frac{\prod_{j=1}^d (2 L_j + 1) + 1}{2 \prod_{j=1}^d (L_j + 1)} \;>\; \frac{9}{8} \qquad \text{(in fact } \ge \frac{5}{4} \text{, and } \to 2^{d - 1} \text{ as } L_j \to \infty\text{)}.
     $$
   - For every $\delta \in (0, \frac{1}{M_1})$, setting $\varepsilon := \frac{1}{M_1} - \delta > 0$ and $r_j := \frac{\varepsilon}{d L_j}$, the open box $\Omega_{\mathrm{sym}}(\delta) := \prod_{j=1}^d (\theta_j^* - r_j, \theta_j^* + r_j) \subset \mathbb{T}^d$ is a strictly lonely chamber for $B_{\mathrm{sym}}(L_1, \dots, L_d)$ at threshold $\delta$.

### Proof of Theorem 1

**Part A.** For any $\vec{\theta} \in \Delta_+(\delta)$ and any $\vec{a} \in B_+(L_1, \dots, L_d)$, at least one coordinate satisfies $a_{j_0} \ge 1$ and all coordinates satisfy $0 \le a_j \le L_j$, so
$$
\delta < \theta_{j_0} \le \sum_{j=1}^d a_j \theta_j \le \sum_{j=1}^d L_j \theta_j < 1 - \delta,
$$
whence $\|\vec{a} \cdot \vec{\theta}\| > \delta$. Substituting $u_j := L_j(\theta_j - \delta) > 0$ transforms $\Delta_+(\delta)$ into the standard simplex $\{\vec{u} > \vec{0} : \sum u_j < 1 - (S + 1)\delta\}$ with Jacobian $\prod L_j^{-1}$, giving volume $\frac{(1 - (S + 1)\delta)^d}{d! \prod L_j}$. For $\vec{\theta} \in \Omega_+(\delta)$, every coordinate satisfies $\theta_j > \theta_j^* - r_j = \delta$ and $\theta_j < \theta_j^* + r_j = \delta + 2 r_j$, so $\sum_{j=1}^d L_j \theta_j < S \delta + \sum_{j=1}^d \frac{1 - (S + 1)\delta}{d} = 1 - \delta$; thus $\Omega_+(\delta) \subset \Delta_+(\delta)$.

**Part B.** Write $\vec{a} \cdot \vec{\theta}^* = \frac{N(\vec{a})}{M_1}$, where
$$
N(\vec{a}) := a_1 + (L_1 + 1) a_2 + (L_1 + 1)(L_2 + 1) a_3 + \dots + \left(\prod_{j=1}^{d - 1} (L_j + 1)\right) a_d \in \mathbb{Z}.
$$
If $M_1 \mid N(\vec{a})$, then $(L_1 + 1) \mid N(\vec{a})$, forcing $(L_1 + 1) \mid a_1$; since $|a_1| \le L_1 < L_1 + 1$, this implies $a_1 = 0$. Dividing by $L_1 + 1$ and repeating inductively forces $a_2 = \dots = a_d = 0$, contradicting $\vec{a} \ne \vec{0}$. Hence $N(\vec{a}) \not\equiv 0 \pmod{M_1}$, so $\|\vec{a} \cdot \vec{\theta}^*\| \ge \frac{1}{M_1}$.

For the strict comparison with $\frac{1}{n_{\mathrm{sym}} + 1}$, since $L_j \ge 1$ we have $\frac{2 L_j + 1}{L_j + 1} = 2 - \frac{1}{L_j + 1} \ge \frac{3}{2}$, so for all $d \ge 2$,
$$
\frac{\prod_{j=1}^d (2 L_j + 1) + 1}{2 \prod_{j=1}^d (L_j + 1)} > \frac{1}{2} \left(\frac{3}{2}\right)^d \ge \frac{9}{8} > 1
$$
(with minimum $\frac{9 + 1}{2 \cdot 4} = \frac{5}{4}$ attained at $d = 2, L_1 = L_2 = 1$). Finally, for any $\vec{\theta} = \vec{\theta}^* + \vec{\eta} \in \Omega_{\mathrm{sym}}(\delta)$ and any $\vec{a} \in \prod [-L_j, L_j] \setminus \{\vec{0}\}$,
$$
\|\vec{a} \cdot \vec{\theta}\| \;\ge\; \|\vec{a} \cdot \vec{\theta}^*\| - \sum_{j=1}^d |a_j| |\eta_j| \;>\; \frac{1}{M_1} - \sum_{j=1}^d L_j \cdot \frac{\varepsilon}{d L_j} \;=\; \frac{1}{M_1} - \varepsilon \;=\; \delta. \quad \blacksquare
$$

---

## Theorem 2 (`HYPOTHESIS`): Exact $\pi$-Free Fejér-Product Pullback and Chamber-Conditioned Equidistribution

Let $\vec{\alpha} = (\alpha_1, \dots, \alpha_d) \in \mathbb{Z}_{>0}^d$ be distinct positive integers ($d \ge 1$), $\vec{\theta}^* \in \mathbb{T}^d$, and $r_1, \dots, r_d \in (0, 1/2]$. Define the non-negative chamber weight
$$
w(x) \;:=\; \prod_{j=1}^d \Lambda_{r_j}(\alpha_j x - \theta_j^*) \;\ge\; 0 \qquad (x \in \mathbb{T}).
$$
Then:

1. **Part A (Exact $\pi$-free chamber mass pullback).** Ordering $\alpha_1 < \dots < \alpha_d$ ($d \ge 2$) and setting $h := \frac{R(\vec{\alpha})}{d - 1}$,
   $$
   \left|\int_{\mathbb{T}} w(x)\, dx - 1\right| \;\le\; \prod_{j=1}^{d - 1} \left(1 + \frac{1}{r_j^2 h^2}\right) - 1.
   $$
   At $d = 2$, writing $g := \gcd(\alpha_1, \alpha_2)$ and $u_j := \alpha_j / g$ ($u_1 < u_2$, so $R(\alpha_1, \alpha_2) = u_2$), we have the sharper bound
   $$
   \left|\int_{\mathbb{T}} w(x)\, dx - 1\right| \;\le\; \min\!\left(\frac{1}{3 r_1^2 u_2^2},\;\; \frac{1}{3 r_2^2 u_1^2},\;\; \frac{1}{45 r_1^2 r_2^2 u_1^2 u_2^2}\right).
   $$
   At $d = 1$, $\int_{\mathbb{T}} w(x)\, dx = 1$ identically.

2. **Part B (Zero-smoothing $\pi$-free tilted single-runner expectation).** For **every** integer speed $v \ge 1$ and **every** $\delta \in (0, 1/2)$,
   $$
   \left|\int_{\mathbb{T}} w(x)\, X_v(x)\, dx - 2\delta\right| \;\le\; 2\delta \left[\prod_{j=1}^d \left(1 + \frac{1}{r_j^2 R_{\mathrm{mod}}(\vec{\alpha};\; v)^2}\right) - 1\right].
   $$
   At $d = 1$ with $\alpha_1 = 1$, $R_{\mathrm{mod}}(1; v) = v$ and $\left|\int_{\mathbb{T}} \Lambda_r(x - \theta^*) X_v(x)\, dx - 2\delta\right| \le \frac{2\delta}{3 r^2 v^2}$.

3. **Part C (Tilted $r$-body correlation bound).** Let $v_1, \dots, v_r \in \mathbb{Z}_{>0}$ ($r \ge 1$) satisfy $H := R(\vec{\alpha}, v_1, \dots, v_r) \ge 2$ (which automatically implies $\alpha_1, \dots, \alpha_d, v_1, \dots, v_r$ are pairwise distinct), and set $h_r := \frac{H}{d + r - 1}$. For any $\eta \in (0, 1/2]$ with $\delta_+ := (1 + \eta)\delta < 1/2$ and $\delta_- := (1 - \eta)\delta > 0$, setting
   $$
   \Pi_\pm := \left[\prod_{j=1}^d \left(1 + \frac{1}{r_j^2 h_r^2}\right)\right] \left(1 + \frac{1}{4\eta\delta\delta_\pm h_r^2}\right)^r,
   $$
   we have the speed-order-independent $\pi$-free two-sided bound
   $$
   (2\delta_-)^r (2 - \Pi_-) \;\le\; \int_{\mathbb{T}} w(x) \prod_{i=1}^r X_{v_i}(x)\, dx \;\le\; (2\delta_+)^r \Pi_+.
   $$

### Proof of Theorem 2

By Poisson summation, $\sum_{m \in \mathbb{Z}} \widehat{\Lambda_{r_j}}(m) = \Lambda_{r_j}(0) = \frac{1}{r_j} < \infty$, so the Fourier series
$$
w(x) = \sum_{\vec{m} \in \mathbb{Z}^d} \left(\prod_{j=1}^d \widehat{\Lambda_{r_j}}(m_j) e^{-2\pi i m_j \theta_j^*}\right) e^{2\pi i (\vec{m} \cdot \vec{\alpha}) x}
$$
converges uniformly and absolutely on $\mathbb{T}$. Therefore, for every $F \in L^\infty(\mathbb{T})$, term-by-term integration gives
$$
\int_{\mathbb{T}} w(x)\, F(x)\, dx = \widehat{F}(0) + \sum_{\vec{m} \in \mathbb{Z}^d \setminus \{\vec{0}\}} \left(\prod_{j=1}^d \widehat{\Lambda_{r_j}}(m_j) e^{-2\pi i m_j \theta_j^*}\right) \widehat{F}(-\vec{m} \cdot \vec{\alpha}).
$$

**Part A.** Set $F \equiv 1$, so $\widehat{F}(s) = \mathbf{1}_{s = 0}$ and the sum restricts to $\mathcal{L}_{\vec{\alpha}} \setminus \{\vec{0}\}$, where $\mathcal{L}_{\vec{\alpha}} := \{\vec{m} \in \mathbb{Z}^d : \vec{m} \cdot \vec{\alpha} = 0\}$. For $d = 2$, $\mathcal{L}_{\vec{\alpha}} = \mathbb{Z}(u_2, -u_1)$; bounding $|\widehat{\Lambda_{r_1}}(m u_2) \widehat{\Lambda_{r_2}}(m u_1)|$ by $\frac{1}{\pi^2 r_1^2 u_2^2 m^2}$, $\frac{1}{\pi^2 r_2^2 u_1^2 m^2}$, or $\frac{1}{\pi^4 r_1^2 r_2^2 u_1^2 u_2^2 m^4}$ and using $\sum_{m \ne 0} \frac{1}{\pi^2 m^2} = \frac{1}{3}$ and $\sum_{m \ne 0} \frac{1}{\pi^4 m^4} = \frac{1}{45}$ gives the $d = 2$ bound. For general $d \ge 2$, dropping the largest coordinate $\alpha_d$ gives an injective projection $\pi : \mathcal{L}_{\vec{\alpha}} \to \mathbb{Z}^{d - 1}$ with minimum $\ell^\infty$-spacing $\ge h = \frac{R(\vec{\alpha})}{d - 1}$ (as in PR #25 Theorem 3(2)). Partitioning $\mathbb{R}^{d - 1}$ into half-open $h$-boxes $B_{\vec{q}} = \prod_{j=1}^{d-1} I_{q_j}$ centered at $h \vec{q}$ ($\vec{q} \in \mathbb{Z}^{d-1}$) puts at most one point of $\pi(\mathcal{L}_{\vec{\alpha}})$ in each box and none of $\pi(\mathcal{L}_{\vec{\alpha}} \setminus \{\vec{0}\})$ in $B_{\vec{0}}$. Bounding $|\widehat{\Lambda_{r_d}}(m_d)| \le 1$ and summing over $\vec{q} \ne \vec{0}$ with $\sum_{q \ne 0} (|q| - \frac{1}{2})^{-2} = \pi^2$ cancels $\pi^2$ in every coordinate identically, yielding $\prod_{j=1}^{d-1}(1 + \frac{1}{r_j^2 h^2}) - 1$.

**Part B.** Set $F(x) = X_v(x)$. Shifting $x \mapsto x + 1/v$ shows $\widehat{X_v}(s) = 0$ unless $v \mid s$, and $|\widehat{X_v}(s)| \le \int_{\mathbb{T}} X_v(x)\, dx = 2\delta$ for all $s$. Thus the sum restricts to nonzero vectors in the sublattice $\mathcal{M}_v := \{\vec{m} \in \mathbb{Z}^d : v \mid (\vec{m} \cdot \vec{\alpha})\}$, whose distinct points have $\ell^\infty$-distance $\ge H_v := R_{\mathrm{mod}}(\vec{\alpha}; v)$ directly in $\mathbb{Z}^d$. Partitioning $\mathbb{R}^d$ into $H_v$-boxes centered at $H_v \vec{q}$ ($\vec{q} \in \mathbb{Z}^d$) and using $\sum_{q \ne 0} (|q| - \frac{1}{2})^{-2} = \pi^2$ cancels $\pi^2$ in all $d$ coordinates, giving $2\delta [\prod_{j=1}^d (1 + \frac{1}{r_j^2 H_v^2}) - 1]$. For $d = 1, \alpha_1 = 1$, $\mathcal{M}_v = v \mathbb{Z}$ and $\sum_{k \ne 0} \frac{1}{\pi^2 r^2 k^2 v^2} = \frac{1}{3 r^2 v^2}$.

**Part C.** Form the trapezoidal envelopes $0 \le \varphi_- \le \mathbf{1}_{(-\delta, \delta)} \le \varphi_+$ from PR #25 Theorem 3(2), with $\widehat{\varphi_\pm}(0) = 2\delta_\pm$ and $\frac{|\widehat{\varphi_\pm}(k)|}{2\delta_\pm} \le \min(1, \frac{1}{4\pi^2 \eta\delta\delta_\pm k^2})$. Because $H = R(\vec{\alpha}, v_1, \dots, v_r) \ge 2$, all $d + r$ speeds are pairwise distinct, so dropping the unique maximum speed separates distinct points of $\pi(\mathcal{L}) \subset \mathbb{Z}^{d + r - 1}$ by $\ell^\infty$-distance $\ge h_r = \frac{H}{d + r - 1}$. Applying the same $h_r$-box partition cancels $\pi^2$ in all $d + r - 1$ retained coordinates; multiplying by the single dropped factor ($\ge 1$) gives $\left|\frac{1}{(2\delta_\pm)^r} \int_{\mathbb{T}} w \prod \varphi_\pm - 1\right| \le \Pi_\pm - 1$, from which both bounds follow immediately. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Explicit Super-LRC for Pure GAPs and Full LRC for Hybrid Speed Sets $V = V_{\mathrm{GAP}} \sqcup V_{\mathrm{tail}}$

1. **Part A — Pure $d$-dimensional GAP super-LRC ($d \ge 2$).** Let $V_{\mathrm{GAP}}$ be contained in a non-negative GAP $\{\vec{a} \cdot \vec{\alpha} : \vec{a} \in B_+(L_1, \dots, L_d)\}$ or a symmetric GAP $\{\vec{a} \cdot \vec{\alpha} > 0 : \vec{a} \in B_{\mathrm{sym}}(L_1, \dots, L_d)\}$, with lonely box half-widths $(r_1, \dots, r_d)$ at threshold $\delta$ from Theorem 1. Whenever the chamber-mass bound of Theorem 2A is strictly $< 1$ (e.g., at $d = 2$ whenever $r_1 u_2 > \frac{1}{\sqrt{3}}$ or $r_1 r_2 u_1 u_2 > \frac{1}{\sqrt{45}}$), we have $\int_{\mathbb{T}} w(x)\, dx > 0$ and hence **$\mathrm{ML}(V_{\mathrm{GAP}}) > \delta$** (achieving $\Omega(n^{-1/d})$ for non-negative GAPs and up to $\frac{2^{d - 1} - o(1)}{n + 1}$ for symmetric Freiman–Ruzsa GAPs, despite $\Theta(n^2)$ Schur triples).

2. **Part B — Hybrid Macroscopic GAP Core + Completely Arbitrary Tail via Tilted Markov (Zero Tail-Relation Hypothesis!).** Let $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ ($|V| = n = n_1 + n_2$, $\delta = \frac{1}{n + 1}$) where $V_{\mathrm{core}}$ lies in a $d$-dimensional GAP ($d \ge 2$) with lonely box half-widths $(r_1, \dots, r_d)$ at $\delta = \frac{1}{n + 1}$, and $n_2 \le \frac{n - 1}{2}$. Then $\mathrm{ML}(V) > \frac{1}{n + 1}$ holds with **zero hypothesis on internal relations among $V_{\mathrm{tail}}$** whenever
   $$
   E_{\mathrm{vol}} + \frac{2 n_2}{n + 1} E_{\mathrm{tail}} \;<\; \frac{n + 1 - 2 n_2}{n + 1},
   $$
   where $E_{\mathrm{vol}}$ and $E_{\mathrm{tail}}$ are the bounds of Theorem 2A and 2B. In particular, for any $d = 2$ non-negative GAP core with $L_1 + L_2 + 1 \le \frac{n + 1}{2}$ and $L_{\max} := \max(L_1, L_2)$ (so $r_j \ge \frac{1}{8 L_{\max}}$):
   - **Part B1 ($n_2 \le \lfloor n / 3 \rfloor$, all $n \ge 4$):** Sublinear height $R(\alpha_1, \alpha_2) \ge 19 L_{\max}$ and $R_{\mathrm{mod}}(\alpha_1, \alpha_2; v) \ge 19 L_{\max}$ ($\forall\, v \in V_{\mathrm{tail}}$) certifies **$\mathrm{ML}(V) > \frac{1}{n + 1}$** ($E_{\mathrm{vol}} + \frac{2}{3} E_{\mathrm{tail}} \le \frac{123712}{390963} \approx 0.31643 < \frac{1}{3}$).
   - **Part B2 ($n_2 \le \lfloor (n - 1) / 2 \rfloor$, all $n \ge 4$):** $R(\alpha_1, \alpha_2) \ge 9 L_{\max} \sqrt{n + 1}$ and $R_{\mathrm{mod}}(\alpha_1, \alpha_2; v) \ge 9 L_{\max} \sqrt{n + 1}$ ($\forall\, v \in V_{\mathrm{tail}}$) certifies **$\mathrm{ML}(V) > \frac{1}{n + 1}$** ($(n + 1)(E_{\mathrm{vol}} + E_{\mathrm{tail}}) \le \frac{64576}{32805} \approx 1.96848 < 2$).

3. **Part C — Hybrid Sub-Half GAP Core ($n_1 \ge \lceil n / 4 \rceil$) + 75% Dispersed Tail via Tilted Zero-$C_2$ Sieve $Q_{13/4}$.** Let $n \ge 12$, $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ with $n_2 = |V_{\mathrm{tail}}| \le \lfloor 3n / 4 \rfloor$, where $V_{\mathrm{core}}$ lies in a $2$-dimensional non-negative GAP with $L_1 + L_2 + 1 \le \frac{n + 1}{2}$ and $L_{\max} := \max(L_1, L_2)$. Suppose every $v \in V_{\mathrm{tail}}$ satisfies $R_{\mathrm{mod}}(\alpha_1, \alpha_2; v) \ge 220 L_{\max}$ and every triple of distinct $v_1, v_2, v_3 \in V_{\mathrm{tail}}$ satisfies the **linear** joint 5-body syzygy height
   $$
   R(\alpha_1, \alpha_2, v_1, v_2, v_3) \;\ge\; \max(220 L_{\max},\; 110 n).
   $$
   Then $\int_{\mathbb{T}} w(x)\, Q_{13/4}(N_{1/(n+1)}^{\mathrm{tail}}(x))\, dx > 0$, certifying strict full LRC **$\mathrm{ML}(V) > \frac{1}{n + 1}$**.

### Proof of Theorem 3

On $\mathrm{supp}(w)$, $(\alpha_1 x, \dots, \alpha_d x) \in \Omega$, so by Theorem 1 we have $N_\delta^{\mathrm{core}}(x) = 0$ identically; hence $\mathbf{1}_{\{N_\delta(x) = 0\}} = \mathbf{1}_{\{N_\delta^{\mathrm{tail}}(x) = 0\}}$ everywhere on $\mathrm{supp}(w)$.

**Part A.** When $V_{\mathrm{tail}} = \emptyset$, $\int_{\mathbb{T}} w(x)\, \mathbf{1}_{\{N_\delta(x) = 0\}}\, dx = \int_{\mathbb{T}} w(x)\, dx \ge 1 - E_{\mathrm{vol}} > 0$, so $\{N_\delta = 0\}$ has positive measure.

**Part B.** Since $1 - N_\delta^{\mathrm{tail}}(x) \le \mathbf{1}_{\{N_\delta^{\mathrm{tail}}(x) = 0\}}$ pointwise and $w \ge 0$, Theorem 2A–2B give
$$
\int_{\mathbb{T}} w(x)\, \mathbf{1}_{\{N_\delta(x) = 0\}}\, dx \;\ge\; \int_{\mathbb{T}} w(x)\big(1 - N_\delta^{\mathrm{tail}}(x)\big)\, dx \;\ge\; (1 - E_{\mathrm{vol}}) - \frac{2 n_2}{n + 1}(1 + E_{\mathrm{tail}}).
$$
When $d = 2$ and $S + 1 = L_1 + L_2 + 1 \le \frac{n + 1}{2}$, we have $1 - (S + 1)\delta \ge \frac{1}{2}$, so $r_j = \frac{1 - (S + 1)\delta}{4 L_j} \ge \frac{1}{8 L_{\max}}$ and $r_j^{-2} \le 64 L_{\max}^2$. Exact `Fraction` evaluation certifies Parts B1 and B2 directly.

**Part C.** Fix $m := \frac{13}{4}$ and $Q_m(a) = -\frac{1}{m^2}(a - 1)(a - m)^2 = 1 - a + \frac{72}{169} a^{\underline{2}} - \frac{16}{169} a^{\underline{3}} \le \mathbf{1}_{a = 0}$. Integrating $w(x) Q_m(N_\delta^{\mathrm{tail}}(x))$ over $\mathbb{T}$ gives
$$
\int_{\mathbb{T}} w(x)\, Q_m\!\big(N_\delta^{\mathrm{tail}}(x)\big)\, dx \;=\; Q_m^{\mathrm{indep}}\!\left(n_2, \frac{1}{n + 1}\right) + \mathrm{Err},
$$
where we first lower-bound the pure term $Q_m^{\mathrm{indep}}(n_2, \frac{1}{n + 1})$ uniformly over all $n \ge 2$ and all $0 \le n_2 \le \frac{3}{4} n$:
1. *Continuous monotonicity in $t = n_2$:* Writing $p = \frac{2}{n + 1}$, differentiating $Q_m^{\mathrm{indep}}(t, p)$ gives
   $$
   \frac{1}{p}\frac{d}{dt} Q_m^{\mathrm{indep}}(t, p) = \left[-1 + \frac{4(m - 1)}{m^2}(tp) - \frac{3}{m^2}(tp)^2\right] + \frac{p}{m^2}\big(-2(m - 1) + 6(tp) - 2p\big).
   $$
   At $m = \frac{13}{4}$ and $0 \le tp \le \frac{3}{2}$, the first bracket is at most $-1 + \frac{4(m - 1)^2}{3 m^2} = -\frac{61}{169}$, while the second is at most $\frac{9}{2 m^2} p = \frac{144}{169(n + 1)}$. Since $144 < 61 \cdot 3$, the derivative is strictly negative for all $n \ge 2$, so $Q_m^{\mathrm{indep}}(n_2, \frac{1}{n + 1}) \ge Q_m^{\mathrm{indep}}(\frac{3n}{4}, \frac{1}{n + 1})$.
2. *Universal algebraic floor:* Direct rational expansion gives the exact identity
   $$
   338 (n + 1)^3 \left(Q_{13/4}^{\mathrm{indep}}\!\left(\frac{3n}{4}, \frac{1}{n + 1}\right) - \frac{47}{338}\right) = 183 n^2 - 450 n + 291,
   $$
   whose discriminant $450^2 - 4 \cdot 183 \cdot 291 = -10512 < 0$ proves $Q_{13/4}^{\mathrm{indep}}(n_2, \frac{1}{n + 1}) > \frac{47}{338}$ for **every** $n \ge 2$ and every $n_2 \le \frac{3}{4} n$.

Finally, bounding the constant term via Theorem 2A, the $r = 1$ sum via Theorem 2B ($n_2 p \le \frac{3}{2}$), the $r = 2$ sum from below via Theorem 2C ($h_2 = H/3$, $\eta_2 = \frac{1}{65}$, $\frac{72}{169} n_2^{\underline{2}} p^2 \le \frac{162}{169}$), and the $r = 3$ sum from above via Theorem 2C ($h_3 = H/4$, $\eta_3 = \frac{1}{51}$, $\frac{16}{169} n_2^{\underline{3}} p^3 \le \frac{54}{169}$) using $\delta n = \frac{n}{n + 1} \ge \frac{12}{13}$ for all $n \ge 12$, exact `Fraction` evaluation certifies $|\mathrm{Err}| \le 0.138157 < \frac{47}{338} \approx 0.139053$, proving $\mathrm{ML}(V) > \frac{1}{n + 1}$. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS` / `REPRODUCED`): Five Live Exact Hybrid Full-LRC Certifications

Because $w(x) = \prod_{j=1}^2 \Lambda_{r_j}(\alpha_j x - \theta_j^*)$ is piecewise quadratic on $\mathbb{T}$ and every indicator $X_v(x)$ is constant between breakpoints, Simpson's rule on each subinterval between breakpoints is **100% exact** in `fractions.Fraction` arithmetic. Running `python3 -W error research/dec13-torus-chamber-and-tilted-sieve-lrc/check_torus_chamber_and_tilted_sieve_lrc.py` completes in `~0.9s` and certifies strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ on five concrete hybrid speed sets where uniform sieves fail:

| Benchmark hybrid speed set $V = V_{\mathrm{core}} \sqcup V_{\mathrm{tail}}$ | Schur triples | Uniform $Q_{m^*}$ | Uniform $R_5$ | Tilted Markov | Tilted $Q_{m^*}$ | Full LRC certified by |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **B1** ($n = 13$): 8-runner 2D GAP ($17a + 29b$) + 5 primes | 9 | $-0.1992$ | $-0.1712$ | **$+0.3354$** | **$+0.4956$** | Tilted Markov & $Q_{m^*}$ |
| **B2** ($n = 13$): 8-runner 2D GAP + tight AP $19 \cdot [1..5]$ | 12 | $-0.2427$ | $-0.1595$ | **$+0.0068$** | $-0.6941$ | **Tilted Markov alone** |
| **B3** ($n = 17$): 12-runner **Sym** 2D GAP ($11a + 37b$) + 5 primes | 24 | $-0.5400$ | $-1.6831$ | **$+0.2415$** | **$+0.2745$** | Tilted Markov & $Q_{m^*}$ |
| **B4** ($n = 17$): **Sub-half** 8-runner 2D GAP + 9 primes | 12 | $-0.3773$ | $-1.6410$ | $-0.0474$ | **$+0.4169$** | **Tilted $Q_{m^*}$ alone** |
| **B5** ($n = 10$): 1D Wills $[1..6]$ + 4 high-scale primes | 6 | $-0.1979$ | $+0.0943$ | **$+0.2786$** | — | 1D Tilted Markov |

Note the clean structural separation demonstrated across B1–B5:
- On **B1** and **B3** (including a 12-runner symmetric Freiman–Ruzsa 2D GAP with 24 Schur triples), both uniform $Q_{m^*}$ and uniform degree-5 $R_5$ collapse deeply negative, while chamber-conditioned sieving flips sharply positive.
- On **B2**, even *tilted* $Q_{m^*}$ fails because the 5-runner tail is itself a tight arithmetic progression $19 \cdot [1..5]$ — yet **tilted Markov still certifies full LRC**, confirming its complete insensitivity to internal relations inside $V_{\mathrm{tail}}$.
- On **B4**, the GAP core covers less than half the runners ($8 < 9$), so tilted Markov fails ($-0.0474$) alongside uniform $Q_{m^*}$ ($-0.3773$) and uniform $R_5$ ($-1.6410$) — yet **tilted zero-$C_2$ $Q_{m^*}$ passes massively ($+0.4169$)**.
- On **B5**, the $d = 1$ specialization unifies directly with Farey-moat / Wills-core conditioning (PR #21).

---

## Literature Context (Snapshot as of December 13, 2026)

- **View-Obstruction / Higher-Dimensional Formulation:** Cusick (1973) formulated LRC as the View-Obstruction Problem for the ray $\{t \vec{v}\} \subset \mathbb{T}^n$; lifting to the intermediate syzygy subtorus $\mathbb{T}^d$ makes the $d \ge 2$ geometric advantage explicit for both non-negative and symmetric Freiman–Ruzsa GAPs.
- **Structure vs. Randomness in LRC:** Tao (2018), Bohman–Peng (2022), Pomerance, Perarnau–Serra (2025), and Bedert (*arXiv:2511.16636*, Nov 2025) handle either compact bounded ranges or $2$-dissociated sets. Theorem 3 directly bridges the two extremes by proving full LRC for hybrid speed sets $V_{\mathrm{GAP}} \sqcup V_{\mathrm{tail}}$ combining a dense additive GAP core ($\Theta(n^2)$ Schur triples) with an arbitrary or dispersed tail.
- **Open Frontier:** Two concrete next steps remain to close the structure-vs.-randomness bridge further: (i) removing the basis-height requirement on $\vec{\alpha}$ via quantitative Balog–Szemerédi–Gowers + Freiman–Ruzsa extraction when uniform $Z_5$ (PR #27) fails, and (ii) pushing the sub-half GAP core fraction $\gamma$ in Part C down from $\frac{1}{4}$ to arbitrarily small $\gamma > 0$ using tilted $Z_5$ / $R_5$ instead of $Q_{13/4}$.
