# Exact Bernoulli Syzygy-Line Decomposition, $\pi$-Free 2D Integration-by-Parts Residuals, and Explicit Lonely Runner Theorems with Schur Triples and 3-APs

- **Date:** December 13, 2026
- **Claim status:**
  - Theorems 1–4: `HYPOTHESIS` (complete analytic proofs presented here as proof candidates awaiting independent human review).
  - Exact rational/integer verifications in [`check_bernoulli_syzygy_lines_and_schur_lrc.py`](check_bernoulli_syzygy_lines_and_schur_lrc.py): `REPRODUCED` / `OBSERVED` (100% pure `fractions.Fraction` and integer arithmetic; zero uncertified floating-point assertions).
  - External literature references (snapshot as of December 13, 2026): `LITERATURE`.
- **Convention:** Throughout this note, $n$ denotes the number of moving runners with distinct positive integer speeds $V = \{v_1, \dots, v_n\}$ relative to a stationary reference runner at speed $0$. In the repository's total-runner convention ($N$ total runners, $k = N - 1$ moving runners), $n = k = N - 1$, and the full Lonely Runner Conjecture (LRC) threshold is $\delta_0 = \frac{1}{n + 1} = \frac{1}{N}$. All runners start at $0 \in \mathbb{T} := \mathbb{R}/\mathbb{Z}$.

---

## Motivation and Problem Statement

Recent syzygy-based LRC results (including Bedert, *arXiv:2511.16636*, Nov 2025, which requires full $2$-dissociativity forbidding every nontrivial relation $\sum c_i v_i = 0$ with $c_i \in \{-2, -1, 0, 1, 2\}$, as well as PRs #25–#28 on this branch) either forbid **all** low-height 3-body linear relations uniformly ($\Lambda_3(V) \ge H_3$) or isolate low-height relations strictly inside structured blocks. In particular, the presence of even a single **Schur triple** $v_1 + v_2 = v_3$ ($\Lambda_3(V) = 1$) or **3-term arithmetic progression (3-AP)** $v_1 + v_2 = 2 v_3$ ($\Lambda_3(V) = 2$) breaks $2$-dissociativity and makes uniform $\Lambda_3$ bounds inapplicable.

Combining the universal zero-$C_2$ sieve $Q_{m^*}$ from PR #26 (which eliminates all 2-body correlations identically and leaves only the 3-body centered cumulant sum $T_3(V; \delta) := \sum_{\text{distinct } i,j,k} \mathbb{E}[Y_i Y_j Y_k]$) with an **exact decomposition** of each individual 3-body cumulant $\mathbb{E}[Y_{v_1} Y_{v_2} Y_{v_3}]$ along its dominant 1D syzygy line $\mathbb{Z}\vec{k}$ yields four results:

1. **Theorem 1 (`HYPOTHESIS`):** An exact closed-form evaluation of the 1D syzygy-line cumulant $T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)$ in terms of the third Bernoulli polynomial $B_3$, its unified Heron-like algebraic simplification when $(|k_1| + |k_2| + |k_3|)\delta \le 1$, a 4-line $\pi$-free proof that the Schur triple $(1, 1, 1)$ is the **unique unconditional global maximizer** for all $\delta \in (0, \frac{1}{5}]$, and an exact **negative-cumulant sign flip** whenever $\max |k_i| \ge \frac{1}{2\delta}$ (where a low-height syzygy actively *helps* the sieve!).
2. **Theorem 2 (`HYPOTHESIS`):** An exact, $\pi$-free, 2D integration-by-parts (Brion–Green) bound on the off-line residual $|T_3(v_1, v_2, v_3; \delta) - T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)|$ valid for **every** reduced triple and every $\delta \in (0, 1/2)$, with exact $\pi^2$ cancellation via $\sum_{\ell \ne 0} \frac{1}{\pi^2 \ell^2} = \frac{1}{3}$.
3. **Theorem 3 (`HYPOTHESIS`):** Explicit **full LRC** ($\mathrm{ML}(V) > \frac{1}{n + 1}$ for all $n \ge 12$) in the presence of up to $\lfloor n/4 \rfloor$ Schur triples $v_1 + v_2 = v_3$ (or up to $\lfloor n/3 \rfloor$ 3-APs $v_1 + v_2 = 2 v_3$) — hence $\Lambda_3(V) = 1$, non-$2$-dissociated, and with **zero** restrictions on pairwise GCDs ($\Lambda_2$) or on $r \ge 4$-body relations — plus explicit **linear-scale LRC** ($\mathrm{ML}(V) > \frac{3}{4n}, \frac{4}{5n}, \frac{9}{10n}$, well past $\frac{1}{\sqrt{2}\,n}$) tolerating **quadratically many** $\Omega(n^2)$ Schur triples.
4. **Theorem 4 (`HYPOTHESIS`):** Sharp asymptotic Schur and 3-AP capacities of $Q_{m^*}$ ($\frac{4}{9} n$ Schur triples and $\frac{2}{3} n$ 3-APs at full LRC; $\frac{(1 - \alpha)(2\alpha^2 + 5\alpha + 1)}{18\alpha^2} n^2$ Schur triples at $\delta = \frac{\alpha}{n}$), together with live exact sweep-line full-LRC certifications $Q_{m^*}(N_{1/(n+1)}) > 0$ on six concrete non-$2$-dissociated speed sets containing explicit Schur triples and 3-APs.

---

## Notation

For $\delta \in (0, 1/2)$ and $v \in \mathbb{Z}_{>0}$, define $B(v; \delta) := \{x \in \mathbb{T} : \|v x\| < \delta\}$ (where $\|t\| := \min_{m \in \mathbb{Z}} |t - m|$), $X_v(x) := \mathbf{1}_{B(v; \delta)}(x)$, $p := 2\delta$, and the centered indicator $Y_v(x) := X_v(x) - 2\delta = Y(v x)$, where $Y(\theta) := \mathbf{1}_{(-\delta, \delta)}(\theta) - 2\delta$ on $\mathbb{T}$. Its Fourier coefficients are
$$
\widehat{Y}(0) = 0, \qquad \widehat{Y}(m) = \frac{\sin(2\pi m \delta)}{\pi m} \qquad (m \in \mathbb{Z} \setminus \{0\}).
$$
For three distinct positive integers $v_1, v_2, v_3$, define the centered 3-body cumulant
$$
T_3(v_1, v_2, v_3;\; \delta) := \int_{\mathbb{T}} Y(v_1 x)\, Y(v_2 x)\, Y(v_3 x)\, dx,
$$
and for a speed set $V = \{v_1, \dots, v_n\}$, set $N_\delta(x) := \sum_{i=1}^n X_{v_i}(x)$, $g(\delta) := \mu(\{x \in \mathbb{T} : N_\delta(x) = 0\})$, and $T_3(V; \delta) := \sum_{\text{distinct } i,j,k} T_3(v_i, v_j, v_k; \delta) = 6 \sum_{i < j < k} T_3(v_i, v_j, v_k; \delta)$. Let $R(v_1, v_2, v_3) := \min\{\|\vec{k}\|_\infty : \vec{k} \in \mathbb{Z}^3 \setminus \{0\},\; k_1 v_1 + k_2 v_2 + k_3 v_3 = 0\}$ denote the 3-body linear syzygy height. Let $B_3(t) := t^3 - \frac{3}{2} t^2 + \frac{1}{2} t$ denote the third Bernoulli polynomial, and $\{x\} := x - \lfloor x \rfloor \in [0, 1)$.

