# Exact Lagrange–Gauss 2D Lattice 3-Runner Oracle, 3-Line Geometric Box-Shift Sandwich, Cubic Bernoulli Cumulant, and Zero-Arc-Enumeration Certification of ALL-$10^{50}$ Multi-Scale Monsters

**Claim Status Summary**
- **Analytic theorems (Theorems 1, 2, 3, 4A, 4B):** `HYPOTHESIS` (full derivations presented below; pending independent mathematical review before promotion to established results).
- **Exact computational certifications (`Check 1`–`Check 6`):** `REPRODUCED` (100% exact `int`/`Fraction` arithmetic under `python3 -W error`, zero floating-point trust).
- **Prior baseline & literature:** `LITERATURE` (Lagrange–Gauss 2D lattice reduction; classical Bernoulli polynomials $B_3$; Dawson–Sankoff 1967) and PRs #88, #89, #91, #92, #96, #97.
- **Unconditional all-$n$, all-height closure of arbitrary unstructured intermediate-GCD cores & high-height coprime primes past $\frac{n-1}{2} C_n$:** `OPEN QUESTION` (isolated in Section 6).

---

## 1. Research Question & Breakthrough

PR #97 made both $\mu(B_i^{\mathrm{per}})$ and all double-pruned pairwise overlaps $\mu(B_i^{\mathrm{per}} \cap B_j^{\mathrm{per}})$ **100% exact and 100% height-free** via a 1-line two-radius formula, and certified arbitrary $10^{50}$ giant tails on top of a small core with zero giant arc enumeration. One final height barrier remained: **evaluating or upper-bounding the 3-runner intersection $\mu(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3))$ when *every* speed $u, v, w$ is huge (e.g., $\min V > 10^{50}$, $\gcd(V) = 1$, zero scale gaps), where arc enumeration is physically impossible.**

This PR shatters that 3-runner height barrier via a **Universal Two-Branch 3-Runner Oracle** running in $O(K + \log \max(u, v, w))$ exact rational operations for **every** triple $(u, v, w) \in \mathbb{Z}_{\ge 1}^3$:

1. **Theorem 1 (Exact Lagrange–Gauss 2D Lattice Arithmetic-Series Algorithm):** Using the Lagrange–Gauss reduced basis $\{\mathbf{b}_1, \mathbf{b}_2\}$ of the 2D orthogonal lattice $\Lambda(u, v, w) = \mathbf{v}^\perp \cap \mathbb{Z}^3$ and its exact dual vectors $\mathbf{a}_1, \mathbf{a}_2$, every fixed $n_1$-slice of $\mu(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3))$ reduces to at most $5$ closed-form arithmetic series over $n_2 \in \mathbb{Z}$ — computing **literal exact 100-digit `Fraction` values at $8 \times 10^{50}$ in `~1 ms` (`1` slice!)** (`Check 1`: `64/64` exact matches against brute force!).
2. **Theorem 2 (Exact 3-Line Geometric Box-Shift Sandwich):** Whenever $\|\mathbf{b}_1\|_1 \delta > K$ (no short 3-term integer relation), shifting the 3D box $\mathcal{B} = [-\delta_1, \delta_1] \times [-\delta_2, \delta_2] \times [-\delta_3, \delta_3]$ by $\varepsilon_j := \frac{|a_{1,j}| + |a_{2,j}|}{2} \le \frac{2}{\sqrt{3}\|\mathbf{b}_1\|_2}$ proves unconditionally
   $$8\,\delta_1^- \delta_2^- \delta_3^- \;\le\; \mu\!\left(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3)\right) \;\le\; 8(\delta_1 + \varepsilon_1)(\delta_2 + \varepsilon_2)(\delta_3 + \varepsilon_3)$$
   in **`0.22 ms`** — achieving **`1.063 × 10^-23` relative width** on generic $10^{50}$ triples (`Check 2`)!
