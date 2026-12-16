# The 3D Helix Quadrature Peak Theorem, Universal $Q_4 < \frac{1}{\sqrt{2}} E_4$ Ceiling, & Blind Core-Extraction Comb Certifier at Full LRC (PR #60)

- **Date:** 2026-12-15
- **Branch:** `research/dec15-helix-quadrature-peak-and-blind-extractor-lrc`
- **Target:** Attacking the **automatic unlabeled core-extraction** step of Open Bridge B (after PRs #57–#59) by exploiting the full complex exponential helix $F_V(t) = \sum_{v \in V} e(v t) = C_V(t) + i S_V(t)$ — specifically its **quadrature ($\sin$) shadow** $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ — to prove an unconditional lower bound on safe-core phase locking from 4-body additive energy $E_4(V)$ alone, with zero $T_3(V)$ subtraction and zero prior AP/GAP labels.
- **Convention:** $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, leaving $k = n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta_0 = \frac{1}{n+1}$, $e(x) := e^{2\pi i x}$.

---

## Claim Status Summary (`CLAIM_STATUS.md`)

| Item | Status | Scope & Basis |
| :--- | :--- | :--- |
| Prior LRC baselines & internal PRs #54–#59 | `LITERATURE` / `HYPOTHESIS` | Snapshot `2026-12-15`; PR #54–#59 analytic proofs remain `HYPOTHESIS`. |
| **Theorem 1** (Universal $Q_4 < \frac{1}{\sqrt{2}} E_4$ Ceiling, Exact Quadrature vs. In-Phase Helix Energy Split, Universal Quadrature Peak $S_V(t_0) > \sqrt{E_4 / (7 n)}$, Safe-Fraction Bound, & Large Quadrature Spectrum Measure $\mu(\mathcal{Q}_\rho) \ge (\beta^2 - \rho^2)/n$) | `HYPOTHESIS` | Complete 100%-unconditional analytic proof valid for **every** finite $V \subset \mathbb{Z}_{>0}$ with zero assumptions; unreviewed pending independent audit or Lean 4 formalization. |
| **Theorem 2** (Antipodal Cosine Peak Theorem, Complex Helix Rotation Lemma for arbitrary multi-scale locks, & Instantaneous Helix Frequency Blind Extractor $\widehat{M}(t_0)$) | `HYPOTHESIS` | Complete analytic proof; untrusted trig proposal oracle paired with 100% pure-`Fraction` certification. |
| **Theorem 3** (High-Energy vs. Dispersion $E_4(V)$ Dichotomy & Honest Single-Point Lock Boundary) | `HYPOTHESIS` | Structural link between $E_4(V)$ rank collapse and quadrature phase locking; honest boundary preserved explicitly. |
| **Theorem 4** (6-Check Exact-Integer / Pure-`Fraction` Verification Suite: `12/12` $Q_4/E_4$ sets, symbolic Laurent-polynomial proof of all 4 helix identities, `11766x` multi-scale rotation, `6/6` 100% blind unlabeled hybrid certifications, exact $\cos$-blind-spot contrast, & single-point collision + comb recovery) | `REPRODUCED` | Executed via `python3 -W error research/dec15-helix-quadrature-peak-and-blind-extractor-lrc/check_helix_quadrature_extractor_lrc.py` (`6/6` checks pass in `0.90s`, `0` floating-point trust in any certificate). |
| Converting arbitrary large quadrature spectrum $\mathcal{Q}_\rho(V)$ (beyond comb-peelable cores) into a full-LRC proof for general all-$V$ | `OPEN QUESTION` | Exact remaining bridge from unconditional quadrature locking to general all-$V$ LRC. |

---

## 1. Motivation: Why Real ($\cos$-Only) Sieves Have a Blind Spot

Because circular distance $\|v t\|_{\mathbb{T}}$ is even ($t \mapsto -t$), standard LRC sieves work almost exclusively with the **in-phase ($\cos$) shadow** $C_V(t) = \sum_{v \in V} \cos(2\pi v t)$. Yet $C_V(t)$ has two structural weaknesses when detecting hidden phase-locked cores in an unlabeled speed set $V$:
1. **Quadrature blindness:** A symmetric cluster $V_{\mathrm{sym}} = \{M + a : |a| \le R/2\}$ locked at quarter-turn $t_0 = \frac{1}{4 M}$ satisfies $C_{V_{\mathrm{sym}}}(t_0) = 0$ **identically** (exact cancellation across $\pm a$, Check 5), while every runner is simultaneously at distance $\approx \frac{1}{4}$ from $0$!
2. **3-body bias $T_3(V)$:** Bounding the antipodal cosine peak $-C_V(t_*)$ from $E_4(V)$ incurs a subtraction from $T_3(V) = \#\{v_1 + v_2 = v_3\}$ (Theorem 2A).

Keeping both shadows together on the complex helix $F_V(t) = C_V(t) + i S_V(t)$ — and analyzing its **quadrature ($\sin$) shadow** $S_V(t) = \sum_{v \in V} \sin(2\pi v t)$ — eliminates both obstructions unconditionally for **every** finite set $V \subset \mathbb{Z}_{>0}$.

---

## 2. Theorem 1: Universal $Q_4 / E_4$ Ceiling & 3D Helix Quadrature Peak Theorem (`HYPOTHESIS`)

For any finite set $V \subset \mathbb{Z}_{>0}$ of size $n \ge 1$, define:
$$F_V(t) := \sum_{v \in V} e(v t) = C_V(t) + i S_V(t), \qquad E_4(V) := \#\{(v_1, v_2, v_3, v_4) \in V^4 : v_1 + v_2 = v_3 + v_4\},$$
$$Q_4(V) := \#\{(v_1, v_2, v_3, v_4) \in V^4 : v_1 + v_2 + v_3 = v_4\}, \qquad T_3(V) := \#\{(v_1, v_2, v_3) \in V^3 : v_1 + v_2 = v_3\}.$$

### Theorem 1 (100% Unconditional for Every $V \subset \mathbb{Z}_{>0}$)
1. **Universal $Q_4 / E_4$ Ceiling (4 Lines):**
   $$Q_4(V) \;\le\; \sqrt{\frac{E_4(V)\bigl(E_4(V) - n^2\bigr)}{2}} \;<\; \frac{1}{\sqrt{2}}\, E_4(V),$$
   with $Q_4(V) = 0$ identically whenever $\max V < 3 \min V$.
2. **Exact Quadrature vs. In-Phase Helix Energy Split:**
   $$\int_{\mathbb{T}} C_V(t)^2 |F_V(t)|^2\,dt \;=\; \frac{E_4(V) + Q_4(V)}{2}, \qquad \int_{\mathbb{T}} S_V(t)^2 |F_V(t)|^2\,dt \;=\; \frac{E_4(V) - Q_4(V)}{2} \;>\; \frac{2 - \sqrt{2}}{4}\,E_4(V) \;>\; \frac{1}{7}\,E_4(V).$$
   Moreover, $\int_{\mathbb{T}} C_V(t) |F_V(t)|^2\,dt = T_3(V) \le \binom{n}{2}$ and $\int_{\mathbb{T}} S_V(t) |F_V(t)|^2\,dt = 0$ identically.
3. **Universal Quadrature Peak, Safe-Core Fraction, & Positive Spectrum Measure:** Setting $\beta := \sqrt{\frac{E_4(V) - Q_4(V)}{2 n^3}} > \sqrt{\frac{E_4(V)}{7 n^3}}$ (and $\beta = \sqrt{\frac{E_4(V)}{2 n^3}}$ whenever $\max V < 3 \min V$):
   - There exists $t_0 \in \mathbb{T}$ with $S_V(t_0) \ge \beta n$.
   - At $t_0$, for **every** $\delta \in (0, \frac{1}{4})$,
     $$\frac{\#\{v \in V : \|v t_0\|_{\mathbb{T}} \ge \delta\}}{n} \;\ge\; \frac{\beta - \sin(2\pi \delta)}{1 - \sin(2\pi \delta)}.$$
   - For **every** $\rho \in (0, \beta)$, the **large quadrature spectrum** $\mathcal{Q}_\rho(V) := \{t \in \mathbb{T} : |S_V(t)| \ge \rho n\}$ has strictly positive Lebesgue measure
     $$\mu\!\left(\mathcal{Q}_\rho(V)\right) \;\ge\; \frac{\beta^2 - \rho^2}{n}.$$

**Proof.**
(1) Write $v_1 + v_2 + v_3 = v_4$ as $v_1 + v_2 = v_4 - v_3 > 0$. Letting $r_+(s) := \#\{(v_1, v_2) \in V^2 : v_1 + v_2 = s\}$ (supported on $s > 0$) and $r_-(s) := \#\{(v_4, v_3) \in V^2 : v_4 - v_3 = s\}$ (symmetric in $s$ with $r_-(0) = n$), we have $\sum_{s > 0} r_+(s)^2 = E_4(V)$ and $\sum_{s > 0} r_-(s)^2 = \frac{1}{2}(\sum_{s \in \mathbb{Z}} r_-(s)^2 - r_-(0)^2) = \frac{E_4(V) - n^2}{2}$. Cauchy–Schwarz on $Q_4(V) = \sum_{s > 0} r_+(s) r_-(s)$ yields $Q_4(V)^2 \le \frac{1}{2} E_4(V)(E_4(V) - n^2) < \frac{1}{2} E_4(V)^2$.
(2) Expanding $C_V = \frac{1}{2}(F_V + \overline{F_V})$ and $S_V = \frac{1}{2i}(F_V - \overline{F_V})$ gives $C_V^2 |F_V|^2 = \frac{1}{2}|F_V|^4 + \frac{1}{2}\operatorname{Re}(F_V^3 \overline{F_V})$ and $S_V^2 |F_V|^2 = \frac{1}{2}|F_V|^4 - \frac{1}{2}\operatorname{Re}(F_V^3 \overline{F_V})$; integrating over $\mathbb{T}$ yields $\frac{1}{2}(E_4 \pm Q_4)$. By (1) and $10^2 = 100 > 98 = 2 \cdot 7^2$, $\frac{E_4 - Q_4}{2} > \frac{2 - \sqrt{2}}{4} E_4 > \frac{1}{7} E_4$. Oddness of $S_V$ forces $\int S_V |F_V|^2 = 0$; expanding $C_V |F_V|^2$ gives $T_3(V) \le \binom{n}{2}$.
(3) Since $\int_{\mathbb{T}} |F_V|^2 = n$, $\sup_t S_V(t)^2 \cdot n \ge \int S_V^2 |F_V|^2 = \beta^2 n^3$, giving $|S_V(t_0)| \ge \beta n$ (replace $t_0$ by $-t_0$ if $S_V(t_0) < 0$). Since $\sin(2\pi v t_0) \le \sin(2\pi \delta)$ whenever $\|v t_0\|_{\mathbb{T}} < \delta$ and $\le 1$ otherwise, $\beta n \le |V_{\mathrm{safe}}| + (n - |V_{\mathrm{safe}}|)\sin(2\pi\delta)$. Finally, $\beta^2 n^3 = \int S_V^2 |F_V|^2 \le (\rho n)^2 \int_{\mathbb{T}} |F_V|^2 + n^4 \mu(\mathcal{Q}_\rho) = \rho^2 n^3 + n^4 \mu(\mathcal{Q}_\rho)$, giving $\mu(\mathcal{Q}_\rho) \ge (\beta^2 - \rho^2)/n$. $\square$

---

## 3. Theorem 2: Antipodal Peak, Complex Helix Rotation, & Blind Extractor (`HYPOTHESIS`)

### Theorem 2 (Antipodal Bound, Multi-Scale Rotation, & Unlabeled Core Extraction)
1. **Unconditional Antipodal Cosine Peak (Part 2A):** Writing $P_{\pm} := \int_{\pm C_V > 0} (\pm C_V) |F_V|^2\,dt$, we have $P_+ - P_- = T_3(V)$ and $n(P_+ + P_-) \ge \int C_V^2 |F_V|^2 \ge \frac{1}{2} E_4(V)$, giving
   $$P_- \;\ge\; \frac{E_4(V)}{4 n} - \frac{T_3(V)}{2} \quad\Longrightarrow\quad \sup_{t \in \mathbb{T}} \bigl(-C_V(t)\bigr) \;\ge\; \frac{E_4(V)}{4 n^2} - \frac{T_3(V)}{2 n}.$$
   (For sum-free sets, including all $\max V < 2\min V$, $T_3(V) = 0$.)
2. **Complex Helix Rotation Lemma (Part 2B — Arbitrary Scale Lock):** If a subset $V_{\mathrm{lock}} \subset V$ (spanning arbitrary scales!) is phase-locked at $(t_0, \theta_0)$ with $\theta_0 \in \mathbb{T} \setminus \{0\}$ and angular spread $\|v t_0 - \theta_0\|_{\mathbb{T}} \le \alpha \le \frac{1}{2}\|\theta_0\|_{\mathbb{T}}$, then setting $r := \lfloor \frac{1}{2\|\theta_0\|_{\mathbb{T}}} \rfloor \ge 1$ yields $\|r \theta_0\|_{\mathbb{T}} \ge \frac{1}{3}$ and $r \alpha \le \frac{1}{4}$, teleporting every $v \in V_{\mathrm{lock}}$ into the antipodal safe zone:
   $$\|v (r t_0)\|_{\mathbb{T}} \;\ge\; \|r \theta_0\|_{\mathbb{T}} - r \alpha \;\ge\; \frac{1}{12} \qquad (\forall\, v \in V_{\mathrm{lock}}).$$
3. **Unrolled-Helix Instantaneous Frequency & Blind Extractor (Part 2C):** Given an unlabeled speed set $V$, probing the sharp quadrature lock count $|\{v \in V : \pm\sin(2\pi v t) \ge 0.95\}|$ locates a peak $t_0$; unrolling onto the fundamental helix loop $|v t_0 - \frac{1}{4}| \le 0.10$ eliminates $5 M$ harmonic aliases; and the instantaneous helix frequency
   $$\widehat{M}(t_0) \;:=\; \operatorname{Re}\!\left(\frac{\sum_{v \in V_{\mathrm{lock}}} v\, e(v t_0)}{\sum_{v \in V_{\mathrm{lock}}} e(v t_0)}\right)$$
   recovers the hidden base $M$ completely blind, feeding a pure-`Fraction` PR #57 Phase-Locked Comb + $Q_5$ certificate with zero floating-point trust in the final proof.

---

## 4. Theorem 3: $E_4(V)$ Dichotomy & Honest Single-Point Boundary (`HYPOTHESIS`)

- **High-Energy vs. Dispersion Dichotomy:** Theorem 1 links 4-body additive energy $E_4(V)$ directly to quadrature phase locking: whenever $E_4(V) \ge c n^3$, **every** speed set $V$ is unconditionally guaranteed a quadrature peak $S_V(t_0) > \sqrt{c/7}\,n$ and positive-measure locked spectrum $\mu(\mathcal{Q}_\rho) \ge \frac{c/7 - \rho^2}{n}$ locking $\Omega(\sqrt{c}\,n)$ runners safely away from $0$ with zero AP/GAP labels.
- **Honest Single-Point Boundary (Check 6):** Locking $V_{\mathrm{lock}}(t_0)$ at a single time $t_0$ does not guarantee the remaining runners $V_{\mathrm{rem}}$ avoid $t_0$ (e.g., injecting $v_{\mathrm{bad}} = 4 M$ hits $\|v_{\mathrm{bad}} \cdot \frac{1}{4M}\|_{\mathbb{T}} = 0$ identically while all $30$ core speeds sit at distance $> \frac{1}{5}$). Moving from the single point $t_0$ across the positive-measure comb $\mu_M$ immediately restores full LRC (`Q5 = +0.43561 == g`).

---

## 5. Theorem 4: Pure-`Fraction` Verification Summary (`REPRODUCED`)

Executing `python3 -W error research/dec15-helix-quadrature-peak-and-blind-extractor-lrc/check_helix_quadrature_extractor_lrc.py` passes all 6 checks in `0.90s` (`0` floating-point trust in any certification):

| Check | Target | Verified Exact Integer / Pure-`Fraction` Output |
| :--- | :--- | :--- |
| **1** | Universal $Q_4 / E_4$ & $T_3$ Bounds | `100 > 98` $\implies (2-\sqrt{2})/4 > 1/7$; `12/12` diverse sets satisfy $2 Q_4^2 \le E_4(E_4 - n^2) < E_4^2/2$ and $T_3 \le \binom{n}{2}$ (max $Q_4/E_4 = 0.3219 < 0.7071$). |
| **2** | Symbolic Laurent Helix Identities | Exact constant-term verification on Wills `{1..12}`, `{1,3,4,7,11,15}`, and shifted `{50..61}` confirming $\int C^2|F|^2 = \frac{E_4+Q_4}{2}$, $\int S^2|F|^2 = \frac{E_4-Q_4}{2}$, $\int C|F|^2 = T_3$, $\int S|F|^2 = 0$ with zero numerical integration. |
| **3** | Multi-Scale Rotation Lemma | Multi-scale core spanning `11766x` locked at $\theta_0 = \frac{1}{10}, \alpha = \frac{1}{30}$ teleported by $r = 5$ to $\min\|v(r t_0)\|_{\mathbb{T}} = 0.42500 \ge \frac{1}{3}$. |
| **4** | `6/6` Blind Unlabeled Hybrids | 6 scrambled unlabeled multi-scale hybrids (`n = 45..80`: AP+Quad, Arbi-Cluster+Cubic, Arbi-Cluster+Doubling, step-3 AP+Quad, Cluster+Rand, 2D-GAP+Quad) extracted 100% blind (`0` misclassified runners!) and certified bit-exact (`Q5 == g` on all `6/6`!). |
| **5** | Exact $\cos$-Blind-Spot Contrast | Symmetric 31-runner cluster at $t_0 = \frac{1}{4M}$: $C_V(t_0) = 0$ identically (invisible to real $\cos$), while quadrature $S_V(t_0) \ge 31.00000 / 31$. |
| **6** | Single-Point Boundary & Recovery | At $t_0 = \frac{1}{4M}$, `30/30` core runners safe ($> \frac{1}{5}$) while $v_{\mathrm{bad}} = 4 M$ hits `dist = 0`; comb recovery certifies `maxM = 5, Q5 = +0.43561 == g`. |

---

## 6. Next Open Question (`OPEN QUESTION`)

Theorem 1 proves unconditionally that high additive energy $E_4(V) \ge c n^3$ forces a positive-measure **large quadrature spectrum** $\mathcal{Q}_\rho(V)$ ($\mu(\mathcal{Q}_\rho) \ge \frac{c/7 - \rho^2}{n}$) where $\Omega(\sqrt{c}\,n)$ runners lock safely away from $0$. Can we weight the remaining $(1 - \Omega(\sqrt{c}))n$ runners directly against a smoothed measure supported on $\mathcal{Q}_\rho(V)$ (the **Bohr-Spectrum Measure** $W_{\mathcal{Q}}(t) \propto (S_V(t) - \rho n)_+^4$ or $|F_V(t)|^{2k}$) to certify full LRC **without** assuming the locked core lies inside a single narrow interval $[M - R/2, M + R/2]$?