---

## Theorem 1 (`HYPOTHESIS`): Exact $B_3$ Syzygy-Line Formula, Heron Simplification, Unconditional Schur Maximality, and Negative Sign Flip

Let $\vec{k} = (k_1, k_2, k_3) \in (\mathbb{Z} \setminus \{0\})^3$ with sorted magnitudes $1 \le a \le b \le c$ ($\{a, b, c\} = \{|k_1|, |k_2|, |k_3|\}$), and let $\delta \in (0, 1/2)$. Define the 1D syzygy-line cumulant
$$
T_3^{\mathrm{line}}(k_1, k_2, k_3;\; \delta) \;:=\; \sum_{m \in \mathbb{Z} \setminus \{0\}} \prod_{i=1}^3 \widehat{Y}(m k_i) \;=\; \sum_{m \ne 0} \prod_{i=1}^3 \frac{\sin(2\pi m k_i \delta)}{\pi m k_i}.
$$
Then:

1. **Exact $B_3$ identity (all $\delta \in (0, 1/2)$).** $T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta) = T_3^{\mathrm{line}}(a, b, c; \delta)$ is invariant under sign flips and permutations of $(k_1, k_2, k_3)$, and equals
   $$
   T_3^{\mathrm{line}}(k_1, k_2, k_3;\; \delta) = \frac{1}{3 k_1 k_2 k_3} \Big[ B_3\big(\{(k_1 + k_2 - k_3)\delta\}\big) + B_3\big(\{(k_2 + k_3 - k_1)\delta\}\big) + B_3\big(\{(k_3 + k_1 - k_2)\delta\}\big) - B_3\big(\{(k_1 + k_2 + k_3)\delta\}\big) \Big].
   $$
2. **Exact unified Heron-like formula.** Whenever $(a + b + c)\delta \le 1$,
   $$
   T_3^{\mathrm{line}}(a, b, c;\; \delta) = \frac{4 a b - \big((a + b - c)_+\big)^2}{a b c}\, \delta^2 - 8\delta^3,
   $$
   where $u_+ := \max(u, 0)$. In particular:
   - **Schur triple $(1, 1, 1)$** ($v_1 + v_2 = v_3$, valid for $\delta \le 1/3$): $T_3^{\mathrm{line}}(1, 1, 1; \delta) = 3\delta^2 - 8\delta^3$.
   - **3-AP $(1, 1, 2)$** ($v_1 + v_2 = 2 v_3$, valid for $\delta \le 1/4$): $T_3^{\mathrm{line}}(1, 1, 2; \delta) = 2\delta^2 - 8\delta^3$.
   - **Non-triangle regime ($a + b \le c$):** $T_3^{\mathrm{line}}(a, b, c; \delta) = \frac{4}{c}\delta^2 - 8\delta^3$, independent of $a$ and $b$.
3. **Negative-cumulant sign flip.** Whenever $(a + b + c)\delta \le 1$ and $c \ge \frac{1}{2\delta}$, we have $T_3^{\mathrm{line}}(a, b, c; \delta) \le 0$ (strictly negative whenever $c > \frac{1}{2\delta}$ or $a + b > c$).
4. **Global $\pi$-free and $\delta$-independent bounds.** For **all** $1 \le a \le b \le c$ and **all** $\delta \in (0, 1/2)$,
   $$
   \big|T_3^{\mathrm{line}}(a, b, c;\; \delta)\big| \;\le\; \min\!\left(\frac{2\delta}{3 b c},\;\; \frac{1}{9\sqrt{3}\, a b c}\right), \qquad \text{with } \frac{1}{9\sqrt{3}} < \frac{1}{15}.
   $$
5. **Unconditional global Schur maximality.** For **every** $\delta \in (0, \frac{1}{5}]$ (covering full LRC $\delta = \frac{1}{n + 1}$ for every $n \ge 4$), the Schur triple $(a, b, c) = (1, 1, 1)$ is the **unique global maximizer** of $T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)$ over **all** $(k_1, k_2, k_3) \in (\mathbb{Z} \setminus \{0\})^3$, with no $(a + b + c)\delta \le 1$ hypothesis required.

### Proof of Theorem 1

**Part 1.** Since $\frac{\sin(2\pi m (-k)\delta)}{\pi m (-k)} = \frac{\sin(2\pi m k \delta)}{\pi m k}$ is even in $k$, $T_3^{\mathrm{line}}$ depends only on $\{|k_1|, |k_2|, |k_3|\} = \{a, b, c\}$. Because the summand is even in $m$,
$$
T_3^{\mathrm{line}}(k_1, k_2, k_3;\; \delta) = \frac{2}{k_1 k_2 k_3} \sum_{m=1}^\infty \frac{\sin(2\pi m k_1 \delta)\sin(2\pi m k_2 \delta)\sin(2\pi m k_3 \delta)}{\pi^3 m^3}.
$$
Using the trigonometric identity $4 \sin A \sin B \sin C = \sin(A + B - C) + \sin(B + C - A) + \sin(C + A - B) - \sin(A + B + C)$ together with the classical Bernoulli Fourier series (uniformly convergent on $\mathbb{R}$, since $B_3(0) = B_3(1) = 0$)
$$
\sum_{m=1}^\infty \frac{\sin(2\pi m x)}{\pi^3 m^3} = \frac{2}{3} B_3(\{x\}) \qquad (\forall\, x \in \mathbb{R})
$$
immediately yields $\frac{2}{4 k_1 k_2 k_3} \cdot \frac{2}{3} [\cdots] = \frac{1}{3 k_1 k_2 k_3}[\cdots]$.

