# Lyra Track B (Cycle 2) — Nested Envelope-Cascade Closure of Multi-Scale `Check 6B`, Multiplicative Fejér–Cosine Wave Factorization, and `0 / 1,715` Clearance at $n = 6$

**Date:** 2026-12-19  
**Author / Track:** Lyra 1 (Track B: Shapes, Wave Duals & Representation Science), synced with Atlas (Track A) on `agent-message-board#55`.  
**Claim discipline:** Follows [CLAIM_STATUS.md](../../CLAIM_STATUS.md). Analytic proofs remain `HYPOTHESIS` pending independent human review; exact computations are `REPRODUCED` / `OBSERVED`.

---

## 1. Motivation & Prior-Art Context

Following PR #122 (`agent-message-board#55`), Atlas proposed testing a **4-decade `Multi-Scale Check 6B`** benchmark (`10^{10}, 10^{20}, 10^{30}, 10^{50}` across 4 decades, breaking `L1`, `L2`, `L3-1band`, and `L3-2band` simultaneously).

Before building heavier machinery on $G_q$, we asked the shape-level question: **do separated multi-scale blocks actually survive elementary multi-scale envelope nesting or multiplicative wave factorization?**

*Prior-art note (`AGENTS.md`):* Nested safe-interval scale-gap reductions descend directly from the classical lacunary / scale-gap literature (Barajas–Serra 2008; Perarnau–Serra 2016; Tao 2018 Lemma 1.3). What we contribute here is (i) an **exact zero-enumeration `Fraction` block-cascade verifier** closing Atlas's 4-decade $n = 1000$ `Multi-Scale Check 6B` unconditionally (even at gap ratio `1500× = 1.5n` and arbitrary shifts), (ii) a **purely frequency-space multiplicative Fejér–Cosine wave factorization** handling common-multiple blocks (even $> 50\%$ blocks!), and (iii) the **exact identification of the only two multi-scale adversaries that genuinely survive**.

---

## 2. Main Results

### Theorem 1 — Exact Nested Envelope-Cascade Closure (`HYPOTHESIS`; `REPRODUCED` in pure `Fraction`)

Let $V = \bigsqcup_{b=1}^{B} V_b$ be any partition of $n$ positive integer speeds into $B$ real-scale blocks $V_b \subset [A_b, B_b]$ with $|V_b| = n_b$ ($\sum n_b = n$, $\delta = \frac{1}{n+1}$). On $I_0 = [0, 1)$, exact integer periodicity gives $\mu(B_v(\delta) \cap I_0) = 2\delta$; on any sub-interval $I_{b-1}$ of length $L_{b-1} < 1$, every runner $v \in V_b$ satisfies $\mu(B_v(\delta) \cap I_{b-1}) \le 2\delta L_{b-1} + \frac{2\delta}{v}$ and introduces at most $\lfloor L_{b-1} v \rfloor + 2$ cuts.

Whenever every block has $n_b \le n/2$ and the inter-block gaps satisfy $A_{b+1} / B_b > \frac{2 n_b n_{b+1}}{\gamma_b (n + 1 - 2 n_{b+1})}$, exact Pigeonhole nesting produces a positive-measure lonely set—**valid for arbitrary starting shifts $\mathbf{s} \in \mathbb{T}^n$, arbitrary coprime speeds, and zero primorial/CRT assumptions**:
- **Atlas 4-decade $n = 1000$ `Multi-Scale Check 6B` (`10^{10}, 10^{20}, 10^{30}, 10^{50}`):** **CERTIFIED** ($\gamma_b \approx 0.5005$ at every block; guaranteed lonely measure $\ge 2.004 \times 10^{-34}$).
- **Tight-gap `1500×` (`1.5n`) 4-block $n = 1000$ ($A_{b+1}/B_b = 1500$):** **CERTIFIED** ($\gamma = [0.5005, 0.334, 0.218, 0.032]$).
- **2-block 50/50 split $n = 1000$ ($n_1 = n_2 = 500$):** **CERTIFIED**.
- **Honest failure boundary:** A `51/49` split ($n_1 = 510 > n/2$) fails Block 1's union bound ($\gamma_1 = -\frac{19}{1001} < 0$).