3. **Theorem 3 (Exact 1-Line Rank-1 Cubic Bernoulli Cumulant $\kappa_3^{(1)}(\mathbf{c})$):** Proves an exact closed-form cubic Bernoulli formula capturing 3-body resonance spikes (e.g. `15×` above $8\delta^3$ on `(1009, 1013, 2022)` to `< 3.5 × 10^-9`, `Check 3`).
4. **Theorems 4A–4B (Zero-Arc-Enumeration Certification of ALL-$10^{50}$ Multi-Scale Zero-Scale-Gap Monsters):**
   - **Theorem 4A (Exact All-$m$ 2-Scale Coprime Wills Block Theorem):** Proves that for **all $m \ge 2$** and **all** coprime $P_1, P_2 \ge 1$ (even $P_1, P_2 \sim 10^{1000}$, zero scale gap!), every intra-scale pruned pair is **100% disjoint** ($S_2^{\mathrm{pp}} = 0$ identically!), reducing Double-Pruned `DS` to an exact zero-slack closed form (`Check 4`: `n = 24, 36, 60` all $> 10^{50}$ certified at `0.8378`, `0.8411`, `0.8420 < 1` in `0.08s–0.78s`!).
   - **Theorem 4B (3-Scale & 4-Scale ALL-$10^{50}$ Monsters):** Certifies with **ZERO arc enumeration on any runner**:
     - Independent 3-scale ALL-$10^{50}$ (`n = 24`, $\min V > 10^{50}$, $\gcd(V) = 1$): **`HF-DS = 0.797295 < 1`** (`g >= 20.27%`, `4,913` Sandwich calls, `4.88s`);
     - Hidden-relation 3-scale ALL-$10^{50}$ (`n = 15`, $41 P_1 - 71 P_2 + 30 P_3 = 0$): **`HF-DS = 0.840456 < 1`** (`g >= 15.95%`, `414` Exact Gauss calls automatically catching the hidden $10^{50}$ relation + `315` Sandwich calls, `9.59s`);
     - Independent 4-scale ALL-$10^{50}$ (`n = 20`, $\min V > 10^{50}$, $\gcd(V) = 1$): **`HF-DS = 0.810562 < 1`** (`g >= 18.94%`, `2,916` Sandwich calls, `3.31s`).

---

## 2. Theorem 1: Exact Lagrange–Gauss 2D Lattice Arithmetic-Series Formula (`HYPOTHESIS`)

### Theorem 1 (Exact Piecewise-Linear Slice Formula for $\mu(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3))$)
Let $u, v, w \in \mathbb{Z}_{\ge 1}$ with $g_{123} := \gcd(u, v, w)$ and reduced vector $\mathbf{v} := (u/g_{123}, v/g_{123}, w/g_{123}) = (v_1, v_2, v_3)$, and let $(\delta_1, \delta_2, \delta_3) \in (0, \frac{1}{2})^3$. Let $\{\mathbf{b}_1, \mathbf{b}_2\}$ be a primitive integer basis of $\Lambda(\mathbf{v}) := \{\mathbf{m} \in \mathbb{Z}^3 : \mathbf{m} \cdot \mathbf{v} = 0\}$ oriented so $\mathbf{b}_1 \times \mathbf{b}_2 = +\mathbf{v}$, and define the exact rational dual vectors
$$\mathbf{a}_1 := \frac{\mathbf{b}_2 \times \mathbf{v}}{\|\mathbf{v}\|_2^2}, \qquad \mathbf{a}_2 := \frac{\mathbf{v} \times \mathbf{b}_1}{\|\mathbf{v}\|_2^2} \qquad \bigl(\mathbf{b}_i \cdot \mathbf{a}_j = \delta_{ij},\;\; \mathbf{a}_i \cdot \mathbf{v} = 0\bigr).$$
Put $\mathcal{B} := (-\delta_1, \delta_1) \times (-\delta_2, \delta_2) \times (-\delta_3, \delta_3)$, and for any $(s_1, s_2) \in \mathbb{R}^2$ define the 1D $t$-slice length
$$L_{\mathcal{B}}(s_1, s_2) := \max\!\left(0,\;\; \min_{j \in \{1,2,3\}} \frac{\delta_j - s_1 a_{1,j} - s_2 a_{2,j}}{v_j} \;-\; \max_{j \in \{1,2,3\}} \frac{-\delta_j - s_1 a_{1,j} - s_2 a_{2,j}}{v_j}\right).$$
Then:
1. **Exact Lattice-Sum Identity:**
   $$\mu\!\left(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3)\right) \;=\; \sum_{(n_1, n_2) \in \mathbb{Z}^2} L_{\mathcal{B}}(n_1, n_2) \;=\; \sum_{|n_1| < |\mathbf{b}_1| \cdot \boldsymbol{\delta}} \sum_{n_2 \in \mathbb{Z}} L_{\mathcal{B}}(n_1, n_2).$$