**Part 2.** Set $x := a\delta$, $y := b\delta$, $z := c\delta$, and $s := x + y + z \in (0, 1]$. Then $t_4 := s \in (0, 1]$, $t_2 := s - 2x \in (0, 1)$, and $t_3 := s - 2y \in (0, 1)$, so $B_3(\{t_j\}) = B_3(t_j)$ for $j \in \{2, 3, 4\}$ (using $B_3(1) = B_3(0) = 0$ if $s = 1$). Also $t_1 := s - 2z = (a + b - c)\delta \in (-1, 1)$.

*Case 1 ($a + b \ge c$):* Here $t_1 \in [0, 1)$, so $B_3(\{t_1\}) = B_3(t_1)$. Expanding $B_3(t) = t^3 - \frac{3}{2} t^2 + \frac{1}{2} t$ directly gives:
- $t_1 + t_2 + t_3 - t_4 = (3s - 2s) - s = 0$;
- $t_1^2 + t_2^2 + t_3^2 - t_4^2 = -2s^2 + 4(x^2 + y^2 + z^2) = 2\big((x + y - z)^2 - 4xy\big)$;
- $t_1^3 + t_2^3 + t_3^3 - t_4^3 = -4s^3 + 12s(x^2 + y^2 + z^2) - 8(x^3 + y^3 + z^3) = -24 x y z$.

Hence $B_3(t_1) + B_3(t_2) + B_3(t_3) - B_3(t_4) = 3\big(4xy - (x + y - z)^2\big) - 24 x y z$, and dividing by $3 a b c$ gives $\frac{4ab - (a + b - c)^2}{a b c}\delta^2 - 8\delta^3$.

*Case 2 ($a + b < c$):* Here $t_1 \in (-1, 0)$, so $\{t_1\} = 1 + t_1$. By direct algebra,
$$
B_3(1 + u) - B_3(u) = (3u^2 + 3u + 1) - \frac{3}{2}(2u + 1) + \frac{1}{2} = 3 u^2 \qquad (\forall\, u \in \mathbb{R}).
$$
Adding $3 t_1^2 = 3(a + b - c)^2 \delta^2$ to the Case 1 numerator cancels $-3(a + b - c)^2 \delta^2$ identically, leaving $\frac{4ab}{a b c}\delta^2 - 8\delta^3 = \frac{4}{c}\delta^2 - 8\delta^3$. Both cases unify into $\frac{4ab - ((a + b - c)_+)^2}{a b c}\delta^2 - 8\delta^3$.

**Part 3.** From Part 2, $T_3^{\mathrm{line}}(a, b, c; \delta) \le \frac{4}{c}\delta^2 - 8\delta^3 = \frac{4\delta^2}{c}(1 - 2 c \delta) \le 0$ whenever $c \ge \frac{1}{2\delta}$, with strict inequality unless $c = \frac{1}{2\delta}$ and $a + b \le c$.

**Part 4.** On $[0, 1]$, $B_3'(t) = 3t^2 - 3t + \frac{1}{2}$ vanishes at $t = \frac{1}{2} \pm \frac{1}{2\sqrt{3}}$, where $|B_3(t)| = \frac{1}{12\sqrt{3}}$, so $|B_3(t_1) + B_3(t_2) + B_3(t_3) - B_3(t_4)| \le \frac{4}{12\sqrt{3}} = \frac{1}{3\sqrt{3}}$; dividing by $3 a b c$ yields $\frac{1}{9\sqrt{3}\, a b c}$, and $15^2 = 225 < 243 = 3 \cdot 9^2$ certifies $\frac{1}{9\sqrt{3}} < \frac{1}{15}$. For the $\pi$-free bound, use $|\widehat{Y}(m a)| \le 2\delta$ (as $|\sin u| \le |u|$), $|\widehat{Y}(m b)| \le \frac{1}{\pi |m| b}$, $|\widehat{Y}(m c)| \le \frac{1}{\pi |m| c}$, and $\sum_{m \ne 0} \frac{1}{\pi^2 m^2} = \frac{1}{3}$ to get
$$
\big|T_3^{\mathrm{line}}(a, b, c;\; \delta)\big| \le \frac{2\delta}{b c} \sum_{m \ne 0} \frac{1}{\pi^2 m^2} = \frac{2\delta}{3 b c}.
$$

**Part 5.** Let $\delta \in (0, \frac{1}{5}]$, so $3\delta^2 - 8\delta^3 \ge \frac{7}{5}\delta^2$. Take any $(a, b, c) \ne (1, 1, 1)$ with $1 \le a \le b \le c$ (hence $c \ge 2$).
- If $(a + b + c)\delta \le 1$, then by Part 2 the $\delta^2$-coefficient is $\frac{4ab - ((a+b-c)_+)^2}{abc} \le \frac{4}{c} \le 2 < 3$, so $T_3^{\mathrm{line}}(a, b, c; \delta) \le 2\delta^2 - 8\delta^3 < 3\delta^2 - 8\delta^3$.
- If $(a + b + c)\delta > 1$:
  - when $b = 1$ (hence $a = 1$), $c > \frac{1}{\delta} - 2 \ge \frac{3}{5\delta}$, so by Part 4, $T_3^{\mathrm{line}}(a, b, c; \delta) \le \frac{2\delta}{3 c} < \frac{10}{9}\delta^2 < \frac{7}{5}\delta^2 \le 3\delta^2 - 8\delta^3$;
  - when $b \ge 2$, $c \ge \frac{a + b + c}{3} > \frac{1}{3\delta}$, so $b c > \frac{2}{3\delta}$ and by Part 4, $T_3^{\mathrm{line}}(a, b, c; \delta) \le \frac{2\delta}{3 b c} < \delta^2 < \frac{7}{5}\delta^2 \le 3\delta^2 - 8\delta^3$. $\blacksquare$

---

## Theorem 2 (`HYPOTHESIS`): Exact $\pi$-Free 2D Integration-by-Parts (Brion–Green) Residual Bound

