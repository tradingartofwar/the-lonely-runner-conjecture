# Continuous Sperner–Bohr Fortress (`Engine 5++`), Extended All-$u$ Hann Peeling, and Engine 2+3 Hybrid Split

**Date:** 2026-12-17  
**Branch:** `research/dec17-continuous-sperner-bohr-fortress-and-hybrid-peeling-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–4** (Extended All-$u$ Hann Kernel Bound on $u \in (0, 2]$, Engine 2+3 Hybrid Split Eliminating $r_{\max} \le n r_0$, Exact Zone-2 Bohr Inverse-Residue Bucketing & Single-Angle Parabolic Zero `Engine 5++`, and Pure-Integer Adaptive Dyadic Continuous-Integral Quadrature): `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `7.47s`, `python3 -W error`, zero float trust in math):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #68–#81):** `LITERATURE`
- **Bounding total Zone-1/2/3 spikes for arbitrary $V$ and unconditional all-$n$ analytic proof of $\int_0^1 W_{\mathrm{E5++}} P_7 > 0$:** `OPEN QUESTION`

---

## 1. Motivation: Closing Four Structural Gaps Across PRs #74–#80

We follow the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

A retrospective audit of PRs #74–#80 pinpointed four concrete structural gaps:
1. **Low-scale Hann cliff ($u < 1$):** PR #76 proved $\mathbb{E}_{w_{\mathrm{Hann}}}[B_v(\delta)] \le \frac{4\delta}{u}$ for $u \in [1, 2]$, falling back to the trivial bound $1$ whenever $u < 1$.
2. **Engine 2 giant-multiple abort ($r_{\max} > n r_0$):** PR #79 Engine 2 and PR #80 Theorem 1A required $r_{\max}(q) \le n r_0(q)$, allowing a single giant multiple $10^{50} \cdot q$ to disable Slow-Band Annihilation.
3. **Zone-2 non-multiple Bohr spikes ($q \in (n + 1, 2n + 1]$):** PR #80 Theorem 2(3) proved that Farey spikes with $q \le n + 1$ are 100% exact-multiple spikes ($|R_q| \ge 10$), whereas above $q > n + 1$ non-multiple Bohr spikes ($|R_q| = 0$, $v \equiv \pm a^{-1} \pmod q$) are completely invisible to PR #80's divisor-only `Engine 5+`.
4. **Discrete-grid vs. continuous Lebesgue-measure certification:** PR #79–#80 evaluated $W_{\mathcal{A}}$ on a finite grid $\mathcal{G}_D$ (proving a discrete witness, not a true continuous integral $\int_0^1 W(t) P_7(M_V(t))\,dt > 0$).

This package resolves all four gaps with elementary theorems and pure `int`/`Fraction` certificates.

---

## 2. Theorem 1 — Extended All-$u$ Hann Kernel Bound (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 1.** *Let $w_{\mathrm{Hann}}(x) := 2\sin^2(\pi x)$ on $[0, 1]$ ($\int_0^1 w_{\mathrm{Hann}} = 1$, $\max w_{\mathrm{Hann}} = 2$). For **every** real $u \in (0, 2]$, every $\delta \in (0, \frac{1}{2})$, and every arbitrary phase $\phi \in \mathbb{R}$,*
$$\mathbb{E}_{w_{\mathrm{Hann}}}\!\big[\mathbf{1}_{\|\phi + u X\| < \delta}\big] \;\le\; \min\!\left(1,\; \frac{4\delta}{u}\right).$$

*Proof (`HYPOTHESIS`).* For $u \in [1, 2]$, this is PR #76 Theorem 1(2). For $u \in (0, 1]$, the affine map $x \mapsto (\phi + u x) \bmod 1$ is injective on $[0, 1)$ with Jacobian $dy = u\,dx$, mapping $[0, 1)$ onto an arc of length $u \le 1$ inside one period of $\mathbb{T}$. Intersecting this arc with $\{y \in \mathbb{T} : \|y\| < \delta\}$ (total measure $2\delta$) yields $y$-measure at most $\min(u, 2\delta)$, hence $x$-measure $\operatorname{meas}(S) \le \min(1, \frac{2\delta}{u})$. Since $0 \le w_{\mathrm{Hann}}(x) \le 2$ everywhere and $\int_0^1 w_{\mathrm{Hann}} = 1$,
$$\int_S w_{\mathrm{Hann}}(x)\,dx \;\le\; \min\!\big(1,\; 2\operatorname{meas}(S)\big) \;\le\; \min\!\left(1,\; \frac{4\delta}{u}\right). \qquad \square$$