2. **Exact $O(1)$ Inner Summation:** For every fixed integer $n_1$, $n_2 \mapsto L_{\mathcal{B}}(n_1, n_2)$ is a concave piecewise-linear function with at most $6$ breakpoints (bounded support), so $\sum_{n_2 \in \mathbb{Z}} L_{\mathcal{B}}(n_1, n_2)$ evaluates in **$O(1)$ exact `Fraction` operations** via at most $5$ closed-form arithmetic series — independent of $\max(u, v, w)$!
3. **Exact Unit-Jacobian Integral:** $\iint_{\mathbb{R}^2} L_{\mathcal{B}}(s_1, s_2)\,ds_1\,ds_2 = \operatorname{Vol}(\mathcal{B}) = 8\delta_1 \delta_2 \delta_3$.

*Proof.* Scaling by $g_{123}$ is measure-preserving on $\mathbb{T}$, so assume $g_{123} = 1$. Since $\delta_j < \frac{1}{2}$, a point $t \in [0, 1)$ satisfies $t \in B_{v_1}(\delta_1) \cap B_{v_2}(\delta_2) \cap B_{v_3}(\delta_3)$ iff $\mathbf{x} := t \mathbf{v} - \mathbf{k} \in \mathcal{B}$ for a unique $\mathbf{k} \in \mathbb{Z}^3$. Because $\{\mathbf{b}_1, \mathbf{b}_2\}$ is a primitive $\mathbb{Z}$-basis of $\mathbf{v}^\perp \cap \mathbb{Z}^3$, a point $\mathbf{x} \in \mathbb{R}^3$ lies in $\mathbb{Z}^3 + \mathbb{R}\mathbf{v}$ iff $(\mathbf{b}_1 \cdot \mathbf{x},\; \mathbf{b}_2 \cdot \mathbf{x}) \in \mathbb{Z}^2$ (and as $t$ wraps once around $[0, 1)$, each coset $\ell(n_1, n_2) := \{n_1 \mathbf{a}_1 + n_2 \mathbf{a}_2 + t \mathbf{v} : t \in \mathbb{R}\}$ appears with multiplicity $1$). The $t$-measure of $\ell(n_1, n_2) \cap \mathcal{B}$ is precisely $L_{\mathcal{B}}(n_1, n_2)$, which vanishes whenever $|n_1| = |\mathbf{b}_1 \cdot \mathbf{x}| \ge |b_{1,1}|\delta_1 + |b_{1,2}|\delta_2 + |b_{1,3}|\delta_3$. Finally, the change of variables $\mathbf{x} = s_1 \mathbf{a}_1 + s_2 \mathbf{a}_2 + t \mathbf{v}$ has Jacobian $|\det(\mathbf{a}_1, \mathbf{a}_2, \mathbf{v})| = |\det(\mathbf{b}_1, \mathbf{b}_2, \mathbf{v}/\|\mathbf{v}\|_2^2)|^{-1} = 1$ (since $\mathbf{b}_1 \times \mathbf{b}_2 = \mathbf{v}$), giving $\iint_{\mathbb{R}^2} L_{\mathcal{B}}(s_1, s_2)\,ds_1\,ds_2 = \operatorname{Vol}(\mathcal{B}) = 8\delta_1 \delta_2 \delta_3$. $\square$

---

## 3. Theorem 2: Exact 3-Line Geometric Box-Shift Sandwich (`HYPOTHESIS`)

### Theorem 2 (Unconditional Box-Shift Sandwich for All $(u, v, w) \in \mathbb{Z}_{\ge 1}^3$)
Under the notation of Theorem 1, define for each $j \in \{1, 2, 3\}$:
$$\varepsilon_j := \frac{|a_{1,j}| + |a_{2,j}|}{2}, \qquad \delta_j^- := \max(0,\; \delta_j - \varepsilon_j), \qquad \delta_j^+ := \delta_j + \varepsilon_j.$$
Then for **every** $(u, v, w) \in \mathbb{Z}_{\ge 1}^3$ and **every** $(\delta_1, \delta_2, \delta_3) \in (0, \frac{1}{2})^3$,
$$8\,\delta_1^- \delta_2^- \delta_3^- \;\le\; \mu\!\left(B_u(\delta_1) \cap B_v(\delta_2) \cap B_w(\delta_3)\right) \;\le\; 8\,\delta_1^+ \delta_2^+ \delta_3^+.$$
Moreover, when $\{\mathbf{b}_1, \mathbf{b}_2\}$ is Lagrange–Gauss reduced ($\|\mathbf{b}_1\|_2 \le \|\mathbf{b}_2\|_2$ and $\|\mathbf{b}_1\|_2 \|\mathbf{b}_2\|_2 \le \frac{2}{\sqrt{3}}\|\mathbf{v}\|_2$),
$$\varepsilon_j \;\le\; \frac{\|\mathbf{a}_1\|_2 + \|\mathbf{a}_2\|_2}{2} \;=\; \frac{\|\mathbf{b}_2\|_2 + \|\mathbf{b}_1\|_2}{2\|\mathbf{v}\|_2} \;\le\; \frac{2}{\sqrt{3}\,\|\mathbf{b}_1\|_2}.$$

