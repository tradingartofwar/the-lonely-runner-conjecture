# Exact One-Line Two-Radius Pairwise Formula, Double-Pruned Scalar Dawson–Sankoff, and Height-Free Unbounded-Tail Certification up to $n = 120$

**Claim Status Summary**
- **Analytic theorems (Theorems 1, 2, 3A, 3B):** `HYPOTHESIS` (full derivations presented below; pending independent mathematical review before promotion to established results).
- **Exact computational certifications (`Check 1`–`Check 6`):** `REPRODUCED` (100% exact `int`/`Fraction` arithmetic under `python3 -W error`, zero floating-point trust).
- **Prior baseline & literature:** `LITERATURE` (Dawson–Sankoff 1967; classical Bernoulli Fourier series) and PRs #88, #89, #91, #92, #96.
- **Core-majority ($|V_{\mathrm{tail}}| > |V_{\mathrm{core}}|$) giant tails & fully height-free $S_2^{\mathrm{pp}}$ inside an unbounded-ratio core:** `OPEN QUESTION` (isolated in Section 5 and Check 6).

---

## 1. Research Question & Motivation

PR #96 showed that `$B_{v_1}$`-Excised Sequential Gallot–Kounias (`Seq-GK`) breaks through `< 1` across our entire intermediate-GCD hard core (`V_hc40`, `V_hc80`, `Wills-1p`, `Wills-4p`, `Even-heavy`, `First 25 Primes`), with literal zero slack on Wills $\{1, \dots, N\}$ and divisor-closed $\{1, \dots, n+1\} \setminus \{p\}$. However, PR #96 still required solving an $(i-2) \times (i-2)$ linear system for signed weights $\mathbf{w}_i$ and enumerating arcs for every runner $v_i$.