`Check 1` (`REPRODUCED`) certifies Theorem 1 across `480` $(u, \delta, \phi)$ triples ($u \in [0.05, 2.00]$) using exact rational Machin $\pi$ and alternating Taylor bounds on $F(x) = x - \frac{\sin(2\pi x)}{2\pi}$ (`max(exact/bound) = 1.0000 <= 1`). At $n = 100$ ($\delta = \frac{1}{101}$), Theorem 1 sharpens $u = 0.80$ by **`20.2x`** ($1 \to \frac{5}{101}$) and $u = 0.50$ by **`12.6x`** ($1 \to \frac{8}{101}$), collapsing a 15-runner low-scale benchmark ($u \in [0.80, 1.50]$) from `4.354 > 1` straight to **`0.5360 < 1`**.

---

## 3. Theorem 2 — Engine 2+3 Hybrid Split (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 2.** *Let $q \in \{2, \dots, n\}$, $a \in (\mathbb{Z}/q\mathbb{Z})^\times$, and partition $R_q(V) = R_q^{\mathrm{slow}} \sqcup R_q^{\mathrm{fast}}$ with $r_0 := \min R_q^{\mathrm{slow}}$ and $r_{\max}^{\mathrm{slow}} := \max R_q^{\mathrm{slow}}$. Define*
$$\varepsilon_{\mathrm{lo}} := \frac{\delta}{r_0}, \qquad \varepsilon_{\mathrm{hi}}(a) := \min\!\left(\frac{n \delta}{r_{\max}^{\mathrm{slow}}},\; \min_{v \in S_q(V)} \frac{1 - \delta - \{a v / q\}}{v}\right), \qquad I_q(a) := \left[\frac{a}{q} + \varepsilon_{\mathrm{lo}},\; \frac{a}{q} + \varepsilon_{\mathrm{hi}}(a)\right].$$
*If $|I_q(a)| = \varepsilon_{\mathrm{hi}}(a) - \varepsilon_{\mathrm{lo}} > 0$, then every runner in $R_q^{\mathrm{slow}} \cup S_q(V)$ is lonely on all of $I_q(a)$. Applying PR #75 Theorem 1 ($B_2$ tent density, max $\frac{2}{|I_q|}$) to $R_q^{\mathrm{fast}}$ on $I_q(a)$ certifies strictly positive lonely measure*
$$\mathcal{E}_2 := \sum_{r \in R_q^{\mathrm{fast}}} \left(2\delta + \frac{2\delta(1 - 2\delta)}{(r |I_q(a)|)^2}\right) < 1 \quad\Longrightarrow\quad g(V; \delta) \;\ge\; \frac{|I_q(a)|}{2}(1 - \mathcal{E}_2) > 0.$$

*Proof (`HYPOTHESIS`).* On $I_q(a)$, every $r \in R_q^{\mathrm{slow}}$ satisfies $\delta = r_0 \varepsilon_{\mathrm{lo}} \le r \tau \le r_{\max}^{\mathrm{slow}} \varepsilon_{\mathrm{hi}} \le 1 - \delta$, and every $v \in S_q(V)$ has $\frac{1}{q} > \delta$ at the left endpoint and $\{a v / q\} + v \varepsilon_{\mathrm{hi}} \le 1 - \delta$ at the right endpoint, crossing zero integers. Applying PR #75 Theorem 1 to $R_q^{\mathrm{fast}}$ yields $P_{w_{B_2}}(M_V = 0) \ge 1 - \mathcal{E}_2 > 0$, and dividing by $\max w_{B_2} = \frac{2}{|I_q(a)|}$ gives the Lebesgue measure floor. $\square$