*Proof.* Fix any $(n_1, n_2) \in \mathbb{Z}^2$ and any shift $(y_1, y_2) \in [-\frac{1}{2}, \frac{1}{2}]^2$. Every point $\mathbf{x} \in \ell(n_1, n_2) \cap \mathcal{B}$ maps under $\mathbf{x} \mapsto \mathbf{x}' := \mathbf{x} + y_1 \mathbf{a}_1 + y_2 \mathbf{a}_2$ into $\ell(n_1 + y_1, n_2 + y_2)$ with $|x_j'| \le |x_j| + \frac{1}{2}(|a_{1,j}| + |a_{2,j}|) < \delta_j + \varepsilon_j = \delta_j^+$. Hence $L_{\mathcal{B}}(n_1, n_2) \le L_{\mathcal{B}^+}(n_1 + y_1, n_2 + y_2)$ in Euclidean $\mathbb{R}^3$ (no wrapping mod $\mathbb{Z}^3$ is needed!). Integrating over $(y_1, y_2) \in [-\frac{1}{2}, \frac{1}{2}]^2$ and summing over all $(n_1, n_2) \in \mathbb{Z}^2$ yields
$$\sum_{(n_1, n_2) \in \mathbb{Z}^2} L_{\mathcal{B}}(n_1, n_2) \;\le\; \iint_{\mathbb{R}^2} L_{\mathcal{B}^+}(s_1, s_2)\,ds_1\,ds_2 \;=\; \operatorname{Vol}(\mathcal{B}^+) \;=\; 8\,\delta_1^+ \delta_2^+ \delta_3^+.$$
Symmetrically, $L_{\mathcal{B}^-}(n_1 + y_1, n_2 + y_2) \le L_{\mathcal{B}}(n_1, n_2)$ integrates to $8\,\delta_1^- \delta_2^- \delta_3^- \le \sum_{(n_1, n_2) \in \mathbb{Z}^2} L_{\mathcal{B}}(n_1, n_2)$. Finally, $\|\mathbf{a}_1\|_2 = \|\mathbf{b}_2 \times \mathbf{v}\|_2 / \|\mathbf{v}\|_2^2 = \|\mathbf{b}_2\|_2 / \|\mathbf{v}\|_2$ (as $\mathbf{b}_2 \perp \mathbf{v}$) and $\|\mathbf{a}_2\|_2 = \|\mathbf{b}_1\|_2 / \|\mathbf{v}\|_2$, giving the $\frac{2}{\sqrt{3}\|\mathbf{b}_1\|_2}$ bound. $\square$

**Corollary 2A (Universal $O(K + \log \max V)$ 3-Runner Oracle):** Given threshold $K \in \mathbb{Z}_{\ge 0}$, use Theorem 1 (exact!) when $\lceil |\mathbf{b}_1| \cdot \boldsymbol{\delta} \rceil - 1 \le K$, and Theorem 2 (Box-Shift Sandwich!) otherwise. Combined with PR #97 Theorem 1 and Corollary 1A, every term of Double-Pruned Dawson–Sankoff evaluates with **zero arc enumeration** for **any** speed set $V$.

---

## 4. Theorem 3: Exact 1-Line Rank-1 Cubic Bernoulli Cumulant (`HYPOTHESIS`)