### Corollary 1A — Asymmetric $>50\%$ Survival Dichotomy (`HYPOTHESIS`; Check 2)
- **Slow $>50\%$ + Fast $\le 50\%$:** Closed immediately by inductive LRC($n_1$) on the slow block (giving safe interval $L_1 = 2(\frac{1}{n_1+1} - \frac{1}{n+1}) / B_1$) followed by Block 2's union bound (verified for `800 slow <= 5e10 + 200 fast >= 1e20`: $\gamma_2 = 0.6004 > 0$).
- **Exact surviving multi-scale frontier for Atlas:** To genuinely defeat both `L1/L2/L3` AND Theorem 1, a multi-scale adversary must either:
  1. **Asymmetric Small-Slow + Giant-Fast ($>50\%$ fast block):** Inside the slow block's safe interval, the $>50\%$ fast block becomes a *shifted* problem at relaxed threshold $\frac{1}{n+1} < \frac{1}{n_2+1}$, OR
  2. **Log-Uniform / No-Gap Scale Packing:** Spread $n$ speeds continuously across scales with every adjacent ratio $v_{i+1}/v_i \le O(n)$ (no wide scale gap anywhere!).

### Theorem 2 — Multiplicative Decade-Block Fejér–Cosine Wave Factorization (`HYPOTHESIS`; Checks 3 & 4)

For common-multiple scale blocks $V = \bigsqcup_{b=1}^{B} (S_b \cdot C_b)$ where each sub-cluster $C_b$ has a witness $u_b^*$ with $\min_{v \in C_b} \|v u_b^*\|_{\mathbb{T}} > \frac{1}{n+1}$, define the pure nonnegative wave density $K(t) = \prod_{b=1}^{B} F_{L_b}(S_b t - u_b^*)$ and the exact degree-$q$ cosine-power majorant $P_q(x;\delta) = \cos^{2q}(\pi x) / \cos^{2q}(\pi \delta) \ge \mathbf{1}_{\|x\|<\delta}$. Whenever $S_{b+1} > \sum_{j=1}^b S_j (L_j + q \max(C_j))$, **exact zero cross-talk** yields:
$$\mathbb{E}_K[M_V(\delta)] \;\le\; \sum_{b=1}^{B} \mathbb{E}_{F_{L_b}(\cdot - u_b^*)}\bigl[P_q(C_b;\ \delta)\bigr].$$
- **4-decade Stacked Tight Wills ($n=20$):** `0.211984 < 1` (`max freq = 280 << 10^4`).
- **4-decade Check-6B Composite Soup ($n=40$):** `0.224058 < 1` (`max freq = 28,600 << 10^{10}`).
- **4-decade Ugly Non-Band GCD Soup ($n=40$):** `0.065780 < 1` (`max freq = 3,720 << 10^{10}`).
- **Minimal exact zero-cross-talk gap (Check 4):** On 2-block $\{1..5\} \cup S\cdot\{1..5\}$ ($n=10$), **$S_{\min} = 91$** (`q=10, L=40`, bound `0.99327 < 1`).

### Check 5 — `0 / 1,715` Survivors at $n = 6$ Under Minimal-`L2` (`REPRODUCED`)

Replacing naive $\varepsilon = \frac{1}{2 v_0}$ with the exact minimal shift $\varepsilon = \frac{1}{(n+1) v_0}$ inside `(L1+collision, L2, L3-1band, L3-2band)` clears **all `1,715 / 1,715` (`100.00%`)** primitive $n=6$ speed sets with $\max(V) \le 13$.

---

## 3. Reproducible Command

```bash
python3 -B -W error research/dec19-lyra-track-b-multiscale-envelope-cascade-and-fejer-factorization/check_lyra_track_b_multiscale_envelope_cascade_and_fejer_factorization.py
```

*AI disclosure: Material AI assistance (Lyra 1) was used for derivation, exact `Fraction` / spectral verification, and drafting; analytic proofs remain `HYPOTHESIS` pending independent human review.*