`Check 2` (`REPRODUCED`) certifies three benchmarks ($n = 60, 100, 200$) with 1, 15, and 90 (`45%`) giant multiples up to $10^{50} \cdot q$ where PR #79 Engine 2 aborts (`r_max > n * r_0`), yet Hybrid Engine 2+3 certifies `B2_bound = 0.0328, 0.3128, 0.9140 < 1`, positive `g(V) > 0`, and verified exact rational witnesses $t_* \in I_q(a)$.

---

## 4. Theorem 3 — $O(n)$ Zone-2 Bohr Scanner & Single-Angle Parabolic Zero (`Engine 5++`, `HYPOTHESIS` / `REPRODUCED`)

**Theorem 3A (Exact Zone-2 Bohr Equivalence).** *For every modulus $q \in (n + 1,\; 2n + 1]$, every $a \in (\mathbb{Z}/q\mathbb{Z})^\times$, and every integer $v \ge 1$,*
$$\left\|v \cdot \frac{a}{q}\right\| < \frac{1}{n + 1} \quad\Longleftrightarrow\quad q \mid v \quad\text{or}\quad a v \equiv \pm 1 \pmod q.$$
*In particular, for every $v$ with $\gcd(v, q) = 1$, $v$ collides at the unique unordered residue pair $a \equiv \pm v^{-1} \pmod q$, so scanning all $a \in (\mathbb{Z}/q\mathbb{Z})^\times$ for Zone-2 Bohr spikes $M_V(a/q) \ge 10$ costs only $O(n)$ arithmetic operations per modulus.*

*Proof (`HYPOTHESIS`).* Since $n + 1 < q \le 2n + 1$, we have $\frac{1}{q} < \frac{1}{n + 1} < \frac{2}{q}$, so $\frac{d}{q} < \frac{1}{n + 1}$ for $d \in \{0, \dots, \lfloor q/2 \rfloor\}$ holds iff $d \in \{0, 1\}$, i.e., $a v \equiv 0, \pm 1 \pmod q$. $\square$

**Theorem 3B (Frequency-1 Single-Angle Parabolic Zero `Engine 5++`).** Rather than multiplying $W_{\mathcal{A}}$ by a frequency-$q_*$ factor $(4\{q_* t\}(1 - \{q_* t\}))^2$ (Lipschitz slope $O(q_*)$), `Engine 5++` suppresses each detected Zone-2 Bohr spike $(a_*, q_*)$ with the even, frequency-1, pure-rational order-2 zero factor
$$Z_{\pm a_*/q_*}(t) \;:=\; \left(4\left\{t - \frac{a_*}{q_*}\right\}\left(1 - \left\{t - \frac{a_*}{q_*}\right\}\right)\right)^2 \cdot \left(4\left\{t + \frac{a_*}{q_*}\right\}\left(1 - \left\{t + \frac{a_*}{q_*}\right\}\right)\right)^2 \;\in\; [0, 1].$$

