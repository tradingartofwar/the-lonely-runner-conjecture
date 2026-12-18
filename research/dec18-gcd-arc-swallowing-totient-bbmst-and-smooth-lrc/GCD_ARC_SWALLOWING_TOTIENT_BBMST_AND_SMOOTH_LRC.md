# Exact Pairwise Covariance, Universal GCD Arc-Swallowing, and Infinite All-$n$ Analytic Lonely Runner Theorems for Divisor, Smooth, and Adversarial-Tail Speed Sets

**Claim Status (`CLAIM_STATUS.md` vocabulary)**
- **Theorems 1, 2, 3A, 3B, 3C, and 4 (Analytic Proofs):** `HYPOTHESIS` — complete elementary proofs written below; awaiting independent human mathematical review before promotion to established results.
- **Computational Verifications (Checks 1–6):** `REPRODUCED` — 100% pure integer / exact `Fraction` verification (`python3 -W error`, zero floating-point trust in any inequality, measure, or witness) passing all `6/6` checks in `1.25s` alongside all `25/25` existing repository unit tests (`1.355s`).
- **External Context:** `LITERATURE` — Lonely Runner Conjecture (Wills 1967, Cusick 1973); D. Poliakova, *More (shifted) runners, less loneliness*, `arXiv:2609.23952` (Sep 20, 2026, Shift-Invariance Barrier $E_n \ge \lfloor n/287 \rfloor$); Balister–Bollobás–Morris–Sahasrabudhe–Tiba (*Annals of Math.* 2022); and prior repository milestones (PR #83 exact GCD variance, PR #86 BBMST sequential distortion, PR #87 Equal-Leverage scaling).
- **Low-GCD / Pairwise-Coprime Analytic BBMST Bridge:** `OPEN QUESTION` — extending purely analytic common-start survival beyond the GCD-rich regime ($\sum \rho_{\gcd} < \frac{n+1}{2}$) into pairwise-coprime / prime-like speed sets where $\rho_{\gcd} \approx 1 - 1/p_i$ (isolated in Check 6B).

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $n$ distinct positive integer relative speeds $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, threshold $\delta = \frac{1}{n+1}$, bad sets $B_v := \{t \in \mathbb{T} : \|vt\| < \delta\}$, and lonely Lebesgue measure $g(V; \delta) := \operatorname{meas}\!\left(\mathbb{T} \setminus \bigcup_{v \in V} B_v\right)$.

Poliakova's Shift-Invariance Barrier (`arXiv:2609.23952`, Sep 2026) proves that no shift-invariant 1D argument can establish full LRC $\delta = \frac{1}{n+1}$ for all $n$. Every general 1D proof must explicitly exploit **common start ($s_i = 0$)** — the fact that every bad set $B_v$ is anchored at $0$ and at rational multiples $\frac{k}{v}$ aligned across shared divisors $\gcd(v_i, v_j)$.

In PR #86, we showed computationally via exact rational-interval BBMST sequential distortion that common-start overlap pushes $\mathbb{E}_{\mathbb{P}}[M_{V_T}] < 1$ without any signed Bonferroni polynomials. Here we turn common-start arc alignment into **purely analytic, all-$n$, zero-computation theorems** valid for arbitrary heights and zero scale gap.

---

## 2. Theorem 1: Exact Closed-Form Pairwise Covariance Law & Common-Start Positivity (`HYPOTHESIS`)

**Theorem 1.** Let $u, v \in \mathbb{Z}_{>0}$ and $\delta \in (0, \frac{1}{2})$. Put $g := \gcd(u, v)$, $a := u / g$, and $b := v / g$ ($\gcd(a, b) = 1$). For any real $x$, define $\|x\| := \min(\{x\}, 1 - \{x\}) \in [0, \frac{1}{2}]$ and the sign $s(x) := +1$ if $\{x\} \in (0, \frac{1}{2})$, $s(x) := -1$ if $\{x\} \in (\frac{1}{2}, 1)$, and $s(x) := 0$ if $\{x\} \in \{0, \frac{1}{2}\}$. Then:
1. *(Exact Closed-Form Covariance)*
   $$\operatorname{Cov}(B_u, B_v) = \operatorname{meas}(B_u \cap B_v) - 4\delta^2 = \frac{s(a\delta)\, s(b\delta)}{a b}\Bigl(2\min\bigl(\|a\delta\|, \|b\delta\|\bigr) - 4\|a\delta\|\,\|b\delta\|\Bigr).$$
2. *(Universal Common-Start Positivity & Exact $a$-Cancellation)* Whenever $\max(a, b) < \frac{1}{2\delta}$ (at $\delta = \frac{1}{n+1}$, whenever $\frac{\max(u, v)}{\gcd(u, v)} \le \lfloor \frac{n}{2} \rfloor$), the smaller reduced coordinate $\min(a, b)$ cancels identically:
   $$\operatorname{Cov}(B_u, B_v) = \frac{2\delta}{\max(a, b)}\bigl(1 - 2\max(a, b)\delta\bigr) > 0, \qquad \operatorname{meas}(B_u \cap B_v) = \frac{2\delta \gcd(u, v)}{\max(u, v)}.$$

### Proof of Theorem 1
1. Since $t \mapsto g t \pmod 1$ preserves Lebesgue measure on $\mathbb{T}$, $\operatorname{Cov}(B_u, B_v) = \operatorname{Cov}(B_a, B_b)$. Expand $B_a(t) - 2\delta = \sum_{k \ne 0} \frac{\sin(2\pi k \delta)}{\pi k} e^{2\pi i k a t}$ and $B_b(t) - 2\delta = \sum_{\ell \ne 0} \frac{\sin(2\pi \ell \delta)}{\pi \ell} e^{2\pi i \ell b t}$. Because $\gcd(a, b) = 1$, the frequencies $k a = \ell b$ coincide iff $k = m b$ and $\ell = m a$ ($m \in \mathbb{Z} \setminus \{0\}$). By Parseval,
   $$\operatorname{Cov}(B_a, B_b) = \frac{2}{a b} \sum_{m=1}^{\infty} \frac{\sin(2\pi m a \delta)\,\sin(2\pi m b \delta)}{\pi^2 m^2}.$$
   Since $\sin(2\pi m x) = s(x)\,\sin(2\pi m \|x\|)$ for every $m \ge 1$, putting $\alpha_0 := \|a\delta\|, \beta_0 := \|b\delta\| \in [0, \frac{1}{2}]$ and $f_r(y) := \mathbf{1}_{|y| < r} - 2r$ on $[-\frac{1}{2}, \frac{1}{2}]$ (whose $m$-th cosine coefficient is $\frac{\sin(2\pi m r)}{\pi m}$), Parseval on $f_{\alpha_0}, f_{\beta_0}$ gives
   $$2\sum_{m=1}^{\infty} \frac{\sin(2\pi m \alpha_0)\sin(2\pi m \beta_0)}{\pi^2 m^2} = \int_{-1/2}^{1/2} f_{\alpha_0}(y) f_{\beta_0}(y)\,dy = 2\min(\alpha_0, \beta_0) - 4\alpha_0 \beta_0.$$
   Multiplying by $\frac{s(a\delta)s(b\delta)}{ab}$ proves (1).
2. Assume WLOG $a \le b < \frac{1}{2\delta}$. Then $\|a\delta\| = a\delta$, $\|b\delta\| = b\delta$, $s(a\delta) = s(b\delta) = +1$, and $\min(a\delta, b\delta) = a\delta$. Substituting into (1) cancels $a$: $\operatorname{Cov}(B_u, B_v) = \frac{2 a\delta - 4 a b\delta^2}{a b} = \frac{2\delta}{b}(1 - 2b\delta) > 0$, and adding $4\delta^2$ gives $\frac{2\delta}{b} = \frac{2\delta g}{\max(u, v)}$. $\square$

---

## 3. Theorem 2: Universal GCD Arc-Swallowing Theorem (`HYPOTHESIS`)

**Theorem 2.** Let $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ be **any** finite set of positive integers in strictly increasing order (no divisor-closure and no height bound assumed). For each $i \in \{1, \dots, n\}$, define the **GCD-swallowing quotient set**
$$Q_i(V) := \left\{\frac{v_i}{\gcd(v_i, v_j)} \;:\; 1 \le j < i\right\} \subset \{2, 3, \dots, v_i\},$$
let $\mathcal{G}_i \subset Q_i(V)$ be its minimal divisibility antichain (dropping any $b \in Q_i(V)$ divisible by a smaller $b' \in Q_i(V)$), and define the **GCD-swallowing survival ratio**
$$\rho_{\gcd}(v_i;\; V_{<i}) := \frac{1}{v_i}\,\#\Bigl\{k \in \{0, 1, \dots, v_i - 1\} \;:\; b \nmid k \;\;\forall\, b \in Q_i(V)\Bigr\} = \sum_{S \subset \mathcal{G}_i} \frac{(-1)^{|S|}}{\operatorname{lcm}(S)}.$$
Then for every $\delta \in (0, \frac{1}{2})$ (and in particular full LRC $\delta = \frac{1}{n+1}$):
1. *(Step-by-Step Containment)* $\operatorname{meas}\!\left(B_{v_i} \setminus \bigcup_{j < i} B_{v_j}\right) \le 2\delta\, \rho_{\gcd}(v_i;\; V_{<i})$ for every $i = 1, \dots, n$.
2. *(Global Analytic Survival)*
   $$g\!\left(V;\, \frac{1}{n + 1}\right) \ge 1 - \frac{2}{n + 1} \sum_{i=1}^{n} \rho_{\gcd}(v_i;\; V_{<i}).$$
   In particular, whenever $V$ is divisor-closed ($u \mid v \in V \implies u \in V$), $\rho_{\gcd}(v_i; V_{<i}) \le \frac{\varphi(v_i)}{v_i}$ (with equality for all $v_i \ge 1$), giving $g(V; \frac{1}{n+1}) \ge 1 - \frac{2}{n+1}\sum_{v \in V} \frac{\varphi(v)}{v}$.

### Proof of Theorem 2
1. Write $B_{v_i} = \bigcup_{k=0}^{v_i - 1} I_{v_i, k}$ where $I_{v_i, k} := (\frac{k - \delta}{v_i}, \frac{k + \delta}{v_i}) \pmod 1$ has measure $\frac{2\delta}{v_i}$. Suppose $b \mid k$ for some $b = v_i / \gcd(v_i, v_j) \in Q_i(V)$ ($j < i$). Writing $k = m b$ and $g = \gcd(v_i, v_j)$, we have
   $$\frac{k}{v_i} = \frac{m b}{g b} = \frac{m}{g} = \frac{m (v_j / g)}{v_j} \in \frac{1}{v_j}\mathbb{Z}.$$
   Since $v_j < v_i$, the half-widths obey $\frac{\delta}{v_i} < \frac{\delta}{v_j}$, so the entire open arc $I_{v_i, k}$ is contained inside the bad arc of $B_{v_j}$ centered at $\frac{k}{v_i}$, hence $I_{v_i, k} \subset B_{v_j} \subset \bigcup_{r < i} B_{v_r}$. Consequently, $B_{v_i} \setminus \bigcup_{j < i} B_{v_j}$ is covered by the at most $v_i \cdot \rho_{\gcd}(v_i; V_{<i})$ remaining arcs $I_{v_i, k}$ with $b \nmid k$ for all $b \in Q_i(V)$, whose total measure is $2\delta\,\rho_{\gcd}(v_i; V_{<i})$. Because every $b \in \mathcal{G}_i$ divides $v_i$, $\operatorname{lcm}(S) \mid v_i$ for every $S \subset \mathcal{G}_i$, so inclusion-exclusion on $\mathbb{Z}/v_i\mathbb{Z}$ gives the exact rational identity $\rho_{\gcd}(v_i; V_{<i}) = \sum_{S \subset \mathcal{G}_i} \frac{(-1)^{|S|}}{\operatorname{lcm}(S)}$.
2. Summing $\operatorname{meas}\!\left(\bigcup_{i=1}^n B_{v_i}\right) = \sum_{i=1}^n \operatorname{meas}\!\left(B_{v_i} \setminus \bigcup_{j < i} B_{v_j}\right) \le 2\delta \sum_{i=1}^n \rho_{\gcd}(v_i; V_{<i})$ and taking complements gives (2). If $V$ is divisor-closed, then for every prime $p \mid v_i$, $v_i / p \in V_{<i}$, so $p \in Q_i(V)$ and $\mathcal{G}_i$ equals the set of prime factors of $v_i$, giving $\rho_{\gcd}(v_i; V_{<i}) = \prod_{p \mid v_i}(1 - \frac{1}{p}) = \frac{\varphi(v_i)}{v_i}$. $\square$

---

## 4. Theorems 3A, 3B, 3C, & 4: Infinite All-$n$ Analytic Families & Adversarial Tails (`HYPOTHESIS`)

### Theorem 3A (Universal Divisor Lattice Theorem)
For **every** positive integer $N = \prod_{p^e \| N} p^e$ satisfying
$$\prod_{p^e \| N} \left(1 - \frac{e}{p(e + 1)}\right) \le \frac{1}{2}$$
— in particular, **every multiple of $48$, every multiple of $60$, every multiple of $72$**, and every odd multiple of $3^4 \cdot 5^3 \cdot 7^2 \cdot 11^2 \cdot 13^2 \cdot 17$ — the divisor speed set $D(N) := \{d \ge 1 : d \mid N\}$ ($n = \tau(N)$) satisfies full LRC unconditionally:
$$g\!\left(D(N);\; \frac{1}{\tau(N) + 1}\right) \ge 1 - \frac{2\tau(N)}{\tau(N) + 1}\prod_{p^e \| N}\left(1 - \frac{e}{p(e + 1)}\right) \ge \frac{1}{\tau(N) + 1} > 0.$$

**Proof.** $D(N)$ is divisor-closed, and $\frac{\varphi(d)}{d}$ is multiplicative on $D(N) = \prod_{p^e \| N} \{1, p, \dots, p^e\}$. On each prime-power factor $\{1, p, \dots, p^e\}$, the average of $\frac{\varphi(p^j)}{p^j}$ is $\frac{1 + e(1 - 1/p)}{e + 1} = 1 - \frac{e}{p(e + 1)}$. Applying Theorem 2 gives the bound. At $N = 48 = 2^4 \cdot 3$: $\frac{3}{5}\cdot\frac{5}{6} = \frac{1}{2}$; at $N = 60 = 2^2 \cdot 3 \cdot 5$: $\frac{2}{3}\cdot\frac{5}{6}\cdot\frac{9}{10} = \frac{1}{2}$; at $N = 72 = 2^3 \cdot 3^2$: $\frac{5}{8}\cdot\frac{7}{9} = \frac{35}{72} < \frac{1}{2}$; since every extra prime factor or higher exponent strictly lowers $1 - \frac{e}{p(e+1)}$, all multiples of $48$, $60$, or $72$ satisfy the condition. $\square$

### Theorem 3B (All-$X \ge 18$ Complete $3$-Smooth Theorem — Zero $X_0$ Gap!)
For **every** real number $X \ge 18$, let $\Psi(X, 3) := \{2^a 3^b \le X : a, b \in \mathbb{Z}_{\ge 0}\}$ and $n := |\Psi(X, 3)|$. Setting $A := \lfloor \log_2 X \rfloor$ and $B := \lfloor \log_3 X \rfloor$, we have the exact identity
$$\sum_{v \in \Psi(X, 3)} \frac{\varphi(v)}{v} = \frac{n + 2}{3} + \frac{1}{6} A + \frac{1}{3} B < \frac{n + 1}{2},$$
and hence $g\!\left(\Psi(X, 3);\, \frac{1}{n + 1}\right) > 0$ for **all** $X \ge 18$ (sharp at $X = 17$, where equality fails).

**Proof.** Partition $\Psi(X, 3)$ into $\{1\}$ (size $1$, $\frac{\varphi}{v} = 1$), $\{2^a : 1 \le a \le A\}$ (size $A$, $\frac{\varphi}{v} = \frac{1}{2}$), $\{3^b : 1 \le b \le B\}$ (size $B$, $\frac{\varphi}{v} = \frac{2}{3}$), and the interior set $\{(a, b) \in \mathbb{Z}_{\ge 1}^2 : 2^a 3^b \le X\}$ of size $P = n - 1 - A - B$ ($\frac{\varphi}{v} = \frac{1}{3}$). Summing gives $1 + \frac{1}{2}A + \frac{2}{3}B + \frac{1}{3}(n - 1 - A - B) = \frac{n+2}{3} + \frac{1}{6}A + \frac{1}{3}B$. This is $< \frac{n+1}{2}$ iff $A + 2B + 1 < n = 1 + A + B + P \iff P > B$.
- For $18 \le X < 27$: $B = 2$, and $\{6, 12, 18\} \subset \Psi(X, 3)$ gives $P \ge 3 > 2 = B$.
- For $X \ge 27$ ($B \ge 3$): for each $1 \le b \le B - 1$, $2 \cdot 3^b < 3^{b+1} \le 3^B \le X$ gives $B - 1$ pairs $(1, b)$; additionally $(2, 1) = 12 \le 27 \le X$ and $(3, 1) = 24 \le 27 \le X$ give $2$ extra pairs with $a \ge 2$, yielding $P \ge (B - 1) + 2 = B + 1 > B$. Applying Theorem 2 completes the proof. $\square$

### Theorem 3C (General $\mathcal{P}$-Smooth Asymptotic Theorem)
Let $\mathcal{P}$ be any finite set of primes satisfying $\prod_{p \in \mathcal{P}} \left(1 - \frac{1}{p}\right) < \frac{1}{2}$ (every $\mathcal{P} \ni 2$ with $|\mathcal{P}| \ge 2$, and also odd-only sets such as $\{3, 5, 7, 11, 13, 17\}$). Then for $\Psi(X, \mathcal{P}) := \{v \le X : p \mid v \implies p \in \mathcal{P}\}$,
$$\lim_{X \to \infty} \frac{1}{|\Psi(X, \mathcal{P})|} \sum_{v \in \Psi(X, \mathcal{P})} \frac{\varphi(v)}{v} = \prod_{p \in \mathcal{P}}\left(1 - \frac{1}{p}\right) < \frac{1}{2},$$
and hence $g\!\left(\Psi(X, \mathcal{P});\, \frac{1}{|\Psi(X, \mathcal{P})| + 1}\right) \ge 1 - 2\prod_{p \in \mathcal{P}}(1 - \frac{1}{p}) - o(1) > 0$ for all sufficiently large $X$.

**Proof.** Expanding $\frac{\varphi(v)}{v} = \sum_{d \mid v} \frac{\mu(d)}{d}$ and swapping sums over squarefree $d \mid \prod_{p \in \mathcal{P}} p$ gives $\sum_{v \in \Psi(X, \mathcal{P})} \frac{\varphi(v)}{v} = \sum_{d \mid \prod \mathcal{P}} \frac{\mu(d)}{d}\, |\Psi(X/d, \mathcal{P})|$. Because $|\Psi(X, \mathcal{P})| = \bigl(1 + o(1)\bigr)\frac{(\log X)^{|\mathcal{P}|}}{|\mathcal{P}|! \prod_{p \in \mathcal{P}} \log p}$, each ratio $|\Psi(X/d, \mathcal{P})| / |\Psi(X, \mathcal{P})| \to 1$ as $X \to \infty$, yielding $\sum_{d \mid \prod \mathcal{P}} \frac{\mu(d)}{d} = \prod_{p \in \mathcal{P}}(1 - \frac{1}{p})$. Apply Theorem 2. $\square$

### Theorem 4 (Hybrid Smooth-Core + Arbitrary Adversarial Tail Theorem)
Let $V = V_{\mathrm{core}} \sqcup V_{\mathrm{arb}} \subset \mathbb{Z}_{>0}$ where $|V_{\mathrm{core}}| = m_1$, $S_{\mathrm{core}} := \sum_{i=1}^{m_1} \rho_{\gcd}(u_i; V_{\mathrm{core}, <i})$, and $V_{\mathrm{arb}}$ is **any** set of $m_2$ arbitrary positive integers (unbounded height, arbitrary primes, arbitrary Bohr clusters, zero scale gap). Whenever
$$m_2 < m_1 + 1 - 2 S_{\mathrm{core}},$$
full LRC holds unconditionally with
$$g\!\left(V;\, \frac{1}{m_1 + m_2 + 1}\right) \ge 1 - \frac{2(S_{\mathrm{core}} + m_2)}{m_1 + m_2 + 1} > 0.$$

**Proof.** By Theorem 2 on $V_{\mathrm{core}}$, $\operatorname{meas}(\bigcup_{u \in V_{\mathrm{core}}} B_u) \le \frac{2 S_{\mathrm{core}}}{m_1 + m_2 + 1}$, while $\operatorname{meas}(\bigcup_{v \in V_{\mathrm{arb}}} B_v) \le \frac{2 m_2}{m_1 + m_2 + 1}$ unconditionally. Adding gives $\operatorname{meas}(\bigcup_{v \in V} B_v) \le \frac{2(S_{\mathrm{core}} + m_2)}{m_1 + m_2 + 1} < 1 \iff m_2 < m_1 + 1 - 2 S_{\mathrm{core}}$. $\square$

---

## 5. Reproduced 100% Pure-`Fraction` Certificates (`REPRODUCED`)

Running `python3 -W error research/dec18-gcd-arc-swallowing-totient-bbmst-and-smooth-lrc/check_gcd_arc_swallowing_totient_bbmst_and_smooth_lrc.py` certifies all `6/6` checks in **`1.25s`** with zero floating-point trust (alongside `25/25` repo unit tests in `1.355s`):

| Check | Result Certified | Exact Verified Output |
|---|---|---|
| **Check 1** (Thm 1) | Exact closed-form pairwise covariance & $a$-cancellation | `264/264` pairs exact (`pos=191, neg=57, zero=16`) |
| **Check 2** (Thm 2) | Step-by-step & global arc-swallowing vs. exact Lebesgue measure | `D(60)`: LB `0.07692 <= 0.21026`; `D(120)`: `0.11765 <= 0.23529`; **Gapped 7-smooth (`X=500`, 25% del)**: `0.02407 <= 0.25860` |
| **Check 3** (Thm 3A–3B) | Multiples of `48, 60, 72` + ALL `92` 3-smooth jumps `18 <= X <= 100,000` | `N=907,200` (`n=210`): `g >= 0.3287`; `Psi(100000, 3)` (`n=101`): `g >= 0.2092` (sharp at `X=17`) |
| **Check 4** (Thm 3C) | `5..13`-smooth, `{2,7}`-smooth, odd-only `D(N)`, & gapped `7`-smooth | `5`-smooth: `g >= 0.1951`; `7`-smooth: `0.1865`; `11`-smooth: `0.1629`; `13`-smooth: `0.1383`; `{2,7}`: `0.0102`; odd-only (`n=1080`): `0.0252`; gapped `7`-smooth (`n=106`): `0.0657` |
| **Check 5** (Thm 4) | `7`-smooth core (`m1=187`) + `35` adversarial speeds (Zone-2 Bohr `q=223` + up to `10^100+23`) | 1-line analytic proof: `g(V; 1/223) >= 0.000299 > 0`; explicit witness `t = 43/227` verified across all `222` runners! |

---

## 6. Honest Exact Boundaries (`OPEN QUESTION`, Check 6)

1. **Wills $\{1..n\}$ (Check 6A):** $\frac{1}{n}\sum_{i=1}^n \frac{\varphi(i)}{i} \to \frac{6}{\pi^2} \approx 0.6079 > \frac{1}{2}$ (verified at $n = 100$: `ub = 1.2046`, $n = 500$: `ub = 1.2144`), honestly unable to beat $1$ because $g(\text{Wills}; \frac{1}{n+1}) = 0$.
2. **Pairwise-Coprime Primes (Check 6B):** On the first 100 primes, $\rho_{\gcd}(p_i; V_{<i}) = 1 - \frac{1}{p_i}$, giving `ub = 1.9385 > 1`. Low-GCD / coprime speed sets remain governed by multi-stage BBMST sequential distortion (PR #86, which certified `E = 0.96157 < 1` on the first 100 primes) and Equal-Leverage scaling (PR #87).
3. **Poliakova Shift-Breaking on `D(60)` (Check 6C):** Shifting the even speeds of `D(60)` by half-periods (`s = 1/2`) destroys common-start arc swallowing and raises the exact covered measure from `0.7897` to `0.8872` — confirming directly that Theorem 2's power comes strictly from common start $s_i = 0$, legitimately crossing Poliakova's Shift-Invariance Barrier (`arXiv:2609.23952`).

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-gcd-arc-swallowing-totient-bbmst-and-smooth-lrc/check_gcd_arc_swallowing_totient_bbmst_and_smooth_lrc.py
python3 -m unittest discover -s tests
```