### Theorem 3 (Closed-Form Rank-1 3-Body Fourier Sum)
For any primitive nonzero relation $\mathbf{c} = (c_1, c_2, c_3) \in \Lambda(\mathbf{v})$ with $c_1 c_2 c_3 \neq 0$, put $\alpha := c_1 \delta_1$, $\beta := c_2 \delta_2$, $\gamma := c_3 \delta_3$, and $B_3(x) := x(x - \frac{1}{2})(x - 1)$. Then
$$\kappa_3^{(1)}(\mathbf{c}) := \sum_{k \neq 0} \frac{\sin(2\pi k \alpha)\sin(2\pi k \beta)\sin(2\pi k \gamma)}{\pi^3 k^3 c_1 c_2 c_3} = \frac{B_3(\{\alpha+\beta-\gamma\}) + B_3(\{\alpha-\beta+\gamma\}) + B_3(\{-\alpha+\beta+\gamma\}) - B_3(\{\alpha+\beta+\gamma\})}{3\,c_1 c_2 c_3}.$$

*Proof.* By evenness in $k$, $\sum_{k \neq 0} = 2\sum_{k=1}^\infty$. Apply $\sin A \sin B \sin C = \frac{1}{4}\bigl(\sin(A+B-C) + \sin(A-B+C) + \sin(-A+B+C) - \sin(A+B+C)\bigr)$ together with the classical Bernoulli Fourier series $\sum_{k=1}^\infty \frac{\sin(2\pi k x)}{\pi^3 k^3} = \frac{2}{3} B_3(\{x\})$ ($2 \cdot \frac{1}{4} \cdot \frac{2}{3} = \frac{1}{3}$). $\square$

---

## 5. Theorems 4A–4B: Exact Multi-Scale Disjointness & Zero-Arc-Scan Certification of ALL-$10^{50}$ Monsters (`HYPOTHESIS`)

### Theorem 4A (Exact Closed-Form 2-Scale Coprime Wills Block Theorem — ALL $m \ge 2$)
Let $m \ge 2$, $n = 2m$, $\delta = \frac{1}{2m+1}$, and let $P_1, P_2 \ge 1$ be any two positive integers (e.g. $P_1, P_2 > 10^{50}$ with $\gcd(P_1, P_2) = 1$). Set $V := \{P_1 k : 1 \le k \le m\} \cup \{P_2 k : 1 \le k \le m\}$. Then:
1. Within each scale $s \in \{1, 2\}$, for every $1 \le a < b \le m$, the periodic divisor-pruned sets $B_{P_s a}^{\mathrm{per}}$ and $B_{P_s b}^{\mathrm{per}}$ are **100% disjoint**.
2. Consequently, by pigeonhole, **every triple of distinct runners in $V$ contains two from the same scale**, so $S_2^{\mathrm{pp}}(i) = 0$ identically for all $i = 1, \dots, 2m$!
3. Double-Pruned `DS` reduces to the **literal exact zero-slack** closed form
   $$\mu\!\left(\bigcup_{v \in V} B_v\right) = \frac{4}{2m+1}\sum_{k=1}^m \frac{\varphi(k)}{k} \;-\; \sum_{a=1}^m \sum_{b=1}^m \mu\!\left(B_{P_1 a}^{\mathrm{per}} \cap B_{P_2 b}^{\mathrm{per}}\right),$$
   which approaches $2\left(\frac{6}{\pi^2}\right) - \left(\frac{6}{\pi^2}\right)^2 \approx 0.8463 < 1$ (exact gap $g \approx 15.4\% > 0$) as $P_1, P_2 \to \infty$ coprime!