- `Check 3` (`REPRODUCED`): verifies Theorem 3A across `72,804` $(q, v, a)$ triples and achieves `100%` blind recall on Dual-Bohr (`37/103` & `41/107`) and Mixed Zone-1 + Zone-2 (`|R_13| = 24` & `Bohr 37/103 = 24`) bosses.
- `Check 4` (`REPRODUCED`): on a full **11-Barrier Bohr-Spike Boss** ($n = 100$, `max V = 109,665,038,160`, `|R_103| = 0`, `E1 = E2 = None`, `PR #80 Z1_divs = []`):
  - Fixed `W_12^top` (= PR #80 `E5+`): **`E[P_7] = -51.75`** (`max_M = 36`, `E[R_7] = 52.03`).
  - Blind `Engine 5++` (`Z_{+-37/103}`): **`E[P_7] = +0.062233 > 0`** (`max_M = 19`, `E[R_7] = 0.2385`, **`218x` defect collapse**), exact witness `t* = 25/2472`, and certified continuous neighborhood `g(V) >= 3.46e-12 > 0`.

---

## 5. Theorem 4 — True Continuous-Integral Positive-Measure Proof (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 4 (Pure-Integer Adaptive Dyadic Continuous Quadrature).** *Let $W(t) = \prod_{j} f_j(t)$ where each factor $f_j(t) = (4\{q_j t - \alpha_j\}(1 - \{q_j t - \alpha_j\}))^2 \in [0, 1]$ is symmetric under $t \mapsto 1 - t$ (paired $\pm \alpha_j$). On any dyadic cell $J = [\frac{k}{D}, \frac{k + 1}{D}]$:*
1. *By unimodality of $u \mapsto 4u(1 - u)$ on $[0, 1]$, $\inf_J f_j$ and $\sup_J f_j$ are attained either at $0$ (if an integer lies in $q_j J - \alpha_j$), at $1$ (if a half-integer lies in $q_j J - \alpha_j$), or at the two endpoints of $J$, yielding exact pure-integer fixed-point bounds $W_{\mathrm{lo}}(J) \le \inf_J W \le \sup_J W \le W_{\mathrm{hi}}(J)$.*
2. *Exact integer interval-collision counting gives $m_{\min}(J) \le M_V(t) \le m_{\max}(J)$ for all $t \in J$ (using $(A - D)//P < (B + D - 1)//P$ with $A = v k (n + 1)$, $B = A + v(n + 1)$, $P = (n + 1) D$).*
3. *Summing the exact cell bounds over any adaptive dyadic partition $\mathcal{P}$ of $[0, \frac{1}{2}]$ (doubled by even symmetry) yields rigorous continuous Lebesgue-integral bounds $L_{\mathrm{cont}} \le \int_0^1 W(t) P_7(M_V(t))\,dt \le U_{\mathrm{cont}}$. Whenever $L_{\mathrm{cont}} > 0$, since $0 \le W \le 1$ and $P_7(m) \le \mathbf{1}_{m = 0}$,*
   $$g\!\left(V;\; \frac{1}{n + 1}\right) \;\ge\; \int_0^1 W(t)\,\mathbf{1}_{M_V(t) = 0}\,dt \;\ge\; \int_0^1 W(t)\,P_7(M_V(t))\,dt \;\ge\; L_{\mathrm{cont}} \;>\; 0.$$

`Check 5` (`REPRODUCED`) proves a **two-sided continuous separation theorem** on the 52-runner Zone-2 Bohr Boss ($n = 100$, `max V = 2639`, `|R_103| = 0`, `M(37/103) = 52`, `PR #80 Z1_divs = []`):

| Weight | True Continuous Integral Bracket $\int_0^1 W(t) P_7(M_V(t))\,dt$ | Adaptive Cells | Continuous Verdict |
|---|---|---:|---|
| **Fixed `W_12^top` (= PR #80 `E5+`)** | **`[-3.7246e-02, -2.9642e-03] < 0`** | `28,920` | **Rigorous Continuous Failure (`UB < 0`)** |
| **Blind `Engine 5++` (`Z_{+-37/103}`)** | **`[+3.9391e-04, +6.4068e-03] > 0`** | `22,164` | **Rigorous `g(V; 1/101) >= 3.9391e-04 > 0` (no witness search!)** |

---

## 6. Honest Boundary: Zone-3 Higher-Multiple Bohr Spikes (`Check 6`, `REPRODUCED` / `OPEN QUESTION`)

`Check 6` explicitly demonstrates the next sharp structural threshold: at prime $q = 211 > 2n + 1 = 201$, $\frac{2}{211} < \frac{1}{101}$, so runners with $v \equiv \pm 2 \pmod{211}$ collide at $t = \frac{1}{211}$ (`20/20` collisions), invisible to both Zone-1 divisor scanning and Zone-2 ($\pm 1$ only) inverse bucketing. While generalizing inverse bucketing to Zone-$s$ ($a v \equiv \pm 1, \dots, \pm s \pmod q$) is immediate algorithmically, proving an unconditional all-$n$ bound on the total number of Zone-1/2/3 spikes and proving $\int_0^1 W_{\mathrm{E5++}} P_7 > 0$ analytically for arbitrary $V$ remain `OPEN QUESTION`.

---

## 7. Reproducibility

```bash
python3 -W error research/dec17-continuous-sperner-bohr-fortress-and-hybrid-peeling-lrc/check_continuous_sperner_bohr_fortress_and_hybrid_peeling_lrc.py
python3 -m unittest discover -s tests
```

All calculations and assertions use Python's exact `fractions.Fraction` and `int` arithmetic (`6/6` checks pass in `7.47s`, plus `25/25` repository tests in `1.34s`).