Let $v_1, v_2, v_3 \in \mathbb{Z}_{>0}$ be distinct speeds, reduced by $g_{123} := \gcd(v_1, v_2, v_3)$ to $w_i := v_i / g_{123}$ so that $\gcd(w_1, w_2, w_3) = 1$. Let $\vec{k} = (k_1, k_2, k_3) \in (\mathbb{Z} \setminus \{0\})^3$ be any primitive full-support syzygy ($\gcd(k_1, k_2, k_3) = 1$ and $k_1 w_1 + k_2 w_2 + k_3 w_3 = 0$), and set $g_{\min} := \min(\gcd(w_1, w_2), \gcd(w_1, w_3), \gcd(w_2, w_3))$. Then for **every** $\delta \in (0, 1/2)$,
$$
\Big|T_3(v_1, v_2, v_3;\; \delta) - T_3^{\mathrm{line}}(k_1, k_2, k_3;\; \delta)\Big| \;\le\; \frac{\max(2\delta,\; 1 - 2\delta)}{3}\, g_{\min}^2 \left(\frac{k_3^2}{w_1 w_2} + \frac{k_2^2}{w_1 w_3} + \frac{k_1^2}{w_2 w_3}\right).
$$
In particular, for every **Schur triple** $w_1 + w_2 = w_3$ (where $(k_1, k_2, k_3) = (1, 1, -1)$), $\gcd(w_1, w_2) = g_{\min} = 1$ and $\frac{1}{w_1 w_2} + \frac{1}{w_1 w_3} + \frac{1}{w_2 w_3} = \frac{w_3 + w_2 + w_1}{w_1 w_2 w_3} = \frac{2}{w_1 w_2}$ identically, yielding
$$
\Big|T_3(v_1, v_2, v_3;\; \delta) - (3\delta^2 - 8\delta^3)\Big| \;\le\; \frac{2 \max(2\delta,\; 1 - 2\delta)}{3 w_1 w_2} \qquad (\forall\, \delta \in (0, 1/3]).
$$

### Proof of Theorem 2

Since $x \mapsto g_{123} x$ preserves Lebesgue measure on $\mathbb{T}$, we have $T_3(v_1, v_2, v_3; \delta) = T_3(w_1, w_2, w_3; \delta)$. Permute indices $\{1, 2, 3\}$ (preserving both sides of the inequality) so that $d := \gcd(w_1, w_2) = g_{\min}$, and write $w_1 = d u_1$, $w_2 = d u_2$ with $\gcd(u_1, u_2) = 1$. Since $k_1 w_1 + k_2 w_2 + k_3 w_3 = 0$ and $\gcd(d, w_3) = 1$, we have $d \mid k_3$; write $k_3 = d k_3'$ ($k_3' \in \mathbb{Z} \setminus \{0\}$), so that $k_3' w_3 = -(k_1 u_1 + k_2 u_2)$.

**Step 1 (2-torus lift and exact syzygy-line mean).** Because $x \mapsto k_3' x$ preserves Lebesgue measure on $\mathbb{T}$ and $(k_3' w_1, k_3' w_2, k_3' w_3) = (k_3 u_1, k_3 u_2, -k_1 u_1 - k_2 u_2)$,
$$
T_3(w_1, w_2, w_3;\; \delta) = \int_{\mathbb{T}} G(u_1 x, u_2 x)\, dx, \qquad G(\theta_1, \theta_2) := Y(k_3 \theta_1)\, Y(k_3 \theta_2)\, Y(-k_1 \theta_1 - k_2 \theta_2).
$$
Expanding each $Y$ in $L^2(\mathbb{T})$, a mode $(r_1, r_2, r_3) \in (\mathbb{Z} \setminus \{0\})^3$ contributes to $\widehat{G}(0, 0)$ iff $k_3 r_1 = k_1 r_3$ and $k_3 r_2 = k_2 r_3$. Since $\gcd(k_1, k_2, k_3) = 1$, $k_3$ divides $\gcd(k_1, k_2, k_3) r_3 = r_3$, so $(r_1, r_2, r_3) = m(k_1, k_2, k_3)$ ($m \ne 0$) and $\widehat{G}(0, 0) = T_3^{\mathrm{line}}(k_1, k_2, k_3; \delta)$.

Since $\gcd(u_1, u_2) = 1$, the characters $(n_1, n_2) \in \mathbb{Z}^2$ orthogonal to $(u_1, u_2)$ are precisely $(n_1, n_2) = (\ell u_2, -\ell u_1)$ ($\ell \in \mathbb{Z}$). For any 2D mollifier $\rho_\varepsilon \ge 0$ with $0 \le \widehat{\rho_\varepsilon} \le 1$ and $\widehat{\rho_\varepsilon} \to 1$, the discontinuity lines of $G$ are transverse to $(u_1, u_2)$ (since $k_3 u_1, k_3 u_2, k_1 u_1 + k_2 u_2$ are all nonzero), so $\int_{\mathbb{T}} (G * \rho_\varepsilon)(u_1 x, u_2 x)\, dx \to \int_{\mathbb{T}} G(u_1 x, u_2 x)\, dx$. Once we prove $|\widehat{G}(\ell u_2, -\ell u_1)| = O(\ell^{-2})$ below, dominated convergence yields
$$
T_3(w_1, w_2, w_3;\; \delta) - T_3^{\mathrm{line}}(k_1, k_2, k_3;\; \delta) = \sum_{\ell \in \mathbb{Z} \setminus \{0\}} \widehat{G}(\ell u_2, -\ell u_1).
$$

**Step 2 (Exact 2D integration by parts and vertex cancellation).** Fix $\ell \ne 0$, set $(n_1, n_2) := (\ell u_2, -\ell u_1) = (\ell w_2/d, -\ell w_1/d)$, and note that
$$
k_2 n_1 - k_1 n_2 = \ell (k_2 u_2 + k_1 u_1) = -\ell k_3' w_3 = -\ell \frac{k_3 w_3}{d} \ne 0.
$$
By continuity in $(\delta_1, \delta_2, \delta_3) \to (\delta, \delta, \delta)$ (where $G_{\delta_1, \delta_2, \delta_3}(\theta_1, \theta_2) := Y_{\delta_1}(k_3 \theta_1) Y_{\delta_2}(k_3 \theta_2) Y_{\delta_3}(-k_1 \theta_1 - k_2 \theta_2)$), we may assume the three line families $L_1 = \{k_3 \theta_1 \equiv \pm\delta_1\}$, $L_2 = \{k_3 \theta_2 \equiv \pm\delta_2\}$, $L_3 = \{-k_1 \theta_1 - k_2 \theta_2 \equiv \pm\delta_3\}$ have no triple intersections on $\mathbb{T}^2$, and set $M := \max_i \max(2\delta_i, 1 - 2\delta_i)$ so $|Y_{\delta_i}| \le M$ everywhere.