*Proof.* Scaling by $P_s$, if $t \in B_a(\delta) \cap B_b(\delta)$ ($|at - k_a| < \delta$, $|bt - k_b| < \delta$) with $1 \le a < b \le m$, then $|k_a b - k_b a| < (a + b)\delta \le \frac{2m - 1}{2m + 1} < 1$, forcing $k_a b = k_b a$. Thus $t$ lies in the arc of $B_b$ centered at $\frac{k_b}{b} = \frac{k'}{d}$ where $d = \gcd(a, b) \le a < b$. Since $d \in \{1, \dots, m\}$, $P_s d$ precedes $P_s b$ in $V$, so this arc was pruned out of $B_{P_s b}^{\mathrm{per}}$. Hence the $m$ pruned sets within each scale are pairwise disjoint (total measure $\mu(U_s) = \frac{2}{2m+1}\sum_{k=1}^m \frac{\varphi(k)}{k}$), and inclusion-exclusion between $U_1$ and $U_2$ is exact with zero triple terms. $\square$

### Theorem 4B (Multi-Scale ALL-$10^{50}$ Zero-Arc-Enumeration Certification)
For $r \ge 3$ coprime scales $V = \bigcup_{s=1}^r \{P_s k : 1 \le k \le m\}$ ($n = r m$, $\delta = \frac{1}{r m + 1}$), the exact same intra-scale disjointness holds (since $\frac{2m - 1}{r m + 1} < 1$ for all $r \ge 2$), while inter-scale triples $(P_{s_1} a, P_{s_2} b, P_{s_3} c)$ are bounded with **zero arc enumeration** by Corollary 2A (Branch 1 catches hidden linear relations among $P_s$ exactly; Branch 2 bounds independent scales to $10^{-23}$ relative precision!).

---

## 6. Honest Boundaries & Open Frontier (`OPEN QUESTION`)

1. **Medium-Height Synergy Requirement (`REPRODUCED`, Check 6):** On moderate-height generic triples like `(1000003, 1000033, 1000037)` ($10^6$), Box-Shift Sandwich alone has relative width `2.76×` (because $\|\mathbf{b}_1\|_2 \sim 10^3$ is only $\sim 25/\delta$), whereas Exact Gauss evaluates it in `1` slice! Thus **both** branches of Corollary 2A are genuinely necessary across all height scales.
2. **Remaining General-Conjecture Bridges (`OPEN QUESTION`):**
   - Turning Zero-Arc-Enumeration Double-Pruned `DS` into an analytic all-$n$ theorem for arbitrary unstructured intermediate-GCD cores (beyond structured multi-scale Wills blocks);
   - Closing high-height sparse-relation / pairwise-coprime sets above PR #91's exponential ceiling $\frac{n-1}{2} C_n$ (e.g., via PR #95 Section 3.5's Product-Window Fourier Dual).

---

## 7. Reproducible Verification Log (`REPRODUCED`)

Command:
```bash
python3 -W error research/dec18-gauss-2d-lattice-box-shift-3runner-oracle-and-all-10e50-lrc/check_gauss_2d_lattice_box_shift_3runner_oracle_and_all_10e50_lrc.py
```

Verified highlights (100% exact `int`/`Fraction` arithmetic, `19.32s`):
- **Check 1:** Exact Gauss Arithmetic-Series matched brute force to exact `Fraction` equality on **`64/64`** 3-radius triples, and computed exact $10^{50}$ triples `(10^50+1, 10^50+3, 2*10^50+4)` (`0.0017846520`, `1` slice, `0.91 ms`) and `8*10^50` (`0.0000784237`, `1` slice, `1.00 ms`).
- **Check 2:** Verified exact Box-Shift Sandwich across **`24/24`** medium/large triples; on generic $10^{50}$ triple `(10^50+7, 10^50+10^25+19, 2*10^50+3*10^25+41)` achieved **`width = 1.234e-27` (`rel_width = 1.063e-23`) in `0.22 ms`**.
- **Check 3:** Verified 1-line Cubic Bernoulli Cumulant captures 3-body resonances to `< 10^-6` (`3.49e-09` on `(1009, 1013, 2022)`, `2.44e-08` on `(101, 203, 307)`).
- **Check 4:** Certified Exact Closed-Form 2-Scale ALL-$10^{50}$ Monsters ($\min V > 10^{50}$, $\gcd(V) = 1$, $S_2 = 0$ identically!) at `n = 24` (`0.837832`, `0.08s`), `n = 36` (`0.841111`, `0.21s`), and `n = 60` (`0.842036 < 1`, `g = 15.80%`, `0.78s`).
- **Check 5:** Certified Zero-Arc-Enumeration 3-Scale ALL-$10^{50}$ Monsters: Independent `n = 24` at **`HF-DS = 0.797295 < 1`** (`g >= 20.27%`, `4,913` Sandwich calls, `4.88s`) and Hidden-Relation `n = 15` ($41 P_1 - 71 P_2 + 30 P_3 = 0$) at **`HF-DS = 0.840456 < 1`** (`g >= 15.95%`, `414` Exact Gauss + `315` Sandwich calls, `9.59s`).
- **Check 6:** Certified medium-height boundary `(1000003, 1000033, 1000037)` (`1` exact slice vs. `2.76×` Sandwich width) and 4-Scale ALL-$10^{50}$ Monster (`n = 20`, **`HF-DS = 0.810562 < 1`**, `g >= 18.94%`, `2,916` Sandwich calls, `3.31s`).