This PR achieves three simultaneous simplifications and improvements:
1. **Theorem 1 (Exact 1-Line Height-Free Two-Radius Pairwise Formula):** Generalizes PR #88 Theorem 1 to arbitrary distinct radii $(\delta_1, \delta_2)$ in a single Bernoulli-difference identity (zero sign functions, zero case splits), making both $\mu(B_i^{\mathrm{per}})$ and **all double-pruned pairwise overlaps $\mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}})$** 100% exact and 100% height-free in closed form.
2. **Theorem 2 (Double-Pruned Scalar Dawson–Sankoff — Zero Linear Solver, Zero Negative Weights!):** Replaces PR #96's signed Gram-matrix solve with a pure scalar two-moment bound on **double-pruned** indicators $X_i^{\mathrm{per}} = \sum_{j < i} \mathbf{1}_{B_j^{\mathrm{per}}}$ over $B_i^{\mathrm{per}}$ (preserving the exact union $\bigcup_{j < i} B_j^{\mathrm{per}} = \bigcup_{j < i} B_j$ while eliminating divisor-overlap variance). Remarkably, this zero-solver scalar bound **strictly beats both PR #92's `Partial1` and PR #96's full matrix-solved `Seq-GK`** across every intermediate-GCD benchmark (`V_hc40 = 0.945591`, `V_hc80 = 0.948354` with `< 0.001` slack, `Wills-1p = 0.988437` zero slack, `Wills-4p = 0.919863`, `Even-heavy = 0.957324` zero slack, `Wills {1..40} = 1.000000` zero slack)!
3. **Theorems 3A–3B (Exact Two-Sided Periodicity Triple Bound & Unbounded-Tail Certification up to $n = 120$):** Pairs Theorem 1 with an exact symmetric two-sided periodicity error bound on $\mu(B_i^{\mathrm{per}} \cap A)$ and $S_2$-monotonicity of $\operatorname{DS}(S_1, S_2)$ to certify **arbitrary unbounded $10^{50}$ giant tails with ZERO arc enumeration on any giant** — certifying `V_hc40` + up to **`38` all-odd coprime $10^{50}$ giants** (`n = 78`, `48.7%` giants, `HF-DS = 0.987903 < 1`), `V_hc40 + 30` giants (`g >= 0.042471` — **`74×` PR #92 Check 4's `0.00057`**!), and an **`n = 120` monster (`V_hc80 + 40` all-odd coprime $10^{50}$ giants)** at **`HF-DS = 0.931337 < 1`** (`g >= 0.068663 > 6.8%`, even sharper than pure `V_hc80`!).

---

## 2. Theorem 1: Exact One-Line Height-Free Two-Radius Pairwise Formula (`HYPOTHESIS`)

### Theorem 1 (Exact Two-Radius Pairwise Measure)
For **all** positive integers $u, v \ge 1$ and **all** radii $\delta_1, \delta_2 \in (0, \frac{1}{2})$, put $g := \gcd(u, v)$, $a := u / g$, and $b := v / g$. Writing $\{x\} := x - \lfloor x \rfloor \in [0, 1)$,
$$\mu\!\left(B_u(\delta_1) \cap B_v(\delta_2)\right) \;=\; 4\delta_1 \delta_2 \;+\; \frac{1}{a b}\Bigl(\{b\delta_1 + a\delta_2\}\bigl(1 - \{b\delta_1 + a\delta_2\}\bigr) \;-\; \{b\delta_1 - a\delta_2\}\bigl(1 - \{b\delta_1 - a\delta_2\}\bigr)\Bigr).$$

*Proof.* Expand the $L^2(\mathbb{T})$ Fourier series
$$\mathbf{1}_{B_u(\delta_1)}(t) \sim 2\delta_1 + \sum_{m \neq 0} \frac{\sin(2\pi m \delta_1)}{\pi m} e^{2\pi i m u t}, \qquad \mathbf{1}_{B_v(\delta_2)}(t) \sim 2\delta_2 + \sum_{\ell \neq 0} \frac{\sin(2\pi \ell \delta_2)}{\pi \ell} e^{2\pi i \ell v t}.$$
By Parseval's identity, nonzero matching frequencies satisfy $m u = \ell v \iff m = k b,\; \ell = k a$ ($k \in \mathbb{Z} \setminus \{0\}$). Putting $\alpha := b\delta_1$ and $\beta := a\delta_2$, evenness in $k$ gives
$$\mu\!\left(B_u(\delta_1) \cap B_v(\delta_2)\right) = 4\delta_1\delta_2 + \frac{2}{a b} \sum_{k=1}^{\infty} \frac{\sin(2\pi k \alpha)\sin(2\pi k \beta)}{\pi^2 k^2}.$$
Applying $2\sin(2\pi k\alpha)\sin(2\pi k\beta) = \cos(2\pi k(\alpha - \beta)) - \cos(2\pi k(\alpha + \beta))$ and the classical Bernoulli identity $\sum_{k=1}^\infty \frac{\cos(2\pi k x)}{\pi^2 k^2} = \frac{1}{6} - \{x\}(1 - \{x\})$ (valid for all $x \in \mathbb{R}$) yields the claimed identity immediately. $\square$

### Corollary 1A (Exact Height-Free Double-Pruned Pairwise Overlap)
For any ordered speed set $V = \{v_1 < \dots < v_n\}$ and $\delta \in (0, \frac{1}{2})$, let $\mathcal{G}_i$ be the antichain of minimal quotients $q = v_i / d$ over proper divisors $d \in V_{<i}$ of $v_i$ (PR #92 Theorem 2A), and define the periodic divisor-pruned bad set
$$B_i^{\mathrm{per}} := B_{v_i}(\delta) \setminus \bigcup_{q \in \mathcal{G}_i} B_{v_i / q}(\delta / q), \qquad \mathbf{1}_{B_i^{\mathrm{per}}} = \sum_{S \subset \mathcal{G}_i} (-1)^{|S|} \mathbf{1}_{B_{v_i / d_S}(\delta / d_S)}$$
(where $d_S := \operatorname{lcm}(S)$, $d_\emptyset := 1$). Then for every pair $(i, j)$ (even $v_i, v_j \sim 10^{1000}$),
$$\mu(B_i^{\mathrm{per}}) = \sum_{S \subset \mathcal{G}_i} (-1)^{|S|} \frac{2\delta}{d_S}, \qquad \mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}}) = \sum_{S \subset \mathcal{G}_i} \sum_{T \subset \mathcal{G}_j} (-1)^{|S| + |T|} \mu\!\left(B_{v_i / d_S}(\delta / d_S) \cap B_{v_j / d_T}(\delta / d_T)\right),$$
evaluated in exact height-free closed form via Theorem 1.