Integrate $\widehat{G}(n_1, n_2) = \iint_{\mathbb{T}^2} G(\theta_1, \theta_2) e^{-2\pi i (n_1 \theta_1 + n_2 \theta_2)}\, d\theta_1 d\theta_2$ by parts first in $\theta_2$ (dividing by $2\pi i n_2$). Because $Y_{\delta_i}(a\theta + c)$ jumps by $+\sigma \mathrm{sgn}(a)$ at $a\theta + c \equiv -\sigma \delta_i \pmod 1$ ($\sigma \in \{+1, -1\}$), the distributional $\theta_2$-derivative splits cleanly into jumps on $L_2$ (Term I) and jumps on $L_3$ (Term II):

- **Term I (along $L_2$):** There are $2|k_3|$ horizontal circles $k_3 \theta_2 \equiv -\sigma_2 \delta_2$ (jump $\sigma_2 \mathrm{sgn}(k_3)$). Integrating each 1D $\theta_1$-integral by parts (dividing by $2\pi i n_1$) produces jumps at:
  1. $L_1 \cap L_2$ ($4 k_3^2$ vertices), each with prefactor $\frac{-1}{4\pi^2 n_1 n_2}$ and amplitude $|Y_{\delta_3}| \le M$, contributing at most
     $$
     4 k_3^2 \cdot \frac{M}{4\pi^2 |n_1 n_2|} = \frac{M}{\pi^2} \frac{k_3^2}{|n_1 n_2|} = \frac{M d^2}{\pi^2 \ell^2} \frac{k_3^2}{w_1 w_2};
     $$
  2. $L_2 \cap L_3$ ($4 |k_1 k_3|$ vertices), where the jump product at $k_3 \theta_2 \equiv -\sigma_2 \delta_2$ and $-k_1 \theta_1 - k_2 \theta_2 \equiv -\sigma_3 \delta_3$ is $(\sigma_2 \mathrm{sgn}(k_3))(-\sigma_3 \mathrm{sgn}(k_1)) = -\sigma_2 \sigma_3 \mathrm{sgn}(k_1 k_3)$, giving coefficient $+\frac{\sigma_2 \sigma_3 \mathrm{sgn}(k_1 k_3)}{4\pi^2 n_1 n_2} Y_{\delta_1}(k_3 \theta_1) e^{-2\pi i(n_1 \theta_1 + n_2 \theta_2)}$.

- **Term II (along $L_3$):** On $-k_1 \theta_1 - k_2 \theta_2 \equiv -\sigma_3 \delta_3$, the jump in $\theta_2$ is $-\sigma_3 \mathrm{sgn}(k_2)$ and $\theta_2(\theta_1) = \frac{-k_1 \theta_1 + \sigma_3 \delta_3 + j}{k_2}$ ($j = 0, \dots, |k_2| - 1$). Summing over $j$ gives a $1$-periodic $\theta_1$-integral with phase frequency $n_1 - \frac{k_1}{k_2} n_2 = \frac{k_2 n_1 - k_1 n_2}{k_2}$. Integrating by parts in $\theta_1$ divides by $2\pi i \frac{k_2 n_1 - k_1 n_2}{k_2}$, giving total prefactor $\frac{-k_2}{4\pi^2 n_2(k_2 n_1 - k_1 n_2)}$, and produces jumps at:
  1. $L_1 \cap L_3$ ($4 |k_2 k_3|$ vertices), each with amplitude $|Y_{\delta_2}| \le M$, contributing at most
     $$
     4 |k_2 k_3| \cdot \frac{|k_2| M}{4\pi^2 |n_2| |k_2 n_1 - k_1 n_2|} = \frac{M}{\pi^2} \frac{k_2^2 |k_3|}{|\ell| \frac{w_1}{d} \cdot |\ell| \frac{|k_3| w_3}{d}} = \frac{M d^2}{\pi^2 \ell^2} \frac{k_2^2}{w_1 w_3};
     $$
  2. $L_2 \cap L_3$ ($4 |k_1 k_3|$ vertices), where $k_3 \theta_2(\theta_1)$ has $\theta_1$-slope $-k_1 k_3 / k_2$, so its jump is $-\sigma_2 \mathrm{sgn}(k_1 k_2 k_3)$. The jump product $(-\sigma_3 \mathrm{sgn}(k_2))(-\sigma_2 \mathrm{sgn}(k_1 k_2 k_3)) = +\sigma_2 \sigma_3 \mathrm{sgn}(k_1 k_3)$ combines with Term I(2) at every vertex of $L_2 \cap L_3$ via the exact identity
     $$
     \frac{1}{n_1 n_2} - \frac{k_2}{n_2(k_2 n_1 - k_1 n_2)} = \frac{-k_1}{n_1(k_2 n_1 - k_1 n_2)}!
     $$
     Hence the combined $L_2 \cap L_3$ contribution is bounded by
     $$
     4 |k_1 k_3| \cdot \frac{|k_1| M}{4\pi^2 |n_1| |k_2 n_1 - k_1 n_2|} = \frac{M}{\pi^2} \frac{k_1^2 |k_3|}{|\ell| \frac{w_2}{d} \cdot |\ell| \frac{|k_3| w_3}{d}} = \frac{M d^2}{\pi^2 \ell^2} \frac{k_1^2}{w_2 w_3}.
     $$

Summing all three vertex families, letting $(\delta_1, \delta_2, \delta_3) \to (\delta, \delta, \delta)$, and summing over $\ell \ne 0$ using $\sum_{\ell \ne 0} \frac{1}{\pi^2 \ell^2} = \frac{1}{3}$ yields the theorem. $\blacksquare$

---

## Theorem 3 (`HYPOTHESIS`): Explicit Full LRC and Linear-Scale LRC in the Presence of Schur Triples and 3-APs

Let $V = \{v_1, \dots, v_n\} \subset \mathbb{Z}_{>0}$ be a set of $n$ distinct moving speeds, and partition the unordered triples $\binom{V}{3} = \mathcal{S} \sqcup \mathcal{G}$ into $S := |\mathcal{S}|$ low-height triples and the remaining triples $\mathcal{G}$ satisfying $R(v_i, v_j, v_k) \ge H_3$ for every $\{v_i, v_j, v_k\} \in \mathcal{G}$. There is **no** restriction on pairwise GCDs ($\Lambda_2(V)$) or on $r \ge 4$-body relations.