---

## 3. Theorem 2: Double-Pruned Scalar Dawson–Sankoff Inequality (`HYPOTHESIS`)

### Theorem 2 (Zero-Solver Double-Pruned Sequential Dawson–Sankoff Bound)
For any $V = \{v_1 < \dots < v_n\}$ and $\delta \in (0, \frac{1}{2})$, let $B_i^{\mathrm{per}}$ be the periodic divisor-pruned sets of Corollary 1A (or any family with $\bigcup_{j < i} B_j^{\mathrm{per}} = \bigcup_{j < i} B_{v_j}$ and $B_i^{\mathrm{per}} \subset B_{v_i}$). For each $i \ge 2$, define the two scalars
$$S_1^{\mathrm{pp}}(i) := \sum_{j=1}^{i-1} \mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}}), \qquad S_2^{\mathrm{pp}}(i) := \sum_{1 \le j < k < i} \mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}} \cap B_k^{\mathrm{per}}),$$
and the Dawson–Sankoff functional
$$\operatorname{DS}(S_1, S_2) := \max_{k \in \mathbb{Z}_{\ge 1}} \left(\frac{2}{k + 1} S_1 - \frac{2}{k(k + 1)} S_2\right) = \frac{2}{k^* + 1} S_1 - \frac{2}{k^*(k^* + 1)} S_2 \qquad \left(k^* = \left\lfloor \frac{2 S_2}{S_1} \right\rfloor + 1,\; S_1 > 0\right).$$
Then:
1. **Valid Upper Bound:**
   $$\mu\!\left(\bigcup_{i=1}^n B_{v_i}\right) \;\le\; \mu(B_1^{\mathrm{per}}) + \sum_{i=2}^n \Bigl(\mu(B_i^{\mathrm{per}}) - \max\!\bigl(\operatorname{DS}(S_1^{\mathrm{pp}}(i), S_2^{\mathrm{pp}}(i)),\; \max_{j < i}\mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}})\bigr)\Bigr).$$
2. **Monotonicity in $S_2$:** For every fixed $S_1 > 0$, $\operatorname{DS}(S_1, S_2)$ is **monotone non-increasing** in $S_2 \ge 0$; hence replacing $S_2^{\mathrm{pp}}(i)$ by any upper bound $S_2^{\mathrm{ub}}(i) \ge S_2^{\mathrm{pp}}(i)$ preserves the validity of (1).
3. **Exact Zero-Slack Regime:** Whenever the prior multiplicity $X_i^{\mathrm{per}}(t) := \sum_{j < i} \mathbf{1}_{B_j^{\mathrm{per}}}(t)$ satisfies $X_i^{\mathrm{per}}(t) \le 2$ a.e. on $B_i^{\mathrm{per}}$, $k^* = 1$ gives $\operatorname{DS}(S_1, S_2) = S_1 - S_2 = \mu(B_i^{\mathrm{per}} \cap \bigcup_{j < i} B_j^{\mathrm{per}})$ with **literal zero slack**.

*Proof.* By induction on $i$, $\bigcup_{j=1}^i B_j^{\mathrm{per}} = \bigcup_{j=1}^i B_{v_j}$ because each pruned arc of $B_i$ is contained in $B_d$ for some $d \in V_{<i}$ dividing $v_i$. Hence
$$\mu\!\left(\bigcup_{i=1}^n B_{v_i}\right) = \mu(B_1^{\mathrm{per}}) + \sum_{i=2}^n \left(\mu(B_i^{\mathrm{per}}) - \mu\!\left(B_i^{\mathrm{per}} \cap \bigcup_{j=1}^{i-1} B_j^{\mathrm{per}}\right)\right).$$
On $B_i^{\mathrm{per}}$, the integer-valued multiplicity $X_i^{\mathrm{per}}(t) = \sum_{j=1}^{i-1} \mathbf{1}_{B_j^{\mathrm{per}}}(t)$ satisfies $\int X_i^{\mathrm{per}} = S_1^{\mathrm{pp}}(i)$ and $\int \binom{X_i^{\mathrm{per}}}{2} = S_2^{\mathrm{pp}}(i)$. For every integer $k \ge 1$ and every integer $x \ge 0$, the elementary inequality $\mathbf{1}_{x \ge 1} \ge \frac{2}{k+1} x - \frac{2}{k(k+1)} \binom{x}{2}$ holds (with equality at $x \in \{0, k, k+1\}$). Integrating over $B_i^{\mathrm{per}}$ gives $\mu(B_i^{\mathrm{per}} \cap \bigcup_{j<i} B_j^{\mathrm{per}}) \ge \operatorname{DS}(S_1^{\mathrm{pp}}(i), S_2^{\mathrm{pp}}(i))$. Each linear branch $S_2 \mapsto \frac{2}{k+1} S_1 - \frac{2}{k(k+1)} S_2$ is strictly decreasing in $S_2$, so their pointwise maximum $\operatorname{DS}(S_1, S_2)$ is non-increasing in $S_2$. Finally, if $X_i^{\mathrm{per}} \in \{0, 1, 2\}$, then $\mathbf{1}_{x \ge 1} = x - \binom{x}{2}$ identically ($k = 1$), yielding exact zero slack. $\square$

---

## 4. Theorems 3A–3B: Two-Sided Periodicity Triple Bound & Unbounded-Tail Certification (`HYPOTHESIS`)

### Theorem 3A (Exact Two-Sided Periodicity Error Bound for Pruned Sets)
Let $A \subset \mathbb{T}$ be a finite disjoint union of $N_A$ intervals of total measure $M_A := \mu(A)$. Then for any speed $v_i \ge 1$, radius $\delta \in (0, \frac{1}{2})$, and quotient antichain $\mathcal{G}_i$ dividing $v_i$,
$$\left|\mu\!\left(B_i^{\mathrm{per}} \cap A\right) - \mu(B_i^{\mathrm{per}})\,M_A\right| \;\le\; \frac{2\delta\,N_A}{v_i} \sum_{S \subset \mathcal{G}_i}\!\left(1 - \frac{2\delta}{d_S}\right).$$

*Proof.* For any single interval $I$ of length $L$, any $u \ge 1$, and any $\delta_1 \in (0, \frac{1}{2})$, write $u L = m + \theta$ ($m = \lfloor u L \rfloor$, $\theta \in [0, 1)$). Because $B_u(\delta_1)$ is $\frac{1}{u}$-periodic with measure $\frac{2\delta_1}{u}$ per period,
$$\frac{\max(0, \theta - (1 - 2\delta_1)) - 2\delta_1 \theta}{u} \;\le\; \mu(B_u(\delta_1) \cap I) - 2\delta_1 L \;\le\; \frac{\min(\theta, 2\delta_1) - 2\delta_1 \theta}{u}.$$
The right-hand numerator is maximized at $\theta = 2\delta_1$ and the left-hand numerator is minimized at $\theta = 1 - 2\delta_1$, giving the exact symmetric bound $|\mu(B_u(\delta_1) \cap I) - 2\delta_1 L| \le \frac{2\delta_1(1 - 2\delta_1)}{u}$. Summing over all $N_A$ intervals of $A$ and applying the triangle inequality to $\mathbf{1}_{B_i^{\mathrm{per}}} = \sum_{S \subset \mathcal{G}_i} (-1)^{|S|} \mathbf{1}_{B_{v_i/d_S}(\delta/d_S)}$ cancels $d_S$ in $\frac{2(\delta/d_S)}{v_i/d_S} = \frac{2\delta}{v_i}$, giving the stated bound. $\square$