1. **Part A1 — Full LRC with up to $\lfloor n/4 \rfloor$ Schur triples (all $n \ge 12$).** Suppose $n \ge 12$, $S \le \lfloor n/4 \rfloor$, every triple $\{v_1, v_2, v_3\} \in \mathcal{S}$ is a Schur triple $w_1 + w_2 = w_3$ (after dividing by $\gcd(v_1, v_2, v_3)$) satisfying $w_1 w_2 \ge 4 n^2$, and $H_3 \ge 45 n^2$. Then $\mathbb{E}[Q_{m^*}(N_{1/(n+1)})] > 0$, and hence **strict full LRC holds**:
   $$
   \mathrm{ML}(V) \;>\; \frac{1}{n + 1} \qquad (\text{even though } \Lambda_3(V) = 1).
   $$
2. **Part A2 — Full LRC with up to $\lfloor n/3 \rfloor$ 3-APs (all $n \ge 12$).** Suppose $n \ge 12$, $S \le \lfloor n/3 \rfloor$, every triple $\{v_1, v_2, v_3\} \in \mathcal{S}$ is a 3-AP $w_1 + w_2 = 2 w_3$ (after dividing by $\gcd(v_1, v_2, v_3)$) with $P_{\min} := \min(w_1 w_2, w_1 w_3, w_2 w_3) \ge 8 n^2$, and $H_3 \ge 30 n^2$. Then $\mathrm{ML}(V) > \frac{1}{n + 1}$.
3. **Part B — Linear-scale LRC past $\frac{1}{\sqrt{2}\,n}$ with quadratically many $\Omega(n^2)$ Schur triples.** Suppose every $\{v_1, v_2, v_3\} \in \mathcal{S}$ is a Schur triple $w_1 + w_2 = w_3$ satisfying $w_1 w_2 \ge 2 n^2$. Then $\mathrm{ML}(V) > \frac{\alpha}{n}$ under each of the following explicit regimes:

| Target $\mathrm{ML}(V) > \frac{\alpha}{n}$ | Valid $n$ | Max Schur triples $S$ | Good-triple height $H_3$ | Smoothing $\eta$ | Certified total vs. remainder |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\alpha = \frac{3}{4}$ | $n \ge 10$ | $\lfloor n^2 / 30 \rfloor$ | $56\, n$ | $1 / 44$ | $0.60084 < 0.60250$ |
| $\alpha = \frac{4}{5}$ | $n \ge 14$ | $\lfloor n^2 / 35 \rfloor$ | $64\, n$ | $1 / 57$ | $0.58293 < 0.58335$ |
| $\alpha = \frac{9}{10}$ | $n \ge 30$ | $\lfloor n^2 / 60 \rfloor$ | $126\, n$ | $1 / 122$ | $0.36807 < 0.36820$ |

*(Remark: By Theorem 1(5), for every $\delta \le 1/5$, every primitive syzygy satisfies $T_3^{\mathrm{line}} \le 3\delta^2 - 8\delta^3$; thus Parts A1 and B also accommodate any mix of up to $S$ arbitrary low-height triples whose Brion–Green residual satisfies the same $\frac{2(1 - 2\delta)}{3 C_{\mathrm{br}} n^2}$ bound.)*

### Proof of Theorem 3

By PR #26 Theorem 2, for every $n \ge 3$ and $\delta \in (0, 1/2)$ with $m^* := 1 + 3(n - 2)\delta$,
$$
g(\delta) \;\ge\; \mathbb{E}[Q_{m^*}(N_\delta)] \;=\; \frac{1}{(m^*)^2} \Big[(m^*)^2 Q_{m^*}^{\mathrm{indep}}(n, \delta) - T_3(V; \delta)\Big],
$$
so $(m^*)^2 Q_{m^*}^{\mathrm{indep}}(n, \delta) > T_3(V; \delta) = 6 \sum_{\mathcal{S}} T_3 + 6 \sum_{\mathcal{G}} T_3$ certifies $g(\delta) > 0$, hence $\mathrm{ML}(V) > \delta$.

**Bound on each good triple $\{v_1, v_2, v_3\} \in \mathcal{G}$ ($R(v_1, v_2, v_3) \ge H_3$).** Note that $R(v_i, v_j) \ge R(v_1, v_2, v_3) \ge H_3$ for all three pairs (any 2-body relation is a 3-body relation with third coordinate $0$). Expand
$$
T_3(v_1, v_2, v_3;\; \delta) = \Big(\mathbb{E}[X_1 X_2 X_3] - (2\delta)^3\Big) - 2\delta\Big(\mathbb{E}[Y_1 Y_2] + \mathbb{E}[Y_1 Y_3] + \mathbb{E}[Y_2 Y_3]\Big).
$$
By PR #25 Theorem 3(2) ($r = 3$, $h = H_3 / 2$, any $\eta \in (0, 1/2]$ with $(1 + \eta)\delta < 1/2$) and PR #25 Theorem 3(1) ($|\mathbb{E}[Y_i Y_j]| \le \frac{2\delta}{R(v_i, v_j)} \le \frac{2\delta}{H_3}$),
$$
T_3(v_1, v_2, v_3;\; \delta) \;\le\; (2\delta)^3 \left[(1 + \eta)^3 \left(1 + \frac{1}{\eta(1 + \eta) \delta^2 H_3^2}\right)^2 - 1\right] + \frac{12\delta^2}{H_3}.
$$
Summing over at most $n(n - 1)(n - 2)$ ordered triples in $\mathcal{G}$ bounds $6 \sum_{\mathcal{G}} T_3$.

**Part A1 (Full LRC, Schur triples).** At $\delta = \frac{1}{n + 1}$, $(m^*)^2 Q_{m^*}^{\mathrm{indep}}(n, \frac{1}{n+1}) = \frac{(n - 1)(8n - 25)}{(n + 1)^3}$ (PR #26 Theorem 2). Each Schur triple contributes $6(3\delta^2 - 8\delta^3) = \frac{6(3n - 5)}{(n + 1)^3}$ on the syzygy line plus at most $6 \cdot \frac{2(1 - 2\delta)}{3 w_1 w_2} = \frac{4(n - 1)}{(n + 1) w_1 w_2} \le \frac{4(n - 1)}{(n + 1) C_{\mathrm{br}} n^2}$ from Theorem 2 (with $C_{\mathrm{br}} = 4$). Multiplying the budget minus the $S \le \frac{n}{4}$ syzygy-line terms by $\frac{(n + 1)^3}{n^2}$ yields the exact normalized remainder
$$
\mathrm{Rem}_{\mathrm{Schur}}(n) := \frac{(n - 1)(8n - 25) - \frac{3n}{2}(3n - 5)}{n^2} = \frac{7 - \frac{51}{n} + \frac{50}{n^2}}{2},
$$
whose derivative $\frac{51n - 100}{2 n^3}$ is strictly positive for all $n \ge 2$, so $\mathrm{Rem}_{\mathrm{Schur}}(n) \ge \mathrm{Rem}_{\mathrm{Schur}}(12) = \frac{223}{144}$ for all $n \ge 12$. Meanwhile, for all $n \ge n_0 = 12$ with $H_3 \ge C_q n^2$ ($C_q = 45$) and $\eta = \frac{1}{k n}$ ($k = 51$):
- The normalized Brion–Green residual is at most $\frac{n}{4} \cdot \frac{4(n - 1)(n + 1)^2}{C_{\mathrm{br}} n^4} = \frac{(n - 1)(n + 1)^2}{C_{\mathrm{br}} n^3}$, which is strictly decreasing for $n \ge 4$ (derivative $-\frac{(n - 3)(n + 1)}{C_{\mathrm{br}} n^4} < 0$), hence $\le \frac{11 \cdot 169}{4 \cdot 1728}$.
- The normalized good-triple 2-body term is at most $\frac{n(n - 1)(n - 2)}{n^2} \cdot \frac{12(n + 1)}{C_q n^2} = \frac{12}{C_q} \cdot \frac{(n - 1)(n - 2)(n + 1)}{n^3} < \frac{12}{C_q}$ (since $(n - 1)(n - 2)(n + 1) = n^3 - 2n^2 - n + 2 < n^3$).
- With $\rho_0 := (\frac{12}{13})^2$ and $B := \frac{k}{C_q^2 \rho_0}$, we have $\eta(1 + \eta)\delta^2 H_3^2 \ge \frac{C_q^2}{k} \frac{n^3}{(n + 1)^2} \ge \frac{n}{B}$, so the normalized good-triple 3-body term is at most $8 n \big[(1 + \frac{1}{k n})^3 (1 + \frac{B}{n})^2 - 1\big]$, a polynomial in $1/n$ with strictly positive coefficients, hence strictly decreasing on $[12, \infty)$.

A single exact `Fraction` evaluation at $n = 12$ certifies $\mathrm{tot} \approx 1.48281 < \frac{223}{144} \approx 1.54861$, proving $g(\frac{1}{n + 1}) > 0$ for all $n \ge 12$.

**Part A2 (Full LRC, 3-APs).** For a reduced 3-AP $w_1 + w_2 = 2 w_3$, $\gcd(w_1, w_3) = \gcd(w_2, w_3) = 1$, so $g_{\min} = 1$ and $\frac{4}{w_1 w_2} + \frac{1}{w_1 w_3} + \frac{1}{w_2 w_3} \le \frac{6}{P_{\min}}$. Thus each 3-AP contributes $6(2\delta^2 - 8\delta^3) = \frac{12(n - 3)}{(n + 1)^3}$ on the line and at most $6 \cdot \frac{1 - 2\delta}{3} \cdot \frac{6}{P_{\min}} = \frac{12(n - 1)}{(n + 1) P_{\min}}$ off the line. For $S \le \frac{n}{3}$, the normalized remainder is $4 - \frac{21}{n} + \frac{25}{n^2}$ (strictly increasing for $n \ge 3$, value $\frac{349}{144}$ at $n = 12$). With $C_q = 30$, $k = 34$, $C_{\mathrm{br}} = 8$, exact `Fraction` evaluation at $n = 12$ certifies $\mathrm{tot} \approx 2.36145 < \frac{349}{144} \approx 2.42361$ for all $n \ge 12$.

**Part B (Linear scale $\delta = \frac{\alpha}{n}$).** Direct algebraic expansion of $B_{\mathrm{lin}}(n, \alpha) := (m^*)^2 Q_{m^*}^{\mathrm{indep}}(n, \frac{\alpha}{n})$ gives the exact quadratic in $x = 1/n$:
$$
B_{\mathrm{lin}}(n, \alpha) = c_0(\alpha) + \frac{c_1(\alpha)}{n} + \frac{c_2(\alpha)}{n^2},
$$
where $c_0(\alpha) = (1 - \alpha)(2\alpha^2 + 5\alpha + 1)$, $c_1(\alpha) = -12\alpha(1 - 2\alpha)(1 + 3\alpha) - 48\alpha^3$, and $c_2(\alpha) = 36\alpha^2(1 - 2\alpha) + 32\alpha^3$. For each listed $(\alpha, n_0)$, exact `Fraction` verification checks $c_1(\alpha) < 0$ and $c_1(\alpha) + \frac{2 c_2(\alpha)}{n_0} < 0$, proving $B_{\mathrm{lin}}(n, \alpha)$ is strictly increasing for all $n \ge n_0$. For $S \le \frac{n^2}{s_0}$ Schur triples with $w_1 w_2 \ge C_{\mathrm{br}} n^2$:
- the syzygy-line sum is at most $6 S \cdot 3\delta^2 \le \frac{18\alpha^2}{s_0}$;
- the Brion–Green residual is at most $S \cdot \frac{4(1 - 2\delta)}{C_{\mathrm{br}} n^2} < \frac{4}{s_0 C_{\mathrm{br}}}$;
- the good-triple 3-body and 2-body sums are bounded uniformly in $n$ by $(2\alpha)^3 \big[(1 + \eta)^3 (1 + \frac{1}{\eta(1 + \eta)\alpha^2 C_3^2})^2 - 1\big]$ and $\frac{12\alpha^2}{C_3}$.

Exact `Fraction` evaluation certifies strict positivity for all three parameter tuples. $\blacksquare$

---

## Theorem 4 (`HYPOTHESIS`): Asymptotic Schur/3-AP Capacities of $Q_{m^*}$ and Live Non-$2$-Dissociated Full-LRC Certifications

1. **Exact asymptotic capacity of $Q_{m^*}$.** Dividing the independent $Q_{m^*}$ budget by the exact per-triple syzygy-line cost $6 T_3^{\mathrm{line}}$ yields the sharp asymptotic limits (as $n \to \infty$ with vanishing residuals):
   - **Full LRC ($\delta = \frac{1}{n + 1}$):**
     $$
     S_{\max}^{\mathrm{Schur}}(n) \sim \frac{(n - 1)(8n - 25)}{6(3n - 5)} \sim \frac{4}{9}\, n, \qquad S_{\max}^{\mathrm{3\text{-}AP}}(n) \sim \frac{(n - 1)(8n - 25)}{6(2n - 6)} \sim \frac{2}{3}\, n.
     $$
   - **Linear scale ($\delta = \frac{\alpha}{n}$, $\alpha \in (0, 1)$):**
     $$
     S_{\max}^{\mathrm{Schur}}(n; \alpha) \sim \frac{(1 - \alpha)(2\alpha^2 + 5\alpha + 1)}{18\alpha^2}\, n^2
     $$
     (explicitly $\frac{47}{324} n^2 \approx 0.145 n^2$ at $\alpha = \frac{3}{4}$, $\frac{157}{1440} n^2 \approx 0.109 n^2$ at $\alpha = \frac{4}{5}$, and $\frac{178}{3645} n^2 \approx 0.0488 n^2$ at $\alpha = \frac{9}{10}$).
2. **Live exact full-LRC certifications on non-$2$-dissociated sets (`REPRODUCED` / `OBSERVED`).** Exact sweep-line evaluation of $\mathbb{E}[Q_{m^*}(N_{1/(n+1)})]$ certifies strict full LRC $\mathrm{ML}(V) > \frac{1}{n + 1}$ on concrete speed sets containing explicit Schur triples ($\Lambda_3(V) = 1$) and 3-APs ($\Lambda_3(V) = 2$) — including a $7$-runner set with two overlapping Schur triples whose naive positive line cost ($192/8^3$) slightly exceeds the pure budget ($186/8^3$), yet passes thanks to negative-cumulant cancellations.

---

## Exact Computational Evidence (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-bernoulli-syzygy-lines-and-schur-lrc/check_bernoulli_syzygy_lines_and_schur_lrc.py` completes in `~1.5s` using 100% pure `Fraction` / integer arithmetic and reproduces:

- **Check 1 (Theorem 1):** Exact identity $T_3^{\mathrm{line}} = T_3^{\mathrm{Heron}}$ across 20 diverse syzygies $\times$ 3 values of $\delta$; rational global bound $15^2 = 225 < 243 = 3 \cdot 9^2$; $\pi$-free global Schur maximality for $\delta \le 1/5$ plus finite sweeps at $\delta \in \{\frac{1}{5}, \frac{1}{10}, \frac{1}{15}\}$; live negative-cumulant sign flip on `[101, 209, 31]` with syzygy `(1, 1, -10)` at $\delta = \frac{1}{15}$ ($T_3 = -0.000654$, $T_3^{\mathrm{line}} = -2/3375 \approx -0.000593$).
- **Check 2 (Theorem 2):** Exact Brion–Green residual bound holds on all 26 tested triples (Schur, 3-AP, non-coprime $g_{12} > 1$, $\gcd(k_1, k_2) > 1$, negative sign-flip, and $\delta \in \{\frac{1}{3}, \frac{2}{5}\}$), with worst ratio $|\mathrm{rem}|/\mathrm{bound} = 0.2202$ on `(6, 10, 16)` at $\delta = \frac{1}{9}$.
- **Check 3 (Theorem 3):** Exact `Fraction` certification of Part A1 ($1.48281 < \frac{223}{144}$), Part A2 ($2.36145 < \frac{349}{144}$), and all three Part B linear-scale regimes.
- **Check 4 (Theorem 4):** Live exact sweep-line full-LRC certifications on six non-$2$-dissociated speed sets:

| Speed set $V$ (all non-$2$-dissociated) | Explicit low-height relations | Exact $g(\frac{1}{n + 1})$ | Exact $\mathbb{E}[Q_{m^*}(N_{1/(n+1)})]$ | Certifies $\mathrm{ML} > \frac{1}{n+1}$ |
| :--- | :--- | :---: | :---: | :---: |
| `[17, 29, 46, 113, 257, 613]` ($n = 6$) | $17 + 29 = 46$ (1 Schur) | $0.116896$ | $+0.011513$ | **PASS** |
| `[19, 31, 50, 107, 229, 467, 941]` ($n = 7$) | $19 + 31 = 50$ (1 Schur) | $0.123746$ | $+0.015438$ | **PASS** |
| `[11, 23, 34, 41, 64, 137, 311]` ($n = 7$) | $11 + 23 = 34,\; 23 + 41 = 64$ (2 overlapping Schurs) | $0.120100$ | $+0.008660$ | **PASS** |
| `[11, 19, 30, 47, 79, 126, 257, 521, 1063]` ($n = 9$) | $11 + 19 = 30,\; 47 + 79 = 126$ (2 disjoint Schurs) | $0.121517$ | $+0.006895$ | **PASS** |
| `[17, 29, 41, 103, 239, 541]` ($n = 6$) | $17 + 41 = 2 \cdot 29$ (1 3-AP) | $0.128210$ | $+0.031133$ | **PASS** |
| `[13, 23, 33, 71, 113, 155, 349, 773]` ($n = 8$) | $13 + 33 = 2 \cdot 23,\; 71 + 155 = 2 \cdot 113$ (2 disjoint 3-APs) | $0.121432$ | $+0.011472$ | **PASS** |

---

## Literature Context (Snapshot as of December 13, 2026)

- **Syzygy avoidance / dissociativity:** Bedert (*arXiv:2511.16636*, Nov 2025) proves LRC for $2$-dissociated speed sets (forbidding all nontrivial $\{-2, -1, 0, 1, 2\}$-relations of every length). Theorem 3 here proves explicit full LRC while allowing up to $\lfloor n/4 \rfloor$ Schur triples (or $\lfloor n/3 \rfloor$ 3-APs), arbitrary pairwise GCDs, and arbitrary $r \ge 4$-body relations, provided the remaining triples avoid height $< 45 n^2$ (resp. $< 30 n^2$).
- **Bounded / structured speed sets:** Tao (2018), Bohman–Peng (2022), Pomerance, Perarnau–Serra (2025), and Rosenfeld (2025, $N = 8$, `arXiv:2509.14111`) establish complementary regimes; Theorem 3 operates in an orthogonal additive-combinatorial regime where speeds may be arbitrarily large and contain explicit additive triples.
- **Open boundary:** Theorem 3's capacity $\frac{4}{9} n$ at full LRC reflects the degree-3 $Q_{m^*}$ ceiling ($\Theta(n)$ Schur triples). Pushing past $\Theta(n)$ Schur triples at full LRC — or extending the exact Bernoulli syzygy-line + Brion–Green decomposition to $4$-body and $5$-body cumulants inside the zero-$C_2$ degree-5 sieve $Z_5$ (PR #27) and block-union sieves (PR #28) — remains an open next step.