### Theorem 3B (Height-Free Core-Shield Certification of Arbitrary Unbounded Giant Tails)
Let $V = V_{\mathrm{core}} \cup V_{\mathrm{tail}}$ with $|V_{\mathrm{core}}| = m$, $|V_{\mathrm{tail}}| = r$, $n = m + r$, and $\delta = \frac{1}{n+1}$. For every giant $v_i \in V_{\mathrm{tail}}$ (using only prior core sets $B_j^{\mathrm{per}}$, $1 \le j \le m$, which is a valid subset of $\bigcup_{j < i} B_j^{\mathrm{per}}$):
- $\mu(B_i^{\mathrm{per}})$ and $S_1^{\mathrm{core}}(i) := \sum_{j=1}^m \mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}})$ are computed in **exact height-free closed form** via Theorem 1 & Corollary 1A;
- $S_2^{\mathrm{core}}(i)$ is rigorously upper-bounded with **zero arc enumeration on $v_i$** via Theorem 3A:
  $$S_2^{\mathrm{ub}}(i) := \sum_{1 \le a < b \le m} \left(\mu(B_i^{\mathrm{per}})\,M_{ab}^{\mathrm{pp}} + \frac{2\delta\,N_{ab}^{\mathrm{pp}}}{v_i}\sum_{S \subset \mathcal{G}_i}\!\left(1 - \frac{2\delta}{d_S}\right)\right),$$
  where $M_{ab}^{\mathrm{pp}} = \mu(B_a^{\mathrm{per}} \cap B_b^{\mathrm{per}})$ and $N_{ab}^{\mathrm{pp}}$ is the component count of $B_a^{\mathrm{per}} \cap B_b^{\mathrm{per}}$.

By Theorem 2(2), plugging $(S_1^{\mathrm{core}}(i), S_2^{\mathrm{ub}}(i))$ into $\operatorname{DS}$ yields a 100% rigorous, height-free upper bound on $\mu(\bigcup_{v \in V} B_v)$ — immediately certifying positive measure $g(V; \frac{1}{n+1}) \ge 1 - \text{HF-DS} > 0$ whenever $\text{HF-DS} < 1$, independent of how large $\max V_{\mathrm{tail}}$ grows!

---

## 5. Honest Boundaries & Open Questions (`OPEN QUESTION`)

1. **Core-Fraction Wall ($\alpha = m / n \lesssim 0.50$, `REPRODUCED`):** Because Theorem 3B shields each giant $v_i \in V_{\mathrm{tail}}$ using only the core $V_{\mathrm{core}}$ (ignoring giant-giant overlaps), when $|V_{\mathrm{tail}}|$ exceeds $|V_{\mathrm{core}}|$ the core shrinks to measure $O(\alpha)$ and the unshielded giant budget $2\delta r$ crosses `1`. Check 6 confirms this exact threshold: `V_hc40 + 38` all-odd $10^{50}$ giants (`n = 78`, `48.7%` giants) certifies `0.987903 < 1`, while `V_hc40 + 45` all-odd giants (`n = 85`, `52.9%` giants, $\alpha = 40/85 = 0.471$) crosses to `1.017923 > 1`.
2. **Independence Ceiling on High-Height Coprime Primes (`REPRODUCED`):** On `[1009..1171]`, `DP-DS = 1.048491 > 1`, hitting PR #96's proved $\frac{19}{18}$ independent limit (already closed unconditionally by PR #89 & PR #91).
3. **Remaining Height-Free Core Bridge (`OPEN QUESTION`):** Theorem 3B eliminates all arc enumeration for the giant tail $V_{\mathrm{tail}}$ (up to $\sim 49\%$ of $n$ at arbitrary heights $10^{50}+$), while $S_2^{\mathrm{pp}}(i)$ inside $V_{\mathrm{core}}$ still uses core-level intersections. Making $S_2^{\mathrm{pp}}(i)$ height-free inside an unbounded-ratio intermediate-GCD core itself remains the key open analytic step.

---

## 6. Reproducible Verification Log (`REPRODUCED`)

Command:
```bash
python3 -W error research/dec18-two-radius-closed-form-double-pruned-ds-and-unbounded-giants-lrc/check_two_radius_closed_form_double_pruned_ds_and_unbounded_giants_lrc.py
```

Verified highlights (100% exact `int`/`Fraction` arithmetic, `35.72s`):
- **Check 1:** Verified Theorem 1's 1-line 2-radius formula on **`504/504`** $(u, v, \delta_1, \delta_2)$ tuples (plus exact match to PR #88 Theorem 1 at $\delta_1 = \delta_2$) and verified height-free $\mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}})$ across all **`780/780`** pairs of `V_hc40`.
- **Check 2:** Certified Zero-Solver Double-Pruned Scalar `DP-DS` across all `7` benchmarks:
  - `PR #91 V_hc (n=40)`: **`0.945591 < 1`** (exact `0.940055`, slack `0.005536`; beats `Partial1 = 0.9545` & `Seq-GK = 0.9576`)
  - `PR #92 V_hc80 (n=80)`: **`0.948354 < 1`** (exact `0.947369`, slack **`0.000985`**; beats `Partial1 = 0.9592` & `Seq-GK = 0.9642`)
  - `Wills minus 1 prime {1..41}\{37}`: **`0.988437 < 1`** (slack **`0.000000`**; beats `Partial1 = 1.0492 > 1`)
  - `Wills minus 4 primes (n=40)`: **`0.919863 < 1`** (exact `0.919702`, slack `0.000161`)
  - `Even-heavy (n=35)`: **`0.957324 < 1`** (slack **`0.000000`**)
  - `First 25 Primes (n=25, B_2 exc.)`: **`0.951951 < 1`**
  - `Wills {1..40}` (`g = 0` control): **`1.000000`** (slack **`0.000000`**)
- **Check 3:** Verified Theorem 3A exact two-sided periodicity bound across **`40/40`** triples and exact $S_2$-monotonicity of $\operatorname{DS}(S_1, S_2)$ across **`50/50`** increments.
- **Check 4:** Certified `6/6` unbounded $10^{50}$ giant suites on `V_hc40` with **ZERO giant arc enumeration**: `+5 odd` (`0.930142`), `+10 odd` (`0.921567`), `+20 mult-6` (`0.930074`), `+30 mixed` (`0.957529`, `g >= 0.042471` — **`74×` PR #92 Check 4**), `+30 all-odd` (`0.957529`), `+38 all-odd` (`n = 78`, `48.7%` giants, `0.987903 < 1`).
- **Check 5:** Certified **`n = 120` unbounded-tail monster (`V_hc80 + 40` all-odd coprime $10^{50}$ giants)** at **`HF-DS = 0.931337 < 1`** (`g >= 0.068663 > 6.8%`, strictly sharper than pure `V_hc80 = 0.948354`).
- **Check 6:** Certified honest boundaries: `V_hc40 + 45` all-odd giants (`n = 85`, $\alpha = 40/85 = 0.471 \implies 1.017923 > 1$) and High-Height 25 Primes `[1009..1171]` (`1.048491 > 1`).
